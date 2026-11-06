"""OpenAI Responses Batch adapter."""

from __future__ import annotations

from copy import deepcopy
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from openai import OpenAI

from llm_molecular_editing.batch.common import (
    extract_response_output_text,
    load_api_key,
    read_jsonl,
    sdk_object_to_dict,
)
from llm_molecular_editing.batch.providers.base import (
    BatchStatus,
    NormalizedResponse,
    ProviderAdapter,
)
from llm_molecular_editing.config import ExperimentConfig, openai_request_parameters
from llm_molecular_editing.schemas import editor_response_schema

TERMINAL_STATES = {"completed", "failed", "expired", "cancelled"}


class OpenAIAdapter(ProviderAdapter):
    """Implement request preparation and lifecycle operations for OpenAI."""

    name = "openai"

    def with_max_output_tokens(
        self, input_row: dict[str, Any], max_output_tokens: int
    ) -> dict[str, Any]:
        """Copy an OpenAI request and replace its max token limit."""
        request = deepcopy(input_row)
        body = request.get("body")
        if not isinstance(body, dict) or "max_output_tokens" not in body:
            raise ValueError("OpenAI input row has no body.max_output_tokens")
        body["max_output_tokens"] = max_output_tokens
        return request

    def is_successful_batch_state(self, state: str) -> bool:
        """Return whether an OpenAI Batch completed successfully."""
        return state == "completed"

    def build_request(
        self, config: ExperimentConfig, task: dict[str, Any]
    ) -> dict[str, Any]:
        """Build one Responses API Batch input record."""
        prompt_name = str(task.get("result_base", {}).get("prompt_name") or "")
        return {
            "custom_id": task["custom_id"],
            "method": "POST",
            "url": "/v1/responses",
            "body": {
                "model": config.model,
                **openai_request_parameters(
                    config.provider.parameters, prompt_name=prompt_name
                ),
                "instructions": task["rendered_instructions"],
                "input": task["rendered_input"],
                "text": {
                    "format": {
                        "type": "json_schema",
                        "name": "medchem_candidate_generation",
                        "schema": editor_response_schema(config.max_candidates),
                        "strict": True,
                    }
                },
            },
        }

    def submit(
        self,
        config: ExperimentConfig,
        input_path: Path,
        prepare: dict[str, Any],
    ) -> dict[str, Any]:
        """Upload a JSONL input file and create an OpenAI Batch."""
        client = OpenAI(api_key=load_api_key(config.provider.api_key_env))
        with input_path.open("rb") as input_file:
            uploaded_file = client.files.create(file=input_file, purpose="batch")
        batch = client.batches.create(
            input_file_id=uploaded_file.id,
            endpoint="/v1/responses",
            completion_window="24h",
            metadata={
                "evaluation": "llm_molecular_editing",
                "experiment_id": str(prepare["experiment_id"]),
                "run_id": str(prepare["run_id"]),
                "property_key": str(prepare["property_key"]),
            },
        )
        return {
            "schema_version": 1,
            "provider": self.name,
            "submitted_at": datetime.now(UTC).isoformat(),
            "input_file_id": uploaded_file.id,
            "batch_id": batch.id,
            "batch": sdk_object_to_dict(batch),
        }

    def retrieve(
        self, config: ExperimentConfig, submission: dict[str, Any]
    ) -> BatchStatus:
        """Retrieve an OpenAI Batch and normalize its state."""
        client = OpenAI(api_key=load_api_key(config.provider.api_key_env))
        batch = client.batches.retrieve(submission["batch_id"])
        state = str(batch.status)
        return BatchStatus(
            state=state,
            terminal=state in TERMINAL_STATES,
            succeeded=state == "completed",
            raw=sdk_object_to_dict(batch),
        )

    @staticmethod
    def _download_file(client: OpenAI, file_id: str, destination: Path) -> None:
        """Download an OpenAI file across supported SDK response shapes."""
        destination.parent.mkdir(parents=True, exist_ok=True)
        content = client.files.content(file_id)
        if hasattr(content, "write_to_file"):
            content.write_to_file(destination)
        else:
            destination.write_bytes(content.content)

    @staticmethod
    def normalize_output_row(output_row: dict[str, Any]) -> NormalizedResponse:
        """Normalize one Responses Batch output or error record."""
        custom_id = str(output_row.get("custom_id") or "")
        if output_row.get("error"):
            return NormalizedResponse(
                custom_id=custom_id,
                output_text="",
                input_tokens=0,
                output_tokens=0,
                error=str(output_row["error"]),
            )
        response = output_row.get("response")
        if not isinstance(response, dict):
            return NormalizedResponse(
                custom_id, "", 0, 0, "Batch output has no response"
            )
        if response.get("status_code") != 200:
            return NormalizedResponse(
                custom_id=custom_id,
                output_text="",
                input_tokens=0,
                output_tokens=0,
                error=f"HTTP {response.get('status_code')}: {response.get('body')}",
            )
        body = response.get("body")
        if not isinstance(body, dict):
            return NormalizedResponse(
                custom_id, "", 0, 0, "Batch response body is not an object"
            )
        usage = body.get("usage") or {}
        return NormalizedResponse(
            custom_id=custom_id,
            output_text=extract_response_output_text(body),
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
        """Download raw OpenAI output/error JSONL and normalize its rows."""
        del submission
        client = OpenAI(api_key=load_api_key(config.provider.api_key_env))
        output_path = batch_dir / "output.jsonl"
        error_path = batch_dir / "errors.jsonl"
        output_file_id = status.raw.get("output_file_id")
        error_file_id = status.raw.get("error_file_id")
        if output_file_id:
            self._download_file(client, str(output_file_id), output_path)
        if error_file_id:
            self._download_file(client, str(error_file_id), error_path)
        return [
            self.normalize_output_row(row)
            for row in read_jsonl(output_path) + read_jsonl(error_path)
        ]
