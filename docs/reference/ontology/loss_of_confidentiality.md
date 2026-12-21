---
search:
  boost: 5.0
---

# Slot: loss_of_confidentiality 


_OWASP technical impact factor, loss of confidentiality: how much data could be disclosed and how sensitive it is. Anchors: minimal non-sensitive data disclosed (2), minimal critical data disclosed (6), extensive non-sensitive data disclosed (6), extensive critical data disclosed (7), all data disclosed (9)._



<div data-search-exclude markdown="1">



URI: [dp:loss_of_confidentiality](https://w3id.org/dataparade/ontology/loss_of_confidentiality)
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
| self | dp:loss_of_confidentiality |
| native | dp:loss_of_confidentiality |




## LinkML Source

<details>
```yaml
name: loss_of_confidentiality
description: 'OWASP technical impact factor, loss of confidentiality: how much data
  could be disclosed and how sensitive it is. Anchors: minimal non-sensitive data
  disclosed (2), minimal critical data disclosed (6), extensive non-sensitive data
  disclosed (6), extensive critical data disclosed (7), all data disclosed (9).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>