"""Shared interfaces for provider-specific Batch APIs."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from llm_molecular_editing.config import ExperimentConfig


@dataclass(frozen=True)
class BatchStatus:
    """Provider-neutral state returned by a remote Batch status check."""

    state: str
    terminal: bool
    succeeded: bool
    raw: dict[str, Any]


@dataclass(frozen=True)
class NormalizedResponse:
    """Provider-neutral model response for one prepared task."""

    custom_id: str
    output_text: str
    input_tokens: int
    output_tokens: int
    error: str | None = None


class ProviderAdapter(ABC):
    """Translate the common experiment contract to one provider's Batch API."""

    name: str

    @abstractmethod
    def build_request(
        self, config: ExperimentConfig, task: dict[str, Any]
    ) -> dict[str, Any]:
        """Build one provider-native Batch input record."""

    @abstractmethod
    def submit(
        self,
        config: ExperimentConfig,
        input_path: Path,
        prepare: dict[str, Any],
    ) -> dict[str, Any]:
        """Submit a prepared input file and return persisted identifiers."""

    @abstractmethod
    def retrieve(
        self, config: ExperimentConfig, submission: dict[str, Any]
    ) -> BatchStatus:
        """Retrieve and normalize the current remote Batch state."""

    @abstractmethod
    def collect_responses(
        self,
        config: ExperimentConfig,
        submission: dict[str, Any],
        status: BatchStatus,
        batch_dir: Path,
    ) -> list[NormalizedResponse]:
        """Persist raw outputs and return provider-neutral responses."""

    def input_custom_id(self, input_row: dict[str, Any]) -> str:
        """Return the task identifier from one provider-native input row."""
        value = input_row.get("custom_id", input_row.get("key", ""))
        return str(value)

    @abstractmethod
    def with_max_output_tokens(
        self, input_row: dict[str, Any], max_output_tokens: int
    ) -> dict[str, Any]:
        """Return a copy of an input record with only its output limit changed."""

    @abstractmethod
    def is_successful_batch_state(self, state: str) -> bool:
        """Return whether a persisted provider-native Batch state succeeded."""
