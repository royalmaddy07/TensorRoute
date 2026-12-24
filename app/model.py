from dataclasses import dataclass
from app.providers.base import BaseProvider

@dataclass
class RegisteredModel:
    id: str
    provider: str
    adapter: BaseProvider