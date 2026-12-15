"""STRIDE and LINDDUN threat records share one pattern. Synthetic records only."""

import shutil
import subprocess
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"
LINKML = shutil.which("linkml")
THREAT = yaml.safe_load((ROOT / "schema" / "threat.yaml").read_text())
LINDDUN = yaml.safe_load((ROOT / "taxonomy" / "linddun_category.yaml").read_text())
STRIDE = yaml.safe_load((ROOT / "taxonomy" / "stride_category.yaml").read_text())
CORE = yaml.safe_load((ROOT / "schema" / "core.yaml").read_text())
PRIVACY = yaml.safe_load((ROOT / "schema" / "privacy.yaml").read_text())
PROVENANCE = yaml.safe_load((ROOT / "schema" / "provenance.yaml").read_text())
STATUS = yaml.safe_load((ROOT / "taxonomy" / "threat_status.yaml").read_text())
TRIAGE = yaml.safe_load((ROOT / "taxonomy" / "threat_triage_status.yaml").read_text())

LINDDUN_CATEGORIES = {
    "L": "Linking",
    "I": "Identifying",
    "Nr": "Non-repudiation",
    "D": "Detecting",
    "Dd": "Data disclosure",
    "U": "Unawareness and unintervenability",
    "Nc": "Non-compliance",
}

INVALID_REASONS = {
    "Threat-stride-source-agent.yaml": "'scan' was expected in /source",
    "LinddunThreat-no-source.yaml": "'source' is a required property",
    "LinddunThreat-stride-category.yaml": "'S' is not one of",
    "LinddunThreat-rule-without-evidence.yaml": "'property_evidence' is a required property",
    "LinddunThreat-triage-status.yaml": "'confirmed' is not one of",
    "LinddunThreat-prd-source-value.yaml": "'manual' is not one of",
    "LinddunThreat-agent-confirmed-unreviewed.yaml": "'reviewer' is a required property",
    "LinddunThreat-agent-dismissed-no-date.yaml": "'reviewed_at' is a required property",
    "LinddunThreat-triage-mitigated.yaml": "'mitigated' is not one of",
    "System-linddun-categories-stride-code.yaml": "'T' is not one of",
    "LinddunThreat-interview-question-open.yaml": "'unknown' was expected in /threat_status",
    "LinddunThreat-interview-question-linking.yaml": "'L' is not one of ['U', 'Nr', 'Nc']",
}
INTERVIEW_CATEGORIES = {"U", "Nr", "Nc"}


