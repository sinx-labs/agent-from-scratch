from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class AgentConfig:
    base_url: str
    api_key: str
    model: str
    timeout: float = 60.0
    max_steps: int = 15

    @classmethod
    def from_env(cls) -> AgentConfig:
        load_dotenv()
        api_key = os.getenv("LLM_API_KEY", "").strip()
        if not api_key:
            raise ValueError("缺少环境变量 LLM_API_KEY，请在 .env 中配置")
        return cls(
            base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1").strip(),
            api_key=api_key,
            model=os.getenv("LLM_MODEL", "gpt-4o-mini").strip(),
            timeout=float(os.getenv("LLM_TIMEOUT", "60")),
            max_steps=int(os.getenv("AGENT_MAX_STEPS", "15")),
        )
