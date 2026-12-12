# pip install openai pinecone-client
import os, json
from openai import OpenAI
import pinecone

# Initialize clients
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
pinecone.init(api_key=os.getenv("PINECONE_API_KEY"), environment="us-west1-gcp")
index = pinecone.Index("product‑embeddings")

# Sample product data
products = [
    {"id": "p1", "desc": "Wireless noise‑cancelling headphones with 30‑hour battery"},
    {"id": "p2", "desc": "Compact Bluetooth speaker, waterproof, 12 h playtime"},
    {"id": "p3", "desc": "Ergonomic office chair with lumbar support"}
]

# 1. Generate embeddings for each description
vectors = []
for p in products:
    resp = client.embeddings.create(model="text-embedding-ada-002", input=p["desc"])
    vec = resp.data[0].embedding
    vectors.append((p["id"], vec))

# 2. Upsert into Pinecone (id, vector)
index.upsert(vectors=vectors)

# 3. Query example
query = "headphones for long flights"
q_resp = client.embeddings.create(model="text-embedding-ada-002", input=query)
q_vec = q_resp.data[0].embedding

# 4. Search top 3 similar products
result = index.query(vector=q_vec, top_k=3, include_metadata=False)
print("Top matches:")
for match in result.matches:
    print(match.id, "score", match.score)
