# Video script: Similarity metrics

## Scene 1: Why similarity matters

On-screen:
- Embeddings turn text into vectors
- Similarity tells us which vectors are close

Narration:

When we convert sentences into numbers, we need a way to compare them. Similarity metrics give us that yardstick.

## Scene 2: Cosine similarity explained

On-screen:
- Formula and intuition
- Normalization step

Narration:

Cosine similarity measures the angle between two vectors, ignoring their length. By normalizing, we focus on direction.

## Scene 3: Choosing a metric

On-screen:
- When to use cosine
- When dot product is enough

Narration:

Most text use cases pick cosine, but if your vectors are already unit‑length, the dot product is faster and equivalent.

## Scene 4: Vector DB query flow

On-screen:
- Index creation
- Metric selection
- Nearest‑neighbor search

Narration:

When you create an index, you tell the database which similarity function to use, and it handles the heavy lifting.

## Scene 5: Demo: FAQ retrieval

On-screen:
- Encode query
- Search DB
- Return answer

Narration:

Let's see a live example where a user question is turned into an embedding, searched, and the best FAQ is returned.
