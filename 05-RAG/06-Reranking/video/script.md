# Video script: Reranking

## Scene 1: Why rerank?

On-screen:
- Retrieval gives many candidates
- Need higher precision

Narration:

We start with a broad search that returns many documents, but only a few are truly relevant. Reranking helps us pick the best ones.

## Scene 2: Cross‑encoder basics

On-screen:
- Joint encoding of query and doc
- Produces a single relevance score

Narration:

A cross‑encoder reads the query and each document together, allowing it to capture subtle interactions.

## Scene 3: Pipeline overview

On-screen:
- Initial retrieval → Reranker → Sorted results
- Typical latency trade‑off

Narration:

The pipeline first narrows down candidates, then applies the heavy model, and finally returns a sorted list.

## Scene 4: Implementation sketch

On-screen:
- Load model with HuggingFace
- Score each candidate
- Sort

Narration:

We'll see a short Python snippet that loads a transformer, scores documents, and reorders them.

## Scene 5: When to use reranking

On-screen:
- Enterprise search
- Chat‑with‑docs
- Recommendation

Narration:

Reranking shines in products where answer quality matters more than raw speed, like support bots or knowledge bases.
