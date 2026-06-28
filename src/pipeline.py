import sys
sys.stdout.reconfigure(encoding="utf-8")

import os
import re
import json
from groq import Groq
from dotenv import load_dotenv

from vlm_processor import process_image
from skeleton_tree import build_skeleton_tree
from breadcrumb_chunker import chunk_document
from pointer_retriever import HierarchicalVectorStore

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
store = HierarchicalVectorStore()


def ingest_image(image_path: str):
    """Full ingestion: image -> VLM -> skeleton tree -> chunks -> vector store."""
    print(f"\n[1] VLM Processing: {image_path}")
    vlm_result = process_image(image_path, save_output=True)
    markdown = vlm_result["markdown"]

    print("\n[2] Building Skeleton Tree...")
    root = build_skeleton_tree(markdown)

    print("\n[3] Chunking with Breadcrumbs...")
    source_name = os.path.basename(image_path)
    chunks = chunk_document(root, source_doc=source_name)

    print("\n[4] Indexing into Vector Store...")
    store.build(chunks, root)

    print("\nIngestion complete.")
    return root, chunks


def ingest_markdown(markdown_text: str, source_name: str = "document"):
    """Ingest directly from markdown (skip VLM — for testing)."""
    print(f"\n[1] Building Skeleton Tree from markdown...")
    root = build_skeleton_tree(markdown_text)

    print("\n[2] Chunking with Breadcrumbs...")
    chunks = chunk_document(root, source_doc=source_name)

    print("\n[3] Indexing into Vector Store...")
    store.build(chunks, root)

    print("\nIngestion complete.")
    return root, chunks


def ask(question: str, top_k: int = 5) -> dict:
    """Query the system — returns answer with full hierarchical context."""
    results = store.search(question, top_k=top_k)

    if not results:
        return {"answer": "No relevant sections found.", "sources": []}

    # Build context from full sections (Proxy-Pointer style)
    # Strip image refs — they are local file paths, not useful text for the LLM
    _img_ref = re.compile(r'!\[[^\]]*\]\([^)]+\)')
    context_parts = []
    for r in results:
        clean_section = _img_ref.sub('', r['full_section'])
        context_parts.append(
            f"[Source: {r['source']} | Path: {r['breadcrumb']}]\n{clean_section}"
        )
    context = "\n\n---\n\n".join(context_parts)

    prompt = f"""You are an expert assistant answering questions from structured documents.
You have been given relevant sections from a document, each with its full hierarchical path.

Always include the document path (breadcrumb) in your answer so the user knows exactly
where in the document the information comes from.

Context:
{context}

Question: {question}

Answer clearly and include the document path for each piece of information."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        max_tokens=800
    )

    answer = response.choices[0].message.content.strip()

    sources = [{
        "breadcrumb":   r["breadcrumb"],
        "source":       r["source"],
        "score":        r["score"],
        "level":        r.get("level", "1"),
        "full_section": r.get("full_section", ""),
    } for r in results]

    return {
        "answer": answer,
        "sources": sources,
        "sections_used": len(results)
    }


if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    from config import SAMPLES_DIR

    sample_path = os.path.join(SAMPLES_DIR, "sample_policy.md")
    with open(sample_path, "r", encoding="utf-8") as f:
        sample_markdown = f.read()

    ingest_markdown(sample_markdown, source_name="sample_policy")

    print("\n" + "="*60)
    print("HIERARCHICAL RAG — QUERY TEST")
    print("="*60)

    questions = [
        "How many sick days do I get and what happens if I exceed the limit?",
        "What do I need to be eligible for remote work?",
        "What are the password requirements?",
    ]

    for q in questions:
        print(f"\nQ: {q}")
        result = ask(q)
        print(f"A: {result['answer']}")
        print(f"\nSources:")
        for s in result["sources"]:
            print(f"  >> {s['breadcrumb']}  (score: {s['score']})")
        print("-" * 60)
