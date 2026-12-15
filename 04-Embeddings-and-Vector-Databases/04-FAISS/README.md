# FAISS

| | |
|:--|:--|
| **Module** | 4. Embeddings and Vector Databases |
| **Topic** | 4 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> FAISS is a library for fast similarity search and clustering of dense vectors.

---

## Fundamentals

FAISS (**F**acebook **AI** Similarity **S**earch) is an open‑source C++ library with Python bindings that lets you store millions of high‑dimensional vectors and retrieve the nearest ones in sub‑millisecond time. 

- **Index types**: flat (exact), IVF (inverted file, approximate), HNSW (graph‑based), and PQ (product quantization) trade off speed vs. memory. 
- **Metric**: supports Euclidean (L2) and inner‑product (cosine after normalization). 
- **Training**: some indexes (IVF, PQ) need a training step on a sample of vectors to learn centroids or codebooks. 
- **Adding vectors**: after training you call `index.add(vectors)`; the vectors are stored in the index structure. 
- **Searching**: `index.search(query, k)` returns the `k` closest IDs and distances. 
- **GPU support**: FAISS can move the index to GPU for even faster queries. 

FAISS is used in recommendation engines, semantic search, duplicate detection, and any product that needs to match a user query against a large set of embeddings, such as chat‑bot retrieval or image similarity services.

---

## Workflow

```mermaid
flowchart TD
A[Generate embeddings] --> B[Choose index type]
B --> C[Train index if needed]
C --> D[Add vectors to index]
D --> E[Save index to disk]
E --> F[Load index at runtime]
F --> G[Receive query embedding]
G --> H[Search index for top K]
H --> I[Return results]
```

---

## Example

### Real‑life example: FAQ retrieval
1. Collect a list of FAQ questions and answers.
2. Use a sentence‑transformer model to embed each question (e.g., `model.encode`).
3. Build a FAISS index (`IndexFlatIP` for cosine similarity) and add all question embeddings.
4. When a user asks a new question, embed it with the same model.
5. Search the index for the top‑3 nearest FAQ embeddings.
6. Return the corresponding answers to the user.
This gives instant, semantic matching without a full language model at inference time.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-4-4)

**Scenes**

1. What is FAISS?
2. Index Types Overview
3. Training an Approximate Index
4. Performing a Search
5. FAISS in Production

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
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
```

File: [code/example.py](./code/example.py)

---

## Mini Project: Semantic Product Search

**Goal:** Build a small web service that returns the most similar products for a user query using FAISS.

**Steps**

1. Collect a CSV of product titles and descriptions.
2. Generate embeddings with a sentence‑transformer model.
3. Create an IVF‑PQ index, train it on a sample, and add all embeddings.
4. Expose a FastAPI endpoint that accepts a query string, embeds it, searches the index, and returns the top 5 product titles.
5. Persist the index and model to disk for fast startup.

**Files to create:** `app.py`, `products.csv`, `index.faiss`, `model.pkl`

**Stretch:** Add GPU support and implement dynamic re‑indexing when new products are added.

Build this yourself and commit it inside the `project/` folder of this topic.

---

## Key Takeaways

- FAISS provides fast, scalable nearest‑neighbor search for dense vectors.
- Choose the right index type based on accuracy, speed, and memory constraints.
- Typical workflow: embed → train (if needed) → add → search.

---

## Interview Questions

**Q1. What is the difference between a flat index and an IVF index in FAISS?**

A flat index stores all vectors and computes exact distances at query time, which is accurate but memory‑heavy. An IVF index partitions vectors into coarse clusters, searches only a subset of clusters, and thus trades a small loss in recall for much lower latency and memory usage.

**Q2. When would you use inner product vs. L2 distance in FAISS?**

Inner product is used when you have normalized embeddings and want cosine similarity; L2 is appropriate for raw Euclidean distances. Choose based on how your embeddings were trained and the similarity metric your application expects.

**Q3. How does FAISS handle large datasets that don't fit in RAM?**

FAISS offers on‑disk indexes (e.g., `IndexIVFFlat` with `faiss.read_index`) and can offload computation to GPU. You can also shard the dataset across multiple machines and query each shard in parallel.

**Q4. What is product quantization and why is it useful?**

Product quantization compresses vectors into short codes by learning a set of sub‑centroids. It dramatically reduces memory footprint while allowing approximate distance computation, making it ideal for billion‑scale similarity search.

**Q5. Explain the typical steps to add new data to an existing FAISS index.**

If the index is flat, you simply call `add` with the new vectors. For trained indexes like IVF or PQ, you must ensure the new vectors are encoded with the same training parameters, then call `add`. If the index is immutable, you may need to rebuild or use an `IndexIVFAdd` wrapper.

---

> AI-generated study note. Verify important details with official documentation.
