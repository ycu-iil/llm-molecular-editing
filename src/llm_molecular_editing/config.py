"""Load and validate experiment configuration."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from llm_molecular_editing.prompt_conditions import (
    PROMPT_NAMES,
    canonical_prompt_name,
    canonical_prompt_names,
)

REASONING_EFFORTS = {"none", "low", "medium", "high", "xhigh", "max"}
SEARCH_CONTEXT_SIZES = {"low", "medium", "high"}
PROVIDER_NAMES = {"openai", "anthropic", "google"}


@dataclass(frozen=True)
class ProviderConfig:
    """API provider, model, credential variable, and provider parameters."""

    name: str
    model: str
    api_key_env: str
    parameters: dict[str, Any]


@dataclass(frozen=True)
class _OpenAIWebSearchParameters:
    """Validated hosted web-search parameters for search-assisted requests."""

    max_tool_calls: int
    search_context_size: str
    allowed_domains: tuple[str, ...]

    def __post_init__(self) -> None:
        """Reject unsafe or ambiguous web-search settings."""
        if (
            isinstance(self.max_tool_calls, bool)
            or not isinstance(self.max_tool_calls, int)
            or self.max_tool_calls < 1
        ):
            raise ValueError(
                "provider.parameters.web_search.max_tool_calls must be at least 1"
            )
        if self.search_context_size not in SEARCH_CONTEXT_SIZES:
            raise ValueError(
                "provider.parameters.web_search.search_context_size must be one of "
                f"{sorted(SEARCH_CONTEXT_SIZES)}"
            )
        if not self.allowed_domains:
            raise ValueError(
                "provider.parameters.web_search.allowed_domains must not be empty"
            )
        if any(
            not domain
            or domain != domain.strip().lower()
            or "://" in domain
            or "/" in domain
            for domain in self.allowed_domains
        ):
            raise ValueError(
                "provider.parameters.web_search.allowed_domains must contain "
                "lowercase hostnames only"
            )
        if len(set(self.allowed_domains)) != len(self.allowed_domains):
            raise ValueError(
                "provider.parameters.web_search.allowed_domains must be unique"
            )

    def response_api_parameters(self) -> dict[str, Any]:
        """Return the audited Responses API web-search request settings."""
        return {
            "tools": [
                {
                    "type": "web_search",
                    "external_web_access": True,
                    "filters": {"allowed_domains": list(self.allowed_domains)},
                    "search_context_size": self.search_context_size,
                }
            ],
            "tool_choice": "required",
            "max_tool_calls": self.max_tool_calls,
            "include": ["web_search_call.action.sources"],
            "store": False,
        }


@dataclass(frozen=True)
class _OpenAIParameters:
    """Validated OpenAI Responses API parameters."""

    max_output_tokens: int | None = None
    reasoning_effort: str | None = None
    temperature: float | None = None
    top_p: float | None = None
    web_search: _OpenAIWebSearchParameters | None = None

    def __post_init__(self) -> None:
        """Reject invalid values before any Batch request is prepared."""
        if self.max_output_tokens is not None and (
            isinstance(self.max_output_tokens, bool)
            or not isinstance(self.max_output_tokens, int)
            or self.max_output_tokens < 1
        ):
            raise ValueError("provider.parameters.max_output_tokens must be at least 1")
        if self.reasoning_effort is not None and (
            not isinstance(self.reasoning_effort, str)
            or self.reasoning_effort not in REASONING_EFFORTS
        ):
            raise ValueError(
                "provider.parameters.reasoning_effort must be one of "
                f"{sorted(REASONING_EFFORTS)}"
            )
        for name, value, lower, upper in [
            ("temperature", self.temperature, 0.0, 2.0),
            ("top_p", self.top_p, 0.0, 1.0),
        ]:
            if value is not None and (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not lower <= value <= upper
            ):
                raise ValueError(
                    f"provider.parameters.{name} must be between {lower} and {upper}"
                )

    def response_api_parameters(self, prompt_name: str | None = None) -> dict[str, Any]:
        """Return only non-null fields in Responses API request-body form."""
        parameters: dict[str, Any] = {}
        if self.max_output_tokens is not None:
            parameters["max_output_tokens"] = self.max_output_tokens
        if self.reasoning_effort is not None:
            parameters["reasoning"] = {"effort": self.reasoning_effort}
        if self.temperature is not None:
            parameters["temperature"] = self.temperature
        if self.top_p is not None:
            parameters["top_p"] = self.top_p
        if (
            self.web_search is not None
            and canonical_prompt_name(prompt_name) == "search-assisted"
        ):
            parameters.update(self.web_search.response_api_parameters())
        return parameters


@dataclass(frozen=True)
class PropertyConfig:
    """Validated configuration for one molecular-property task."""

    key: str
    evaluation_prefix: str
    strategy_library: Path
    prompt_target_property: str


@dataclass(frozen=True)
class ExperimentConfig:
    """Validated experiment settings with paths resolved to absolute paths."""

    source_path: Path
    repository_root: Path
    experiment_id: str
    description: str
    provider: ProviderConfig
    repeats: int
    max_candidates: int
    prompt_conditions: tuple[str, ...]
    evaluation_set: Path
    research_source_registry: Path | None
    prompt_config: Path
    output_root: Path
    properties: dict[str, PropertyConfig]

    @property
    def model(self) -> str:
        """Return the configured provider model ID."""
        return self.provider.model

    def run_group_dir(
        self,
        run_id: str,
        property_key: str,
        output_root: Path | None = None,
    ) -> Path:
        """Return the output directory for one run and property combination."""
        root = output_root.resolve() if output_root else self.output_root
        return root / self.experiment_id / run_id / property_key


def _repository_root(config_path: Path) -> Path:
    """Locate the repository root that owns an experiment configuration."""
    for parent in (config_path.parent, *config_path.parents):
        if (parent / "pyproject.toml").exists():
            return parent
    raise ValueError(
        f"Could not find pyproject.toml above experiment config: {config_path}"
    )


def _resolve(root: Path, value: Any, field: str) -> Path:
    """Validate a configured path and resolve it relative to the repository."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty path string")
    path = Path(value)
    return path.resolve() if path.is_absolute() else (root / path).resolve()


