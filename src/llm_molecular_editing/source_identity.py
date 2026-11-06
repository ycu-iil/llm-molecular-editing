"""Load and match stable identities for excluded evaluation sources."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit, urlunsplit

_DOI_PREFIX = re.compile(
    r"^(?:doi\s*:\s*|https?://(?:(?:dx\.)?doi\.org)/)",
    flags=re.IGNORECASE,
)
_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def normalize_doi(value: str) -> str:
    """Normalize a DOI for exact, case-insensitive matching."""
    normalized = unquote(value).strip()
    normalized = _DOI_PREFIX.sub("", normalized).strip()
    return normalized.casefold()


def contains_doi(value: str, doi: str) -> bool:
    """Return whether text contains the exact DOI in a common representation."""
    normalized_doi = normalize_doi(doi)
    if not normalized_doi:
        return False
    pattern = re.compile(
        rf"(?<![A-Z0-9]){re.escape(normalized_doi)}"
        r"(?=$|\s|[?#]|[.,;:!?)\]}>\"'](?:\s|$))",
        flags=re.IGNORECASE,
    )
    return bool(pattern.search(unquote(value)))


def normalize_url(value: str) -> str:
    """Normalize a URL for stable canonical-URL comparison."""
    parts = urlsplit(unquote(value).strip())
    host = (parts.hostname or "").casefold()
    if host.startswith("www."):
        host = host[4:]
    path = re.sub(r"/+", "/", parts.path).rstrip("/").casefold()
    return urlunsplit(("https", host, path, "", ""))


def normalize_title(value: str) -> str:
    """Normalize bibliographic titles for conservative exact containment."""
    return _NON_ALNUM.sub(" ", unquote(value).casefold()).strip()


def load_source_identity_registry(path: Path) -> dict[str, dict[str, Any]]:
    """Load a validated source registry keyed by normalized DOI."""
    with path.open(encoding="utf-8") as handle:
        raw = json.load(handle)
    if not isinstance(raw, dict) or raw.get("schema_version") != 1:
        raise ValueError(f"Unsupported source identity registry: {path}")
    sources = raw.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError(f"Source identity registry has no sources: {path}")
    registry: dict[str, dict[str, Any]] = {}
    for index, source in enumerate(sources, start=1):
        if not isinstance(source, dict):
            raise ValueError(f"Invalid source identity at {path}:sources[{index}]")
        doi = normalize_doi(str(source.get("doi") or ""))
        if not doi:
            raise ValueError(f"Source identity has no DOI at {path}:sources[{index}]")
        if doi in registry:
            raise ValueError(f"Duplicate source DOI in registry: {doi}")
        registry[doi] = {**source, "doi": doi}
    return registry


def format_excluded_source_identifiers(identity: dict[str, Any]) -> str:
    """Format meaning-light source identifiers for the model-side deny list."""
    identifiers: list[tuple[str, str]] = []
    doi = normalize_doi(str(identity.get("doi") or ""))
    if doi:
        identifiers.append(("DOI", doi))
    for field, label in (("pmid", "PMID"), ("pmcid", "PMCID")):
        identifier = str(identity.get(field) or "").strip()
        if identifier:
            identifiers.append((label, identifier))
    for identifier in identity.get("publisher_ids", []):
        normalized = str(identifier).strip()
        if normalized:
            identifiers.append(("Publisher ID", normalized))

    unique: list[tuple[str, str]] = []
    seen: set[str] = set()
    for label, identifier in identifiers:
        key = identifier.casefold()
        if key not in seen:
            unique.append((label, identifier))
            seen.add(key)
    if not unique:
        raise ValueError("Source identity has no exclusion identifiers")
    return "\n".join(f"- {label}: {identifier}" for label, identifier in unique)


def source_identity_matches(
    value: str,
    identity: dict[str, Any],
    *,
    location: str,
) -> list[dict[str, str]]:
    """Return exact identifier, URL, and title matches in one search value."""
    matches: list[dict[str, str]] = []
    doi = normalize_doi(str(identity.get("doi") or ""))
    if doi and contains_doi(value, doi):
        matches.append(
            {
                "location": location,
                "matched_by": "doi",
                "identifier": doi,
                "value": value,
            }
        )

    decoded = unquote(value)
    for field in ("pmid", "pmcid"):
        identifier = str(identity.get(field) or "").strip()
        if identifier and re.search(
            rf"(?<![A-Z0-9]){re.escape(identifier)}(?![A-Z0-9])",
            decoded,
            flags=re.IGNORECASE,
        ):
            matches.append(
                {
                    "location": location,
                    "matched_by": field,
                    "identifier": identifier,
                    "value": value,
                }
            )
    for identifier in identity.get("publisher_ids", []):
        identifier = str(identifier).strip()
        if identifier and re.search(
            rf"(?<![A-Z0-9]){re.escape(identifier)}(?![A-Z0-9])",
            decoded,
            flags=re.IGNORECASE,
        ):
            matches.append(
                {
                    "location": location,
                    "matched_by": "publisher_id",
                    "identifier": identifier,
                    "value": value,
                }
            )

    if value.startswith(("http://", "https://")):
        normalized_value = normalize_url(value)
        for canonical_url in identity.get("canonical_urls", []):
            if normalized_value == normalize_url(str(canonical_url)):
                matches.append(
                    {
                        "location": location,
                        "matched_by": "canonical_url",
                        "identifier": str(canonical_url),
                        "value": value,
                    }
                )

    title = normalize_title(str(identity.get("title") or ""))
    normalized_value = normalize_title(value)
    if len(title) >= 20 and title in normalized_value:
        matches.append(
            {
                "location": location,
                "matched_by": "title",
                "identifier": str(identity["title"]),
                "value": value,
            }
        )

    citation = normalize_title(str(identity.get("bibliographic_citation") or ""))
    if len(citation) >= 20 and citation in normalized_value:
        matches.append(
            {
                "location": location,
                "matched_by": "bibliographic_citation",
                "identifier": str(identity["bibliographic_citation"]),
                "value": value,
            }
        )

    first_author = normalize_title(str(identity.get("first_author") or ""))
    journal = normalize_title(str(identity.get("journal") or ""))
    year = str(identity.get("publication_year") or "").strip()
    volume = normalize_title(str(identity.get("volume") or ""))
    pages = normalize_title(str(identity.get("pages_or_article_number") or ""))
    author_and_year = bool(
        first_author
        and year
        and first_author in normalized_value
        and year in normalized_value.split()
    )
    publication_locator = bool(
        (len(journal) >= 5 and journal in normalized_value)
        or (
            volume
            and pages
            and volume in normalized_value.split()
            and pages in normalized_value
        )
    )
    if author_and_year and publication_locator:
        matches.append(
            {
                "location": location,
                "matched_by": "bibliographic_metadata",
                "identifier": str(identity.get("bibliographic_citation") or title),
                "value": value,
            }
        )

    unique: dict[tuple[str, str, str], dict[str, str]] = {}
    for match in matches:
        key = (match["location"], match["matched_by"], match["identifier"])
        unique[key] = match
    return list(unique.values())
