"""Runtime configuration for the Agent Gateway."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Gateway settings. Secrets must never be committed."""

    model_config = SettingsConfigDict(env_prefix="AGENTREADY_", env_file=".env", extra="ignore")

    app_name: str = "AgentReady Gateway"
    aas_version: str = "0.1"
    environment: str = "local"
    # Conservative default for local/dev; not a production SLA claim.
    rate_limit_per_minute: int = Field(default=120, ge=1)
    # When False, rate limiter records "not enforced" — never pretend production WAF exists.
    rate_limit_enforced: bool = False


@lru_cache
def get_settings() -> Settings:
    return Settings()
