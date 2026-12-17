# pip install openai hnswlib
import os, json, numpy as np, hnswlib, openai

# Load API key from env
openai.api_key = os.getenv("OPENAI_API_KEY")

# 1. Sample data – a list of FAQ strings
faqs = [
    "How can I reset my password?",
    "What is the refund policy?",
    "How do I change my subscription plan?",
    "Where can I find the user guide?",
    "What payment methods are accepted?"
]

# 2. Encode FAQs using OpenAI embeddings (text-embedding-ada-002)
def embed(texts):
    resp = openai.Embedding.create(model="text-embedding-ada-002", input=texts)
    return np.array([e['embedding'] for e in resp['data']])

faq_vectors = embed(faqs)

# 3. Build HNSW index
dim = faq_vectors.shape[1]
index = hnswlib.Index(space='cosine', dim=dim)
index.init_index(max_elements=len(faqs), ef_construction=200, M=16)
index.add_items(faq_vectors, ids=np.arange(len(faqs)))
index.set_ef(50)  # query time accuracy/speed trade‑off

# 4. Query function
def answer_question(question, k=3):
    q_vec = embed([question])[0]
    labels, distances = index.knn_query(q_vec, k=k)
    results = [faqs[i] for i in labels[0]]
    return results, distances[0]

# 5. Demo
if __name__ == "__main__":
    q = "I forgot my login password"
    answers, dists = answer_question(q)
    print("Query:", q)
    print("Top matches:")
    for a, d in zip(answers, dists):
        print(f" - {a} (score {1-d:.3f})")
