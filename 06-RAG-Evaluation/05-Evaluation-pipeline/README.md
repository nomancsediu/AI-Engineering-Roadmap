# Evaluation pipeline

| | |
|:--|:--|
| **Module** | 6. RAG Evaluation |
| **Topic** | 5 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> An evaluation pipeline measures how well a Retrieval‑Augmented Generation (RAG) system returns relevant documents and produces accurate answers.

---

## Fundamentals

In a **RAG evaluation pipeline** you compare the system’s output against a ground‑truth reference. The pipeline usually has three stages:

1. **Retrieval evaluation** – compute metrics such as Recall@k, MRR, or MAP on the set of retrieved passages.
2. **Generation evaluation** – compare the LLM’s answer to the expected answer using lexical scores (BLEU, ROUGE) or semantic scores (BERTScore, embeddings similarity).
3. **End‑to‑end evaluation** – combine retrieval and generation scores, often with a weighted average or a task‑specific metric like Exact Match.

Typical components are a test dataset (queries, relevant docs, reference answers), a retrieval index, the LLM, and a metrics module. You run the pipeline automatically, log results, and iterate on prompts, chunking, or retriever parameters. Real AI products such as chat assistants, enterprise knowledge bases, and code‑search tools use this pipeline to keep their RAG quality in check before releasing updates.

---

## Workflow

```mermaid
flowchart TD
A[Load test dataset] --> B[Run retriever]
B --> C[Compute retrieval metrics]
C --> D[Pass retrieved docs to LLM]
D --> E[Generate answer]
E --> F[Compute generation metrics]
F --> G[Aggregate scores]
G --> H[Report & visualise]
```

---

## Example

### Example: Customer‑support FAQ bot
1. **Dataset** – 200 real customer questions, each with the correct FAQ article and a gold‑standard answer.
2. **Retrieval** – Use a BM25 index to pull the top‑5 articles for each question.
3. **Metrics** – Calculate Recall@5 (how often the correct article appears) and MRR.
4. **Generation** – Feed the retrieved articles to GPT‑4 with a prompt to answer the question.
5. **Scoring** – Compare the bot’s answer to the gold answer using ROUGE‑L and a cosine similarity of sentence embeddings.
6. **Aggregation** – Combine Recall@5 (0.78) and ROUGE‑L (0.62) into an overall quality score of 0.70.
7. **Decision** – If the score drops below a threshold, tweak the prompt or increase the number of retrieved passages.
This step‑by‑step loop shows how a simple RAG evaluation pipeline guides product improvements.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-6-5)

**Scenes**

1. Why evaluate RAG?
2. Building the test set
3. Running retrieval metrics
4. Scoring the generated answer
5. Aggregating and acting

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install sentence-transformers
import os, json, math
from pathlib import Path
from collections import defaultdict
from sentence_transformers import SentenceTransformer, util

def load_dataset(path):
    """Load a JSONL file with {query, relevant_ids, reference_answer}"""
    return [json.loads(line) for line in Path(path).read_text().splitlines()]

def dummy_retriever(query, k=5):
    # placeholder: return k fake doc ids and dummy texts
    return [(f"doc{i}", f"Content of document {i} about {query}") for i in range(k)]

def compute_recall_at_k(retrieved, relevant):
    return any(doc_id in relevant for doc_id, _ in retrieved)

def generate_answer(docs, query):
    # In real use call an LLM, here we concatenate docs
    return " ".join(text for _, text in docs) + f" Answer to: {query}"

def rouge_l(reference, hypothesis):
    # very naive token overlap as placeholder
    ref_set = set(reference.split())
    hyp_set = set(hypothesis.split())
    return len(ref_set & hyp_set) / len(ref_set)

def embed(texts, model):
    return model.encode(texts, convert_to_tensor=True)

model = SentenceTransformer('all-MiniLM-L6-v2')

def evaluate(dataset_path):
    data = load_dataset(dataset_path)
    scores = defaultdict(list)
    for item in data:
        query = item['query']
        relevant = set(item['relevant_ids'])
        reference = item['reference_answer']
        retrieved = dummy_retriever(query)
        scores['recall@5'].append(compute_recall_at_k(retrieved, relevant))
        answer = generate_answer(retrieved, query)
        scores['rouge_l'].append(rouge_l(reference, answer))
        # semantic similarity
        ref_emb = embed([reference], model)
        ans_emb = embed([answer], model)
        scores['semantic'].append(util.cos_sim(ref_emb, ans_emb).item())
    # aggregate
    agg = {k: sum(v)/len(v) for k, v in scores.items()}
    print(json.dumps(agg, indent=2))

if __name__ == "__main__":
    evaluate('test_dataset.jsonl')
```

File: [code/example.py](./code/example.py)

---

## Mini Project: FAQ Bot Quality Dashboard

**Goal:** Build a small RAG system for a product FAQ and create an automated evaluation dashboard that updates nightly.

**Steps**

1. Collect 100 real FAQ questions and label the correct article.
2. Index the articles with BM25 (e.g., using Whoosh or Elasticsearch).
3. Write a script that runs retrieval, calls OpenAI's gpt‑4o via API, and computes Recall@5, ROUGE‑L, and embedding similarity.
4. Store results in a CSV and plot trends with matplotlib.
5. Set a threshold; if any metric falls below it, send a Slack alert.

**Files to create:** `data/questions.jsonl`, `retriever.py`, `evaluate.py`, `dashboard.py`

**Stretch:** Add A/B testing to compare two prompt styles and visualize statistical significance.

Build this yourself and commit it inside the `project/` folder of this topic.

---

## Key Takeaways

- RAG quality depends on both retrieval relevance and generation fidelity.
- Standard IR metrics plus lexical/semantic scores give a complete picture.
- Automated pipelines let you iterate quickly and keep production models in check.

---

## Interview Questions

**Q1. What are the main components of a RAG evaluation pipeline?**

It consists of a test dataset, a retrieval step with metrics like Recall@k, a generation step with scores such as ROUGE or BERTScore, and an aggregation layer that combines the two into an overall quality metric.

**Q2. Why do we need both lexical and semantic metrics for generation evaluation?**

Lexical metrics capture exact wording overlap, which is useful for factual answers, while semantic metrics detect meaning similarity even when phrasing differs, giving a more robust assessment of answer quality.

**Q3. How would you handle a situation where Recall@5 is high but ROUGE‑L is low?**

The retriever is finding the right documents, but the LLM isn’t using them effectively. You would investigate prompt design, context length, or fine‑tune the model to improve answer synthesis.

**Q4. What is Mean Reciprocal Rank and when is it preferred over simple recall?**

MRR measures the position of the first relevant document, rewarding systems that rank the correct answer higher. It’s preferred when ranking quality matters more than just presence in the top‑k.

**Q5. Can you automate RAG evaluation in a CI/CD pipeline? Briefly describe how.**

Yes. Store a fixed test set in the repo, run the evaluation script as a CI job after each build, publish the aggregated metrics as artifacts, and fail the build if any metric drops below a defined threshold.

---

> AI-generated study note. Verify important details with official documentation.
