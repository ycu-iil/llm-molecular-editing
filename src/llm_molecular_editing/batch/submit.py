"""Submit a prepared request file to its configured Batch provider."""

from __future__ import annotations

import argparse
from pathlib import Path

from llm_molecular_editing.batch.common import (
    read_json,
    write_json,
)
from llm_molecular_editing.batch.providers import get_provider
from llm_molecular_editing.config import load_experiment_config


def _jsonl_record_count(path: Path) -> int:
    """Count non-empty records without loading a Batch input into memory."""
    with path.open(encoding="utf-8") as handle:
        return sum(1 for line in handle if line.strip())


def submit_run(
    config_path: Path,
    property_key: str,
    run_id: str,
    *,
    output_root: Path | None = None,
    max_requests: int | None = None,
    force: bool = False,
) -> Path:
    """Submit one prepared request file and persist the remote Batch IDs."""
    config = load_experiment_config(config_path)
    run_group = config.run_group_dir(run_id, property_key, output_root)
    batch_dir = run_group / "batch"
    input_path = batch_dir / "input.jsonl"
    prepare_path = batch_dir / "prepare.json"
    submission_path = batch_dir / "submission.json"
    if not input_path.exists() or not prepare_path.exists():
        raise FileNotFoundError(f"Prepare the batch first: {run_group}")
    if submission_path.exists() and not force:
        submission = read_json(submission_path)
        raise FileExistsError(
            f"A Batch was already submitted: {submission.get('batch_id')}"
        )

    prepare = read_json(prepare_path)
    prepared_count = prepare.get("request_count")
    if (
        isinstance(prepared_count, bool)
        or not isinstance(prepared_count, int)
        or prepared_count < 1
    ):
        raise ValueError("prepare.json has an invalid request_count")
    input_count = _jsonl_record_count(input_path)
    if input_count != prepared_count:
        raise ValueError(
            f"Batch input has {input_count} records, but prepare.json records "
            f"{prepared_count}"
        )
    if max_requests is not None:
        if (
            isinstance(max_requests, bool)
            or not isinstance(max_requests, int)
            or max_requests < 1
        ):
            raise ValueError("max_requests must be an integer of at least 1")
        if input_count > max_requests:
            raise ValueError(
                f"Refusing to submit {input_count} requests; "
                f"--max-requests is {max_requests}"
            )
    provider = get_provider(config.provider.name)
    write_json(submission_path, provider.submit(config, input_path, prepare))
    return submission_path


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for Batch submission."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--property", required=True, dest="property_key")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--max-requests", type=int)
    parser.add_argument("--force", action="store_true")
    return parser.parse_args()


def main() -> None:
    """Submit one prepared run from command-line arguments."""
    args = parse_args()
    path = submit_run(
        args.config,
        args.property_key,
        args.run_id,
        output_root=args.output_root,
        max_requests=args.max_requests,
        force=args.force,
    )
    submission = read_json(path)
    print(f"Submitted Batch {submission['batch_id']}")
    print(f"Submission metadata: {path}")


if __name__ == "__main__":
    main()
