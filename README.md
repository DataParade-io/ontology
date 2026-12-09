# DataParade ontology

Public **LinkML** schema, **taxonomy**, and **catalog** for DataParade architecture and privacy knowledge graphs (including C4 diagram projections).

Instance knowledge, ingest, diagram generation, and customer-specific aliases stay in closed intelligence (Papyrus); this repo is the public contract.

**Discovery** (sourced assertion of a graph fact — `scan` | `cloud` | `interview`) and **Finding** (security-event / OCSF-ish) are different types — not synonyms.

Prefer the full word **vocabulary** in prose. The folder for controlled term sets is **`taxonomy/`**.

**LinkML** is the authoring format ([linkml.io](https://linkml.io/)). **OWL** (and SKOS for taxonomies) may be **generated** later — not how we author the schema.

## Layout

```text
schema/       # LinkML classes and slots (static, portfolio, deployment, privacy, provenance)
taxonomy/     # DataCategory, Purpose, ActorKind, ExternalSystemCategory
catalog/      # public seed aliases (DATAP-642)
ocsf/         # OCSF Architecture Discovery extension (DATAP-696) — wire format
generated/    # JSON Schema (LinkML + OCSF Discovery record)
docs/         # reference docs generated from the schema (docs/reference) + short guide (docs/README.md)
scripts/      # gen-docs.sh and release helpers
```

Validate locally: `linkml validate schema/ontology.yaml`

Validate catalog: `linkml validate -s schema/catalog.yaml catalog/external_systems.yaml`

## Reference docs

Browse the [reference docs](docs/reference/index.md). They are generated with LinkML `gen-doc` from the schema, the catalog schema and every file in `taxonomy/`, so they cannot disagree with the spec. The release job regenerates them, commits them with the release version, and attaches `ontology-docs-<version>.zip` to the GitHub release. See [docs/README.md](docs/README.md). Build locally: `pip install -r requirements.txt && scripts/gen-docs.sh`.

## Releases

Pushes to `main` run [Semantic Release](https://github.com/semantic-release/semantic-release) (same Angular commit types as `scanner`). A `feat` or `fix` commit cuts a GitHub release and updates `CHANGELOG.md`, sets `version:` in `schema/ontology.yaml` and regenerates `docs/reference/`. This repo is not published to npm. Consumers should pin the release tag.

## Status

Schema **0.5.0** ([DATAP-952](https://dataparade.atlassian.net/browse/DATAP-952)): provenance follows **W3C PROV-O**. `schema/provenance.yaml` models scans, cloud observations, interviews and reviews as `prov:Activity`, the CLI, AI inference and people as `prov:Agent`, and facts, answers, source revisions and source regions as `prov:Entity`. `Discovery` and its slots carry PROV mappings (`asserted_at` = `prov:generatedAtTime`, `supersedes` = `prov:wasRevisionOf`, `asserted_by` ⊂ `prov:wasDerivedFrom`), and Discovery gains `was_generated_by`. Data categories stay W3C DPV concepts (0.4.0, [DATAP-961](https://dataparade.atlassian.net/browse/DATAP-961)) and are linked with `dpv:hasData`. The CLI writes instances as JSON-LD in `provenance.jsonld`.

Schema **0.3.0** ([DATAP-696](https://dataparade.atlassian.net/browse/DATAP-696)): OCSF **Architecture Discovery** extension (`ocsf/`, OCSF base **1.7.0**). LinkML `Discovery` unchanged from **0.2.0** ([DATAP-684](https://dataparade.atlassian.net/browse/DATAP-684)). Epic [DATAP-680](https://dataparade.atlassian.net/browse/DATAP-680).
