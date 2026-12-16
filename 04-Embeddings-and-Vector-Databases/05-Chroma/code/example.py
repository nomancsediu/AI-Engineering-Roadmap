# pip install chromadb openai
import os
import chromadb
from chromadb.utils import embedding_functions
from openai import OpenAI

# Load API key from environment
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Helper to get an embedding from OpenAI
def get_embedding(text: str):
    resp = openai_client.embeddings.create(model="text-embedding-3-large", input=text)
    return resp.data[0].embedding

# Initialize Chroma client (in‑memory for demo)
client = chromadb.Client()
collection = client.create_collection(name="faq")

# Sample FAQ data
faqs = [
    {"id": "1", "question": "How do I reset my password?", "answer": "Click 'Forgot password' on the login page and follow the email link."},
    {"id": "2", "question": "What is the refund policy?", "answer": "We offer a 30‑day money‑back guarantee for all plans."},
]

# Add each FAQ to the collection
for faq in faqs:
    vec = get_embedding(faq["question"])
    collection.add(
        ids=[faq["id"]],
        embeddings=[vec],
        documents=[faq["answer"]],
        metadatas=[{"question": faq["question"]}]
    )

# Function to answer a user query
def answer_query(user_query: str, top_k: int = 2):
    q_vec = get_embedding(user_query)
    results = collection.query(query_embeddings=[q_vec], n_results=top_k)
    # Return the most relevant answer(s)
    return results["documents"][0]

# Demo
print(answer_query("I can't log in because I forgot my password"))
