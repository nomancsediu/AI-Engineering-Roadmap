# Structured outputs and JSON mode

| | |
|:--|:--|
| **Module** | 3. Structured Output and Tool Calling |
| **Topic** | 1 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Structured output and JSON mode let LLMs return data in a predictable, machine‑readable format like JSON, enabling reliable downstream processing and tool calling.

---

## Fundamentals

## Fundamentals of Structured Output and JSON Mode
- **Structured output** means asking the model to produce data that follows a predefined schema (e.g., a list of objects, a dictionary, or a JSON document) instead of free‑form text.
- **Why JSON?** JSON is a lightweight, language‑agnostic format that maps naturally to Python dicts/lists, making it easy to parse, validate, and pass to other services.
- **Prompting technique**: Include a clear instruction and an example. Example: *"Return the result as JSON with fields `name`, `age`, and `email`.*"
- **Schema enforcement**: You can embed a JSON schema in the prompt or use OpenAI’s `response_format` parameter (JSON mode) to force the model to obey the schema.
- **Error handling**: Even with JSON mode, the model may produce malformed JSON. Wrap the call in a try/except block, retry, or use a post‑processing validator (e.g., `jsonschema`).
- **Tool calling**: When an LLM needs to invoke an external function, it can output a JSON payload describing the function name and arguments. The orchestrator parses the JSON and executes the tool.
- **Real‑world use**: Structured output powers chatbots that fill forms, extract entities from emails, generate API request bodies, and coordinate multi‑step workflows in AI assistants.

**Where it appears in products**: Customer‑support bots that return ticket objects, AI‑driven data entry tools that output CSV rows, and agents like GitHub Copilot that emit JSON patches for code edits.

---

## Workflow

```mermaid
flowchart TD
A[User query] --> B[Prompt with JSON schema]
B --> C[LLM generates JSON]
C --> D{Is JSON valid?}
D -- Yes --> E[Parse into dict]
D -- No --> F[Retry or fallback]
E --> G[Call downstream tool]
G --> H[Return result to user]
```

---

## Example

### Real‑life Example: Extracting Order Details from an Email
1. **Prompt**: *"Read the email below and output a JSON object with `order_id`, `product_name`, `quantity`, and `price`.*"
2. **Email text** is supplied to the LLM.
3. The model returns:
```json
{"order_id": "A123", "product_name": "Wireless Mouse", "quantity": 2, "price": 19.99}
```
4. The Python code parses the JSON, validates the fields, and stores the record in a database.
5. If parsing fails, the code retries with a clarified prompt.
This pattern is common in order‑processing bots that automatically log purchase requests from free‑form emails.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-3-1)

**Scenes**

1. Why Structured Output Matters
2. Prompting for JSON
3. Using OpenAI JSON Mode
4. Validating and Handling Errors
5. Tool Calling with JSON Payloads
6. Putting It All Together

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai jsonschema
import os, json, time
from openai import OpenAI
from jsonschema import validate, ValidationError

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Define the JSON schema we expect
order_schema = {
    "type": "object",
    "properties": {
        "order_id": {"type": "string"},
        "product_name": {"type": "string"},
        "quantity": {"type": "integer"},
        "price": {"type": "number"}
    },
    "required": ["order_id", "product_name", "quantity", "price"]
}

email_text = """Subject: New Order
Hi, please place an order for 3 units of Bluetooth Speaker, order ID B456, total $89.97.
Thanks!"""

prompt = f"Extract the order information from the email and return a JSON object matching this schema: {json.dumps(order_schema)}. Email:\n{email_text}"

for attempt in range(3):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0
    )
    try:
        data = json.loads(response.choices[0].message.content)
        validate(instance=data, schema=order_schema)
        print("Parsed order:", data)
        break
    except (json.JSONDecodeError, ValidationError) as e:
        print(f"Attempt {attempt+1} failed: {e}")
        time.sleep(1)
else:
    print("Failed to get valid JSON after retries.")
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Explicit JSON prompts give deterministic, machine‑readable results.
- Use API‑level JSON mode or embed a schema to enforce structure.
- Always validate and retry to handle occasional malformed output.

---

## Interview Questions

**Q1. How do you make an LLM return data in a specific JSON format?**

You include a clear instruction with the desired schema, optionally provide a short example, and use the API’s `response_format` set to `json_object`. This forces the model to emit syntactically valid JSON.

**Q2. What should you do if the model’s JSON output is malformed?**

Wrap the parsing in a try/except block, validate against a JSON schema, and on failure either retry with a clarified prompt or fall back to a safe default.

**Q3. Why is JSON mode useful for tool calling?**

Tool calling requires the model to specify a function name and arguments. By returning a JSON payload, the orchestrator can reliably parse the request and invoke the correct function without ambiguous text parsing.

**Q4. Can you enforce field types in the model’s output?**

Yes, by providing a JSON schema in the prompt or using the `response_format` together with post‑validation (e.g., `jsonschema`). The schema defines required fields and their types.

**Q5. Give an example of a real product that relies on structured output.**

Customer‑support chatbots that automatically create support tickets from user messages use structured output to extract fields like `subject`, `priority`, and `description` in JSON before inserting them into a ticketing system.

---

> AI-generated study note. Verify important details with official documentation.
