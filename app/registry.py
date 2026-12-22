import yaml
from pathlib import Path
from app.schemas import ModelConfig

class ModelRegistry:
    def __init__(self):
        self.models = {}

    def load(self, path: Path):
        with path.open(encoding="utf-8") as file:
            data = yaml.safe_load(file)

        models = {}

        for entry in data["models"]:
            model = ModelConfig(**entry)
            if model.enabled:
                key = (model.provider, model.id)
                models[key] = model
        self.models = models

    def get(self, provider: str, model_id: str):
        return self.models.get((provider, model_id))

    def get_all(self):
        return list(self.models.values())