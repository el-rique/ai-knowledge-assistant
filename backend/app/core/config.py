from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Knowledge Assistant"
    database_url: str = "postgresql://ai_knowledge_assistant:change-me@localhost:5432/ai_knowledge_assistant"
    cors_origins: list[str] = Field(
        default=["http://localhost:3000"],
        validation_alias="BACKEND_CORS_ORIGINS",
    )

    model_config = SettingsConfigDict(env_file=".env", env_prefix="", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()

