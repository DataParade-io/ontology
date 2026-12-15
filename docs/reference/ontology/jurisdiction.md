---
search:
  boost: 5.0
---

# Slot: jurisdiction 


_Optional legal-jurisdiction grouping of a region boundary, as an uppercase code, for example EEA, EU, GB or US. DPV's legal extension uses the same codes (loc:EU). Consumers use it to tell a transfer inside one jurisdiction (DE to IE, both EEA) from one out of it. Only on region boundaries._



<div data-search-exclude markdown="1">



URI: [dp:jurisdiction](https://w3id.org/dataparade/ontology/jurisdiction)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Boundary](Boundary.md) |
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^[A-Z][A-Z0-9-]*$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:jurisdiction |
| native | dp:jurisdiction |
| close | dpv:hasJurisdiction |




## LinkML Source

<details>
```yaml
name: jurisdiction
description: Optional legal-jurisdiction grouping of a region boundary, as an uppercase
  code, for example EEA, EU, GB or US. DPV's legal extension uses the same codes (loc:EU).
  Consumers use it to tell a transfer inside one jurisdiction (DE to IE, both EEA)
  from one out of it. Only on region boundaries.
from_schema: https://w3id.org/dataparade/ontology
close_mappings:
- dpv:hasJurisdiction
rank: 1000
domain_of:
- Boundary
range: string
pattern: ^[A-Z][A-Z0-9-]*$

```
</details></div>