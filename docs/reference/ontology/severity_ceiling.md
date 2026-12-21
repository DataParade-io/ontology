---
search:
  boost: 5.0
---

# Slot: severity_ceiling 


_The severity if every unknown factor scored 9: the most severe the threat can be once all factors are known. Equal to severity when severity is present._



<div data-search-exclude markdown="1">



URI: [dp:severity_ceiling](https://w3id.org/dataparade/ontology/severity_ceiling)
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
| self | dp:severity_ceiling |
| native | dp:severity_ceiling |




## LinkML Source

<details>
```yaml
name: severity_ceiling
description: 'The severity if every unknown factor scored 9: the most severe the threat
  can be once all factors are known. Equal to severity when severity is present.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: OwaspSeverity

```
</details></div>