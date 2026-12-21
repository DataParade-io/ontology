---
search:
  boost: 5.0
---

# Slot: retention_period 


_How long the data is kept, as an ISO 8601 duration, for example P90D or P6Y. Required when retention_duration is fixed_period; with until_event it is the time kept after the event._



<div data-search-exclude markdown="1">



URI: [dp:retention_period](https://w3id.org/dataparade/ontology/retention_period)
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
| Range | [String](String.md) |
| Domain Of | [PersonalDataProcessing](PersonalDataProcessing.md) |
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^P(\d+Y)?(\d+M)?(\d+W)?(\d+D)?(T(\d+H)?(\d+M)?(\d+S)?)?$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:retention_period |
| native | dp:retention_period |
| related | dpv:hasDuration |




## LinkML Source

<details>
```yaml
name: retention_period
description: How long the data is kept, as an ISO 8601 duration, for example P90D
  or P6Y. Required when retention_duration is fixed_period; with until_event it is
  the time kept after the event.
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- dpv:hasDuration
rank: 1000
domain_of:
- PersonalDataProcessing
range: string
pattern: ^P(\d+Y)?(\d+M)?(\d+W)?(\d+D)?(T(\d+H)?(\d+M)?(\d+S)?)?$

```
</details></div>