# Prompt engineering basics

| | |
|:--|:--|
| **Module** | 2. Prompt and Context Engineering |
| **Topic** | 1 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Prompt engineering is the practice of designing and refining text inputs to guide large language models to produce desired, accurate, and useful outputs.

---

## Fundamentals

Prompt engineering starts with **clear intent**: know exactly what you want the model to do. Write the prompt in natural language, but be explicit about format, role, and constraints.

- **Role prompting**: tell the model to act as a specific persona, e.g., "You are a helpful Python tutor."
- **Instruction prompting**: give a direct command, such as "Explain how a binary search works in under 100 words."
- **Few‑shot prompting**: provide a few examples of input‑output pairs before the actual query to set the pattern.
- **Chain‑of‑thought**: ask the model to reason step‑by‑step, which improves accuracy on complex tasks.
- **Output constraints**: specify the desired format (JSON, bullet list, code block) so downstream parsing is reliable.

Iterate: test the prompt, examine the response, and tweak wording, order, or examples. Use **temperature** and **max_tokens** settings to control creativity and length. Prompt engineering is used in chat assistants, code generation tools, summarization services, and any product that relies on LLMs to transform user input into structured results.

---

## Workflow

```mermaid
flowchart TD
A[Define Goal] --> B[Choose Role]
B --> C[Write Instruction]
C --> D[Add FewShot Examples]
D --> E[Set Output Constraints]
E --> F[Run Model]
F --> G[Evaluate Response]
G --> H[Iterate Prompt]
```

---

## Example

### Real‑life Example: Generating a JSON summary of a news article
1. **Goal**: Get a concise JSON with title, date, and key points.
2. **Prompt**:
   ```
   You are a news summarizer. Read the article below and output a JSON object with fields "title", "date", and "points" (a list of three bullet points). Do not include any extra text.
   Article: "..." 
   ```
3. **Run** the LLM via an API call.
4. **Parse** the returned string as JSON.
5. **Use** the structured data in the app’s UI.
This workflow shows how role, instruction, and output constraints combine to produce machine‑readable results.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-2-1)

**Scenes**

1. What is Prompt Engineering?
2. Core Techniques
3. Designing a Prompt Step‑by‑Step
4. Hands‑On Example
5. Best Practices & Pitfalls

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
import os, json, requests

# pip install requests

API_KEY = os.getenv('OPENAI_API_KEY')
if not API_KEY:
    raise EnvironmentError('Set OPENAI_API_KEY env var')

def summarize_article(article_text: str) -> dict:
    """Send a prompt to OpenAI and return a JSON summary.
    Returns dict with keys: title, date, points (list)."""
    prompt = (
        "You are a news summarizer. Read the article below and output a JSON object with fields "
        "\"title\", \"date\", and \"points\" (a list of three bullet points). Do not include any extra text.\n"
        f"Article: \"{article_text}\""
    )
    response = requests.post(
        'https://api.openai.com/v1/chat/completions',
        headers={'Authorization': f'Bearer {API_KEY}', 'Content-Type': 'application/json'},
        json={
            'model': 'gpt-4o-mini',
            'messages': [{'role': 'user', 'content': prompt}],
            'temperature': 0.0,
            'max_tokens': 300,
        }
    )
    response.raise_for_status()
    content = response.json()['choices'][0]['message']['content']
    # The model should return pure JSON; parse safely
    return json.loads(content)

# Example usage
if __name__ == '__main__':
    article = "SpaceX launched another batch of Starlink satellites on Tuesday, expanding its broadband constellation. The launch used a Falcon 9 rocket from Cape Canaveral..."
    summary = summarize_article(article)
    print(json.dumps(summary, indent=2))
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Clear intent, role, and format guide LLMs to reliable outputs.
- Few‑shot examples and chain‑of‑thought improve accuracy on complex tasks.
- Iterative testing and low temperature are key for production‑ready prompts.

---

## Interview Questions

**Q1. What is the purpose of role prompting?**

Role prompting tells the model to adopt a specific persona or expertise, which biases its language and style toward that domain and helps produce more relevant answers.

**Q2. How does few‑shot prompting differ from a single instruction?**

Few‑shot prompting includes example input‑output pairs before the actual query, teaching the model the desired pattern and improving consistency, especially for formatting tasks.

**Q3. Why would you set temperature to 0 for a production prompt?**

A temperature of 0 makes the model deterministic, reducing randomness so the same prompt always yields the same output, which is essential for reliable APIs and downstream parsing.

**Q4. What are common output constraints you can add to a prompt?**

You can request a specific format such as JSON, a bullet list, or a code block, and explicitly ask the model not to add any extra text, making the response easy to parse programmatically.

**Q5. Describe a quick workflow to improve a failing prompt.**

First, isolate the problem (e.g., missing fields). Then add clarifying instructions or examples, lower temperature, and test again. Repeat until the response meets the required structure.

---

> AI-generated study note. Verify important details with official documentation.
