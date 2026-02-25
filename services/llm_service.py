import requests
from config import LLM_API_URL, LLM_API_KEY

def get_translation(sloka):
    headers = {
        "api-key": LLM_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-4",
        "messages": [
            {"role": "system", "content": "Translate Sanskrit Bhagavad Gita verse into simple Hindi meaning."},
            {"role": "user", "content": sloka}
        ],
        "max_tokens": 100,
        "temperature": 0.7
    }

    response = requests.post(LLM_API_URL, headers=headers, json=payload)
    data = response.json()
    print("FULL RESPONSE:", data)
    return data["choices"][0]["message"]["content"]