import uuid
import httpx
from .config import settings
from .schemas import TaskRequest, TaskResponse

class ProviderError(Exception):
    pass

async def _call_provider(payload: TaskRequest) -> str:
    base = settings.api_base_url.strip().rstrip("/")
    url = base if base.endswith("/chat/completions") else f"{base}/chat/completions"
    headers = {"Authorization": f"Bearer {settings.api_key}", "Content-Type": "application/json"}
    messages = []
    if payload.system:
        messages.append({"role": "system", "content": payload.system})
    messages.append({"role": "user", "content": payload.task})
    body = {"model": settings.model, "messages": messages, "temperature": 0.2,
            "max_tokens": max(64, min(settings.max_output_tokens, 4000))}
    try:
        async with httpx.AsyncClient(timeout=settings.timeout_seconds) as client:
            response = await client.post(url, headers=headers, json=body)
            response.raise_for_status()
            data = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        raise ProviderError("O provedor configurado não respondeu corretamente.") from exc
    try:
        content = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise ProviderError("Formato de resposta incompatível com Chat Completions.") from exc
    if not isinstance(content, str) or not content.strip():
        raise ProviderError("O provedor retornou uma resposta vazia.")
    return content[:24000]

async def execute_task(payload: TaskRequest) -> TaskResponse:
    request_id = str(uuid.uuid4())
    if not payload.task.strip():
        raise ValueError("A tarefa não pode estar vazia.")
    if settings.live_enabled:
        output = await _call_provider(payload)
        return TaskResponse(request_id=request_id, status="completed", mode="live",
                            provider=settings.provider_name, output=output)
    output = (
        "ATLAS CORE está em modo demonstração. A tarefa foi recebida e validada, "
        "mas nenhum modelo externo foi chamado porque não há provedor configurado.\n\n"
        f"Resumo da solicitação: {payload.task[:900]}\n\n"
        "Para ativar respostas de IA, configure ATLAS_API_BASE_URL, ATLAS_API_KEY e "
        "ATLAS_MODEL no ambiente privado do servidor. Nunca coloque a chave no frontend."
    )
    return TaskResponse(request_id=request_id, status="demo", mode="demo",
                        provider="none", output=output)
