import sys
sys.stdout.reconfigure(encoding="utf-8")

import os
import re
import json
import tempfile
import streamlit as st
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

from vlm_processor import process_image, process_pdf
from llamaparse_processor import process_pdf_llamaparse
from skeleton_tree import build_skeleton_tree, flatten_sections, print_tree, SectionNode
from breadcrumb_chunker import chunk_document
from pointer_retriever import HierarchicalVectorStore
from pipeline import ask, ingest_markdown, store

LLAMAPARSE_AVAILABLE = bool(os.getenv("LLAMA_CLOUD_API_KEY"))

def smart_crop(abs_path: str) -> str:
    """
    Crop a scanned page to just the visual element region.
    1. Remove white margins (bounding box of dark pixels).
    2. Among horizontal strips, pick the one with the highest
       visual complexity (std-dev) — that's where the diagram/table is.
    Returns path to a cached cropped image.
    """
    import numpy as np
    from PIL import Image

    snippet_path = abs_path.rsplit('.', 1)[0] + '_snippet.jpg'
    if os.path.exists(snippet_path):
        return snippet_path
    try:
        img  = Image.open(abs_path).convert('RGB')
        gray = np.array(img.convert('L'), dtype=np.float32)
        h, w = gray.shape

        # ── Step 1: margin crop ────────────────────────────────
        ink  = gray < 215
        rows = np.any(ink, axis=1)
        cols = np.any(ink, axis=0)
        if not rows.any():
            return abs_path
        pad = 25
        r1 = max(0,  int(np.argmax(rows))              - pad)
        r2 = min(h,  h - int(np.argmax(rows[::-1]))    + pad)
        c1 = max(0,  int(np.argmax(cols))              - pad)
        c2 = min(w,  w - int(np.argmax(cols[::-1]))    + pad)
        content = gray[r1:r2, c1:c2]
        ch = content.shape[0]

        # ── Step 2: if tall page, find densest visual strip ────
        if ch > 800:
            strip_h = ch // 6          # divide into 6 horizontal bands
            scores  = []
            for s in range(6):
                band = content[s * strip_h : (s + 1) * strip_h]
                # std-dev captures visual complexity (diagrams > text lines)
                scores.append(float(np.std(band)))
            best = int(np.argmax(scores))
            # expand around best strip (±1 band, with clamping)
            top_strip = max(0,  (best - 1) * strip_h)
            bot_strip = min(ch, (best + 2) * strip_h)
            r1 += top_strip
            r2  = r1 + (bot_strip - top_strip)

        cropped = img.crop((c1, r1, c2, r2))
        # Downscale if very large (keep width ≤ 900px)
        cw, ch2 = cropped.size
        if cw > 900:
            cropped = cropped.resize((900, int(ch2 * 900 / cw)), Image.LANCZOS)
        cropped.save(snippet_path, quality=88)
        return snippet_path
    except Exception:
        return abs_path


def render_math(text: str) -> str:
    """Convert \\[ \\] and \\( \\) LaTeX delimiters to $$ $$ and $ $ so Streamlit's KaTeX renders them."""
    text = re.sub(r'\\\[(.*?)\\\]', r'$$\1$$', text, flags=re.DOTALL)
    text = re.sub(r'\\\((.*?)\\\)', r'$\1$', text, flags=re.DOTALL)
    return text

def render_section_content(text: str):
    """Render section text, pulling out embedded image refs and Mermaid blocks."""
    from config import PROCESSED_DIR
    img_pattern = re.compile(r'!\[([^\]]*)\]\(([^)]+)\)')
    parts = img_pattern.split(text)
    # parts alternates: plain_text, alt, path, plain_text, alt, path, ...
    i = 0
    while i < len(parts):
        chunk = parts[i].strip()
        if chunk:
            st.markdown(render_math(chunk))
        if i + 2 < len(parts):
            alt, rel_path = parts[i + 1], parts[i + 2]
            abs_path = os.path.join(PROCESSED_DIR, rel_path.replace("/", os.sep))
            if os.path.exists(abs_path):
                display_path = smart_crop(abs_path)
                st.image(display_path, caption=alt, use_container_width=False, width=480)
            i += 3
        else:
            i += 1

