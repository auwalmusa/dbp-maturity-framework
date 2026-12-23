"""Regression tests for the published scoring rules and illustrative record."""
import json
import unittest
from pathlib import Path

from maturity_scoring import calculate_maturity_score, firm_capabilities


class PassportTests(unittest.TestCase):
    def test_no_capabilities(self):
        self.assertEqual(calculate_maturity_score({}),
                         (0.0, {"technical": 0, "semantic": 0, "governance": 0}))

    def test_published_example(self):
        self.assertEqual(calculate_maturity_score(firm_capabilities),
                         (2.0, {"technical": 2, "semantic": 2, "governance": 2}))

    def test_levels_and_precedence(self):
        # Add each capability in turn. The highest enabled level wins.
        levels = {
            "technical": ["internal_erp_digitized", "standard_ids_gs1_iso",
                          "use_edc_connectors", "use_dids_vcs"],
            "semantic": ["structured_data", "industry_standard_schemas",
                         "cross_sector_data_models", "automated_ontology_mapping"],
            "governance": ["internal_iam", "bilateral_data_agreements",
                           "policy_based_access", "verifiable_audit_trails"],
        }
        for dimension, keys in levels.items():
            flags = {}
            for level, key in enumerate(keys, 1):
                with self.subTest(dimension=dimension, level=level):
                    flags[key] = True
                    score, values = calculate_maturity_score(flags)
                    expected = dict.fromkeys(levels, 0)
                    expected[dimension] = level
                    self.assertEqual(values, expected)
                    self.assertEqual(score, round(level / 3, 2))

    def test_mixed_levels_and_false_flag(self):
        score, values = calculate_maturity_score({
            "use_dids_vcs": True, "standard_ids_gs1_iso": True,
            "automated_ontology_mapping": False, "structured_data": True,
            "policy_based_access": True,
        })
        self.assertEqual(values, {"technical": 4, "semantic": 1, "governance": 3})
        self.assertEqual(score, 2.67)

    def test_maximum(self):
        score, _ = calculate_maturity_score({
            "use_dids_vcs": True, "automated_ontology_mapping": True,
            "verifiable_audit_trails": True,
        })
        self.assertEqual(score, 4.0)

    def test_example_record(self):
        # Check the documented record structure only, without a network request.
        path = Path(__file__).resolve().parents[1] / "dbp_reference_schema.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(record["@type"], "dbp:DigitalBatteryPassport")
        self.assertIn("dbp", record["@context"])
        self.assertTrue(record["battery_id"])
        health = record["dynamic_data"]["state_of_health"]
        self.assertEqual(health["unit"], "percent")
        self.assertTrue(0 <= health["value"] <= 100)
        self.assertTrue(health["timestamp"])