def _load_openai_parameters(raw: Any) -> _OpenAIParameters:
    """Load optional Responses API settings from provider parameters."""
    raw = raw or {}
    if not isinstance(raw, dict):
        raise ValueError("provider.parameters must be an object")
    allowed = {
        "max_output_tokens",
        "reasoning_effort",
        "temperature",
        "top_p",
        "web_search",
    }
    unknown = sorted(set(raw) - allowed)
    if unknown:
        raise ValueError(f"Unknown OpenAI provider.parameters fields: {unknown}")
    raw_web_search = raw.get("web_search")
    web_search = None
    if raw_web_search is not None:
        if not isinstance(raw_web_search, dict):
            raise ValueError("provider.parameters.web_search must be an object")
        allowed_web_fields = {
            "max_tool_calls",
            "search_context_size",
            "allowed_domains",
        }
        unknown_web_fields = sorted(set(raw_web_search) - allowed_web_fields)
        if unknown_web_fields:
            raise ValueError(
                f"Unknown provider.parameters.web_search fields: {unknown_web_fields}"
            )
        raw_domains = raw_web_search.get("allowed_domains")
        if not isinstance(raw_domains, list) or any(
            not isinstance(domain, str) for domain in raw_domains
        ):
            raise ValueError(
                "provider.parameters.web_search.allowed_domains must be a list "
                "of strings"
            )
        web_search = _OpenAIWebSearchParameters(
            max_tool_calls=raw_web_search.get("max_tool_calls"),
            search_context_size=raw_web_search.get("search_context_size"),
            allowed_domains=tuple(raw_domains),
        )
    return _OpenAIParameters(
        max_output_tokens=raw.get("max_output_tokens"),
        reasoning_effort=raw.get("reasoning_effort"),
        temperature=raw.get("temperature"),
        top_p=raw.get("top_p"),
        web_search=web_search,
    )


def openai_request_parameters(
    raw: dict[str, Any], prompt_name: str | None = None
) -> dict[str, Any]:
    """Translate configured provider parameters to a Responses API body."""
    return _load_openai_parameters(raw).response_api_parameters(prompt_name)


