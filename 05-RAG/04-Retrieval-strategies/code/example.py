# pip install faiss-cpu sentence-transformers
import os, json
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

# Load a small corpus
corpus = [
    "How to reset my password?",
    "Steps to change account email",
    "Troubleshooting login issues",
    "How to delete my account",
    "Password requirements and policy"
]

# Build dense index
model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(corpus, normalize_embeddings=True)
index = faiss.IndexFlatIP(embeddings.shape[1])  # inner product for cosine similarity
index.add(embeddings)

def retrieve(query, top_k=3):
    # 1. Lexical BM25 placeholder (simple keyword match)
    bm25_hits = [i for i, doc in enumerate(corpus) if any(tok in doc.lower() for tok in query.lower().split())]
    # 2. Dense vector search
    q_vec = model.encode([query], normalize_embeddings=True)
    D, I = index.search(q_vec, top_k)
    dense_hits = I[0].tolist()
    # 3. Simple hybrid: union of both sets, keep top_k by dense score
    combined = list(dict.fromkeys(dense_hits + bm25_hits))[:top_k]
    return [corpus[i] for i in combined]

if __name__ == "__main__":
    q = os.getenv("USER_QUERY", "I forgot my password")
    results = retrieve(q)
    print(json.dumps({"query": q, "retrieved": results}, indent=2))
