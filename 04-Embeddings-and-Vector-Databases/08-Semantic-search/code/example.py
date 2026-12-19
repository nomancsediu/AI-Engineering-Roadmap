# pip install openai faiss-cpu python-dotenv
import os, json
from openai import OpenAI
import faiss
import numpy as np
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embed(texts):
    resp = client.embeddings.create(model="text-embedding-ada-002", input=texts)
    return np.array([e.embedding for e in resp.data], dtype='float32')

# Sample FAQ data
faqs = [
    {"q": "How do I reset my password?", "a": "Go to Settings > Security and click Reset Password."},
    {"q": "How can I change my email address?", "a": "Update it in your profile page under Account Settings."},
    {"q": "What is the refund policy?", "a": "You can request a refund within 30 days of purchase."}
]

# Build index
questions = [f["q"] for f in faqs]
vecs = embed(questions)
index = faiss.IndexFlatL2(vecs.shape[1])
index.add(vecs)

def semantic_search(query, k=2):
    q_vec = embed([query])
    D, I = index.search(q_vec, k)
    results = []
    for idx in I[0]:
        results.append(faqs[idx]["a"])
    return results

# Example query
print(semantic_search("I forgot my login credentials"))
