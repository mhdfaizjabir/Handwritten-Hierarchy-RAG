import sys
sys.stdout.reconfigure(encoding="utf-8")

import os
import json
from groq import Groq
from dotenv import load_dotenv
from config import ENV_PATH, GROQ_CHAT_MODEL, NOISE_TITLES

load_dotenv(dotenv_path=ENV_PATH)
_client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def detect_noise_sections_llm(section_titles: list[str]) -> set[str]:
    """
    Send section titles to Groq and ask which ones are noise.
    Returns a set of titles that should be skipped during chunking.
    Falls back to hardcoded NOISE_TITLES if LLM fails.
    """
    if not section_titles:
        return set()

    titles_list = "\n".join(f"- {t}" for t in section_titles)

    prompt = f"""You are a document indexing expert.
Below is a list of section titles from a document.
Identify which titles are NOISE — meaning they contain no useful searchable content and would pollute a search index.

Noise categories:
1. Table of contents / Contents / TOC
2. Acknowledgments / Foreword / Preface / Note of Thanks
3. Glossary / Abbreviations / Acronyms
4. References / Bibliography / Citations
5. Executive Summary (paraphrases everything, matches all queries)
6. Index / Appendix headers with no real content

Section titles:
{titles_list}

Return ONLY a JSON array of the exact titles that are noise.
Example: ["Table of Contents", "Acknowledgments", "References"]
If none are noise, return: []
Return ONLY the JSON array, nothing else."""

    try:
        response = _client.chat.completions.create(
            model=GROQ_CHAT_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=300
        )
        raw = response.choices[0].message.content.strip()
        noise_list = json.loads(raw)
        noise_set = set(t.lower().strip() for t in noise_list)
        print(f"  LLM noise filter: {len(noise_set)} sections flagged as noise")
        return noise_set
    except Exception as e:
        print(f"  LLM noise filter failed ({e}), using hardcoded fallback")
        return NOISE_TITLES


def build_noise_set(root) -> set[str]:
    """Build noise set from a skeleton tree root using LLM detection."""
    from skeleton_tree import flatten_sections
    sections = flatten_sections(root)
    titles = [s.title for s in sections]
    return detect_noise_sections_llm(titles)


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(__file__))
    from skeleton_tree import build_skeleton_tree
    from config import SAMPLES_DIR

    with open(os.path.join(SAMPLES_DIR, "sample_policy.md"), "r", encoding="utf-8") as f:
        markdown = f.read()

    root = build_skeleton_tree(markdown)
    noise = build_noise_set(root)
    print(f"\nNoise sections: {noise if noise else 'None detected'}")
