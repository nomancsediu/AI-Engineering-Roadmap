# Query rewriting

| | |
|:--|:--|
| **Module** | 5. RAG |
| **Topic** | 7 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Query rewriting transforms a user question into a more effective form for retrieval or LLM prompting, improving relevance and recall.

---

## Fundamentals

**Query rewriting** is a preprocessing step that takes the original user input and produces a new query that is easier for the retrieval system or language model to handle. 
- It can **expand** ambiguous terms, **normalize** synonyms, or **add** context that the system otherwise would miss. 
- Common techniques include **synonym substitution**, **spell correction**, **adding temporal constraints**, and **generating multiple paraphrases**. 
- In a RAG pipeline, the rewritten query is fed to the vector store or search engine, yielding a richer set of documents that the LLM can synthesize. 
- Modern systems often use a small LLM (e.g., GPT‑3.5) to generate rewrites on‑the‑fly, prompting it with "Rewrite the question to be more specific for a knowledge base search". 
- The rewritten query is then combined with the original (or used alone) to retrieve passages, reducing hallucination and improving answer precision. 
**Where it is used:** Search engines, customer‑support bots, and enterprise knowledge‑base assistants all rely on query rewriting to bridge the gap between natural user language and the indexed content.


---

## Workflow

```mermaid
flowchart TD
A[User asks question] --> B[Pre‑process (clean, lower‑case)]
B --> C[LLM generates rewrite]
C --> D[Rewrite sent to vector store]
D --> E[Retrieve top documents]
E --> F[Combine docs with original query]
F --> G[LLM generates answer]
G --> H[Return answer to user]
```

---

## Example

**Scenario:** A customer asks, *"How do I reset my password?"* on a SaaS support portal.
1. **Original query** is sent to the query‑rewriter LLM with a prompt: *"Rewrite the question to include product name and possible authentication methods."*
2. The LLM returns: *"How can I reset my password for the Acme Cloud dashboard using email or SSO?"*
3. This rewritten query is used to search the support article index, pulling the exact article about password reset procedures.
4. The retrieved article is fed to the answer‑generation LLM together with the original user question.
5. The final response includes step‑by‑step instructions tailored to the product, reducing the need for follow‑up clarification.


---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-5-7)

**Scenes**

1. Why rewrite?
2. Common rewrite tactics
3. LLM‑powered rewrites
4. Integrating into RAG
5. Real‑world impact

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai tiktoken
import os, json
from openai import OpenAI

def rewrite_query(user_query: str) -> str:
    """Use a small LLM to rewrite the query for better retrieval.
    Returns the rewritten string.
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    prompt = (
        "Rewrite the following user question so it is more specific for a knowledge‑base search. "
        "Keep it short and include any product name if possible.\n\n"
        f"User: {user_query}\nRewrite:" 
    )
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=60,
    )
    return response.choices[0].message.content.strip()

# Example usage
if __name__ == "__main__":
    q = "How do I reset my password?"
    print("Original:", q)
    print("Rewritten:", rewrite_query(q))
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Query rewriting bridges natural language and retrieval systems
- LLMs can generate high‑quality rewrites with a simple prompt
- Rewrites improve relevance, reduce hallucination, and are standard in production RAG pipelines

---

## Interview Questions

**Q1. What is the purpose of query rewriting in a RAG system?**

It transforms the user’s natural question into a form that retrieves more relevant documents, improving the downstream answer quality.

**Q2. Name two common techniques used in manual query rewriting.**

Synonym expansion and adding missing context such as product names or time frames.

**Q3. How can a small LLM be used for query rewriting?**

By prompting it with a short instruction like "Rewrite the question for a knowledge‑base search," optionally providing few‑shot examples to control style.

**Q4. Why might you keep both the original and rewritten query in the pipeline?**

The original captures the user’s intent while the rewritten query improves retrieval; combining both lets the generator reference the exact wording the user used.

**Q5. What measurable impact does query rewriting have on AI‑powered support bots?**

It typically raises recall of relevant documents, lowers hallucination rates, and leads to higher user satisfaction scores.

---

> AI-generated study note. Verify important details with official documentation.
