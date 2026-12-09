# DataCategory vocabulary

Kinds of data on privacy/data-flow edges. Every value is a W3C Data Privacy Vocabulary (DPV 2.3) concept: core DPV (dpv:), the DPV-PD personal-data extension (pd:), or a finer DataParade concept beneath one of them (dpx:). The values and their hierarchy are generated from the DataParade scanner taxonomy (patterns/personal-data-taxonomy.yaml) by the monorepo script scripts/data-categories/generate-data-category-catalog.mjs; do not edit them by hand.

URI: https://w3id.org/dataparade/ontology/taxonomy/data-category

Name: dataparade_data_category



## Classes

| Class | Description |
| --- | --- |



## Slots

| Slot | Description |
| --- | --- |


## Enumerations

| Enumeration | Description |
| --- | --- |
| [DataCategory](DataCategory.md) | Kind of data moving on a sends_data_to edge, as a DPV, DPV-PD or dpx concept |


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
