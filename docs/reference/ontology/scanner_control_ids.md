---
search:
  boost: 5.0
---

# Slot: scanner_control_ids 


_The scanner's control ids that are evidence of this control, as written in ControlEvidence.control_id, for example tls or auth:signed_request._



<div data-search-exclude markdown="1">



URI: [dp:scanner_control_ids](https://w3id.org/dataparade/ontology/scanner_control_ids)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Control](Control.md) |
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
| self | dp:scanner_control_ids |
| native | dp:scanner_control_ids |




## LinkML Source

<details>
```yaml
name: scanner_control_ids
description: The scanner's control ids that are evidence of this control, as written
  in ControlEvidence.control_id, for example tls or auth:signed_request.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Control
range: string
multivalued: true

```
</details></div>