def _load_provider(
    raw: dict[str, Any], experiment: dict[str, Any], schema_version: int
) -> ProviderConfig:
    """Load a provider block, mapping legacy schema 1 to OpenAI."""
    if schema_version == 1:
        model = str(experiment.get("model") or "").strip()
        if not model:
            raise ValueError("experiment.model must be a non-empty string")
        parameters = dict(experiment.get("gpt_parameters") or {})
        return ProviderConfig(
            name="openai",
            model=model,
            api_key_env="OPENAI_API_KEY",
            parameters=parameters,
        )

    provider = raw.get("provider")
    if not isinstance(provider, dict):
        raise ValueError("provider must be an object")
    name = str(provider.get("name") or "").strip()
    model = str(provider.get("model") or "").strip()
    api_key_env = str(provider.get("api_key_env") or "").strip()
    parameters = provider.get("parameters", {})
    if name not in PROVIDER_NAMES:
        raise ValueError(f"provider.name must be one of {sorted(PROVIDER_NAMES)}")
    if not model:
        raise ValueError("provider.model must be a non-empty string")
    if not api_key_env:
        raise ValueError("provider.api_key_env must be a non-empty string")
    if not isinstance(parameters, dict):
        raise ValueError("provider.parameters must be an object")
    return ProviderConfig(
        name=name,
        model=model,
        api_key_env=api_key_env,
        parameters=dict(parameters),
    )


def load_experiment_config(path: str | Path) -> ExperimentConfig:
    """Load a schema-version-1 YAML file into a validated configuration."""
    source_path = Path(path).resolve()
    with source_path.open(encoding="utf-8") as handle:
        raw = yaml.safe_load(handle)
    if not isinstance(raw, dict):
        raise ValueError(f"Experiment config must be a YAML object: {source_path}")
    schema_version = raw.get("schema_version")
    if schema_version not in {1, 2}:
        raise ValueError("Only experiment config schema versions 1 and 2 are supported")

    root = _repository_root(source_path)
    experiment = raw.get("experiment")
    if not isinstance(experiment, dict):
        raise ValueError("experiment must be an object")

    prompt_conditions = canonical_prompt_names(
        experiment.get("prompt_conditions") or ()
    )
    if not prompt_conditions or any(
        name not in PROMPT_NAMES for name in prompt_conditions
    ):
        raise ValueError(f"prompt_conditions must contain only {list(PROMPT_NAMES)}")

    repeats = int(experiment.get("repeats", 0))
    max_candidates = int(experiment.get("max_candidates", 0))
    if repeats != 1:
        raise ValueError("experiment.repeats must be 1; use run_id for replicates")
    if max_candidates < 1:
        raise ValueError("experiment.max_candidates must be at least 1")

    raw_properties = raw.get("properties")
    if not isinstance(raw_properties, dict) or not raw_properties:
        raise ValueError("properties must be a non-empty object")
    properties: dict[str, PropertyConfig] = {}
    for key, value in raw_properties.items():
        if not isinstance(value, dict):
            raise ValueError(f"properties.{key} must be an object")
        target = str(value.get("prompt_target_property") or "").strip()
        prefix = str(value.get("evaluation_prefix") or "").strip()
        if not target or not prefix:
            raise ValueError(
                f"properties.{key} requires evaluation_prefix and "
                "prompt_target_property"
            )
        properties[str(key)] = PropertyConfig(
            key=str(key),
            evaluation_prefix=prefix,
            strategy_library=_resolve(
                root,
                value.get("strategy_library"),
                f"properties.{key}.strategy_library",
            ),
            prompt_target_property=target,
        )

    output_root = _resolve(root, raw.get("output_root", "outputs"), "output_root")
    provider = _load_provider(raw, experiment, schema_version)
    if provider.name == "openai":
        openai_parameters = _load_openai_parameters(provider.parameters)
        has_research_guided = "search-assisted" in prompt_conditions
        if has_research_guided != (openai_parameters.web_search is not None):
            raise ValueError(
                "OpenAI search-assisted experiments must configure "
                "provider.parameters.web_search, and other experiments must not"
            )
    return ExperimentConfig(
        source_path=source_path,
        repository_root=root,
        experiment_id=str(experiment.get("id") or "").strip(),
        description=str(experiment.get("description") or "").strip(),
        provider=provider,
        repeats=repeats,
        max_candidates=max_candidates,
        prompt_conditions=prompt_conditions,
        evaluation_set=_resolve(root, raw.get("evaluation_set"), "evaluation_set"),
        research_source_registry=(
            _resolve(
                root,
                raw.get("research_source_registry"),
                "research_source_registry",
            )
            if raw.get("research_source_registry") is not None
            else None
        ),
        prompt_config=_resolve(root, raw.get("prompt_config"), "prompt_config"),
        output_root=output_root,
        properties=properties,
    )
