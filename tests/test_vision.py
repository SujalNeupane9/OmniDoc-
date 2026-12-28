# tests/test_vision.py
import base64
import requests

from src.config import BASE_URL, MODEL, TIMEOUT, TEMPERATURE, MAX_TOKENS, OMNI_PROMPT
from src.pdf_render import render_pdf_pages

PDF_PATH = "tests\samples\Sujal-Neupane-internship certificate-latest.pdf"  

pages = render_pdf_pages(PDF_PATH)
png = pages[0]
b64 = base64.b64encode(png).decode()

resp = requests.post(
    f"{BASE_URL}/chat/completions",
    json={
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": OMNI_PROMPT},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/png;base64,{b64}"},
                    },
                ],
            }
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    },
    timeout=TIMEOUT,
)

print("Status:", resp.status_code)
if resp.ok:
    data = resp.json()
    print("--- MARKDOWN OUTPUT ---")
    print(data["choices"][0]["message"]["content"])
    print("--- END ---")
    print("Usage:", data.get("usage"))
else:
    print("Error body:", resp.text)