# DataParade public alias catalog schema

Shape of public seed alias files under catalog/. Maps packages, SDK import fragments, hostnames, and match keys to canonical ExternalSystem ids.

URI: https://w3id.org/dataparade/ontology/catalog-schema

Name: dataparade_catalog_schema



## Classes

| Class | Description |
| --- | --- |
| [AliasBundle](AliasBundle.md) | Match surfaces |
| [ExternalSystemCatalogEntry](ExternalSystemCatalogEntry.md) | Rollup target for third-party detection |
| [PublicAliasCatalog](PublicAliasCatalog.md) | Root document for a catalog seed file |



## Slots

| Slot | Description |
| --- | --- |
| [aliases](aliases.md) |  |
| [canonical_name](canonical_name.md) |  |
| [category](category.md) |  |
| [entries](entries.md) |  |
| [hosts](hosts.md) | Hostname or registrable domain (no scheme) |
| [id](id.md) |  |
| [import_fragments](import_fragments.md) | Substrings matched against import/require statements |
| [keys](keys.md) | General match keys used by rollup (aligned with scanner matchKeys) |
| [packages](packages.md) | Package or module names (npm, PyPI, Composer, Maven coordinates) |
| [version](version.md) |  |


## Enumerations

| Enumeration | Description |
| --- | --- |
| [ExternalSystemCategory](ExternalSystemCategory.md) | Category for an external (out-of-scope) system |


## Types

| Type | Description |
| --- | --- |
| [Boolean](Boolean.md) | A binary (true or false) value |
| [Curie](Curie.md) | a compact URI |
| [Date](Date.md) | a date (year, month and day) in an idealized calendar |
| [DateOrDatetime](DateOrDatetime.md) | Either a date or a datetime |
| [Datetime](Datetime.md) | The combination of a date and time |
| [Decimal](Decimal.md) | A real number with arbitrary precision that conforms to the xsd:decimal speci... |
| [Double](Double.md) | A real number that conforms to the xsd:double specification |
| [Float](Float.md) | A real number that conforms to the xsd:float specification |
| [Integer](Integer.md) | An integer |
| [Jsonpath](Jsonpath.md) | A string encoding a JSON Path |
| [Jsonpointer](Jsonpointer.md) | A string encoding a JSON Pointer |
| [Ncname](Ncname.md) | Prefix part of CURIE |
| [Nodeidentifier](Nodeidentifier.md) | A URI, CURIE or BNODE that represents a node in a model |
| [Objectidentifier](Objectidentifier.md) | A URI or CURIE that represents an object in the model |
| [Sparqlpath](Sparqlpath.md) | A string encoding a SPARQL Property Path |
| [String](String.md) | A character string |
| [Time](Time.md) | A time object represents a (local) time of day, independent of any particular... |
| [Uri](Uri.md) | a complete URI |
| [Uriorcurie](Uriorcurie.md) | a URI or a CURIE |


## Subsets

| Subset | Description |
| --- | --- |
