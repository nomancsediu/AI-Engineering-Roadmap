# ANN indexes and HNSW

| | |
|:--|:--|
| **Module** | 4. Embeddings and Vector Databases |
| **Topic** | 6 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> ANN indexes like HNSW organize high‑dimensional vectors to enable fast approximate nearest‑neighbor search.

---

## Fundamentals

## What is an ANN index?
- **ANN** stands for *Approximate Nearest Neighbor*. It trades a tiny loss in accuracy for orders‑of‑magnitude speed when searching millions of vectors.
- Traditional exact search scans every vector (O(N)), which is infeasible for large embeddings.

## HNSW (Hierarchical Navigable Small World)
- A graph‑based ANN method that builds multiple layers of **small‑world graphs**.
- Bottom layer contains all points; higher layers contain a subset, giving a shortcut hierarchy.
- Search starts at the top layer, greedily moves to closer nodes, and descends until the bottom layer returns a candidate set.
- Complexity is roughly **O(log N)** for insertion and query, with high recall (>95% in practice).

## Key operations
- **Insert**: place a new vector into each layer with a probability that decreases with layer height.
- **Search**: maintain a priority queue of visited nodes, expand the most promising neighbor, and stop after a fixed number of evaluations.
- **Delete** (optional): mark nodes as removed; many libraries rebuild periodically.

## Why HNSW?
- Works well for **dense, high‑dimensional embeddings** (e.g., sentence‑BERT, OpenAI embeddings).
- Provides a good balance of speed, memory, and recall compared to other ANN families like IVF‑PQ or Annoy.

**Real‑world use**: HNSW powers semantic search in products such as Pinecone, Weaviate, and Azure Cognitive Search, enabling instant similarity lookup for chat‑bots, recommendation engines, and document retrieval.


---

## Workflow

```mermaid
flowchart TD
A[Generate embedding] --> B[Add vector to HNSW index]
B --> C[Persist index to disk]
C --> D[Receive query text]
D --> E[Encode query to vector]
E --> F[Search HNSW for nearest neighbors]
F --> G[Retrieve original records]
G --> H[Return results to user]
```

---

## Example

### Real‑life example: FAQ chatbot
1. **Collect** all FAQ questions and answers.
2. **Encode** each question with an OpenAI embedding model, producing a 1536‑dim vector.
3. **Insert** each vector into an HNSW index (e.g., using `hnswlib`).
4. When a user asks a new question, **encode** it the same way.
5. **Query** the HNSW index for the 3‑5 nearest FAQ vectors.
6. **Return** the corresponding answers as the chatbot response.
This pipeline gives sub‑second latency even with thousands of FAQs and scales to millions with minimal hardware.


---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-4-6)

**Scenes**

1. Why exact search fails
2. Small‑world graph intuition
3. HNSW hierarchy explained
4. Search algorithm step‑by‑step
5. Putting it in a product

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai hnswlib
import os, json, numpy as np, hnswlib, openai

# Load API key from env
openai.api_key = os.getenv("OPENAI_API_KEY")

# 1. Sample data – a list of FAQ strings
faqs = [
    "How can I reset my password?",
    "What is the refund policy?",
    "How do I change my subscription plan?",
    "Where can I find the user guide?",
    "What payment methods are accepted?"
]

# 2. Encode FAQs using OpenAI embeddings (text-embedding-ada-002)
def embed(texts):
    resp = openai.Embedding.create(model="text-embedding-ada-002", input=texts)
    return np.array([e['embedding'] for e in resp['data']])

faq_vectors = embed(faqs)

# 3. Build HNSW index
dim = faq_vectors.shape[1]
index = hnswlib.Index(space='cosine', dim=dim)
index.init_index(max_elements=len(faqs), ef_construction=200, M=16)
index.add_items(faq_vectors, ids=np.arange(len(faqs)))
index.set_ef(50)  # query time accuracy/speed trade‑off

# 4. Query function
def answer_question(question, k=3):
    q_vec = embed([question])[0]
    labels, distances = index.knn_query(q_vec, k=k)
    results = [faqs[i] for i in labels[0]]
    return results, distances[0]

# 5. Demo
if __name__ == "__main__":
    q = "I forgot my login password"
    answers, dists = answer_question(q)
    print("Query:", q)
    print("Top matches:")
    for a, d in zip(answers, dists):
        print(f" - {a} (score {1-d:.3f})")
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- HNSW provides fast, high‑recall ANN search for high‑dimensional vectors.
- Its hierarchical graph structure enables logarithmic‑scale query time.
- Embedding‑to‑HNSW pipelines are the backbone of semantic search and LLM‑powered retrieval.

---

## Interview Questions

**Q1. What problem does an ANN index solve?**

It replaces a linear scan of all vectors with a sub‑linear search, giving millisecond‑scale latency for millions of embeddings while keeping recall high.

**Q2. Why is HNSW often preferred over IVF‑PQ?**

HNSW offers higher recall out‑of‑the‑box, simpler tuning, and faster insertions, making it a good default for dense embeddings.

**Q3. Explain the role of the ‘ef’ parameter in HNSW.**

‘ef’ controls the size of the candidate list during search; larger values increase recall but also query time and memory usage.

**Q4. How does the hierarchical nature of HNSW improve search speed?**

Search starts at a sparse top layer, quickly jumps close to the target, then descends to finer layers, reducing the number of distance calculations.

**Q5. What are typical use‑cases for HNSW in AI products?**

Semantic document retrieval, recommendation engines, duplicate detection, and LLM‑augmented chatbots that need fast similarity lookup.

---

> AI-generated study note. Verify important details with official documentation.
