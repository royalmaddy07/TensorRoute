import httpx

from .base import BaseProvider

# note: we have not mentioned groq or OpenRouter, anywhere inside the class -> the class only requires 2 things ->
# api_key and base_url
# hence we can create different instances of the same class
class OpenAICompatibleProvider(BaseProvider):
    def __init__(self, api_key: str, base_url : str):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")

    async def generate( self, prompt: str, model: str ) -> str:
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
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

        choices = data.get("choices", [])

        if not choices:
            raise ValueError("No choices returned")

        text = choices[0].get(
            "message", {}
        ).get("content")

        if not isinstance(text, str) or not text:
            raise ValueError("No text generated")

        return text