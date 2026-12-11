# Error handling and retries

| | |
|:--|:--|
| **Module** | 3. Structured Output and Tool Calling |
| **Topic** | 5 |
| **Code** | [code/example.py](./code/example.py) |
| **Video script** | [video/script.md](./video/script.md) |

> Error handling and retries ensure LLM‑driven applications recover gracefully from API failures, timeouts, or malformed responses.

---

## Fundamentals

When an LLM service is called, many things can go wrong: network glitches, rate limits, server errors, or unexpected output formats. **Error handling** means catching those failures, logging useful context, and deciding what to do next. **Retries** are a common recovery strategy – you repeat the request after a short wait, often with exponential back‑off, to give the service a chance to recover.

Key patterns:
- **Try/except** blocks around the API call.
- Distinguish **transient** errors (e.g., 429 Too Many Requests, 500 Internal Server Error) from **permanent** ones (e.g., invalid API key).
- Use **exponential back‑off** with jitter to avoid thundering‑herd problems.
- Set a **max retry count** to prevent infinite loops.
- Validate the LLM response schema; if it fails, treat it as a retryable error.
- Log each attempt with timestamps, error codes, and request IDs for observability.

In production AI products, this logic appears in chat assistants, document summarizers, and any service that relies on external LLM APIs to guarantee a smooth user experience.

---

## Workflow

```mermaid
flowchart TD
A[Start Request] --> B{Is API Call Successful?}
B -- Yes --> C[Validate Structured Output]
C -- Valid --> D[Proceed with Business Logic]
C -- Invalid --> E[Raise Validation Error]
E --> F{Retry Count < Max?}
F -- Yes --> G[Wait Exponential Backoff]
G --> B
F -- No --> H[Fail Fast and Log]
B -- No --> I[Catch Exception]
I --> J{Transient Error?}
J -- Yes --> K[Increment Retry Counter]
K --> F
J -- No --> H
```

---

## Example

### Real‑life scenario: Summarizing support tickets
1. The backend receives a ticket text and calls `openai.ChatCompletion.create` with a prompt that asks for a JSON summary.
2. The call raises a `RateLimitError` because the service is busy.
3. The code catches the exception, checks that it is a transient 429 error, increments a retry counter, and sleeps for 2^n seconds (2, 4, 8 …) with a random jitter.
4. After three attempts the call succeeds, returning a JSON object.
5. The response is validated against a Pydantic model; if validation fails, the retry loop runs again.
6. Once a valid summary is obtained, it is stored in the database and returned to the user.
This pattern guarantees that occasional spikes in traffic do not break the ticket‑summarization feature.

---

## Video

**Watch:** [Open video](https://github.com/nomancsediu/AI-Engineering-Roadmap/releases/tag/video-3-5)

**Scenes**

1. Why errors happen
2. Basic try‑except
3. Transient vs permanent errors
4. Exponential back‑off with jitter
5. Validating structured output
6. Putting it together in production

Full narration: [video/script.md](./video/script.md)

---

## Code

```python
# pip install openai pydantic
import os, time, random, logging
from typing import Any
from pydantic import BaseModel, ValidationError
import openai

logging.basicConfig(level=logging.INFO)

class TicketSummary(BaseModel):
    ticket_id: str
    priority: str
    short_summary: str

def call_llm(prompt: str, max_retries: int = 5) -> dict[str, Any]:
    """Call OpenAI chat completion with exponential back‑off and validation."""
    retry = 0
    while True:
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
            )
            # Assume the model returns JSON in the first choice
            data = response.choices[0].message.content
            # Parse JSON safely
            parsed = eval(data)  # replace with json.loads in real code
            # Validate structure
            TicketSummary(**parsed)
            return parsed
        except (openai.error.RateLimitError, openai.error.APIError) as e:
            # Transient errors
            if retry >= max_retries:
                logging.error("Max retries reached: %s", e)
                raise
            wait = (2 ** retry) + random.uniform(0, 0.5)
            logging.warning("Transient error %s, retry %d after %.2f sec", e, retry + 1, wait)
            time.sleep(wait)
            retry += 1
        except (ValidationError, SyntaxError, NameError) as e:
            # Invalid JSON or schema
            if retry >= max_retries:
                logging.error("Invalid response after retries: %s", e)
                raise
            wait = (2 ** retry) + random.uniform(0, 0.5)
            logging.warning("Response validation failed %s, retry %d after %.2f sec", e, retry + 1, wait)
            time.sleep(wait)
            retry += 1
        except Exception as e:
            logging.exception("Unexpected error: %s", e)
            raise

if __name__ == "__main__":
    openai.api_key = os.getenv("OPENAI_API_KEY")
    sample_prompt = "Summarize the following ticket as JSON with fields ticket_id, priority, short_summary: ..."
    result = call_llm(sample_prompt)
    print(result)
```

File: [code/example.py](./code/example.py)

---

## Key Takeaways

- Distinguish transient from permanent errors before retrying.
- Use exponential back‑off with jitter to avoid overload.
- Validate LLM output schema and treat validation failures as retryable.

---

## Interview Questions

**Q1. What kinds of errors should trigger a retry when calling an LLM API?**

Only transient errors such as rate‑limit (429), server errors (5xx), or network timeouts should trigger retries. Permanent errors like authentication failures (401) or malformed requests (400) should be surfaced immediately.

**Q2. Explain exponential back‑off and why jitter is added.**

Exponential back‑off waits 2^n seconds before each retry, increasing the delay with each attempt. Jitter adds a small random offset to prevent many clients from retrying at the same exact moment, which could cause a thundering‑herd effect.

**Q3. How do you verify that the LLM response is usable before proceeding?**

Parse the response (e.g., JSON) and validate it against a schema using tools like Pydantic. If parsing or validation fails, treat it as a retryable error and attempt the call again up to a limit.

**Q4. What observability signals would you log for each LLM request?**

Log request ID, timestamp, attempt number, error type (if any), latency, and whether the response passed validation. These metrics help detect spikes in failures and tune retry policies.

**Q5. When might you choose a circuit breaker over simple retries?**

If an LLM service is consistently failing beyond a threshold, a circuit breaker can temporarily stop further calls, returning a fallback response and protecting downstream systems while the service recovers.

---

> AI-generated study note. Verify important details with official documentation.
