---
search:
  boost: 5.0
---

# Slot: was_informed_by 


_Activities whose output this activity used, such as the ScanRun an InferenceRun read._



<div data-search-exclude markdown="1">



URI: [prov:wasInformedBy](http://www.w3.org/ns/prov#wasInformedBy)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [InferenceRun](InferenceRun.md) | DataParade's own AI inference over the output of a scan: a model proposes val... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [InferenceRun](InferenceRun.md) |
| Slot URI | [prov:wasInformedBy](http://www.w3.org/ns/prov#wasInformedBy) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | prov:wasInformedBy |
| native | dp:was_informed_by |




## LinkML Source

<details>
```yaml
name: was_informed_by
description: Activities whose output this activity used, such as the ScanRun an InferenceRun
  read.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
slot_uri: prov:wasInformedBy
domain_of:
- InferenceRun
range: uriorcurie
multivalued: true

```
</details></div>