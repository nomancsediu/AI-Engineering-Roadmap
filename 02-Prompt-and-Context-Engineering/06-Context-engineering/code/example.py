# pip install openai
import os, json, textwrap
from openai import OpenAI

# Load API key from environment
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

system_prompt = "You are a helpful assistant for Acme support. Use only the provided FAQ. If unknown, reply politely that you will forward the query."
user_query = "How can I change my billing address?"

# Mock retrieval function – in real code query a vector DB or search index
def retrieve_faq(question: str) -> str:
    # Simple hard‑coded example
    faq = {
        "billing address": "To change your billing address, go to Settings > Billing > Edit Address and save the changes."
    }
    for key, answer in faq.items():
        if key in question.lower():
            return answer
    return ""

retrieved = retrieve_faq(user_query)

# Assemble prompt
full_prompt = f"""
System: {system_prompt}

FAQ: {retrieved if retrieved else "[No relevant FAQ found]"}

User: {user_query}
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "system", "content": system_prompt},
              {"role": "user", "content": full_prompt}],
    temperature=0.2,
)

answer = response.choices[0].message.content.strip()
print("Assistant:", answer)
