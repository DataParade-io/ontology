"""OWASP risk ratings of threat records (DATAP-916). Synthetic records only.

The reference computation below follows the descriptions in schema/risk_rating.yaml, so
the derived values in the synthetic examples are checked against the OWASP method.
"""

import itertools
import shutil
import subprocess
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"
LINKML = shutil.which("linkml")
RISK = yaml.safe_load((ROOT / "schema" / "risk_rating.yaml").read_text())
VOCAB = yaml.safe_load((ROOT / "taxonomy" / "owasp_risk_rating.yaml").read_text())
THREAT = yaml.safe_load((ROOT / "schema" / "threat.yaml").read_text())

LIKELIHOOD = [
    "threat_agent_skill_level",
    "threat_agent_motive",
    "threat_agent_opportunity",
    "threat_agent_size",
    "ease_of_discovery",
    "ease_of_exploit",
    "vulnerability_awareness",
    "intrusion_detection",
]
TECHNICAL = ["loss_of_confidentiality", "loss_of_integrity", "loss_of_availability", "loss_of_accountability"]
BUSINESS = ["financial_damage", "reputation_damage", "non_compliance_exposure", "privacy_violation"]
FACTORS = LIKELIHOOD + TECHNICAL + BUSINESS
LEVELS = ["low", "medium", "high"]
SEVERITIES = ["note", "low", "medium", "high", "critical"]
MATRIX = {
    ("low", "low"): "note",
    ("medium", "low"): "low",
    ("high", "low"): "medium",
    ("low", "medium"): "low",
    ("medium", "medium"): "medium",
    ("high", "medium"): "high",
    ("low", "high"): "medium",
    ("medium", "high"): "high",
    ("high", "high"): "critical",
}

INVALID_REASONS = {
    "RiskRating-no-rates.yaml": "'rates' is a required property",
    "RiskRating-factor-score-ten.yaml": "10 is greater than the maximum of 9",
    "RiskRating-severity-off-matrix.yaml": "'critical' was expected",
    "RiskRating-levels-without-severity.yaml": "'severity' is a required property",
    "RiskRating-impact-without-basis.yaml": "'impact_basis' is a required property",
    "RiskRating-severity-unknown-value.yaml": "'severe' is not one of",
    "RiskFactorRating-score-without-source.yaml": "'factor_source' is a required property",
    "RiskFactorRating-interview-without-answer.yaml": "'answered_by' is a required property",
    "RiskFactorRating-priority-on-known-factor.yaml": "should not be valid under {'required': ['factor_score']}",
    "RiskFactorRating-priority-above-four.yaml": "5 is greater than the maximum of 4",
    "RiskFactorRating-agent-unreviewed.yaml": "'reviewer' is a required property",
    "RiskFactorRating-agent-no-reviewed-at.yaml": "'reviewed_at' is a required property",
    "RiskFactorRating-ai-alias-unreviewed.yaml": "'reviewer' is a required property",
}
CORE = yaml.safe_load((ROOT / "schema" / "core.yaml").read_text())


def level(score):
    return "low" if score < 3 else "medium" if score < 6 else "high"


def scores(record):
    return {f: record[f]["factor_score"] for f in FACTORS if "factor_score" in record.get(f, {})}


def basis(record):
    known = scores(record)
    return record.get("impact_basis") or ("business" if all(f in known for f in BUSINESS) else "technical")


def levels(record, fill, override=None):
    """Likelihood and impact levels with every unknown factor at fill (and override applied)."""
    known = {f: fill for f in FACTORS} | scores(record) | (override or {})
    impact = BUSINESS if basis(record) == "business" else TECHNICAL
    return (
        level(sum(known[f] for f in LIKELIHOOD) / len(LIKELIHOOD)),
        level(sum(known[f] for f in impact) / len(impact)),
    )


def severity(record, fill, override=None):
    return MATRIX[levels(record, fill, override)]


