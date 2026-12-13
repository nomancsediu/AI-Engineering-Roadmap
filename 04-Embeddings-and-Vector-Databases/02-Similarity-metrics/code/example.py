# pip install openai pinecone-client
import os, json
from openai import OpenAI
import pinecone

# Initialize clients
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
pinecone.init(api_key=os.getenv("PINECONE_API_KEY"), environment="us-west1-gcp")
index_name = "faq-index"
if index_name not in pinecone.list_indexes():
    pinecone.create_index(name=index_name, dimension=1536, metric="cosine")
index = pinecone.Index(index_name)

# Sample FAQs
faqs = [
    {"id": "1", "question": "How do I return a product?", "answer": "You can return within 30 days..."},
    {"id": "2", "question": "What shipping options are available?", "answer": "Standard and express..."},
]

# Embed and upsert
vectors = []
for faq in faqs:
    resp = openai_client.embeddings.create(model="text-embedding-ada-002", input=faq["question"])
    vec = resp.data[0].embedding
    vectors.append((faq["id"], vec, {"answer": faq["answer"]}))
index.upsert(vectors=vectors)

# Query function
def answer_question(user_q: str):
    q_vec = openai_client.embeddings.create(model="text-embedding-ada-002", input=user_q).data[0].embedding
    result = index.query(vector=q_vec, top_k=1, include_metadata=True)
    top = result.matches[0]
    return top.metadata["answer"]

print(answer_question("I want to send back my order"))
