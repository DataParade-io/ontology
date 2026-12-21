---
search:
  boost: 5.0
---

# Slot: severity 


_Overall risk severity from the OWASP matrix of likelihood_level and impact_level. Present when both levels are present, and then required to follow the matrix. Absent while unknown factors could still change it; see severity_floor and severity_ceiling._



<div data-search-exclude markdown="1">



URI: [dp:severity](https://w3id.org/dataparade/ontology/severity)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [OwaspSeverity](OwaspSeverity.md) |
| Domain Of | [RiskRating](RiskRating.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:severity |
| native | dp:severity |




## LinkML Source

<details>
```yaml
name: severity
description: Overall risk severity from the OWASP matrix of likelihood_level and impact_level.
  Present when both levels are present, and then required to follow the matrix. Absent
  while unknown factors could still change it; see severity_floor and severity_ceiling.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: OwaspSeverity

```
</details></div>