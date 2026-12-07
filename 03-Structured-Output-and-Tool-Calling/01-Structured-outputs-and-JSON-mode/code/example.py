# pip install openai jsonschema
import os, json, time
from openai import OpenAI
from jsonschema import validate, ValidationError

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Define the JSON schema we expect
order_schema = {
    "type": "object",
    "properties": {
        "order_id": {"type": "string"},
        "product_name": {"type": "string"},
        "quantity": {"type": "integer"},
        "price": {"type": "number"}
    },
    "required": ["order_id", "product_name", "quantity", "price"]
}

email_text = """Subject: New Order
Hi, please place an order for 3 units of Bluetooth Speaker, order ID B456, total $89.97.
Thanks!"""

prompt = f"Extract the order information from the email and return a JSON object matching this schema: {json.dumps(order_schema)}. Email:\n{email_text}"

for attempt in range(3):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0
    )
    try:
        data = json.loads(response.choices[0].message.content)
        validate(instance=data, schema=order_schema)
        print("Parsed order:", data)
        break
    except (json.JSONDecodeError, ValidationError) as e:
        print(f"Attempt {attempt+1} failed: {e}")
        time.sleep(1)
else:
    print("Failed to get valid JSON after retries.")
