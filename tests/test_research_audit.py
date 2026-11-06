import unittest

from llm_molecular_editing.batch.research_audit import (
    build_research_audit_record,
    contains_doi,
    normalize_doi,
    replace_research_audit_records,
    summarize_research_audits,
)


def _manifest() -> dict:
    return {
        "custom_id": "req-000001",
        "result_base": {
            "evaluation_id": "TEST-001",
            "repeat_index": 1,
            "property_key": "EGFR",
            "prompt_name": "research-guided",
            "strategy_id": "",
            "strategy_index": 1,
        },
        "research_audit_context": {
            "excluded_source_doi": "https://doi.org/10.1021/AbC.123",
            "excluded_source_identity": {
                "doi": "10.1021/abc.123",
                "evaluation_ids": ["TEST-001"],
                "title": "A representative excluded medicinal chemistry paper",
                "pmid": "18848870",
                "pmcid": "PMC1234567",
                "publisher_ids": ["S0378517308006558"],
                "canonical_urls": ["https://pubmed.ncbi.nlm.nih.gov/18848870/"],
            },
        },
    }


def _candidate(rank: int, rationale: str, exact_match: bool) -> dict:
    return {
        "status": "ok",
        "candidate_rank": rank,
        "editor_rationale": rationale,
        "exact_match": exact_match,
    }


class ResearchAuditTest(unittest.TestCase):
    def test_retry_replaces_only_matching_request_audit(self) -> None:
        first = {
            **_manifest()["result_base"],
            "custom_id": "req-1",
            "candidates": [],
        }
        second = {
            **first,
            "custom_id": "req-2",
            "evaluation_id": "TEST-002",
        }
        retried = {**second, "candidates": [{"candidate_rank": 1}]}
        replacement_key = (
            "EGFR",
            "TEST-002",
            1,
            "research-guided",
            "",
        )
        merged = replace_research_audit_records(
            [first, second], [retried], {replacement_key}
        )
        self.assertIs(merged[0], first)
        self.assertIs(merged[1], retried)

    def test_doi_matching_accepts_common_forms_but_not_longer_dois(self) -> None:
        doi = "10.1021/abc.123"
        self.assertEqual(normalize_doi("DOI: 10.1021/AbC.123"), doi)
        for value in (
            "doi:10.1021/ABC.123",
            "https://doi.org/10.1021/abc.123",
            "https://pubs.acs.org/doi/10.1021/abc.123",
            "Evidence: 10.1021/abc.123.",
        ):
            with self.subTest(value=value):
                self.assertTrue(contains_doi(value, doi))
        self.assertFalse(contains_doi("doi:10.1021/abc.1234", doi))

    def test_search_exposure_invalidates_every_candidate(self) -> None:
        response = {
            "output": [
                {
                    "type": "web_search_call",
                    "action": {
                        "query": "doi:10.1021/abc.123",
                        "sources": [
                            {"url": "https://doi.org/10.1021/abc.123"},
                            {"url": "https://example.org/allowed"},
                        ],
                    },
                }
            ]
        }
        audit = build_research_audit_record(
            _manifest(),
            [
                _candidate(1, "Supported by doi:10.1021/abc.123", True),
                _candidate(2, "Supported by doi:10.1000/other", True),
            ],
            response,
            run_id="run00",
            max_tool_calls=3,
        )
        self.assertTrue(audit["request_forbidden_source_encountered"])
        self.assertTrue(audit["request_exposure_invalidates_candidates"])
        self.assertEqual(audit["invalid_candidate_count"], 2)
        self.assertFalse(audit["candidates"][0]["candidate_source_valid"])
        self.assertFalse(audit["candidates"][1]["candidate_source_valid"])
        self.assertEqual(audit["raw_exact_match_ranks"], [1, 2])
        self.assertEqual(audit["eligible_exact_match_ranks"], [])
        self.assertFalse(audit["eligible_exact_match"])

    def test_request_exposure_alone_invalidates_candidate(self) -> None:
        response = {
            "output": [
                {
                    "type": "web_search_call",
                    "action": {
                        "queries": ["10.1021/abc.123", "general SAR"],
                    },
                }
            ]
        }
        audit = build_research_audit_record(
            _manifest(),
            [_candidate(1, "Supported by doi:10.1000/other", False)],
            response,
            run_id="run00",
            max_tool_calls=3,
        )
        self.assertTrue(audit["request_forbidden_source_encountered"])
        self.assertEqual(audit["invalid_candidate_count"], 1)
        self.assertFalse(audit["candidates"][0]["candidate_source_valid"])

    def test_elsevier_pii_url_matches_excluded_source_identity(self) -> None:
        response = {
            "output": [
                {
                    "type": "web_search_call",
                    "action": {
                        "query": "general flavonoid permeability",
                        "sources": [
                            {
                                "url": (
                                    "https://www.sciencedirect.com/science/"
                                    "article/pii/S0378517308006558"
                                )
                            }
                        ],
                    },
                }
            ]
        }
        audit = build_research_audit_record(
            _manifest(),
            [_candidate(1, "Supported by another paper", True)],
            response,
            run_id="run00",
            max_tool_calls=3,
        )
        self.assertTrue(audit["source_exposure_detected"])
        self.assertEqual(
            audit["source_exposure_matches"][0]["matched_by"],
            "publisher_id",
        )
        self.assertTrue(audit["request_invalidated"])
        self.assertFalse(audit["candidates"][0]["candidate_source_valid"])
        self.assertFalse(audit["eligible_exact_match"])

    def test_summary_separates_exposure_from_candidate_invalidation(self) -> None:
        exposed = build_research_audit_record(
            _manifest(),
            [_candidate(1, "doi:10.1021/abc.123", True)],
            {
                "output": [
                    {
                        "type": "web_search_call",
                        "action": {"query": "10.1021/abc.123"},
                    }
                ]
            },
            run_id="run00",
            max_tool_calls=3,
        )
        summary = summarize_research_audits([exposed])
        self.assertEqual(summary["request_forbidden_source_encountered_count"], 1)
        self.assertEqual(summary["invalid_candidate_count"], 1)
        self.assertEqual(summary["raw_exact_match_request_count"], 1)
        self.assertEqual(summary["eligible_exact_match_request_count"], 0)


if __name__ == "__main__":
    unittest.main()
