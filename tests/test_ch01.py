from __future__ import annotations

import importlib
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parent.parent
CH01_DIR = str(ROOT / "code" / "ch01")
MODULES = ("config", "llm", "main")


@contextmanager
def load_ch01() -> Iterator[dict[str, Any]]:
    saved = {name: sys.modules.pop(name) for name in MODULES if name in sys.modules}
    sys.path.insert(0, CH01_DIR)
    try:
        yield {name: importlib.import_module(name) for name in MODULES}
    finally:
        for name in MODULES:
            sys.modules.pop(name, None)
        if CH01_DIR in sys.path:
            sys.path.remove(CH01_DIR)
        sys.modules.update(saved)


def test_ch01_config_validation(monkeypatch: pytest.MonkeyPatch) -> None:
    with load_ch01() as mod:
        monkeypatch.setattr(mod["config"], "load_dotenv", lambda: None)
        monkeypatch.delenv("LLM_API_KEY", raising=False)
        with pytest.raises(ValueError, match="LLM_API_KEY"):
            mod["config"].AgentConfig.from_env()

        monkeypatch.setenv("LLM_API_KEY", "test-key")
        monkeypatch.setenv("LLM_MODEL", "demo-model")
        cfg = mod["config"].AgentConfig.from_env()
        assert cfg.api_key == "test-key"
        assert cfg.model == "demo-model"


def test_ch01_llm_client_normalizes_response(monkeypatch: pytest.MonkeyPatch) -> None:
    with load_ch01() as mod:
        fake_raw = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    finish_reason="tool_calls",
                    message=SimpleNamespace(
                        content=None,
                        tool_calls=[
                            SimpleNamespace(
                                id="call_1",
                                function=SimpleNamespace(name="read_file", arguments='{"path":"README.md"}'),
                            )
                        ],
                    ),
                )
            ],
            usage=SimpleNamespace(prompt_tokens=10, completion_tokens=5, total_tokens=15),
        )

        class FakeOpenAI:
            def __init__(self, **_kwargs: Any) -> None:
                self.chat = SimpleNamespace(
                    completions=SimpleNamespace(create=lambda **_req: fake_raw)
                )

        monkeypatch.setattr(mod["llm"], "OpenAI", FakeOpenAI)
        cfg = mod["config"].AgentConfig(
            base_url="https://example.com/v1",
            api_key="test-key",
            model="demo-model",
        )
        res = mod["llm"].LLMClient(cfg).chat([{"role": "user", "content": "hi"}])

        assert res.content == ""
        assert res.finish_reason == "tool_calls"
        assert len(res.tool_calls) == 1
        assert res.tool_calls[0].name == "read_file"
        assert res.usage.total_tokens == 15
