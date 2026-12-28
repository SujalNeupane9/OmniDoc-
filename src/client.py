# src/client.py
import base64
import requests

from src.config import (
    BASE_URL,
    MODEL,
    TIMEOUT,
    TEMPERATURE,
    MAX_TOKENS,
    OMNI_PROMPT,
)


def _post(messages: list[dict]) -> str:
    """Send messages to the model; return the assistant text."""
    resp = requests.post(
        f"{BASE_URL}/chat/completions",
        json={
            "model": MODEL,
            "messages": messages,
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
        },
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


def chat_text(prompt: str) -> str:
    """Text-only call."""
    return _post([{"role": "user", "content": prompt}])


def chat_image(png_bytes: bytes, prompt: str = OMNI_PROMPT) -> str:
    """Send a PNG image + prompt; return Markdown."""
    b64 = base64.b64encode(png_bytes).decode()
    return _post([
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/png;base64,{b64}"},
                },
            ],
        }
    ])