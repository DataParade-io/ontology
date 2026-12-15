---
search:
  boost: 5.0
---

# Slot: loss_of_integrity 


_OWASP technical impact factor, loss of integrity: how much data could be corrupted and how badly. Anchors: minimal slightly corrupt data (1), minimal seriously corrupt data (3), extensive slightly corrupt data (5), extensive seriously corrupt data (7), all data totally corrupt (9)._



<div data-search-exclude markdown="1">



URI: [dp:loss_of_integrity](https://w3id.org/dataparade/ontology/loss_of_integrity)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [RiskFactorRating](RiskFactorRating.md) |
| Domain Of | [RiskRating](RiskRating.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:loss_of_integrity |
| native | dp:loss_of_integrity |




## LinkML Source

<details>
```yaml
name: loss_of_integrity
description: 'OWASP technical impact factor, loss of integrity: how much data could
  be corrupted and how badly. Anchors: minimal slightly corrupt data (1), minimal
  seriously corrupt data (3), extensive slightly corrupt data (5), extensive seriously
  corrupt data (7), all data totally corrupt (9).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>