"""
LlamaParse-based processor for PDFs (async version).

  #1  Cost   : one LlamaParse job instead of N per-page vision calls
  #2  .md    : saves a real .md file
  #3  Images : LlamaParse's layout detector gives us EVERY figure / table /
               chart as its own pixel-exact crop, plus a bounding box and a
               label.  We embed those real crops (no blind page-cropping),
               place each one under the heading it actually belongs to, and
               give it a real caption so it can be found by search.
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")

import os, re, json, base64

from dotenv import load_dotenv
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

from llama_cloud_services import LlamaParse
from llama_cloud.types import ParsingMode

sys.path.insert(0, os.path.dirname(__file__))
from config import PROCESSED_DIR, GROQ_VISION_MODEL

# Layout labels that are worth showing to the user as an image.
# (LlamaParse uses camelCase labels like "sectionHeader", "listItem", "text".)
_FIGURE_KEYWORDS = (
    "picture", "image", "figure", "table", "chart",
    "diagram", "graph", "plot", "flowchart", "schematic", "drawing",
)
# Labels we never treat as a figure even if a keyword sneaks in.
_NON_FIGURE_LABELS = {
    "text", "listitem", "sectionheader", "heading", "title", "caption",
    "pageheader", "pagefooter", "footnote", "formula", "pagenumber",
}

# A figure must be at least this fraction of the page area (skips logos / icons)
_MIN_AREA = 0.012
_MIN_CONFIDENCE = 0.45


def _is_figure(label: str) -> bool:
    lab = (label or "").strip().lower()
    if lab in _NON_FIGURE_LABELS:
        return False
    return any(k in lab for k in _FIGURE_KEYWORDS)


def _kind_word(label: str) -> str:
    lab = (label or "").lower()
    for k in ("table", "chart", "flowchart", "diagram", "graph", "plot", "schematic"):
        if k in lab:
            return k
    return "figure"


def _image_to_b64(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def _vision_caption(crop_path: str, kind: str, fallback: str) -> str:
    """Best-effort one-line caption so the figure is findable by search."""
    try:
        from groq import Groq
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        b64 = _image_to_b64(crop_path)
        resp = client.chat.completions.create(
            model=GROQ_VISION_MODEL,
            messages=[{
                "role": "user",
                "content": [
                    {"type": "image_url",
                     "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
                    {"type": "text",
                     "text": (
                         "Describe this {k} in ONE short line (max 16 words) so a "
                         "student could find it by searching. Start with what it is "
                         "(e.g. 'Block diagram of ...', 'Table of ...', 'Graph of ...'). "
                         "No preamble, just the caption."
                     ).format(k=kind)},
                ],
            }],
            max_tokens=60,
            temperature=0,
        )
        cap = (resp.choices[0].message.content or "").strip().strip('"').replace("\n", " ")
        cap = re.sub(r"\s+", " ", cap)
        if 3 <= len(cap) <= 160:
            return cap
    except Exception as e:
        print(f"    [caption] vision failed ({e}); using fallback")
    return fallback


def _page_headings(page) -> list:
    """[(y_norm, raw_md_line)] for headings on the page, top-to-bottom."""
    out = []
    h = page.height or 0
    for it in getattr(page, "items", []) or []:
        md = (it.md or it.value or "").strip()
        is_head = (getattr(it, "type", "") == "heading") or md.startswith("#")
        if not is_head or not md:
            continue
        y = None
        b = getattr(it, "bBox", None)
        if b is not None and b.y is not None and h:
            y = b.y / h
        out.append((y if y is not None else 0.0, md.splitlines()[0].strip()))
    out.sort(key=lambda t: t[0])
    return out


def _nearest_heading(fig_y: float, headings: list):
    """Heading line directly above the figure, or None."""
    best = None
    for y, line in headings:
        if y <= fig_y + 1e-6:
            best = line
        else:
            break
    return best


def _insert_images(page_md: str, placements: list) -> str:
    """
    placements: list of (heading_line_or_None, image_markdown)
    Insert each image right after its heading line in page_md; figures with no
    heading match get appended at the end of the page.
    """
    by_heading = {}
    tail = []
    for head, img_md in placements:
        if head:
            by_heading.setdefault(head, []).append(img_md)
        else:
            tail.append(img_md)

    def norm(s: str) -> str:
        return re.sub(r"\s+", " ", s.lstrip("#").strip().lower())

    norm_map = {norm(k): v for k, v in by_heading.items()}

    out_lines = []
    for line in page_md.splitlines():
        out_lines.append(line)
        ls = line.strip()
        if ls.startswith("#"):
            key = norm(ls)
            if key in norm_map:
                for img_md in norm_map.pop(key):
                    out_lines.append("")
                    out_lines.append(img_md)

    leftovers = [img for imgs in norm_map.values() for img in imgs] + tail
    if leftovers:
        out_lines.append("")
        out_lines.extend(x for img in leftovers for x in ("", img))

    return "\n".join(out_lines).strip()


def process_pdf_llamaparse(pdf_path: str, save_output: bool = True, original_name: str = None) -> dict:
    """Sync wrapper — use this from Streamlit or plain scripts."""
    import asyncio
    return asyncio.run(_process_pdf_llamaparse_async(pdf_path, save_output, original_name))


async def _process_pdf_llamaparse_async(pdf_path: str, save_output: bool = True, original_name: str = None) -> dict:
    """Async — called by FastAPI endpoints directly."""
    api_key = os.getenv("LLAMA_CLOUD_API_KEY")
    if not api_key:
        raise EnvironmentError("LLAMA_CLOUD_API_KEY not set in .env")

    base_name = os.path.splitext(os.path.basename(original_name or pdf_path))[0]
    img_dir   = os.path.join(PROCESSED_DIR, "images", base_name)
    os.makedirs(img_dir, exist_ok=True)

    parser = LlamaParse(
        api_key=api_key,
        result_type="markdown",
        parse_mode=ParsingMode.PARSE_PAGE_WITH_AGENT,
        disable_image_extraction=False,
        save_images=True,        # save every detected element as its own crop
        take_screenshot=True,    # keep full-page screenshots as a fallback
        extract_layout=True,     # <-- gives us figure/table bounding boxes + labels
        verbose=True,
    )

    print(f"[LlamaParse] Parsing (async): {pdf_path}")
    job = await parser.aparse(pdf_path)
    await job.asave_all_images(img_dir)
    print(f"[LlamaParse] Saved element images → {img_dir}")

    page_sections = []
    figures_meta  = []

    for page in job.pages:
        md       = (page.md or "").strip()
        page_num = page.page
        headings = _page_headings(page)

        # Collect figure-like layout items on this page.
        figs = []
        for L in getattr(page, "layout", []) or []:
            if not _is_figure(L.label):
                continue
            if getattr(L, "isLikelyNoise", False):
                continue
            if (L.confidence or 0) < _MIN_CONFIDENCE:
                continue
            b = L.bbox
            if not b or None in (b.x, b.y, b.w, b.h):
                continue
            if (b.w * b.h) < _MIN_AREA:
                continue
            if not L.image:
                continue
            crop_path = os.path.join(img_dir, L.image)
            if not os.path.exists(crop_path):
                continue
            figs.append({"label": L.label, "y": b.y, "image": L.image,
                         "path": crop_path, "conf": L.confidence})

        # De-dup: same crop file referenced twice
        seen = set()
        figs = [f for f in figs if not (f["image"] in seen or seen.add(f["image"]))]

        placements = []
        for idx, f in enumerate(figs, 1):
            kind     = _kind_word(f["label"])
            head     = _nearest_heading(f["y"], headings)
            fallback = (f"{kind.capitalize()} on page {page_num}"
                        + (f" under '{head.lstrip('#').strip()}'" if head else ""))
            caption  = _vision_caption(f["path"], kind, fallback)
            rel      = f"images/{base_name}/{f['image']}"
            img_md   = f"![{caption}]({rel})"
            placements.append((head, img_md))
            figures_meta.append({
                "page": page_num, "kind": kind, "label": f["label"],
                "confidence": round(f["conf"] or 0, 3),
                "caption": caption, "rel": rel, "heading": head,
            })
            print(f"  [page {page_num}] {kind} → {f['image']}  «{caption}»")

        if placements:
            md = _insert_images(md, placements)

        page_sections.append(md)

    markdown_text = "\n\n".join(page_sections)
    result = {
        "source_pdf":  os.path.basename(pdf_path),
        "markdown":    markdown_text,
        "pages":       len(job.pages),
        "figures":     len(figures_meta),
        "tokens_used": 0,
    }

    if save_output:
        md_path = os.path.join(PROCESSED_DIR, f"{base_name}.md")
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(markdown_text)
        print(f"[LlamaParse] Saved .md → {md_path}  ({len(figures_meta)} figures embedded)")
        with open(os.path.join(PROCESSED_DIR, f"{base_name}.json"), "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        with open(os.path.join(PROCESSED_DIR, f"{base_name}.figures.json"), "w", encoding="utf-8") as f:
            json.dump(figures_meta, f, indent=2, ensure_ascii=False)

    return result
