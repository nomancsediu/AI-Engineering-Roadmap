# RAG overview

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 1 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Retrieval‑Augmented Generation (RAG) combines a vector store lookup with a language model to produce answers grounded in external documents.

---

## Fundamentals

## What is RAG?
- **Retrieval**: A fast search over a large collection of texts (often embeddings in a vector database) returns the most relevant passages.
- **Augmentation**: Those passages are attached to the prompt sent to a **large language model (LLM)**.
- **Generation**: The LLM uses the retrieved context to generate a response that is both fluent and fact‑based.

### Why use RAG?
- LLMs have a fixed knowledge cutoff; RAG lets you inject up‑to‑date information.
- It reduces hallucinations because the model can cite concrete sources.
- You can keep proprietary data private by storing it in your own vector store.

### Core components
1. **Document ingestion** – split raw files into chunks, clean text, and create embeddings.
2. **Vector store** – a database (e.g., Pinecone, FAISS, Chroma) that indexes embeddings for similarity search.
3. **Retriever** – queries the store with the embedding of the user question and returns top‑k passages.
4. **Prompt template** – formats the retrieved passages and the user query into a single prompt.
5. **LLM** – any generative model (OpenAI, Anthropic, Llama) that receives the augmented prompt.

### Typical flow
1. User asks a question.
2. System embeds the question.
3. Retriever fetches relevant chunks.
4. Prompt is built: *"Answer using the following sources..."*.
5. LLM generates the answer.

**Real‑world use**: Customer‑support bots that pull from product manuals, legal assistants that reference statutes, and code‑assist tools that search internal repositories.


---

## Workflow

```mermaid
flowchart TD
A[UserQuestion] --> B[EmbedQuestion]
B --> C[VectorSearch]
C --> D[TopKPassages]
D --> E[BuildPrompt]
E --> F[CallLLM]
F --> G[GenerateAnswer]
G --> H[ReturnToUser]
```

---

## Example

### Example: FAQ bot for a SaaS product
1. **Collect docs** – download the product's help center articles (HTML, PDFs).
2. **Chunk & embed** – split each article into 300‑word chunks and compute embeddings with `openai.embeddings.create`.
3. **Store** – load the embeddings into a local FAISS index.
4. **User query** – a customer asks, *"How do I reset my password?"*.
5. **Embed query** – compute the query embedding.
6. **Retrieve** – FAISS returns the three most similar help‑article chunks.
7. **Prompt** – combine the chunks with a template: *"Using the following excerpts, answer the user question. Cite the source titles."*.
8. **LLM call** – send the prompt to `gpt-4o`.
9. **Answer** – the model replies with a step‑by‑step reset guide and cites the article titles.
This flow lets the bot stay current as the help center updates, without retraining the model.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-1)

**Scenes**

1. Intro to RAG
2. Components Overview
3. Step‑by‑Step Workflow
4. Real‑World Use Cases
5. Building a Mini RAG App

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai faiss-cpu tqdm
import os, json, numpy as np, faiss, openai
from tqdm import tqdm

def load_documents(path):
    """Load plain‑text files from a folder."""
    docs = []
    for fname in os.listdir(path):
        if fname.endswith('.txt'):
            with open(os.path.join(path, fname), 'r', encoding='utf8') as f:
                docs.append({'id': fname, 'text': f.read()})
    return docs

def chunk_text(text, size=300):
    words = text.split()
    return [' '.join(words[i:i+size]) for i in range(0, len(words), size)]

def embed_batch(texts):
    resp = openai.embeddings.create(model='text-embedding-3-large', input=texts)
    return np.array([e.embedding for e in resp.data], dtype='float32')

def build_index(docs):
    chunks = []
    meta = []
    for doc in docs:
        for chunk in chunk_text(doc['text']):
            chunks.append(chunk)
            meta.append({'doc_id': doc['id']})
    embeddings = embed_batch(chunks)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    return index, chunks, meta

def retrieve(query, index, chunks, k=3):
    q_emb = embed_batch([query])
    D, I = index.search(q_emb, k)
    return [chunks[i] for i in I[0]]

def answer(query, index, chunks):
    sources = retrieve(query, index, chunks)
    prompt = f"Answer the question using only the following excerpts.\n\n" + "\n---\n".join(sources) + f"\n\nQuestion: {query}\nAnswer:"
    resp = openai.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}])
    return resp.choices[0].message.content

if __name__ == '__main__':
    openai.api_key = os.getenv('OPENAI_API_KEY')
    docs = load_documents('knowledge_base')
    idx, chunk_list, _ = build_index(docs)
    print(answer('How do I reset my password?', idx, chunk_list))
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- RAG lets LLMs use up‑to‑date, domain‑specific data without retraining.
- A vector store + similarity search is the retrieval engine.
- Prompt engineering is crucial: format retrieved passages clearly for the LLM.

---

## Interview Questions

**Q1. What problem does Retrieval‑Augmented Generation solve?**

RAG addresses the knowledge cutoff and hallucination issues of pure LLMs by grounding generation in external, searchable documents.

**Q2. Name three common vector store technologies.**

FAISS (open‑source), Pinecone (managed cloud), and Chroma (open‑source with metadata support).

**Q3. How do you choose the number of retrieved passages (k) for a query?**

Start with 3‑5 passages; increase if answers are incomplete, but too many can exceed token limits and dilute relevance.

**Q4. What is the role of the prompt template in a RAG pipeline?**

It merges the retrieved text with the user question, giving the LLM clear instructions and source context, which improves factuality.

**Q5. Can RAG be used with closed‑source data?**

Yes, you can store proprietary documents in a private vector database and query them locally, keeping sensitive information out of the LLM provider.

---

> AI-generated study note. Verify important details with official documentation.
