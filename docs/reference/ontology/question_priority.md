---
search:
  boost: 5.0
---

# Slot: question_priority 


_How far answering this unknown factor could move the overall severity, in steps of OwaspSeverity (note, low, medium, high, critical): the largest number of steps between the severity with this factor scored 0 and with it scored 9, taken over every possible score (0 to 9) of the other unknown factors, with the rating's impact_basis kept. 0 means no answer to this question can change the severity, whatever the other answers are. Computed by the producer; higher is more worth asking. Only on unknown factors. Not a hand-ranking (DATAP-1061). With OWASP's plain means one factor moves its group's mean by at most 9/4, which crosses at most one level boundary, so the value is 0 or 1; the range allows up to 4 so that weighted factors would still fit._



<div data-search-exclude markdown="1">



URI: [dp:question_priority](https://w3id.org/dataparade/ontology/question_priority)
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
| Maximum Value | 4 |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:question_priority |
| native | dp:question_priority |




## LinkML Source

<details>
```yaml
name: question_priority
description: 'How far answering this unknown factor could move the overall severity,
  in steps of OwaspSeverity (note, low, medium, high, critical): the largest number
  of steps between the severity with this factor scored 0 and with it scored 9, taken
  over every possible score (0 to 9) of the other unknown factors, with the rating''s
  impact_basis kept. 0 means no answer to this question can change the severity, whatever
  the other answers are. Computed by the producer; higher is more worth asking. Only
  on unknown factors. Not a hand-ranking (DATAP-1061). With OWASP''s plain means one
  factor moves its group''s mean by at most 9/4, which crosses at most one level boundary,
  so the value is 0 or 1; the range allows up to 4 so that weighted factors would
  still fit.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskFactorRating
range: integer
minimum_value: 0
maximum_value: 4

```
</details></div>