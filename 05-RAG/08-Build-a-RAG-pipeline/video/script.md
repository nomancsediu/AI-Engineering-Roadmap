# Video script: Build a RAG pipeline

## Scene 1: What is RAG?

On-screen:
- Definition of Retrieval‑Augmented Generation
- Why plain LLMs can hallucinate

Narration:

In this segment we introduce Retrieval‑Augmented Generation, a technique that couples a search engine with a language model to produce factual answers.

## Scene 2: Preparing the Knowledge Base

On-screen:
- Chunking documents
- Generating embeddings

Narration:

We walk through how to turn raw PDFs and web pages into searchable vector chunks using an embedding model.

## Scene 3: Building the Index

On-screen:
- FAISS basics
- Persisting the index

Narration:

Here we set up a FAISS index, add our vectors, and save it for fast similarity lookup.

## Scene 4: Query Time Flow

On-screen:
- Embedding the query
- Nearest‑neighbor search
- Prompt assembly

Narration:

When a user asks a question, we embed it, retrieve the top matches, and craft a prompt that includes those snippets.

## Scene 5: Generating the Answer

On-screen:
- Calling the LLM
- Returning citations

Narration:

Finally we send the enriched prompt to the LLM, get a grounded response, and optionally attach source references.

## Scene 6: Wrap‑up and Best Practices

On-screen:
- Chunk size tips
- Latency considerations

Narration:

We close with practical advice on chunk sizing, index refresh, and keeping latency low for production use.
