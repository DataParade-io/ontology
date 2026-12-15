"""The OCSF artifacts must carry the version in schema/ontology.yaml (single source of truth)."""

import importlib.util
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def load_sync_module():
    spec = importlib.util.spec_from_file_location("sync_version", ROOT / "scripts" / "sync-version.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def source_version(root=ROOT):
    return yaml.safe_load((root / "schema" / "ontology.yaml").read_text())["version"]


def artifact_versions(root=ROOT):
    schema = json.loads((root / "generated" / "ocsf-discovery.schema.json").read_text())
    manifest = json.loads((root / "ocsf" / "extension" / "dataparade_discovery.json").read_text())
    pin = yaml.safe_load((root / "ocsf" / "pin.yaml").read_text())
    return {
        "generated/ocsf-discovery.schema.json": schema["properties"]["dataparade"]["properties"]["ontology_version"]["const"],
        "ocsf/extension/dataparade_discovery.json": manifest["linkml_ontology_version"],
        "ocsf/pin.yaml": pin["linkml_ontology_version"],
    }


class VersionSyncTest(unittest.TestCase):
    def test_source_version_is_semver(self):
        self.assertRegex(source_version(), r"^\d+\.\d+\.\d+$")

    def test_artifacts_match_schema_version(self):
        expected = source_version()
        for path, found in artifact_versions().items():
            with self.subTest(path=path):
                self.assertEqual(
                    found,
                    expected,
                    f"{path} says ontology {found}, schema/ontology.yaml says {expected}; run scripts/sync-version.py",
                )

    def test_check_mode_reports_no_drift(self):
        self.assertEqual(load_sync_module().sync(check=True), [])

    def test_sync_repairs_drift(self):
        sync = load_sync_module()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel in ["schema/ontology.yaml", *[t for t, _ in sync.TARGETS]]:
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(ROOT / rel, root / rel)
            ontology = root / "schema" / "ontology.yaml"
            ontology.write_text(re.sub(r"^version: .*$", "version: 98.76.54", ontology.read_text(), flags=re.M))

            drift = sync.sync(root, check=True)
            self.assertEqual(len(drift), len(sync.TARGETS))
            self.assertEqual(set(artifact_versions(root).values()), {source_version()})

            sync.sync(root)
            self.assertEqual(sync.sync(root, check=True), [])
            self.assertEqual(set(artifact_versions(root).values()), {"98.76.54"})


if __name__ == "__main__":
    unittest.main()
