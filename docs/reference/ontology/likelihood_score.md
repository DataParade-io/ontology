---
search:
  boost: 5.0
---

# Slot: likelihood_score 


_Mean of the eight likelihood factor scores. Present only when all eight are known._



<div data-search-exclude markdown="1">



URI: [dp:likelihood_score](https://w3id.org/dataparade/ontology/likelihood_score)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [RiskRating](RiskRating.md) |
### Value Constraints

| Property | Value |
| --- | --- |
| Minimum Value | 0 |
| Maximum Value | 9 |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:likelihood_score |
| native | dp:likelihood_score |




## LinkML Source

<details>
```yaml
name: likelihood_score
description: Mean of the eight likelihood factor scores. Present only when all eight
  are known.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: float
minimum_value: 0
maximum_value: 9

```
</details></div>