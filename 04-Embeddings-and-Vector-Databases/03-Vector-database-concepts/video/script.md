# Video script: Vector database concepts

## Scene 1: Why Vectors?

On-screen:
- Text → numbers
- Capture meaning
- Enable math

Narration:

We start by turning words into numbers called embeddings. These vectors capture the meaning of the text, letting us compare items mathematically.

## Scene 2: From Text to Vector

On-screen:
- Call LLM API
- Get 1536‑dim array

Narration:

An LLM model, like OpenAI's embedding endpoint, receives a sentence and returns a high‑dimensional array that represents it.

## Scene 3: Storing in a Vector DB

On-screen:
- Create collection
- Upsert vectors + metadata

Narration:

We push each vector into a vector database, attaching the original document ID so we can retrieve the full record later.

## Scene 4: Query Time

On-screen:
- Embed query
- Nearest‑neighbor search

Narration:

When a user asks a question, we embed the query the same way and ask the DB for the most similar stored vectors.

## Scene 5: Result Delivery

On-screen:
- Fetch metadata
- Display answer

Narration:

The DB returns the IDs of the closest matches; we look up their full texts and present the best answer to the user.

## Scene 6: Production Tips

On-screen:
- Batch embeddings
- Monitor latency
- Use hybrid filters

Narration:

In production you batch embedding calls, monitor query latency, and often combine keyword filters with vector search for better relevance.
