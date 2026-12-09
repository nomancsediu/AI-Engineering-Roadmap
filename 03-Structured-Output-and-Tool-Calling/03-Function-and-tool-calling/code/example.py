# pip install openai requests
import os, json, requests
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 1. Define the function schema that the model can call
function_schema = {
    "name": "get_weather",
    "description": "Get weather forecast for a city on a given date",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {"type": "string", "description": "Name of the city"},
            "date": {"type": "string", "format": "date", "description": "YYYY‑MM‑DD"}
        },
        "required": ["city", "date"]
    }
}

# 2. Simple function that calls a free weather API (replace with real key if needed)
def get_weather(city: str, date: str) -> dict:
    # Using a placeholder API that returns current weather; ignore date for demo
    resp = requests.get(f"https://wttr.in/{city}?format=j1")
    data = resp.json()
    cur = data["current_condition"][0]
    return {"temp_C": cur["temp_C"], "weatherDesc": cur["weatherDesc"][0]["value"]}

# 3. Chat loop with function calling support
messages = [{"role": "user", "content": "What will the weather be in Tokyo on 2026-12-11?"}]
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    functions=[function_schema],
    function_call="auto"
)
choice = response.choices[0]
if choice.message.get("function_call"):
    fc = choice.message["function_call"]
    args = json.loads(fc["arguments"])
    result = get_weather(**args)
    # Send result back to model
    messages.append(choice.message)
    messages.append({"role": "function", "name": fc["name"], "content": json.dumps(result)})
    final = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    print(final.choices[0].message.content)
else:
    print(choice.message.content)
