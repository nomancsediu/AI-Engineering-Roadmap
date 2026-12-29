# Video script: Retrieval metrics

## Scene 1: Why Retrieval Metrics Matter

On-screen:
- Impact on answer quality
- Guide model selection

Narration:

When a RAG system pulls the wrong documents, the generated answer can be misleading. Metrics let us quantify that risk.

## Scene 2: Recall vs Precision

On-screen:
- Definitions
- Trade‑off example

Narration:

Recall measures coverage, precision measures relevance. High recall with low precision means you get everything but also a lot of noise.

## Scene 3: Mean Reciprocal Rank

On-screen:
- Formula
- Interpretation

Narration:

MRR averages the inverse rank of the first correct document, rewarding systems that place the right answer near the top.

## Scene 4: Computing nDCG

On-screen:
- Graded relevance
- Discount factor

Narration:

nDCG handles cases where some documents are more helpful than others, applying a logarithmic discount to lower ranks.

## Scene 5: Applying Metrics in Production

On-screen:
- Monitoring
- Iterative tuning

Narration:

Teams track these scores in CI pipelines, adjusting embeddings or retriever parameters whenever the numbers dip.
