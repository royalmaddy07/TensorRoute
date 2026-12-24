import os
from .gemini import GeminiProvider
from .openai_compatible import OpenAICompatibleProvider
from app.schemas import ModelConfig

# this is a factory class: creates objects so that other components donot need to know how they were created
# application of the factory pattern 
def create_provider(config : ModelConfig):
    api_key = os.environ[config.api_key_env]
    if(config.type == "gemini"):
        return GeminiProvider(api_key)

    if(config.type == "openai_compatible"):
        if not config.base_url:
            raise ValueError("base url is required")

        return OpenAICompatibleProvider(
            api_key=api_key,
            base_url=config.base_url
        )

    raise ValueError(
        f"Unsupported Adapter : {config.type}"
    )
