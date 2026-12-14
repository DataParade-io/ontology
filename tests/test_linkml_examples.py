"""Run `linkml validate` on the synthetic examples in tests/data.

File names are <TargetClass>-<case>.yaml. Files in valid/ must pass; files in invalid/ must fail.
"""

import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"
LINKML = shutil.which("linkml")


def validate(path):
    target_class = path.name.split("-", 1)[0]
    return subprocess.run(
        [LINKML, "validate", "-s", str(ROOT / "schema" / "ontology.yaml"), "-C", target_class, str(path)],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class LinkmlExamplesTest(unittest.TestCase):
    def test_valid_examples_pass(self):
        files = sorted((DATA / "valid").glob("*.yaml"))
        self.assertTrue(files)
        for path in files:
            with self.subTest(example=path.name):
                result = validate(path)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_invalid_examples_fail(self):
        files = sorted((DATA / "invalid").glob("*.yaml"))
        self.assertTrue(files)
        for path in files:
            with self.subTest(example=path.name):
                result = validate(path)
                self.assertNotEqual(result.returncode, 0, f"{path.name} should not validate")


if __name__ == "__main__":
    unittest.main()
