import os

MOCK_RESPONSE = "Tryb testowy: to deterministyczna odpowiedź asystenta."


def is_mock_mode() -> bool:
    """Return True when LLM_MOCK_MODE enables offline, deterministic answers."""
    return os.getenv("LLM_MOCK_MODE", "").strip().lower() in {"1", "true", "yes"}
