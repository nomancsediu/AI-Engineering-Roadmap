# Video script: Advanced RAG patterns

## Scene 1: Intro to Advanced RAG

On-screen:
- Why basic RAG often falls short
- Key goals of advanced patterns

Narration:

In this segment we explain the limitations of simple retrieve‑and‑generate pipelines and introduce the objectives of advanced RAG techniques.

## Scene 2: Hybrid Retrieval

On-screen:
- Sparse vs dense search
- Combining both for better recall

Narration:

We show how BM25 and vector similarity complement each other and how to merge their results.

## Scene 3: Multi‑Stage Retrieval

On-screen:
- Candidate generation
- Cross‑encoder re‑ranking

Narration:

Learn the two‑step process of pulling many documents first, then using a stronger model to pick the best few.

## Scene 4: Fusion‑in‑Decoder

On-screen:
- Feeding multiple passages
- Model attends separately

Narration:

Discover how FiD lets the language model consider several retrieved snippets independently during generation.

## Scene 5: Putting It All Together

On-screen:
- End‑to‑end pipeline
- Real product example

Narration:

We walk through a complete legal‑assistant pipeline, highlighting each advanced component and its impact on answer quality.
