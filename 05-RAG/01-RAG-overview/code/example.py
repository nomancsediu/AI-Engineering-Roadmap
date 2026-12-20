# pip install openai faiss-cpu tqdm
import os, json, numpy as np, faiss, openai
from tqdm import tqdm

def load_documents(path):
    """Load plain‑text files from a folder."""
    docs = []
    for fname in os.listdir(path):
        if fname.endswith('.txt'):
            with open(os.path.join(path, fname), 'r', encoding='utf8') as f:
                docs.append({'id': fname, 'text': f.read()})
    return docs

def chunk_text(text, size=300):
    words = text.split()
    return [' '.join(words[i:i+size]) for i in range(0, len(words), size)]

def embed_batch(texts):
    resp = openai.embeddings.create(model='text-embedding-3-large', input=texts)
    return np.array([e.embedding for e in resp.data], dtype='float32')

def build_index(docs):
    chunks = []
    meta = []
    for doc in docs:
        for chunk in chunk_text(doc['text']):
            chunks.append(chunk)
            meta.append({'doc_id': doc['id']})
    embeddings = embed_batch(chunks)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    return index, chunks, meta

def retrieve(query, index, chunks, k=3):
    q_emb = embed_batch([query])
    D, I = index.search(q_emb, k)
    return [chunks[i] for i in I[0]]

def answer(query, index, chunks):
    sources = retrieve(query, index, chunks)
    prompt = f"Answer the question using only the following excerpts.\n\n" + "\n---\n".join(sources) + f"\n\nQuestion: {query}\nAnswer:"
    resp = openai.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}])
    return resp.choices[0].message.content

if __name__ == '__main__':
    openai.api_key = os.getenv('OPENAI_API_KEY')
    docs = load_documents('knowledge_base')
    idx, chunk_list, _ = build_index(docs)
    print(answer('How do I reset my password?', idx, chunk_list))
