---
search:
  boost: 5.0
---

# Slot: applies_to 


_The component or data flow this threat is about._



<div data-search-exclude markdown="1">



URI: [dp:applies_to](https://w3id.org/dataparade/ontology/applies_to)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ThreatRecord](ThreatRecord.md) | The pattern STRIDE and LINDDUN threat records share: applies_to, element_shap... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  yes  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md)&nbsp;or&nbsp;<br />[ComponentFact](ComponentFact.md)&nbsp;or&nbsp;<br />[DataFlowFact](DataFlowFact.md) |
| Domain Of | [ThreatRecord](ThreatRecord.md) |
<details>
<summary>Expressions & Logic</summary>
#### Any Of

Value must satisfy at least one of:
- AnonymousSlotExpression({'range': 'ComponentFact'})
- AnonymousSlotExpression({'range': 'DataFlowFact'})

</details>











## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:applies_to |
| native | dp:applies_to |




## LinkML Source

<details>
```yaml
name: applies_to
description: The component or data flow this threat is about.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ThreatRecord
range: string
any_of:
- range: ComponentFact
- range: DataFlowFact

```
</details></div>