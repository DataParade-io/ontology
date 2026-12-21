---
search:
  boost: 5.0
---

# Slot: supersedes 


_Prior Fact this assertion replaces. Use for audit; no silent overwrite or source retcon._



<div data-search-exclude markdown="1">



URI: [dp:supersedes](https://w3id.org/dataparade/ontology/supersedes)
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
| Range | [Fact](Fact.md) |
| Domain Of | [Fact](Fact.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:supersedes |
| native | dp:supersedes |
| exact | prov:wasRevisionOf |




## LinkML Source

<details>
```yaml
name: supersedes
description: Prior Fact this assertion replaces. Use for audit; no silent overwrite
  or source retcon.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- prov:wasRevisionOf
rank: 1000
domain_of:
- Fact
range: Fact

```
</details></div>