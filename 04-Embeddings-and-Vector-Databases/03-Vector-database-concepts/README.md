# Vector database concepts

| | |
|:--|:--|
| **Module** | 4. Embeddings and Vector Databases |
| **Topic** | 3 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> A vector database stores high‑dimensional embeddings and enables fast similarity search for AI applications.

---

## Fundamentals

## What is a Vector Database?
- **Vector**: A numeric array (often 128‑1536 dimensions) that represents the semantic meaning of text, image, or audio.
- **Embedding**: The process of converting raw data into a vector using an LLM or a multimodal model.
- **Similarity Search**: Finding vectors that are close to a query vector, usually measured with **cosine similarity** or **Euclidean distance**.

## Core Concepts
- **Indexing**: Vector DBs build specialized indexes (e.g., IVF, HNSW) that allow sub‑linear search time even with millions of vectors.
- **Metadata**: Each vector can be paired with arbitrary key‑value pairs (e.g., document ID, tags) to retrieve the original record after a match.
- **Scalability**: Sharding and replication let the store handle billions of vectors while keeping latency low.
- **Hybrid Search**: Some systems combine keyword filtering with vector similarity to narrow the candidate set.

## Why Use One?
Traditional relational databases cannot efficiently compute nearest‑neighbor queries on high‑dimensional data. A vector DB provides:
- Real‑time semantic search for chatbots, recommendation engines, and retrieval‑augmented generation.
- Fast updates for dynamic corpora (e.g., adding new support tickets).
- Built‑in APIs for upserting, querying, and managing collections.

**Real‑world use**: Companies embed product descriptions and store them in a vector DB to power a semantic search bar that returns relevant items even when the query wording differs from the catalog.


---

## Workflow

```mermaid
flowchart TD
A[Collect raw documents] --> B[Generate embeddings with LLM]
B --> C[Store vectors + metadata in DB]
C --> D[User query -> embed query]
D --> E[Similarity search in DB]
E --> F[Retrieve top K results]
F --> G[Post‑process and return to user]
```

---

## Example

### Real‑life Example: Semantic Search over a FAQ collection
1. **Gather FAQs** – 5,000 question‑answer pairs stored in a CSV.
2. **Create embeddings** – Use OpenAI's `text-embedding-ada-002` to turn each question into a 1536‑dim vector.
3. **Load into a vector DB** – Insert each vector with metadata `{id, answer}` into a Pinecone index.
4. **User asks**: *"How can I reset my password?"*
5. **Embed the query** with the same model.
6. **Search** – Query Pinecone for the 3 nearest vectors.
7. **Return** – Fetch the stored answers for those IDs and show them to the user.
The whole pipeline runs in under a second, giving a near‑instant, semantically aware FAQ bot.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-4-3)

**Scenes**

1. Why Vectors?
2. From Text to Vector
3. Storing in a Vector DB
4. Query Time
5. Result Delivery
6. Production Tips

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai pinecone-client
import os, json
from openai import OpenAI
import pinecone

# Initialize clients
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
pinecone.init(api_key=os.getenv("PINECONE_API_KEY"), environment="us-west1-gcp")
index = pinecone.Index("faq-demo")

# 1. Load a small FAQ list
faqs = [
    {"id": "1", "question": "How do I reset my password?", "answer": "Click 'Forgot password' on the login page."},
    {"id": "2", "question": "Where can I find my invoices?", "answer": "Invoices are under Settings > Billing."},
]

# 2. Generate embeddings for each question
questions = [f["question"] for f in faqs]
resp = client.embeddings.create(model="text-embedding-ada-002", input=questions)
embeds = [e.embedding for e in resp.data]

# 3. Upsert into Pinecone with metadata
vectors = []
for f, vec in zip(faqs, embeds):
    vectors.append((f["id"], vec, {"answer": f["answer"]}))
index.upsert(vectors=vectors)

# 4. Query function
def semantic_search(query, top_k=2):
    q_emb = client.embeddings.create(model="text-embedding-ada-002", input=[query]).data[0].embedding
    result = index.query(vector=q_emb, top_k=top_k, include_metadata=True)
    return [(match.id, match.metadata["answer"], match.score) for match in result.matches]

# Example query
print(json.dumps(semantic_search("I forgot my password"), indent=2))
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Vector DBs enable fast similarity search on high‑dimensional embeddings.
- Store vectors with metadata to retrieve original records after a match.
- Typical workflow: embed → upsert → query → retrieve → post‑process.

---

## Interview Questions

**Q1. What is the main advantage of using a vector database over a traditional relational database for semantic search?**

A vector database is optimized for nearest‑neighbor queries on high‑dimensional data, providing sub‑linear latency even with millions of vectors. Relational databases lack indexes that can efficiently compute similarity scores like cosine distance.

**Q2. Name two common indexing algorithms used in vector databases and a brief difference between them.**

IVF (Inverted File) partitions the space into coarse clusters and searches within a few clusters, offering good trade‑off between speed and recall. HNSW (Hierarchical Navigable Small World) builds a graph of vectors for greedy search, typically delivering higher recall at slightly higher memory cost.

**Q3. How do you associate original documents with vectors in a vector store?**

Each vector is stored together with a metadata payload—key‑value pairs such as document ID, title, or tags. After a similarity query returns vector IDs, you use the metadata to fetch the full document from a database or cache.

**Q4. What is hybrid search and when would you use it?**

Hybrid search combines keyword filtering (e.g., a SQL WHERE clause) with vector similarity. It is useful when you need to enforce constraints like date range or user permissions before performing the expensive nearest‑neighbor lookup.

**Q5. Explain how you would update a single document’s embedding in a production vector database.**

Generate a new embedding for the updated text, then use the upsert operation with the same vector ID to replace the old vector. Most vector DBs handle this as an atomic replace, keeping the metadata unchanged.

---

> AI-generated study note. Verify important details with official documentation.
