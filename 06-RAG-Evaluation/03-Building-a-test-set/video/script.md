# Video script: Building a test set

## Scene 1: Why a Test Set Matters

On-screen:
- Measures real‑world performance
- Detects regressions early
- Guides model improvements

Narration:

In this segment we explain why a well‑crafted test set is the backbone of reliable RAG evaluation and how it keeps your product trustworthy.

## Scene 2: Choosing the Right Queries

On-screen:
- Use production logs
- Cover diverse phrasing
- Include no‑answer cases

Narration:

We show how to pull authentic user questions from logs and why variety in wording is crucial for robust testing.

## Scene 3: Writing Ground Truth Answers

On-screen:
- Keep answers concise
- Reference official docs
- Validate with SMEs

Narration:

Learn the best practices for drafting authoritative answers that serve as the gold standard for evaluation.

## Scene 4: Linking Answers to Sources

On-screen:
- Record document IDs
- Enable retrieval metrics
- Support traceability

Narration:

This part demonstrates how to map each answer back to its source document so you can measure retrieval quality separately.

## Scene 5: Automating Validation

On-screen:
- Check missing fields
- Verify source existence
- Run in CI

Narration:

Finally we walk through a simple script that validates the test set and integrates it into a continuous‑integration workflow.
