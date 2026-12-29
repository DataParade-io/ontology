"""Questions, proposed answers, answers and decision events (DATAP-1079). Synthetic records only."""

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


QUESTION = load("schema/question.yaml")
PROVENANCE = load("schema/provenance.yaml")
THREAT = load("schema/threat.yaml")
INTERVIEW_GOAL = load("schema/interview_goal.yaml")
CORE = load("schema/core.yaml")


def values(file, enum):
    return list(load(f"taxonomy/{file}")["enums"][enum]["permissible_values"])


# The enums of questions.json (cli/src/kb/next/questions-store.ts). The ontology must cover each value;
# it may add values (withdrawn, accepted, rejected) that the knowledge base does not write yet.
KB_QUESTION_STATUS = ["open", "proposed", "answered", "dismissed"]
KB_PROPOSAL_STATUS = ["pending", "accepted", "rejected"]
KB_EVENTS = ["created", "proposed", "answered", "reopened", "dismissed", "not_answered"]
KB_ELEMENT_KINDS = ["system", "actor", "component", "flow"]
KB_BANDS = ["high", "medium", "low"]
# The discovery draft statuses of the app (diagram-discovery-draft.entity.ts).
APP_DRAFT_STATUS = ["pending", "accepted", "rejected"]

INVALID_REASONS = {
    "Question-bad-status.yaml": "'pending' is not one of",
    "Question-general-context-about-flow.yaml": "'system' was expected in /slot_target",
    "Question-no-text.yaml": "'interview_question' is a required property",
    "ProposedAnswer-accepted-without-reviewer.yaml": "'reviewer' is a required property",
    "ProposedAnswer-status-answered.yaml": "'answered' is not one of",
    "ProposedAnswer-no-question.yaml": "'answers_question' is a required property",
    "ProposedAnswer-citation-without-line.yaml": "'forty' is not of type",
    "QuestionEvent-accepted-without-proposal.yaml": "'event_proposal' is a required property",
    "QuestionEvent-answered-without-actor.yaml": "'event_actor' is a required property",
    "QuestionEvent-answered-without-answers.yaml": "'event_answers' is a required property",
    "QuestionEvent-unknown-kind.yaml": "'merged' is not one of",
    "QuestionEvent-no-time.yaml": "'started_at_time' is a required property",
    "ProposedAnswer-no-target.yaml": "'asserts' is a required property",
    "Answer-proposal-with-interview-source.yaml": "'interview' is not one of ['agent', 'ai', 'review']",
    "Answer-edited-with-agent-source.yaml": "'review' was expected in /source",
    "Answer-review-proposal-not-edited.yaml": "'edited_from_proposal' is a required property",
    "Answer-proposal-without-reviewer.yaml": "'reviewer' is a required property",
    "QuestionEvent-not_answered-with-actor.yaml": "should not be valid under {'required': ['event_actor']}",
    "QuestionEvent-not_answered-with-answers.yaml": "should not be valid under {'required': ['event_answers']}",
    "QuestionEvent-not_answered-with-association.yaml": "should not be valid under {'required': ['was_associated_with']}",
    "QuestionEvent-not_answered-with-label.yaml": "should not be valid under {'required': ['label']}",
    "QuestionEvent-not_answered-with-source.yaml": "should not be valid under {'required': ['used']}",
    "QuestionEvent-refer-kind-free-text.yaml": "'Example Person' is not one of ['person', 'team', 'document', 'unknown']",
    "QuestionEvent-refer-kind-on-answered.yaml": "'not_answered' was expected in /event_kind",
    "Answer-edited-without-proposal.yaml": "'accepted_proposal' is a required property",
    "Answer-note-answers-a-question.yaml": "should not be valid under {'required': ['answers_question']}",
    "Answer-note-too-long.yaml": "does not match '^[\\\\s\\\\S]{1,500}$'",
    "Answer-part-on-a-set.yaml": "'note' was expected in /answer_action",
    "Question-part-bad-id.yaml": "does not match '^[a-z][a-z0-9_]*$' in /question_parts/0/part_id",
}
PREFIXES = ("Question-", "ProposedAnswer-", "QuestionEvent-", "Answer-proposal-", "Answer-edited-", "Answer-review-", "Answer-note-", "Answer-part-")


