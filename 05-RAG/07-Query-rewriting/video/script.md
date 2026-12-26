# Video script: Query rewriting

## Scene 1: Why rewrite?

On-screen:
- User language is noisy
- Search engines need precise terms

Narration:

Natural language is full of ambiguity. A small rewrite can turn a vague question into a precise search term, boosting relevance.

## Scene 2: Common rewrite tactics

On-screen:
- Synonym expansion
- Adding context
- Spell correction

Narration:

We often replace words with synonyms, add missing context like product names, and fix typos before searching.

## Scene 3: LLM‑powered rewrites

On-screen:
- Prompt design
- Few‑shot examples
- Controlling length

Narration:

A lightweight LLM can be prompted to rewrite queries on the fly, using a few examples to guide its style.

## Scene 4: Integrating into RAG

On-screen:
- Rewrite → Retrieval → Generation
- Pass both original and rewritten

Narration:

In a Retrieval‑Augmented Generation pipeline, the rewritten query feeds the vector store, and the retrieved chunks are combined with the original question for answer generation.

## Scene 5: Real‑world impact

On-screen:
- Higher recall
- Lower hallucination
- Better user satisfaction

Narration:

Products that use query rewriting see more accurate answers, fewer irrelevant results, and happier users.
