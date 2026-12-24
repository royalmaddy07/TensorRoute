import yaml
from pathlib import Path
from app.schemas import ModelConfig
from app.model import RegisteredModel
from app.providers.factory import create_provider

class ModelRegistry:
    def __init__(self):
        self.models = {}

    def load(self, path: Path):
        with path.open(encoding="utf-8") as file:
            data = yaml.safe_load(file)

        models = {}
        adapters = {}

        for entry in data["models"]:
            config = ModelConfig(**entry)

            if not config.enabled:
                continue


            adapter_key = (
                config.provider,
                config.type,
                config.api_key_env,
                config.base_url
            )

            if adapter_key not in adapters:
                adapters[adapter_key] = create_provider(config)

            model = RegisteredModel(
                id=config.id,
                provider=config.provider,
                adapter=adapters[adapter_key]
            )

            key = (model.provider, model.id)
            models[key] = model
            
        self.models = models

    def get(self, provider: str, model_id: str):
        return self.models.get((provider, model_id))

    def get_all(self):
        return list(self.models.values())