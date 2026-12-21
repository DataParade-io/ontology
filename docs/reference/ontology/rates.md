---
search:
  boost: 5.0
---

# Slot: rates 


_The STRIDE Threat or LinddunThreat this rating is for._



<div data-search-exclude markdown="1">



URI: [dp:rates](https://w3id.org/dataparade/ontology/rates)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md)&nbsp;or&nbsp;<br />[Threat](Threat.md)&nbsp;or&nbsp;<br />[LinddunThreat](LinddunThreat.md) |
| Domain Of | [RiskRating](RiskRating.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


<details>
<summary>Expressions & Logic</summary>
#### Any Of

Value must satisfy at least one of:
- AnonymousSlotExpression({'range': 'Threat'})
- AnonymousSlotExpression({'range': 'LinddunThreat'})

</details>











## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:rates |
| native | dp:rates |




## LinkML Source

<details>
```yaml
name: rates
description: The STRIDE Threat or LinddunThreat this rating is for.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: string
required: true
any_of:
- range: Threat
- range: LinddunThreat

```
</details></div>