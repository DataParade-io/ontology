---
search:
  boost: 5.0
---

# Slot: in_scope 


_The confirmed scope of this System, in plain text, for example which repositories or services it covers. A System with in_scope is the focus of the system-context diagram; leave it out until the scope is confirmed. Was a boolean until 0.9.0; dataparade-cli and knowledge base records always held text (interview slot shape D2). Text, not a flag (DATAP-1037; decided by the lead on the owner's delegation (2026-12-15): kept, because scope is often partial (e.g. one sub-application))._



<div data-search-exclude markdown="1">



URI: [dp:in_scope](https://w3id.org/dataparade/ontology/in_scope)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [System](System.md) | A software system |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [System](System.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:in_scope |
| native | dp:in_scope |




## LinkML Source

<details>
```yaml
name: in_scope
description: 'The confirmed scope of this System, in plain text, for example which
  repositories or services it covers. A System with in_scope is the focus of the system-context
  diagram; leave it out until the scope is confirmed. Was a boolean until 0.9.0; dataparade-cli
  and knowledge base records always held text (interview slot shape D2). Text, not
  a flag (DATAP-1037; decided by the lead on the owner''s delegation (2026-12-15):
  kept, because scope is often partial (e.g. one sub-application)).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- System
range: string

```
</details></div>