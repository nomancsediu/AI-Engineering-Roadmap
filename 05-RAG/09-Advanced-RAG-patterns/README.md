# Advanced RAG patterns

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 9 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Advanced RAG patterns combine retrieval, generation, and post‑processing tricks to improve relevance, factuality, and efficiency of LLM‑powered applications.

---

## Fundamentals

## Fundamentals of Advanced RAG
- **Hybrid Retrieval**: combine sparse (BM25) and dense (vector) search to capture both keyword matches and semantic similarity.
- **Multi‑Stage Retrieval**: first fetch a large candidate set, then re‑rank with a cross‑encoder or LLM to pick the most relevant snippets.
- **Query Expansion**: use an LLM to rewrite the user query into multiple variants, then retrieve with each variant and merge results.
- **Contextual Compression**: after retrieval, run a summarizer or filter to shrink the context to the token budget while keeping key facts.
- **Fusion‑in‑Decoder (FiD)**: feed several retrieved passages as separate inputs to the decoder, letting the model attend to each passage independently.
- **Self‑Consistency / Majority Voting**: generate multiple answers from the same retrieved set and pick the most common response.
- **Tool‑augmented Generation**: after the LLM produces an answer, call a verifier or calculator tool to check facts or compute values.

These patterns appear in real products such as enterprise knowledge bases, code assistants, and customer‑support chatbots where raw retrieval alone is insufficient for high‑quality answers.

---

## Workflow

```mermaid
flowchart TD
A[User Query] --> B[Query Expansion]
B --> C[Hybrid Retrieval]
C --> D[Re‑ranking]
D --> E[Context Compression]
E --> F[FiD Generation]
F --> G[Self‑Consistency Voting]
G --> H[Tool Verification]
H --> I[Final Answer]
```

---

## Example

### Real‑life Example: Legal Document Assistant
1. **User asks**: “What are the notice periods for terminating a lease in California?”
2. **Query Expansion**: LLM rewrites the query into two variants – one focusing on “notice period lease termination” and another on “California landlord‑tenant law notice”.
3. **Hybrid Retrieval**: Both variants search a corpus using BM25 (keyword) and a dense vector index (semantic). Top 50 documents are returned.
4. **Re‑ranking**: A cross‑encoder scores each document for relevance to the original question; the top 5 are kept.
5. **Context Compression**: A summarizer condenses the 5 passages into a 300‑token brief preserving statutes and citations.
6. **FiD Generation**: The LLM receives the compressed brief as separate inputs and generates an answer that cites the exact code sections.
7. **Self‑Consistency**: The model is asked to answer three times; the most common wording is selected.
8. **Tool Verification**: A small rule‑based checker confirms that the cited code sections actually contain the quoted notice periods.
9. **Final Answer**: The assistant returns a concise, cited response to the user.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-9)

**Scenes**

1. Intro to Advanced RAG
2. Hybrid Retrieval
3. Multi‑Stage Retrieval
4. Fusion‑in‑Decoder
5. Putting It All Together

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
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
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Combine sparse and dense search for higher recall.
- Use multi‑stage retrieval and re‑ranking to keep token budgets low.
- FiD and post‑generation verification boost factuality in production.

---

## Interview Questions

**Q1. What is hybrid retrieval and why is it useful in RAG?**

Hybrid retrieval merges keyword‑based (sparse) search like BM25 with semantic (dense) vector search. It captures exact term matches while also finding paraphrased or conceptually similar passages, improving recall and relevance.

**Q2. Explain the purpose of a re‑ranking step in an advanced RAG pipeline.**

Re‑ranking takes a larger set of retrieved candidates and applies a stronger model—often a cross‑encoder or LLM—to score each document for relevance to the original query. This lets you keep only the most useful snippets while staying within token limits.

**Q3. What does Fusion‑in‑Decoder (FiD) do?**

FiD feeds multiple retrieved passages as separate inputs to the decoder, allowing the model to attend to each passage independently. This improves the model’s ability to synthesize information from several sources.

**Q4. How can you verify the factuality of a generated answer?**

After generation you can run a verification tool—such as a rule‑based checker, a citation validator, or a secondary LLM call—that cross‑checks cited facts against the original documents or external APIs, ensuring the answer is grounded.

**Q5. Why might you use query expansion in a RAG system?**

Query expansion creates alternative phrasings of the user’s question, increasing the chance that relevant documents are retrieved, especially when the corpus uses different terminology than the user’s wording.

---

> AI-generated study note. Verify important details with official documentation.
