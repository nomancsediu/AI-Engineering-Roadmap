# Video script: Retrieval strategies

## Scene 1: Why Retrieval Matters

On-screen:
- LLMs have limited knowledge cutoff
- External data fills gaps

Narration:

Large language models are powerful, but they only know what they were trained on. Retrieval lets us bring in up‑to‑date information so the model can answer current questions.

## Scene 2: Sparse vs Dense Retrieval

On-screen:
- BM25 uses word overlap
- Vector search captures meaning

Narration:

We compare two core approaches: lexical methods like BM25 that count matching words, and dense embedding methods that measure semantic similarity.

## Scene 3: Hybrid Retrieval in Action

On-screen:
- Combine scores
- Balance precision and recall

Narration:

A hybrid system adds the strengths of both methods, often by weighting the BM25 score and the vector similarity before picking the best documents.

## Scene 4: Multi‑Stage Pipelines

On-screen:
- Fast first stage
- Accurate re‑ranking

Narration:

First we pull a large candidate set with a cheap retriever, then we re‑rank those candidates with a more expensive cross‑encoder for higher quality.

## Scene 5: Putting It All Together

On-screen:
- Retrieve → Filter → LLM
- Real product example

Narration:

Finally we show how the retrieved passages are fed to the LLM, producing the answer you see in modern AI‑powered search and support tools.
