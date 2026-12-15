"""The shared control vocabulary and its framework references (DATAP-1065). Synthetic records only."""

import re
import shutil
import subprocess
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"
LINKML = shutil.which("linkml")


def load(path):
    return yaml.safe_load((ROOT / path).read_text())


CONTROL = load("schema/control.yaml")
THREAT = load("schema/threat.yaml")
ONTOLOGY = load("schema/ontology.yaml")
KINDS = load("taxonomy/control_kind.yaml")["enums"]["ControlKind"]["permissible_values"]
FAMILIES = load("taxonomy/control_family.yaml")["enums"]["ControlFamily"]["permissible_values"]
STATUSES = load("taxonomy/control_implementation_status.yaml")["enums"]["ControlImplementationStatus"][
    "permissible_values"
]
FRAMEWORK_ENUMS = load("taxonomy/control_framework.yaml")["enums"]
FRAMEWORKS = FRAMEWORK_ENUMS["ControlFramework"]["permissible_values"]
SOC2_SERIES = FRAMEWORK_ENUMS["Soc2CriteriaSeries"]["permissible_values"]
WA_QUESTIONS = FRAMEWORK_ENUMS["WellArchitectedSecurityQuestion"]["permissible_values"]
MAPPINGS = load("taxonomy/mappings/control_kind_frameworks.yaml")

INVALID_REASONS = {
    "Control-unknown-no-question.yaml": "'interview_question' is a required property",
    "Control-question-implemented.yaml": "'unknown' was expected in /implementation_status",
    "Control-no-status.yaml": "'implementation_status' is a required property",
    "Control-unknown-kind.yaml": "'firewall' is not one of",
    "Control-status-mitigated.yaml": "'mitigated' is not one of",
    "Control-soc2-bad-criterion.yaml": "'CC10.1' does not match",
    "Control-well-architected-bad-question.yaml": "'REL09' does not match",
    "Control-mapping-text-not-id.yaml": "'Use of cryptography' does not match",
    "Control-unknown-framework.yaml": "'pci_dss' is not one of",
    "Threat-mitigated-by-inline.yaml": "is not of type 'string' in /mitigated_by/0",
    "Control-nist-privacy-csf-style-id.yaml": "'PR.DS-01' does not match",
    "Control-nist-privacy-category-only.yaml": "'CT.DM' does not match",
}

NIST_PF = "nist_privacy_framework_1_1"
# Control kinds with no fitting NIST Privacy Framework 1.1 subcategory. Left empty rather
# than forced (decision of 2026-12-14); change this set only with a reviewed mapping.
# dependency_scanning and input_validation stay unmapped (decided by the lead on the owner's delegation; the owner can reverse it).
NIST_PF_UNMAPPED = {
    "key_management",
    "monitoring_and_alerting",
    "code_review",
    "dependency_scanning",
    "input_validation",
}
# Crosswalk entries decided by the lead on the owner's delegation on 2026-12-14; the owner can reverse them.
NIST_PF_APPROVED = {
    "data_inventory_and_mapping": ["ID.IM-P1"],
    "privacy_policy": ["GV.PO-P1"],
    "data_classification": ["ID.IM-P6"],
}
# Privacy Framework 1.0 categories and subcategories that 1.1 withdrew or moved
# (NIST's 1.0 to 1.1 Core mapping). The crosswalk must use the 1.1 ids instead.
NIST_PF_1_0_CATEGORIES = {"ID.DE", "PR.AC", "PR.MA", "PR.PT"}
NIST_PF_1_0_IDS = {
    "ID.RA-P2", "GV.PO-P3", "GV.PO-P4", "GV.RM-P3", "GV.AT-P3", "GV.AT-P4",
    "PR.PO-P1", "PR.PO-P2", "PR.PO-P3", "PR.PO-P4", "PR.PO-P6", "PR.PO-P8", "PR.PO-P9", "PR.PO-P10",
    "PR.DS-P4", "PR.DS-P5", "PR.DS-P6", "PR.DS-P7",
}


