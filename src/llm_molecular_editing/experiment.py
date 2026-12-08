"""Prepare, run, and assemble experiments without historical result dependencies."""

from __future__ import annotations

import argparse
import hashlib
from dataclasses import replace
from pathlib import Path

import pandas as pd

from llm_molecular_editing.batch.collect import collect_run
from llm_molecular_editing.batch.common import (
    canonicalize_smiles_for_match,
    is_exact_match,
    read_json,
    read_jsonl,
    write_json,
    write_jsonl,
)
from llm_molecular_editing.batch.prepare import (
    MAX_BATCH_FILE_BYTES,
    MAX_BATCH_REQUESTS,
    build_requests,
)
from llm_molecular_editing.batch.providers import get_provider
from llm_molecular_editing.batch.selection import load_task_selection
from llm_molecular_editing.batch.submit import submit_run
from llm_molecular_editing.batch.tasks import fingerprint_tasks
from llm_molecular_editing.config import load_experiment_config
from llm_molecular_editing.prompt_conditions import (
    PROMPT_DIR_NAMES,
    canonical_prompt_name,
)

ROOT = Path(__file__).resolve().parents[2]
MODELS = (
    "gpt52",
    "gpt54",
    "gpt55",
    "gpt56",
    "gpt6",
    "gpt6sol",
    "gpt61sol",
    "gpt62sol",
    "claude",
    "gemini",
    "posthoc",
)
SPECIFIC = {"EGFR": 88, "TK": 178, "STAB": 153, "PERM": 174}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def configurations(model):
    names = (
        ["posthoc"] if model == "posthoc" else [model + "_specific", model + "_general"]
    )
    if model == "gpt56":
        names += ["gpt56_research_specific", "gpt56_research_general"]
    return [ROOT / "configs/experiments" / (name + ".yaml") for name in names]


def sharing_key(component, task):
    """Keep independent slots; share only matching parent inputs within a component."""
    base = task["result_base"]
    prompt = task["rendered_prompt"]
    if base["prompt_name"] == "variety-oriented":
        # Only this bookkeeping phrase may differ across equivalent parent tasks.
        prompt = prompt.replace(
            f"All-strategies evaluation for {base['evaluation_id']};",
            "All-strategies evaluation for SHARED_PARENT;",
        )
    return component, base["prompt_name"], int(base["strategy_index"]), prompt


def source_key(base):
    return (
        base["evaluation_id"],
        canonical_prompt_name(base["prompt_name"]),
        int(base["strategy_index"]),
    )


def location(model, run_id, output_root=None):
    root = Path(output_root).resolve() if output_root else ROOT / "runs"
    return root / model, root / model / "plans" / (run_id + ".json")


