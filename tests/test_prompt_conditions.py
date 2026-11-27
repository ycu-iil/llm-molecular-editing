import json
import tempfile
import unittest
from pathlib import Path

import yaml

from llm_molecular_editing.batch.selection import load_task_selection
from llm_molecular_editing.config import (
    load_experiment_config,
    openai_request_parameters,
)
from llm_molecular_editing.experiment import ROOT
from llm_molecular_editing.prompt_conditions import (
    canonical_prompt_name,
    canonical_prompt_names,
)
from llm_molecular_editing.prompting import load_editor_prompt_templates


class PromptConditionTest(unittest.TestCase):
    def test_legacy_names_normalize_to_paper_conditions(self):
        aliases = {
            "objective-guided": "property-informed",
            "research-guided": "search-assisted",
            "strategy-guided": "variety-oriented",
            "general-plus-property-specific-strategy-guided": "variety-oriented",
            "posthoc_strategy_guided": "posthoc_variety_oriented",
            "without_strategy": "property-informed",
            "with_strategy": "variety-oriented",
        }
        for old, new in aliases.items():
            with self.subTest(old=old):
                self.assertEqual(canonical_prompt_name(old), new)
                self.assertEqual(canonical_prompt_name(new), new)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            canonical_prompt_names(["strategy-guided", "variety-oriented"])
        with self.assertRaisesRegex(ValueError, "Unknown"):
            canonical_prompt_names(["unknown"])

    def test_legacy_configuration_selection_and_templates_are_readable(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "pyproject.toml").touch()
            config = yaml.safe_load(
                (ROOT / "configs/experiments/gpt56_specific.yaml").read_text()
            )
            config["experiment"]["prompt_conditions"] = [
                "unguided",
                "objective-guided",
                "strategy-guided",
            ]
            path = root / "legacy.yaml"
            path.write_text(yaml.safe_dump(config))
            self.assertEqual(
                load_experiment_config(path).prompt_conditions,
                ("unguided", "property-informed", "variety-oriented"),
            )
            selection = {
                "schema_version": 1,
                "property": "STAB",
                "prompt_conditions": ["strategy-guided"],
                "assignments": [
                    {"evaluation_id": "STAB-019", "strategy_ids": ["MOL_EDIT_006"]}
                ],
                "expected_request_count": 1,
            }
            path.write_text(yaml.safe_dump(selection))
            self.assertEqual(
                load_task_selection(path).prompt_conditions, ("variety-oriented",)
            )
            current = json.loads(
                (ROOT / "configs/prompts/editor_prompt.json").read_text()
            )
            old = {
                "property-informed": "objective-guided",
                "search-assisted": "research-guided",
                "variety-oriented": "strategy-guided",
            }
            path = root / "templates.json"
            path.write_text(json.dumps({old.get(k, k): v for k, v in current.items()}))
            templates = load_editor_prompt_templates(path)
            self.assertEqual(set(templates), set(current))
            for name, template in templates.items():
                self.assertEqual(template.instructions, current[name]["instructions"])
                self.assertEqual(template.input, current[name]["input"])

    def test_legacy_search_name_keeps_web_search_enabled(self):
        config = load_experiment_config(
            ROOT / "configs/experiments/gpt56_research_specific.yaml"
        )
        current = openai_request_parameters(
            config.provider.parameters, "search-assisted"
        )
        legacy = openai_request_parameters(
            config.provider.parameters, "research-guided"
        )
        self.assertEqual(current, legacy)
        self.assertIn("tools", legacy)
