from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from openai import OpenAI

from config import AgentConfig


@dataclass(frozen=True)
class TokenUsage:
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0


@dataclass(frozen=True)
class ToolCall:
    id: str
    name: str
    arguments: str


@dataclass(frozen=True)
class ModelResponse:
    content: str
    tool_calls: list[ToolCall] = field(default_factory=list)
    finish_reason: str = "stop"
    usage: TokenUsage = field(default_factory=TokenUsage)


class LLMClient:
    """屏蔽底层 SDK 细节，向 Harness 暴露统一的响应结构。"""

    def __init__(self, config: AgentConfig) -> None:
        self._model = config.model
        self._client = OpenAI(
            base_url=config.base_url,
            api_key=config.api_key,
            timeout=config.timeout,
        )

    def chat(
        self,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
    ) -> ModelResponse:
        kwargs: dict[str, Any] = {
            "model": self._model,
            "messages": messages,
        }
        if tools:
            kwargs["tools"] = tools

        raw = self._client.chat.completions.create(**kwargs)
        choice = raw.choices[0]
        message = choice.message

        parsed_calls: list[ToolCall] = []
        for call in message.tool_calls or []:
            parsed_calls.append(
                ToolCall(
                    id=call.id,
                    name=call.function.name,
                    arguments=call.function.arguments or "{}",
                )
            )

        usage = TokenUsage()
        if raw.usage is not None:
            usage = TokenUsage(
                prompt_tokens=raw.usage.prompt_tokens or 0,
                completion_tokens=raw.usage.completion_tokens or 0,
                total_tokens=raw.usage.total_tokens or 0,
            )

        return ModelResponse(
            content=message.content or "",
            tool_calls=parsed_calls,
            finish_reason=choice.finish_reason or "stop",
            usage=usage,
        )
