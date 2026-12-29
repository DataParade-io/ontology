"""Every property has one camelCase name, and the names from before 1.0.0 are gone."""

import re
import unittest
from pathlib import Path

import yaml

try:
    from linkml_runtime.utils.schemaview import SchemaView
except ImportError:
    SchemaView = None

ROOT = Path(__file__).resolve().parent.parent
CAMEL_CASE = re.compile(r"^[a-z][a-z0-9]*([A-Z][a-z0-9]*)*$")
RENAMED = re.compile(r"^\| `(\w+)` \| `(\w+)` \|$", re.M)
SCHEMAS = {p.name: yaml.safe_load(p.read_text()) for p in sorted((ROOT / "schema").glob("*.yaml"))}


def property_names():
    for file, schema in SCHEMAS.items():
        for name in schema.get("slots") or {}:
            yield file, name
        for cls in (schema.get("classes") or {}).values():
            for name in cls.get("attributes") or {}:
                yield file, name


class PropertyNamesTest(unittest.TestCase):
    def test_every_property_is_camel_case(self):
        for file, name in property_names():
            with self.subTest(file=file, name=name):
                self.assertRegex(name, CAMEL_CASE)

    def test_change_log_lists_each_rename_and_the_new_name_exists(self):
        renamed = dict(RENAMED.findall((ROOT / "CHANGELOG.md").read_text()))
        self.assertEqual(len(renamed), 174)
        names = {name for _, name in property_names()}
        for old, new in renamed.items():
            with self.subTest(old=old):
                self.assertIn(new, names)
                self.assertNotIn(old, names)

    def test_retired_names_are_gone(self):
        names = {name for _, name in property_names()}
        self.assertFalse(names & {"discoverySource", "answerSource", "wasRevisionOf"})
        self.assertNotIn("Discovery", SCHEMAS["core.yaml"]["classes"])
        self.assertNotIn("AnswerSource", SCHEMAS["provenance.yaml"]["enums"])
        self.assertNotIn("ai", SCHEMAS["core.yaml"]["enums"]["FactSource"]["permissible_values"])

    def test_dpia_slots_that_name_a_property_use_its_name(self):
        names = {name for _, name in property_names()}
        values = set(SCHEMAS["dpia.yaml"]["enums"]["DpiaSlotName"]["permissible_values"])
        shared = {"purpose", "dataCategories", "dataSubjectCategories", "lawfulBasis", "specialCategoryCondition"}
        self.assertTrue(shared <= values & names)


@unittest.skipUnless(SchemaView, "linkml-runtime not installed")
class ElementKindsTest(unittest.TestCase):
    """Which kinds of element carry the privacy properties that agents and people fill in."""

    ASSETS = {"System", "Container", "Component"}
    KINDS = {
        "dataCategories": ASSETS | {"ExternalSystem", "SendsDataTo"},
        "purpose": ASSETS | {"Actor", "ExternalSystem", "SendsDataTo"},
        "dataSubjectCategories": ASSETS | {"SendsDataTo"},
        "dataActions": ASSETS | {"ExternalSystem"},
        "lawfulBasis": {"ExternalSystem", "SendsDataTo"},
        "retentionPeriod": ASSETS | {"ExternalSystem", "SendsDataTo"},
    }

    def test_properties_are_on_their_element_kinds_only(self):
        view = SchemaView(str(ROOT / "schema" / "ontology.yaml"))
        elements = self.ASSETS | {"Actor", "ExternalSystem", "SendsDataTo"}
        for prop, kinds in self.KINDS.items():
            with self.subTest(property=prop):
                found = {e for e in elements if prop in view.class_slots(e)}
                self.assertEqual(found, kinds)

    def test_purpose_is_a_list(self):
        view = SchemaView(str(ROOT / "schema" / "ontology.yaml"))
        self.assertTrue(view.get_slot("purpose").multivalued)


if __name__ == "__main__":
    unittest.main()
