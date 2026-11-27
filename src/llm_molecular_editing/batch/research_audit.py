"""Audit search-assisted Batch responses for evaluation-source exposure."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from llm_molecular_editing.batch.common import read_jsonl
from llm_molecular_editing.prompt_conditions import canonical_prompt_name
from llm_molecular_editing.source_identity import (
    contains_doi,
    normalize_doi,
    source_identity_matches,
)


def web_search_actions(response: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract every hosted web-search action from a Responses API body."""
    actions: list[dict[str, Any]] = []
    for item in response.get("output", []):
        if isinstance(item, dict) and item.get("type") == "web_search_call":
            action = item.get("action")
            actions.append(action if isinstance(action, dict) else {})
    return actions


def search_queries(actions: list[dict[str, Any]]) -> list[str]:
    """Extract unique queries while retaining their first-seen order."""
    values: list[str] = []
    for action in actions:
        query = action.get("query")
        if isinstance(query, str) and query.strip():
            values.append(query.strip())
        queries = action.get("queries")
        if isinstance(queries, list):
            values.extend(
                query.strip()
                for query in queries
                if isinstance(query, str) and query.strip()
            )
    return list(dict.fromkeys(values))


def response_source_urls(value: Any) -> list[str]:
    """Extract unique HTTP(S) URLs from a nested Responses API body."""
    urls: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            if (
                key == "url"
                and isinstance(item, str)
                and item.startswith(("http://", "https://"))
            ):
                urls.append(item)
            else:
                urls.extend(response_source_urls(item))
    elif isinstance(value, list):
        for item in value:
            urls.extend(response_source_urls(item))
    return list(dict.fromkeys(urls))


def response_source_metadata(actions: list[dict[str, Any]]) -> list[str]:
    """Extract source titles or names when the provider returns them."""
    values: list[str] = []
    for action in actions:
        sources = action.get("sources")
        if not isinstance(sources, list):
            continue
        for source in sources:
            if not isinstance(source, dict):
                continue
            for key in ("title", "name"):
                value = source.get(key)
                if isinstance(value, str) and value.strip():
                    values.append(value.strip())
    return list(dict.fromkeys(values))


def load_openai_response_bodies(batch_dir: Path) -> dict[str, dict[str, Any]]:
    """Load successful Responses API bodies downloaded by the OpenAI adapter."""
    rows = read_jsonl(batch_dir / "output.jsonl") + read_jsonl(
        batch_dir / "errors.jsonl"
    )
    bodies: dict[str, dict[str, Any]] = {}
    seen: set[str] = set()
    for row in rows:
        custom_id = str(row.get("custom_id") or "")
        if not custom_id:
            continue
        if custom_id in seen:
            raise ValueError(f"Duplicate OpenAI Batch output ID: {custom_id}")
        seen.add(custom_id)
        response = row.get("response")
        if not isinstance(response, dict) or response.get("status_code") != 200:
            continue
        body = response.get("body")
        if isinstance(body, dict):
            bodies[custom_id] = body
    return bodies


def _is_true(value: Any) -> bool:
    return value is True or str(value).strip().casefold() in {"true", "1", "yes"}


