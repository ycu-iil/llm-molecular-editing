"""Prepare provider-native Batch requests for an editor evaluation."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from llm_molecular_editing.batch.common import (
    write_json,
    write_jsonl,
)
from llm_molecular_editing.batch.providers import get_provider
from llm_molecular_editing.batch.selection import TaskSelection, load_task_selection
from llm_molecular_editing.batch.tasks import build_tasks
from llm_molecular_editing.config import ExperimentConfig, load_experiment_config
from llm_molecular_editing.prompt_conditions import canonical_prompt_names

MAX_BATCH_REQUESTS = 50_000
MAX_BATCH_FILE_BYTES = 200 * 1024 * 1024


def _sha256(path: Path) -> str:
    """Hash an input artifact so a run can be reproduced and audited."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _portable_path(path: Path, repository_root: Path) -> str:
    """Prefer repository-relative paths in metadata intended for publication."""
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(repository_root.resolve()))
    except ValueError:
        return str(resolved)


def build_requests(
    config: ExperimentConfig,
    property_key: str,
    prompt_names: tuple[str, ...] | None = None,
    selection: TaskSelection | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """Convert provider-independent tasks into provider-native requests."""
    tasks, metadata = build_tasks(
        config,
        property_key,
        prompt_names=prompt_names,
        evaluation_ids=selection.evaluation_ids if selection else None,
        strategy_ids=(
            selection.strategy_ids
            if selection and selection.strategy_ids_by_evaluation is None
            else None
        ),
        strategy_ids_by_evaluation=(
            selection.strategy_ids_by_evaluation if selection else None
        ),
    )
    provider = get_provider(config.provider.name)
    requests: list[dict[str, Any]] = []
    manifest: list[dict[str, Any]] = []
    for task in tasks:
        requests.append(provider.build_request(config, task))
        manifest.append(
            {
                **task,
                "result_base": {**task["result_base"], "model": config.model},
            }
        )
    return requests, manifest, metadata


def prepare_run(
    config_path: Path,
    property_key: str,
    run_id: str,
    *,
    output_root: Path | None = None,
    prompt_names: tuple[str, ...] | None = None,
    selection_path: Path | None = None,
    overwrite: bool = False,
) -> Path:
    """Write one property's Batch input, manifest, and provenance metadata."""
    config = load_experiment_config(config_path)
    selection = load_task_selection(selection_path) if selection_path else None
    if selection and selection.property_key != property_key:
        raise ValueError(
            f"Selection property {selection.property_key!r} does not match "
            f"requested property {property_key!r}"
        )
    if selection and prompt_names is not None:
        raise ValueError("Do not combine --selection with --prompt-names")
    effective_prompts = canonical_prompt_names(
        selection.prompt_conditions
        if selection
        else (prompt_names or config.prompt_conditions)
    )
    run_group = config.run_group_dir(run_id, property_key, output_root)
    batch_dir = run_group / "batch"
    paths = {
        "input": batch_dir / "input.jsonl",
        "manifest": batch_dir / "manifest.jsonl",
        "prepare": batch_dir / "prepare.json",
    }
    existing = [path for path in paths.values() if path.exists()]
    if existing and not overwrite:
        raise FileExistsError(f"Preparation files already exist: {existing}")

    requests, manifest, metadata = build_requests(
        config,
        property_key,
        prompt_names=effective_prompts,
        selection=selection,
    )
    if selection and len(requests) != selection.expected_request_count:
        raise ValueError(
            "Task selection expected "
            f"{selection.expected_request_count} requests, built {len(requests)}"
        )
    if len(requests) > MAX_BATCH_REQUESTS:
        raise ValueError(
            f"Batch contains {len(requests)} requests; maximum is {MAX_BATCH_REQUESTS}"
        )
    write_jsonl(paths["input"], requests)
    write_jsonl(paths["manifest"], manifest)
    input_bytes = paths["input"].stat().st_size
    if input_bytes > MAX_BATCH_FILE_BYTES:
        raise ValueError(
            f"Batch input is {input_bytes} bytes; maximum is {MAX_BATCH_FILE_BYTES}"
        )
    selection_metadata: dict[str, Any] = {}
    if selection:
        selection_metadata = {
            "task_selection_config": _portable_path(
                selection.source_path, config.repository_root
            ),
            "task_selection_config_sha256": _sha256(selection.source_path),
            "task_selection": selection.configured_values(),
        }
    research_source_metadata: dict[str, Any] = {}
    if config.research_source_registry is not None:
        research_source_metadata = {
            "research_source_registry": _portable_path(
                config.research_source_registry, config.repository_root
            ),
            "research_source_registry_sha256": _sha256(config.research_source_registry),
        }
    write_json(
        paths["prepare"],
        {
            "schema_version": 1,
            "experiment_id": config.experiment_id,
            "run_id": run_id,
            "run_group_dir": _portable_path(run_group, config.repository_root),
            "experiment_config": _portable_path(
                config.source_path, config.repository_root
            ),
            "experiment_config_sha256": _sha256(config.source_path),
            "evaluation_set": _portable_path(
                config.evaluation_set, config.repository_root
            ),
            "evaluation_set_sha256": _sha256(config.evaluation_set),
            "prompt_config": _portable_path(
                config.prompt_config, config.repository_root
            ),
            "prompt_config_sha256": _sha256(config.prompt_config),
            "strategy_library": _portable_path(
                config.properties[property_key].strategy_library,
                config.repository_root,
            ),
            "strategy_library_sha256": _sha256(
                config.properties[property_key].strategy_library
            ),
            "provider": config.provider.name,
            "model": config.model,
            "provider_parameters": config.provider.parameters,
            "repeats": config.repeats,
            "max_candidates": config.max_candidates,
            "prompt_names": list(effective_prompts),
            "request_count": len(requests),
            "input_bytes": input_bytes,
            **selection_metadata,
            **research_source_metadata,
            **metadata,
        },
    )
    return run_group


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for Batch preparation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--property", required=True, dest="property_key")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--prompt-names")
    parser.add_argument("--selection", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args()


def main() -> None:
    """Prepare one run from command-line arguments."""
    args = parse_args()
    prompt_names = None
    if args.prompt_names:
        prompt_names = tuple(
            name.strip() for name in args.prompt_names.split(",") if name.strip()
        )
    run_group = prepare_run(
        args.config,
        args.property_key,
        args.run_id,
        output_root=args.output_root,
        prompt_names=prompt_names,
        selection_path=args.selection,
        overwrite=args.overwrite,
    )
    prepare = json.loads((run_group / "batch" / "prepare.json").read_text())
    print(f"Prepared {prepare['request_count']} requests in {run_group}")


if __name__ == "__main__":
    main()
