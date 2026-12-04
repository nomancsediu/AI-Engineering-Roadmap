# Prompt templates

| | |
|:--|:--|
| **Module** | 2. Prompt and Context Engineering |
| **Topic** | 5 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Prompt templates are reusable text patterns with placeholders that let you dynamically construct prompts for LLMs.

---

## Fundamentals

## Prompt Templates
- A **prompt template** is a string that contains fixed wording and **variables** (placeholders) that you fill in at runtime.
- Variables are usually marked with a clear delimiter, e.g., `{question}` or `{{user_input}}`.
- The template isolates the *instruction* part (what you want the model to do) from the *dynamic* part (the data you supply).
- **Why use them?**
  - Consistency: every request follows the same structure, reducing prompt drift.
  - Maintainability: change the wording once in the template instead of editing many calls.
  - Reusability: the same template can serve many features (chat, summarization, classification).
- **Typical components**
  1. **System prompt** – sets the role or behavior of the model.
  2. **User prompt** – contains the variable data and the concrete task.
  3. **Few‑shot examples** – optional static examples inserted into the template.
- **Implementation**
  - In Python you can use `str.format`, `jinja2`, or simple f‑strings.
  - Keep templates in separate files (`.txt` or `.j2`) for version control.
- **Real‑world use**: Prompt templates power chat assistants, automated email drafting, and code generation tools, where the same logical request is sent with different user inputs.


---

## Workflow

```mermaid
flowchart TD
A[Define task] --> B[Create template with placeholders]
B --> C[Load template from file]
C --> D[Insert runtime variables]
D --> E[Send prompt to LLM API]
E --> F[Receive response]
F --> G[Post‑process output]
G --> H[Return to user]
```

---

## Example

**Scenario**: An e‑commerce support bot that answers order status questions.
1. Write a template:
   ```
   You are a helpful support agent.
   Customer: {customer_name}
   Order ID: {order_id}
   Question: {question}
   Answer concisely.
   ```
2. At runtime fill `{customer_name}`, `{order_id}`, and `{question}` with data from the chat UI.
3. Send the rendered prompt to the LLM.
4. Parse the response and display it to the user.
The same template works for any customer and any order ID, ensuring consistent tone and format.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-2-5)

**Scenes**

1. What is a Prompt Template?
2. Designing a Template
3. Implementing in Python
4. Calling the LLM API
5. Best Practices
6. Real‑World Applications

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai
import os, json
from pathlib import Path
import openai

# Load template from a .txt file
TEMPLATE_PATH = Path('order_status_template.txt')
template = TEMPLATE_PATH.read_text()

def render_prompt(customer_name, order_id, question):
    """Replace placeholders with actual values using str.format"""
    return template.format(customer_name=customer_name, order_id=order_id, question=question)

def ask_llm(prompt):
    # OpenAI API key read from environment variable
    openai.api_key = os.getenv('OPENAI_API_KEY')
    response = openai.ChatCompletion.create(
        model='gpt-4o-mini',
        messages=[{'role': 'user', 'content': prompt}],
        temperature=0.2,
        max_tokens=150,
    )
    return response['choices'][0]['message']['content'].strip()

if __name__ == '__main__':
    # Example usage
    user_prompt = render_prompt('Alice', '12345', 'When will my package arrive?')
    answer = ask_llm(user_prompt)
    print('LLM answer:', answer)
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Prompt templates separate static instruction from dynamic data for consistency.
- Store templates externally and render them with safe string substitution.
- They are essential for scalable AI features like chatbots and automated drafting.

---

## Interview Questions

**Q1. What is a prompt template and why is it useful?**

A prompt template is a reusable text pattern with placeholders for variable data. It ensures consistent phrasing, simplifies maintenance, and lets you generate many prompts programmatically.

**Q2. How would you store and manage prompt templates in a production codebase?**

Keep them as separate .txt or .j2 files under version control, load them at runtime, and use a templating engine or safe string formatting to substitute variables.

**Q3. What are common pitfalls when rendering templates?**

Missing or mismatched placeholders, injection of unsafe user content, and forgetting to escape special characters that could change the model's behavior.

**Q4. Explain how you would test a prompt template?**

Write unit tests that render the template with known inputs and assert the output contains expected static sections and correctly substituted values. Mock the LLM call to verify the final prompt shape.

**Q5. When might you include few‑shot examples in a template?**

When the task benefits from demonstration, such as classification or transformation, you embed static example pairs inside the template to guide the model's reasoning.

---

> AI-generated study note. Verify important details with official documentation.
