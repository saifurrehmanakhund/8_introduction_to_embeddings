# Introduction to Embeddings (Local LLM)

Hands-on tutorial project for learning embeddings with a local LLM stack.

## Attribution

The datasets and baseline code examples in this folder are from DataCamp's course Introduction to Embeddings with OpenAI.

This repository adapts those examples for local execution with Ollama and ChromaDB so students can learn the same core concepts without relying on hosted OpenAI APIs.

This folder teaches how to:

- Generate embeddings with Ollama.
- Compare vectors using cosine similarity.
- Build simple recommendation and classification systems.
- Store and query vectors in ChromaDB.

## What You Will Learn

1. Embeddings fundamentals from product text.
2. Content-based recommendation from user history.
3. Label classification with nearest-neighbor matching.
4. Vector database workflows (create, add, query, upsert, filter).

## Project Structure

- `1_embeddings.ipynb`: Embedding basics and semantic search.
- `2_recommedation_system.ipynb`: Product recommendation with embedding averages.
- `3_classification.ipynb`: Sentiment-style classification via embedding similarity.
- `4_vector_db.ipynb`: ChromaDB + Ollama embedding integration.
- `datasets/products.json`: Product catalog data for embedding examples.
- `datasets/netflix_titles_1000.csv`: Dataset used for vector DB indexing and retrieval.
- `main.py`: Tiny entry script that explains how to run the tutorial.

## Requirements

- Python 3.12
- Ollama installed and running locally
- An embedding-capable model in Ollama, for example:

  - `nomic-embed-text`

The notebooks are configured for a local Ollama server at:

- `http://localhost:11434`

## Setup

1. Create and sync dependencies (using `uv`):

```bash
uv sync
```

2. Start Ollama in another terminal (if not already running):

```bash
ollama serve
```

3. Pull an embedding model (first time only):

```bash
ollama pull nomic-embed-text
```

4. Launch Jupyter:

```bash
uv run jupyter lab
```

## Suggested Learning Path

Run notebooks in this order:

1. `1_embeddings.ipynb`
2. `2_recommedation_system.ipynb`
3. `3_classification.ipynb`
4. `4_vector_db.ipynb`

Tip: Execute cells from top to bottom in each notebook so helper functions and variables are defined before use.

## Notes for Students

- Most examples use cosine distance, where lower distance means higher semantic similarity.
- Embedding quality depends on model choice and how you construct text inputs.
- Include useful context (title, category, features) in text for better retrieval.
- For reproducible experiments, keep your model and prompt style consistent.

## Troubleshooting

- If you see connection errors: check that Ollama is running.
- If embedding calls fail: verify the model exists (`ollama list`).
- If Chroma collection creation fails in `4_vector_db.ipynb`:
  - use `get_collection(...)` when the collection already exists, or
    - delete and recreate the collection.

## Quick Check

You can run the helper script to print a quick project summary:

```bash
uv run python main.py
```
