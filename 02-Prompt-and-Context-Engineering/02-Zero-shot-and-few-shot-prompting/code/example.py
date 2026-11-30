# pip install openai
import os, json, textwrap
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_date(email_text: str) -> str:
    """Use few‑shot prompting to extract a meeting date from an email."""
    prompt = textwrap.dedent(f"""
    Extract the meeting date.
    Email: "Hi, can we meet on March 5th at 3pm?"
    Date: March 5th
    Email: "Let's schedule for 12/12/2024."
    Date: 12/12/2024
    Email: "{email_text}"
    Date:
    """)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        max_tokens=20,
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    sample = "Could we arrange a call on July 20th?"
    print("Extracted date:", extract_date(sample))
