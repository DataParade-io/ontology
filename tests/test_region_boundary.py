"""Region (jurisdiction) boundaries: the BoundaryKind value and why each invalid example fails (DATAP-1071)."""

import shutil
import subprocess
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
INVALID = Path(__file__).resolve().parent / "data" / "invalid"
LINKML = shutil.which("linkml")

EXPECTED_ERRORS = {
    "Boundary-region-no-location.yaml": "is not valid under any of the given schemas",
    "Boundary-region-unknown-no-question.yaml": "'interview_question' is a required property",
    "Boundary-region-question-known-country.yaml": "'unknown' was expected in /country_code",
    "Boundary-region-lowercase-country.yaml": "does not match",
    "Boundary-region-alpha3-country.yaml": "does not match",
    "Boundary-service-country-code.yaml": "'region' was expected in /boundary_kind",
    "Boundary-service-cloud-region.yaml": "'region' was expected in /boundary_kind",
}


class RegionBoundaryKindTest(unittest.TestCase):
    def test_region_is_a_boundary_kind(self):
        vocabulary = yaml.safe_load((ROOT / "taxonomy" / "boundary_kind.yaml").read_text())
        self.assertIn("region", vocabulary["enums"]["BoundaryKind"]["permissible_values"])

    def test_every_invalid_region_example_has_an_expected_error(self):
        self.assertEqual(sorted(EXPECTED_ERRORS), sorted(p.name for p in INVALID.glob("Boundary-*.yaml")))


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class RegionBoundaryErrorsTest(unittest.TestCase):
    def test_invalid_examples_fail_for_the_expected_reason(self):
        for name, expected in EXPECTED_ERRORS.items():
            with self.subTest(example=name):
                result = subprocess.run(
                    [LINKML, "validate", "-s", str(ROOT / "schema" / "ontology.yaml"), "-C", "Boundary", str(INVALID / name)],
                    capture_output=True,
                    text=True,
                    cwd=ROOT,
                )
                output = result.stdout + result.stderr
                self.assertNotEqual(result.returncode, 0, output)
                self.assertIn(expected, output)


if __name__ == "__main__":
    unittest.main()
