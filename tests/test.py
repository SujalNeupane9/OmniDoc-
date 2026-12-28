import requests

from src.config import BASE_URL, MODEL, TIMEOUT, TEMPERATURE

resp = requests.post(
    f"{BASE_URL}/chat/completions",
    json={
        "model": MODEL,
        "messages": [
            {"role": "user", "content": "Say hello in one word."}
        ],
        "temperature": TEMPERATURE,
        "max_tokens": 32,
    },
    timeout=TIMEOUT,
)

print("Status:", resp.status_code)
if resp.ok:
    data = resp.json()
    print("Reply:", data["choices"][0]["message"]["content"])
    print("Usage:", data.get("usage"))
else:
    print("Error body:", resp.text)