def rebuild_tree_from_section_store(section_store: dict) -> SectionNode:
    """Reconstruct the skeleton tree (for display) from the persisted flat section store."""
    root = SectionNode(level=0, title="ROOT", content="", breadcrumb="")
    nodes_by_breadcrumb = {"": root}

    def sort_key(item):
        return tuple(int(x) for x in item[0].split("."))

    for section_id, data in sorted(section_store.items(), key=sort_key):
        parent = nodes_by_breadcrumb.get(data.get("parent_breadcrumb") or "", root)
        node = SectionNode(
            level=data["level"],
            title=data["title"],
            content=data["content"],
            breadcrumb=data["breadcrumb"],
            parent=parent,
            section_id=section_id,
        )
        parent.children.append(node)
        nodes_by_breadcrumb[data["breadcrumb"]] = node

    return root

# ── Page config ────────────────────────────────────────────────
st.set_page_config(
    page_title="Handwritten-Hierarchy-RAG",
    page_icon="✍️",
    layout="wide"
)

st.markdown("""
<style>
.breadcrumb {
    background: #1e293b; color: #7dd3fc;
    padding: 6px 12px; border-radius: 6px;
    font-family: monospace; font-size: 13px;
    margin: 4px 0;
}
.section-box {
    background: #0f172a; border-left: 3px solid #3b82f6;
    padding: 10px 14px; border-radius: 4px;
    font-size: 13px; color: #e2e8f0; margin: 6px 0;
}
.score-badge {
    background: #166534; color: #bbf7d0;
    padding: 2px 8px; border-radius: 10px; font-size: 11px;
}
</style>
""", unsafe_allow_html=True)

# ── Session state ───────────────────────────────────────────────
if "ingested" not in st.session_state:
    st.session_state.ingested = False
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "tree_data" not in st.session_state:
    st.session_state.tree_data = None

# Auto-load a previously-built index from disk (avoids re-running the VLM on restart)
if not st.session_state.ingested:
    try:
        store.load()
        if store.section_store:
            st.session_state.tree_data = rebuild_tree_from_section_store(store.section_store)
            st.session_state.ingested = True
    except Exception:
        pass

# ── Header ──────────────────────────────────────────────────────
st.title("✍️ Handwritten-Hierarchy-RAG")
st.caption("Structure-aware RAG for handwritten documents — powered by VLM + Proxy-Pointer architecture")

col_left, col_right = st.columns([1, 2])