def prepare(model, run_id, output_root=None):
    root, plan_path = location(model, run_id, output_root)
    if plan_path.exists():
        raise FileExistsError(f"Already prepared: {plan_path}")
    seen, jobs, targets = {}, [], []
    for config_path in configurations(model):
        config = replace(load_experiment_config(config_path), output_root=root)
        component = config.experiment_id
        for prop in config.properties:
            group = config.run_group_dir(run_id, prop)
            batch = group / "batch"
            if batch.exists():
                raise FileExistsError(f"Refusing to overwrite existing inputs: {batch}")
            selection = None
            if model == "posthoc":
                selection = load_task_selection(
                    ROOT
                    / "configs/selections"
                    / f"posthoc_variety_oriented_{prop.lower()}.yaml"
                )
            requests, tasks, metadata = build_requests(
                config, prop, selection=selection
            )
            del requests  # Rebuild retained requests after assigning their local IDs.
            retained, native = [], []
            for task in tasks:
                key = sharing_key(component, task)
                if key not in seen:
                    task["custom_id"] = f"req-{len(retained) + 1:06d}"
                    seen[key] = (str(group.relative_to(root)), task["custom_id"])
                    retained.append(task)
                    native.append(
                        get_provider(config.provider.name).build_request(config, task)
                    )
                source_group, custom_id = seen[key]
                targets.append(
                    {
                        "source_group": source_group,
                        "custom_id": custom_id,
                        "source_key": None,
                        "component": component,
                        "target": task["result_base"],
                    }
                )
                if model == "posthoc" and prop == "EGFR":
                    alias = {**task["result_base"], "property_key": "TK"}
                    targets.append({**targets[-1], "target": alias})
            if not retained:
                continue
            if len(native) > MAX_BATCH_REQUESTS:
                raise ValueError(f"Too many requests in {group}")
            write_jsonl(batch / "input.jsonl", native)
            write_jsonl(batch / "manifest.jsonl", retained)
            if (batch / "input.jsonl").stat().st_size > MAX_BATCH_FILE_BYTES:
                raise ValueError(f"Batch exceeds byte limit: {group}")
            files = {
                "experiment_config": config.source_path,
                "evaluation_set": config.evaluation_set,
                "prompt_config": config.prompt_config,
                "strategy_library": config.properties[prop].strategy_library,
            }
            if config.research_source_registry:
                files["research_source_registry"] = config.research_source_registry
            provenance = {k: str(v.relative_to(ROOT)) for k, v in files.items()}
            provenance.update({k + "_sha256": sha256(v) for k, v in files.items()})
            write_json(
                batch / "prepare.json",
                {
                    **metadata,
                    **provenance,
                    "schema_version": 1,
                    "experiment_id": component,
                    "run_id": run_id,
                    "provider": config.provider.name,
                    "model": config.model,
                    "provider_parameters": config.provider.parameters,
                    "repeats": 1,
                    "max_candidates": config.max_candidates,
                    "prompt_names": list(config.prompt_conditions),
                    "request_count": len(native),
                    "task_fingerprint": fingerprint_tasks(retained),
                    "input_bytes": (batch / "input.jsonl").stat().st_size,
                },
            )
            jobs.append(
                {
                    "config": str(config_path.relative_to(ROOT)),
                    "property": prop,
                    "group": str(group.relative_to(root)),
                    "requests": len(native),
                    "input_sha256": sha256(batch / "input.jsonl"),
                    "manifest_sha256": sha256(batch / "manifest.jsonl"),
                    "prepare_sha256": sha256(batch / "prepare.json"),
                }
            )
    # Resolve source metadata once, including sharing between EGFR and TK batches.
    sources = {}
    for job in jobs:
        for task in read_jsonl(root / job["group"] / "batch/manifest.jsonl"):
            sources[job["group"], task["custom_id"]] = list(
                source_key(task["result_base"])
            )
    for target in targets:
        target["source_key"] = sources[target["source_group"], target["custom_id"]]
    plan = {
        "schema_version": 1,
        "model": model,
        "run_id": run_id,
        "jobs": jobs,
        "targets": targets,
        "api_requests": sum(job["requests"] for job in jobs),
        "scoring_requests": len(targets),
    }
    write_json(plan_path, plan)
    return plan


def verify_plan(root, plan):
    """Reject changed provider inputs, manifests, or prepared source files."""
    for job in plan["jobs"]:
        batch = root / job["group"] / "batch"
        for name in ["input", "manifest", "prepare"]:
            suffix = ".json" if name == "prepare" else ".jsonl"
            if sha256(batch / (name + suffix)) != job[name + "_sha256"]:
                raise ValueError(f"Prepared {name} changed: {batch}")
        prepared = read_json(batch / "prepare.json")
        for key in [
            "experiment_config",
            "evaluation_set",
            "prompt_config",
            "strategy_library",
            "research_source_registry",
        ]:
            if (
                key in prepared
                and sha256(ROOT / prepared[key]) != prepared[key + "_sha256"]
            ):
                raise ValueError(f"Input changed since preparation: {prepared[key]}")


