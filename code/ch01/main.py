from __future__ import annotations

import sys

from config import AgentConfig
from llm import LLMClient

SYSTEM_PROMPT = "你是一名严谨的软件工程助手，回答直接、准确、结构清晰。"


def main() -> None:
    if len(sys.argv) < 2:
        print("用法: uv run python code/ch01/main.py \"你的问题\"")
        raise SystemExit(1)

    user_input = " ".join(sys.argv[1:]).strip()
    config = AgentConfig.from_env()
    client = LLMClient(config)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input},
    ]
    response = client.chat(messages)

    print(response.content)
    print(
        f"\n[finish_reason={response.finish_reason} "
        f"prompt={response.usage.prompt_tokens} "
        f"completion={response.usage.completion_tokens} "
        f"total={response.usage.total_tokens}]"
    )


if __name__ == "__main__":
    main()
