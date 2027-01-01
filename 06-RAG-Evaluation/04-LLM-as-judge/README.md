# LLM-as-judge

| | |
|:--|:--|
| **Module** | 6. RAG Evaluation |
| **Topic** | 4 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> LLM-as-judge is the practice of using a large language model to automatically score or rank generated answers by comparing them to reference criteria.

---

## Fundamentals

When you build a Retrieval‑Augmented Generation (RAG) system you often need to know how good the generated answer is. **LLM‑as‑judge** replaces human annotators with a separate LLM that reads the answer, the source documents, and a rubric, then returns a numeric score or a verdict such as *Correct*, *Partially correct*, or *Incorrect*.

Key steps:
- **Prompt design**: Write a clear instruction that tells the judge LLM what to evaluate (e.g., factual correctness, relevance, completeness).
- **Reference data**: Provide the original query, the retrieved passages, and the model’s answer.
- **Scoring rubric**: Define a scale (0‑5, 1‑10) or categorical labels and embed it in the prompt.
- **Batch inference**: Send many evaluation requests to the judge LLM, usually via an API like OpenAI’s `gpt‑4o`.
- **Aggregation**: Average scores or compute precision/recall metrics across the dataset.

Why it works: modern LLMs have strong reasoning abilities and can follow explicit evaluation instructions, making them reliable proxies for humans on many tasks. However, they inherit the same biases as the base model, so you should validate a sample with real judges.

**Real‑world use**: Companies such as OpenAI, Anthropic, and many startup RAG platforms use LLM‑as‑judge to automatically monitor answer quality, trigger re‑ranking of retrieved chunks, or fine‑tune their generation models.


---

## Workflow

```mermaid
flowchart TD
A[User query] --> B[Retrieve relevant docs]
B --> C[Generate answer with LLM]
C --> D[Create judge prompt]
D --> E[Call judge LLM API]
E --> F[Receive score/label]
F --> G[Log metric & optionally re‑rank]
G --> H[Return final answer to user]
```

---

## Example

### Real‑life example: FAQ bot for a banking app
1. **User asks**: *"How do I reset my online banking password?"*
2. **Retriever** pulls three policy documents about password reset.
3. **Generator** (GPT‑4) produces an answer summarizing the steps.
4. **Judge prompt** is built:
   ```
   Evaluate the answer for factual correctness and completeness.
   Query: How do I reset my online banking password?
   Retrieved: [doc1 excerpt], [doc2 excerpt], [doc3 excerpt]
   Answer: <generated text>
   Return a score 0‑5 where 5 is completely correct.
   ```
5. **Judge LLM** (gpt‑4o) returns `Score: 4` because it missed the step about contacting support for locked accounts.
6. The system logs the score, flags the answer for review, and optionally re‑generates with a stronger prompt.


---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-6-4)

**Scenes**

1. Intro to LLM‑as‑judge
2. Designing the judge prompt
3. Calling the judge API
4. Aggregating and acting on scores
5. Pitfalls and validation

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
import os, json, time
import openai  # pip install openai

# Load API key from environment
openai.api_key = os.getenv("OPENAI_API_KEY")

def judge_answer(query, docs, answer, model="gpt-4o-mini"):
    """Send a single evaluation request to the judge LLM and return a numeric score (0‑5)."""
    prompt = (
        f"Evaluate the following answer for factual correctness and completeness.\n"
        f"Query: {query}\n"
        f"Retrieved documents: {json.dumps(docs)}\n"
        f"Answer: {answer}\n"
        f"Return a JSON object with a single field 'score' where 5 means perfectly correct."
    )
    response = openai.ChatCompletion.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    # Extract JSON from the model's reply
    try:
        result = json.loads(response.choices[0].message.content.strip())
        return result.get("score", None)
    except json.JSONDecodeError:
        return None

# Example usage
if __name__ == "__main__":
    q = "How do I reset my online banking password?"
    retrieved = ["Step 1: Go to login page.", "Step 2: Click 'Forgot password'.", "Step 3: Follow email link."]
    gen_answer = "Open the login page, click 'Forgot password', and follow the email link to set a new password."
    score = judge_answer(q, retrieved, gen_answer)
    print(f"Judge score: {score}")
    time.sleep(1)  # respect rate limits
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- LLM‑as‑judge lets you automatically score generated answers with a separate LLM.
- Prompt clarity and a well‑defined rubric are critical for reliable scores.
- Always validate a sample with human judges to catch systematic bias.

---

## Interview Questions

**Q1. What is LLM‑as‑judge and why is it useful in a RAG pipeline?**

LLM‑as‑judge is the technique of using a separate large language model to evaluate the quality of generated answers. It provides fast, scalable feedback on correctness, relevance, and completeness, allowing you to monitor and improve a RAG system without manual labeling.

**Q2. How do you design a prompt for a judge LLM?**

Include a clear instruction, the original user query, the retrieved context, the generated answer, and an explicit scoring rubric. Keep the prompt concise and ask the model to return a structured format like JSON.

**Q3. What are common pitfalls when relying on LLM‑as‑judge?**

The judge inherits the base model’s biases, may over‑rate fluent but inaccurate answers, and can be sensitive to prompt wording. Therefore you should periodically compare its scores against human judgments.

**Q4. How can you aggregate scores from many evaluations?**

Collect the numeric scores, compute averages, percentiles, or success rates, and log them to a monitoring dashboard. You can also use thresholds to trigger re‑ranking or regeneration of answers.

**Q5. When would you choose a human evaluator over an LLM judge?**

For high‑stakes domains (medical, legal), when the rubric is complex, or when you suspect the judge model’s bias could affect outcomes. Human review is also needed during the initial validation phase.

---

> AI-generated study note. Verify important details with official documentation.
