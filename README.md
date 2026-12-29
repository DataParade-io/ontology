# DataParade ontology

Public **LinkML** schema, **taxonomy**, and **catalog** for DataParade architecture and privacy knowledge graphs (including C4 diagram projections).

Instance knowledge, ingest, diagram generation, and customer-specific aliases stay in closed intelligence (Papyrus); this repo is the public contract.

**Fact** (sourced assertion of a graph fact — `scan` | `cloud` | `derived` | `agent` | `interview` | `review`, with `ai` a deprecated alias of `agent`; called **Discovery** before 0.9.0) and **Finding** (security-event / OCSF-ish) are different types — not synonyms.

Prefer the full word **vocabulary** in prose. The folder for controlled term sets is **`taxonomy/`**.

**LinkML** is the authoring format ([linkml.io](https://linkml.io/)). **OWL** (and SKOS for taxonomies) may be **generated** later — not how we author the schema.

## Layout

```text
schema/       # LinkML classes and slots (static, portfolio, deployment, privacy, provenance)
taxonomy/     # DataCategory, Purpose, ActorKind, ExternalSystemCategory, … (+ mappings/ lookup tables)
catalog/      # public seed aliases (DATAP-642)
ocsf/         # OCSF Architecture Discovery extension (DATAP-696) — wire format for Facts
generated/    # JSON Schema (LinkML + OCSF Architecture Discovery record)
docs/         # reference docs (docs/reference), decisions, migration notes, short guide (docs/README.md)
scripts/      # gen-docs.sh, sync-version.py and release helpers
tests/        # unit tests and synthetic examples (python -m unittest discover -s tests)
```

Validate locally: `linkml validate schema/ontology.yaml`

Test locally: `pip install -r requirements.txt && python -m unittest discover -s tests -v`

The version in `schema/ontology.yaml` is the single source of truth. `scripts/sync-version.py` copies it into the OCSF artifacts (`--check` reports drift); the release job runs it.

Validate catalog: `linkml validate -s schema/catalog.yaml catalog/external_systems.yaml`

## Reference docs

Browse the [reference docs](docs/reference/index.md). They are generated with LinkML `gen-doc` from the schema, the catalog schema and every file in `taxonomy/`, so they cannot disagree with the spec. The release job regenerates them, commits them with the release version, and attaches `ontology-docs-<version>.zip` to the GitHub release. See [docs/README.md](docs/README.md). Build locally: `pip install -r requirements.txt && scripts/gen-docs.sh`.

## Releases

Pushes to `main` run [Semantic Release](https://github.com/semantic-release/semantic-release) (same Angular commit types as `scanner`). A `feat` or `fix` commit cuts a GitHub release and updates `CHANGELOG.md`, sets `version:` in `schema/ontology.yaml` and regenerates `docs/reference/`. This repo is not published to npm. Consumers should pin the release tag.

## Status

Schema **0.13.0** (unreleased): a question that was asked and not answered can say which roles, team or organization can answer it (`QuestionEvent.referred_to`, with the new `ReferKind` values `role` and `organization`). The name of a person is never recorded. See the [decision note](docs/decisions/0.13.0-referred-to-role-or-team.md) and the [migration note](docs/migrations/0.13.0.md).

Schema **0.12.0** (unreleased): an `Answer` can be a `note` (`AnswerAction.note`): text about one part of a question that sets no value, no status and answers nothing. A `Question` can list its `question_parts`; a note names its part with `answer_part`. See the [decision note](docs/decisions/0.12.0-answer-notes-and-question-parts.md) and the [migration note](docs/migrations/0.12.0.md).

Schema **0.11.0** (unreleased): a `QuestionEvent` of kind `not_answered` records that a question was asked and not answered. It has no `event_actor` and no text; `refer_kind` (new `ReferKind` vocabulary: `person`, `team`, `document`, `unknown`) was the only thing it could say about where the answer might be found until 0.13.0. Two background questions take fixed choices from existing vocabularies. Descriptions of `produced_by_rules`, `Rule` and `PropertyEvidence` now cover rules over the knowledge base. See the [decision note](docs/decisions/0.11.0-question-not-answered.md) and the [migration note](docs/migrations/0.11.0.md).

Schema **0.10.0** (unreleased, [DATAP-1079](https://dataparade.atlassian.net/browse/DATAP-1079)): `Question`, `ProposedAnswer` and `QuestionEvent` in `schema/question.yaml`, and `Answer` becomes a kind of `Fact` linked to them ([migration note](docs/migrations/0.10.0.md)). The knowledge base is the source of truth and the app is a view over it; the same proposal model covers `kb next` questions and `record_discovery` proposals. See the [decision note](docs/decisions/0.10.0-questions-and-proposals.md).

Schema **0.9.0** ([DATAP-1037](https://dataparade.atlassian.net/browse/DATAP-1037)): `Discovery` is now `Fact` (confirmed by Ryan on 2026-12-15), and its source enum `FactSource` adds `agent` (a model's proposal, reviewed by a person; `ai` is a deprecated alias, decided by the lead on the owner's delegation (2026-12-15): kept so older data stays readable; new data uses `agent`) and `review`, with matching `AgentSession` and `InferenceRun` activities. `System.in_scope` is text. `Purpose` grows to 19 DPV-grounded values reconciled with the app. OCSF artifacts carry the schema version. See the [migration note](docs/migrations/0.9.0.md).

Schema **0.5.0** ([DATAP-952](https://dataparade.atlassian.net/browse/DATAP-952)): provenance follows **W3C PROV-O**. `schema/provenance.yaml` models scans, cloud observations, interviews and reviews as `prov:Activity`, the CLI, AI inference and people as `prov:Agent`, and facts, answers, source revisions and source regions as `prov:Entity`. `Discovery` and its slots carry PROV mappings (`asserted_at` = `prov:generatedAtTime`, `supersedes` = `prov:wasRevisionOf`, `asserted_by` ⊂ `prov:wasDerivedFrom`), and Discovery gains `was_generated_by`. Data categories stay W3C DPV concepts (0.4.0, [DATAP-961](https://dataparade.atlassian.net/browse/DATAP-961)) and are linked with `dpv:hasData`. The CLI writes instances as JSON-LD in `provenance.jsonld`.

Schema **0.3.0** ([DATAP-696](https://dataparade.atlassian.net/browse/DATAP-696)): OCSF **Architecture Discovery** extension (`ocsf/`, OCSF base **1.7.0**). LinkML `Discovery` unchanged from **0.2.0** ([DATAP-684](https://dataparade.atlassian.net/browse/DATAP-684)). Epic [DATAP-680](https://dataparade.atlassian.net/browse/DATAP-680).
