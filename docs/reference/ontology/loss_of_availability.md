---
search:
  boost: 5.0
---

# Slot: loss_of_availability 


_OWASP technical impact factor, loss of availability: how much service could be lost and how vital it is. Anchors: minimal secondary services interrupted (1), minimal primary services interrupted (5), extensive secondary services interrupted (5), extensive primary services interrupted (7), all services completely lost (9)._



<div data-search-exclude markdown="1">



URI: [dp:loss_of_availability](https://w3id.org/dataparade/ontology/loss_of_availability)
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
| self | dp:loss_of_availability |
| native | dp:loss_of_availability |




## LinkML Source

<details>
```yaml
name: loss_of_availability
description: 'OWASP technical impact factor, loss of availability: how much service
  could be lost and how vital it is. Anchors: minimal secondary services interrupted
  (1), minimal primary services interrupted (5), extensive secondary services interrupted
  (5), extensive primary services interrupted (7), all services completely lost (9).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>