class QuestionVocabularyTest(unittest.TestCase):
    def test_question_status_covers_questions_json(self):
        self.assertEqual(values("question_status.yaml", "QuestionStatus"), KB_QUESTION_STATUS)

    def test_proposal_status_covers_questions_json_and_the_app(self):
        found = values("proposal_status.yaml", "ProposalStatus")
        for status in KB_PROPOSAL_STATUS + APP_DRAFT_STATUS:
            self.assertIn(status, found)
        self.assertIn("withdrawn", found)

    def test_event_kinds_cover_questions_json_and_the_decisions(self):
        found = values("question_event_kind.yaml", "QuestionEventKind")
        for event in KB_EVENTS + ["accepted", "rejected"]:
            self.assertIn(event, found)

    def test_refer_kind_is_a_closed_list_of_kinds(self):
        self.assertEqual(values("refer_kind.yaml", "ReferKind"), ["role", "team", "organization", "person", "document", "unknown"])
        self.assertEqual(QUESTION["slots"]["refer_kind"]["range"], "ReferKind")
        self.assertIn("../taxonomy/refer_kind", QUESTION["imports"])

    def test_band_matches_questions_json(self):
        self.assertEqual(values("question_band.yaml", "QuestionBand"), KB_BANDS)

    def test_kinds(self):
        self.assertEqual(
            values("question_kind.yaml", "QuestionKind"),
            ["general_context", "element_property", "flow_categories", "threat", "other"],
        )

    def test_element_kinds_reuse_slot_target(self):
        self.assertEqual(list(INTERVIEW_GOAL["enums"]["SlotTarget"]["permissible_values"]), KB_ELEMENT_KINDS)
        self.assertEqual(QUESTION["slots"].get("slot_target"), None)
        self.assertIn("slot_target", QUESTION["classes"]["Question"]["slots"])


