# Video script: ANN indexes and HNSW

## Scene 1: Why exact search fails

On-screen:
- Linear scan cost
- Scalability issue

Narration:

When you have millions of embeddings, checking each one is too slow. Approximate methods give us speed without huge accuracy loss.

## Scene 2: Small‑world graph intuition

On-screen:
- Shortcuts
- Local connections

Narration:

A small‑world graph connects nearby points tightly while also adding long‑range links, letting us hop quickly across the space.

## Scene 3: HNSW hierarchy explained

On-screen:
- Multiple layers
- Probabilistic insertion

Narration:

Higher layers contain fewer nodes, acting as highways. Insertion decides randomly which layers a point appears in.

## Scene 4: Search algorithm step‑by‑step

On-screen:
- Start top
- Greedy descent
- Candidate set

Narration:

We begin at the top, move toward closer nodes, and descend until we reach the bottom layer where we collect the best candidates.

## Scene 5: Putting it in a product

On-screen:
- Semantic search
- Chatbot retrieval

Narration:

Companies embed documents, index them with HNSW, and serve instant similarity results for search or conversational AI.
