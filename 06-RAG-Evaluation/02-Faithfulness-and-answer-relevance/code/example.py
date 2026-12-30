# pip install openai sentence-transformers
import os, json, re
from openai import OpenAI
from sentence_transformers import SentenceTransformer, util

# Load models
embedder = SentenceTransformer('all-MiniLM-L6-v2')
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def retrieve(query, docs, top_k=3):
    """Simple lexical retrieval: return top_k docs containing query words"""
    tokens = set(re.findall(r"\w+", query.lower()))
    scored = []
    for doc in docs:
        words = set(re.findall(r"\w+", doc.lower()))
        score = len(tokens & words)
        scored.append((score, doc))
    scored.sort(reverse=True)
    return [d for _, d in scored[:top_k]]

def generate_answer(context, query):
    """Call OpenAI to generate answer using retrieved context"""
    prompt = f"Context:\n{context}\n\nQuestion: {query}\nAnswer:" 
    resp = client.chat.completions.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}], temperature=0.2)
    return resp.choices[0].message.content.strip()

def faithfulness_check(answer, retrieved):
    """Return True if every sentence in answer appears in any retrieved doc"""
    sentences = re.split(r"(?<=[.!?])\s+", answer)
    for s in sentences:
        if not any(s.lower() in doc.lower() for doc in retrieved):
            return False
    return True

def relevance_check(answer, query, threshold=0.7):
    """Semantic similarity between answer and query using embeddings"""
    q_emb = embedder.encode(query, convert_to_tensor=True)
    a_emb = embedder.encode(answer, convert_to_tensor=True)
    sim = util.cos_sim(q_emb, a_emb).item()
    return sim >= threshold

# Example usage
documents = [
    "To reset your VPN password, open the portal and click Reset.",
    "The reset link is sent to your corporate email and expires in 10 minutes.",
    "If you encounter issues, contact IT support."
]
query = "How do I reset my VPN password?"
retrieved = retrieve(query, documents)
context = "\n".join(retrieved)
answer = generate_answer(context, query)
print('Answer:', answer)
print('Faithful?', faithfulness_check(answer, retrieved))
print('Relevant?', relevance_check(answer, query))
