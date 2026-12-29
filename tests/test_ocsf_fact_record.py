"""The OCSF wire format must agree with the LinkML Fact model. Synthetic records only."""

import copy
import json
import unittest
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "generated" / "ocsf-discovery.schema.json").read_text())
MANIFEST = json.loads((ROOT / "ocsf" / "extension" / "dataparade_discovery.json").read_text())
PIN = yaml.safe_load((ROOT / "ocsf" / "pin.yaml").read_text())
CORE = yaml.safe_load((ROOT / "schema" / "core.yaml").read_text())
VERSION = yaml.safe_load((ROOT / "schema" / "ontology.yaml").read_text())["version"]

FACT_SOURCES = list(CORE["enums"]["FactSource"]["permissible_values"])
SHA = "0" * 40

# OCSF uses snake_case, so these do not follow the camelCase names of the LinkML properties.
WIRE_FIELDS = [
    "record_kind", "ontology_version", "source", "asserted_at", "asserts", "asserted_slot", "asserted_value",
    "eligible_shape", "raw_evidence_ref", "reviewer", "reviewed_at", "brief_sha", "skill_sha", "supersedes",
    "provenance_method", "produced_by_rules", "related_resource_refs",
]


def record(source, **payload):
    base = {
        "class_name": "Architecture Discovery",
        "class_uid": PIN["architecture_discovery_class_uid"],
        "category_name": "Architecture",
        "category_uid": PIN["architecture_category_uid"],
        "activity_id": 1,
        "activity_name": "Create",
        "type_uid": PIN["architecture_discovery_type_uid"],
        "time": 1_800_000_000,
        "metadata": {
            "version": PIN["ocsf_base_version"],
            "uid": "dp:fact/example-0001",
            "extension": {"name": PIN["extension_name"], "version": PIN["extension_version"]},
        },
        "dataparade": {
            "record_kind": "discovery",
            "ontology_version": VERSION,
            "source": source,
            "asserted_at": "2026-01-01T00:00:00Z",
            "asserts": "dp:example/flow/flow_0001",
            "asserted_slot": "purpose",
            "asserted_value": '["analytics"]',
        },
    }
    base["dataparade"].update(payload)
    return base


REVIEW = {"reviewer": "person:example-reviewer", "reviewed_at": "2026-01-02T00:00:00Z"}
INTERVIEW = {**REVIEW, "raw_evidence_ref": "evidence/example-transcript.md", "brief_sha": SHA, "skill_sha": SHA}
VALID_PAYLOAD = {"scan": {}, "cloud": {}, "derived": {}, "agent": REVIEW, "interview": INTERVIEW, "review": REVIEW}


def errors(instance):
    return list(jsonschema.Draft202012Validator(SCHEMA).iter_errors(instance))


class OcsfFactRecordTest(unittest.TestCase):
    def test_schema_is_valid_json_schema(self):
        jsonschema.Draft202012Validator.check_schema(SCHEMA)

    def test_wire_source_enum_matches_linkml_fact_source(self):
        wire = SCHEMA["properties"]["dataparade"]["properties"]["source"]["enum"]
        self.assertEqual(wire, FACT_SOURCES)
        self.assertEqual(MANIFEST["types"]["dataparade_discovery_t"]["attributes"]["source"]["enum"], FACT_SOURCES)

    def test_wire_pins_match_pin_yaml(self):
        props = SCHEMA["properties"]
        self.assertEqual(props["class_uid"]["const"], PIN["architecture_discovery_class_uid"])
        self.assertEqual(props["metadata"]["properties"]["version"]["const"], PIN["ocsf_base_version"])
        ext = props["metadata"]["properties"]["extension"]["properties"]
        self.assertEqual(ext["name"]["const"], PIN["extension_name"])
        self.assertEqual(ext["version"]["const"], PIN["extension_version"])
        self.assertEqual(MANIFEST["version"], PIN["extension_version"])
        self.assertEqual(MANIFEST["ocsf_base_version"], PIN["ocsf_base_version"])

    def test_every_source_has_a_valid_example(self):
        self.assertEqual(sorted(VALID_PAYLOAD), sorted(FACT_SOURCES))
        for source, payload in VALID_PAYLOAD.items():
            with self.subTest(source=source):
                self.assertEqual(errors(record(source, **payload)), [])

    def test_agent_fact_needs_a_person_review(self):
        for missing in ("reviewer", "reviewed_at"):
            with self.subTest(missing=missing):
                payload = {k: v for k, v in REVIEW.items() if k != missing}
                self.assertTrue(errors(record("agent", **payload)))

    def test_interview_fact_still_needs_its_pins(self):
        payload = {k: v for k, v in INTERVIEW.items() if k != "skill_sha"}
        self.assertTrue(errors(record("interview", **payload)))

    def test_unknown_source_is_rejected(self):
        for source in ("ai", "deterministic", "user_panel", "user_interview", "Discovery"):
            with self.subTest(source=source):
                self.assertTrue(errors(record(source)))

    def test_other_ontology_version_is_rejected(self):
        stale = record("scan")
        stale["dataparade"]["ontology_version"] = "0.3.0"
        self.assertTrue(errors(stale))

    def test_wire_field_names_are_snake_case_and_unchanged(self):
        self.assertEqual(list(SCHEMA["properties"]["dataparade"]["properties"]), WIRE_FIELDS)
        self.assertEqual(list(MANIFEST["types"]["dataparade_discovery_t"]["attributes"]), WIRE_FIELDS)

    def test_asserted_slot_value_is_an_ontology_property_name(self):
        payload = {"asserted_slot": "dataCategories", "asserted_value": '["pd:EmailAddress"]'}
        self.assertEqual(errors(record("scan", **payload)), [])

    def test_wire_names_kept_for_consumers(self):
        instance = copy.deepcopy(record("scan"))
        self.assertEqual(SCHEMA["properties"]["class_name"]["const"], "Architecture Discovery")
        self.assertEqual(SCHEMA["properties"]["dataparade"]["properties"]["record_kind"]["const"], "discovery")
        instance["dataparade"]["record_kind"] = "fact"
        self.assertTrue(errors(instance))


if __name__ == "__main__":
    unittest.main()
