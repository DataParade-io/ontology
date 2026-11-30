# taxonomy/

Controlled vocabularies used by the schema. Prefer the word **vocabulary** in prose; this folder is `taxonomy/` (not an abbreviation).

Each file is a LinkML enum module imported by `schema/core.yaml`:

| File | Enum | Use |
|------|------|-----|
| `data_category.yaml` | `DataCategory` | Kinds of data on `sends_data_to`, as W3C DPV / DPV-PD concepts (generated; see below) |
| `purpose.yaml` | `Purpose` | Why a flow exists |
| `actor_kind.yaml` | `ActorKind` | Person / role / persona |
| `external_system_category.yaml` | `ExternalSystemCategory` | Rollup bucket for `ExternalSystem` |

These are often hierarchical (`DataCategory` uses `is_a` on permissible values). Customer-specific terms stay closed. Public seed **aliases** (package → system) belong in `../catalog/`, not here.

`data_category.yaml` is generated, not hand-edited. Its values are W3C [DPV](https://w3id.org/dpv) (`dpv:`) and [DPV-PD](https://w3id.org/dpv/pd) (`pd:`) concepts plus DataParade's finer `dpx:` concepts, from the scanner's `patterns/personal-data-taxonomy.yaml`. Regenerate it with `node scripts/data-categories/generate-data-category-catalog.mjs --ontology-data-category-yaml <path to this file>` in the DataParade monorepo ([DATAP-961](https://dataparade.atlassian.net/browse/DATAP-961)).

See [DATAP-654](https://dataparade.atlassian.net/browse/DATAP-654).