def question_priority(record, factor):
    """Largest severity change from scoring factor 0 vs 9, over every score of the other unknowns.

    The severity index is the likelihood index plus the impact index, and a factor moves
    only its own group's level, so only the other unknowns of that group can change the
    difference; the search covers every combination of their scores.
    """
    group = LIKELIHOOD if factor in LIKELIHOOD else BUSINESS if basis(record) == "business" else TECHNICAL
    if factor not in group:
        return 0
    known = scores(record)
    others = [f for f in group if f not in known and f != factor]
    best = 0
    for values in itertools.product(range(10), repeat=len(others)):
        fill = dict(zip(others, values))
        low = severity(record, 0, fill | {factor: 0})
        high = severity(record, 0, fill | {factor: 9})
        best = max(best, SEVERITIES.index(high) - SEVERITIES.index(low))
    return best


class OwaspVocabularyTest(unittest.TestCase):
    def test_levels_and_severities(self):
        enums = VOCAB["enums"]
        self.assertEqual(list(enums["OwaspLevel"]["permissible_values"]), LEVELS)
        self.assertEqual(list(enums["OwaspSeverity"]["permissible_values"]), SEVERITIES)
        self.assertEqual(list(enums["ImpactBasis"]["permissible_values"]), ["technical", "business"])

    def test_matrix_is_likelihood_plus_impact(self):
        for (likelihood, impact), value in MATRIX.items():
            self.assertEqual(SEVERITIES.index(value), LEVELS.index(likelihood) + LEVELS.index(impact))


class RiskRatingSchemaTest(unittest.TestCase):
    def test_sixteen_factors_share_one_class(self):
        rating = RISK["classes"]["RiskRating"]
        self.assertEqual([s for s in rating["slots"] if s in FACTORS], FACTORS)
        for factor in FACTORS:
            with self.subTest(factor=factor):
                self.assertEqual(RISK["slots"][factor]["range"], "RiskFactorRating")
                self.assertTrue(RISK["slots"][factor]["inlined"])

    def test_factor_score_is_zero_to_nine(self):
        score = RISK["slots"]["factor_score"]
        self.assertEqual((score["range"], score["minimum_value"], score["maximum_value"]), ("integer", 0, 9))
        self.assertNotIn("required", score)

    def test_factor_source_is_fact_source(self):
        self.assertEqual(RISK["slots"]["factor_source"]["range"], "FactSource")

    def test_matrix_rules_cover_every_cell(self):
        cells = {}
        for rule in RISK["classes"]["RiskRating"]["rules"]:
            pre = rule["preconditions"]["slot_conditions"]
            if "likelihood_level" in pre:
                post = rule["postconditions"]["slot_conditions"]["severity"]
                self.assertTrue(post["required"])
                cells[(pre["likelihood_level"]["equals_string"], pre["impact_level"]["equals_string"])] = post[
                    "equals_string"
                ]
        self.assertEqual(cells, MATRIX)

    def test_rates_a_stride_or_linddun_threat(self):
        ranges = {r["range"] for r in RISK["slots"]["rates"]["any_of"]}
        self.assertEqual(ranges, {"Threat", "LinddunThreat"})
        for name in ranges:
            self.assertIn("ThreatRecord", THREAT["classes"][name]["mixins"])

    def test_agent_score_needs_review_like_an_agent_fact(self):
        def review_rule(rules, source_condition):
            return [
                r
                for r in rules
                if source_condition(r["preconditions"]["slot_conditions"])
            ]

        fact = review_rule(
            CORE["classes"]["Fact"]["rules"], lambda c: c.get("source", {}).get("equals_string") == "agent"
        )
        factor = review_rule(
            RISK["classes"]["RiskFactorRating"]["rules"],
            lambda c: "agent" in c.get("factor_source", {}).get("equals_string_in", []),
        )
        self.assertEqual(len(fact), 1)
        self.assertEqual(len(factor), 1)
        self.assertEqual(
            set(factor[0]["preconditions"]["slot_conditions"]["factor_source"]["equals_string_in"]), {"agent", "ai"}
        )
        self.assertEqual(factor[0]["postconditions"], fact[0]["postconditions"])
        self.assertTrue({"reviewer", "reviewed_at"} <= set(RISK["classes"]["RiskFactorRating"]["slots"]))
        self.assertNotIn("reviewer", RISK["slots"])
        self.assertNotIn("reviewed_at", RISK["slots"])

    def test_no_hand_ranking_levels(self):
        names = set(RISK["slots"]) | set(RISK["classes"]) | set(VOCAB["enums"])
        self.assertFalse({n for n in names if "rank" in n.lower()})
        self.assertIn("DATAP-1061", RISK["classes"]["RiskFactorRating"]["description"])
        self.assertIn("question_priority", RISK["classes"]["RiskFactorRating"]["slots"])


