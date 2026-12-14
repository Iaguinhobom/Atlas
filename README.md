# ATLAS CORE

Motor modular de orquestração de tarefas com IA. Esta primeira implementação fornece uma API HTTP, modo de demonstração sem chave, adaptador para endpoints compatíveis com OpenAI Chat Completions e uma interface web estática.

## Estado real

- Implementado: API FastAPI, health check, status de provedor, criação de tarefas, modo demo, adaptador HTTP compatível, validação de entrada/saída, IDs de requisição, limites e testes.
- Não implementado: agentes autônomos, memória persistente, execução de código ou integrações específicas ObitoTech/OneGatech.
- Provedores citados: não foi possível confirmar documentação oficial e identidade técnica inequívoca para “ÓbitoTech” e “OneGatech”. Nenhum endpoint ou método de autenticação foi inventado; permanecem desativados.
- O backend não permite shell nem execução arbitrária.

## Estrutura

```text
index.html
assets/atlas-core-hero.png
app/{__init__.py,main.py,config.py,schemas.py,engine.py}
tests/test_api.py
requirements.txt
.env.example
.gitignore
render.yaml
```

## Executar localmente (Python 3.11+)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Abra http://127.0.0.1:8000. Documentação: http://127.0.0.1:8000/docs.

Sem `ATLAS_API_BASE_URL`, `ATLAS_API_KEY` e `ATLAS_MODEL`, o serviço opera em modo demo e não chama serviços externos.

## Configurar um provedor compatível

Configure no ambiente privado do servidor:

- `ATLAS_API_BASE_URL`: base URL oficial do endpoint compatível.
- `ATLAS_API_KEY`: chave privada do provedor.
- `ATLAS_MODEL`: identificador de modelo aceito pelo provedor.

O adaptador acrescenta `/chat/completions` à URL base. Confirme esse formato na documentação oficial do provedor antes de usar. Nunca coloque a chave no HTML, JavaScript, Git ou chat; use o painel de secrets do host.

## API

- `GET /health` — estado, versão e modo.
- `GET /v1/providers` — configuração sanitizada (nunca retorna a chave).
- `POST /v1/tasks` — body: `{"task":"..."}`; opcionalmente `{"task":"...","system":"..."}`.

A resposta inclui `request_id`, `status`, `mode`, `provider` e `output`. O pedido é limitado a 6.000 caracteres e a resposta a 24.000.

## Testes

```bash
pytest -q
```

## Publicação

O Render pode executar o backend ASGI usando o `render.yaml`. Cloudflare Pages sozinho hospeda apenas o frontend estático, não FastAPI. Para produção, sirva o frontend e a API no mesmo domínio via proxy/rewrite, ou ajuste a URL da API e configure CORS restrito. Use HTTPS.

## Segurança

- Sem execução de comandos, acesso arbitrário a arquivos ou ferramentas perigosas.
- A chave do provedor permanece no servidor.
- CORS restrito por `ATLAS_CORS_ORIGINS`.
- Sem armazenamento de prompts por padrão.
