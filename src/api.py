import sys
sys.stdout.reconfigure(encoding="utf-8")

import os
import re
import json
import asyncio
import tempfile
import shutil
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

# Add src to path so local imports work
sys.path.insert(0, os.path.dirname(__file__))

from vlm_processor import process_image, process_pdf
from llamaparse_processor import _process_pdf_llamaparse_async
from skeleton_tree import build_skeleton_tree, flatten_sections
from breadcrumb_chunker import chunk_document
from pointer_retriever import HierarchicalVectorStore
from config import PROCESSED_DIR, SECTION_STORE_PATH

app = FastAPI(title="Handwritten-Hierarchy-RAG API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount processed data dir so frontend can fetch images
app.mount("/data", StaticFiles(directory=os.path.join(os.path.dirname(__file__), '..', 'data')), name="data")

store = HierarchicalVectorStore()
_ingested = False

LLAMAPARSE_AVAILABLE = bool(os.getenv("LLAMA_CLOUD_API_KEY"))


def _section_tree_json(root) -> list:
    """Serialise the skeleton tree as a JSON-friendly list of nodes."""
    def recurse(node):
        return {
            "title":      node.title,
            "level":      node.level,
            "breadcrumb": node.breadcrumb,
            "children":   [recurse(c) for c in node.children],
        }
    return [recurse(c) for c in root.children]


def _do_ingest(markdown: str, source_name: str):
    global _ingested
    root   = build_skeleton_tree(markdown)
    chunks = chunk_document(root, source_doc=source_name)
    store.build(chunks, root)
    _ingested = True
    return root, chunks


# ── UI ────────────────────────────────────────────────────────────────────────

UI_PATH = os.path.join(os.path.dirname(__file__), '..', 'ui.html')

@app.get("/", response_class=HTMLResponse)
def index():
    with open(UI_PATH, encoding='utf-8') as f:
        return f.read()


# ── Status ────────────────────────────────────────────────────────────────────

@app.get("/api/status")
def status():
    loaded = _ingested or bool(store.section_store)
    return {
        "loaded":            loaded,
        "sections":          len(store.section_store),
        "llamaparse_available": LLAMAPARSE_AVAILABLE,
    }


# ── Ingest — file upload ───────────────────────────────────────────────────────

@app.post("/api/ingest")
async def ingest_file(
    file:   UploadFile = File(...),
    engine: str        = Form("auto"),   # "auto" | "llamaparse" | "gpt4o"
):
    global _ingested
    suffix = Path(file.filename).suffix.lower()
    is_pdf = suffix == ".pdf"

    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    try:
        if is_pdf and (engine == "llamaparse" or (engine == "auto" and LLAMAPARSE_AVAILABLE)):
            vlm_result = await _process_pdf_llamaparse_async(tmp_path, True, file.filename)
        elif is_pdf:
            vlm_result = await asyncio.to_thread(process_pdf, tmp_path, True)
        else:
            vlm_result = await asyncio.to_thread(process_image, tmp_path, True)

        root, chunks = _do_ingest(vlm_result["markdown"], file.filename)

        return {
            "ok":       True,
            "sections": len(flatten_sections(root)),
            "chunks":   len(chunks),
            "pages":    vlm_result.get("pages", 1),
            "tree":     _section_tree_json(root),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        os.unlink(tmp_path)


# ── Ingest — raw markdown ──────────────────────────────────────────────────────

class MarkdownPayload(BaseModel):
    text: str
    name: Optional[str] = "document"

@app.post("/api/ingest/markdown")
def ingest_markdown(payload: MarkdownPayload):
    try:
        root, chunks = _do_ingest(payload.text, payload.name)
        return {
            "ok":       True,
            "sections": len(flatten_sections(root)),
            "chunks":   len(chunks),
            "tree":     _section_tree_json(root),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ── Query ─────────────────────────────────────────────────────────────────────

class QueryPayload(BaseModel):
    question: str
    top_k:    Optional[int] = 5

_img_ref = re.compile(r'!\[[^\]]*\]\([^)]+\)')

@app.post("/api/query")
def query(payload: QueryPayload):
    if not (_ingested or store.section_store):
        # Try auto-loading a persisted index
        try:
            store.load()
        except Exception:
            raise HTTPException(status_code=400, detail="No document ingested yet.")

    results = store.search(payload.question, top_k=payload.top_k)
    if not results:
        return {"answer": "No relevant sections found.", "sources": [], "sections_used": 0}

    from groq import Groq
    llm = Groq(api_key=os.getenv("GROQ_API_KEY"))

    context_parts = []
    for r in results:
        clean = _img_ref.sub('', r['full_section'])
        context_parts.append(f"[Source: {r['source']} | Path: {r['breadcrumb']}]\n{clean}")
    context = "\n\n---\n\n".join(context_parts)

    prompt = f"""You are an expert assistant answering questions from structured documents.
You have been given relevant sections from a document, each with its full hierarchical path.
Always include the document path (breadcrumb) in your answer.

Context:
{context}

Question: {payload.question}

Answer clearly and include the document path for each piece of information."""

    response = llm.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        max_tokens=800,
    )
    answer = response.choices[0].message.content.strip()

    sources = [{
        "breadcrumb":   r["breadcrumb"],
        "source":       r["source"],
        "score":        r["score"],
        "level":        r.get("level", "1"),
        "full_section": r.get("full_section", ""),
    } for r in results]

    # Pull every figure out of the retrieved sections so the UI can show the
    # diagram inline with the answer (deduped, best-scoring section first).
    images = []
    seen_rel = set()
    for r in results:
        for m in _img_ref.finditer(r.get("full_section", "")):
            alt, rel = re.match(r'!\[([^\]]*)\]\(([^)]+)\)', m.group(0)).groups()
            if rel in seen_rel:
                continue
            seen_rel.add(rel)
            images.append({"rel": rel, "alt": alt, "breadcrumb": r["breadcrumb"]})

    return {"answer": answer, "sources": sources, "images": images,
            "sections_used": len(results)}


# ── Snippet (exact figure crop) ───────────────────────────────────────────────
#
# Figures are now pixel-exact crops produced by LlamaParse's layout detector
# (see llamaparse_processor.py), so there is nothing to "find" or guess at — we
# just serve the crop, downscaling only if it is very large.

_MAX_DISPLAY_W = 1000

def _display_image(abs_path: str) -> str:
    try:
        from PIL import Image
        with Image.open(abs_path) as probe:
            w, _ = probe.size
        if w <= _MAX_DISPLAY_W:
            return abs_path
        disp_path = abs_path.rsplit('.', 1)[0] + '.disp.jpg'
        if os.path.exists(disp_path) and os.path.getmtime(disp_path) >= os.path.getmtime(abs_path):
            return disp_path
        img = Image.open(abs_path).convert('RGB')
        w, h = img.size
        img = img.resize((_MAX_DISPLAY_W, int(h * _MAX_DISPLAY_W / w)), Image.LANCZOS)
        img.save(disp_path, quality=90)
        return disp_path
    except Exception:
        return abs_path


@app.get("/api/snippet/{img_path:path}")
def snippet(img_path: str):
    abs_path = os.path.join(PROCESSED_DIR, img_path.replace("/", os.sep))
    if not os.path.exists(abs_path):
        raise HTTPException(status_code=404, detail="Image not found")
    return FileResponse(_display_image(abs_path), media_type="image/jpeg")


# ── Reset ─────────────────────────────────────────────────────────────────────

@app.delete("/api/reset")
def reset():
    global _ingested
    store.section_store = {}
    store.collection    = None
    _ingested = False
    return {"ok": True}


# ── Dev entry point ───────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
