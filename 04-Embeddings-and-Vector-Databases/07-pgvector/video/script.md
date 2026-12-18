# Video script: pgvector

## Scene 1: What is pgvector?

On-screen:
- Extension adds vector type
- Stores embeddings in PostgreSQL

Narration:

pgvector is a PostgreSQL extension that lets you store high‑dimensional vectors directly in a table. It brings similarity search into the relational world.

## Scene 2: Installing the extension

On-screen:
- apt/brew install
- CREATE EXTENSION

Narration:

First install the server package for your OS, then enable it in your database with CREATE EXTENSION IF NOT EXISTS vector.

## Scene 3: Defining a vector column

On-screen:
- vector(1536) type
- matches embedding size

Narration:

You declare a column as VECTOR with the dimensionality that matches the embeddings your model produces.

## Scene 4: Indexing for fast search

On-screen:
- IVFFLAT or HNSW
- choose distance metric

Narration:

Create an index—IVFFLAT for Euclidean or cosine, HNSW for approximate nearest neighbor—to avoid scanning the whole table.

## Scene 5: Running a similarity query

On-screen:
- <-> operator
- ORDER BY … LIMIT

Narration:

Use the <-> operator in a SELECT statement to order rows by distance to the query vector and fetch the top‑k results.

## Scene 6: Putting it together in an app

On-screen:
- Encode query
- SQL search
- Return results

Narration:

In a web service you encode the user’s text, run the SQL similarity query, and send the most relevant rows back to the front‑end.
