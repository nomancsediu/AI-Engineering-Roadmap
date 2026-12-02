import os
import json
import openai  # pip install openai

# Load API key from environment
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise EnvironmentError("Set OPENAI_API_KEY environment variable")

openai.api_key = api_key

system_prompt = (
    "You are a friendly travel assistant. Suggest a 2‑day weekend itinerary for any US city. "
    "Provide a brief schedule, top attractions, and keep the total cost under $500."
)

user_message = "Plan a weekend trip to Austin, Texas."

response = openai.ChatCompletion.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message},
    ],
    temperature=0.7,
)

assistant_reply = response.choices[0].message.content
print("Assistant reply:\n", assistant_reply)
