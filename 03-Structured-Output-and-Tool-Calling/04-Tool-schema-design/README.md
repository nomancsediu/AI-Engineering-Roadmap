# Tool schema design

| | |
|:--|:--|
| **Module** | 3. Structured Output and Tool Calling |
| **Topic** | 4 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Tool schema design defines the JSON structure that lets LLMs understand how to call external functions or APIs.

---

## Fundamentals

When an LLM needs to perform an action—like fetching weather, querying a database, or sending an email—it does so through **tool calling**. The model receives a **tool schema** that describes each callable function: its name, a short description, and a list of **parameters** with types, required flags, and optional defaults. The schema follows the OpenAI JSON schema format, which the model can parse and validate.

- **Name**: a short identifier used in the prompt and the model's response.
- **Description**: human‑readable text that tells the model what the tool does.
- **Parameters**: a JSON‑Schema object describing each argument (type, enum, description, required).
- **Required**: an array of parameter names that must be supplied.

The LLM generates a JSON payload matching this schema when it decides to call the tool. The backend validates the payload, executes the function, and returns the result to the model for further reasoning. This loop enables **structured output** and **real‑time interaction** without the model hallucinating free‑form text.

In production AI products, tool schemas power features such as AI assistants that schedule meetings, code generators that invoke compilers, and chatbots that retrieve up‑to‑date information from internal services.

---

## Workflow

```mermaid
flowchart TD
A[User query] --> B[LLM receives prompt with tool schema]
B --> C[LLM decides to call a tool]
C --> D[LLM outputs JSON arguments]
D --> E[Backend validates JSON]
E --> F[Execute function / API call]
F --> G[Return result to LLM]
G --> H[LLM composes final answer]
H --> I[Response to user]
```

---

## Example

### Real‑life example: Booking a conference room
1. **Define the tool**: `book_room(date:string, start_time:string, end_time:string, room_id:string)` with a description and required parameters.
2. **Prompt the LLM** with the schema and the user request: *"I need a room tomorrow from 10 am to 12 pm."*
3. The LLM decides to call `book_room` and returns:
   ```json
   {"name":"book_room","arguments":{"date":"2026-12-11","start_time":"10:00","end_time":"12:00","room_id":"A101"}}
   ```
4. Backend validates the JSON, checks availability, creates the reservation, and returns a confirmation string.
5. LLM receives the confirmation and replies to the user: *"Your room A101 is booked for tomorrow 10 am‑12 pm."*

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-3-4)

**Scenes**

1. Why tool schemas matter
2. Components of a schema
3. LLM decision flow
4. Backend validation and execution
5. Putting it together in a product

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
import os, json, requests
from typing import TypedDict, Literal

# pip install openai
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Define a simple tool schema for getting current weather
weather_tool = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Retrieve current weather for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "Name of the city"},
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"], "description": "Temperature unit"}
            },
            "required": ["city"]
        }
    }
}

user_message = "What’s the temperature in Paris?"

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": user_message}],
    tools=[weather_tool],
    tool_choice="auto"
)

# If the model decided to call the tool, extract arguments
if response.choices[0].message.tool_calls:
    tool_call = response.choices[0].message.tool_calls[0]
    args = json.loads(tool_call.function.arguments)
    city = args["city"]
    unit = args.get("unit", "celsius")
    # Simple mock weather API call (replace with real API)
    weather = {"city": city, "temp": 12, "unit": unit}
    # Send result back to the model
    follow_up = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": None, "tool_calls": [tool_call]},
            {"role": "tool", "name": tool_call.function.name, "content": json.dumps(weather)}
        ]
    )
    print(follow_up.choices[0].message.content)
else:
    print(response.choices[0].message.content)
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Tool schemas turn free‑form LLM output into validated function calls.
- Use JSON‑Schema to describe parameters, types, and required fields.
- The call‑validate‑execute loop enables trustworthy AI‑driven actions.

---

## Interview Questions

**Q1. What is a tool schema and why is it needed?**

A tool schema is a JSON description of a callable function, including its name, description, and parameter types. It lets the LLM know exactly what arguments to supply, preventing hallucinated or malformed calls.

**Q2. How does the LLM decide to call a tool?**

During generation the model evaluates the user intent; if a defined tool can satisfy the request, it emits a JSON payload matching the schema instead of plain text. This decision is guided by the system prompt and the tool definitions.

**Q3. What validation steps should the backend perform?**

The backend should parse the JSON, validate it against the schema (type checks, required fields, enums), and reject or sanitize any mismatches before executing the actual function.

**Q4. Can a tool have optional parameters?**

Yes. In the schema, list required fields in the "required" array; any other properties are optional and may have default values defined by your implementation.

**Q5. Give an example of a real product that uses tool calling.**

AI assistants like Microsoft Copilot use tool schemas to schedule meetings, fetch calendar events, and run code snippets, turning natural language requests into secure API calls.

---

> AI-generated study note. Verify important details with official documentation.
