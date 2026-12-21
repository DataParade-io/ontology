---
search:
  boost: 5.0
---

# Slot: likelihood_level 


_Level of the likelihood: low below 3, medium below 6, high from 6. Present when it is determined: when likelihood_score is, or when every possible score of the unknown likelihood factors gives the same level._



<div data-search-exclude markdown="1">



URI: [dp:likelihood_level](https://w3id.org/dataparade/ontology/likelihood_level)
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
| self | dp:likelihood_level |
| native | dp:likelihood_level |




## LinkML Source

<details>
```yaml
name: likelihood_level
description: 'Level of the likelihood: low below 3, medium below 6, high from 6. Present
  when it is determined: when likelihood_score is, or when every possible score of
  the unknown likelihood factors gives the same level.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: OwaspLevel

```
</details></div>