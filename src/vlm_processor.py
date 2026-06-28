"""
VLM Processor
Sends a handwritten/scanned document image to GPT-4o Vision.
Returns structured markdown with heading hierarchy preserved.
"""

import os
import base64
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a document structure extraction expert.
You will be given an image of a handwritten or scanned document.

Your job:
1. Read ALL the text carefully (handle messy handwriting)
2. Detect the heading hierarchy from visual cues:
   - Large/underlined/bold text = Heading level 1 (#)
   - Medium/numbered text = Heading level 2 (##)
   - Small indented/sub-numbered text = Heading level 3 (###)
   - Regular body text = plain paragraph
3. Output the document as clean Markdown preserving the exact hierarchy

Rules:
- Use # for main headings, ## for sub-headings, ### for sub-sub-headings
- Do NOT invent or add content — only transcribe what is written
- Preserve numbering if present (e.g. 1.1, 1.2.3)
- If text is unclear, write [unclear] rather than guessing
- Output ONLY the markdown, no explanation

Example output format:
# Chapter 1: Introduction
## 1.1 Background
Some body text here about the background.
## 1.2 Objectives
### 1.2.1 Primary Objective
Detailed objective text here.
"""

def image_to_base64(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def get_image_media_type(image_path: str) -> str:
    ext = image_path.lower().split(".")[-1]
    mapping = {"jpg": "image/jpeg", "jpeg": "image/jpeg",
               "png": "image/png", "webp": "image/webp", "gif": "image/gif"}
    return mapping.get(ext, "image/jpeg")

def process_image(image_path: str, save_output: bool = True) -> dict:
    """
    Process a single document image through GPT-4o Vision.
    Returns dict with markdown text and metadata.
    """
    print(f"Processing: {image_path}")

    image_b64 = image_to_base64(image_path)
    media_type = get_image_media_type(image_path)

    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{media_type};base64,{image_b64}"
                        }
                    },
                    {
                        "type": "text",
                        "text": "Extract the full document structure as markdown, preserving all heading levels."
                    }
                ]
            }
        ],
        max_tokens=4096,
        temperature=0
    )

    markdown_text = response.choices[0].message.content.strip()

    result = {
        "source_image": os.path.basename(image_path),
        "markdown": markdown_text,
        "tokens_used": response.usage.total_tokens
    }

    if save_output:
        out_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
        base_name = os.path.splitext(os.path.basename(image_path))[0]
        out_path = os.path.join(out_dir, f"{base_name}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"  Saved: {out_path}")

    print(f"  Tokens used: {result['tokens_used']}")
    print(f"  Extracted {len(markdown_text.splitlines())} lines")
    return result


def process_pdf(pdf_path: str, save_output: bool = True) -> dict:
    """
    Render each page of a PDF to an image, run it through GPT-4o Vision,
    and concatenate the per-page markdown into one document.
    """
    import fitz  # PyMuPDF
    import tempfile

    print(f"Processing PDF: {pdf_path}")
    doc = fitz.open(pdf_path)

    page_markdowns = []
    total_tokens = 0
    for i, page in enumerate(doc, start=1):
        print(f"  Rendering page {i}/{len(doc)}...")
        pix = page.get_pixmap(dpi=200)

        fd, tmp_path = tempfile.mkstemp(suffix=".png")
        os.close(fd)
        try:
            pix.save(tmp_path)
            page_result = process_image(tmp_path, save_output=False)
        finally:
            os.unlink(tmp_path)

        page_markdowns.append(page_result["markdown"])
        total_tokens += page_result["tokens_used"]

    doc.close()
    markdown_text = "\n\n".join(page_markdowns)

    result = {
        "source_pdf": os.path.basename(pdf_path),
        "markdown": markdown_text,
        "tokens_used": total_tokens,
        "pages": len(page_markdowns),
    }

    if save_output:
        out_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        out_path = os.path.join(out_dir, f"{base_name}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"  Saved: {out_path}")

    print(f"  Total tokens used: {result['tokens_used']}")
    print(f"  Extracted {len(markdown_text.splitlines())} lines from {result['pages']} pages")
    return result


def process_folder(folder_path: str) -> list:
    """Process all images in a folder."""
    supported = {".jpg", ".jpeg", ".png", ".webp"}
    images = [f for f in os.listdir(folder_path)
              if os.path.splitext(f)[1].lower() in supported]

    if not images:
        print(f"No images found in {folder_path}")
        return []

    print(f"Found {len(images)} images to process\n")
    results = []
    for img in sorted(images):
        result = process_image(os.path.join(folder_path, img))
        results.append(result)
        print()

    return results


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python vlm_processor.py <image_path_or_folder>")
        print("Example: python vlm_processor.py ../data/raw/page1.jpg")
        sys.exit(1)

    target = sys.argv[1]
    if os.path.isdir(target):
        process_folder(target)
    else:
        result = process_image(target)
        print("\n--- Extracted Markdown ---")
        print(result["markdown"])
