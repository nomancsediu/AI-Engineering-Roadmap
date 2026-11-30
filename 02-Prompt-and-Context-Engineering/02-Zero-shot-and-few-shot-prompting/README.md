# Zero-shot and few-shot prompting

| | |
|:--|:--|
| **Module** | 2. Prompt and Context Engineering |
| **Topic** | 2 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Zero-shot prompting asks a model to perform a task without examples, while few-shot prompting provides a few task examples in the prompt.

---

## Fundamentals

## Zero‑shot Prompting
- You give the model a clear instruction and any necessary context, but **no examples** of the desired output.
- The model relies on its pre‑training knowledge to infer the task.
- Useful when you have no labeled examples or want a quick test.

## Few‑shot Prompting
- The prompt includes **k examples** (usually 1‑5) that demonstrate the input‑output mapping.
- Each example is formatted consistently, e.g., `Q: ... A: ...`.
- The model uses these demonstrations to pattern‑match and generalize to new inputs.
- The number of shots (k) trades off between prompt length and performance.

## Prompt Structure
1. **Task description** – a short sentence of what to do.
2. **Examples** (few‑shot only) – formatted pairs of input and expected output.
3. **New input** – the instance you want the model to answer.
4. **Answer placeholder** – often just `A:` so the model knows where to continue.

## Practical Tips
- Keep examples **concise** and **representative** of the variety you expect.
- Use **consistent formatting**; mismatched punctuation confuses the model.
- For zero‑shot, include any needed background information directly in the instruction.
- Test different numbers of shots; sometimes 2‑shot works better than 5‑shot due to token limits.

**Real‑world use**: Zero‑shot is common in ad‑hoc queries (e.g., “Summarize this article”). Few‑shot shines in custom assistants, data extraction pipelines, and code generation tools where a few demonstrations guide the model’s behavior.


---

## Workflow

```mermaid
flowchart TD
A[Define task and goal] --> B[Choose zero‑shot or few‑shot]
B --> C[Write clear instruction]
C --> D[Add examples if few‑shot]
D --> E[Insert new input]
E --> F[Call LLM API]
F --> G[Parse and post‑process output]
G --> H[Validate result]
```

---

## Example

### Real‑life Example: Extracting dates from emails
1. **Task**: Pull the meeting date from a user email.
2. **Prompt (few‑shot)**:
   ```
   Extract the meeting date.
   Email: "Hi, can we meet on March 5th at 3pm?"
   Date: March 5th
   Email: "Let's schedule for 12/12/2024."
   Date: 12/12/2024
   Email: "{new_email}"
   Date:
   ```
3. Replace `{new_email}` with the incoming email text.
4. Send the prompt to the LLM.
5. The model returns the date string, which you then store or use in a calendar API.
This approach works without training a custom NER model and adapts quickly to new email formats.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-2-2)

**Scenes**

1. What is Zero‑shot Prompting?
2. What is Few‑shot Prompting?
3. Prompt Anatomy
4. Design Tips
5. Real‑world Use Cases

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai
import os, json, textwrap
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_date(email_text: str) -> str:
    """Use few‑shot prompting to extract a meeting date from an email."""
    prompt = textwrap.dedent(f"""
    Extract the meeting date.
    Email: "Hi, can we meet on March 5th at 3pm?"
    Date: March 5th
    Email: "Let's schedule for 12/12/2024."
    Date: 12/12/2024
    Email: "{email_text}"
    Date:
    """)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        max_tokens=20,
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    sample = "Could we arrange a call on July 20th?"
    print("Extracted date:", extract_date(sample))
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Zero‑shot works with only an instruction; few‑shot adds a few examples.
- Consistent formatting and concise examples boost reliability.
- Prompt design directly impacts real‑world AI product performance.

---

## Interview Questions

**Q1. What is the main difference between zero‑shot and few‑shot prompting?**

Zero‑shot provides only a task description, while few‑shot includes a small number of input‑output examples to illustrate the desired behavior.

**Q2. When would you prefer zero‑shot over few‑shot?**

When you need a quick answer, have no example data, or want to keep the prompt short to stay within token limits.

**Q3. How does the number of shots affect prompt length and model performance?**

More shots increase token usage, which can hit model limits, but they often improve accuracy by giving clearer guidance. Finding a sweet spot (usually 1‑3 shots) is key.

**Q4. What formatting tip helps the model understand few‑shot examples?**

Use a consistent pattern like `Q: ... A: ...` or `Email: ... Date: ...` so the model can detect the input‑output mapping reliably.

**Q5. Give an example of a real product feature that relies on few‑shot prompting.**

A custom email assistant that extracts dates, names, or action items from incoming messages often uses few‑shot prompts to teach the model the extraction pattern.

---

> AI-generated study note. Verify important details with official documentation.
