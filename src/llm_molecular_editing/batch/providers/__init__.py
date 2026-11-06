"""Provider adapter registry for Batch request and lifecycle operations."""

from llm_molecular_editing.batch.providers.anthropic import AnthropicAdapter
from llm_molecular_editing.batch.providers.base import ProviderAdapter
from llm_molecular_editing.batch.providers.google import GoogleAdapter
from llm_molecular_editing.batch.providers.openai import OpenAIAdapter

_PROVIDERS: dict[str, ProviderAdapter] = {
    adapter.name: adapter
    for adapter in (OpenAIAdapter(), AnthropicAdapter(), GoogleAdapter())
}


def get_provider(name: str) -> ProviderAdapter:
    """Return the configured provider adapter."""
    try:
        return _PROVIDERS[name]
    except KeyError as exc:
        raise ValueError(f"Unsupported provider: {name}") from exc


__all__ = ["get_provider"]
