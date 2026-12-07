# Video script: Structured outputs and JSON mode

## Scene 1: Why Structured Output Matters

On-screen:
- Unpredictable free text is hard to automate
- JSON gives a contract between model and app

Narration:

When you ask an LLM for free‑form text, you never know exactly how it will phrase the answer. Structured output, usually in JSON, creates a clear contract that your code can rely on.

## Scene 2: Prompting for JSON

On-screen:
- State the format explicitly
- Provide a short example

Narration:

The key is to tell the model exactly what you expect. Include a brief example of the JSON you want, and the model will follow the pattern.

## Scene 3: Using OpenAI JSON Mode

On-screen:
- Set response_format to {"type": "json_object"}
- Model guarantees syntactically valid JSON

Narration:

OpenAI’s API lets you request JSON mode, which forces the output to be a well‑formed JSON object, reducing the need for post‑processing.

## Scene 4: Validating and Handling Errors

On-screen:
- Try/except with json.loads
- Retry with a clearer prompt

Narration:

Even in JSON mode, occasional glitches happen. Wrap the parsing in a try block, and if it fails, send a follow‑up request asking the model to fix the JSON.

## Scene 5: Tool Calling with JSON Payloads

On-screen:
- Model returns function name and args
- Orchestrator executes the function

Narration:

When an LLM needs to call a tool, it emits a JSON payload describing the function and its arguments. Your backend reads that payload and invokes the real function.

## Scene 6: Putting It All Together

On-screen:
- End‑to‑end flow from user query to structured result
- Real product examples

Narration:

Finally, we walk through an end‑to‑end example: a support bot that extracts ticket data from an email, validates the JSON, and creates a ticket in your system.
