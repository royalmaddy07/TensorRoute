# TensorRoute

TensorRoute is an AI inference gateway that gives applications a single API for sending prompts to language models. Its goal is to choose a model for each request by balancing expected response quality, cost, and latency.

**Early development · v0.1.0** — The FastAPI service validates requests and returns a mock response. The intelligent routing engine is the current focus of development. The gateway does not yet select a model or call a provider.

## Run locally

The gateway has been tested with Python 3.14. The mock API requires no provider credentials or external services.

From the repository root, run these commands on Linux or macOS.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Open the [interactive API docs](http://127.0.0.1:8000/docs) or try the requests below in a second terminal.

## Try the API

### Check service health

```bash
curl http://127.0.0.1:8000/health
```

```json
{
  "status": "healthy",
  "service": "TensorRoute"
}
```

### Submit a prompt

```bash
curl http://127.0.0.1:8000/v1/inference \
  -H 'Content-Type: application/json' \
  -d '{"prompt":"Explain TCP in one sentence."}'
```

The current endpoint echoes the prompt. The model, provider, and latency values are placeholders.

```json
{
  "model": "mock-model",
  "provider": "mock-provider",
  "response": "recieved request : Explain TCP in one sentence.",
  "latency_ms": 0.0
}
```

`POST /v1/inference` requires a JSON body with a `prompt` string of at least one character. A missing field or an empty string returns HTTP `422`.

## Intelligent routing design

A small model might handle the one-sentence explanation above quickly and cheaply. Diagnosing why a TCP connection stalls from a packet trace might justify a slower, more expensive model. The planned router will make that choice while keeping the client request the same.

| Stage | Planned behavior |
| --- | --- |
| Prompt analysis | Extract request features and compute a semantic embedding of the prompt. |
| Model suitability prediction | Estimate how well each candidate model will handle the request. |
| Model selection | Weigh predicted quality against cost and latency to select a model. |
| Inference dispatch | Send the request asynchronously to the selected provider and return the result through the gateway API. |

The working API lives in [`app/main.py`](app/main.py), with request and response schemas in [`app/schemas.py`](app/schemas.py). [`app/router.py`](app/router.py), [`app/registry.py`](app/registry.py), and [`config/models.yaml`](config/models.yaml) are currently empty placeholders for routing logic, the model registry, and model configuration.

## Roadmap

1. **In progress** — Unified inference API and intelligent model routing
2. Cost tracking and token optimization
3. Exact and semantic caching, plus request deduplication
4. Circuit breakers and automatic failover
5. Distributed rate limiting and adaptive concurrency control
6. Horizontal scaling, monitoring, and benchmarking
