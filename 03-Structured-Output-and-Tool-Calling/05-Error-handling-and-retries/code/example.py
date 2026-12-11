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
