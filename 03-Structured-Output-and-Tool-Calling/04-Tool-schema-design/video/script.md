# Video script: Tool schema design

## Scene 1: Why tool schemas matter

On-screen:
- LLMs need a contract
- Avoids free‑form hallucination

Narration:

When an LLM needs to act, it must know exactly what inputs a function expects. A tool schema provides that contract, turning vague text into reliable calls.

## Scene 2: Components of a schema

On-screen:
- Name, description, parameters
- JSON‑Schema types

Narration:

Each tool has a name, a short description, and a parameters object that follows JSON Schema, specifying types and required fields.

## Scene 3: LLM decision flow

On-screen:
- When to call
- Generating JSON output

Narration:

The model evaluates the user request, decides if a tool helps, and then emits a JSON payload matching the schema.

## Scene 4: Backend validation and execution

On-screen:
- Validate JSON
- Run function

Narration:

Your service checks the JSON against the schema, runs the real function, and sends the result back to the model.

## Scene 5: Putting it together in a product

On-screen:
- Chatbot scheduling
- Real‑time data lookup

Narration:

Products like AI assistants use this loop to schedule meetings, fetch stock prices, or control IoT devices, making the interaction trustworthy.
