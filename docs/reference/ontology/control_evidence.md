---
search:
  boost: 5.0
---

# Slot: control_evidence 


_The code lines that set the status. Empty when the status is unknown. The scanner keeps at most six lines._



<div data-search-exclude markdown="1">



URI: [dp:control_evidence](https://w3id.org/dataparade/ontology/control_evidence)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  no  |
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ControlEvidence](ControlEvidence.md) |
| Domain Of | [Threat](Threat.md), [LinddunThreat](LinddunThreat.md), [Control](Control.md) |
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
| self | dp:control_evidence |
| native | dp:control_evidence |




## LinkML Source

<details>
```yaml
name: control_evidence
description: The code lines that set the status. Empty when the status is unknown.
  The scanner keeps at most six lines.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Threat
- LinddunThreat
- Control
range: ControlEvidence
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>