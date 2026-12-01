# Chain-of-thought prompting

| | |
|:--|:--|
| **Module** | 2. Prompt and Context Engineering |
| **Topic** | 3 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Chain‑of‑thought prompting guides a language model to reason step‑by‑step before giving the final answer.

---

## Fundamentals

## What is Chain‑of‑Thought Prompting?
- **Chain‑of‑thought (CoT)** is a prompting technique that asks the model to generate an explicit reasoning trace before arriving at the answer.
- The model is given a cue such as *"Let's think step by step:"* or a few examples that show the reasoning process.
- By exposing the intermediate steps, the model can use its internal knowledge more effectively and avoid shortcuts that lead to errors.

## Why it works
- Large language models have been trained on text that often contains logical arguments, calculations, and explanations. When we ask them to *show their work*, they retrieve those patterns.
- The explicit chain reduces the chance of “hallucination” because each step can be checked for consistency.

## How to craft a CoT prompt
1. **Instruction** – tell the model to think out loud.
2. **Few‑shot examples** – provide 2‑3 examples where the reasoning is spelled out.
3. **Input** – present the new question and repeat the cue.

## Typical format
```
Answer the following question. Think step by step.
Q: <question>
A: Let's think step by step.
```
The model then continues with numbered or bullet points and ends with the final answer.

## Real‑world usage
CoT is used in math tutoring bots, legal reasoning assistants, and any AI product where correctness matters, such as code generation helpers that explain each line before outputting the final snippet.

---

## Workflow

```mermaid
flowchart TD
A[Receive user query] --> B[Add CoT cue and few‑shot examples]
B --> C[Send prompt to LLM]
C --> D[LLM generates step‑by‑step reasoning]
D --> E[Parse reasoning steps]
E --> F[Extract final answer]
F --> G[Return answer to user]
```

---

## Example

### Example: Calculating shipping cost
**Step 1 – Prompt construction**
```
Answer the question. Think step by step.
Q: A package weighs 2.5 kg and the rate is $4 per kg plus a $5 flat fee. What is the total cost?
A: Let's think step by step.
```
**Step 2 – Model output**
1. Multiply weight by rate: 2.5 kg × $4 = $10.
2. Add flat fee: $10 + $5 = $15.
**Answer:** $15.
**Step 3 – Application**
The system extracts the last line as the final answer and displays "$15" to the user.
This pattern can be reused for any arithmetic or logical query.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-2-3)

**Scenes**

1. Intro to Chain‑of‑Thought
2. Prompt Anatomy
3. Live Demo: Math Problem
4. Common Pitfalls
5. When to Use CoT

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
import os
import openai  # pip install openai

# Load API key from environment
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("Set OPENAI_API_KEY environment variable")
openai.api_key = api_key

def chain_of_thought(question: str) -> str:
    """Send a CoT prompt to GPT‑3.5‑turbo and return the final answer."""
    prompt = (
        "Answer the following question. Think step by step.\n"
        f"Q: {question}\n"
        "A: Let's think step by step."
    )
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    # The model returns a single string with reasoning and answer
    text = response.choices[0].message.content.strip()
    # Assume the final answer is after the last line containing "Answer:" or after the last period
    lines = [ln for ln in text.split('\n') if ln]
    final = lines[-1]
    if "Answer:" in final:
        final = final.split("Answer:")[-1].strip()
    return final

if __name__ == "__main__":
    q = "A package weighs 2.5 kg and the rate is $4 per kg plus a $5 flat fee. What is the total cost?"
    print("Question:", q)
    print("Answer:", chain_of_thought(q))
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Ask the model to think step by step to improve accuracy.
- Provide few‑shot examples that show the reasoning format.
- Extract the final answer after the reasoning chain.

---

## Interview Questions

**Q1. What is chain‑of‑thought prompting?**

It is a technique that asks a language model to generate an explicit reasoning trace before giving the final answer, usually by adding a cue like “Let’s think step by step.”

**Q2. Why does CoT improve answer quality?**

The model retrieves patterns of logical reasoning from its training data, and the intermediate steps help it avoid shortcuts and catch inconsistencies, leading to more accurate results.

**Q3. How would you construct a CoT prompt for a math problem?**

Start with an instruction to think step by step, include a few examples that show numbered reasoning, then present the new question followed by the same cue.

**Q4. What are common pitfalls when using CoT?**

Over‑prompting with too many instructions, ambiguous step formats, or failing to parse the final answer correctly can reduce effectiveness.

**Q5. Name a real‑world product that benefits from chain‑of‑thought prompting.**

AI tutoring platforms use CoT to show students the reasoning behind solutions, improving trust and learning outcomes.

---

> AI-generated study note. Verify important details with official documentation.
