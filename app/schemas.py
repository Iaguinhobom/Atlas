from pydantic import BaseModel, Field, ConfigDict

class TaskRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    task: str = Field(min_length=1, max_length=6000)
    system: str | None = Field(default=None, max_length=2000)

class TaskResponse(BaseModel):
    request_id: str
    status: str
    mode: str
    provider: str
    output: str
