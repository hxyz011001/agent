import os

import requests


API_KEY = os.getenv("LONGCAT_API_KEY", "")
API_BASE = os.getenv("LONGCAT_API_BASE", "https://api.longcat.chat")


def chat_with_longcat(content: str) -> dict:
    if not API_KEY:
        raise RuntimeError(
            'Please set LONGCAT_API_KEY first. PowerShell: $env:LONGCAT_API_KEY="your_key"'
        )

    base = API_BASE.rstrip("/")
    url = f"{base}/openai/v1/chat/completions"
    payload = {
        "model": "LongCat-Flash-Chat",
        "messages": [{"role": "user", "content": content}],
        "stream": False,
    }
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()
    return response.json()
