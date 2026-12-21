---
search:
  boost: 5.0
---

# Slot: generated_at_time 

<div data-search-exclude markdown="1">



URI: [prov:generatedAtTime](http://www.w3.org/ns/prov#generatedAtTime)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Answer](Answer.md) | An answer about a fact, as answers |  no  |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Datetime](Datetime.md) |
| Domain Of | [Answer](Answer.md), [RiskRating](RiskRating.md) |
| Slot URI | [prov:generatedAtTime](http://www.w3.org/ns/prov#generatedAtTime) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | prov:generatedAtTime |
| native | dp:generated_at_time |




## LinkML Source

<details>
```yaml
name: generated_at_time
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
slot_uri: prov:generatedAtTime
domain_of:
- Answer
- RiskRating
range: datetime

```
</details></div>