def criterion_patterns():
    """The criterion pattern of each framework, from the FrameworkMapping rules."""
    patterns = {}
    for rule in CONTROL["classes"]["FrameworkMapping"]["rules"]:
        framework = rule["preconditions"]["slot_conditions"]["framework"]["equals_string"]
        patterns[framework] = rule["postconditions"]["slot_conditions"]["criterion"]["pattern"]
    return patterns


class ControlVocabularyTest(unittest.TestCase):
    def test_module_is_imported(self):
        self.assertIn("control", ONTOLOGY["imports"])
        self.assertIn("control", THREAT["imports"])

    def test_statuses_include_unknown(self):
        self.assertEqual(
            set(STATUSES),
            {"unknown", "implemented", "partially_implemented", "planned", "not_implemented", "not_applicable"},
        )

    def test_every_framework_has_a_criterion_rule(self):
        self.assertEqual(set(criterion_patterns()), set(FRAMEWORKS))

    def test_soc2_series_cover_every_category(self):
        expected = {f"CC{n}" for n in range(1, 10)} | {"A1", "C1", "PI1"} | {f"P{n}" for n in range(1, 9)}
        self.assertEqual(set(SOC2_SERIES), expected)

    def test_well_architected_questions(self):
        self.assertEqual(set(WA_QUESTIONS), {f"SEC{n:02d}" for n in range(1, 12)})

    def test_reference_titles_are_short_paraphrases(self):
        # Ids and short titles only: the frameworks' criteria text is not reproduced.
        for name, pv in {**SOC2_SERIES, **WA_QUESTIONS}.items():
            with self.subTest(id=name):
                self.assertLessEqual(len(pv["title"].split()), 6)
                self.assertNotIn("description", pv)

    def test_reference_ids_match_their_framework_pattern(self):
        patterns = criterion_patterns()
        for name in SOC2_SERIES:
            self.assertRegex(name, patterns["soc2_tsc_2017"])
        for name in WA_QUESTIONS:
            self.assertRegex(name, patterns["aws_well_architected_security"])


class ControlKindMappingTest(unittest.TestCase):
    def test_every_kind_is_mapped(self):
        self.assertEqual(set(MAPPINGS["kinds"]), set(KINDS))

    def test_families_are_vocabulary_values_and_all_used(self):
        used = {entry["family"] for entry in MAPPINGS["kinds"].values()}
        self.assertLessEqual(used, set(FAMILIES))
        self.assertEqual(used, set(FAMILIES), "every family should have at least one control kind")

    def test_framework_keys_are_vocabulary_values(self):
        for kind, entry in MAPPINGS["kinds"].items():
            with self.subTest(kind=kind):
                self.assertLessEqual(set(entry) - {"family"}, set(FRAMEWORKS))
                self.assertIn("soc2_tsc_2017", entry)
                self.assertIn("aws_well_architected_security", entry)
                self.assertIsInstance(entry[NIST_PF], list)

    def test_criteria_match_patterns_and_reference_lists(self):
        patterns = criterion_patterns()
        for kind, entry in MAPPINGS["kinds"].items():
            for framework, criteria in entry.items():
                if framework == "family":
                    continue
                for criterion in criteria:
                    with self.subTest(kind=kind, criterion=criterion):
                        self.assertRegex(criterion, patterns[framework])
                        if framework == "soc2_tsc_2017":
                            self.assertIn(criterion.split(".")[0], SOC2_SERIES)
                        if framework == "aws_well_architected_security":
                            self.assertIn(criterion.split("-")[0], WA_QUESTIONS)

    def test_every_kind_has_a_soc2_reference(self):
        for kind, entry in MAPPINGS["kinds"].items():
            with self.subTest(kind=kind):
                self.assertTrue(entry["soc2_tsc_2017"])

    def test_nist_privacy_crosswalk_is_left_empty_where_nothing_fits(self):
        unmapped = {kind for kind, entry in MAPPINGS["kinds"].items() if not entry[NIST_PF]}
        self.assertEqual(unmapped, NIST_PF_UNMAPPED)

    def test_nist_privacy_crosswalk_has_the_approved_entries(self):
        for kind, criteria in NIST_PF_APPROVED.items():
            with self.subTest(kind=kind):
                self.assertIn(kind, KINDS)
                self.assertEqual(MAPPINGS["kinds"][kind][NIST_PF], criteria)

    def test_nist_privacy_crosswalk_uses_current_ids(self):
        for kind, entry in MAPPINGS["kinds"].items():
            for criterion in entry[NIST_PF]:
                with self.subTest(kind=kind, criterion=criterion):
                    self.assertNotIn(criterion, NIST_PF_1_0_IDS)
                    self.assertNotIn(criterion.split("-")[0], NIST_PF_1_0_CATEGORIES)

    def test_nist_privacy_crosswalk_has_no_ranking_fields(self):
        # Vocabulary and crosswalk only: no severity, weight or rank on a kind.
        for kind, entry in MAPPINGS["kinds"].items():
            with self.subTest(kind=kind):
                self.assertEqual(set(entry) - set(FRAMEWORKS), {"family"})

    def test_pattern_rejects_lookalikes(self):
        patterns = criterion_patterns()
        for framework, bad in {
            "soc2_tsc_2017": ["CC10", "P9.1", "A2.1", "cc6.1"],
            "aws_well_architected_security": ["SEC12", "SEC1", "REL09", "SEC08-BP2"],
            "iso_27001_2022_annex_a": ["A.9.1", "8.24", "A.8.240"],
            "nist_csf_2_0": ["PR.DS-1", "XX.DS-01", "pr.ds-01"],
            NIST_PF: ["PR.DS-01", "PR.DS-P", "PR.DS-P0", "CT.DM", "DE.CM-P1", "ID.IM-P1a", "id.im-p1"],
        }.items():
            for value in bad:
                with self.subTest(framework=framework, value=value):
                    self.assertIsNone(re.match(patterns[framework], value))


