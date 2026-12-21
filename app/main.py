from fastapi import FastAPI
from app.schemas import InferenceRequest, InferenceResponse

app = FastAPI(
    title="TensorRoute",
    description="Intelligent AI Model Routing Gateway",
    version="0.1.0"
)

# why do we need a health endpoint?
# it allows other external systems to check whether our application is running and responding.
#Later, when we introduce Docker, Kubernetes and load balancing, health endpoints will become particularly useful.
# For now, it simply verifies that TensorRoute is operational.
@app.get("/health")
async def health_check():
    return {
        "status" : "healthy",
        "service" : "TensorRoute"
    }

# this is our main inference api, users will send there request to this api and then the request will be sent to the appropriate
# LLM after applying the intelligent routing engine
@app.post("/v1/inference", response_model=InferenceResponse)
async def inference(request: InferenceRequest):
    return InferenceResponse(
        model="mock-model",
        provider="mock-provider",
        response=f"recieved request : {request.prompt}",
        latency_ms=0.0
    )