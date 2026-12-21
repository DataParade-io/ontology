---
search:
  boost: 5.0
---

# Slot: impact_basis 


_Which impact factors the impact uses: business when the four business factors are known, otherwise technical, as OWASP recommends. Required with impact_score._



<div data-search-exclude markdown="1">



URI: [dp:impact_basis](https://w3id.org/dataparade/ontology/impact_basis)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ImpactBasis](ImpactBasis.md) |
| Domain Of | [RiskRating](RiskRating.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:impact_basis |
| native | dp:impact_basis |




## LinkML Source

<details>
```yaml
name: impact_basis
description: 'Which impact factors the impact uses: business when the four business
  factors are known, otherwise technical, as OWASP recommends. Required with impact_score.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: ImpactBasis

```
</details></div>