# Video script: Error handling and retries

## Scene 1: Why errors happen

On-screen:
- Network hiccups
- Rate limits
- Malformed responses

Narration:

LLM APIs are remote services, so they can fail for many reasons. Understanding the failure modes helps you design robust handling.

## Scene 2: Basic try‑except

On-screen:
- Wrap the call
- Log the exception
- Return fallback

Narration:

A simple try‑except block catches errors, but you need more logic to decide when to retry.

## Scene 3: Transient vs permanent errors

On-screen:
- 429 Too Many Requests
- 500 Server Error
- 400 Bad Request

Narration:

Only transient errors should trigger retries; permanent errors should be surfaced immediately.

## Scene 4: Exponential back‑off with jitter

On-screen:
- 2^n seconds delay
- Add random jitter
- Avoid thundering herd

Narration:

Back‑off spreads out retry attempts, giving the service time to recover while preventing overload.

## Scene 5: Validating structured output

On-screen:
- Schema check
- Pydantic model
- Retry on validation failure

Narration:

Even a successful HTTP response can be useless if the JSON doesn't match the expected shape, so validate and retry if needed.

## Scene 6: Putting it together in production

On-screen:
- Logging
- Metrics
- Circuit breaker basics

Narration:

Combine error handling, retries, observability, and optional circuit breakers to build resilient AI services.
