from fastapi import FastAPI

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