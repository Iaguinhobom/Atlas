from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    api_base_url: str = ""
    api_key: str = ""
    model: str = ""
    provider_name: str = "custom-openai-compatible"
    timeout_seconds: float = 30.0
    max_output_tokens: int = 1200
    cors_origins: str = "http://127.0.0.1:8000,http://localhost:8000"

    @property
    def live_enabled(self) -> bool:
        return bool(self.api_base_url.strip() and self.api_key.strip() and self.model.strip())

    @property
    def allowed_origins(self) -> list[str]:
        return [x.strip() for x in self.cors_origins.split(",") if x.strip()]

settings = Settings()
