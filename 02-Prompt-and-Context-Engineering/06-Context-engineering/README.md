# Context engineering

| | |
|:--|:--|
| **Module** | 2. Prompt and Context Engineering |
| **Topic** | 6 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Context engineering is the practice of designing and managing the input text given to a language model so it produces accurate, relevant, and safe responses.

---

## Fundamentals

## What is Context Engineering?
- **Context** is everything you feed a large language model (LLM) before it generates an answer: system prompts, user instructions, examples, and retrieved documents.
- **Engineering** means deliberately shaping that context to guide the model’s behavior, reduce hallucinations, and improve efficiency.

## Key Elements
- **System Prompt**: A static instruction that sets the model’s role (e.g., "You are a helpful Python tutor").
- **User Prompt**: The actual question or task from the end‑user.
- **Few‑Shot Examples**: Short input‑output pairs that demonstrate the desired format.
- **Retrieval Augmented Generation (RAG)**: Pulling relevant external data (documents, database rows) and appending it to the prompt.
- **Token Budget**: LLMs have a maximum token limit; context engineering balances detail with brevity.

## Practical Tips
- Keep the system prompt concise but explicit.
- Place the most important instructions **near the beginning** of the prompt.
- Use **clear delimiters** (e.g., ```---``` or JSON blocks) to separate sections.
- When using RAG, rank documents by relevance and truncate to fit the token budget.
- Test variations with A/B prompts and log metrics (accuracy, latency, cost).

**Where used?** Context engineering powers chat assistants, code generators, and search‑augmented Q&A systems by ensuring the model has the right information and constraints before it responds.

---

## Workflow

```mermaid
flowchart TD
A[Define System Prompt] --> B[Collect User Input]
B --> C[Retrieve Relevant Documents]
C --> D[Assemble Full Prompt]
D --> E[Send to LLM]
E --> F[Receive Response]
F --> G[Post‑process Output]
G --> H[Return to User]
```

---

## Example

### Real‑Life Example: Customer Support Bot
1. **System Prompt**: "You are a friendly support agent for Acme Corp. Answer only using the knowledge base provided. If you don't know, say you will forward the query."
2. **User Query**: "How do I reset my password?"
3. **RAG Retrieval**: Search the internal FAQ and pull the article titled *Password Reset*.
4. **Assemble Prompt**:
   ```
   System: You are a friendly support agent for Acme Corp...
   FAQ: [Password Reset steps...]
   User: How do I reset my password?
   ```
5. **LLM Call**: Send the assembled prompt to the model.
6. **Response**: The model returns the step‑by‑step reset instructions, citing the FAQ.
7. **Post‑process**: Strip any extra text, ensure no disallowed info, then send back to the user.
This flow shows how context engineering combines static instructions, dynamic user input, and retrieved knowledge to produce a reliable answer.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-2-6)

**Scenes**

1. Intro to Context Engineering
2. Components of a Prompt
3. Retrieval Augmented Generation
4. Token Management
5. Testing and Iteration

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai
import os, json, textwrap
from openai import OpenAI

# Load API key from environment
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

system_prompt = "You are a helpful assistant for Acme support. Use only the provided FAQ. If unknown, reply politely that you will forward the query."
user_query = "How can I change my billing address?"

# Mock retrieval function – in real code query a vector DB or search index
def retrieve_faq(question: str) -> str:
    # Simple hard‑coded example
    faq = {
        "billing address": "To change your billing address, go to Settings > Billing > Edit Address and save the changes."
    }
    for key, answer in faq.items():
        if key in question.lower():
            return answer
    return ""

retrieved = retrieve_faq(user_query)

# Assemble prompt
full_prompt = f"""
System: {system_prompt}

FAQ: {retrieved if retrieved else "[No relevant FAQ found]"}

User: {user_query}
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "system", "content": system_prompt},
              {"role": "user", "content": full_prompt}],
    temperature=0.2,
)

answer = response.choices[0].message.content.strip()
print("Assistant:", answer)
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Design prompts to give the model clear role, constraints, and relevant data.
- Use retrieval to inject up‑to‑date facts while staying within token limits.
- Iterate with experiments and metrics to continuously improve reliability.

---

## Interview Questions

**Q1. What is the purpose of a system prompt in context engineering?**

A system prompt sets the model’s role, tone, and constraints before any user input. It ensures consistent behavior across all interactions.

**Q2. How does Retrieval Augmented Generation improve answer quality?**

RAG fetches relevant external documents and appends them to the prompt, giving the model up‑to‑date factual grounding and reducing hallucinations.

**Q3. What is a token budget and why is it important?**

A token budget is the maximum number of tokens the model can process in one request. Staying within it forces you to prioritize essential context and keep costs low.

**Q4. Name two techniques to test prompt effectiveness.**

A/B testing different prompt versions and logging metrics such as accuracy, latency, and token usage are common ways to evaluate and refine prompts.

**Q5. Why should you avoid putting sensitive data directly in prompts?**

LLM providers may log prompts for monitoring, so embedding private information can lead to data leakage. Use identifiers or retrieve data securely instead.

---

> AI-generated study note. Verify important details with official documentation.
