import os
import openai  # pip install openai

# Load API key from environment
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("Set OPENAI_API_KEY environment variable")
openai.api_key = api_key

def chain_of_thought(question: str) -> str:
    """Send a CoT prompt to GPT‑3.5‑turbo and return the final answer."""
    prompt = (
        "Answer the following question. Think step by step.\n"
        f"Q: {question}\n"
        "A: Let's think step by step."
    )
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    # The model returns a single string with reasoning and answer
    text = response.choices[0].message.content.strip()
    # Assume the final answer is after the last line containing "Answer:" or after the last period
    lines = [ln for ln in text.split('\n') if ln]
    final = lines[-1]
    if "Answer:" in final:
        final = final.split("Answer:")[-1].strip()
    return final

if __name__ == "__main__":
    q = "A package weighs 2.5 kg and the rate is $4 per kg plus a $5 flat fee. What is the total cost?"
    print("Question:", q)
    print("Answer:", chain_of_thought(q))
