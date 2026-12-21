---
search:
  boost: 5.0
---

# Slot: control_id 


_The id of the control the line shows, for example tls or plaintext_http. For authentication evidence the id is auth: followed by the kind, for example auth:signed_request._



<div data-search-exclude markdown="1">



URI: [dp:control_id](https://w3id.org/dataparade/ontology/control_id)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ControlEvidence](ControlEvidence.md) | One line of code that is evidence for a threat status: a control that mitigat... |  no  |
| [Mitigation](Mitigation.md) | One measure that addresses DPIA risks (Art |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ControlEvidence](ControlEvidence.md), [Mitigation](Mitigation.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:control_id |
| native | dp:control_id |




## LinkML Source

<details>
```yaml
name: control_id
description: 'The id of the control the line shows, for example tls or plaintext_http.
  For authentication evidence the id is auth: followed by the kind, for example auth:signed_request.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ControlEvidence
- Mitigation
range: string

```
</details></div>