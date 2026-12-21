---
search:
  boost: 5.0
---

# Slot: reviewed_at 


_When reviewer approved the land (paired with reviewer)._



<div data-search-exclude markdown="1">



URI: [dp:reviewed_at](https://w3id.org/dataparade/ontology/reviewed_at)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [ThreatRecord](ThreatRecord.md) | The pattern STRIDE and LINDDUN threat records share: applies_to, element_shap... |  yes  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  no  |
| [RiskFactorRating](RiskFactorRating.md) | The score of one OWASP factor on one RiskRating, and where it came from |  yes  |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  yes  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Datetime](Datetime.md) |
| Domain Of | [Fact](Fact.md), [ThreatRecord](ThreatRecord.md), [PillarAssessment](PillarAssessment.md), [RiskFactorRating](RiskFactorRating.md), [ProposedAnswer](ProposedAnswer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:reviewed_at |
| native | dp:reviewed_at |




## LinkML Source

<details>
```yaml
name: reviewed_at
description: When reviewer approved the land (paired with reviewer).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Fact
- ThreatRecord
- PillarAssessment
- RiskFactorRating
- ProposedAnswer
range: datetime

```
</details></div>