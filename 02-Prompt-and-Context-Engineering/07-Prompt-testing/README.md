# Prompt testing

| | |
|:--|:--|
| **Module** | 2. Prompt and Context Engineering |
| **Topic** | 7 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Prompt testing is the systematic process of evaluating and refining prompts to ensure reliable, accurate, and safe outputs from LLMs.

---

## Fundamentals

**Prompt testing** starts after you have a baseline prompt.  
1. **Define success criteria** – decide what correct output looks like (format, content, latency).  
2. **Create test cases** – a list of representative inputs covering typical, edge, and adversarial scenarios.  
3. **Run the prompt** – call the LLM (via API or local model) for each test case and capture the response.  
4. **Evaluate** – compare the response to the expected result using exact match, regex, or semantic similarity.  
5. **Log** – store inputs, outputs, and evaluation scores for audit and regression tracking.  
6. **Iterate** – adjust wording, temperature, or context until the pass rate meets the threshold.  
7. **Automate** – embed the test suite in CI/CD pipelines so every change to the prompt or model is validated.  
Prompt testing is used in chat assistants, code generation tools, and any product that relies on consistent LLM behavior, ensuring reliability before release.

---

## Workflow

```mermaid
flowchart TD
A[Define success criteria]
B[Create test cases]
C[Run prompt on each case]
D[Evaluate responses]
E[Log results]
F[Pass?]
G[Iterate prompt]
H[Automate in CI]
A-->B-->C-->D-->E-->F
F-->|Yes|H
F-->|No|G-->B
```

---

## Example

**Real‑life example:** Building a customer‑support bot that extracts order numbers.
1. **Goal** – Prompt must return a 6‑digit order ID or `None`.
2. **Test cases** –
   - "My order 123456 hasn't arrived" → expect `123456`
   - "I need help" → expect `None`
   - "Order number is abc123" → expect `None`
3. **Prompt** – "Extract the 6‑digit order ID from the user message, or reply `None`."
4. **Run** each case through the LLM API, capture the raw text.
5. **Evaluate** – use a regex `^\d{6}$` to check the output.
6. **Result** – 2/3 passed, so tweak the prompt to add "Only return numbers" and re‑run.
7. **Final** – after iteration all cases pass, the prompt is ready for production.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-2-7)

**Scenes**

1. Why Prompt Testing Matters
2. Defining Success Criteria
3. Creating Test Cases
4. Running and Evaluating
5. Automating in CI

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai
import os, json, re
from openai import OpenAI
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
# Define prompt and test cases
prompt = "Extract the 6‑digit order ID from the user message, or reply None."
tests = [
    {"input": "My order 123456 hasn't arrived", "expected": r"^\d{6}$"},
    {"input": "I need help", "expected": r"^None$"},
    {"input": "Order number is abc123", "expected": r"^None$"},
]
results = []
for t in tests:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt + "\n\n" + t["input"]}],
        temperature=0,
    )
    answer = response.choices[0].message.content.strip()
    passed = bool(re.match(t["expected"], answer))
    results.append({"input": t["input"], "output": answer, "passed": passed})
print(json.dumps(results, indent=2))
```

File: [code/example.py](./code/example.py)

---

## Mini Project: Order‑ID Extraction Bot

**Goal:** Create a small web service that extracts a 6‑digit order ID from user messages with automated prompt tests

**Steps**

1. Write a baseline prompt
2. Build a test suite with 5 diverse inputs
3. Implement a Flask endpoint that calls the LLM
4. Add CI workflow that runs the test suite on each push

**Files to create:** `app.py`, `prompt_test.py`, `requirements.txt`

**Stretch:** Add a fallback that uses a regex directly if the LLM fails to return a valid ID

Build this yourself and commit it inside the `project/` folder of this topic.

---

## Key Takeaways

- Prompt testing turns ad‑hoc prompts into reliable components
- Automated tests catch regressions when prompts or models change
- Integrating tests into CI ensures production‑grade quality

---

## Interview Questions

**Q1. What is the purpose of prompt testing?**

Prompt testing verifies that a prompt consistently produces the expected output, catching errors, bias, or regressions before the model is shipped.

**Q2. How do you define success criteria for a prompt?**

You specify the exact output format, acceptable values, and performance thresholds such as accuracy or latency that the response must meet.

**Q3. What kinds of test cases should you include?**

Typical user inputs, edge cases with unusual phrasing, and adversarial examples designed to confuse the model.

**Q4. How can you automate prompt testing in a CI pipeline?**

Write a script that runs the test suite, evaluates results, and fails the build if the pass rate falls below a set threshold, then add it to GitHub Actions or similar.

**Q5. What metrics are useful when evaluating prompt performance?**

Pass/fail rate, semantic similarity scores, response latency, and safety flags like profanity or PII detection.

---

> AI-generated study note. Verify important details with official documentation.
