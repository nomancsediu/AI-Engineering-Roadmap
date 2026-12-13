# Similarity metrics

| | |
|:--|:--|
| **Module** | 4. Embeddings and Vector Databases |
| **Topic** | 2 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Similarity metrics quantify how close two embedding vectors are, enabling nearest‑neighbor search in vector databases.

---

## Fundamentals

## What is a similarity metric?
- A **similarity metric** is a mathematical function that takes two vectors and returns a single number indicating how alike they are.
- In the context of **embeddings**, the vectors live in a high‑dimensional space where distance reflects semantic closeness.

## Common metrics
- **Cosine similarity**: `cosθ = (A·B) / (||A|| * ||B||)`. Values range from -1 (opposite) to 1 (identical). Works well when vector magnitude is less important than direction.
- **Dot product**: `A·B`. Often used directly by many vector DBs because it preserves the ordering of cosine similarity when vectors are L2‑normalized.
- **Euclidean distance**: `||A‑B||`. Measures straight‑line distance; sensitive to vector length, so usually applied after normalizing embeddings.
- **Manhattan (L1) distance**: sum of absolute differences; less common but useful for sparse vectors.

## Why choose one over another?
- **Cosine** is the default for text embeddings because it ignores length variations caused by token count.
- **Dot product** is computationally cheaper when vectors are already normalized.
- **Euclidean** can be handy for image embeddings where magnitude carries meaning.

## Practical tip
Most vector databases (e.g., Pinecone, Weaviate, Qdrant) let you pick the metric at index creation; the choice directly affects recall and speed.

**Real‑world use**: Search engines, recommendation systems, and RAG pipelines rely on cosine similarity to fetch the most relevant documents from a vector store.


---

## Workflow

```mermaid
flowchart TD
A[User query] --> B[Encode query with LLM]
B --> C[Get query embedding]
C --> D[Send embedding to vector DB]
D --> E[DB computes similarity (cosine)]
E --> F[Return top‑k nearest documents]
F --> G[Pass documents to LLM for answer]
G --> H[Present answer to user]
```

---

## Example

### Real‑life example: FAQ chatbot for an e‑commerce site
1. **Collect** all existing FAQ entries and their answers.
2. **Embed** each question using `text-embedding-ada-002` and store the vectors in Pinecone with cosine similarity.
3. When a customer asks *"How do I return a product?"*, encode the query the same way.
4. Query Pinecone; it returns the FAQ *"What is the return policy?"* because its embedding is most similar.
5. Feed the retrieved answer to the chat LLM to generate a friendly response.
This pipeline runs in milliseconds and feels like a human support agent.


---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-4-2)

**Scenes**

1. Why similarity matters
2. Cosine similarity explained
3. Choosing a metric
4. Vector DB query flow
5. Demo: FAQ retrieval

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai pinecone-client
import os, json
from openai import OpenAI
import pinecone

# Initialize clients
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
pinecone.init(api_key=os.getenv("PINECONE_API_KEY"), environment="us-west1-gcp")
index_name = "faq-index"
if index_name not in pinecone.list_indexes():
    pinecone.create_index(name=index_name, dimension=1536, metric="cosine")
index = pinecone.Index(index_name)

# Sample FAQs
faqs = [
    {"id": "1", "question": "How do I return a product?", "answer": "You can return within 30 days..."},
    {"id": "2", "question": "What shipping options are available?", "answer": "Standard and express..."},
]

# Embed and upsert
vectors = []
for faq in faqs:
    resp = openai_client.embeddings.create(model="text-embedding-ada-002", input=faq["question"])
    vec = resp.data[0].embedding
    vectors.append((faq["id"], vec, {"answer": faq["answer"]}))
index.upsert(vectors=vectors)

# Query function
def answer_question(user_q: str):
    q_vec = openai_client.embeddings.create(model="text-embedding-ada-002", input=user_q).data[0].embedding
    result = index.query(vector=q_vec, top_k=1, include_metadata=True)
    top = result.matches[0]
    return top.metadata["answer"]

print(answer_question("I want to send back my order"))
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Cosine similarity measures angular closeness and is the default for text embeddings.
- Vector databases let you pick the similarity metric at index creation, affecting recall and speed.
- Choosing the right metric simplifies downstream retrieval and improves product performance.

---

## Interview Questions

**Q1. What is cosine similarity and why is it preferred for text embeddings?**

Cosine similarity computes the angle between two vectors, ignoring their magnitude. Text embeddings often vary in length, so focusing on direction gives a more stable measure of semantic similarity.

**Q2. How does a vector database use the similarity metric during a query?**

When you query, the database calculates the chosen metric (e.g., cosine) between the query vector and all stored vectors, then returns the top‑k vectors with the highest similarity scores.

**Q3. When would you choose dot product over cosine similarity?**

If all vectors are already L2‑normalized, the dot product yields the same ranking as cosine but is computationally cheaper because it skips the division step.

**Q4. What impact does the similarity metric have on recall and latency?**

Metrics that require extra computation (like Euclidean distance on non‑normalized vectors) can increase latency, while a poorly chosen metric may return less relevant results, hurting recall.

**Q5. Can you mix different similarity metrics in the same vector store?**

Typically, an index is created with a single metric. To use multiple metrics you would need separate indexes or perform post‑processing on retrieved results.

---

> AI-generated study note. Verify important details with official documentation.
