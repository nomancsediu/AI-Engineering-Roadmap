# Video script: Evaluation pipeline

## Scene 1: Why evaluate RAG?

On-screen:
- Quality matters for user trust
- Both retrieval and generation affect outcomes

Narration:

In this scene we explain that a RAG system can fail at two points: finding the right documents and turning them into a correct answer. Both need measurement.

## Scene 2: Building the test set

On-screen:
- Collect real queries
- Label relevant docs and reference answers

Narration:

We show how to assemble a small but representative dataset that will serve as the ground truth for all later steps.

## Scene 3: Running retrieval metrics

On-screen:
- Recall@k
- Mean Reciprocal Rank

Narration:

Here we compute classic IR metrics to see whether the correct passage appears in the top‑k results.

## Scene 4: Scoring the generated answer

On-screen:
- BLEU/ROUGE
- Embedding similarity

Narration:

We compare the LLM’s response to the reference using lexical and semantic scores, highlighting the strengths of each.

## Scene 5: Aggregating and acting

On-screen:
- Weighted average
- Trigger retraining or prompt tweaks

Narration:

Finally we combine the numbers into a single quality score and discuss how teams use thresholds to decide on improvements.
