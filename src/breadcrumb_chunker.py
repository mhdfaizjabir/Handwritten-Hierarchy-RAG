import sys
sys.stdout.reconfigure(encoding="utf-8")

from skeleton_tree import SectionNode, flatten_sections
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP

_splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
)

# Populated at runtime by chunk_document via LLM noise filter
_noise_set: set = set()


def chunk_section(node: SectionNode, source_doc: str) -> list:
    if not node.content.strip() or node.title.lower().strip() in _noise_set:
        return []

    raw_chunks = _splitter.split_text(node.content)
    chunks = []

    for i, chunk_text in enumerate(raw_chunks):
        breadcrumb_prefix = f"[{node.breadcrumb}]\n"
        embedded_text = breadcrumb_prefix + chunk_text

        chunks.append({
            "text":              embedded_text,
            "raw_content":       chunk_text,
            "breadcrumb":        node.breadcrumb,
            "section_id":        node.section_id,
            "title":             node.title,
            "level":             node.level,
            "source":            source_doc,
            "chunk_index":       i,
            "parent_title":      node.parent.title if node.parent and node.parent.level > 0 else None,
            "parent_breadcrumb": node.parent.breadcrumb if node.parent and node.parent.level > 0 else None,
        })

    return chunks


def chunk_document(root: SectionNode, source_doc: str, use_llm_noise: bool = True) -> list:
    global _noise_set

    # Smart noise detection — LLM or hardcoded fallback
    if use_llm_noise:
        from noise_filter import build_noise_set
        _noise_set = build_noise_set(root)
    else:
        from config import NOISE_TITLES
        _noise_set = NOISE_TITLES

    all_sections = flatten_sections(root)
    all_chunks = []

    for section in all_sections:
        section_chunks = chunk_section(section, source_doc)
        all_chunks.extend(section_chunks)

    skipped = len([s for s in all_sections if s.title.lower().strip() in _noise_set])
    print(f"Sections: {len(all_sections)}  |  Noise skipped: {skipped}  |  Chunks: {len(all_chunks)}")
    return all_chunks


if __name__ == "__main__":
    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from skeleton_tree import build_skeleton_tree
    from config import SAMPLES_DIR

    with open(os.path.join(SAMPLES_DIR, "sample_policy.md"), "r", encoding="utf-8") as f:
        markdown = f.read()

    root = build_skeleton_tree(markdown)
    chunks = chunk_document(root, source_doc="sample_policy")

    print("\n=== CHUNKS PREVIEW ===\n")
    for c in chunks:
        print(f"Breadcrumb : {c['breadcrumb']}")
        print(f"Embedded   : {c['text'][:120]}...")
        print()
