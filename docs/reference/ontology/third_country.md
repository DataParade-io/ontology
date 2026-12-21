---
search:
  boost: 5.0
---

# Slot: third_country 


_The country outside the EEA that the data is transferred to, as an ISO 3166-1 alpha-2 code, for example US. Leave it out when the flow stays in the EEA._



<div data-search-exclude markdown="1">



URI: [dp:third_country](https://w3id.org/dataparade/ontology/third_country)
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
| Regex Pattern | `^[A-Z]{2}$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:third_country |
| native | dp:third_country |
| related | dpv:hasThirdCountry |




## LinkML Source

<details>
```yaml
name: third_country
description: The country outside the EEA that the data is transferred to, as an ISO
  3166-1 alpha-2 code, for example US. Leave it out when the flow stays in the EEA.
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- dpv:hasThirdCountry
rank: 1000
domain_of:
- PersonalDataProcessing
range: string
pattern: ^[A-Z]{2}$

```
</details></div>