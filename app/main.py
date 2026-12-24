import time,httpx
import os
from dotenv import load_dotenv
from pathlib import Path
from contextlib import asynccontextmanager
from app.registry import ModelRegistry
from fastapi import FastAPI, HTTPException
from app.schemas import InferenceRequest, InferenceResponse

load_dotenv()

registry = ModelRegistry()

ROOT = Path(__file__).resolve().parent.parent

CONFIG_PATH = ROOT / "config" / "models.yaml"

@asynccontextmanager
async def lifespan(app : FastAPI):
    registry.load(CONFIG_PATH)
    print("Model registry initialized")
    for model in registry.get_all():
        print(
            model.id,
            model.provider,
            type(model.adapter).__name__
        )

    # code executed during startup -> startup operations
    yield
    # code executed after shutdown -> shutdown operations

app = FastAPI(
    title="TensorRoute",
    description="Intelligent AI Model Routing Gateway",
    version="0.1.0",
    lifespan=lifespan # we are adding this lifespan because model registry should be initialized before our gateway starts 
    # accepting requests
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
    models = registry.get_all()

    if not models:
        raise HTTPException(
            status_code=503,
            detail="No Models Available"
        )

    # at this point -> we will write the code for Intelligent Model Routing engine
    model = models[2]

    start = time.perf_counter()
    # perf_counter() -> is a high performance monotonic clock
    # we will eventually use latency as one of the parameters for evaluation of intelligent model routing

    try:
        # currently we are explicitly calling the gemini model, later we will replace this with intelligent model routing engine
        result = await model.adapter.generate(
            request.prompt, 
            model.id
        )
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Provider timed out"
        )
    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 429:
            raise HTTPException(
                status_code=429,
                detail="Provider rate limit exceeded"
            )
        raise HTTPException(
            status_code=502,
            detail="Provider request failed"
        )

    latency = (time.perf_counter() - start) * 100

    return InferenceResponse(
        model=model.id,
        provider=model.provider,
        response=result,
        latency_ms=round(latency, 2)
    )