class RiskRatingExamplesTest(unittest.TestCase):
    def examples(self):
        files = sorted((DATA / "valid").glob("RiskRating-*.yaml"))
        self.assertGreaterEqual(len(files), 2)
        return [(path.name, yaml.safe_load(path.read_text())) for path in files]

    def test_derived_values_follow_owasp(self):
        for name, record in self.examples():
            with self.subTest(example=name):
                known = scores(record)
                impact = BUSINESS if basis(record) == "business" else TECHNICAL
                if all(f in known for f in LIKELIHOOD):
                    mean = sum(known[f] for f in LIKELIHOOD) / len(LIKELIHOOD)
                    self.assertAlmostEqual(record["likelihood_score"], mean, places=3)
                else:
                    self.assertNotIn("likelihood_score", record)
                if all(f in known for f in impact):
                    mean = sum(known[f] for f in impact) / len(impact)
                    self.assertAlmostEqual(record["impact_score"], mean, places=3)
                else:
                    self.assertNotIn("impact_score", record)
                floor, ceiling = levels(record, 0), levels(record, 9)
                for i, slot in enumerate(("likelihood_level", "impact_level")):
                    if floor[i] == ceiling[i]:
                        self.assertEqual(record[slot], floor[i])
                    else:
                        self.assertNotIn(slot, record)
                self.assertEqual(record["severity_floor"], severity(record, 0))
                self.assertEqual(record["severity_ceiling"], severity(record, 9))
                if severity(record, 0) == severity(record, 9):
                    self.assertEqual(record["severity"], severity(record, 0))
                else:
                    self.assertNotIn("severity", record)

    def test_question_priorities(self):
        asked = 0
        for name, record in self.examples():
            for factor in FACTORS:
                rating = record.get(factor, {})
                if "question_priority" in rating:
                    asked += 1
                    with self.subTest(example=name, factor=factor):
                        self.assertEqual(rating["question_priority"], question_priority(record, factor))
                        # Plain OWASP means: one factor crosses at most one level boundary.
                        self.assertLessEqual(rating["question_priority"], 1)
        self.assertGreater(asked, 0)

    def test_priorities_include_zero_and_one(self):
        seen = {
            record[f]["question_priority"]
            for _, record in self.examples()
            for f in FACTORS
            if "question_priority" in record.get(f, {})
        }
        self.assertEqual(seen, {0, 1})

    def test_examples_include_a_reviewed_agent_score(self):
        found = [
            record[f]
            for _, record in self.examples()
            for f in FACTORS
            if record.get(f, {}).get("factor_source") == "agent"
        ]
        self.assertTrue(found)
        for rating in found:
            self.assertIn("reviewer", rating)
            self.assertIn("reviewed_at", rating)

    def test_examples_cover_both_sources(self):
        sources = set()
        for _, record in self.examples():
            sources |= {record[f]["factor_source"] for f in FACTORS if "factor_source" in record.get(f, {})}
        self.assertTrue({"scan", "derived", "interview"} <= sources)


@unittest.skipUnless(LINKML, "linkml CLI not installed (pip install -r requirements.txt)")
class RiskRatingInvalidReasonTest(unittest.TestCase):
    def test_invalid_examples_fail_for_their_reason(self):
        self.assertEqual(
            set(INVALID_REASONS), {p.name for p in (DATA / "invalid").glob("Risk*Rating-*.yaml")}
        )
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
