---
search:
  boost: 5.0
---

# Slot: special_category_condition 


_The GDPR Art. 9(2) condition for processing the special category data on this flow, in addition to its lawful_basis. Only for flows that carry special category data._



<div data-search-exclude markdown="1">



URI: [dp:special_category_condition](https://w3id.org/dataparade/ontology/special_category_condition)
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
| Range | [SpecialCategoryCondition](SpecialCategoryCondition.md) |
| Domain Of | [PersonalDataProcessing](PersonalDataProcessing.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:special_category_condition |
| native | dp:special_category_condition |
| broad | dpv:hasLegalBasis |




## LinkML Source

<details>
```yaml
name: special_category_condition
description: The GDPR Art. 9(2) condition for processing the special category data
  on this flow, in addition to its lawful_basis. Only for flows that carry special
  category data.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- dpv:hasLegalBasis
rank: 1000
domain_of:
- PersonalDataProcessing
range: SpecialCategoryCondition

```
</details></div>