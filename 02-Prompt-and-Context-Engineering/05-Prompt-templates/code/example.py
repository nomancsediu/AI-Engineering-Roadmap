# pip install openai
import os, json
from pathlib import Path
import openai

# Load template from a .txt file
TEMPLATE_PATH = Path('order_status_template.txt')
template = TEMPLATE_PATH.read_text()

def render_prompt(customer_name, order_id, question):
    """Replace placeholders with actual values using str.format"""
    return template.format(customer_name=customer_name, order_id=order_id, question=question)

def ask_llm(prompt):
    # OpenAI API key read from environment variable
    openai.api_key = os.getenv('OPENAI_API_KEY')
    response = openai.ChatCompletion.create(
        model='gpt-4o-mini',
        messages=[{'role': 'user', 'content': prompt}],
        temperature=0.2,
        max_tokens=150,
    )
    return response['choices'][0]['message']['content'].strip()

if __name__ == '__main__':
    # Example usage
    user_prompt = render_prompt('Alice', '12345', 'When will my package arrive?')
    answer = ask_llm(user_prompt)
    print('LLM answer:', answer)
