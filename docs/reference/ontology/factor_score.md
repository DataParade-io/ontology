---
search:
  boost: 5.0
---

# Slot: factor_score 


_The factor's OWASP score, 0 to 9. Absent means unknown: nobody has scored the factor yet. Unknown is not 0._



<div data-search-exclude markdown="1">



URI: [dp:factor_score](https://w3id.org/dataparade/ontology/factor_score)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskFactorRating](RiskFactorRating.md) | The score of one OWASP factor on one RiskRating, and where it came from |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Integer](Integer.md) |
| Domain Of | [RiskFactorRating](RiskFactorRating.md) |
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
| self | dp:factor_score |
| native | dp:factor_score |




## LinkML Source

<details>
```yaml
name: factor_score
description: 'The factor''s OWASP score, 0 to 9. Absent means unknown: nobody has
  scored the factor yet. Unknown is not 0.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskFactorRating
range: integer
minimum_value: 0
maximum_value: 9

```
</details></div>