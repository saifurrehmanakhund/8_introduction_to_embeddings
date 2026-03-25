"""Entry point for a local embeddings tutorial workspace.

Running this script prints a short study guide for students.
"""


def main() -> None:
    """Print a quick orientation message for students."""
    print("Course Origin: DataCamp - Introduction to Embeddings with OpenAI (adapted for local Ollama)")
    print()
    print("Introduction to Embeddings (Local LLM)")
    print("-------------------------------------")
    print("Recommended notebook order:")
    print("1) 1_embeddings.ipynb")
    print("2) 2_recommedation_system.ipynb")
    print("3) 3_classification.ipynb")
    print("4) 4_vector_db.ipynb")
    print()
    print("Before running notebooks:")
    print("- Start Ollama: ollama serve")
    print("- Pull model:  ollama pull nomic-embed-text")
    print("- Start Jupyter: uv run jupyter lab")


if __name__ == "__main__":
    main()
