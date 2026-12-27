# Build a RAG pipeline

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 8 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> A RAG pipeline retrieves relevant documents and augments a language model’s response with that context.

---

## Fundamentals

Retrieval‑Augmented Generation (**RAG**) combines a **vector store** (or traditional keyword index) with a **large language model (LLM)**. First, a user query is embedded into a dense vector and matched against stored document embeddings; the top‑k hits are fetched as context. Next, the LLM receives the original query plus the retrieved snippets and generates a grounded answer. 

Key steps:
- **Chunking**: split raw texts into manageable pieces (e.g., 500‑word chunks). 
- **Embedding**: turn each chunk into a high‑dimensional vector using a model like OpenAI’s `text-embedding-ada-002`. 
- **Indexing**: store vectors in a fast similarity engine (FAISS, Pinecone, etc.). 
- **Retrieval**: at query time, embed the question and perform a nearest‑neighbor search. 
- **Prompt construction**: prepend retrieved snippets to the user prompt, often with a short instruction (e.g., "Answer using only the following sources"). 
- **Generation**: call the LLM to produce the final answer.

RAG is used in enterprise knowledge‑base assistants, customer‑support bots, and any product that must cite up‑to‑date factual information while leveraging LLM fluency.

---

## Workflow

```mermaid
flowchart TD
A[User Query] --> B[Embed Query]
B --> C[Vector Search]
C --> D[Retrieve Top K Chunks]
D --> E[Build Prompt with Context]
E --> F[LLM Generation]
F --> G[Return Answer]
```

---

## Example

### Real‑life example: internal HR policy assistant
1. **Collect documents** – download the employee handbook, benefits PDFs, and policy webpages.
2. **Chunk** – split each file into 300‑word pieces, keep a unique ID for each chunk.
3. **Embed** – call `openai.Embedding.create` to get a vector for every chunk.
4. **Index** – load all vectors into a FAISS index and persist it.
5. **Query** – an employee asks, *"How many vacation days do I get after 5 years?"*
6. **Retrieve** – embed the question, search FAISS, pull the three most similar policy paragraphs.
7. **Prompt** – combine the question with the retrieved paragraphs and a system instruction.
8. **Generate** – send the prompt to `gpt-4o` and return the answer, citing the source IDs.
The assistant now answers accurately and can point the user to the exact policy section.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-8)

**Scenes**

1. What is RAG?
2. Preparing the Knowledge Base
3. Building the Index
4. Query Time Flow
5. Generating the Answer
6. Wrap‑up and Best Practices

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai faiss-cpu python-dotenv
import os, json, faiss, numpy as np
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embed(texts):
    resp = client.embeddings.create(model="text-embedding-ada-002", input=texts)
    return np.array([e.embedding for e in resp.data], dtype='float32')

def build_index(docs):
    chunks, ids = [], []
    for i, doc in enumerate(docs):
        # simple split by 300 words
        words = doc.split()
        for j in range(0, len(words), 300):
            chunk = " ".join(words[j:j+300])
            chunks.append(chunk)
            ids.append(f"doc{i}_chunk{j//300}")
    vectors = embed(chunks)
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(vectors)
    return index, chunks, ids

def retrieve(query, index, chunks, k=3):
    q_vec = embed([query])
    D, I = index.search(q_vec, k)
    return [chunks[i] for i in I[0]]

def answer(query, index, chunks):
    context = retrieve(query, index, chunks)
    prompt = "Answer the question using only the following information:\n" + "\n---\n".join(context) + "\n\nQuestion: " + query
    resp = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}])
    return resp.choices[0].message.content

# Example usage
if __name__ == "__main__":
    docs = [open('policy.txt').read()]  # replace with your files
    idx, chunk_texts, _ = build_index(docs)
    print(answer("How many vacation days after five years?", idx, chunk_texts))
```

File: [code/example.py](./code/example.py)

---

## Mini Project: Company FAQ Bot

**Goal:** Create a chat interface that answers employee questions using the internal policy documents.

**Steps**

1. Gather PDFs and HTML pages of HR policies.
2. Chunk, embed, and index them with FAISS.
3. Build a FastAPI endpoint that accepts a question, runs retrieval, and calls the LLM.
4. Deploy the service locally and test with sample queries.

**Files to create:** `app.py`, `requirements.txt`, `policy.txt`, `faiss_index.bin`

**Stretch:** Add source citations and a simple web UI with Streamlit.

Build this yourself and commit it inside the `project/` folder of this topic.

---

## Key Takeaways

- RAG grounds LLM output in up‑to‑date external data.
- Vector stores enable fast semantic similarity search.
- Prompt engineering is crucial to fuse retrieved context with the model.

---

## Interview Questions

**Q1. What problem does Retrieval‑Augmented Generation solve?**

RAG addresses the hallucination issue of pure LLMs by grounding their responses in factual, up‑to‑date external documents, making answers more reliable.

**Q2. How do you choose the chunk size for indexing?**

Chunk size balances context completeness and token limits; 300‑500 words is typical for LLMs with a 8k token window, ensuring each chunk fits comfortably in a prompt.

**Q3. What are the trade‑offs between FAISS and a managed vector DB like Pinecone?**

FAISS is free and runs locally, giving full control but requiring you to handle scaling and persistence. Managed services handle scaling, replication, and API access at a cost, simplifying production deployment.

**Q4. How would you keep the knowledge base fresh?**

Implement a periodic pipeline that re‑chunks new documents, recomputes embeddings, and updates the index—either by rebuilding it nightly or using incremental upserts if the vector store supports them.

**Q5. What is a common prompt pattern for RAG?**

A typical pattern is: "Answer the question using only the following sources. If you cannot answer, say you don't know.\nSources:\n{retrieved_text}\n\nQuestion: {user_query}". This guides the model to stay within the provided context.

---

> AI-generated study note. Verify important details with official documentation.
