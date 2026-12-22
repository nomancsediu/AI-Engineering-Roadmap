# Video script: Chunking strategies

## Scene 1: Why Chunking Matters

On-screen:
- LLM context limits
- Efficiency of retrieval

Narration:

Large language models can only see a limited number of tokens at a time. Breaking documents into chunks lets us fetch only the most relevant pieces, saving cost and latency.

## Scene 2: Fixed‑Size Sliding Window

On-screen:
- Window size selection
- Overlap rationale

Narration:

We slide a window of, say, 512 tokens across the text, overlapping by 256 tokens so that context isn’t lost at the edges.

## Scene 3: Semantic Chunking

On-screen:
- Detect headings
- Merge until budget

Narration:

Instead of arbitrary cuts, we split at natural boundaries like headings or paragraphs, then combine them until we hit the token budget.

## Scene 4: Hybrid Strategy in Action

On-screen:
- Combine rules and size limits
- Add metadata

Narration:

A practical pipeline first respects headings, then enforces a max token count and adds overlap, while attaching source metadata for citation.

## Scene 5: From Chunks to Answers

On-screen:
- Embedding generation
- Vector search

Narration:

Each chunk gets an embedding, is stored in a vector DB, and at query time the most similar chunks are retrieved and fed to the LLM.

## Scene 6: Best Practices Recap

On-screen:
- Choose size based on model
- Keep overlap modest

Narration:

Pick a chunk size that fits comfortably within your model’s context window, use 20‑30% overlap, and always tag chunks with source information.
