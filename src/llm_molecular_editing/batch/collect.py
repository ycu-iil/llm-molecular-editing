"""Check or collect a provider Batch editor evaluation."""

from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from llm_molecular_editing.batch.common import (
    CSV_FIELDS,
    is_exact_match,
    no_candidate_status,
    read_json,
    read_jsonl,
    write_csv,
    write_json,
    write_jsonl,
)
from llm_molecular_editing.batch.providers import get_provider
from llm_molecular_editing.batch.providers.base import NormalizedResponse
from llm_molecular_editing.batch.research_audit import (
    build_research_audit_record,
    load_openai_response_bodies,
    summarize_research_audits,
)
from llm_molecular_editing.config import load_experiment_config
from llm_molecular_editing.prompt_conditions import (
    PROMPT_DIR_NAMES,
    canonical_prompt_name,
    canonical_prompt_names,
)


def _nonnegative_count(value: Any) -> int | None:
    """Return a non-negative integer count, excluding booleans."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        return None
    return value


def format_status_line(
    property_key: str,
    state: str,
    batch: dict[str, Any],
    *,
    prepared_total: int | None = None,
) -> str:
    """Format provider status with request progress when counts are available."""
    request_counts = batch.get("request_counts")
    if not isinstance(request_counts, dict):
        return f"{property_key}: {state}"

    completed = _nonnegative_count(request_counts.get("completed"))
    if completed is None:
        completed = _nonnegative_count(request_counts.get("succeeded"))
    failed = _nonnegative_count(request_counts.get("failed"))
    if failed is None:
        failure_fields = ("errored", "canceled", "cancelled", "expired")
        failure_counts = [
            _nonnegative_count(request_counts.get(field))
            for field in failure_fields
            if field in request_counts
        ]
        failed = (
            sum(value for value in failure_counts if value is not None)
            if failure_counts
            else None
        )
    if completed is None or failed is None:
        return f"{property_key}: {state}"

    total = _nonnegative_count(request_counts.get("total"))
    fallback_total = _nonnegative_count(prepared_total)
    if (total is None or total == 0) and fallback_total:
        total = fallback_total
    if total is None:
        processing = _nonnegative_count(request_counts.get("processing"))
        if processing is not None:
            total = completed + failed + processing
    if total is None or total < completed + failed:
        return f"{property_key}: {state}"

    finished = completed + failed
    remaining = total - finished
    return (
        f"{property_key}: {state} "
        f"({finished:,}/{total:,} finished; {completed:,} completed, "
        f"{failed:,} failed, {remaining:,} remaining)"
    )


def _error_result(base: dict[str, Any], message: str) -> dict[str, Any]:
    """Build a schema-compatible result row for a failed request."""
    result = dict(base)
    result.pop("reference_child_canonical_smiles", None)
    result.update(
        {
            "status": "error_batch_request",
            "candidate_rank": "",
            "candidate_smiles": "",
            "exact_match": False,
            "edit_summary": "",
            "editor_rationale": "",
            "input_tokens": 0,
            "output_tokens": 0,
            "error": message,
        }
    )
    return result


def _parse_successful_response(
    base: dict[str, Any], response: NormalizedResponse, max_candidates: int
) -> list[dict[str, Any]]:
    """Convert a successful API response into candidate-level result rows."""
    output_text = response.output_text
    if not output_text:
        return [_error_result(base, "Batch response did not contain output_text")]
    try:
        parsed = json.loads(output_text)
    except json.JSONDecodeError as exc:
        return [_error_result(base, f"Invalid JSON response: {exc}")]
    if not isinstance(parsed, dict):
        return [_error_result(base, "JSON response is not an object")]
    candidates = parsed.get("candidates")
    if not isinstance(candidates, list):
        return [_error_result(base, "Response field 'candidates' is not an array")]
    candidates = [
        item for item in candidates[:max_candidates] if isinstance(item, dict)
    ]
    input_tokens = response.input_tokens
    output_tokens = response.output_tokens
    common = dict(base)
    reference = str(common.pop("reference_child_canonical_smiles", "") or "")
    common.update(
        {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "error": "",
        }
    )
    if not candidates:
        status, error = no_candidate_status(input_tokens, output_tokens)
        return [
            {
                **common,
                "status": status,
                "candidate_rank": "",
                "candidate_smiles": "",
                "exact_match": False,
                "edit_summary": "",
                "editor_rationale": "",
                "error": error,
            }
        ]
    rows: list[dict[str, Any]] = []
    for rank, candidate in enumerate(candidates, start=1):
        candidate_smiles = str(candidate.get("smiles") or "")
        rows.append(
            {
                **common,
                "status": "ok",
                "candidate_rank": rank,
                "candidate_smiles": candidate_smiles,
                "exact_match": is_exact_match(candidate_smiles, reference),
                "edit_summary": candidate.get("edit_summary") or "",
                "editor_rationale": candidate.get("rationale") or "",
            }
        )
    return rows


def _prompt_record(manifest: dict[str, Any]) -> dict[str, Any]:
    """Extract the prompt fields retained for auditing and publication."""
    base = manifest["result_base"]
    return {
        "custom_id": manifest["custom_id"],
        "evaluation_id": base["evaluation_id"],
        "repeat_index": base["repeat_index"],
        "repeat_total": base["repeat_total"],
        "prompt_name": canonical_prompt_name(base["prompt_name"]),
        "property_key": base["property_key"],
        "strategy_id": base["strategy_id"],
        "strategy_name": base["strategy_name"],
        "strategy_index": base["strategy_index"],
        "strategy_total": base["strategy_total"],
        "rendered_instructions": manifest.get("rendered_instructions", ""),
        "rendered_input": manifest.get("rendered_input", ""),
        "rendered_prompt": manifest["rendered_prompt"],
    }


def collect_run(
    config_path: Path,
    property_key: str,
    run_id: str,
    *,
    output_root: Path | None = None,
    status_only: bool = False,
    allow_partial: bool = False,
) -> str:
    """Check a Batch and, when complete, materialize all local result files."""
    config = load_experiment_config(config_path)
    run_group = config.run_group_dir(run_id, property_key, output_root)
    batch_dir = run_group / "batch"
    submission = read_json(batch_dir / "submission.json")
    provider = get_provider(config.provider.name)
    provider_status = provider.retrieve(config, submission)
    write_json(
        batch_dir / "status.json",
        {
            "checked_at": datetime.now(UTC).isoformat(),
            "provider": config.provider.name,
            "state": provider_status.state,
            "terminal": provider_status.terminal,
            "succeeded": provider_status.succeeded,
            "batch": provider_status.raw,
        },
    )
    if status_only:
        return provider_status.state
    if not provider_status.terminal:
        raise RuntimeError(f"Batch is not finished: {provider_status.state}")
    partial_state = provider_status.state in {"expired", "cancelled"}
    if not provider_status.succeeded and not (allow_partial and partial_state):
        raise RuntimeError(f"Batch ended with status {provider_status.state}")

    normalized_responses = provider.collect_responses(
        config, submission, provider_status, batch_dir
    )

    prepare = read_json(batch_dir / "prepare.json")
    prepare["prompt_names"] = canonical_prompt_names(prepare["prompt_names"])
    manifest_rows = read_jsonl(batch_dir / "manifest.jsonl")
    for manifest in manifest_rows:
        base = manifest["result_base"]
        base["prompt_name"] = canonical_prompt_name(base["prompt_name"], strict=True)
    input_rows = read_jsonl(batch_dir / "input.jsonl")
    # The manifest is authoritative: iterating over it preserves requests that
    # are absent from both the normal output file and the API error file.
    output_by_id = {row.custom_id: row for row in normalized_responses}
    if any(not row.custom_id for row in normalized_responses) or len(
        output_by_id
    ) != len(normalized_responses):
        raise ValueError("Provider output contains duplicate or empty request IDs")
    input_by_id = {provider.input_custom_id(row): row for row in input_rows}
    results = {name: [] for name in prepare["prompt_names"]}
    prompts = {name: [] for name in prepare["prompt_names"]}
    result_rows_by_custom_id: dict[str, list[dict[str, Any]]] = {}
    failed_requests: list[dict[str, Any]] = []
    for manifest in manifest_rows:
        custom_id = str(manifest["custom_id"])
        base = manifest["result_base"]
        prompt_name = str(base["prompt_name"])
        prompts[prompt_name].append(_prompt_record(manifest))
        output_row = output_by_id.get(custom_id)
        if output_row is None:
            parsed = [
                _error_result(base, "No output row was returned for this request")
            ]
            results[prompt_name].extend(parsed)
            result_rows_by_custom_id[custom_id] = parsed
            if custom_id in input_by_id:
                failed_requests.append(input_by_id[custom_id])
            continue
        if output_row.error:
            parsed = [_error_result(base, output_row.error)]
            results[prompt_name].extend(parsed)
            result_rows_by_custom_id[custom_id] = parsed
            if custom_id in input_by_id:
                failed_requests.append(input_by_id[custom_id])
            continue
        parsed = _parse_successful_response(
            base, output_row, int(prepare["max_candidates"])
        )
        results[prompt_name].extend(parsed)
        result_rows_by_custom_id[custom_id] = parsed
        if any(str(row["status"]).startswith("error") for row in parsed):
            if custom_id in input_by_id:
                failed_requests.append(input_by_id[custom_id])

    research_audit_summary: dict[str, Any] | None = None
    if "search-assisted" in prepare["prompt_names"]:
        response_bodies = (
            load_openai_response_bodies(batch_dir)
            if config.provider.name == "openai"
            else {}
        )
        web_search = config.provider.parameters.get("web_search") or {}
        max_tool_calls = int(web_search.get("max_tool_calls") or 0)
        research_audits = [
            build_research_audit_record(
                manifest,
                result_rows_by_custom_id[str(manifest["custom_id"])],
                response_bodies.get(str(manifest["custom_id"])),
                run_id=run_id,
                max_tool_calls=max_tool_calls,
            )
            for manifest in manifest_rows
            if manifest["result_base"]["prompt_name"] == "search-assisted"
        ]
        research_dir = run_group / PROMPT_DIR_NAMES["search-assisted"]
        write_jsonl(research_dir / "research_audit.jsonl", research_audits)
        research_audit_summary = summarize_research_audits(research_audits)
        write_json(batch_dir / "research_audit_summary.json", research_audit_summary)
        for audit in research_audits:
            rows = result_rows_by_custom_id[str(audit["custom_id"])]
            candidates_by_rank = {
                int(candidate["candidate_rank"]): candidate
                for candidate in audit["candidates"]
            }
            exclusion_reason = ";".join(audit["source_exclusion_reasons"])
            for row in rows:
                row["source_exposure_detected"] = audit["source_exposure_detected"]
                row["source_exclusion_reason"] = exclusion_reason
                rank = row.get("candidate_rank")
                candidate = candidates_by_rank.get(int(rank)) if rank else None
                if candidate is not None:
                    row["candidate_source_valid"] = candidate["candidate_source_valid"]
                    row["eligible_exact_match"] = candidate["eligible_exact_match"]

    for prompt_name in prepare["prompt_names"]:
        prompt_dir = run_group / PROMPT_DIR_NAMES[prompt_name]
        write_jsonl(prompt_dir / "results.jsonl", results[prompt_name])
        write_jsonl(prompt_dir / "prompts.jsonl", prompts[prompt_name])
        write_csv(prompt_dir / "results.csv", results[prompt_name])

    write_jsonl(batch_dir / "failed_requests.jsonl", failed_requests)
    collect_summary = {
        "batch_id": submission["batch_id"],
        "provider": config.provider.name,
        "batch_status": provider_status.state,
        "partial": not provider_status.succeeded,
        "request_count": len(manifest_rows),
        "failed_request_count": len(failed_requests),
        "usage": {
            "response_count": len(normalized_responses),
            "input_tokens": sum(
                response.input_tokens for response in normalized_responses
            ),
            "output_tokens": sum(
                response.output_tokens for response in normalized_responses
            ),
        },
        "result_rows_by_prompt": {name: len(rows) for name, rows in results.items()},
        "csv_fields": CSV_FIELDS,
    }
    if research_audit_summary is not None:
        collect_summary["research_audit"] = research_audit_summary
    write_json(
        batch_dir / "collect_summary.json",
        collect_summary,
    )
    return provider_status.state


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for status checks and collection."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--property", required=True, dest="property_key")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--status-only", action="store_true")
    parser.add_argument(
        "--allow-partial",
        action="store_true",
        help="Collect available output from an expired or cancelled Batch",
    )
    return parser.parse_args()


def main() -> None:
    """Check or collect one run from command-line arguments."""
    args = parse_args()
    status = collect_run(
        args.config,
        args.property_key,
        args.run_id,
        output_root=args.output_root,
        status_only=args.status_only,
        allow_partial=args.allow_partial,
    )
    if args.status_only:
        config = load_experiment_config(args.config)
        batch_dir = (
            config.run_group_dir(args.run_id, args.property_key, args.output_root)
            / "batch"
        )
        status_record = read_json(batch_dir / "status.json")
        prepare = read_json(batch_dir / "prepare.json")
        print(
            format_status_line(
                args.property_key,
                status,
                status_record.get("batch") or {},
                prepared_total=prepare.get("request_count"),
            )
        )
    else:
        print(f"{args.property_key}: {status}")


if __name__ == "__main__":
    main()
