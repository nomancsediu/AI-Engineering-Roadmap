# Video script: What are embeddings

## Scene 1: What are embeddings?

On-screen:
- Dense numeric vectors
- Capture meaning
- Enable similarity

Narration:

Embeddings turn words, sentences, or images into numbers that a computer can compare. They place similar items close together in a high‑dimensional space.

## Scene 2: How are they created?

On-screen:
- Pre‑trained models
- Text or image input
- Output vector

Narration:

A pre‑trained model processes your input and emits a fixed‑length vector. The model has learned this mapping from massive training data.

## Scene 3: Why vectors matter

On-screen:
- Fast distance calculations
- Easy to store
- Works with databases

Narration:

Numbers are cheap to store and you can compute similarity with simple math, which makes large‑scale search feasible.

## Scene 4: Embedding workflow

On-screen:
- Input → API → Vector → DB → Query → Results

Narration:

The typical pipeline: send text to an API, receive a vector, store it, and later retrieve similar vectors for a query.

## Scene 5: Real product example

On-screen:
- Product catalog
- Semantic search
- Better user experience

Narration:

We embed each product description, store them, and when a user searches, we compare the query vector to find the most relevant items.