class ThreatRecordPatternTest(unittest.TestCase):
    def test_linddun_categories(self):
        values = LINDDUN["enums"]["LinddunCategory"]["permissible_values"]
        self.assertEqual({code: pv["title"] for code, pv in values.items()}, LINDDUN_CATEGORIES)
        self.assertIn("Unawareness", values["U"]["aliases"])

    def test_linddun_codes_do_not_reuse_stride_meanings(self):
        stride = STRIDE["enums"]["StrideCategory"]["permissible_values"]
        linddun = LINDDUN["enums"]["LinddunCategory"]["permissible_values"]
        for code in set(stride) & set(linddun):
            with self.subTest(code=code):
                self.assertNotEqual(stride[code]["title"], linddun[code]["title"])

    def test_both_records_use_the_shared_pattern(self):
        classes = THREAT["classes"]
        pattern = classes["ThreatRecord"]
        self.assertTrue(pattern["mixin"])
        self.assertEqual(
            set(pattern["slots"]),
            {
                "applies_to",
                "element_shape",
                "threat_status",
                "triage_status",
                "source",
                "reviewer",
                "reviewed_at",
                "mitigated_by",
            },
        )
        self.assertEqual(pattern["slot_usage"]["source"]["range"], "FactSource")
        for name in ("Threat", "LinddunThreat"):
            with self.subTest(record=name):
                self.assertIn("ThreatRecord", classes[name]["mixins"])
                self.assertFalse(set(classes[name].get("slots", [])) & set(pattern["slots"]))

    def test_one_status_enum(self):
        self.assertEqual(THREAT["slots"]["threat_status"]["range"], "ThreatStatus")
        self.assertTrue(THREAT["classes"]["LinddunThreat"]["slot_usage"]["threat_status"]["required"])
        self.assertTrue(THREAT["classes"]["Threat"]["slot_usage"]["threat_status"]["required"])

    def test_triage_status_is_a_second_shared_status(self):
        self.assertEqual(THREAT["slots"]["triage_status"]["range"], "ThreatTriageStatus")
        triage = TRIAGE["enums"]["ThreatTriageStatus"]["permissible_values"]
        self.assertEqual(list(triage), ["proposed", "confirmed", "accepted_risk", "not_applicable", "false_positive"])
        self.assertEqual(list(STATUS["enums"]["ThreatStatus"]["permissible_values"]), ["unknown", "mitigated", "open"])

    def test_linddun_threat_defaults_to_proposed(self):
        usage = THREAT["classes"]["LinddunThreat"]["slot_usage"]["triage_status"]
        self.assertEqual(usage["ifabsent"], "string(proposed)")

    def test_agent_linddun_threat_needs_review_to_leave_proposed(self):
        rules = THREAT["classes"]["LinddunThreat"]["rules"]
        agent = [r for r in rules if r["preconditions"]["slot_conditions"].get("source", {}).get("equals_string") == "agent"]
        self.assertEqual(len(agent), 1)
        triage = TRIAGE["enums"]["ThreatTriageStatus"]["permissible_values"]
        reviewed = agent[0]["preconditions"]["slot_conditions"]["triage_status"]["equals_string_in"]
        self.assertEqual(set(reviewed), set(triage) - {"proposed"})
        self.assertEqual(
            {k for k, v in agent[0]["postconditions"]["slot_conditions"].items() if v.get("required")},
            {"reviewer", "reviewed_at"},
        )

    def test_rule_made_linddun_threat_is_derived(self):
        values = CORE["enums"]["FactSource"]["permissible_values"]
        self.assertIn("derived", values)
        self.assertIn("DerivationRun", PROVENANCE["classes"])
        self.assertIn("fact_source", PROVENANCE["classes"]["DerivationRun"]["slots"])
        rules = THREAT["classes"]["LinddunThreat"]["rules"]
        derived = [r for r in rules if r["preconditions"]["slot_conditions"].get("source", {}).get("equals_string") == "derived"]
        self.assertEqual(len(derived), 1)

    def test_linddun_categories_mirror_stride_categories(self):
        self.assertIn("linddun_categories", PRIVACY["classes"]["NamedThing"]["slots"])
        stride, linddun = PRIVACY["slots"]["stride_categories"], PRIVACY["slots"]["linddun_categories"]
        self.assertEqual(linddun["range"], "LinddunCategory")
        self.assertEqual(linddun["multivalued"], stride["multivalued"])

    def test_stride_threat_is_always_scan(self):
        rules = THREAT["classes"]["Threat"]["rules"]
        self.assertEqual([r["postconditions"]["slot_conditions"]["source"]["equals_string"] for r in rules], ["scan"])
        self.assertNotIn("equals_string", THREAT["classes"]["Threat"]["slot_usage"]["source"])
        self.assertIn("scan", CORE["enums"]["FactSource"]["permissible_values"])

    def test_interview_question_only_on_unknown_u_nr_nc_threats(self):
        self.assertIn("interview_question", THREAT["classes"]["LinddunThreat"]["slots"])
        self.assertNotIn("interview_question", THREAT["classes"]["ThreatRecord"]["slots"])
        self.assertNotIn("range", THREAT["slots"]["interview_question"])
        rules = [
            r for r in THREAT["classes"]["LinddunThreat"]["rules"]
            if "interview_question" in r["preconditions"]["slot_conditions"]
        ]
        self.assertEqual(len(rules), 1)
        post = rules[0]["postconditions"]["slot_conditions"]
        self.assertEqual(post["threat_status"]["equals_string"], "unknown")
        self.assertEqual(set(post["linddun_category"]["equals_string_in"]), INTERVIEW_CATEGORIES)

    def test_interview_question_examples(self):
        asked = []
        for path in (DATA / "valid").glob("LinddunThreat-*.yaml"):
            record = yaml.safe_load(path.read_text())
            if "interview_question" in record:
                asked.append(record)
                self.assertEqual(record["threat_status"], "unknown")
                self.assertIn(record["linddun_category"], INTERVIEW_CATEGORIES)
        self.assertGreaterEqual(len(asked), 2)
        self.assertTrue(any("applies_to" not in record for record in asked))

    def test_every_linddun_category_has_a_valid_example(self):
        seen = set()
        for path in (DATA / "valid").glob("LinddunThreat-*.yaml"):
            seen.add(str(yaml.safe_load(path.read_text())["linddun_category"]))
        self.assertEqual(seen, set(LINDDUN_CATEGORIES))


@unittest.skipUnless(shutil.which("gen-shacl") and shutil.which("gen-owl"), "linkml generators not installed")
class RdfGenerationTest(unittest.TestCase):
    def test_owl_and_shacl_generate(self):
        for generator in ("gen-owl", "gen-shacl"):
            with self.subTest(generator=generator):
                result = subprocess.run(
                    [generator, "schema/ontology.yaml"], capture_output=True, text=True, cwd=ROOT
                )
                self.assertEqual(result.returncode, 0, result.stderr[-500:])
                self.assertIn("LinddunThreat", result.stdout)


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class ThreatInvalidReasonTest(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
