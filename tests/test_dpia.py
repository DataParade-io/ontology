"""DPIA vocabularies, the PersonalDataProcessing mixin and DPIA slot statuses. Synthetic records only."""

import re
import shutil
import subprocess
import unittest
from pathlib import Path

import yaml
from linkml_runtime.utils.schemaview import SchemaView

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"
TAXONOMY = ROOT / "taxonomy"
LINKML = shutil.which("linkml")
DPIA = yaml.safe_load((ROOT / "schema" / "dpia.yaml").read_text())


def values(file, enum):
    return yaml.safe_load((TAXONOMY / file).read_text())["enums"][enum]["permissible_values"]


VOCABULARIES = {
    "lawful_basis.yaml": "LawfulBasis",
    "special_category_condition.yaml": "SpecialCategoryCondition",
    "data_subject_category.yaml": "DataSubjectCategory",
    "retention_duration.yaml": "RetentionDuration",
    "transfer_mechanism.yaml": "TransferMechanism",
    "recipient_role.yaml": "RecipientRole",
    "necessity_assessment.yaml": "NecessityAssessment",
    "measure_type.yaml": "MeasureType",
    "slot_status.yaml": "SlotStatus",
}

# The DataParade app's options (docs/technical-docs/node-entities/DATA_FLOW_PROPERTY_MODEL.md in
# DataParade-io/dataparade). Each is a value or an alias of one; "other" is left out on purpose.
APP_VALUES = {
    "LawfulBasis": [
        "consent", "legitimate_interest", "contractual_necessity", "legal_obligation", "vital_interest", "public_interest",
    ],
    "DataSubjectCategory": [
        "customers", "employees", "minors", "patients", "website_visitors", "job_applicants", "business_contacts",
        "students", "citizens",
    ],
    "TransferMechanism": [
        "standard_contractual_clauses", "binding_corporate_rules", "explicit_consent", "derogation", "code_of_conduct",
        "certification", "none",
    ],
}

# Ontology slots that hold each DPIA slot's value, and the class they are on.
DPIA_SLOT_TARGETS = {
    "purpose": ("SendsDataTo", ["purpose"]),
    "data_categories": ("SendsDataTo", ["data_categories"]),
    "data_subject_categories": ("SendsDataTo", ["data_subject_categories"]),
    "lawful_basis": ("SendsDataTo", ["lawful_basis"]),
    "special_category_condition": ("SendsDataTo", ["special_category_condition"]),
    "retention": ("SendsDataTo", ["retention_duration", "retention_period", "retention_trigger", "retention_policy"]),
    "transfer": ("SendsDataTo", ["third_country", "transfer_mechanism"]),
    "recipients": ("Dpia", ["recipients"]),
    "necessity": ("Dpia", ["necessity_assessment", "necessity_justification"]),
    "risks": ("Dpia", ["risks"]),
    "mitigations": ("Dpia", ["mitigations"]),
}

INVALID_REASONS = {
    "DpiaSlot-unknown-no-question.yaml": "'interview_question' is a required property",
    "DpiaSlot-answered-with-question.yaml": "'unknown' was expected in /slot_status",
    "DpiaSlot-answered-without-facts.yaml": "'asserted_by' is a required property",
    "DpiaSlot-known-status.yaml": "'known' is not one of",
    "DpiaSlot-slot-name.yaml": "'legal_basis' is not one of",
    "Dpia-without-assesses.yaml": "'assesses' is a required property",
    "Mitigation-without-description.yaml": "'description' is a required property",
    "Recipient-without-recipient.yaml": "'recipient' is a required property",
    "PersonalDataProcessing-fixed-period-without-period.yaml": "'retention_period' is a required property",
    "PersonalDataProcessing-until-event-without-trigger.yaml": "'retention_trigger' is a required property",
    "PersonalDataProcessing-mechanism-without-country.yaml": "'third_country' is a required property",
    "PersonalDataProcessing-retention-period-text.yaml": "'90 days' does not match",
    "PersonalDataProcessing-third-country-name.yaml": "'United States' does not match",
    "PersonalDataProcessing-lawful-basis-app-value.yaml": "'contractual_necessity' is not one of",
    "PersonalDataProcessing-data-subject-app-value.yaml": "'customers' is not one of",
}

