---
search:
  boost: 5.0
---

# Slot: transfer_mechanism 


_The GDPR Chapter V mechanism for the transfer to third_country, or none._



<div data-search-exclude markdown="1">



URI: [dp:transfer_mechanism](https://w3id.org/dataparade/ontology/transfer_mechanism)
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
| Range | [TransferMechanism](TransferMechanism.md) |
| Domain Of | [PersonalDataProcessing](PersonalDataProcessing.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:transfer_mechanism |
| native | dp:transfer_mechanism |
| broad | dpv:hasLegalBasis |




## LinkML Source

<details>
```yaml
name: transfer_mechanism
description: The GDPR Chapter V mechanism for the transfer to third_country, or none.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- dpv:hasLegalBasis
rank: 1000
domain_of:
- PersonalDataProcessing
range: TransferMechanism

```
</details></div>