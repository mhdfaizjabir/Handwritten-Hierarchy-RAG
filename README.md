# Handwritten Hierarchy RAG

Handwritten Hierarchy RAG is a document question-answering system for handwritten notes, scanned PDFs, diagrams, tables, and structured study material. It converts messy visual documents into hierarchical markdown, builds a section tree, chunks content with breadcrumb context, and retrieves answers with the exact document path preserved.

## Why This Project

Most document chatbots split a file into flat chunks. That works for simple text, but it loses the structure that makes notes and technical documents understandable.

For example, a paragraph under:

```text
Machine Learning > Neural Networks > Activation Functions
```

should not be treated the same as an isolated text block. The heading, parent section, nearby diagram, and table context matter.

This project solves that by using hierarchical RAG. It keeps the structure of the document alive during retrieval and answer generation.

## Features

- Upload handwritten notes, scanned PDFs, or markdown content.
- Convert visual documents into structured markdown using a vision-language model.
- Build a skeleton tree from headings and nested sections.
- Add breadcrumb paths to every chunk before embedding.
- Store and search document chunks using ChromaDB.
- Retrieve full sections instead of tiny isolated snippets.
- Re-rank broad search results with an LLM for better relevance.
- Prioritize diagrams, tables, and figures when the user asks visual questions.
- Return answers with source breadcrumbs so users know exactly where the information came from.
- Includes a FastAPI backend and a React/Vite frontend.

## Architecture

```text
Document / Image / PDF
        |
        v
VLM or LlamaParse extraction
        |
        v
Structured markdown
        |
        v
Skeleton tree
        |
        v
Breadcrumb chunking
        |
        v
Embeddings + ChromaDB
        |
        v
Pointer-style retrieval + LLM re-ranking
        |
        v
Answer with source path and visual references
```

## Core Ideas

### Skeleton Tree

The skeleton tree represents the hierarchy of the document. It captures headings, subheadings, parent-child relationships, section IDs, and full section content.

Example:

```text
ROOT
  Machine Learning
    Supervised Learning
    Neural Networks
      Activation Functions
```

### Breadcrumb Chunking

Each chunk is embedded with its breadcrumb path.

Instead of embedding only:

```text
Sigmoid maps values between 0 and 1.
```

the system embeds:

```text
[Machine Learning > Neural Networks > Activation Functions]
Sigmoid maps values between 0 and 1.
```

This gives the retriever stronger context and improves answer grounding.

### Pointer-Style Retrieval

The system first performs broad vector recall, then deduplicates by section and re-ranks candidate sections using an LLM. Instead of answering from disconnected fragments, it retrieves the full relevant section with its hierarchy.

### Visual-Aware Retrieval

If a user asks for a diagram, graph, table, figure, or flowchart, the retriever boosts sections that contain visual references. This helps the app return both the answer and the related image crop when available.

## Tech Stack

- Python
- FastAPI
- ChromaDB
- Sentence Transformers
- Groq LLM API
- LlamaParse support for PDF layout extraction
- React
- Vite
- Tailwind CSS

## Project Structure

```text
Handwritten-Hierarchy-RAG/
  src/
    api.py                  # FastAPI app and API routes
    pipeline.py             # End-to-end ingestion and query flow
    vlm_processor.py        # Image/PDF processing through VLM
    llamaparse_processor.py # Optional LlamaParse PDF processing
    skeleton_tree.py        # Builds the document hierarchy
    breadcrumb_chunker.py   # Creates breadcrumb-aware chunks
    pointer_retriever.py    # Vector search, re-ranking, and retrieval
    noise_filter.py         # Filters noisy sections
    config.py               # Paths and model settings
  frontend/
    src/                    # React frontend
  data/
    samples/                # Sample markdown content
    processed/              # Processed sample outputs
  requirements.txt
  start.ps1
  ui.html
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/mhdfaizjabir/Handwritten-Hierarchy-RAG.git
cd Handwritten-Hierarchy-RAG
```

### 2. Create a Python environment

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Add environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
LLAMA_CLOUD_API_KEY=your_llamaparse_api_key_optional
```

`LLAMA_CLOUD_API_KEY` is optional. If it is available, PDFs can be processed with LlamaParse.

### 4. Install frontend dependencies

```bash
cd frontend
npm install
cd ..
```

## Running the App

On Windows, run:

```powershell
.\start.ps1
```

This starts:

```text
Backend:  http://localhost:8000
Frontend: http://localhost:5173
```

You can also run the backend manually:

```bash
cd src
python api.py
```

And the frontend manually:

```bash
cd frontend
npm run dev
```

## API Overview

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/status` | Check whether a document is loaded |
| `POST` | `/api/ingest` | Upload and ingest an image or PDF |
| `POST` | `/api/ingest/markdown` | Ingest raw markdown text |
| `POST` | `/api/query` | Ask a question over the ingested document |
| `GET` | `/api/snippet/{img_path}` | Fetch processed visual snippets |
| `DELETE` | `/api/reset` | Reset the loaded document state |

## Example Use Case

A user uploads handwritten machine learning notes. The system extracts the content, detects headings, builds a hierarchy, and stores each section with breadcrumbs.

When the user asks:

```text
Explain the activation function diagram.
```

the system retrieves the relevant neural network section, prioritizes visual content, and answers with the exact path:

```text
Machine Learning > Neural Networks > Activation Functions
```

This saves time because the user does not need to manually search through pages of handwritten notes.

## Demo Story

People often have important knowledge trapped inside handwritten notes, scanned PDFs, and complex diagrams. Searching manually wastes time, and ordinary RAG systems often lose the structure of the document.

Handwritten Hierarchy RAG keeps that structure. It reads the document, builds a skeleton tree, adds breadcrumb context to each chunk, and retrieves answers using the full hierarchy.

The result is a smarter document assistant that can answer questions from messy notes while showing exactly where the answer came from.

## Future Improvements

- Multi-document indexing.
- User authentication.
- Better diagram-to-answer grounding.
- Persistent project workspaces.
- Deployment-ready configuration.

## Author

Built by [Mohammad Faiz Jabir](https://github.com/mhdfaizjabir).
