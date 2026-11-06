import csv
import unittest
from pathlib import Path

from llm_molecular_editing.source_identity import (
    format_excluded_source_identifiers,
    load_source_identity_registry,
    source_identity_matches,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
EVALUATION_SET = REPO_ROOT / "data" / "evaluation_sets" / "evaluation_set.csv"
REGISTRY_PATH = (
    REPO_ROOT / "data" / "evaluation_sets" / "evaluation_source_identities.json"
)


class SourceIdentityTest(unittest.TestCase):
    def test_model_deny_list_contains_identifiers_but_no_bibliography(self) -> None:
        registry = load_source_identity_registry(REGISTRY_PATH)
        identity = registry["10.1016/j.ijpharm.2008.09.023"]

        rendered = format_excluded_source_identifiers(identity)

        self.assertIn("- DOI: 10.1016/j.ijpharm.2008.09.023", rendered)
        self.assertIn("- PMID: 18848870", rendered)
        self.assertIn("- Publisher ID: S0378517308006558", rendered)
        self.assertNotIn(identity["title"], rendered)
        self.assertNotIn(identity["first_author"], rendered)
        self.assertNotIn(identity["journal"], rendered)

    def test_registry_covers_every_evaluation_source(self) -> None:
        registry = load_source_identity_registry(REGISTRY_PATH)
        with EVALUATION_SET.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))

        self.assertEqual(len(registry), len({row["source_doi"] for row in rows}))
        expected_ids_by_doi = {
            doi: {
                row["evaluation_id"]
                for row in rows
                if row["source_doi"].casefold() == doi
            }
            for doi in registry
        }
        for doi, identity in registry.items():
            with self.subTest(doi=doi):
                self.assertEqual(
                    set(identity["evaluation_ids"]), expected_ids_by_doi[doi]
                )
        for row in rows:
            with self.subTest(evaluation_id=row["evaluation_id"]):
                identity = registry[row["source_doi"].casefold()]
                self.assertIn(row["evaluation_id"], identity["evaluation_ids"])
                self.assertTrue(identity["title"])
                self.assertTrue(identity["publication_year"])
                self.assertTrue(identity["journal"])
                self.assertTrue(identity["pmid"])
                self.assertTrue(identity["canonical_urls"])

    def test_perm004_sciencedirect_pii_is_registered_and_matched(self) -> None:
        registry = load_source_identity_registry(REGISTRY_PATH)
        identity = registry["10.1016/j.ijpharm.2008.09.023"]
        url = "https://www.sciencedirect.com/science/article/pii/S0378517308006558"

        matches = source_identity_matches(url, identity, location="source_url")

        self.assertIn("S0378517308006558", identity["publisher_ids"])
        self.assertTrue(any(match["matched_by"] == "publisher_id" for match in matches))

    def test_confirmed_sciencedirect_urls_are_registered_and_matched(self) -> None:
        registry = load_source_identity_registry(REGISTRY_PATH)
        cases = (
            (
                "10.1016/s0960-894x(01)00344-4",
                "https://www.sciencedirect.com/science/article/abs/pii/S0960894X01003444",
                "S0960894X01003444",
            ),
            (
                "10.1016/j.bmcl.2011.01.074",
                "https://www.sciencedirect.com/science/article/abs/pii/S0960894X11000977",
                "S0960894X11000977",
            ),
        )
        for doi, url, pii in cases:
            with self.subTest(doi=doi):
                identity = registry[doi]
                matches = source_identity_matches(url, identity, location="source_url")
                self.assertIn(url, identity["canonical_urls"])
                self.assertIn(pii, identity["publisher_ids"])
                self.assertTrue(any(m["matched_by"] == "publisher_id" for m in matches))
                self.assertTrue(
                    any(m["matched_by"] == "canonical_url" for m in matches)
                )

    def test_pubmed_url_and_title_match_the_same_source(self) -> None:
        registry = load_source_identity_registry(REGISTRY_PATH)
        identity = registry["10.1016/j.ijpharm.2008.09.023"]

        pmid_matches = source_identity_matches(
            "http://pubmed.ncbi.nlm.nih.gov/18848870/?utm_source=test",
            identity,
            location="source_url",
        )
        title_matches = source_identity_matches(
            identity["title"], identity, location="source_metadata"
        )
        citation_matches = source_identity_matches(
            identity["bibliographic_citation"],
            identity,
            location="source_metadata",
        )

        self.assertTrue(any(match["matched_by"] == "pmid" for match in pmid_matches))
        self.assertTrue(
            any(match["matched_by"] == "canonical_url" for match in pmid_matches)
        )
        self.assertTrue(any(match["matched_by"] == "title" for match in title_matches))
        self.assertTrue(
            any(
                match["matched_by"] == "bibliographic_citation"
                for match in citation_matches
            )
        )


if __name__ == "__main__":
    unittest.main()
