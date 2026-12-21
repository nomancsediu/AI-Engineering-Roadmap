# Document loading and parsing

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 2 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Document loading and parsing converts raw files into structured text chunks that can be indexed for Retrieval‑Augmented Generation.

---

## Fundamentals

In a RAG pipeline the first step is to **load** documents from various sources (PDF, Word, HTML, plain text, databases, cloud storage). A *loader* abstracts the file format and returns the raw content as a string or binary blob.

Next comes **parsing** (or *splitting*). The raw content is often too large or contains markup, so we **clean** it (remove headers, footers, HTML tags) and **split** it into manageable chunks (e.g., 500‑1000 characters or 100‑200 tokens). Common split strategies are:
- **Character split** – simple fixed‑size windows.
- **Sentence split** – respects sentence boundaries.
- **Semantic split** – uses embeddings to keep related sentences together.

Each chunk is then **metadata‑enriched** (source file name, page number, timestamps) so that later retrieval can trace back to the original document.

The output of this stage is a list of dictionaries like `{ "text": "...", "metadata": {"source": "contract.pdf", "page": 3} }`. These chunks are fed to an **embedding model** and stored in a vector store for fast similarity search.

**Real‑world use**: Customer‑support bots ingest product manuals, policy PDFs, and knowledge‑base articles; e‑commerce search engines index catalog PDFs; legal tech tools parse contracts for clause retrieval.

---

## Workflow

```mermaid
flowchart TD
A[Start] --> B[Load raw file]
B --> C[Detect file type]
C --> D[Parse and clean content]
D --> E[Split into chunks]
E --> F[Add metadata]
F --> G[Generate embeddings]
G --> H[Store in vector DB]
H --> I[Ready for retrieval]
```

---

## Example

### Example: Building a FAQ bot for a SaaS product
1. **Collect PDFs** – download the product guide, API reference, and onboarding checklist.
2. **Load** – use `PyPDFLoader` to read each PDF and return raw text.
3. **Parse** – strip page numbers and table of contents, keep only the body.
4. **Split** – apply a `RecursiveCharacterTextSplitter` with a chunk size of 800 characters and an overlap of 100.
5. **Metadata** – attach the original file name and page number to each chunk.
6. **Embed** – send each chunk to `OpenAIEmbeddings` (or a local model) to get a vector.
7. **Store** – upsert the vectors into a `FAISS` index.
8. **Query** – when a user asks a question, retrieve the top‑k similar chunks and feed them to the LLM as context.
The bot can now answer detailed product questions by grounding its replies in the actual documentation.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-2)

**Scenes**

1. Why document loading matters
2. Cleaning and normalizing text
3. Chunking strategies
4. Adding metadata
5. From chunks to vector store

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install langchain openai faiss-cpu
import os
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS

# 1. Load PDF files
loaders = [PyPDFLoader(path) for path in ["guide.pdf", "api_reference.pdf"]]
documents = []
for loader in loaders:
    documents.extend(loader.load())

# 2. Split into chunks with overlap
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
chunks = splitter.split_documents(documents)

# 3. Add simple metadata (source file name is already present in doc.metadata)
for chunk in chunks:
    chunk.metadata.setdefault("source", chunk.metadata.get("source", "unknown"))

# 4. Create embeddings (requires OPENAI_API_KEY env var)
embeddings = OpenAIEmbeddings()

# 5. Build FAISS index
vectorstore = FAISS.from_documents(chunks, embeddings)

# Example query
query = "How do I reset my API key?"
results = vectorstore.similarity_search(query, k=3)
for r in results:
    print(f"Source: {r.metadata.get('source')}\nSnippet: {r.page_content[:200]}\n---")
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Loaders abstract file‑format specifics and return raw text.
- Chunking with overlap preserves context for downstream LLMs.
- Metadata ties each chunk back to its origin, enabling traceable answers.

---

## Interview Questions

**Q1. What is the purpose of a document loader in a RAG pipeline?**

A document loader reads files of various formats (PDF, HTML, Word) and converts them into a uniform plain‑text representation that the rest of the pipeline can process.

**Q2. Why do we split documents into chunks before embedding?**

LLM token limits and embedding models work best on short texts. Splitting creates manageable pieces, improves retrieval relevance, and allows overlap to preserve context across chunk boundaries.

**Q3. What kind of metadata should be attached to each chunk?**

Typical metadata includes the source filename, page or section number, timestamps, and any domain‑specific tags. This helps trace answers back to the original document and supports filtering.

**Q4. Explain the difference between character‑based and semantic chunking.**

Character‑based chunking cuts the text at fixed byte or token counts, ignoring linguistic boundaries. Semantic chunking uses embeddings or language models to group sentences that are semantically related, producing more coherent chunks.

**Q5. How does the choice of vector store affect retrieval speed?**

Vector stores like FAISS, Pinecone, or Weaviate implement efficient nearest‑neighbor search. In‑memory stores (FAISS) are fast for small to medium datasets, while managed services scale better for large corpora and provide additional features such as filtering.

---

> AI-generated study note. Verify important details with official documentation.
