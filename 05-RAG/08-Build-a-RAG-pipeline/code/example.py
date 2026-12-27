# pip install openai faiss-cpu python-dotenv
import os, json, faiss, numpy as np
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embed(texts):
    resp = client.embeddings.create(model="text-embedding-ada-002", input=texts)
    return np.array([e.embedding for e in resp.data], dtype='float32')

def build_index(docs):
    chunks, ids = [], []
    for i, doc in enumerate(docs):
        # simple split by 300 words
        words = doc.split()
        for j in range(0, len(words), 300):
            chunk = " ".join(words[j:j+300])
            chunks.append(chunk)
            ids.append(f"doc{i}_chunk{j//300}")
    vectors = embed(chunks)
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(vectors)
    return index, chunks, ids

def retrieve(query, index, chunks, k=3):
    q_vec = embed([query])
    D, I = index.search(q_vec, k)
    return [chunks[i] for i in I[0]]

def answer(query, index, chunks):
    context = retrieve(query, index, chunks)
    prompt = "Answer the question using only the following information:\n" + "\n---\n".join(context) + "\n\nQuestion: " + query
    resp = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}])
    return resp.choices[0].message.content

# Example usage
if __name__ == "__main__":
    docs = [open('policy.txt').read()]  # replace with your files
    idx, chunk_texts, _ = build_index(docs)
    print(answer("How many vacation days after five years?", idx, chunk_texts))
