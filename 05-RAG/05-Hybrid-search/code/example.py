# pip install openai faiss-cpu elasticsearch
import os, json
from openai import OpenAI
import faiss, numpy as np
from elasticsearch import Elasticsearch

# Load embeddings and docs (mock data for demo)
embeddings = np.random.rand(100, 1536).astype('float32')  # 100 docs
faiss_index = faiss.IndexFlatL2(1536)
faiss_index.add(embeddings)

es = Elasticsearch(os.getenv('ES_URL', 'http://localhost:9200'))
# Assume index "helpdesk" already contains the same 100 docs with field "content"

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def hybrid_search(query, k=5, dense_weight=0.6):
    # 1. Dense lookup
    resp = client.embeddings.create(model='text-embedding-ada-002', input=query)
    q_vec = np.array(resp.data[0].embedding, dtype='float32').reshape(1, -1)
    _, dense_ids = faiss_index.search(q_vec, k)
    dense_scores = np.linalg.norm(embeddings[dense_ids[0]] - q_vec, axis=1)
    # 2. Sparse lookup
    es_res = es.search(index='helpdesk', body={
        'size': k,
        'query': {'match': {'content': query}}
    })
    sparse_ids = [hit['_id'] for hit in es_res['hits']['hits']]
    sparse_scores = [hit['_score'] for hit in es_res['hits']['hits']]
    # 3. Normalize and fuse
    dense_norm = (dense_scores.max() - dense_scores) / (dense_scores.max() - dense_scores.min())
    sparse_norm = (np.array(sparse_scores) - min(sparse_scores)) / (max(sparse_scores) - min(sparse_scores))
    fused = dense_weight * dense_norm[:len(sparse_norm)] + (1-dense_weight) * sparse_norm
    top_idx = np.argsort(-fused)[:k]
    # Return combined doc ids (here we just return dense ids for simplicity)
    return dense_ids[0][top_idx].tolist()

if __name__ == '__main__':
    q = "How do I reset my VPN password?"
    results = hybrid_search(q)
    print('Top doc ids:', results)
