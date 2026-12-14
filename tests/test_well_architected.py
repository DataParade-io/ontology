"""Well-Architected goal terms and starter slot templates (DATAP-1063). Synthetic records only."""

import re
import shutil
import subprocess
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"
LINKML = shutil.which("linkml")
PILLAR = yaml.safe_load((ROOT / "taxonomy" / "well_architected_pillar.yaml").read_text())
PILLARS = PILLAR["enums"]["WellArchitectedPillar"]["permissible_values"]
STATUS = yaml.safe_load((ROOT / "taxonomy" / "pillar_assessment_status.yaml").read_text())
CATALOG_PATH = ROOT / "catalog" / "well_architected_slot_templates.yaml"
CATALOG = yaml.safe_load(CATALOG_PATH.read_text())
PRACTICES = {p["id"]: p for p in CATALOG["practices"]}
TEMPLATES = CATALOG["slot_templates"]

PILLAR_CODES = {
    "ops": "operational_excellence",
    "sec": "security",
    "rel": "reliability",
    "perf": "performance_efficiency",
    "cost": "cost_optimization",
    "sus": "sustainability",
}
AWS_PREFIX = {
    "operational_excellence": "OPS",
    "security": "SEC",
    "reliability": "REL",
    "performance_efficiency": "PERF",
    "cost_optimization": "COST",
    "sustainability": "SUS",
}
AZURE_PREFIX = {
    "operational_excellence": "OE",
    "security": "SE",
    "reliability": "RE",
    "performance_efficiency": "PE",
    "cost_optimization": "CO",
}

INVALID_REASONS = {
    "PillarAssessment-question-on-met.yaml": "'unknown' was expected in /assessment_status",
    "PillarAssessment-met-without-evidence.yaml": "'was_derived_from' is a required property",
    "PillarAssessment-agent-gap-unreviewed.yaml": "is a required property",
    "PillarAssessment-unknown-pillar.yaml": "'availability' is not one of",
    "PillarAssessment-no-source.yaml": "'source' is a required property",
    "PillarAssessment-known-status.yaml": "'known' is not one of",
    "PillarSlotTemplate-enum-without-value-enum.yaml": "'value_enum' is a required property",
    "PillarSlotTemplate-slot-name-not-snake-case.yaml": "does not match",
    "PillarSlotTemplate-no-question.yaml": "'interview_question' is a required property",
    "PillarSlotTemplate-no-pillar.yaml": "'pillar' is a required property",
    "WellArchitectedPractice-unknown-framework.yaml": "'oracle' is not one of",
}


GOAL_MODULES = ("/interview_goal", "/well_architected")


def shared_slot_names():
    """Slots of the ontology that a goal slot may reuse: all but the goal modules' own."""
    from linkml_runtime.utils.schemaview import SchemaView

    view = SchemaView(str(ROOT / "schema" / "ontology.yaml"))
    return {name for name, slot in view.all_slots().items() if not (slot.from_schema or "").endswith(GOAL_MODULES)}


def slot_name_problem(template, shared):
    """Why a PillarSlotTemplate's slot_name breaks the naming rule, or None."""
    name = template["slot_name"]
    if name.startswith("wa_"):
        code = name.split("_")[1]
        if PILLAR_CODES.get(code) != template["pillar"]:
            return f"{name}: wa_{code}_ is not the prefix of pillar {template['pillar']}"
        return None
    if name not in shared:
        return f"{name}: a new slot needs the wa_<pillar>_ prefix; only existing shared slots keep their name"
    return None


def linkml_validate(target_class, path):
    return subprocess.run(
        [LINKML, "validate", "-s", str(ROOT / "schema" / "ontology.yaml"), "-C", target_class, str(path)],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )


class PillarVocabularyTest(unittest.TestCase):
    def test_six_cloud_neutral_pillars(self):
        self.assertEqual(set(PILLARS), set(PILLAR_CODES.values()))

    def test_every_pillar_names_and_maps_each_framework(self):
        for name, pv in PILLARS.items():
            with self.subTest(pillar=name):
                self.assertEqual(set(pv["annotations"]), {"aws_name", "azure_name", "google_cloud_name"})
                mappings = pv.get("close_mappings", []) + pv.get("related_mappings", [])
                self.assertEqual({m.split(":", 1)[0] for m in mappings}, {"awswa", "azwaf", "gcwaf"})

    def test_azure_sustainability_is_only_related(self):
        self.assertNotIn("azwaf:sustainability/", PILLARS["sustainability"]["close_mappings"])
        self.assertIn("azwaf:sustainability/", PILLARS["sustainability"]["related_mappings"])

    def test_assessment_status_starts_unknown(self):
        values = STATUS["enums"]["PillarAssessmentStatus"]["permissible_values"]
        self.assertEqual(list(values), ["unknown", "met", "gap", "not_applicable"])


