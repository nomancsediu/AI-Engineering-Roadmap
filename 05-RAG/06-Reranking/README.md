# Reranking

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 6 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Reranking reorders retrieved documents using a more precise model to surface the most relevant results for a query.

---

## Fundamentals

When a **retrieval** step returns a set of candidate documents, they are often ranked by simple similarity scores (e.g., BM25). **Reranking** applies a stronger, usually neural, model to each candidate and produces a new relevance score. The process:
- Takes the top‑k results from the first stage (k is small, e.g., 10‑100).
- Encodes the query and each document, often with a cross‑encoder that looks at both together.
- Computes a relevance logit for each pair.
- Sorts the candidates by this logit, yielding the final order.
Key benefits are higher precision and better handling of nuanced language. The trade‑off is extra latency and compute cost, so rerankers are used only on a short list. Real AI products such as enterprise search, chat‑with‑documents assistants, and recommendation engines rely on reranking to deliver the most accurate answer to the user.

---

## Workflow

```mermaid
flowchart TD
A[User Query] --> B[Initial Retrieval (BM25/Vector)]
B --> C[Top K Candidates]
C --> D[Cross‑Encoder Reranker]
D --> E[Relevance Scores]
E --> F[Sort by Score]
F --> G[Final Ranked List]
G --> H[Answer Generation or Display]
```

---

## Example

### Real‑life example: Customer support FAQ bot
1. **User asks**: "How can I reset my password?"
2. **Initial retrieval** pulls 20 FAQ entries using a vector store.
3. **Reranker** (a cross‑encoder like `sentence‑transformers/all‑mpnet-base-v2`) scores each FAQ against the query.
4. The model returns higher scores for the exact "reset password" article and lower for unrelated topics.
5. The system sorts the list and selects the top 1‑2 entries.
6. The bot replies with the most relevant FAQ, improving user satisfaction.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-6)

**Scenes**

1. Why rerank?
2. Cross‑encoder basics
3. Pipeline overview
4. Implementation sketch
5. When to use reranking

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
import os
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# pip install transformers torch

# Load a cross‑encoder model that outputs a relevance logit
model_name = "cross-encoder/ms-marco-MiniLM-L-6-v2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)
model.eval()

query = "How do I change my billing address?"
# Simulated top‑k documents from initial retrieval
candidates = [
    "You can update your billing address in account settings.",
    "Our refund policy is 30 days.",
    "Contact support to change your subscription plan.",
]

scores = []
for doc in candidates:
    inputs = tokenizer(query, doc, return_tensors="pt", truncation=True, max_length=256)
    with torch.no_grad():
        logits = model(**inputs).logits.squeeze()
    scores.append(logits.item())

# Pair each doc with its score and sort descending
ranked = sorted(zip(candidates, scores), key=lambda x: x[1], reverse=True)
print("Reranked results:")
for doc, score in ranked:
    print(f"Score: {score:.4f} | Doc: {doc}")
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Reranking refines a short list of candidates with a more powerful model.
- Cross‑encoders evaluate query‑document pairs jointly for better relevance.
- Use reranking when answer quality outweighs the extra latency.

---

## Interview Questions

**Q1. What is the purpose of a reranker in a RAG system?**

A reranker reorders the initial retrieval results using a more accurate model, improving precision by promoting the most relevant documents to the top.

**Q2. Why do we limit reranking to the top‑k candidates instead of all retrieved documents?**

Reranking models are computationally expensive; limiting to a small set keeps latency acceptable while still gaining most of the quality boost.

**Q3. Explain the difference between a bi‑encoder and a cross‑encoder in the context of reranking.**

A bi‑encoder encodes query and document separately, enabling fast similarity search, while a cross‑encoder concatenates them and processes jointly, yielding richer relevance scores at higher cost.

**Q4. How would you handle latency concerns when adding a reranker to a production service?**

You can cache frequent query‑document scores, use a lightweight model, batch score multiple candidates, or fall back to the original ranking when latency budgets are exceeded.

**Q5. Name a real‑world product that uses reranking and describe its benefit.**

Enterprise search platforms like Elastic Enterprise Search use reranking to surface the most relevant internal documents, reducing time spent by employees searching for information.

---

> AI-generated study note. Verify important details with official documentation.
