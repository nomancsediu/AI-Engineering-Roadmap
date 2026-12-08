# Pydantic validation

| | |
|:--|:--|
| **Module** | 3. Structured Output and Tool Calling |
| **Topic** | 2 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Pydantic validation ensures that data structures conform to defined schemas, automatically parsing and enforcing types in Python.

---

## Fundamentals

Pydantic is a **data validation** library that uses Python type hints to define models. 

- **BaseModel**: Inherit from `pydantic.BaseModel` to create a schema. Each field gets a type annotation; Pydantic will coerce input data to those types or raise a `ValidationError`. 
- **Parsing**: Call `Model.parse_obj(data)` or instantiate `Model(**data)`; Pydantic will convert strings to ints, dates to `datetime`, etc. 
- **Validators**: Use `@validator` decorators for custom checks, e.g., ensuring an email ends with a domain or a number is within a range. 
- **Nested models**: Models can contain other models, enabling deep validation of complex JSON payloads. 
- **Export**: `model.dict()` and `model.json()` give clean, validated output ready for downstream processing. 

In AI products, Pydantic validates user prompts, LLM function call arguments, and API request bodies, guaranteeing that the LLM receives correctly typed data and that downstream services receive reliable payloads.

---

## Workflow

```mermaid
flowchart TD
A[Receive raw request] --> B[Parse with Pydantic model]
B --> C{Validation succeeds?}
C -- Yes --> D[Pass validated data to LLM]
C -- No --> E[Return error response]
D --> F[LLM generates output]
F --> G[Post‑process and return]
```

---

## Example

### Real‑life example: Validating a function‑call payload for a travel‑booking bot
1. Define a `BookingRequest` model with fields `origin: str`, `destination: str`, `date: date`, and `passengers: int`. 
2. The LLM suggests a function call with a JSON payload. 
3. Use `BookingRequest.parse_obj(payload)` to coerce strings like "2024-12-01" into a `date` object and ensure `passengers` is a positive integer. 
4. If validation fails, return a friendly error to the user; otherwise, forward the validated object to the booking API.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-3-2)

**Scenes**

1. Why validation matters
2. Defining a Pydantic model
3. Automatic type coercion
4. Custom validators
5. Handling validation errors
6. Putting it together in an AI flow

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install pydantic
import os
from datetime import date
from pydantic import BaseModel, validator, ValidationError

class BookingRequest(BaseModel):
    origin: str
    destination: str
    travel_date: date
    passengers: int

    @validator('passengers')
    def positive_passengers(cls, v):
        if v < 1:
            raise ValueError('passengers must be at least 1')
        return v

# Simulated LLM output (could come from an API)
raw_payload = {
    "origin": "NYC",
    "destination": "LON",
    "travel_date": "2024-12-15",
    "passengers": "2"
}

try:
    booking = BookingRequest.parse_obj(raw_payload)
    print('Validated request:', booking)
    # Here you would call your booking service, e.g., requests.post(...)
except ValidationError as e:
    print('Validation failed:', e.errors())
```

File: [code/example.py](./code/example.py)

---

## Mini Project: LLM‑Driven Event Scheduler

**Goal:** Create a Flask endpoint that receives an LLM‑generated JSON for scheduling a meeting, validates it with Pydantic, and stores it in a simple in‑memory list.

**Steps**

1. Define a `MeetingRequest` Pydantic model with fields: title, start_time, end_time, participants.
2. Implement a Flask route `/schedule` that accepts POST JSON.
3. Parse and validate the payload using the model; return errors if any.
4. On success, append the meeting to a global list and return a confirmation.
5. Add a GET `/meetings` endpoint to list stored meetings.

**Files to create:** `app.py`, `models.py`, `requirements.txt`

**Stretch:** Integrate a real LLM (e.g., OpenAI) to generate the JSON payload from a natural‑language request.

Build this yourself and commit it inside the `project/` folder of this topic.

---

## Key Takeaways

- Pydantic turns type hints into automatic validation and parsing.
- Custom validators let you enforce business rules beyond basic types.
- Using Pydantic in LLM pipelines guarantees clean, reliable data for downstream services.

---

## Interview Questions

**Q1. What is the main advantage of using Pydantic over manual validation?**

Pydantic leverages Python type hints to automatically coerce and validate data, reducing boilerplate and providing consistent error messages.

**Q2. How does Pydantic handle nested JSON structures?**

You can embed one `BaseModel` inside another; Pydantic will recursively validate each level, producing fully typed nested objects.

**Q3. What exception does Pydantic raise on validation failure, and how can you use it?**

It raises `pydantic.ValidationError`, which contains a list of error details you can format and return to the client for clear feedback.

**Q4. Explain how you would add a custom rule, such as ensuring an end date is after a start date.**

Define a `@validator('end_date')` method that receives the whole model via `values` and raises a `ValueError` if `end_date <= values['start_date']`.

**Q5. Why is Pydantic useful in LLM function calling?**

LLMs often output loosely structured JSON; Pydantic validates that output, converting strings to proper types and catching malformed fields before the data reaches business logic.

---

> AI-generated study note. Verify important details with official documentation.
