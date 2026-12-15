"""How a Fact is known (ProvenanceMethod), on the LinkML model and the OCSF wire. Synthetic records only."""

import shutil
import subprocess
import unittest
from pathlib import Path

import yaml

from test_ocsf_fact_record import MANIFEST, REVIEW, SCHEMA, errors, record

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"
LINKML = shutil.which("linkml")
CORE = yaml.safe_load((ROOT / "schema" / "core.yaml").read_text())
PROVENANCE = yaml.safe_load((ROOT / "schema" / "provenance.yaml").read_text())
VOCAB = CORE
SEPARATION = "Source says who or what produced the Fact; method says how sure we are of each step that supports it."

METHODS = ["read_from_code", "inferred", "ambiguous", "name_matched", "confirmed_by_person"]
INVALID_REASONS = {
    "Fact-method-confirmed-without-person.yaml": "'reviewer' is a required property",
    "Fact-method-unknown-value.yaml": "'guessed' is not one of",
}


class ProvenanceMethodModelTest(unittest.TestCase):
    def test_vocabulary(self):
        self.assertEqual(list(VOCAB["enums"]["ProvenanceMethod"]["permissible_values"]), METHODS)

    def test_method_is_defined_next_to_source(self):
        self.assertEqual(list(CORE["enums"])[:2], ["FactSource", "ProvenanceMethod"])
        self.assertIn("derived", CORE["enums"]["FactSource"]["permissible_values"])
        self.assertFalse(set(CORE["enums"]["FactSource"]["permissible_values"]) & set(METHODS))

    def test_one_sentence_separates_source_and_method(self):
        for where in (
            CORE["enums"]["FactSource"]["description"],
            CORE["enums"]["ProvenanceMethod"]["description"],
            CORE["slots"]["provenance_method"]["description"],
            (ROOT / "schema" / "README.md").read_text(),
        ):
            self.assertIn(SEPARATION, " ".join(where.split()))

    def test_vocabulary_is_reusable_beyond_fact(self):
        slot = CORE["slots"]["provenance_method"]
        self.assertEqual(slot["range"], "ProvenanceMethod")
        self.assertNotIn("attributes", CORE["classes"]["Fact"])
        for value, pv in VOCAB["enums"]["ProvenanceMethod"]["permissible_values"].items():
            with self.subTest(value=value):
                self.assertNotIn("Fact", pv["description"])

    def test_fact_carries_method_rule_and_confirmer(self):
        fact = CORE["classes"]["Fact"]
        for slot in ("provenance_method", "produced_by_rules", "reviewer", "reviewed_at"):
            with self.subTest(slot=slot):
                self.assertIn(slot, fact["slots"])
        self.assertFalse(CORE["slots"]["provenance_method"].get("required", False))
        self.assertNotIn("provenance_method", fact["slot_usage"])

    def test_rule_slot_is_the_scan_fact_slot(self):
        self.assertNotIn("produced_by_rules", CORE["slots"])
        self.assertEqual(PROVENANCE["slots"]["produced_by_rules"]["range"], "Rule")
        self.assertIn("produced_by_rules", PROVENANCE["classes"]["ScanFact"]["slots"])

    def test_confirmed_by_person_names_the_person(self):
        rules = [
            r for r in CORE["classes"]["Fact"]["rules"]
            if r["preconditions"]["slot_conditions"].get("provenance_method", {}).get("equals_string") == "confirmed_by_person"
        ]
        self.assertEqual(len(rules), 1)
        required = {k for k, v in rules[0]["postconditions"]["slot_conditions"].items() if v.get("required")}
        self.assertEqual(required, {"reviewer", "reviewed_at"})

    def test_every_method_has_a_valid_example(self):
        seen = {yaml.safe_load(p.read_text())["provenance_method"] for p in (DATA / "valid").glob("Fact-method-*.yaml")}
        self.assertEqual(seen, set(METHODS))


class ProvenanceMethodWireTest(unittest.TestCase):
    def test_wire_enum_matches_vocabulary(self):
        self.assertEqual(SCHEMA["properties"]["dataparade"]["properties"]["provenance_method"]["enum"], METHODS)
        self.assertEqual(MANIFEST["types"]["dataparade_discovery_t"]["attributes"]["provenance_method"]["enum"], METHODS)

    def test_method_and_rules_on_the_wire(self):
        self.assertEqual(errors(record("scan", provenance_method="read_from_code", produced_by_rules=["dp:rule/example"])), [])
        self.assertEqual(errors(record("review", provenance_method="confirmed_by_person", **REVIEW)), [])

    def test_confirmed_by_person_needs_reviewer_on_the_wire(self):
        for missing in ("reviewer", "reviewed_at"):
            with self.subTest(missing=missing):
                payload = {k: v for k, v in REVIEW.items() if k != missing}
                self.assertTrue(errors(record("scan", provenance_method="confirmed_by_person", **payload)))

    def test_unknown_method_is_rejected_on_the_wire(self):
        self.assertTrue(errors(record("scan", provenance_method="guessed")))


@unittest.skipUnless(shutil.which("gen-shacl") and shutil.which("gen-owl"), "linkml generators not installed")
class ProvenanceMethodRdfCommentTest(unittest.TestCase):
    def test_sentence_reaches_rdfs_comment_and_shacl_description(self):
        for command, predicate in (
            (["gen-owl", "--metadata-profile", "rdfs"], "rdfs:comment"),
            (["gen-shacl"], "sh:description"),
        ):
            with self.subTest(generator=command[0]):
                result = subprocess.run([*command, "schema/ontology.yaml"], capture_output=True, text=True, cwd=ROOT)
                self.assertEqual(result.returncode, 0, result.stderr[-500:])
                lines = [line for line in result.stdout.splitlines() if SEPARATION in line]
                self.assertTrue(lines)
                self.assertTrue(all(predicate in line for line in lines))


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class ProvenanceMethodInvalidReasonTest(unittest.TestCase):
    def test_invalid_examples_fail_for_their_reason(self):
        for name, reason in INVALID_REASONS.items():
            with self.subTest(example=name):
                result = subprocess.run(
                    [LINKML, "validate", "-s", "schema/ontology.yaml", "-C", "Fact", str(DATA / "invalid" / name)],
                    capture_output=True,
                    text=True,
                    cwd=ROOT,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(reason, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
