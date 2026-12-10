---
search:
  boost: 5.0
---

# Slot: status_rule 


_The status rule that set a mitigated or open status. Absent when the status is unknown. It is also one of the produced_by_rules._



<div data-search-exclude markdown="1">



URI: [dp:status_rule](https://w3id.org/dataparade/ontology/status_rule)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Rule](Rule.md) |
| Domain Of | [Threat](Threat.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:status_rule |
| native | dp:status_rule |




## LinkML Source

<details>
```yaml
name: status_rule
description: The status rule that set a mitigated or open status. Absent when the
  status is unknown. It is also one of the produced_by_rules.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Threat
range: Rule

```
</details></div>