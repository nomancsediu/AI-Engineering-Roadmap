# pip install openai
import os, json, re
from openai import OpenAI
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
# Define prompt and test cases
prompt = "Extract the 6‑digit order ID from the user message, or reply None."
tests = [
    {"input": "My order 123456 hasn't arrived", "expected": r"^\d{6}$"},
    {"input": "I need help", "expected": r"^None$"},
    {"input": "Order number is abc123", "expected": r"^None$"},
]
results = []
for t in tests:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt + "\n\n" + t["input"]}],
        temperature=0,
    )
    answer = response.choices[0].message.content.strip()
    passed = bool(re.match(t["expected"], answer))
    results.append({"input": t["input"], "output": answer, "passed": passed})
print(json.dumps(results, indent=2))
