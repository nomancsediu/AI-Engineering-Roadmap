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
