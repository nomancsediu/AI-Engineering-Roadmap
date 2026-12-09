# Video script: Function and tool calling

## Scene 1: Why Function Calling Matters

On-screen:
- LLM hallucinations
- Need for real‑time data
- Deterministic outputs

Narration:

Large language models are powerful but they can make up facts. Function calling gives us a safe bridge to real data and actions.

## Scene 2: Defining a Function Schema

On-screen:
- JSON schema basics
- Parameter types
- Optional vs required

Narration:

We describe each callable function with a JSON schema so the model knows exactly what arguments to supply.

## Scene 3: Orchestrator Loop

On-screen:
- Parse model output
- Execute function
- Feed result back

Narration:

The orchestrator is the glue that reads the model's JSON request, runs the code, and returns the result.

## Scene 4: Tool Calling vs Function Calling

On-screen:
- Local functions
- External APIs
- Security considerations

Narration:

Tool calling expands the idea to any external service, letting the model act like a real assistant.

## Scene 5: Building a Simple Weather Bot

On-screen:
- Define get_weather
- Add to manifest
- Run end‑to‑end demo

Narration:

We walk through a concrete example that shows the full request‑response cycle with a weather API.

## Scene 6: Interview Tips

On-screen:
- Explain the loop
- Talk about schema design
- Mention security

Narration:

When interviewers ask about tool calling, focus on the orchestration steps and how you keep the system safe.
