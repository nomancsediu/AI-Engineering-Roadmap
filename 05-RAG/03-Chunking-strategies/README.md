# Chunking strategies

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 3 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Chunking strategies are methods for breaking large documents into smaller, manageable pieces to improve retrieval and relevance in Retrieval‑Augmented Generation (RAG).

---

## Fundamentals

**Chunking** is the process of splitting a long text into smaller units (chunks) that can be indexed and later retrieved by a vector store. 

- **Fixed‑size sliding window**: Move a window of *N* tokens across the document with a stride (often 50% overlap) to preserve context across boundaries. 
- **Semantic chunking**: Use a lightweight model or rule‑based parser to split at natural boundaries (paragraphs, headings, sentences) and then merge until a token budget is reached. 
- **Hybrid approach**: Start with semantic boundaries, then apply a size limit and add overlap to guarantee each chunk fits the LLM context window. 
- **Metadata tagging**: Attach chunk‑level metadata (source, page number, section title) so the downstream LLM can cite sources. 

Choosing a strategy depends on the document type, the LLM’s context length, and latency requirements. Too small chunks waste token budget; too large chunks cause truncation and slower retrieval. In real AI products, chunking powers chat‑bots over knowledge bases, enterprise document search, and code‑assistant tools that need to fetch relevant snippets quickly.

---

## Workflow

```mermaid
flowchart TD
A[Load raw document]
B[Detect logical boundaries]
C[Apply size limit]
D[Add overlap]
E[Generate embeddings]
F[Store in vector DB]
G[Query processing]
A-->B-->C-->D-->E-->F-->G
```

---

## Example

**Real‑life scenario:** A customer support portal contains PDF manuals (10‑200 pages each). 
1. Load each PDF and extract raw text. 
2. Use a heading detector to split at chapter titles and paragraphs. 
3. For each section, create chunks of ≤ 500 tokens, adding a 100‑token overlap with the previous chunk. 
4. Compute embeddings with `sentence‑transformers/all‑MiniLM‑L6‑v2`. 
5. Store chunks and metadata (manual name, chapter) in Pinecone. 
6. When a user asks a question, retrieve the top‑k relevant chunks, prepend them to the prompt, and let the LLM generate an answer citing the manual section.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-3)

**Scenes**

1. Why Chunking Matters
2. Fixed‑Size Sliding Window
3. Semantic Chunking
4. Hybrid Strategy in Action
5. From Chunks to Answers
6. Best Practices Recap

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install sentence-transformers pinecone-client
import os, json, glob
from sentence_transformers import SentenceTransformer
import pinecone

def load_txt(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def split_semantic(text, max_tokens=500, overlap=100):
    # naive paragraph split; replace with a proper parser for production
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    chunks, cur = [], []
    cur_len = 0
    for para in paragraphs:
        tokens = len(para.split())
        if cur_len + tokens > max_tokens:
            chunks.append(' '.join(cur))
            # start next chunk with overlap tokens from end of previous
            overlap_text = ' '.join(cur[-overlap:]) if overlap else ''
            cur = overlap_text.split() if overlap_text else []
            cur_len = len(cur)
        cur.extend(para.split())
        cur_len += tokens
    if cur:
        chunks.append(' '.join(cur))
    return chunks

def embed_chunks(chunks, model):
    return model.encode(chunks, show_progress_bar=False).tolist()

# Initialize services
model = SentenceTransformer('all-MiniLM-L6-v2')
pinecone.init(api_key=os.getenv('PINECONE_API_KEY'), environment='us-east1-gcp')
index = pinecone.Index('rag-demo')

for file_path in glob.glob('docs/*.txt'):
    text = load_txt(file_path)
    chunks = split_semantic(text)
    embeddings = embed_chunks(chunks, model)
    to_upsert = []
    for i, (chunk, vec) in enumerate(zip(chunks, embeddings)):
        meta = {'source': os.path.basename(file_path), 'chunk_id': i}
        to_upsert.append((f"{os.path.basename(file_path)}_{i}", vec, meta))
    index.upsert(vectors=to_upsert)
print('Indexing complete')
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Chunk size must respect the LLM context window
- Overlap preserves continuity across chunk boundaries
- Attach source metadata so the LLM can cite retrieved text

---

## Interview Questions

**Q1. Why do we add overlap between chunks?**

Overlap ensures that information split at a chunk boundary is still visible to the model, reducing the chance of missing context when a relevant passage spans two chunks.

**Q2. What is the difference between fixed‑size and semantic chunking?**

Fixed‑size uses a uniform token count regardless of document structure, while semantic chunking respects natural boundaries like headings or paragraphs before applying a size limit.

**Q3. How does chunk metadata help in RAG?**

Metadata (e.g., source file, section title) lets the downstream LLM reference where the retrieved text came from, which is essential for traceability and compliance.

**Q4. When would you choose a sliding‑window approach over semantic chunking?**

When the document lacks clear structural markers or when you need exhaustive coverage with guaranteed token limits, a sliding window provides a simple, uniform solution.

**Q5. What are common pitfalls when designing a chunking pipeline?**

Choosing chunks that are too large for the model, forgetting overlap, and not storing enough metadata are typical mistakes that lead to truncated answers or untraceable results.

---

> AI-generated study note. Verify important details with official documentation.
