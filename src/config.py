import os

BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR     = os.path.join(BASE_DIR, "src")
DATA_DIR    = os.path.join(BASE_DIR, "data")
RAW_DIR     = os.path.join(DATA_DIR, "raw")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")
SAMPLES_DIR = os.path.join(DATA_DIR, "samples")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
CHROMA_PATH = os.path.join(DATA_DIR, "chroma_db")
SECTION_STORE_PATH = os.path.join(DATA_DIR, "section_store.json")
ENV_PATH    = os.path.join(BASE_DIR, ".env")

EMBEDDING_MODEL  = "paraphrase-multilingual-MiniLM-L12-v2"
GROQ_CHAT_MODEL  = "llama-3.3-70b-versatile"
GROQ_VISION_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"
# Legacy names kept so old imports don't break
OPENAI_MODEL     = GROQ_CHAT_MODEL
VLM_MODEL        = GROQ_VISION_MODEL
CHUNK_SIZE       = 600
CHUNK_OVERLAP    = 100
BROAD_K          = 50
TOP_K            = 5

NOISE_TITLES = {"table of contents", "contents", "glossary",
                "index", "references", "bibliography", "appendix"}

for d in [RAW_DIR, PROCESSED_DIR, SAMPLES_DIR, RESULTS_DIR, CHROMA_PATH]:
    os.makedirs(d, exist_ok=True)
