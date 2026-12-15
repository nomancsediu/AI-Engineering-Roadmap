# Video script: FAISS

## Scene 1: What is FAISS?

On-screen:
- Library for fast vector similarity
- Developed by Facebook AI

Narration:

FAISS stands for Facebook AI Similarity Search. It lets you store millions of vectors and find the nearest ones in milliseconds.

## Scene 2: Index Types Overview

On-screen:
- Flat: exact
- IVF: inverted file
- HNSW: graph based

Narration:

FAISS offers several index structures. Flat gives exact results but uses more memory, while IVF and HNSW trade some accuracy for speed.

## Scene 3: Training an Approximate Index

On-screen:
- Sample vectors
- Call index.train()
- Then add data

Narration:

Indexes like IVF need a training step where they learn centroids from a sample of your vectors before you can add the full dataset.

## Scene 4: Performing a Search

On-screen:
- Create query embedding
- index.search()
- Get IDs and distances

Narration:

At runtime you embed the query, call `search`, and receive the IDs of the nearest vectors along with similarity scores.

## Scene 5: FAISS in Production

On-screen:
- Semantic search
- Recommendation
- Duplicate detection

Narration:

Companies embed products, documents, or images and use FAISS to power fast, scalable similarity search in their services.
