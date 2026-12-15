---
search:
  boost: 5.0
---

# Slot: retention_trigger 


_The event or date that ends retention, in plain text or as an ISO 8601 date, for example "account closure" or 2027-12-31. Required when retention_duration is until_event or until_date._



<div data-search-exclude markdown="1">



URI: [dp:retention_trigger](https://w3id.org/dataparade/ontology/retention_trigger)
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










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:retention_trigger |
| native | dp:retention_trigger |




## LinkML Source

<details>
```yaml
name: retention_trigger
description: The event or date that ends retention, in plain text or as an ISO 8601
  date, for example "account closure" or 2027-12-31. Required when retention_duration
  is until_event or until_date.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- PersonalDataProcessing
range: string

```
</details></div>