---
search:
  boost: 5.0
---

# Slot: factor_source 


_Where the score came from: scan or derived when a rule set it from code or diagram properties, interview when a person's answer set it (with answered_by), review when a person set it directly, agent when a model proposed it (then reviewer and reviewed_at are required). Required when factor_score is set._



<div data-search-exclude markdown="1">



URI: [dp:factor_source](https://w3id.org/dataparade/ontology/factor_source)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskFactorRating](RiskFactorRating.md) | The score of one OWASP factor on one RiskRating, and where it came from |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [FactSource](FactSource.md) |
| Domain Of | [RiskFactorRating](RiskFactorRating.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:factor_source |
| native | dp:factor_source |




## LinkML Source

<details>
```yaml
name: factor_source
description: 'Where the score came from: scan or derived when a rule set it from code
  or diagram properties, interview when a person''s answer set it (with answered_by),
  review when a person set it directly, agent when a model proposed it (then reviewer
  and reviewed_at are required). Required when factor_score is set.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskFactorRating
range: FactSource

```
</details></div>