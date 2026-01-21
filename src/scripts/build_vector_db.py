import os
import json
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "src" / "rag"
DATA_DIR = BASE / "data" / "schemes"
INDEX_PATH = BASE / "data" / "vector_index.faiss"
META_PATH = BASE / "data" / "metadata.json"
MODEL_NAME = "sentence-transformers/paraphrase-MiniLM-L6-v2"

def load_docs():
    docs, meta = [], []
    for f in os.listdir(DATA_DIR):
        if f.endswith(".txt"):
            path = DATA_DIR / f
            text = path.read_text(encoding="utf-8")
            docs.append(text)
            meta.append({"id": f.replace(".txt", ""), "filename": f})
    return docs, meta

def build_index():
    docs, meta = load_docs()
    model = SentenceTransformer(MODEL_NAME)
    embeddings = model.encode(docs, convert_to_numpy=True, normalize_embeddings=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    faiss.write_index(index, str(INDEX_PATH))
    META_PATH.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Indexed {len(docs)} documents.")

if __name__ == "__main__":
    build_index()
