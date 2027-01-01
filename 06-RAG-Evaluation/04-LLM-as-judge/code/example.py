import os, json, time
import openai  # pip install openai

# Load API key from environment
openai.api_key = os.getenv("OPENAI_API_KEY")

def judge_answer(query, docs, answer, model="gpt-4o-mini"):
    """Send a single evaluation request to the judge LLM and return a numeric score (0‑5)."""
    prompt = (
        f"Evaluate the following answer for factual correctness and completeness.\n"
        f"Query: {query}\n"
        f"Retrieved documents: {json.dumps(docs)}\n"
        f"Answer: {answer}\n"
        f"Return a JSON object with a single field 'score' where 5 means perfectly correct."
    )
    response = openai.ChatCompletion.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    # Extract JSON from the model's reply
    try:
        result = json.loads(response.choices[0].message.content.strip())
        return result.get("score", None)
    except json.JSONDecodeError:
        return None

# Example usage
if __name__ == "__main__":
    q = "How do I reset my online banking password?"
    retrieved = ["Step 1: Go to login page.", "Step 2: Click 'Forgot password'.", "Step 3: Follow email link."]
    gen_answer = "Open the login page, click 'Forgot password', and follow the email link to set a new password."
    score = judge_answer(q, retrieved, gen_answer)
    print(f"Judge score: {score}")
    time.sleep(1)  # respect rate limits
