import httpx

from .base import BaseProvider

# geminiProvider is now represented by a class that implements BaseProvider.
class GeminiProvider(BaseProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = (
            "https://generativelanguage.googleapis.com"
            "/v1beta/models"
        )

    async def generate(self, prompt : str, model : str) -> str:
        url = (
            f"{self.base_url}/{model}"
            ":generateContent"
        )
        headers = {
            "x-goog-api-key": self.api_key
        }
        payload = {
            "contents": [
                {
                    "parts": [{"text": prompt}]
                }
            ]
        }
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
            raise ValueError("No candidates returned")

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