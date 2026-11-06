import json
import unittest

from llm_molecular_editing.batch.collect import (
    _error_result,
    _parse_successful_response,
    format_status_line,
)
from llm_molecular_editing.batch.providers.base import NormalizedResponse
from llm_molecular_editing.batch.providers.google import GoogleAdapter

REMOVED_EMPTY_FIELDS = {
    "elapsed_sec",
    "svg_path",
    "svg_path_repeat_order",
    "svg_path_prompt_order",
    "svg_path_repeat_group",
    "svg_path_prompt_group",
    "svg_path_strategy_group",
}


class CollectTest(unittest.TestCase):
    def test_gemini_thought_parts_do_not_corrupt_candidate_json(self):
        answer = json.dumps({"candidates": [{"smiles": "CCO"}]})
        response = GoogleAdapter.normalize_output_row(
            {
                "key": "req-1",
                "response": {
                    "candidates": [
                        {
                            "content": {
                                "parts": [
                                    {
                                        "text": "Reasoning about the edit",
                                        "thought": True,
                                    },
                                    {"text": answer},
                                ]
                            }
                        }
                    ],
                    "usageMetadata": {
                        "promptTokenCount": 10,
                        "candidatesTokenCount": 20,
                        "thoughtsTokenCount": 30,
                    },
                },
            }
        )
        self.assertEqual(response.output_text, answer)
        self.assertEqual(response.output_tokens, 50)
        rows = _parse_successful_response(
            {"reference_child_canonical_smiles": "CCO"}, response, 10
        )
        self.assertEqual(rows[0]["status"], "ok")
        self.assertTrue(rows[0]["exact_match"])

    def test_status_line_reports_openai_request_progress(self) -> None:
        line = format_status_line(
            "PERM",
            "in_progress",
            {
                "request_counts": {
                    "total": 1740,
                    "completed": 1357,
                    "failed": 2,
                }
            },
            prepared_total=1740,
        )

        self.assertEqual(
            line,
            "PERM: in_progress (1,359/1,740 finished; 1,357 completed, "
            "2 failed, 381 remaining)",
        )

    def test_status_line_uses_prepared_total_while_batch_is_validating(self) -> None:
        line = format_status_line(
            "STAB",
            "validating",
            {
                "request_counts": {
                    "total": 0,
                    "completed": 0,
                    "failed": 0,
                }
            },
            prepared_total=1530,
        )

        self.assertEqual(
            line,
            "STAB: validating (0/1,530 finished; 0 completed, 0 failed, "
            "1,530 remaining)",
        )

    def test_status_line_supports_anthropic_request_counts(self) -> None:
        line = format_status_line(
            "EGFR",
            "in_progress",
            {
                "request_counts": {
                    "processing": 3,
                    "succeeded": 7,
                    "errored": 1,
                    "canceled": 0,
                    "expired": 0,
                }
            },
        )

        self.assertEqual(
            line,
            "EGFR: in_progress (8/11 finished; 7 completed, 1 failed, 3 remaining)",
        )

    def test_status_line_falls_back_when_counts_are_unavailable(self) -> None:
        self.assertEqual(
            format_status_line("TK", "JOB_STATE_RUNNING", {}),
            "TK: JOB_STATE_RUNNING",
        )

    def test_error_result_omits_unused_empty_fields(self) -> None:
        row = _error_result({"evaluation_id": "TEST-001"}, "failed")
        self.assertEqual(row["status"], "error_batch_request")
        self.assertEqual(row["error"], "failed")
        self.assertTrue(REMOVED_EMPTY_FIELDS.isdisjoint(row))

    def test_parse_successful_response_marks_exact_match(self) -> None:
        base = {
            "evaluation_id": "TEST-001",
            "reference_child_canonical_smiles": "CCO",
        }
        response = NormalizedResponse(
            custom_id="test",
            output_text=json.dumps(
                {
                    "candidates": [
                        {
                            "smiles": "C(C)O",
                            "edit_summary": "test",
                            "rationale": "test",
                        }
                    ]
                }
            ),
            input_tokens=10,
            output_tokens=20,
        )
        rows = _parse_successful_response(base, response, max_candidates=10)
        self.assertEqual(rows[0]["status"], "ok")
        self.assertIs(rows[0]["exact_match"], True)
        self.assertEqual(rows[0]["input_tokens"], 10)
        self.assertEqual(rows[0]["output_tokens"], 20)
        self.assertTrue(REMOVED_EMPTY_FIELDS.isdisjoint(rows[0]))


if __name__ == "__main__":
    unittest.main()
