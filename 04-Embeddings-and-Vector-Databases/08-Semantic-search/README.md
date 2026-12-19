# Semantic search

| | |
|:--|:--|
| **Module** | 4. Embeddings and Vector Databases |
| **Topic** | 8 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Semantic search uses vector embeddings and a vector database to find text items that are meaning‑wise similar to a query.

---

## Fundamentals

Semantic search replaces keyword matching with **vector embeddings** – dense numeric representations that capture the meaning of a piece of text. When a document is embedded, it becomes a point in a high‑dimensional space; texts with similar meanings lie close together (small Euclidean or cosine distance).

A **vector database** stores these points and provides fast nearest‑neighbor (ANN) lookup, often using indexes like HNSW or IVF. The typical flow is:
- **Encode** each document with a pre‑trained LLM encoder (e.g., OpenAI text‑embedding‑ada‑002).
- **Store** the resulting vectors together with the original text or metadata in a vector store (e.g., Pinecone, Weaviate, Qdrant, or FAISS).
- **Query**: embed the user’s search phrase, send the vector to the store, retrieve the top‑k closest vectors, and return the associated documents.

Because similarity is measured in the embedding space, the system can match synonyms, paraphrases, and even cross‑language concepts that traditional keyword search would miss. Real AI products use this for document retrieval, recommendation, code search, and chat‑bot knowledge bases.

---

## Workflow

```mermaid
flowchart TD
A[User enters query] --> B[Encode query to vector]
B --> C[Send vector to vector DB]
C --> D[ANN search returns top K IDs]
D --> E[Fetch original documents]
E --> F[Rank & format results]
F --> G[Display to user]
```

---

## Example

### Real‑life example: FAQ bot for a SaaS product
1. **Collect** all FAQ entries (question + answer) from the help center.
2. **Embed** each question using `openai.Embedding.create` and store the vectors in a local FAISS index together with the answer text.
3. When a user asks a new question, **embed** the query the same way.
4. **Search** the FAISS index for the 3 nearest vectors.
5. **Return** the corresponding answers as the bot’s reply.
This gives the bot the ability to understand variations like "How do I reset my password?" vs. "I forgot my login credentials".

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-4-8)

**Scenes**

1. Why keyword search fails
2. What are embeddings
3. Vector database basics
4. End‑to‑end query flow
5. Real product use‑case

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai faiss-cpu python-dotenv
import os, json
from openai import OpenAI
import faiss
import numpy as np
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embed(texts):
    resp = client.embeddings.create(model="text-embedding-ada-002", input=texts)
    return np.array([e.embedding for e in resp.data], dtype='float32')

# Sample FAQ data
faqs = [
    {"q": "How do I reset my password?", "a": "Go to Settings > Security and click Reset Password."},
    {"q": "How can I change my email address?", "a": "Update it in your profile page under Account Settings."},
    {"q": "What is the refund policy?", "a": "You can request a refund within 30 days of purchase."}
]

# Build index
questions = [f["q"] for f in faqs]
vecs = embed(questions)
index = faiss.IndexFlatL2(vecs.shape[1])
index.add(vecs)

def semantic_search(query, k=2):
    q_vec = embed([query])
    D, I = index.search(q_vec, k)
    results = []
    for idx in I[0]:
        results.append(faqs[idx]["a"])
    return results

# Example query
print(semantic_search("I forgot my login credentials"))
```

File: [code/example.py](./code/example.py)

---

## Mini Project: Personal Knowledge Base Search

**Goal:** Build a CLI tool that lets you ask natural‑language questions about a collection of markdown notes.

**Steps**

1. Gather a folder of .md files and read their contents.
2. Create an embedding for each file (or each paragraph) using OpenAI.
3. Store embeddings in a FAISS index with file paths as metadata.
4. Implement a command‑line query that returns the top 3 matching notes.
5. Add a simple relevance score display.

**Files to create:** `search.py`, `requirements.txt`, `notes/ (folder with .md files)`

**Stretch:** Add a tiny web UI with FastAPI and streamlit to browse results.

Build this yourself and commit it inside the `project/` folder of this topic.

---

## Key Takeaways

- Embeddings turn text into meaning‑preserving vectors.
- Vector databases enable fast similarity search at scale.
- Semantic search powers modern AI products like chatbots and recommendation engines.

---

## Interview Questions

**Q1. What is the main advantage of semantic search over keyword search?**

Semantic search matches on meaning rather than exact words, so it can retrieve relevant results even when the query uses synonyms, paraphrases, or different phrasing.

**Q2. How are text embeddings generated?**

A pre‑trained language model processes the input text and outputs a fixed‑size dense vector; the model has been trained to place semantically similar texts close together in that vector space.

**Q3. What does ANN stand for and why is it needed?**

ANN stands for Approximate Nearest Neighbor. Exact nearest‑neighbor search is too slow for millions of vectors, so ANN algorithms provide fast, near‑optimal results suitable for real‑time search.

**Q4. Name two popular open‑source vector databases and a key feature of each.**

FAISS – highly optimized C++/Python library for large‑scale similarity search; Qdrant – provides a REST API, filters, and persistent storage out of the box.

**Q5. In a production system, how would you keep the vector index up‑to‑date when new documents arrive?**

You would embed the new document, append its vector to the index (or rebuild a segment), and optionally re‑train or fine‑tune the encoder if the domain shifts significantly.

---

> AI-generated study note. Verify important details with official documentation.