class ControlReferencesTest(unittest.TestCase):
    def test_threat_records_point_at_controls(self):
        self.assertIn("mitigated_by", THREAT["classes"]["ThreatRecord"]["slots"])
        self.assertEqual(CONTROL["slots"]["mitigated_by"]["range"], "Control")

    def test_policies_and_goals_have_a_mixin(self):
        mixin = CONTROL["classes"]["ControlReferencing"]
        self.assertTrue(mixin["mixin"])
        self.assertEqual(mixin["slots"], ["controls"])
        self.assertEqual(CONTROL["slots"]["controls"]["range"], "Control")
        self.assertTrue(CONTROL["slots"]["controls"]["multivalued"])

    def test_control_reuses_existing_slots(self):
        slots = CONTROL["classes"]["Control"]["slots"]
        for reused in ("id", "name", "description", "interview_question", "control_evidence"):
            self.assertIn(reused, slots)
            self.assertNotIn(reused, CONTROL["slots"])
        self.assertIn("Evidenced", CONTROL["classes"]["Control"]["mixins"])

    def test_unknown_needs_a_question_and_only_unknown_has_one(self):
        rules = CONTROL["classes"]["Control"]["rules"]
        pre = [rule["preconditions"]["slot_conditions"] for rule in rules]
        self.assertIn({"implementation_status": {"equals_string": "unknown"}}, pre)
        self.assertIn({"interview_question": {"value_presence": "PRESENT"}}, pre)


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class ControlSchemaViewTest(unittest.TestCase):
    def test_both_threat_records_get_mitigated_by(self):
        from linkml_runtime import SchemaView

        view = SchemaView(str(ROOT / "schema" / "ontology.yaml"))
        for name in ("Threat", "LinddunThreat"):
            with self.subTest(record=name):
                self.assertIn("mitigated_by", [s.name for s in view.class_induced_slots(name)])
        induced = {s.name: s for s in view.class_induced_slots("Control")}
        self.assertTrue(induced["id"].identifier)
        self.assertTrue(induced["name"].required)
        self.assertIn("asserted_by", induced)


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class InvalidControlExamplesTest(unittest.TestCase):
    def test_each_invalid_example_fails_for_its_reason(self):
        for name, reason in INVALID_REASONS.items():
            path = DATA / "invalid" / name
            target_class = name.split("-", 1)[0]
            with self.subTest(example=name):
                result = subprocess.run(
                    [LINKML, "validate", "-s", str(ROOT / "schema" / "ontology.yaml"), "-C", target_class, str(path)],
                    capture_output=True,
                    text=True,
                    cwd=ROOT,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(reason, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
