# pip install sentence-transformers faiss-cpu
import os, json, numpy as np
from sentence_transformers import SentenceTransformer
import faiss
# Load a small corpus and queries
corpus = ["How to reset my password?", "Install the latest driver", "Troubleshoot network latency"]
queries = ["I forgot my login credentials", "My internet is slow"]
# Encode with a pre‑trained model
model = SentenceTransformer('all-MiniLM-L6-v2')
corpus_emb = model.encode(corpus, normalize_embeddings=True)
query_emb = model.encode(queries, normalize_embeddings=True)
# Build a FAISS index
dim = corpus_emb.shape[1]
index = faiss.IndexFlatIP(dim)  # inner product = cosine after normalization
index.add(corpus_emb)
# Retrieve top‑3 docs for each query
k = 3
_, I = index.search(query_emb, k)
# Mock relevance judgments (ids of relevant docs)
relevance = {0:[0], 1:[2]}  # query0 relevant doc0, query1 relevant doc2
# Compute Recall@k and MRR
recalls, mrrs = [], []
for qid, retrieved in enumerate(I):
    rel = relevance.get(qid, [])
    hits = set(retrieved) & set(rel)
    recalls.append(len(hits)/len(rel) if rel else 0)
    # MRR: rank of first relevant doc
    rank = next((i+1 for i,doc in enumerate(retrieved) if doc in rel), None)
    mrrs.append(1/rank if rank else 0)
print('Recall@k:', np.mean(recalls))
print('MRR:', np.mean(mrrs))
