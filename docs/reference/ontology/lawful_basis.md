---
search:
  boost: 5.0
---

# Slot: lawful_basis 


_The GDPR Art. 6(1) lawful basis of this processing._



<div data-search-exclude markdown="1">



URI: [dp:lawful_basis](https://w3id.org/dataparade/ontology/lawful_basis)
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
| Range | [LawfulBasis](LawfulBasis.md) |
| Domain Of | [PersonalDataProcessing](PersonalDataProcessing.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:lawful_basis |
| native | dp:lawful_basis |
| exact | dpv:hasLegalBasis |




## LinkML Source

<details>
```yaml
name: lawful_basis
description: The GDPR Art. 6(1) lawful basis of this processing.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- dpv:hasLegalBasis
rank: 1000
domain_of:
- PersonalDataProcessing
range: LawfulBasis

```
</details></div>