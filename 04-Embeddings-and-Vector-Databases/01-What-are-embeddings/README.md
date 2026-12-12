# What are embeddings

| | |
|:--|:--|
| **Module** | 4. Embeddings and Vector Databases |
| **Topic** | 1 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Embeddings are dense numeric vectors that capture the semantic meaning of text, images, or other data.

---

## Fundamentals

Embeddings are **fixed‑length vectors** (usually 50‑1,024 dimensions) produced by a model that maps raw inputs—like sentences, paragraphs, or images—into a continuous space. In this space, items with similar meaning are placed **close together** (small Euclidean or cosine distance) while unrelated items are far apart.

- **Why vectors?**  Numbers are easy for computers to store, compare, and index. A vector can be stored in a database row and quickly compared with millions of others.
- **How they are created**: A pre‑trained model (e.g., OpenAI’s text‑embedding‑ada‑002, Sentence‑BERT, or CLIP for images) processes the input and outputs the vector. The model has learned, during massive training, to place semantically related inputs near each other.
- **Properties**: Vectors are **dense** (most dimensions have non‑zero values) and **semantic** (they capture meaning, not just raw tokens). They are also **language‑agnostic** when the model is multilingual.
- **Distance metrics**: Cosine similarity is the most common way to measure how alike two embeddings are; lower Euclidean distance also works.

In real AI products, embeddings power **semantic search**, **recommendation engines**, and **duplicate detection** by allowing fast similarity look‑ups in a vector database.


---

## Workflow

```mermaid
flowchart TD
A[User Input Text] --> B[Call Embedding API]
B --> C[Receive Vector]
C --> D[Store in Vector DB]
D --> E[Query Similar Vectors]
E --> F[Rank by Cosine Similarity]
F --> G[Return Relevant Results]
```

---

## Example

### Real‑life example: Semantic search over a product catalog
1. **Collect product descriptions** – each product has a short text like "Wireless noise‑cancelling headphones with 30‑hour battery".
2. **Generate embeddings** – call an embedding model for each description; you get a 1536‑dim vector per product.
3. **Store vectors** – insert the vectors into a vector database (e.g., Pinecone or Qdrant) alongside product IDs.
4. **User query** – a shopper types "headphones for long flights".
5. **Embed the query** – run the same model on the query text to get its vector.
6. **Similarity search** – ask the vector DB for the top‑5 nearest vectors to the query vector.
7. **Return products** – fetch the product details for those IDs and show them to the user.
This flow lets the search understand intent rather than relying on exact keyword matches.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-4-1)

**Scenes**

1. What are embeddings?
2. How are they created?
3. Why vectors matter
4. Embedding workflow
5. Real product example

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
index = pinecone.Index("product‑embeddings")

# Sample product data
products = [
    {"id": "p1", "desc": "Wireless noise‑cancelling headphones with 30‑hour battery"},
    {"id": "p2", "desc": "Compact Bluetooth speaker, waterproof, 12 h playtime"},
    {"id": "p3", "desc": "Ergonomic office chair with lumbar support"}
]

# 1. Generate embeddings for each description
vectors = []
for p in products:
    resp = client.embeddings.create(model="text-embedding-ada-002", input=p["desc"])
    vec = resp.data[0].embedding
    vectors.append((p["id"], vec))

# 2. Upsert into Pinecone (id, vector)
index.upsert(vectors=vectors)

# 3. Query example
query = "headphones for long flights"
q_resp = client.embeddings.create(model="text-embedding-ada-002", input=query)
q_vec = q_resp.data[0].embedding

# 4. Search top 3 similar products
result = index.query(vector=q_vec, top_k=3, include_metadata=False)
print("Top matches:")
for match in result.matches:
    print(match.id, "score", match.score)
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Embeddings turn raw data into comparable numeric vectors.
- Similarity is measured with cosine or Euclidean distance.
- They enable semantic search, recommendation, and deduplication in AI products.

---

## Interview Questions

**Q1. What is an embedding and why is it useful?**

An embedding is a fixed‑length dense vector that represents the semantic meaning of an input. It lets us compare items with simple math, making tasks like search and recommendation fast and scalable.

**Q2. How do you obtain embeddings for text?**

You call a pre‑trained embedding model (e.g., OpenAI’s text‑embedding‑ada‑002) via an API or library, passing the raw text and receiving a numeric vector in return.

**Q3. What distance metric is most common for comparing embeddings?**

Cosine similarity is most common because it measures the angle between vectors, ignoring magnitude, which works well for semantic similarity.

**Q4. Why store embeddings in a vector database instead of a relational DB?**

Vector databases are optimized for high‑dimensional nearest‑neighbor search, providing sub‑second latency for similarity queries, whereas relational databases are not.

**Q5. Give an example of a real‑world product that relies on embeddings.**

Semantic search engines, like the one used by e‑commerce sites to match user queries with product descriptions, rely on embeddings to understand intent beyond keyword matching.

---

> AI-generated study note. Verify important details with official documentation.
