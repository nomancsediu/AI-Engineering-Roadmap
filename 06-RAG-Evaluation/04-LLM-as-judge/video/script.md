# Video script: LLM-as-judge

## Scene 1: Intro to LLM‑as‑judge

On-screen:
- Why automatic evaluation matters
- Basic concept of a judge model

Narration:

In this segment we explain the need for automatic answer evaluation and introduce the idea of using a language model as a judge.

## Scene 2: Designing the judge prompt

On-screen:
- Clear instruction
- Include query, context, answer
- Define scoring rubric

Narration:

A good prompt tells the judge exactly what to look for and how to score the response.

## Scene 3: Calling the judge API

On-screen:
- Batch requests
- Handle rate limits
- Parse scores

Narration:

We show how to send many evaluations to the LLM API efficiently and extract the numeric results.

## Scene 4: Aggregating and acting on scores

On-screen:
- Compute averages
- Trigger re‑ranking
- Log for monitoring

Narration:

After receiving scores we aggregate them, decide if the answer needs improvement, and store metrics for dashboards.

## Scene 5: Pitfalls and validation

On-screen:
- Model bias
- Human sanity check
- When not to trust the judge

Narration:

Finally we discuss common failure modes and the importance of occasional human verification.
