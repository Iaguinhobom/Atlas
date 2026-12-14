from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .schemas import TaskRequest, TaskResponse
from .engine import execute_task, ProviderError

app = FastAPI(title="ATLAS CORE API", version="0.1.0",
              description="Motor modular e seguro de orquestração de tarefas com IA.")
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins,
                   allow_credentials=False, allow_methods=["GET", "POST"],
                   allow_headers=["Content-Type"])

@app.get("/health")
async def health():
    return {"status": "ok", "version": app.version,
            "mode": "live" if settings.live_enabled else "demo",
            "provider": settings.provider_name if settings.live_enabled else None}

@app.get("/v1/providers")
async def providers():
    return {"configured": settings.live_enabled,
            "provider": settings.provider_name if settings.live_enabled else None,
            "model": settings.model if settings.live_enabled else None,
            "api_key_present": bool(settings.api_key),
            "api_key_exposed": False}

@app.post("/v1/tasks", response_model=TaskResponse)
async def create_task(payload: TaskRequest):
    try:
        return await execute_task(payload)
    except ProviderError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
