# Retrieval strategies

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 4 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Retrieval strategies are methods for selecting the most relevant documents or chunks from a knowledge base to answer a query in Retrieval‑Augmented Generation.

---

## Fundamentals

In a **RAG** system the LLM does not rely solely on its internal parameters; it first **retrieves** external text that is likely to contain the answer. The choice of **retrieval strategy** determines how that text is found.

- **Sparse lexical retrieval** (e.g., BM25, TF‑IDF) treats documents as bags of words and scores them by term overlap with the query. It is fast, works well for exact keyword matches, and needs only an inverted index.
- **Dense vector retrieval** converts queries and documents into high‑dimensional embeddings using a transformer encoder, then finds nearest neighbours with Approximate Nearest Neighbor (ANN) indexes such as FAISS or HNSW. This captures semantic similarity beyond exact words.
- **Hybrid retrieval** combines sparse and dense scores, often by linear interpolation, to get the precision of lexical matching and the recall of semantic matching.
- **Multi‑stage retrieval** uses a cheap first stage (e.g., BM25) to narrow candidates, followed by a more expensive re‑ranking stage (e.g., cross‑encoder) that scores each candidate with the query more accurately.
- **Metadata‑driven filtering** adds non‑textual constraints (date, source, language) before or after similarity scoring.

These strategies are used in real AI products such as search‑assistants, customer‑support bots, and code‑completion tools, where the system must quickly surface the most relevant context for the LLM to generate accurate answers.

---

## Workflow

```mermaid
flowchart TD
A[User Query] --> B[Preprocess Query]
B --> C[Lexical Retrieval]
B --> D[Dense Retrieval]
C --> E[Combine Scores]
D --> E
E --> F[Metadata Filter]
F --> G[Top‑K Selection]
G --> H[Pass to LLM]
H --> I[Generate Answer]
```

---

## Example

### Real‑life example: Customer support FAQ bot
1. **User asks**: "How can I reset my password?"
2. The query is tokenized and sent to two retrievers:
   - **BM25** searches the FAQ index and returns three exact‑match articles.
   - **Sentence‑BERT** encodes the query and finds two semantically similar support tickets.
3. Scores from both retrievers are normalized and summed (hybrid weighting 0.6 lexical, 0.4 dense).
4. The combined list is filtered by metadata to keep only entries from the last 12 months.
5. The top‑3 passages are concatenated and supplied to the LLM as context.
6. The LLM generates a concise answer: "To reset your password, click 'Forgot password' on the login page, enter your email, and follow the link we send you."
7. The answer is returned to the user, and the interaction is logged for future re‑ranking improvements.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-4)

**Scenes**

1. Why Retrieval Matters
2. Sparse vs Dense Retrieval
3. Hybrid Retrieval in Action
4. Multi‑Stage Pipelines
5. Putting It All Together

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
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
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Hybrid retrieval blends lexical precision with semantic recall.
- Multi‑stage pipelines use a cheap first pass and an expensive re‑rank for efficiency.
- Metadata filtering and score weighting tailor retrieval to product needs.

---

## Interview Questions

**Q1. What is the main advantage of dense vector retrieval over BM25?**

Dense retrieval captures semantic similarity, so it can find relevant documents even when they don't share exact keywords, which BM25 relies on.

**Q2. How does a hybrid retrieval system combine scores?**

It typically normalizes the BM25 and dense similarity scores and then adds them using a weighted sum, allowing you to tune the contribution of each method.

**Q3. Why use a multi‑stage retrieval pipeline?**

The first stage quickly narrows the candidate set with a cheap method, and the second stage applies a more accurate but expensive model to re‑rank, balancing latency and quality.

**Q4. What role does metadata filtering play in RAG?**

Metadata filters prune results based on attributes like date, source, or language, ensuring the retrieved context is relevant and up‑to‑date before it reaches the LLM.

**Q5. In an interview, how would you explain the trade‑off between recall and latency in retrieval?**

Higher recall often requires searching a larger index or using more complex models, which increases latency. A good system balances them by using efficient indexes, approximate nearest neighbor search, and staged retrieval to keep response times low while still retrieving enough relevant material.

---

> AI-generated study note. Verify important details with official documentation.
