# pip install faiss-cpu sentence-transformers
import os
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss

# 1. Load a small embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. Example corpus of FAQ questions
questions = [
    "How can I reset my password?",
    "What is the refund policy?",
    "How do I change my email address?",
    "Where can I find the user guide?",
    "What payment methods are accepted?"
]

# 3. Compute embeddings (normalize for inner product)
embeddings = model.encode(questions, normalize_embeddings=True)
embeddings = np.array(embeddings).astype('float32')

# 4. Build a flat inner‑product index (exact cosine similarity)
index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)  # add all vectors

# 5. Query example
query = "I forgot my login password"
q_vec = model.encode([query], normalize_embeddings=True)
q_vec = np.array(q_vec).astype('float32')

k = 3  # top‑3 matches
distances, ids = index.search(q_vec, k)

print('Top matches:')
for i, idx in enumerate(ids[0]):
    print(f"{i+1}. {questions[idx]} (score={distances[0][i]:.3f})")
