---
search:
  boost: 5.0
---

# Slot: retention_duration 


_The kind of limit on how long the recipient keeps the data: transient, a fixed period, until an event or date, indefinite, or indeterminate._



<div data-search-exclude markdown="1">



URI: [dp:retention_duration](https://w3id.org/dataparade/ontology/retention_duration)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [PersonalDataProcessing](PersonalDataProcessing.md) | The GDPR facts about one processing operation that a DPIA and a record of pro... |  no  |
| [SendsDataTo](SendsDataTo.md) | Data/privacy flow from source to target |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [RetentionDuration](RetentionDuration.md) |
| Domain Of | [PersonalDataProcessing](PersonalDataProcessing.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:retention_duration |
| native | dp:retention_duration |
| related | dpv:hasStorageCondition |




## LinkML Source

<details>
```yaml
name: retention_duration
description: 'The kind of limit on how long the recipient keeps the data: transient,
  a fixed period, until an event or date, indefinite, or indeterminate.'
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- dpv:hasStorageCondition
rank: 1000
domain_of:
- PersonalDataProcessing
range: RetentionDuration

```
</details></div>