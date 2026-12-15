---
search:
  boost: 5.0
---

# Slot: recipient 


_URI of the element that receives the data, such as an ExternalSystem._



<div data-search-exclude markdown="1">



URI: [dp:recipient](https://w3id.org/dataparade/ontology/recipient)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Recipient](Recipient.md) | One recipient of the assessed personal data (GDPR Art |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Recipient](Recipient.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:recipient |
| native | dp:recipient |
| exact | dpv:hasRecipient |




## LinkML Source

<details>
```yaml
name: recipient
description: URI of the element that receives the data, such as an ExternalSystem.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- dpv:hasRecipient
rank: 1000
domain_of:
- Recipient
range: uriorcurie
required: true

```
</details></div>