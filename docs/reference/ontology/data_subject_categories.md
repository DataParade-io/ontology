---
search:
  boost: 5.0
---

# Slot: data_subject_categories 


_Whose personal data this processing concerns._



<div data-search-exclude markdown="1">



URI: [dp:data_subject_categories](https://w3id.org/dataparade/ontology/data_subject_categories)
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
| Range | [DataSubjectCategory](DataSubjectCategory.md) |
| Domain Of | [PersonalDataProcessing](PersonalDataProcessing.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:data_subject_categories |
| native | dp:data_subject_categories |
| exact | dpv:hasDataSubject |




## LinkML Source

<details>
```yaml
name: data_subject_categories
description: Whose personal data this processing concerns.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- dpv:hasDataSubject
rank: 1000
domain_of:
- PersonalDataProcessing
range: DataSubjectCategory
multivalued: true

```
</details></div>