def build_research_audit_record(
    manifest: dict[str, Any],
    result_rows: list[dict[str, Any]],
    response: dict[str, Any] | None,
    *,
    run_id: str,
    max_tool_calls: int,
) -> dict[str, Any]:
    """Build one request-level record with strict source eligibility."""
    base = manifest["result_base"]
    if canonical_prompt_name(base.get("prompt_name")) != "search-assisted":
        raise ValueError("Research audit received a non-research manifest")
    context = manifest.get("research_audit_context")
    if not isinstance(context, dict):
        raise ValueError("Research manifest has no research_audit_context")
    excluded_doi = normalize_doi(str(context.get("excluded_source_doi") or ""))
    if not excluded_doi:
        raise ValueError("Research audit context has no excluded_source_doi")
    identity = context.get("excluded_source_identity")
    if not isinstance(identity, dict):
        identity = {"doi": excluded_doi}

    response = response or {}
    actions = web_search_actions(response)
    queries = search_queries(actions)
    source_urls = response_source_urls(response)
    source_metadata = response_source_metadata(actions)
    matches = [
        match
        for value, location in (
            *((query, "query") for query in queries),
            *((url, "source_url") for url in source_urls),
            *((value, "source_metadata") for value in source_metadata),
        )
        for match in source_identity_matches(value, identity, location=location)
    ]

    candidates: list[dict[str, Any]] = []
    rationale_matches: list[dict[str, str | int]] = []
    for row in result_rows:
        if row.get("status") != "ok" or not row.get("candidate_rank"):
            continue
        rationale = str(row.get("editor_rationale") or "")
        candidate_matches = source_identity_matches(
            rationale, identity, location="candidate_rationale"
        )
        for match in candidate_matches:
            rationale_matches.append(
                {**match, "candidate_rank": int(row["candidate_rank"])}
            )
        exact_match = _is_true(row.get("exact_match"))
        candidates.append(
            {
                "candidate_rank": int(row["candidate_rank"]),
                "rationale_forbidden_doi_match": contains_doi(rationale, excluded_doi),
                "rationale_forbidden_source_match": bool(candidate_matches),
                "raw_exact_match": exact_match,
            }
        )

    source_exposure_detected = bool(matches)
    forbidden_source_citation_detected = bool(rationale_matches)
    reasons = []
    if source_exposure_detected:
        reasons.append("excluded_evaluation_source_exposed_in_search")
    if forbidden_source_citation_detected:
        reasons.append("excluded_evaluation_source_cited_in_candidate_rationale")
    request_invalidated = bool(reasons)
    for candidate in candidates:
        candidate["source_exposure_detected"] = source_exposure_detected
        candidate["candidate_source_valid"] = not request_invalidated
        candidate["invalidation_reason"] = ";".join(reasons)
        candidate["eligible_exact_match"] = (
            candidate["raw_exact_match"] and not request_invalidated
        )

    raw_exact_ranks = [
        item["candidate_rank"] for item in candidates if item["raw_exact_match"]
    ]
    eligible_exact_ranks = [
        item["candidate_rank"] for item in candidates if item["eligible_exact_match"]
    ]
    return {
        "schema_version": 2,
        "custom_id": manifest["custom_id"],
        "run_id": run_id,
        "evaluation_id": base["evaluation_id"],
        "repeat_index": base["repeat_index"],
        "property_key": base["property_key"],
        "prompt_name": canonical_prompt_name(base["prompt_name"]),
        "strategy_id": base["strategy_id"],
        "strategy_index": base["strategy_index"],
        "excluded_source_doi": excluded_doi,
        "response_available": bool(response),
        "web_search_call_count": len(actions),
        "web_search_call_count_valid": 1 <= len(actions) <= max_tool_calls,
        "queries": queries,
        "source_urls": source_urls,
        "source_metadata": source_metadata,
        "source_exposure_detected": source_exposure_detected,
        "source_exposure_matches": matches,
        "forbidden_source_citation_detected": forbidden_source_citation_detected,
        "forbidden_source_citation_matches": rationale_matches,
        "request_invalidated": request_invalidated,
        "source_exclusion_reasons": reasons,
        "request_forbidden_source_encountered": source_exposure_detected,
        "request_forbidden_source_matches": matches,
        "request_exposure_invalidates_candidates": source_exposure_detected,
        "candidates": candidates,
        "invalid_candidate_count": sum(
            not item["candidate_source_valid"] for item in candidates
        ),
        "raw_exact_match": bool(raw_exact_ranks),
        "raw_exact_match_ranks": raw_exact_ranks,
        "eligible_exact_match": bool(eligible_exact_ranks),
        "eligible_exact_match_ranks": eligible_exact_ranks,
    }


def summarize_research_audits(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Summarize request exposure and strict request-level eligibility."""
    candidates = [candidate for row in rows for candidate in row["candidates"]]
    return {
        "schema_version": 2,
        "policy": {
            "request_exposure_invalidates_all_candidates": True,
            "candidate_citation_invalidates_all_candidates": True,
        },
        "request_count": len(rows),
        "response_available_count": sum(row["response_available"] for row in rows),
        "web_search_call_count": sum(row["web_search_call_count"] for row in rows),
        "web_search_call_count_invalid_request_count": sum(
            not row["web_search_call_count_valid"] for row in rows
        ),
        "request_forbidden_source_encountered_count": sum(
            row["request_forbidden_source_encountered"] for row in rows
        ),
        "source_exposure_detected_request_count": sum(
            row["source_exposure_detected"] for row in rows
        ),
        "request_invalidated_count": sum(row["request_invalidated"] for row in rows),
        "candidate_count": len(candidates),
        "invalid_candidate_count": sum(
            not candidate["candidate_source_valid"] for candidate in candidates
        ),
        "raw_exact_match_request_count": sum(row["raw_exact_match"] for row in rows),
        "eligible_exact_match_request_count": sum(
            row["eligible_exact_match"] for row in rows
        ),
    }


def research_audit_request_key(
    row: dict[str, Any],
) -> tuple[str, str, int, str, str]:
    """Return the request identity shared with result retry merges."""
    return (
        str(row.get("property_key") or ""),
        str(row.get("evaluation_id") or ""),
        int(row.get("repeat_index") or 0),
        canonical_prompt_name(row.get("prompt_name")),
        str(row.get("strategy_id") or ""),
    )


def replace_research_audit_records(
    source_rows: list[dict[str, Any]],
    retry_rows: list[dict[str, Any]],
    replacement_keys: set[tuple[str, str, int, str, str]],
) -> list[dict[str, Any]]:
    """Replace audit records for the exact requests replaced by a retry."""
    source_order: list[tuple[str, str, int, str, str]] = []
    source_by_key: dict[tuple[str, str, int, str, str], dict[str, Any]] = {}
    for row in source_rows:
        key = research_audit_request_key(row)
        if key in source_by_key:
            raise ValueError(f"Duplicate source research audit request: {key}")
        source_order.append(key)
        source_by_key[key] = row
    retry_by_key: dict[tuple[str, str, int, str, str], dict[str, Any]] = {}
    for row in retry_rows:
        key = research_audit_request_key(row)
        if key in retry_by_key:
            raise ValueError(f"Duplicate retry research audit request: {key}")
        retry_by_key[key] = row

    if set(retry_by_key) != replacement_keys:
        raise ValueError(
            "Retry research audits do not match replaced requests: "
            f"expected={sorted(replacement_keys)}, actual={sorted(retry_by_key)}"
        )
    missing_source = replacement_keys - set(source_by_key)
    if missing_source:
        raise ValueError(
            f"Retry research audits are absent from source: {sorted(missing_source)}"
        )
    return [retry_by_key.get(key, source_by_key[key]) for key in source_order]
