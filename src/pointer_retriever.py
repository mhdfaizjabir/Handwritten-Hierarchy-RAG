import sys
sys.stdout.reconfigure(encoding="utf-8")

import os
os.environ["USE_TF"] = "0"
os.environ["USE_TORCH"] = "1"

import re
import json
import chromadb
from sentence_transformers import SentenceTransformer
from skeleton_tree import SectionNode, flatten_sections

from config import EMBEDDING_MODEL, CHROMA_PATH, SECTION_STORE_PATH, TOP_K, BROAD_K, OPENAI_MODEL, ENV_PATH


class HierarchicalVectorStore:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        self.client = chromadb.PersistentClient(path=CHROMA_PATH)
        self.collection = None
        self.section_store: dict = {}

    def build(self, chunks: list, root: SectionNode, collection_name="hierarchy_docs"):
        self._build_section_store(root)

        try:
            self.client.delete_collection(collection_name)
        except Exception:
            pass
        self.collection = self.client.create_collection(collection_name)

        texts = [c["text"] for c in chunks]
        embeddings = self.model.encode(texts, show_progress_bar=True).tolist()

        ids = [f"{c['source']}_{c['section_id']}_{c['chunk_index']}" for c in chunks]
        metadatas = [{
            "source":            c["source"],
            "section_id":        c["section_id"],
            "breadcrumb":        c["breadcrumb"],
            "title":             c["title"],
            "level":             str(c["level"]),
            "parent_title":      c["parent_title"] or "",
            "parent_breadcrumb": c["parent_breadcrumb"] or "",
        } for c in chunks]

        self.collection.add(embeddings=embeddings, documents=texts,
                            metadatas=metadatas, ids=ids)

        os.makedirs(os.path.dirname(SECTION_STORE_PATH), exist_ok=True)
        with open(SECTION_STORE_PATH, "w", encoding="utf-8") as f:
            json.dump(self.section_store, f, indent=2, ensure_ascii=False)

        print(f"Indexed {len(chunks)} chunks | {len(self.section_store)} sections stored")

    def load(self, collection_name="hierarchy_docs"):
        self.collection = self.client.get_collection(collection_name)
        with open(SECTION_STORE_PATH, "r", encoding="utf-8") as f:
            self.section_store = json.load(f)
        print(f"Loaded: {self.collection.count()} chunks, {len(self.section_store)} sections")

    def _build_section_store(self, root: SectionNode):
        for section in flatten_sections(root):
            self.section_store[section.section_id] = {
                "title":             section.title,
                "breadcrumb":        section.breadcrumb,
                "level":             section.level,
                "content":           section.content,
                "full_section":      section.full_section_with_children(),
                "parent_breadcrumb": section.parent.breadcrumb if section.parent and section.parent.level > 0 else None,
            }

    _VISUAL_INTENT = re.compile(
        r'\b(diagram|figure|fig\.?|image|picture|photo|illustration|sketch|'
        r'table|chart|graph|plot|flowchart|schematic|block\s+diagram|'
        r'draw|drawing|visual|show\s+me|depict)\b', re.IGNORECASE)

    def search(self, query: str, top_k: int = 5, broad_k: int = 50) -> list:
        """
        Two-stage retrieval (Proxy-Pointer style):
        1. Broad recall: retrieve broad_k candidates from ChromaDB
        2. LLM re-ranking: LLM picks the best top_k from candidates
        When the query asks for a diagram/table/image, sections that actually
        contain a figure are boosted and guaranteed a slot in the results.
        """
        if self.collection is None:
            self.load()

        wants_figure = bool(self._VISUAL_INTENT.search(query))

        from groq import Groq
        from dotenv import load_dotenv
        load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))
        llm = Groq(api_key=os.getenv("GROQ_API_KEY"))

        # Stage 1 — broad vector recall
        actual_broad_k = min(broad_k, self.collection.count())
        query_embedding = self.model.encode(query).tolist()
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=actual_broad_k,
            include=["documents", "metadatas", "distances"]
        )

        # Deduplicate by section
        candidates = []
        seen_sections = set()
        for doc, meta, dist in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ):
            section_id = meta["section_id"]
            if section_id in seen_sections:
                continue
            seen_sections.add(section_id)

            section_data = self.section_store.get(section_id, {})
            full_section = section_data.get("full_section", doc)
            candidates.append({
                "breadcrumb":        meta["breadcrumb"],
                "title":             meta["title"],
                "level":             meta["level"],
                "parent_breadcrumb": meta["parent_breadcrumb"],
                "full_section":      full_section,
                "has_figure":        "![" in full_section,
                "section_id":        section_id,
                "source":            meta["source"],
                "score":             round(1 - dist, 4),
            })

        # When the user asked for a visual, boost sections that actually contain
        # one so they survive the cut and rise to the top.
        if wants_figure:
            for c in candidates:
                if c["has_figure"]:
                    c["score"] = round(min(1.0, c["score"] + 0.15), 4)
            candidates.sort(key=lambda c: c["score"], reverse=True)

        if len(candidates) <= top_k:
            return candidates

        # Stage 2 — LLM re-ranking
        candidate_list = "\n\n".join(
            f"[{i+1}] Path: {c['breadcrumb']}"
            + (" [CONTAINS A FIGURE]" if c["has_figure"] else "")
            + f"\nContent: {c['full_section'][:300]}..."
            for i, c in enumerate(candidates)
        )
        figure_hint = (
            "\nThe user is asking for a diagram/figure/table — strongly prefer "
            "sections marked [CONTAINS A FIGURE].\n" if wants_figure else "")
        prompt = f"""You are a document retrieval expert.
Given a user query and a list of document sections, select the {top_k} most relevant sections.
{figure_hint}
Query: {query}

Candidate Sections:
{candidate_list}

Return ONLY a JSON array of the section numbers (1-based) in order of relevance.
Example: [3, 1, 7, 2, 5]
Return ONLY the JSON array, nothing else."""

        response = llm.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=100
        )

        raw = response.choices[0].message.content.strip()
        match = re.search(r'\[[\d,\s]+\]', raw)
        reranked = []
        if match:
            indices = json.loads(match.group())
            for idx in indices[:top_k]:
                if 1 <= idx <= len(candidates):
                    reranked.append(candidates[idx - 1])
        if not reranked:
            reranked = candidates[:top_k]

        # Guarantee a figure makes it in when the user asked for one.
        if wants_figure and not any(c["has_figure"] for c in reranked):
            fig = next((c for c in candidates if c["has_figure"]), None)
            if fig:
                reranked = reranked[:max(0, top_k - 1)] + [fig]

        return reranked


if __name__ == "__main__":
    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from skeleton_tree import build_skeleton_tree
    from breadcrumb_chunker import chunk_document
    from config import SAMPLES_DIR

    with open(os.path.join(SAMPLES_DIR, "sample_policy.md"), "r", encoding="utf-8") as f:
        markdown = f.read()

    root = build_skeleton_tree(markdown)
    chunks = chunk_document(root, source_doc="sample_policy")

    store = HierarchicalVectorStore()
    store.build(chunks, root)

    print("\n=== SEARCH TEST ===\n")
    for query in ["How many sick days do I get?",
                  "What are the requirements for remote work?",
                  "What is the password policy?"]:
        print(f"Query: {query}")
        for r in store.search(query, top_k=3)[:2]:
            print(f"  >> Found in: {r['breadcrumb']}  (score: {r['score']})")
            print(f"     {r['full_section'][:120]}...")
            if r['parent_breadcrumb']:
                print(f"     Parent context: {r['parent_breadcrumb']}")
        print()
