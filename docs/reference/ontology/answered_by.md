---
search:
  boost: 5.0
---

# Slot: answered_by 


_The interview answer that set the score. Required when factor_source is interview._



<div data-search-exclude markdown="1">



URI: [dp:answered_by](https://w3id.org/dataparade/ontology/answered_by)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskFactorRating](RiskFactorRating.md) | The score of one OWASP factor on one RiskRating, and where it came from |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Answer](Answer.md) |
| Domain Of | [RiskFactorRating](RiskFactorRating.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:answered_by |
| native | dp:answered_by |




## LinkML Source

<details>
```yaml
name: answered_by
description: The interview answer that set the score. Required when factor_source
  is interview.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskFactorRating
range: Answer

```
</details></div>