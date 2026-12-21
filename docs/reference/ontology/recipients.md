---
search:
  boost: 5.0
---

# Slot: recipients 


_The recipients of the assessed personal data and their GDPR roles._



<div data-search-exclude markdown="1">



URI: [dp:recipients](https://w3id.org/dataparade/ontology/recipients)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Dpia](Dpia.md) | A data protection impact assessment (GDPR Art |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Recipient](Recipient.md) |
| Domain Of | [Dpia](Dpia.md) |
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
| self | dp:recipients |
| native | dp:recipients |




## LinkML Source

<details>
```yaml
name: recipients
description: The recipients of the assessed personal data and their GDPR roles.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Dpia
range: Recipient
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>