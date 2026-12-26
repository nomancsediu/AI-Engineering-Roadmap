# pip install openai tiktoken
import os, json
from openai import OpenAI

def rewrite_query(user_query: str) -> str:
    """Use a small LLM to rewrite the query for better retrieval.
    Returns the rewritten string.
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    prompt = (
        "Rewrite the following user question so it is more specific for a knowledge‑base search. "
        "Keep it short and include any product name if possible.\n\n"
        f"User: {user_query}\nRewrite:" 
    )
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=60,
    )
    return response.choices[0].message.content.strip()

# Example usage
if __name__ == "__main__":
    q = "How do I reset my password?"
    print("Original:", q)
    print("Rewritten:", rewrite_query(q))
