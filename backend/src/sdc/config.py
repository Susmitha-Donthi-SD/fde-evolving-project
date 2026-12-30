"""Application settings, read from environment variables (prefix ``SDC_``) or ``.env``.

Never put secrets here as defaults. In AWS, values come from Secrets Manager / SSM.
"""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SDC_", env_file=".env", extra="ignore")

    env: str = "local"
    aws_region: str = "us-east-1"

    # Bedrock
    bedrock_model_id: str = "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
    bedrock_max_tokens: int = 1024
    knowledge_base_id: str | None = None
    guardrail_id: str | None = None
    guardrail_version: str | None = None

    # Agent
    agent_max_steps: int = 12
    confidence_escalation_threshold: float = 0.7

    # Data / integrations
    data_dir: Path = REPO_ROOT / "data"
    batch_out_dir: Path = REPO_ROOT / ".local" / "settlement_core" / "drop"
    batch_in_dir: Path = REPO_ROOT / ".local" / "settlement_core" / "response"

    # API
    cors_origins: list[str] = ["http://localhost:5173"]


@lru_cache
def get_settings() -> Settings:
    return Settings()
