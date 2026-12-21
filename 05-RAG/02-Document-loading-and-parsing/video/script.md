# Video script: Document loading and parsing

## Scene 1: Why document loading matters

On-screen:
- LLMs need concrete text
- Different file formats require different loaders

Narration:

In this scene we explain that large language models can only work with plain text, so we must first bring documents into that form. Each format—PDF, HTML, Word—has its own quirks, and dedicated loaders handle those details.

## Scene 2: Cleaning and normalizing text

On-screen:
- Remove headers/footers
- Strip HTML tags
- Handle Unicode

Narration:

After loading we clean the raw content. This step removes repetitive headers, footers, and any markup that would confuse the model, leaving clean, searchable text.

## Scene 3: Chunking strategies

On-screen:
- Fixed size
- Sentence aware
- Semantic

Narration:

We explore three common ways to split text into chunks: simple fixed‑size windows, sentence‑aware splits that respect punctuation, and semantic splits that keep related ideas together.

## Scene 4: Adding metadata

On-screen:
- Source file
- Page number
- Timestamp

Narration:

Metadata tags each chunk with its origin, making it possible to trace a retrieved answer back to the exact page of a PDF or the URL of a web article.

## Scene 5: From chunks to vector store

On-screen:
- Generate embeddings
- Insert into FAISS
- Ready for retrieval

Narration:

Finally we turn each chunk into an embedding vector, store it in a fast similarity index like FAISS, and the system is ready to serve RAG queries.
