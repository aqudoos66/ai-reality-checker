from ai_checker.embeddings import get_embeddings
from ai_checker.retriever import init_vectorstore, add_documents
import os

DATA_DIR = "data/sample_docs/"

def ingest_docs():
    vectorstore = init_vectorstore()
    docs = []
    for file in os.listdir(DATA_DIR):
        if file.endswith(".txt"):
            with open(os.path.join(DATA_DIR, file), "r") as f:
                docs.append(f.read())
    add_documents(vectorstore, docs)
    print(f"Ingested {len(docs)} documents.")

if __name__ == "__main__":
    ingest_docs()
