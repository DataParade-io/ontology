---
search:
  boost: 5.0
---

# Slot: asserted_at 


_When the assertion was made or observed._



<div data-search-exclude markdown="1">



URI: [dp:asserted_at](https://w3id.org/dataparade/ontology/asserted_at)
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
| Range | [Datetime](Datetime.md) |
| Domain Of | [Fact](Fact.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:asserted_at |
| native | dp:asserted_at |
| exact | prov:generatedAtTime |




## LinkML Source

<details>
```yaml
name: asserted_at
description: When the assertion was made or observed.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- prov:generatedAtTime
rank: 1000
domain_of:
- Fact
range: datetime
required: true

```
</details></div>