def export_results(root, plan, destination):
    """Expand shared responses to evaluation cases and rescore every reference child."""
    verify_plan(root, plan)
    indexed = {}
    for job in plan["jobs"]:
        group = root / job["group"]
        prepared = read_json(group / "batch/prepare.json")
        for prompt in prepared["prompt_names"]:
            path = group / PROMPT_DIR_NAMES[prompt] / "results.jsonl"
            if not path.exists():
                raise FileNotFoundError(f"Collect all batches before exporting: {path}")
            for row in read_jsonl(path):
                key = job["group"], source_key(row)
                indexed.setdefault(key, []).append(row)
    rows = []
    for target in plan["targets"]:
        evaluation_id, prompt, index = target["source_key"]
        key = (
            target["source_group"],
            (evaluation_id, canonical_prompt_name(prompt), int(index)),
        )
        if key not in indexed:
            raise ValueError(f"Collected request missing: {key}")
        base = {
            **target["target"],
            "prompt_name": canonical_prompt_name(target["target"]["prompt_name"]),
        }
        reference = canonicalize_smiles_for_match(base["reference_child_smiles"])
        for original in indexed[key]:
            row = {
                **original,
                **base,
                "run_id": plan["run_id"],
                "component": target["component"],
                "source_group": target["source_group"],
                "source_custom_id": target["custom_id"],
            }
            row.pop("reference_child_canonical_smiles", None)
            row["exact_match"] = row["status"] == "ok" and is_exact_match(
                str(row.get("candidate_smiles") or ""), reference
            )
            if base["prompt_name"] == "search-assisted":
                valid = original.get("candidate_source_valid")
                row["raw_exact_match"] = row["exact_match"]
                row["eligible_exact_match"] = row["exact_match"] and valid is True
                row["exact_match"] = row["eligible_exact_match"]
            if plan["model"] != "posthoc":
                row["strategy_total"] = SPECIFIC[base["property_key"]] + 21
                if target["component"].endswith("general"):
                    row["strategy_index"] = (
                        int(base["strategy_index"]) + SPECIFIC[base["property_key"]]
                    )
            rows.append(row)
    destination.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(destination, index=False)
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action", choices=["prepare", "verify", "submit", "status", "collect", "export"]
    )
    parser.add_argument("--model", choices=MODELS, required=True)
    parser.add_argument("--run-id", choices=["run00", "run01", "run02"], required=True)
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--destination", type=Path)
    args = parser.parse_args()
    root, plan_path = location(args.model, args.run_id, args.output_root)
    if args.action == "prepare":
        plan = prepare(args.model, args.run_id, args.output_root)
        print(
            f"Prepared {plan['api_requests']} API requests for "
            f"{plan['scoring_requests']} scoring requests: {plan_path}"
        )
        return
    plan = read_json(plan_path)
    verify_plan(root, plan)
    if args.action == "verify":
        print(f"Verified {len(plan['jobs'])} batches: {plan_path}")
    elif args.action == "export":
        destination = args.destination or root / "results" / (args.run_id + ".csv.gz")
        print(
            f"Exported {export_results(root, plan, destination)} "
            f"candidate rows to {destination}"
        )
    else:
        # Verify every job before sending or collecting any batch.
        for job in plan["jobs"]:
            config = ROOT / job["config"]
            prop = job["property"]
            if args.action == "submit":
                if (root / job["group"] / "batch/submission.json").exists():
                    print(f"Already submitted: {job['group']}")
                    continue
                submit_run(
                    config,
                    prop,
                    args.run_id,
                    output_root=root,
                    max_requests=job["requests"],
                )
            else:
                state = collect_run(
                    config,
                    prop,
                    args.run_id,
                    output_root=root,
                    status_only=args.action == "status",
                )
                print(f"{job['group']}: {state}")


if __name__ == "__main__":
    main()
