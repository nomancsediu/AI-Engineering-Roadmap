# Faithfulness and answer relevance

| | |
|:--|:--|
| **Module** | 6. RAG Evaluation |
| **Topic** | 2 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Faithfulness measures how accurately a retrieval‑augmented generation (RAG) answer reflects the source documents, while answer relevance judges whether the answer addresses the user’s query.

---

## Fundamentals

In **RAG** systems the model first retrieves chunks of text and then generates an answer. **Faithfulness** checks that every factual statement in the answer can be traced back to the retrieved documents; any hallucinated claim reduces the score. Common metrics include **Exact Match**, **BLEU** on citations, and **FAITH** (a classifier that predicts if a sentence is supported by the source). 

**Answer relevance** looks at whether the response solves the user’s problem, regardless of source fidelity. It is measured with **semantic similarity** (e.g., cosine similarity of embeddings), **ROUGE/L** scores against a reference answer, or human rating scales. 

Both metrics are often combined: a highly relevant answer that is unfaithful can mislead users, while a perfectly faithful answer that misses the intent is useless. Evaluation pipelines therefore run a **retrieval check** (does the answer cite a retrieved chunk?) followed by a **relevance check** (does the answer answer the question?). 

Real AI products such as enterprise knowledge‑base chatbots and customer‑support assistants use these metrics to tune retrieval thresholds, rank candidate answers, and trigger fallback to human agents when faithfulness drops.

---

## Workflow

```mermaid
flowchart TD
A[User Query] --> B[Retrieve Documents]
B --> C[Generate Draft Answer]
C --> D[Faithfulness Check]
D -->|Pass| E[Relevance Check]
D -->|Fail| F[Regenerate or Flag]
E -->|Pass| G[Return Answer]
E -->|Fail| H[Ask Clarifying Question]
F --> G
H --> G
```

---

## Example

### Real‑life Example: Internal Help‑Desk Bot
1. **User asks**: *"How do I reset my VPN password?"*
2. **Retrieval** pulls three policy documents containing the VPN reset procedure.
3. **Generator** creates: *"To reset your VPN password, go to the portal, click *Reset*, and follow the email link. The process takes about 5 minutes.*"
4. **Faithfulness check** scans the answer and finds that the phrase *"click Reset"* appears verbatim in Document 2, so it passes.
5. **Relevance check** computes embedding similarity between the query and the answer; the score is high, confirming the answer addresses the query.
6. The bot returns the answer. If the faithfulness step had failed (e.g., it mentioned a non‑existent step), the system would either regenerate or ask the user for clarification.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-6-2)

**Scenes**

1. Intro to Faithfulness
2. Measuring Faithfulness
3. Answer Relevance Basics
4. Combined Evaluation Pipeline
5. Real Product Example

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai sentence-transformers
import os, json, re
from openai import OpenAI
from sentence_transformers import SentenceTransformer, util

# Load models
embedder = SentenceTransformer('all-MiniLM-L6-v2')
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def retrieve(query, docs, top_k=3):
    """Simple lexical retrieval: return top_k docs containing query words"""
    tokens = set(re.findall(r"\w+", query.lower()))
    scored = []
    for doc in docs:
        words = set(re.findall(r"\w+", doc.lower()))
        score = len(tokens & words)
        scored.append((score, doc))
    scored.sort(reverse=True)
    return [d for _, d in scored[:top_k]]

def generate_answer(context, query):
    """Call OpenAI to generate answer using retrieved context"""
    prompt = f"Context:\n{context}\n\nQuestion: {query}\nAnswer:" 
    resp = client.chat.completions.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}], temperature=0.2)
    return resp.choices[0].message.content.strip()

def faithfulness_check(answer, retrieved):
    """Return True if every sentence in answer appears in any retrieved doc"""
    sentences = re.split(r"(?<=[.!?])\s+", answer)
    for s in sentences:
        if not any(s.lower() in doc.lower() for doc in retrieved):
            return False
    return True

def relevance_check(answer, query, threshold=0.7):
    """Semantic similarity between answer and query using embeddings"""
    q_emb = embedder.encode(query, convert_to_tensor=True)
    a_emb = embedder.encode(answer, convert_to_tensor=True)
    sim = util.cos_sim(q_emb, a_emb).item()
    return sim >= threshold

# Example usage
documents = [
    "To reset your VPN password, open the portal and click Reset.",
    "The reset link is sent to your corporate email and expires in 10 minutes.",
    "If you encounter issues, contact IT support."
]
query = "How do I reset my VPN password?"
retrieved = retrieve(query, documents)
context = "\n".join(retrieved)
answer = generate_answer(context, query)
print('Answer:', answer)
print('Faithful?', faithfulness_check(answer, retrieved))
print('Relevant?', relevance_check(answer, query))
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Faithfulness ensures generated facts are grounded in retrieved sources.
- Relevance measures how well the answer satisfies the user’s intent.
- Production pipelines typically run faithfulness first, then relevance, to decide the final response.

---

## Interview Questions

**Q1. What is the difference between faithfulness and answer relevance in RAG evaluation?**

Faithfulness checks that every claim in the answer can be traced back to the retrieved documents, while relevance checks whether the answer actually addresses the user's question, regardless of source grounding.

**Q2. Why do we evaluate faithfulness before relevance?**

If an answer is unfaithful it may contain hallucinated facts that could mislead users; catching those errors early prevents irrelevant but factually incorrect content from being shown.

**Q3. Name two automatic metrics for measuring faithfulness.**

Exact match of citations and the FAITH classifier (a trained model that predicts if a sentence is supported by the source) are common automatic faithfulness metrics.

**Q4. How can embedding similarity be used for relevance checking?**

We embed the user query and the generated answer with a sentence‑transformer model and compute cosine similarity; a high similarity score indicates the answer is semantically aligned with the query.

**Q5. What fallback actions might a RAG system take when faithfulness fails?**

The system can regenerate the answer with a stricter prompt, retrieve additional documents, or fall back to a human operator or a clarification question.

---

> AI-generated study note. Verify important details with official documentation.
