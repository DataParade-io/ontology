---
search:
  boost: 5.0
---

# Slot: non_compliance_exposure 


_OWASP business impact factor, non-compliance: how much exposure to regulatory or contractual non-compliance an exploit introduces. Not the LINDDUN non-compliance (Nc) category, which is a kind of threat. Anchors: minor violation (2), clear violation (5), high profile violation (7)._



<div data-search-exclude markdown="1">



URI: [dp:non_compliance_exposure](https://w3id.org/dataparade/ontology/non_compliance_exposure)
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
| self | dp:non_compliance_exposure |
| native | dp:non_compliance_exposure |




## LinkML Source

<details>
```yaml
name: non_compliance_exposure
description: 'OWASP business impact factor, non-compliance: how much exposure to regulatory
  or contractual non-compliance an exploit introduces. Not the LINDDUN non-compliance
  (Nc) category, which is a kind of threat. Anchors: minor violation (2), clear violation
  (5), high profile violation (7).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>