class StarterSlotTemplatesTest(unittest.TestCase):
    def test_goal(self):
        self.assertEqual(CATALOG["goal"], "well_architected")

    def test_every_pillar_has_slots(self):
        for pillar in PILLARS:
            with self.subTest(pillar=pillar):
                self.assertGreaterEqual(sum(t["pillar"] == pillar for t in TEMPLATES), 2)

    def test_slot_names_are_unique(self):
        names = [t["slot_name"] for t in TEMPLATES]
        self.assertEqual(len(names), len(set(names)))

    def test_templates_cite_practices_of_their_pillar(self):
        for t in TEMPLATES:
            with self.subTest(slot=t["slot_name"]):
                self.assertTrue(t["practices"])
                for ref in t["practices"]:
                    self.assertIn(ref, PRACTICES)
                    self.assertEqual(PRACTICES[ref]["pillar"], t["pillar"])

    def test_every_practice_is_cited(self):
        cited = {ref for t in TEMPLATES for ref in t["practices"]}
        self.assertEqual(cited, set(PRACTICES))

    def test_framework_references_have_the_framework_format(self):
        for pid, practice in PRACTICES.items():
            refs = practice["framework_refs"]
            with self.subTest(practice=pid):
                self.assertTrue(any(r["cloud_framework"] == "aws" for r in refs))
            for ref in refs:
                with self.subTest(practice=pid, ref=ref["reference"]):
                    if ref["cloud_framework"] == "aws":
                        prefix = AWS_PREFIX[practice["pillar"]]
                        self.assertRegex(ref["reference"], rf"^{prefix}\d{{2}}-BP\d{{2}}$")
                    elif ref["cloud_framework"] == "azure":
                        prefix = AZURE_PREFIX[practice["pillar"]]
                        self.assertRegex(ref["reference"], rf"^{prefix}:\d{{2}}$")

    def test_questions_are_questions(self):
        for t in TEMPLATES:
            with self.subTest(slot=t["slot_name"]):
                self.assertTrue(t["interview_question"].endswith("?"))


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class WellArchitectedValidationTest(unittest.TestCase):
    def test_catalog_validates(self):
        result = linkml_validate("WellArchitectedSlotTemplates", CATALOG_PATH)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_value_enums_name_ontology_enums(self):
        from linkml_runtime.utils.schemaview import SchemaView

        enums = set(SchemaView(str(ROOT / "schema" / "ontology.yaml")).all_enums())
        examples = [yaml.safe_load(p.read_text()) for p in sorted((DATA / "valid").glob("PillarSlotTemplate-*.yaml"))]
        for t in TEMPLATES + examples:
            if t.get("value_enum"):
                with self.subTest(slot=t["slot_name"]):
                    self.assertIn(t["value_enum"], enums)

    def test_slot_names_follow_the_naming_rule(self):
        shared = shared_slot_names()
        examples = [yaml.safe_load(p.read_text()) for p in sorted((DATA / "valid").glob("PillarSlotTemplate-*.yaml"))]
        for t in TEMPLATES + examples:
            with self.subTest(slot=t["slot_name"]):
                self.assertIsNone(slot_name_problem(t, shared))

    def test_naming_rule_cases(self):
        shared = shared_slot_names()
        self.assertIn("purpose", shared)
        self.assertNotIn("pillar", shared)
        allowed = [("wa_rel_recovery_time_objective", "reliability"), ("purpose", "security"), ("data_categories", "security")]
        refused = [
            ("rel_recovery_time_objective", "reliability"),
            ("wa_cost_recovery_time_objective", "reliability"),
            ("wa_xyz_example", "reliability"),
            ("pillar", "reliability"),
        ]
        for name, pillar in allowed:
            with self.subTest(allowed=name):
                self.assertIsNone(slot_name_problem({"slot_name": name, "pillar": pillar}, shared))
        for name, pillar in refused:
            with self.subTest(refused=name):
                self.assertIsNotNone(slot_name_problem({"slot_name": name, "pillar": pillar}, shared))

    def test_invalid_examples_fail_for_their_reason(self):
        for name, reason in INVALID_REASONS.items():
            path = DATA / "invalid" / name
            with self.subTest(example=name):
                result = linkml_validate(name.split("-", 1)[0], path)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(reason, result.stdout + result.stderr)

    def test_every_invalid_example_has_a_reason(self):
        mine = {p.name for p in (DATA / "invalid").glob("*.yaml") if re.match(r"(PillarAssessment|PillarSlotTemplate|WellArchitectedPractice)-", p.name)}
        self.assertEqual(mine, set(INVALID_REASONS))


if __name__ == "__main__":
    unittest.main()
