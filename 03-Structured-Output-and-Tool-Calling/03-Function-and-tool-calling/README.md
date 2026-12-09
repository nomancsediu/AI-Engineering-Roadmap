# Function and tool calling

| | |
|:--|:--|
| **Module** | 3. Structured Output and Tool Calling |
| **Topic** | 3 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Function and tool calling lets LLMs invoke external code or APIs to get precise, up‑to‑date results beyond their own knowledge.

---

## Fundamentals

## Fundamentals of Function and Tool Calling
- **Function calling** is a feature where the model returns a structured JSON payload that matches a predefined schema. The application then executes the corresponding Python function and feeds the result back to the model.
- **Tool calling** extends this idea to external services (APIs, databases, web searches). The model decides which tool to use, supplies arguments, and the orchestrator runs the tool.
- The interaction loop is:
  1. User prompt → LLM
  2. LLM decides *no tool* or *call tool X* and returns a JSON request.
  3. Backend parses the JSON, runs the function or API, captures the output.
  4. Output is sent back to the LLM as a new message, allowing it to compose a final answer.
- Key terms: **schema**, **function definition**, **tool manifest**, **orchestrator**, **round‑trip**.
- Benefits: deterministic outputs, up‑to‑date data, reduced hallucination, ability to perform actions (e.g., book a flight, query a database).
- Real‑world use: virtual assistants that schedule meetings, code assistants that run linters, e‑commerce bots that check inventory via an API.


---

## Workflow

```mermaid
flowchart TD
A[User Prompt] --> B[LLM Generates JSON Request]
B --> C[Orchestrator Parses Request]
C --> D[Execute Function / Call API]
D --> E[Capture Result]
E --> F[Send Result Back to LLM]
F --> G[LLM Produces Final Answer]
G --> H[Response to User]
```

---

## Example

### Example: Weather Bot
1. User asks: *"What’s the weather in Paris tomorrow?"*
2. LLM sees a **weather** tool in its manifest and returns:
   ```json
   {"name": "get_weather", "arguments": {"city": "Paris", "date": "2026-12-10"}}
   ```
3. The orchestrator calls the `get_weather` function, which hits a public weather API and returns a JSON payload with temperature and conditions.
4. The result is sent back to the LLM as a system message.
5. LLM formats a friendly reply: *"Tomorrow in Paris it will be 8 °C with light rain."*

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-3-3)

**Scenes**

1. Why Function Calling Matters
2. Defining a Function Schema
3. Orchestrator Loop
4. Tool Calling vs Function Calling
5. Building a Simple Weather Bot
6. Interview Tips

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai requests
import os, json, requests
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 1. Define the function schema that the model can call
function_schema = {
    "name": "get_weather",
    "description": "Get weather forecast for a city on a given date",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {"type": "string", "description": "Name of the city"},
            "date": {"type": "string", "format": "date", "description": "YYYY‑MM‑DD"}
        },
        "required": ["city", "date"]
    }
}

# 2. Simple function that calls a free weather API (replace with real key if needed)
def get_weather(city: str, date: str) -> dict:
    # Using a placeholder API that returns current weather; ignore date for demo
    resp = requests.get(f"https://wttr.in/{city}?format=j1")
    data = resp.json()
    cur = data["current_condition"][0]
    return {"temp_C": cur["temp_C"], "weatherDesc": cur["weatherDesc"][0]["value"]}

# 3. Chat loop with function calling support
messages = [{"role": "user", "content": "What will the weather be in Tokyo on 2026-12-11?"}]
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    functions=[function_schema],
    function_call="auto"
)
choice = response.choices[0]
if choice.message.get("function_call"):
    fc = choice.message["function_call"]
    args = json.loads(fc["arguments"])
    result = get_weather(**args)
    # Send result back to model
    messages.append(choice.message)
    messages.append({"role": "function", "name": fc["name"], "content": json.dumps(result)})
    final = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    print(final.choices[0].message.content)
else:
    print(choice.message.content)
```

File: [code/example.py](./code/example.py)

---

## Mini Project: Personal Finance Assistant

**Goal:** Create a chat bot that can fetch account balances and categorize recent transactions using a mock banking API.

**Steps**

1. Design function schemas for `get_balance` and `categorize_transactions`.
2. Implement a tiny Flask server that returns fake balances and transaction lists.
3. Write the orchestrator that calls the Flask endpoints based on model output.
4. Build a simple CLI that sends user queries to the LLM and displays the final answer.
5. Add error handling for missing arguments and API failures.

**Files to create:** `assistant.py`, `bank_api_mock.py`, `requirements.txt`

**Stretch:** Integrate a real budgeting API and add a function that creates a PDF expense report.

Build this yourself and commit it inside the `project/` folder of this topic.

---

## Key Takeaways

- Define clear JSON schemas for each callable function.
- Orchestrator parses the model's request, runs the code, and feeds the result back.
- Tool calling enables up‑to‑date data and actions while keeping LLM responses reliable.

---

## Interview Questions

**Q1. What is function calling in LLMs?**

Function calling lets the model output a JSON request that matches a predefined schema. The application then runs the corresponding function and returns the result, enabling precise, deterministic behavior.

**Q2. How does the orchestrator know which function to execute?**

The model includes a `function_call` field with the function name and arguments. The orchestrator parses this field, matches the name to a registered Python callable, and invokes it with the supplied arguments.

**Q3. Why prefer tool calling over prompting the model to generate data itself?**

Tool calling provides up‑to‑date, factual information and can perform side effects (e.g., booking, database writes) that the model cannot safely do on its own, reducing hallucinations and expanding capabilities.

**Q4. What security concerns arise with tool calling?**

Exposing arbitrary functions can lead to injection attacks or data leaks. You should whitelist safe functions, validate arguments against the schema, and run external calls in sandboxed environments.

**Q5. How would you test a function‑calling integration?**

Write unit tests for each function, mock the LLM response JSON, and verify the orchestrator correctly parses arguments, calls the function, and handles errors. End‑to‑end tests can simulate a full chat round‑trip.

---

> AI-generated study note. Verify important details with official documentation.
