from pydantic import BaseModel, Field

class InferenceRequest(BaseModel):
    prompt: str = Field(min_length=1)

class InferenceResponse(BaseModel):
    model: str
    provider: str
    response: str
    latency_ms: float