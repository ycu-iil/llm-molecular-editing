"""Google Gemini Batch adapter."""

from __future__ import annotations

from copy import deepcopy
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from google import genai

from llm_molecular_editing.batch.common import (
    load_api_key,
    read_jsonl,
    sdk_object_to_dict,
)
from llm_molecular_editing.batch.providers.base import (
    BatchStatus,
    NormalizedResponse,
    ProviderAdapter,
)
from llm_molecular_editing.config import ExperimentConfig
from llm_molecular_editing.schemas import editor_response_schema

TERMINAL_STATES = {
    "JOB_STATE_SUCCEEDED",
    "JOB_STATE_FAILED",
    "JOB_STATE_CANCELLED",
    "JOB_STATE_EXPIRED",
}
THINKING_LEVELS = {"minimal", "low", "medium", "high"}


class GoogleAdapter(ProviderAdapter):
    """Implement request preparation and lifecycle operations for Gemini."""

    name = "google"

    def with_max_output_tokens(
        self, input_row: dict[str, Any], max_output_tokens: int
    ) -> dict[str, Any]:
        """Copy a Gemini request and replace its max token limit."""
        retry_request = deepcopy(input_row)
        request = retry_request.get("request")
        generation_config = (
            request.get("generation_config") if isinstance(request, dict) else None
        )
        if not isinstance(generation_config, dict):
            raise ValueError("Google input row has no request.generation_config object")
        generation_config["max_output_tokens"] = max_output_tokens
        return retry_request

    def is_successful_batch_state(self, state: str) -> bool:
        """Return whether a Gemini Batch job completed successfully."""
        return state == "JOB_STATE_SUCCEEDED"

    def build_request(
        self, config: ExperimentConfig, task: dict[str, Any]
    ) -> dict[str, Any]:
        """Build one Gemini file-based Batch input record."""
        parameters = config.provider.parameters
        unknown = set(parameters) - {"max_output_tokens", "thinking_level"}
        if unknown:
            raise ValueError(f"Unknown Google provider parameters: {sorted(unknown)}")
        generation_config: dict[str, Any] = {
            "response_mime_type": "application/json",
            # Batch parses response_schema as the older OpenAPI Schema message,
            # which rejects JSON Schema keywords such as additionalProperties.
            "response_json_schema": editor_response_schema(config.max_candidates),
        }
        max_tokens = parameters.get("max_output_tokens")
        if max_tokens is not None:
            if (
                isinstance(max_tokens, bool)
                or not isinstance(max_tokens, int)
                or max_tokens < 1
            ):
                raise ValueError(
                    "Google provider.parameters.max_output_tokens must be at least 1"
                )
            generation_config["max_output_tokens"] = max_tokens
        thinking_level = parameters.get("thinking_level")
        if thinking_level is not None:
            if thinking_level not in THINKING_LEVELS:
                raise ValueError(
                    "Google provider.parameters.thinking_level must be one of "
                    f"{sorted(THINKING_LEVELS)}"
                )
            generation_config["thinking_config"] = {"thinking_level": thinking_level}
        return {
            "key": task["custom_id"],
            "request": {
                "system_instruction": {
                    "parts": [{"text": task["rendered_instructions"]}]
                },
                "contents": [
                    {
                        "role": "user",
                        "parts": [{"text": task["rendered_input"]}],
                    }
                ],
                "generation_config": generation_config,
            },
        }

    def submit(
        self,
        config: ExperimentConfig,
        input_path: Path,
        prepare: dict[str, Any],
    ) -> dict[str, Any]:
        """Upload JSONL to the Files API and create a Gemini Batch job."""
        client = genai.Client(api_key=load_api_key(config.provider.api_key_env))
        display_name = (
            f"{prepare['experiment_id']}-{prepare['run_id']}-{prepare['property_key']}"
        )
        uploaded_file = client.files.upload(
            file=input_path,
            config={"display_name": display_name, "mime_type": "application/jsonl"},
        )
        if not uploaded_file.name:
            raise RuntimeError("Gemini Files API did not return an input file name")
        batch = client.batches.create(
            model=config.model,
            src=uploaded_file.name,
            config={"display_name": display_name},
        )
        if not batch.name:
            raise RuntimeError("Gemini Batch API did not return a job name")
        return {
            "schema_version": 1,
            "provider": self.name,
            "submitted_at": datetime.now(UTC).isoformat(),
            "input_file_id": uploaded_file.name,
            "batch_id": batch.name,
            "batch": sdk_object_to_dict(batch),
        }

    def retrieve(
        self, config: ExperimentConfig, submission: dict[str, Any]
    ) -> BatchStatus:
        """Retrieve a Gemini Batch and normalize its state."""
        client = genai.Client(api_key=load_api_key(config.provider.api_key_env))
        batch = client.batches.get(name=submission["batch_id"])
        state_value = batch.state
        state = state_value.name if hasattr(state_value, "name") else str(state_value)
        return BatchStatus(
            state=state,
            terminal=state in TERMINAL_STATES,
            succeeded=state == "JOB_STATE_SUCCEEDED",
            raw=sdk_object_to_dict(batch),
        )

    @staticmethod
    def normalize_output_row(output_row: dict[str, Any]) -> NormalizedResponse:
        """Normalize one file-based Gemini Batch output record."""
        custom_id = str(output_row.get("key") or "")
        error = output_row.get("error")
        if error:
            return NormalizedResponse(custom_id, "", 0, 0, str(error))
        response = output_row.get("response")
        if not isinstance(response, dict):
            return NormalizedResponse(
                custom_id, "", 0, 0, "Batch output has no response"
            )
        candidates = response.get("candidates") or []
        text_parts: list[str] = []
        for candidate in candidates:
            if not isinstance(candidate, dict):
                continue
            content = candidate.get("content") or {}
            for part in content.get("parts", []):
                if (
                    isinstance(part, dict)
                    and not part.get("thought", False)
                    and isinstance(part.get("text"), str)
                ):
                    text_parts.append(part["text"])
        usage = response.get("usageMetadata") or response.get("usage_metadata") or {}

        def usage_value(camel: str, snake: str) -> int:
            return int(usage.get(camel, usage.get(snake, 0)) or 0)

        input_tokens = usage_value("promptTokenCount", "prompt_token_count")
        output_tokens = usage_value(
            "candidatesTokenCount", "candidates_token_count"
        ) + usage_value("thoughtsTokenCount", "thoughts_token_count")
        return NormalizedResponse(
            custom_id=custom_id,
            output_text="\n".join(text_parts).strip(),
            input_tokens=input_tokens,
            output_tokens=output_tokens,
        )

    def collect_responses(
        self,
        config: ExperimentConfig,
        submission: dict[str, Any],
        status: BatchStatus,
        batch_dir: Path,
    ) -> list[NormalizedResponse]:
        """Download raw Gemini output JSONL and normalize its rows."""
        del submission
        destination = status.raw.get("dest") or {}
        output_file_id = destination.get("file_name") or destination.get("fileName")
        if not output_file_id:
            raise RuntimeError("Succeeded Gemini Batch has no output file")
        client = genai.Client(api_key=load_api_key(config.provider.api_key_env))
        output_path = batch_dir / "output.jsonl"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(client.files.download(file=str(output_file_id)))
        return [self.normalize_output_row(row) for row in read_jsonl(output_path)]