DPV_REF = re.compile(r"^(dpv:[A-Z][A-Za-z]+|eu-gdpr:A\d+(-\d+)?(-[a-z])?)$")


class DpiaVocabularyTest(unittest.TestCase):
    def test_references_use_dpv_or_dpv_gdpr(self):
        for file, enum in VOCABULARIES.items():
            for term, pv in values(file, enum).items():
                pv = pv or {}
                refs = [pv["meaning"]] if pv.get("meaning") else []
                for key in ("close_mappings", "broad_mappings", "related_mappings", "exact_mappings"):
                    refs += pv.get(key, [])
                for ref in refs:
                    with self.subTest(enum=enum, term=term, ref=ref):
                        self.assertRegex(ref, DPV_REF)

    def test_lawful_basis_is_gdpr_article_6(self):
        meanings = [pv["meaning"] for pv in values("lawful_basis.yaml", "LawfulBasis").values()]
        self.assertEqual(meanings, [f"eu-gdpr:A6-1-{p}" for p in "abcdef"])

    def test_special_category_condition_is_gdpr_article_9(self):
        meanings = [pv["meaning"] for pv in values("special_category_condition.yaml", "SpecialCategoryCondition").values()]
        self.assertEqual(meanings, [f"eu-gdpr:A9-2-{p}" for p in "abcdefghij"])

    def test_app_values_are_values_or_aliases(self):
        files = {enum: file for file, enum in VOCABULARIES.items()}
        for enum, app_values in APP_VALUES.items():
            terms = values(files[enum], enum)
            known = set(terms) | {alias for pv in terms.values() for alias in (pv or {}).get("aliases", [])}
            for app_value in app_values:
                with self.subTest(enum=enum, app_value=app_value):
                    self.assertIn(app_value, known)

    def test_aliases_are_unique_and_not_terms(self):
        for file, enum in VOCABULARIES.items():
            terms = values(file, enum)
            seen = [alias for pv in terms.values() for alias in (pv or {}).get("aliases", [])]
            with self.subTest(enum=enum):
                self.assertEqual(len(seen), len(set(seen)))
                self.assertFalse(set(seen) & set(terms))

    def test_is_a_parents_exist(self):
        for file, enum in VOCABULARIES.items():
            terms = values(file, enum)
            for term, pv in terms.items():
                parent = (pv or {}).get("is_a")
                if parent:
                    with self.subTest(enum=enum, term=term):
                        self.assertIn(parent, terms)

    def test_slot_status_matches_the_kb_brief(self):
        self.assertEqual(list(values("slot_status.yaml", "SlotStatus")), ["unknown", "answered", "not_applicable"])

    def test_vocabularies_have_no_unknown_value(self):
        for file, enum in VOCABULARIES.items():
            if enum == "SlotStatus":
                continue
            with self.subTest(enum=enum):
                self.assertFalse({"unknown", "unspecified", "other"} & set(values(file, enum)))


class DpiaSchemaTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = SchemaView(str(ROOT / "schema" / "ontology.yaml"))

    def test_flows_take_the_processing_mixin(self):
        self.assertIn("PersonalDataProcessing", self.view.get_class("SendsDataTo").mixins)
        flow_slots = set(self.view.class_slots("SendsDataTo"))
        self.assertTrue(set(DPIA["classes"]["PersonalDataProcessing"]["slots"]) <= flow_slots)

    def test_every_dpia_slot_names_slots_that_exist(self):
        names = DPIA["enums"]["DpiaSlotName"]["permissible_values"]
        self.assertEqual(set(names), set(DPIA_SLOT_TARGETS))
        for name, (cls, slots) in DPIA_SLOT_TARGETS.items():
            induced = set(self.view.class_slots(cls))
            for slot in slots:
                with self.subTest(dpia_slot=name, slot=slot):
                    self.assertIn(slot, induced)
                    self.assertIn(slot, names[name]["description"])

    def test_interview_question_is_the_linddun_slot(self):
        self.assertNotIn("interview_question", DPIA.get("slots", {}))
        self.assertEqual(self.view.get_slot("interview_question").from_schema, "https://w3id.org/dataparade/ontology/threat")
        self.assertIn("interview_question", self.view.class_slots("DpiaSlot"))

    def test_dpia_slot_rules(self):
        rules = DPIA["classes"]["DpiaSlot"]["rules"]
        by_pre = {}
        for rule in rules:
            ((slot, condition),) = rule["preconditions"]["slot_conditions"].items()
            by_pre[(slot, condition.get("equals_string", condition.get("value_presence")))] = rule["postconditions"]["slot_conditions"]
        self.assertTrue(by_pre[("slot_status", "unknown")]["interview_question"]["required"])
        self.assertEqual(by_pre[("interview_question", "PRESENT")]["slot_status"]["equals_string"], "unknown")
        self.assertTrue(by_pre[("slot_status", "answered")]["asserted_by"]["required"])

    def test_risks_and_mitigations_cite_stride_and_linddun_threat_records(self):
        self.assertEqual(self.view.get_slot("risks").range, "uriorcurie")
        self.assertEqual(self.view.get_slot("mitigates").range, "uriorcurie")
        threat_ids = {}
        for path in list((DATA / "valid").glob("Threat-*.yaml")) + list((DATA / "valid").glob("LinddunThreat-*.yaml")):
            threat_ids[yaml.safe_load(path.read_text())["id"]] = path.name.split("-")[0]
        cited = []
        for path in list((DATA / "valid").glob("Dpia-*.yaml")) + list((DATA / "valid").glob("Mitigation-*.yaml")):
            record = yaml.safe_load(path.read_text())
            cited += record.get("risks", []) + record.get("mitigates", [])
            for mitigation in record.get("mitigations", []):
                cited += mitigation.get("mitigates", [])
        for threat in cited:
            self.assertIn(threat, threat_ids, f"{threat} is not the id of a threat record example")
        self.assertEqual({threat_ids[t] for t in cited}, {"Threat", "LinddunThreat"})

    def test_unknown_examples_ask_and_answered_examples_cite(self):
        records = []
        for path in (DATA / "valid").glob("Dpia*-*.yaml"):
            record = yaml.safe_load(path.read_text())
            records += record.get("dpia_slots", [record] if "slot_status" in record else [])
        statuses = {r["slot_status"] for r in records}
        self.assertEqual(statuses, {"unknown", "answered", "not_applicable"})
        for record in records:
            with self.subTest(record=record):
                self.assertEqual("interview_question" in record, record["slot_status"] == "unknown")
                if record["slot_status"] == "answered":
                    self.assertTrue(record["asserted_by"])


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class DpiaInvalidReasonTest(unittest.TestCase):
    def test_invalid_examples_fail_for_their_reason(self):
        for name, reason in INVALID_REASONS.items():
            path = DATA / "invalid" / name
            with self.subTest(example=name):
                result = subprocess.run(
                    [LINKML, "validate", "-s", "schema/ontology.yaml", "-C", name.split("-", 1)[0], str(path)],
                    capture_output=True,
                    text=True,
                    cwd=ROOT,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(reason, result.stdout + result.stderr)

    def test_every_dpia_invalid_example_has_a_reason(self):
        prefixes = ("Dpia", "Mitigation-", "Recipient-", "PersonalDataProcessing-")
        files = {p.name for p in (DATA / "invalid").glob("*.yaml") if p.name.startswith(prefixes)}
        self.assertEqual(files, set(INVALID_REASONS))


if __name__ == "__main__":
    unittest.main()