# ── LEFT PANEL — Ingestion ──────────────────────────────────────
with col_left:
    st.subheader("📄 Document Ingestion")

    tab1, tab2 = st.tabs(["Upload Image", "Paste Markdown"])

    with tab1:
        uploaded = st.file_uploader(
            "Upload a handwritten/scanned document image or PDF",
            type=["jpg", "jpeg", "png", "webp", "pdf"]
        )
        is_pdf = uploaded is not None and uploaded.name.lower().endswith(".pdf")
        if uploaded and not is_pdf:
            st.image(uploaded, caption="Uploaded document", use_container_width=True)
        elif uploaded and is_pdf:
            st.info(f"📄 PDF selected: **{uploaded.name}**")

        # PDF engine selector (only shown for PDFs when LlamaParse key exists)
        use_llamaparse = False
        if is_pdf and LLAMAPARSE_AVAILABLE:
            engine = st.radio(
                "Processing engine",
                ["LlamaParse (recommended — tables, diagrams, formulas)", "GPT-4o Vision (per page)"],
                index=0,
                horizontal=True,
            )
            use_llamaparse = engine.startswith("LlamaParse")

        if st.button("🔍 Process Document", disabled=not uploaded, use_container_width=True):
            if use_llamaparse:
                spinner_msg = "LlamaParse reading document — tables, diagrams, and handwriting..."
            elif is_pdf:
                spinner_msg = "GPT-4o Vision reading each page..."
            else:
                spinner_msg = "GPT-4o Vision reading handwriting and detecting structure..."

            with st.spinner(spinner_msg):
                with tempfile.NamedTemporaryFile(suffix=f".{uploaded.name.split('.')[-1]}", delete=False) as tmp:
                    tmp.write(uploaded.getbuffer())
                    tmp_path = tmp.name
                try:
                    if use_llamaparse:
                        vlm_result = process_pdf_llamaparse(tmp_path, save_output=True, original_name=uploaded.name)
                    elif is_pdf:
                        vlm_result = process_pdf(tmp_path, save_output=True)
                    else:
                        vlm_result = process_image(tmp_path, save_output=True)
                    markdown = vlm_result["markdown"]
                    root = build_skeleton_tree(markdown)
                    chunks = chunk_document(root, source_doc=uploaded.name)
                    store.build(chunks, root)
                    st.session_state.ingested = True
                    st.session_state.tree_data = root
                    st.session_state.markdown_text = markdown
                    pages_info = f" across {vlm_result.get('pages', '?')} pages" if is_pdf else ""
                    st.success(f"Ingested {len(chunks)} chunks from {len(flatten_sections(root))} sections{pages_info}")
                    if use_llamaparse:
                        from config import PROCESSED_DIR
                        base = os.path.splitext(uploaded.name)[0]
                        md_file = os.path.join(PROCESSED_DIR, f"{base}.md")
                        if os.path.exists(md_file):
                            st.info(f"📄 Structured markdown saved → `data/processed/{base}.md`")
                except Exception as e:
                    st.error(f"Error: {e}")
                    import traceback; traceback.print_exc()
                finally:
                    os.unlink(tmp_path)

    with tab2:
        sample = """# Chapter 1: HR Policies
## 1.1 Leave Policy
All employees are entitled to annual leave as per company policy.
### 1.1.1 Annual Leave
Employees get 21 days per year for the first 4 years of service.
### 1.1.2 Sick Leave
10 paid sick days per calendar year. Certificate required for 3+ days.
## 1.2 Remote Work Policy
Available after the 6-month probation period.
### 1.2.1 Eligibility
No active PIP. No more than 3 attendance issues in previous 3 months.
# Chapter 2: IT Policies
## 2.1 Password Policy
Minimum 12 characters. Must change every 90 days.
## 2.2 VPN Requirements
All remote connections must use the company VPN without exception."""

        md_input = st.text_area("Paste extracted markdown", value=sample, height=300)
        doc_name = st.text_input("Document name", value="test_document")

        if st.button("📥 Ingest Markdown", use_container_width=True):
            with st.spinner("Building skeleton tree and indexing..."):
                try:
                    root = build_skeleton_tree(md_input)
                    chunks = chunk_document(root, source_doc=doc_name)
                    store.build(chunks, root)
                    st.session_state.ingested = True
                    st.session_state.tree_data = root
                    st.session_state.markdown_text = md_input
                    st.success(f"Ingested {len(chunks)} chunks from {len(flatten_sections(root))} sections")
                except Exception as e:
                    st.error(f"Error: {e}")


# ── RIGHT PANEL — Query ─────────────────────────────────────────
with col_right:
    st.subheader("💬 Query the Document")

    if not st.session_state.ingested:
        st.info("Ingest a document first using the left panel.")
    else:
        # Chat history
        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                content = render_math(msg["content"]) if msg["role"] == "assistant" else msg["content"]
                st.markdown(content)
                if msg["role"] == "assistant" and "sources" in msg:
                    with st.expander("📍 Retrieved Sections (Proxy-Pointer)", expanded=True):
                        for s in msg["sources"]:
                            st.markdown(
                                f'<div class="breadcrumb">{s["breadcrumb"]}</div>',
                                unsafe_allow_html=True
                            )
                            render_section_content(s.get("full_section", ""))

        # Input
        query = st.chat_input("Ask anything about the document...")
        if query:
            st.session_state.chat_history.append({"role": "user", "content": query})
            with st.chat_message("user"):
                st.markdown(query)

            with st.chat_message("assistant"):
                with st.spinner("Searching with LLM re-ranking..."):
                    result = ask(query)

                render_section_content(render_math(result["answer"]))

                with st.expander(f"📍 Retrieved from {result['sections_used']} sections (Proxy-Pointer breadcrumbs)", expanded=True):
                    for s in result["sources"]:
                        level_colors = {"1": "#60a5fa", "2": "#34d399", "3": "#f59e0b"}
                        color = level_colors.get(str(s.get("level", "1")), "#94a3b8")
                        st.markdown(
                            f'<div class="breadcrumb" style="border-left: 3px solid {color}">'
                            f'📍 {s["breadcrumb"]} '
                            f'<span class="score-badge">score: {s["score"]}</span></div>',
                            unsafe_allow_html=True
                        )
                        full = s.get("full_section", "")
                        if full:
                            render_section_content(full)

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": result["answer"],
                "sources": result["sources"]
            })

        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()
