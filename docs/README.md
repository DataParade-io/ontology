# DataParade ontology docs

The reference pages are generated from the LinkML schema. This file, the
READMEs in `schema/`, `taxonomy/` and `catalog/`, and the pages in
`decisions/` and `migrations/` are the only hand-written text.

## Reference (generated)

Start at [reference/index.md](reference/index.md).

- [Ontology](reference/ontology/index.md): all classes, slots, enums and types of `schema/ontology.yaml` and the modules it imports.
- [Catalog schema](reference/catalog/index.md): the shape of the public alias catalog.
- Taxonomy vocabularies: one section per file in `taxonomy/`, listed in the reference index.

## Decisions and migrations (hand-written)

- [decisions/](decisions/): why a vocabulary or model choice was made, with the open questions it leaves. For example [0.9.0 FactSource](decisions/0.9.0-fact-source.md), [0.9.0 purposes](decisions/0.9.0-purposes.md), [0.9.0 LINDDUN threats](decisions/0.9.0-linddun-threats.md) and [0.10.0 questions and proposals](decisions/0.10.0-questions-and-proposals.md).
- [migrations/](migrations/): what consumers must change for a release. For example [0.9.0](migrations/0.9.0.md).

## How the docs are made

Each release runs `scripts/release-prepare.sh`. It sets `version:` in
`schema/ontology.yaml` to the release version, runs `gen-doc` through
`scripts/gen-docs.sh`, and zips the result. The release commit contains
`docs/reference/` and the new version. The zip is attached to the GitHub
release as `ontology-docs-<version>.zip`.

Between releases, `docs/reference/` shows the last release. Pull requests run
the generator to check that it still works, but do not update the committed pages.

To build the docs for your working tree:

```bash
pip install -r requirements.txt
scripts/gen-docs.sh            # writes docs/reference/
scripts/gen-docs.sh /tmp/out   # or another folder
```

Do not edit files under `docs/reference/`. Change the `description:` text in
the schema instead.
