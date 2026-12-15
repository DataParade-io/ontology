---
search:
  boost: 5.0
---

# Slot: intrusion_detection 


_OWASP likelihood factor, intrusion detection: how likely an exploit is to be detected. Anchors: active detection in application (1), logged and reviewed (3), logged without review (8), not logged (9)._



<div data-search-exclude markdown="1">



URI: [dp:intrusion_detection](https://w3id.org/dataparade/ontology/intrusion_detection)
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
| self | dp:intrusion_detection |
| native | dp:intrusion_detection |




## LinkML Source

<details>
```yaml
name: intrusion_detection
description: 'OWASP likelihood factor, intrusion detection: how likely an exploit
  is to be detected. Anchors: active detection in application (1), logged and reviewed
  (3), logged without review (8), not logged (9).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>