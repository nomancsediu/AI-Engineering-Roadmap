# Retrieval metrics

| | |
|:--|:--|
| **Module** | 6. RAG Evaluation |
| **Topic** | 1 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Retrieval metrics measure how well a RAG system finds relevant documents for a given query.

---

## Fundamentals

**Recall** and **Precision** are the core metrics. *Recall* = (relevant docs retrieved) / (total relevant docs). It tells you how many of the needed pieces you actually fetched. *Precision* = (relevant docs retrieved) / (total docs retrieved). It shows how much of what you returned is useful. In RAG we often use **Mean Reciprocal Rank (MRR)**, which averages 1/rank of the first relevant document across queries, rewarding systems that place a correct doc near the top. **Normalized Discounted Cumulative Gain (nDCG)** accounts for graded relevance (e.g., highly relevant vs. somewhat relevant) and discounts lower ranks logarithmically. **Hit@k** simply checks whether at least one relevant doc appears in the top‑k results. These metrics are computed on a held‑out set of queries with known relevance judgments (often created by human annotators). Evaluation loops: generate query → retrieve docs → compare retrieved list to ground‑truth relevance → compute scores. Real AI products use these numbers to tune vector stores, choose embedding models, and set retrieval thresholds before feeding results to LLMs for generation.

---

## Workflow

```mermaid
flowchart TD
A[Define test queries]
B[Create relevance judgments]
C[Run retrieval on each query]
D[Collect retrieved doc IDs]
E[Compute metrics like Recall Precision MRR]
F[Analyze results and adjust retriever]
A-->B-->C-->D-->E-->F
```

---

## Example

**Scenario:** A customer‑support chatbot for a software company.
1. Assemble a test set of 50 real user questions.
2. For each question, label the 3‑5 knowledge‑base articles that truly answer it.
3. Run the vector store retrieval (e.g., FAISS) for each question, returning the top‑5 articles.
4. Compare the returned IDs to the labeled set and compute Recall@5, Precision@5, and MRR.
5. If Recall@5 is 0.70 but MRR is 0.30, the system finds relevant docs but often ranks them low; you might re‑train the embedding model or adjust the similarity threshold.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-6-1)

**Scenes**

1. Why Retrieval Metrics Matter
2. Recall vs Precision
3. Mean Reciprocal Rank
4. Computing nDCG
5. Applying Metrics in Production

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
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
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Recall and Precision capture coverage vs relevance
- MRR rewards early correct hits
- nDCG handles graded relevance and rank discount

---

## Interview Questions

**Q1. What does Recall@k measure in a RAG system?**

Recall@k is the fraction of truly relevant documents that appear in the top‑k retrieved results. It tells you how many needed pieces the retriever managed to fetch.

**Q2. How is Mean Reciprocal Rank different from simple accuracy?**

MRR averages the inverse rank of the first relevant document across queries, so it rewards systems that place a correct answer near the top, whereas accuracy only cares whether the top result is correct.

**Q3. When would you prefer nDCG over Precision?**

When relevance is graded (e.g., highly vs. partially relevant) and you care about the order of results, nDCG captures both relevance levels and rank discount, unlike binary Precision.

**Q4. What is a typical workflow to evaluate a new embedding model for retrieval?**

Create a labeled query‑document set, encode the corpus and queries with the new model, run retrieval (e.g., FAISS), compute metrics like Recall@k, MRR, nDCG, compare against baseline, and iterate.

**Q5. Why is it important to monitor retrieval metrics in production?**

Retrieval quality can drift due to data changes or model updates; continuous monitoring ensures the downstream LLM receives relevant context, preventing hallucinations and maintaining user trust.

---

> AI-generated study note. Verify important details with official documentation.
