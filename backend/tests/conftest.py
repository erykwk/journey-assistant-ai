import pytest


@pytest.fixture(autouse=True)
def disable_llm_mock_mode(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep tests independent of LLM_MOCK_MODE set in the shell or container."""
    monkeypatch.delenv("LLM_MOCK_MODE", raising=False)
