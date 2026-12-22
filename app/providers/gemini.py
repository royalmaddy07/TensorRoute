import os
import httpx

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ["GEMINI_API_KEY"]
MODEL = os.environ["GEMINI_MODEL"]

BASE_URL = (
    "https://generativelanguage.googleapis.com"
    "/v1beta/models"
)

# gemini api handler
async def generate(prompt: str):
    url = f"{BASE_URL}/{MODEL}:generateContent"
    headers = {
        "x-goog-api-key": API_KEY
    }
    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    # create an asynchronous http client to send http requests to external servers
    async with httpx.AsyncClient(
        timeout=60.0
    ) as client:
        response = await client.post(
            url,
            headers=headers,
            json=payload
        )
        response.raise_for_status()
        data = response.json()
    candidates = data.get("candidates", [])
    if not candidates:
        raise ValueError("No response from Gemini")
    parts = candidates[0].get(
        "content", {}
    ).get("parts", [])
    text = "".join(
        part.get("text", "")
        for part in parts
        if not part.get("thought", False)
    )
    if not text:
        raise ValueError("No text generated")
    return text