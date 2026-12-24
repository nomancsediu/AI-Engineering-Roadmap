# Hybrid search

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 5 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Hybrid search combines dense vector similarity with traditional keyword matching to improve relevance in Retrieval‑Augmented Generation.

---

## Fundamentals

Hybrid search is a **retrieval technique** that merges two complementary signals:

- **Dense (vector) search**: embeddings from a language model capture semantic similarity, allowing the system to find documents that mean the same thing even if they use different words.
- **Sparse (keyword) search**: classic inverted‑index matching (e.g., BM25) scores exact term overlap, which is reliable for precise facts and rare terminology.

By weighting the scores from both methods, hybrid search mitigates the weaknesses of each: dense search can miss exact matches, while sparse search can overlook paraphrases. The typical pipeline is:
1. Encode the user query into an embedding.
2. Run a vector similarity lookup (e.g., FAISS, Annoy) to get top‑k semantically similar passages.
3. Run a keyword search (e.g., Elasticsearch, OpenSearch) on the same corpus to get another top‑k list.
4. **Combine** the two result sets, often by normalizing scores and applying a linear or learned weighting.
5. Return the merged list to the LLM for RAG.

Hybrid search is used in commercial AI products such as enterprise knowledge bases, customer‑support bots, and large‑scale search engines where both factual precision and semantic coverage are critical.

---

## Workflow

```mermaid
flowchart TD
A[User Query] --> B[Encode to Embedding]
A --> C[Keyword Analyzer]
B --> D[Vector Index Lookup]
C --> E[Keyword Index Lookup]
D --> F[Score Normalization]
E --> F
F --> G[Weighted Fusion]
G --> H[Top K Passages]
H --> I[Passages fed to LLM]
```

---

## Example

### Real‑life Example: Internal Help‑Desk Bot
1. **Collect documents**: PDFs of policy manuals, wiki pages, and ticket logs are stored in Elasticsearch.
2. **Create embeddings**: Each paragraph is encoded with `text‑embedding‑ada‑002` and stored in a FAISS index.
3. **User asks**: *"How do I reset my VPN password?"*
4. **Hybrid retrieval**:
   - The query is embedded and the FAISS index returns 5 semantically similar paragraphs.
   - The same query is sent to Elasticsearch; BM25 returns 5 exact‑match paragraphs containing the words *reset* and *VPN*.
5. **Score fusion**: Normalize both score lists, apply a 0.6 dense / 0.4 sparse weight, and re‑rank.
6. **RAG**: The top 3 merged passages are concatenated and sent to the LLM, which generates a concise answer with citations.
7. **Response**: The bot replies with step‑by‑step instructions and links to the source documents.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-5)

**Scenes**

1. Why Hybrid Search?
2. Building the Indexes
3. Query Processing
4. Score Fusion
5. Feeding RAG
6. Real Product Demo

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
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
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Hybrid search merges semantic and exact‑match signals for higher relevance.
- Score normalization and weighting are key to effective fusion.
- It is widely used in enterprise RAG systems, search engines, and support bots.

---

## Interview Questions

**Q1. What is hybrid search and why would you use it in a RAG system?**

Hybrid search combines dense vector similarity with sparse keyword matching. It improves relevance by capturing both semantic meaning and exact term overlap, which is crucial for accurate retrieval before feeding results to an LLM.

**Q2. How do you combine the scores from dense and sparse retrieval?**

Typically you normalize each score list to a common range (e.g., 0‑1) and then apply a weighted sum, such as 0.6 * dense + 0.4 * sparse. More advanced setups may learn the weights with a small ranking model.

**Q3. What are common tools for implementing the dense and sparse parts?**

FAISS, Annoy, or ScaNN are popular for vector indexes, while Elasticsearch, OpenSearch, or Solr provide BM25‑style keyword search. Both can be queried in parallel.

**Q4. Can you describe a failure mode of pure vector search that hybrid search mitigates?**

Pure vector search may miss rare technical terms or exact identifiers because embeddings smooth over specifics. Hybrid search adds a keyword layer that ensures those precise tokens are still considered.

**Q5. How would you evaluate the effectiveness of a hybrid search implementation?**

Use relevance metrics like NDCG or recall on a labeled query‑document set, comparing hybrid results against dense‑only and sparse‑only baselines. You can also measure downstream RAG performance, such as answer correctness or user satisfaction.

---

> AI-generated study note. Verify important details with official documentation.
