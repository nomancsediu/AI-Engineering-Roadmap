# pgvector

| | |
|:--|:--|
| **Module** | 4. Embeddings and Vector Databases |
| **Topic** | 7 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> pgvector is a PostgreSQL extension that adds a column type for storing and efficiently searching high‑dimensional vector embeddings.

---

## Fundamentals

**pgvector** is a PostgreSQL extension that introduces a new column type called `vector`.  It lets you store dense numeric arrays—typically the output of an **embedding model**—directly in a relational table.  The extension ships with **distance functions** (L2, inner product, cosine) and **indexes** (IVF, HNSW) so you can perform fast **similarity search** using standard SQL queries.

- **Installation** – `CREATE EXTENSION IF NOT EXISTS vector;` after installing the server package (`pgvector` on apt, brew, or Docker). 
- **Schema** – Define a column like `embedding vector(1536)` where the number is the dimensionality of the vectors you will store. 
- **Inserting** – Convert a Python list or NumPy array to a string representation: `INSERT INTO docs (id, embedding) VALUES (1, '[0.12,0.34,…]');`.  Many ORMs have helpers for this.
- **Searching** – Use the `<->` operator for Euclidean distance or `#>` for inner product: `SELECT * FROM docs ORDER BY embedding <-> '[0.1,0.2,…]' LIMIT 5;`. 
- **Indexing** – Create an index to avoid a full table scan: `CREATE INDEX ON docs USING ivfflat (embedding vector_l2_ops) WITH (lists = 100);` or `USING hnsw (embedding vector_cosine_ops);`.

**pgvector** works inside the familiar PostgreSQL ecosystem, so you can combine vector search with relational filters, joins, and transactions.  Real‑world AI products use it for **semantic search**, **recommendation**, and **retrieval‑augmented generation**, where a user query is embedded and the most similar documents are fetched directly from the database.


---

## Workflow

```mermaid
flowchart TD
A[User query] --> B[Encode query with LLM]
B --> C[Store/query vector in pgvector]
C --> D[Similarity search using <->]
D --> E[Retrieve top‑k rows]
E --> F[Combine with metadata]
F --> G[Return results to user]
```

---

## Example

**Real‑life example: Semantic search over a product catalog**
1. **Collect data** – Each product has a title, description, and a pre‑computed embedding from OpenAI's `text-embedding-ada-002` (1536‑dim).
2. **Create table** –
   ```sql
   CREATE TABLE products (
       id SERIAL PRIMARY KEY,
       name TEXT,
       description TEXT,
       embedding VECTOR(1536)
   );
   ```
3. **Insert rows** – Convert each embedding to a string and insert.
4. **Build index** – `CREATE INDEX ON products USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);`
5. **Query** – When a user types "lightweight running shoes", encode the query, then run:
   ```sql
   SELECT name, description FROM products
   ORDER BY embedding <-> '[0.12,0.34,…]'
   LIMIT 5;
   ```
6. **Result** – The database returns the five most semantically similar products, which you display to the user.


---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-4-7)

**Scenes**

1. What is pgvector?
2. Installing the extension
3. Defining a vector column
4. Indexing for fast search
5. Running a similarity query
6. Putting it together in an app

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai psycopg2-binary pgvector
import os, json, psycopg2
from openai import OpenAI

# Connect to PostgreSQL (pgvector must be installed in the DB)
conn = psycopg2.connect(dsn=os.getenv('DATABASE_URL'))
cur = conn.cursor()

# Ensure table exists
cur.execute('''
CREATE TABLE IF NOT EXISTS docs (
    id SERIAL PRIMARY KEY,
    title TEXT,
    embedding VECTOR(1536)
);
''')
conn.commit()

# Function to get embedding from OpenAI
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
def embed(text):
    resp = client.embeddings.create(model='text-embedding-ada-002', input=text)
    return resp.data[0].embedding  # list of floats

# Insert a sample document
sample = "Fast lightweight running shoes with breathable mesh."
vec = embed(sample)
cur.execute('INSERT INTO docs (title, embedding) VALUES (%s, %s)', (sample, json.dumps(vec)))
conn.commit()

# Build an IVF index for cosine similarity (run once)
cur.execute('CREATE INDEX IF NOT EXISTS docs_cosine_idx ON docs USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);')
conn.commit()

# Query: find docs similar to a user prompt
query = "Looking for breathable running shoes"
q_vec = embed(query)
cur.execute('SELECT title FROM docs ORDER BY embedding <-> %s LIMIT 3;', (json.dumps(q_vec),))
for row in cur.fetchall():
    print('Result:', row[0])

cur.close(); conn.close()
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- pgvector adds a native vector column and distance operators to PostgreSQL
- Indexes like IVFFLAT or HNSW make similarity search fast and scalable
- You can combine vector search with regular SQL filters for powerful AI‑augmented queries

---

## Interview Questions

**Q1. What problem does pgvector solve compared to storing embeddings in a separate vector store?**

pgvector lets you keep embeddings inside the same relational database as your business data, eliminating the need for a separate service and allowing you to join vector search with traditional SQL filters.

**Q2. How do you create a vector column for 768‑dimensional embeddings?**

Use the VECTOR type with the dimension: `embedding VECTOR(768)` in the CREATE TABLE statement.

**Q3. Which index types does pgvector provide for approximate nearest neighbor search?**

pgvector supports IVFFLAT and HNSW indexes; IVFFLAT works with L2 or cosine distance, while HNSW offers graph‑based ANN with configurable ef parameters.

**Q4. Explain the difference between the `<->` and `#>` operators.**

`<->` computes Euclidean (L2) distance between two vectors, while `#>` computes inner‑product distance. For cosine similarity you typically store normalized vectors and use `<->` with a cosine‑optimized index.

**Q5. Can you filter vector search results by a relational condition? Give an example.**

Yes. For instance: `SELECT * FROM products WHERE category='shoes' ORDER BY embedding <-> $1 LIMIT 5;` filters to the "shoes" category before applying the similarity ranking.

---

> AI-generated study note. Verify important details with official documentation.
