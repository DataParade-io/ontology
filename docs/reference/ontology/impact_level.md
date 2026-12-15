---
search:
  boost: 5.0
---

# Slot: impact_level 


_Level of the impact: low below 3, medium below 6, high from 6. Present when it is determined, as for likelihood_level._



<div data-search-exclude markdown="1">



URI: [dp:impact_level](https://w3id.org/dataparade/ontology/impact_level)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [OwaspLevel](OwaspLevel.md) |
| Domain Of | [RiskRating](RiskRating.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:impact_level |
| native | dp:impact_level |




## LinkML Source

<details>
```yaml
name: impact_level
description: 'Level of the impact: low below 3, medium below 6, high from 6. Present
  when it is determined, as for likelihood_level.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: OwaspLevel

```
</details></div>