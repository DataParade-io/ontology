---
search:
  boost: 5.0
---

# Slot: provenance_method 


_How the value is known: read_from_code, inferred, ambiguous, name_matched or confirmed_by_person (DATAP-1059). Optional. Source says who or what produced the Fact; method says how sure we are of each step that supports it. Not specific to Fact, so other records can reuse it._



<div data-search-exclude markdown="1">



URI: [dp:provenance_method](https://w3id.org/dataparade/ontology/provenance_method)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ProvenanceMethod](ProvenanceMethod.md) |
| Domain Of | [Fact](Fact.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:provenance_method |
| native | dp:provenance_method |




## LinkML Source

<details>
```yaml
name: provenance_method
description: 'How the value is known: read_from_code, inferred, ambiguous, name_matched
  or confirmed_by_person (DATAP-1059). Optional. Source says who or what produced
  the Fact; method says how sure we are of each step that supports it. Not specific
  to Fact, so other records can reuse it.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Fact
range: ProvenanceMethod

```
</details></div>