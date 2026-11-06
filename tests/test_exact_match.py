import unittest

from llm_molecular_editing.batch.common import is_exact_match


class ExactMatchTest(unittest.TestCase):
    def test_exact_match_uses_canonical_isomeric_smiles(self) -> None:
        self.assertTrue(is_exact_match("C(C)O", "CCO"))
        self.assertFalse(is_exact_match("CCN", "CCO"))
        self.assertFalse(is_exact_match("not-smiles", "CCO"))


if __name__ == "__main__":
    unittest.main()
