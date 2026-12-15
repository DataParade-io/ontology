"""Purpose vocabulary structure, and its agreement with the app purpose mapping."""

import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PURPOSE = yaml.safe_load((ROOT / "taxonomy" / "purpose.yaml").read_text())
VALUES = PURPOSE["enums"]["Purpose"]["permissible_values"]
MAPPING = yaml.safe_load((ROOT / "taxonomy" / "mappings" / "app_processing_purposes.yaml").read_text())
APP = MAPPING["mappings"]


def aliases():
    return {alias: term for term, pv in VALUES.items() for alias in (pv or {}).get("aliases", [])}


class PurposeTaxonomyTest(unittest.TestCase):
    def test_is_a_parents_exist(self):
        for term, pv in VALUES.items():
            parent = (pv or {}).get("is_a")
            if parent:
                with self.subTest(term=term):
                    self.assertIn(parent, VALUES)

    def test_dpv_references_use_the_dpv_prefix(self):
        for term, pv in VALUES.items():
            refs = [pv.get("meaning")] if pv.get("meaning") else []
            refs += pv.get("close_mappings", [])
            for ref in refs:
                with self.subTest(term=term, ref=ref):
                    self.assertRegex(ref, r"^dpv:[A-Z][A-Za-z]+$")

    def test_aliases_are_unique_and_not_terms(self):
        seen = [alias for pv in VALUES.values() for alias in (pv or {}).get("aliases", [])]
        self.assertEqual(len(seen), len(set(seen)))
        self.assertFalse(set(seen) & set(VALUES))

    def test_mapping_covers_every_app_value(self):
        self.assertEqual(len(APP), MAPPING["app_source"]["count"])

    def test_mapping_agrees_with_vocabulary(self):
        alias_of = aliases()
        for app_value, row in APP.items():
            with self.subTest(app_value=app_value):
                kind, purpose = row["kind"], row["purpose"]
                if kind in ("same", "new_term"):
                    self.assertEqual(purpose, app_value)
                    self.assertIn(purpose, VALUES)
                elif kind == "collapse":
                    self.assertEqual(alias_of.get(app_value), purpose)
                elif kind == "open_question":
                    self.assertIsNone(purpose)
                    self.assertNotIn(app_value, VALUES)
                    self.assertNotIn(app_value, alias_of)
                    self.assertTrue(row.get("question"))
                else:
                    self.fail(f"unknown kind {kind}")

    def test_every_alias_is_an_app_collapse(self):
        for alias, term in aliases().items():
            with self.subTest(alias=alias):
                self.assertEqual(APP[alias], {"kind": "collapse", "purpose": term})


if __name__ == "__main__":
    unittest.main()
