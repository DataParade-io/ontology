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
}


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
        self.assertEqual(set(pattern["slots"]), {"applies_to", "element_shape", "threat_status", "source"})
        self.assertEqual(pattern["slot_usage"]["source"]["range"], "FactSource")
        for name in ("Threat", "LinddunThreat"):
            with self.subTest(record=name):
                self.assertIn("ThreatRecord", classes[name]["mixins"])
                self.assertFalse(set(classes[name].get("slots", [])) & set(pattern["slots"]))

    def test_one_status_enum(self):
        self.assertEqual(THREAT["slots"]["threat_status"]["range"], "ThreatStatus")
        self.assertTrue(THREAT["classes"]["LinddunThreat"]["slot_usage"]["threat_status"]["required"])
        self.assertTrue(THREAT["classes"]["Threat"]["slot_usage"]["threat_status"]["required"])

    def test_stride_threat_is_always_scan(self):
        self.assertEqual(THREAT["classes"]["Threat"]["slot_usage"]["source"]["equals_string"], "scan")
        self.assertIn("scan", CORE["enums"]["FactSource"]["permissible_values"])

    def test_every_linddun_category_has_a_valid_example(self):
        seen = set()
        for path in (DATA / "valid").glob("LinddunThreat-*.yaml"):
            seen.add(str(yaml.safe_load(path.read_text())["linddun_category"]))
        self.assertEqual(seen, set(LINDDUN_CATEGORIES))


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
