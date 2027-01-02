# pip install sentence-transformers
import os, json, math
from pathlib import Path
from collections import defaultdict
from sentence_transformers import SentenceTransformer, util

def load_dataset(path):
    """Load a JSONL file with {query, relevant_ids, reference_answer}"""
    return [json.loads(line) for line in Path(path).read_text().splitlines()]

def dummy_retriever(query, k=5):
    # placeholder: return k fake doc ids and dummy texts
    return [(f"doc{i}", f"Content of document {i} about {query}") for i in range(k)]

def compute_recall_at_k(retrieved, relevant):
    return any(doc_id in relevant for doc_id, _ in retrieved)

def generate_answer(docs, query):
    # In real use call an LLM, here we concatenate docs
    return " ".join(text for _, text in docs) + f" Answer to: {query}"

def rouge_l(reference, hypothesis):
    # very naive token overlap as placeholder
    ref_set = set(reference.split())
    hyp_set = set(hypothesis.split())
    return len(ref_set & hyp_set) / len(ref_set)

def embed(texts, model):
    return model.encode(texts, convert_to_tensor=True)

model = SentenceTransformer('all-MiniLM-L6-v2')

def evaluate(dataset_path):
    data = load_dataset(dataset_path)
    scores = defaultdict(list)
    for item in data:
        query = item['query']
        relevant = set(item['relevant_ids'])
        reference = item['reference_answer']
        retrieved = dummy_retriever(query)
        scores['recall@5'].append(compute_recall_at_k(retrieved, relevant))
        answer = generate_answer(retrieved, query)
        scores['rouge_l'].append(rouge_l(reference, answer))
        # semantic similarity
        ref_emb = embed([reference], model)
        ans_emb = embed([answer], model)
        scores['semantic'].append(util.cos_sim(ref_emb, ans_emb).item())
    # aggregate
    agg = {k: sum(v)/len(v) for k, v in scores.items()}
    print(json.dumps(agg, indent=2))

if __name__ == "__main__":
    evaluate('test_dataset.jsonl')