class QuestionModelTest(unittest.TestCase):
    def test_existing_terms_are_reused_not_redefined(self):
        reused = ["interview_question", "asserts", "asserted_slot", "slot_target", "produced_by_rules", "goal",
                  "reviewer", "reviewed_at", "was_generated_by", "was_derived_from", "started_at_time"]
        defined = set(QUESTION["slots"])
        for slot in reused:
            with self.subTest(slot=slot):
                self.assertNotIn(slot, defined)
        self.assertIn("interview_question", THREAT["slots"])
        self.assertIn("asserts", CORE["slots"])
        self.assertIn("Answer", PROVENANCE["classes"])
        self.assertNotIn("Answer", QUESTION["classes"])

    def test_classes_follow_prov(self):
        classes = QUESTION["classes"]
        self.assertEqual(classes["Question"]["is_a"], "ProvenanceEntity")
        self.assertEqual(classes["ProposedAnswer"]["is_a"], "ProvenanceEntity")
        self.assertEqual(classes["QuestionEvent"]["is_a"], "ProvenanceActivity")

    def test_ranking_detail_stays_in_the_knowledge_base(self):
        for slot in ("rank", "rank_history", "signals", "jev", "request_sha"):
            self.assertNotIn(slot, QUESTION["slots"])
        self.assertIn("ask_priority", QUESTION["slots"])
        self.assertIn("ask_priority_band", QUESTION["slots"])
        self.assertNotIn("priority", QUESTION["slots"])
        self.assertIn("question_priority", load("schema/risk_rating.yaml")["slots"])

    def test_answer_is_a_fact_linked_to_question_and_proposal(self):
        answer = PROVENANCE["classes"]["Answer"]
        self.assertEqual(answer["is_a"], "Fact")
        for slot in ("answers_question", "accepted_proposal", "edited_from_proposal"):
            self.assertIn(slot, answer["slots"])
        # The Fact slots are inherited, not repeated, and the 0.9.0 names are deprecated.
        for slot in ("source", "asserted_at", "supersedes", "reviewer"):
            self.assertNotIn(slot, answer["slots"])
        for slot in ("answer_source", "was_revision_of"):
            self.assertIn("deprecated", PROVENANCE["slots"][slot])
        self.assertNotIn("created_facts", QUESTION["slots"])

    def test_an_edited_accept_is_the_persons_own_review_answer(self):
        rules = PROVENANCE["classes"]["Answer"]["rules"]
        text = " ".join(r["description"] for r in rules)
        self.assertIn("edits the value while accepting", text)
        edited = yaml.safe_load((DATA / "valid" / "Answer-accepted-proposal-edited.yaml").read_text())
        plain = yaml.safe_load((DATA / "valid" / "Answer-accepted-proposal.yaml").read_text())
        self.assertEqual(edited["source"], "review")
        self.assertTrue(edited["edited_from_proposal"])
        self.assertEqual(edited["accepted_proposal"], plain["accepted_proposal"])
        self.assertEqual(plain["source"], "agent")
        self.assertNotIn("edited_from_proposal", plain)

    def test_one_proposal_answers_one_target(self):
        self.assertIn("asserts", QUESTION["classes"]["ProposedAnswer"]["slots"])

    def test_statuses_are_summaries_of_the_events(self):
        for slot in ("question_status", "proposal_status"):
            with self.subTest(slot=slot):
                self.assertIn("derived summary", " ".join(QUESTION["slots"][slot]["description"].split()))

    def test_rule_ids_have_a_pack_and_a_rule(self):
        for path in sorted((DATA / "valid").glob("Question-*.yaml")):
            record = yaml.safe_load(path.read_text())
            for rule in record.get("produced_by_rules", []):
                with self.subTest(example=path.name):
                    self.assertRegex(rule, r"^[a-z0-9_-]+(/[a-z0-9_-]+)+$")
                    self.assertNotIn(rule, ("brief/interview_slot", "brief/threat_slot"))

    def test_citations_use_source_region(self):
        usage = QUESTION["classes"]["ProposedAnswer"]["slot_usage"]["was_derived_from"]
        self.assertEqual(usage["range"], "SourceRegion")

    def test_not_answered_has_no_place_for_a_person(self):
        """Hard limit: a role, a team or an organization may be named, a person may not."""
        event = QUESTION["classes"]["QuestionEvent"]
        # The only slots added for not_answered are refer_kind, whose range is an enum, and referred_to.
        self.assertEqual(QUESTION["slots"]["refer_kind"]["range"], "ReferKind")
        self.assertEqual(QUESTION["slots"]["referred_to"]["pattern"], "^[^@\\n]{1,80}$")
        for slot in ("session", "refer_to", "referred_by", "respondent", "rule_matches"):
            self.assertNotIn(slot, QUESTION["slots"])
            self.assertNotIn(slot, event["slots"])
        # A not_answered event must leave out each slot that could name a person or hold text.
        absent = set()
        for rule in event["rules"]:
            when = rule.get("preconditions", {}).get("slot_conditions", {}).get("event_kind", {})
            if when.get("equals_string") == "not_answered":
                for slot, cond in rule["postconditions"]["slot_conditions"].items():
                    if cond.get("value_presence") == "ABSENT":
                        absent.add(slot)
        self.assertEqual(
            absent,
            {"event_actor", "event_answers", "event_proposal", "was_associated_with", "qualified_association", "label", "used"},
        )
        # Every slot a QuestionEvent can carry is then either absent for not_answered or one of these.
        allowed = {"id", "event_kind", "about_question", "started_at_time", "ended_at_time", "refer_kind", "referred_to"}
        provenance_activity = PROVENANCE["classes"]["ProvenanceActivity"]["slots"]
        carried = set(event["slots"]) | set(provenance_activity)
        self.assertEqual(carried - absent - allowed, set())

    def test_context_slot_examples_take_ontology_enum_values(self):
        import json

        data_category = load("taxonomy/data_category.yaml")["enums"]["DataCategory"]["permissible_values"]
        subjects = load("taxonomy/data_subject_category.yaml")["enums"]["DataSubjectCategory"]["permissible_values"]
        answer = yaml.safe_load((DATA / "valid" / "Answer-general-context-sensitive-data.yaml").read_text())
        self.assertEqual(answer["asserted_slot"], "context.sensitive-data")
        for token in json.loads(answer["asserted_value"]):
            self.assertIn(token, data_category)
        for name, slot in (("sensitive-data", "q_system_sensitive_data"), ("data-subjects", "q_system_data_subjects")):
            question = yaml.safe_load((DATA / "valid" / f"Question-general-context-{name}.yaml").read_text())
            self.assertEqual(question["asserted_slot"], f"context.{name}")
            self.assertEqual(question["question_kind"], "general_context")
            self.assertEqual(question["slot_target"], "system")
            self.assertTrue(question["id"].endswith(slot))
        self.assertTrue(subjects)

    def test_a_note_sets_nothing_and_holds_no_one(self):
        """A note is text about part of a question. It is not a value, a status or an answer, and it names no person."""
        self.assertIn("note", PROVENANCE["enums"]["AnswerAction"]["permissible_values"])
        answer = PROVENANCE["classes"]["Answer"]
        absent = set()
        for rule in answer["rules"]:
            when = rule.get("preconditions", {}).get("slot_conditions", {}).get("answer_action", {})
            if when.get("equals_string") == "note":
                for slot, cond in rule["postconditions"]["slot_conditions"].items():
                    if cond.get("value_presence") == "ABSENT":
                        absent.add(slot)
        self.assertEqual(absent, {"answers_question", "accepted_proposal", "edited_from_proposal"})
        # No slot was added for a person, a team or a hint about who would know.
        for slot in ("answer_part", "about_question", "question_parts", "part_id", "part_text"):
            self.assertNotIn(slot, ("referred_to", "respondent", "owner", "who_would_know"))
        for slot in ("respondent", "who_would_know", "note_by", "note_for_person"):
            self.assertNotIn(slot, QUESTION["slots"])
            self.assertNotIn(slot, PROVENANCE["slots"])
        # referred_to is for a role, team or organization on a not_answered event, never on a note.
        self.assertNotIn("referred_to", answer["slots"])
        # The part is a token, not text.
        self.assertEqual(PROVENANCE["slots"]["answer_part"]["pattern"], "^[a-z][a-z0-9_]*$")
        self.assertEqual(QUESTION["slots"]["part_id"]["pattern"], "^[a-z][a-z0-9_]*$")

    def test_a_question_part_is_not_a_question(self):
        part = QUESTION["classes"]["QuestionPart"]
        self.assertNotIn("is_a", part)
        self.assertEqual(part["slots"], ["part_id", "part_text"])
        self.assertEqual(QUESTION["slots"]["question_parts"]["range"], "QuestionPart")
        self.assertIn("question_parts", QUESTION["classes"]["Question"]["slots"])

    def test_every_new_slot_has_a_description(self):
        for name, slot in QUESTION["slots"].items():
            with self.subTest(slot=name):
                self.assertTrue(slot.get("description"))


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class QuestionExamplesTest(unittest.TestCase):
    def test_invalid_examples_fail_for_the_stated_reason(self):
        for name, reason in INVALID_REASONS.items():
            with self.subTest(example=name):
                path = DATA / "invalid" / name
                result = subprocess.run(
                    [LINKML, "validate", "-s", str(ROOT / "schema" / "ontology.yaml"), "-C", name.split("-", 1)[0], str(path)],
                    capture_output=True, text=True, cwd=ROOT,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(reason, result.stdout + result.stderr)

    def test_every_invalid_example_has_a_reason(self):
        files = {p.name for p in (DATA / "invalid").glob("*.yaml") if p.name.startswith(PREFIXES)}
        self.assertEqual(files, set(INVALID_REASONS))

    def test_a_proposal_lifecycle_is_covered(self):
        valid = {p.name for p in (DATA / "valid").glob("*.yaml")}
        for status in ("pending", "accepted", "rejected", "withdrawn"):
            self.assertIn(f"ProposedAnswer-{status}.yaml", valid)
        for name in ("Answer-accepted-proposal.yaml", "Answer-accepted-proposal-edited.yaml", "Answer-direct-person.yaml"):
            self.assertIn(name, valid)
        for kind in ("created", "proposed", "accepted", "answered", "reopened", "dismissed", "not_answered"):
            self.assertIn(f"QuestionEvent-{kind}.yaml", valid)
        self.assertIn("QuestionEvent-not_answered-refer-document.yaml", valid)
        self.assertIn("Answer-note.yaml", valid)
        self.assertIn("Question-with-parts.yaml", valid)


if __name__ == "__main__":
    unittest.main()
