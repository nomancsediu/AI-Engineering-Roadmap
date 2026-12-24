# Video script: Hybrid search

## Scene 1: Why Hybrid Search?

On-screen:
- Dense vs sparse strengths
- Common failure cases

Narration:

We start by looking at why pure vector or pure keyword search often falls short, and how combining them gives the best of both worlds.

## Scene 2: Building the Indexes

On-screen:
- Create FAISS index
- Load docs into Elasticsearch

Narration:

Next, we set up a vector index for semantic similarity and a keyword index for exact term matching.

## Scene 3: Query Processing

On-screen:
- Encode query
- Run both lookups

Narration:

When a user asks a question, we encode it, run the dense lookup, and simultaneously perform a BM25 search.

## Scene 4: Score Fusion

On-screen:
- Normalize scores
- Apply weighting

Narration:

We then normalize the two score lists and combine them using a simple linear weight or a learned model.

## Scene 5: Feeding RAG

On-screen:
- Select top passages
- Prompt the LLM

Narration:

Finally, the merged top passages are fed to the language model, which generates a grounded answer.

## Scene 6: Real Product Demo

On-screen:
- Help‑desk bot
- Improved accuracy metrics

Narration:

We wrap up with a demo of an internal help‑desk bot that uses hybrid search and see the measurable boost in relevance.
