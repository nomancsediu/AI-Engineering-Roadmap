# Building a test set

| | |
|:--|:--|
| **Module** | 6. RAG Evaluation |
| **Topic** | 3 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> A test set for RAG evaluation is a curated collection of queries with known correct answers used to measure retrieval and generation quality.

---

## Fundamentals

## Fundamentals of Building a RAG Test Set
- **Identify the domain**: Choose the knowledge area your RAG system will serve (e.g., product support, medical FAQs). The test set must reflect real user intents in that domain.
- **Gather real queries**: Collect actual user questions from logs, support tickets, or simulate them with prompt engineering. Aim for a diverse mix of phrasing, length, and difficulty.
- **Create ground‑truth answers**: For each query, write a concise, authoritative answer. Use existing documentation, subject‑matter experts, or a vetted knowledge base. The answer should be what you expect the RAG system to retrieve or generate.
- **Link to source documents**: Record the exact document IDs or URLs that contain the answer. This enables evaluation of the **retrieval** component (precision/recall) separately from the **generation** component.
- **Balance the set**: Include easy, medium, and hard queries, as well as some that have no answer in the corpus to test fallback behavior.
- **Format consistently**: Store the test set as JSON or CSV with fields like `query`, `ground_truth`, `source_ids`, and optional `metadata` (e.g., difficulty).
- **Validate**: Run a sanity check—ensure every query has a non‑empty answer and that source IDs actually exist in the index.

In real AI products, such test sets are used during continuous integration to catch regressions, to benchmark different retrieval strategies, and to report metrics like R‑Precision, MAP, or LLM‑based answer similarity.


---

## Workflow

```mermaid
flowchart TD
A[Define domain] --> B[Collect real queries]
B --> C[Write ground truth answers]
C --> D[Map answers to source docs]
D --> E[Balance difficulty levels]
E --> F[Store in structured format]
F --> G[Validate and clean]
G --> H[Use for automated evaluation]
```

---

## Example

### Real‑Life Example: Customer Support Bot for a SaaS Product
1. **Domain**: The bot helps users troubleshoot subscription billing issues.
2. **Query collection**: Extract 200 recent support tickets titled "Why was I charged twice?" "How do I change my plan?" etc.
3. **Ground‑truth**: Write a short answer for each, e.g., "If you see two charges, one is a pre‑authorization; the actual charge will appear within 24 hours. Contact support if both persist."
4. **Source mapping**: Link each answer to the relevant article in the knowledge base (e.g., `article_42.md`).
5. **Balancing**: Add 20 queries that have no answer in the docs to test the fallback path.
6. **Format**: Save as `test_set.json` with fields `{ "query": ..., "answer": ..., "source_ids": [...] }`.
7. **Validation**: Run a script that checks every `source_id` exists in the Elasticsearch index.
8. **Result**: The final file is fed to the CI pipeline to compute retrieval recall@5 and LLM answer similarity after each code change.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-6-3)

**Scenes**

1. Why a Test Set Matters
2. Choosing the Right Queries
3. Writing Ground Truth Answers
4. Linking Answers to Sources
5. Automating Validation

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install pandas tqdm
import os, json, random
import pandas as pd
from tqdm import tqdm

def load_documents(index_path):
    """Load a CSV of document_id, text for validation"""
    return pd.read_csv(index_path).set_index('document_id')

def validate_test_set(test_path, docs_df):
    """Check that every source_id in the test set exists in the document index"""
    with open(test_path, 'r', encoding='utf-8') as f:
        test_set = json.load(f)
    missing = []
    for entry in tqdm(test_set, desc='Validating'):
        for src in entry.get('source_ids', []):
            if src not in docs_df.index:
                missing.append((entry['query'], src))
    if missing:
        print(f"Found {len(missing)} missing source IDs:")
        for q, sid in missing[:10]:
            print(f"  Query: {q}\n  Missing source: {sid}\n")
    else:
        print('All source IDs are valid.')

if __name__ == '__main__':
    # Paths can be set via environment variables for flexibility
    TEST_SET = os.getenv('RAG_TEST_SET', 'test_set.json')
    DOC_INDEX = os.getenv('DOC_INDEX_CSV', 'documents.csv')
    docs = load_documents(DOC_INDEX)
    validate_test_set(TEST_SET, docs)
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- A test set pairs real queries with vetted answers and source IDs.
- Balancing difficulty and including no‑answer cases yields a realistic evaluation.
- Automated validation ensures the test set stays in sync with the document index.

---

## Interview Questions

**Q1. What are the essential components of a RAG test set?**

A RAG test set needs a set of user queries, a ground‑truth answer for each query, and the identifiers of the source documents that contain those answers. Optionally you can add metadata like difficulty or intent.

**Q2. Why should you include queries with no answer in the corpus?**

Including no‑answer queries tests how the system handles unknowns, ensuring it can gracefully fallback or say it doesn't know, which is important for user trust and safety.

**Q3. How do you validate that source IDs in the test set are correct?**

Load the current document index and programmatically check that each source ID listed for a query exists in the index. Report any missing IDs before running evaluation.

**Q4. What metrics can you compute with a well‑structured test set?**

You can compute retrieval metrics like Recall@k or MAP using the source IDs, and generation metrics such as BLEU, ROUGE, or LLM‑based similarity between the model's answer and the ground truth.

**Q5. How can a test set be integrated into a CI pipeline?**

Store the test set in version control, run a validation script on each commit, and then execute automated evaluation scripts that output metrics. Fail the build if metrics drop below a predefined threshold.

---

> AI-generated study note. Verify important details with official documentation.
