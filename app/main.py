import time,httpx
from fastapi import FastAPI, HTTPException
from app.schemas import InferenceRequest, InferenceResponse
from app.providers import gemini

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
    start = time.perf_counter()
    # perf_counter() -> is a high performance monotonic clock
    # we will eventually use latency as one of the parameters for evaluation of intelligent model routing

    try:
        # currently we are explicitly calling the gemini model, later we will replace this with intelligent model routing engine
        result = await gemini.generate(request.prompt)
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Provider timed out"
        )
    except (httpx.HTTPError, ValueError):
        raise HTTPException(
            status_code=502,
            detail="Provider request failed"
        )

    latency = (time.perf_counter() - start) * 100

    return InferenceResponse(
        model=gemini.MODEL,
        provider="gemini",
        response=result,
        latency_ms=round(latency, 2)
    )