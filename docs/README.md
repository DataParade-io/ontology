# DataParade ontology docs

The reference pages are generated from the LinkML schema. This file and the
READMEs in `schema/`, `taxonomy/` and `catalog/` are the only hand-written text.

## Reference (generated)

Start at [reference/index.md](reference/index.md).

- [Ontology](reference/ontology/index.md): all classes, slots, enums and types of `schema/ontology.yaml` and the modules it imports.
- [Catalog schema](reference/catalog/index.md): the shape of the public alias catalog.
- Taxonomy vocabularies: one section per file in `taxonomy/`, listed in the reference index.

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
