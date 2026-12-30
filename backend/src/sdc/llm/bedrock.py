"""Thin wrapper over the Bedrock Converse API (increments 1.0 and 2.1).

Kept small on purpose so it is easy to fake in tests and to swap models per task.
"""

from dataclasses import dataclass
from typing import Any, Protocol

import boto3

from sdc.config import get_settings


@dataclass(frozen=True)
class LLMResponse:
    text: str
    input_tokens: int
    output_tokens: int


class LLMClient(Protocol):
    def converse(self, system: str, user: str) -> LLMResponse: ...


class BedrockClient:
    def __init__(self, model_id: str | None = None, region: str | None = None) -> None:
        settings = get_settings()
        self.model_id = model_id or settings.bedrock_model_id
        self.max_tokens = settings.bedrock_max_tokens
        self._client: Any = boto3.client(
            "bedrock-runtime", region_name=region or settings.aws_region
        )

    def converse(self, system: str, user: str) -> LLMResponse:
        resp = self._client.converse(
            modelId=self.model_id,
            system=[{"text": system}],
            messages=[{"role": "user", "content": [{"text": user}]}],
            inferenceConfig={"maxTokens": self.max_tokens, "temperature": 0.0},
        )
        content = resp["output"]["message"]["content"]
        text = "".join(block.get("text", "") for block in content)
        usage = resp.get("usage", {})
        return LLMResponse(
            text=text,
            input_tokens=usage.get("inputTokens", 0),
            output_tokens=usage.get("outputTokens", 0),
        )
