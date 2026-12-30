# Video script: Faithfulness and answer relevance

## Scene 1: Intro to Faithfulness

On-screen:
- Define faithfulness
- Why it matters in RAG

Narration:

In this segment we define faithfulness as the alignment between generated text and source documents, and explain its importance for trustworthy AI.

## Scene 2: Measuring Faithfulness

On-screen:
- Exact match
- FAITH classifier
- Citation check

Narration:

We walk through common metrics like exact match and the FAITH classifier, showing how they detect hallucinations.

## Scene 3: Answer Relevance Basics

On-screen:
- Semantic similarity
- ROUGE/L
- Human rating

Narration:

Next we cover relevance, focusing on embedding similarity and traditional ROUGE scores to gauge how well the answer fits the query.

## Scene 4: Combined Evaluation Pipeline

On-screen:
- Flowchart overview
- Fail‑fast strategy

Narration:

We illustrate a pipeline that first checks faithfulness, then relevance, and decides whether to return, regenerate, or ask clarification.

## Scene 5: Real Product Example

On-screen:
- Help‑desk bot
- Step‑by‑step walk‑through

Narration:

Finally we see a concrete help‑desk chatbot example, highlighting how the metrics guide the bot's behavior in production.
