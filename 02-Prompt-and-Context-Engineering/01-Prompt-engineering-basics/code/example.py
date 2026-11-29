import os, json, requests

# pip install requests

API_KEY = os.getenv('OPENAI_API_KEY')
if not API_KEY:
    raise EnvironmentError('Set OPENAI_API_KEY env var')

def summarize_article(article_text: str) -> dict:
    """Send a prompt to OpenAI and return a JSON summary.
    Returns dict with keys: title, date, points (list)."""
    prompt = (
        "You are a news summarizer. Read the article below and output a JSON object with fields "
        "\"title\", \"date\", and \"points\" (a list of three bullet points). Do not include any extra text.\n"
        f"Article: \"{article_text}\""
    )
    response = requests.post(
        'https://api.openai.com/v1/chat/completions',
        headers={'Authorization': f'Bearer {API_KEY}', 'Content-Type': 'application/json'},
        json={
            'model': 'gpt-4o-mini',
            'messages': [{'role': 'user', 'content': prompt}],
            'temperature': 0.0,
            'max_tokens': 300,
        }
    )
    response.raise_for_status()
    content = response.json()['choices'][0]['message']['content']
    # The model should return pure JSON; parse safely
    return json.loads(content)

# Example usage
if __name__ == '__main__':
    article = "SpaceX launched another batch of Starlink satellites on Tuesday, expanding its broadband constellation. The launch used a Falcon 9 rocket from Cape Canaveral..."
    summary = summarize_article(article)
    print(json.dumps(summary, indent=2))
