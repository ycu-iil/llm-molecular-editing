"""Anthropic Messages Batch adapter."""

from __future__ import annotations

from copy import deepcopy
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from anthropic import Anthropic, transform_schema

from llm_molecular_editing.batch.common import (
    load_api_key,
    read_jsonl,
    sdk_object_to_dict,
    write_jsonl,
)
from llm_molecular_editing.batch.providers.base import (
    BatchStatus,
    NormalizedResponse,
    ProviderAdapter,
)
from llm_molecular_editing.config import ExperimentConfig
from llm_molecular_editing.schemas import editor_response_schema

ANTHROPIC_EFFORT_LEVELS = {"low", "medium", "high", "xhigh", "max"}


class AnthropicAdapter(ProviderAdapter):
    """Implement request preparation and lifecycle operations for Anthropic."""

    name = "anthropic"

    def with_max_output_tokens(
        self, input_row: dict[str, Any], max_output_tokens: int
    ) -> dict[str, Any]:
        """Copy an Anthropic request and replace its max token limit."""
        request = deepcopy(input_row)
        params = request.get("params")
        if not isinstance(params, dict) or "max_tokens" not in params:
            raise ValueError("Anthropic input row has no params.max_tokens")
        params["max_tokens"] = max_output_tokens
        return request

    def is_successful_batch_state(self, state: str) -> bool:
        """Return whether an Anthropic Message Batch completed."""
        return state == "ended"

    def build_request(
        self, config: ExperimentConfig, task: dict[str, Any]
    ) -> dict[str, Any]:
        """Build one Messages Batch input record with a JSON schema output."""
        max_tokens = config.provider.parameters.get("max_output_tokens")
        if isinstance(max_tokens, bool) or not isinstance(max_tokens, int):
            raise ValueError(
                "Anthropic provider.parameters.max_output_tokens must be an integer"
            )
        if max_tokens < 1:
            raise ValueError(
                "Anthropic provider.parameters.max_output_tokens must be at least 1"
            )
        effort = config.provider.parameters.get("effort")
        if effort is not None and (
            not isinstance(effort, str) or effort not in ANTHROPIC_EFFORT_LEVELS
        ):
            raise ValueError(
                "Anthropic provider.parameters.effort must be one of "
                f"{sorted(ANTHROPIC_EFFORT_LEVELS)}"
            )
        unknown = set(config.provider.parameters) - {"max_output_tokens", "effort"}
        if unknown:
            raise ValueError(
                f"Unknown Anthropic provider parameters: {sorted(unknown)}"
            )
        output_config: dict[str, Any] = {
            "format": {
                "type": "json_schema",
                "schema": transform_schema(
                    editor_response_schema(config.max_candidates)
                ),
            }
        }
        if effort is not None:
            output_config["effort"] = effort
        return {
            "custom_id": task["custom_id"],
            "params": {
                "model": config.model,
                "max_tokens": max_tokens,
                "system": task["rendered_instructions"],
                "messages": [{"role": "user", "content": task["rendered_input"]}],
                "output_config": output_config,
            },
        }

    def submit(
        self,
        config: ExperimentConfig,
        input_path: Path,
        prepare: dict[str, Any],
    ) -> dict[str, Any]:
        """Create an Anthropic Message Batch from the prepared requests."""
        del prepare
        client = Anthropic(api_key=load_api_key(config.provider.api_key_env))
        batch = client.messages.batches.create(requests=read_jsonl(input_path))
        return {
            "schema_version": 1,
            "provider": self.name,
            "submitted_at": datetime.now(UTC).isoformat(),
            "batch_id": batch.id,
            "batch": sdk_object_to_dict(batch),
        }

    def retrieve(
        self, config: ExperimentConfig, submission: dict[str, Any]
    ) -> BatchStatus:
        """Retrieve an Anthropic Message Batch and normalize its state."""
        client = Anthropic(api_key=load_api_key(config.provider.api_key_env))
        batch = client.messages.batches.retrieve(submission["batch_id"])
        state = str(batch.processing_status)
        return BatchStatus(
            state=state,
            terminal=state == "ended",
            succeeded=state == "ended",
            raw=sdk_object_to_dict(batch),
        )

    @staticmethod
    def normalize_output_row(output_row: dict[str, Any]) -> NormalizedResponse:
        """Normalize one Message Batch result record."""
        custom_id = str(output_row.get("custom_id") or "")
        result = output_row.get("result")
        if not isinstance(result, dict):
            return NormalizedResponse(
                custom_id, "", 0, 0, "Batch result is not an object"
            )
        if result.get("type") != "succeeded":
            return NormalizedResponse(
                custom_id=custom_id,
                output_text="",
                input_tokens=0,
                output_tokens=0,
                error=str(result),
            )
        message = result.get("message")
        if not isinstance(message, dict):
            return NormalizedResponse(
                custom_id, "", 0, 0, "Succeeded result has no message"
            )
        text_parts = [
            str(part.get("text") or "")
            for part in message.get("content", [])
            if isinstance(part, dict) and part.get("type") == "text"
        ]
        usage = message.get("usage") or {}
        return NormalizedResponse(
            custom_id=custom_id,
            output_text="\n".join(text_parts).strip(),
            input_tokens=int(usage.get("input_tokens", 0) or 0),
            output_tokens=int(usage.get("output_tokens", 0) or 0),
        )

    def collect_responses(
        self,
        config: ExperimentConfig,
        submission: dict[str, Any],
        status: BatchStatus,
        batch_dir: Path,
    ) -> list[NormalizedResponse]:
        """Persist raw Message Batch results and normalize their rows."""
        del status
        client = Anthropic(api_key=load_api_key(config.provider.api_key_env))
        raw_rows = [
            sdk_object_to_dict(row)
            for row in client.messages.batches.results(submission["batch_id"])
        ]
        write_jsonl(batch_dir / "output.jsonl", raw_rows)
        return [self.normalize_output_row(row) for row in raw_rows]
