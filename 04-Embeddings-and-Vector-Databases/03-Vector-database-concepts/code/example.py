# pip install openai pinecone-client
import os, json
from openai import OpenAI
import pinecone

# Initialize clients
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
pinecone.init(api_key=os.getenv("PINECONE_API_KEY"), environment="us-west1-gcp")
index = pinecone.Index("faq-demo")

# 1. Load a small FAQ list
faqs = [
    {"id": "1", "question": "How do I reset my password?", "answer": "Click 'Forgot password' on the login page."},
    {"id": "2", "question": "Where can I find my invoices?", "answer": "Invoices are under Settings > Billing."},
]

# 2. Generate embeddings for each question
questions = [f["question"] for f in faqs]
resp = client.embeddings.create(model="text-embedding-ada-002", input=questions)
embeds = [e.embedding for e in resp.data]

# 3. Upsert into Pinecone with metadata
vectors = []
for f, vec in zip(faqs, embeds):
    vectors.append((f["id"], vec, {"answer": f["answer"]}))
index.upsert(vectors=vectors)

# 4. Query function
def semantic_search(query, top_k=2):
    q_emb = client.embeddings.create(model="text-embedding-ada-002", input=[query]).data[0].embedding
    result = index.query(vector=q_emb, top_k=top_k, include_metadata=True)
    return [(match.id, match.metadata["answer"], match.score) for match in result.matches]

# Example query
print(json.dumps(semantic_search("I forgot my password"), indent=2))
