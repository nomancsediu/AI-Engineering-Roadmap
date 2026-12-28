# pip install openai sentence-transformers faiss-cpu
import os, json
from openai import OpenAI
from sentence_transformers import SentenceTransformer
import faiss, numpy as np

# 1. Load embedding model
embedder = SentenceTransformer('all-MiniLM-L6-v2')

# 2. Build a tiny hybrid index (BM25 placeholder + dense)
corpus = [
    "California Civil Code section 1946.1 requires a 30‑day notice for month‑to‑month leases.",
    "Landlords must give 60 days notice for a year‑long lease termination in CA.",
    "Notice periods differ for commercial properties."
]
embeddings = embedder.encode(corpus, normalize_embeddings=True)
index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(np.array(embeddings, dtype='float32'))

# 3. Simple query expansion using OpenAI
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
user_query = "What notice period is required to end a residential lease in California?"
expansion_prompt = f"Rewrite the following question into two variants that could retrieve legal text.\nQuestion: {user_query}\nVariants:"
resp = client.chat.completions.create(model='gpt-4o-mini', messages=[{'role':'user','content':expansion_prompt}])
variants = resp.choices[0].message.content.strip().split('\n')

# 4. Retrieve dense matches for each variant
retrieved = []
for v in variants:
    vec = embedder.encode(v, normalize_embeddings=True)
    D, I = index.search(np.array([vec], dtype='float32'), k=3)
    for idx in I[0]:
        retrieved.append(corpus[idx])

# 5. Simple re‑ranking with OpenAI (cross‑encoder style)
rank_prompt = "Score the relevance of each passage to the original question on a scale of 1‑5. Return a JSON list of {\"passage\":..., \"score\":...}.\nQuestion: " + user_query + "\nPassages:\n" + "\n---\n".join(retrieved)
rank_resp = client.chat.completions.create(model='gpt-4o-mini', messages=[{'role':'user','content':rank_prompt}])
ranked = json.loads(rank_resp.choices[0].message.content)
ranked.sort(key=lambda x: x['score'], reverse=True)
top_passages = [p['passage'] for p in ranked[:2]]

# 6. Generate answer with FiD‑style prompt
fid_prompt = "Answer the question using the following passages. Cite the exact code sections.\nQuestion: " + user_query + "\nPassages:\n" + "\n---\n".join(top_passages)
answer = client.chat.completions.create(model='gpt-4o-mini', messages=[{'role':'user','content':fid_prompt}])
print(answer.choices[0].message.content)
