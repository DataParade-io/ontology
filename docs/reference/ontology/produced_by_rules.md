---
search:
  boost: 5.0
---

# Slot: produced_by_rules 


_The scanner rules that produced this fact. Optional and multivalued, because facts with the same identity_key found by several rules are merged into one fact. The catalog hash on the ScanRun stays the plan for the whole run; this slot adds the rule-level plan. In W3C PROV this is the prov:hadPlan of the qualified association of the ScanRun that generated the fact, given as a direct link on the fact. It is a shortcut, so the slot maps with broad_mappings and does not use prov:hadPlan as slot_uri (that property has prov:Association as its domain)._



<div data-search-exclude markdown="1">



URI: [dp:produced_by_rules](https://w3id.org/dataparade/ontology/produced_by_rules)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Rule](Rule.md) |
| Domain Of | [ScanFact](ScanFact.md) |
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
| self | dp:produced_by_rules |
| native | dp:produced_by_rules |
| broad | prov:hadPlan |




## LinkML Source

<details>
```yaml
name: produced_by_rules
description: The scanner rules that produced this fact. Optional and multivalued,
  because facts with the same identity_key found by several rules are merged into
  one fact. The catalog hash on the ScanRun stays the plan for the whole run; this
  slot adds the rule-level plan. In W3C PROV this is the prov:hadPlan of the qualified
  association of the ScanRun that generated the fact, given as a direct link on the
  fact. It is a shortcut, so the slot maps with broad_mappings and does not use prov:hadPlan
  as slot_uri (that property has prov:Association as its domain).
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:hadPlan
rank: 1000
domain_of:
- ScanFact
range: Rule
multivalued: true

```
</details></div>