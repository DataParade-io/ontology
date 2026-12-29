# DataParade OCSF extension — Architecture Discovery

**Ticket:** [DATAP-696](https://dataparade.atlassian.net/browse/DATAP-696) · **Epic:** [DATAP-680](https://dataparade.atlassian.net/browse/DATAP-680)  
**LinkML pin:** the ontology release this file ships in: `linkml_ontology_version` in [`pin.yaml`](pin.yaml), copied from `schema/ontology.yaml` by `scripts/sync-version.py` (conceptual model: `Fact` in `schema/core.yaml`)  
**OCSF base pin:** **1.7.0** ([Findings category reference](https://schema.ocsf.io/1.7.0/categories/findings))

## Purpose

**Facts** (called Discoveries before ontology 0.9.0) are architecture/privacy **graph-fact assertions**. This extension serializes them as **OCSF-shaped records**, so they can live in the same lake and interchange family as OCSF **Findings** (security events) and be joined at query time.

| Record kind | OCSF category | `class_uid` | Role |
| --- | --- | --- | --- |
| **Architecture Discovery** (this extension) | Architecture (`9001`) | `900101` | A Fact: sourced graph-fact assertion (`scan` \| `cloud` \| `derived` \| `agent` \| `interview` \| `review`) |
| **Finding** (OCSF native) | Findings (`2`) | `2002`–`2008`, … | Security-event / posture observation |

**Fact ≠ Finding.** Same interchange envelope; different class/category and semantics.

### Names kept for backward compatibility

The LinkML class is `Fact` from 0.9.0, but the wire keeps its original names, because dataparade-cli writes and checks them with exact values (`cli/src/discoveries/contract/`): the extension `dataparade_discovery`, the class `Architecture Discovery` (`class_uid` 900101), `dataparade.record_kind: "discovery"`, the file `generated/ocsf-discovery.schema.json` and the join hints `related_discovery_ids`. Renaming any of them would be a breaking wire change with its own extension major version.

## Extension identity

| Field | Value |
| --- | --- |
| Extension name | `dataparade_discovery` |
| Extension version | `1.0.0` |
| Profile | `architecture_privacy` |
| Record schema | `generated/ocsf-discovery.schema.json` |

## Architecture Discovery — field table

Wire record = OCSF envelope + `dataparade` extension object (validated by `ocsf-discovery.schema.json`).

### OCSF envelope (required)

| Field | Type | Rule |
| --- | --- | --- |
| `class_name` | string | `"Architecture Discovery"` |
| `class_uid` | integer | `900101` |
| `category_name` | string | `"Architecture"` |
| `category_uid` | integer | `9001` |
| `activity_id` | integer | `1` (Create) |
| `activity_name` | string | `"Create"` |
| `type_uid` | integer | `90010101` |
| `time` | integer | Unix seconds — mirrors `dataparade.asserted_at` |
| `metadata.version` | string | **`"1.7.0"`** (OCSF base pin) |
| `metadata.extension.name` | string | `"dataparade_discovery"` |
| `metadata.extension.version` | string | `"1.0.0"` |
| `metadata.uid` | string | Fact id (CURIE/URI) |

### `dataparade` extension object (required)

Carries the LinkML `Fact` (`schema/core.yaml`). OCSF uses snake_case, so the field names here are snake_case and stay as they are: the wire field `asserted_at` is the property `assertedAt`. A value that names an ontology property (`asserted_slot`) uses the property's camelCase name.

| Field | Required | Rule |
| --- | --- | --- |
| `record_kind` | yes | `"discovery"` (wire name kept; the record is a Fact) |
| `ontology_version` | yes | The ontology release the record was written for. The schema requires the version of the release it ships in, so validate a record against the schema at the tag it names (`v<ontology_version>`) |
| `source` | yes | `FactSource`: `scan` \| `cloud` \| `derived` \| `agent` \| `interview` \| `review` — **immutable** after create |
| `asserted_at` | yes | ISO-8601 datetime |
| `asserts` | yes | URI of asserted entity/association (`dp:…`) |
| `asserted_slot` | when slot fill | The ontology property the Fact sets, by its camelCase name, e.g. `dataCategories`, `purpose`, `inScope` |
| `asserted_value` | when `asserted_slot` | Ontology-shaped value (enum token or JSON list string) |
| `eligible_shape` | interview A0 | `D2` \| `D4` \| `D7` \| `D8` when from interview land |
| `raw_evidence_ref` | interview land | Unedited transcript/notes pointer, or the agent's cited code locations (recommended for agent) |
| `reviewer` | interview or agent land | Human id |
| `reviewed_at` | with reviewer; agent land | ISO-8601 datetime |
| `brief_sha` | interview land | Brief pin SHA |
| `skill_sha` | interview land | Skill pin SHA |
| `supersedes` | no | Prior Fact id |
| `provenance_method` | no | `ProvenanceMethod`: `read_from_code` \| `inferred` \| `ambiguous` \| `name_matched` \| `confirmed_by_person` |
| `produced_by_rules` | no | Ids of the rules that fired (DATAP-1009) |
| `related_resource_refs` | no | Join hints for Finding↔Fact (ARNs, `cmp_*`, `flow_*`) |

Conditional requirements in the schema: `source: interview` needs `raw_evidence_ref`, `reviewer`, `reviewed_at`, `brief_sha` and `skill_sha`; `source: agent` needs `reviewer` and `reviewed_at` (a person accepted the agent's proposal); `provenance_method: confirmed_by_person` needs `reviewer` and `reviewed_at`.

## Finding ↔ Fact join rules

1. **Primary (resource identity):** OCSF Finding `resources[].uid` (ARN or stable id) resolves to graph entity URI (`dp:scan/entity/cmp_*`, `flow_*`, deployed resource) via entity-resolution / catalog. Match Facts where `asserts` equals or subsumes that entity URI.
2. **Secondary (explicit back-link):** Finding may carry `unmapped.dataparade.related_discovery_ids[]` (optional). A Fact may carry `related_resource_refs[]` (optional). Either direction is valid; at least one side required for automated fusion — never invent joins.
3. **Scan wins identity:** When a `source=scan` Fact and a Fact from another source (`interview`, `agent`, `cloud`) conflict on the identity of the same `asserts`, **scan-backed identity wins**; the other records do not overwrite — escalate or `supersedes` with human ticket.
4. **Distinct classes:** Never map a Finding `class_uid` in category `2` to a Fact record. Never emit `class_uid` `900101` for security events.

## Store / interchange

| Store | Role |
| --- | --- |
| **Authoritative** | One JSON file per Fact: `{graph_root}/ocsf-discoveries/{id-slug}.json` (folder name kept for the CLI) (lake / repo JSON — not wiki markdown) |
| **Interim scratch** | `knowledge-base/project/wiki/graph/dogfood/` markdown + evidence — **deprecated** as product KG; re-emit into `ocsf-discoveries/` |
| **Conceptual** | LinkML `Fact` in `schema/core.yaml` |

## Validation

```bash
# After Phase B land tooling — example
node ../dataparade-cli/tests/eval/interview-a0/bin/validate-ocsf-discovery.mjs path/to/record.json
```

CI: `validate.yml` checks that `generated/ocsf-discovery.schema.json` exists and is valid JSON. `tests/test_ocsf_fact_record.py` checks it as JSON Schema, validates synthetic records for every source, and checks that its `source` enum matches LinkML `FactSource`. `tests/test_version_sync.py` and `scripts/sync-version.py --check` fail if its `ontology_version`, `pin.yaml` or the manifest drift from `schema/ontology.yaml`.

## See also

- [DPKB design note](https://github.com/DataParade-io/knowledge-base/blob/main/project/wiki/ocsf-discovery-extension.md)
- `extension/dataparade_discovery.json` — extension manifest
- `pin.yaml` — version pins
