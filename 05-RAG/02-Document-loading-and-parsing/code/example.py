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
