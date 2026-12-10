import os, json, requests
from typing import TypedDict, Literal

# pip install openai
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Define a simple tool schema for getting current weather
weather_tool = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Retrieve current weather for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "Name of the city"},
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"], "description": "Temperature unit"}
            },
            "required": ["city"]
        }
    }
}

user_message = "What’s the temperature in Paris?"

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": user_message}],
    tools=[weather_tool],
    tool_choice="auto"
)

# If the model decided to call the tool, extract arguments
if response.choices[0].message.tool_calls:
    tool_call = response.choices[0].message.tool_calls[0]
    args = json.loads(tool_call.function.arguments)
    city = args["city"]
    unit = args.get("unit", "celsius")
    # Simple mock weather API call (replace with real API)
    weather = {"city": city, "temp": 12, "unit": unit}
    # Send result back to the model
    follow_up = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": None, "tool_calls": [tool_call]},
            {"role": "tool", "name": tool_call.function.name, "content": json.dumps(weather)}
        ]
    )
    print(follow_up.choices[0].message.content)
else:
    print(response.choices[0].message.content)
