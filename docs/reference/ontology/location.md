---
search:
  boost: 5.0
---

# Slot: location 


_Optional file, span, resource, or event locator._



<div data-search-exclude markdown="1">



URI: [dp:location](https://w3id.org/dataparade/ontology/location)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [Finding](Finding.md) | Security-event record, OCSF-shaped or OCSF-compatible (GuardDuty, Security La... |  no  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Fact](Fact.md), [Finding](Finding.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:location |
| native | dp:location |
| related | prov:atLocation |




## LinkML Source

<details>
```yaml
name: location
description: Optional file, span, resource, or event locator.
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- prov:atLocation
rank: 1000
domain_of:
- Fact
- Finding
range: string

```
</details></div>