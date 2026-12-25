import os
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# pip install transformers torch

# Load a cross‑encoder model that outputs a relevance logit
model_name = "cross-encoder/ms-marco-MiniLM-L-6-v2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)
model.eval()

query = "How do I change my billing address?"
# Simulated top‑k documents from initial retrieval
candidates = [
    "You can update your billing address in account settings.",
    "Our refund policy is 30 days.",
    "Contact support to change your subscription plan.",
]

scores = []
for doc in candidates:
    inputs = tokenizer(query, doc, return_tensors="pt", truncation=True, max_length=256)
    with torch.no_grad():
        logits = model(**inputs).logits.squeeze()
    scores.append(logits.item())

# Pair each doc with its score and sort descending
ranked = sorted(zip(candidates, scores), key=lambda x: x[1], reverse=True)
print("Reranked results:")
for doc, score in ranked:
    print(f"Score: {score:.4f} | Doc: {doc}")
