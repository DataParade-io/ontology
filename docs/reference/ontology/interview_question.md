---
search:
  boost: 5.0
---

# Slot: interview_question 


_The question an interview asks to settle a LINDDUN threat that rules cannot evidence from code: unawareness and unintervenability (U), non-repudiation (Nr) or non-compliance (Nc). For example, whether people are told that their data reaches a vendor. Present only on such threats, whose threat_status is unknown. The scanner writes it as interviewQuestion._



<div data-search-exclude markdown="1">



URI: [dp:interview_question](https://w3id.org/dataparade/ontology/interview_question)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  no  |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |  yes  |
| [DpiaSlot](DpiaSlot.md) | The status of one DPIA slot (dpia_slot) on one element (asserts): unknown, wi... |  yes  |
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |  yes  |
| [SlotTemplate](SlotTemplate.md) | One slot an interview goal adds |  yes  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  yes  |
| [RiskFactorRating](RiskFactorRating.md) | The score of one OWASP factor on one RiskRating, and where it came from |  yes  |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  yes  |
| [PillarSlotTemplate](PillarSlotTemplate.md) | A design question of the Well-Architected goal: a slot template that belongs ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [LinddunThreat](LinddunThreat.md), [Boundary](Boundary.md), [DpiaSlot](DpiaSlot.md), [Control](Control.md), [SlotTemplate](SlotTemplate.md), [PillarAssessment](PillarAssessment.md), [RiskFactorRating](RiskFactorRating.md), [Question](Question.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:interview_question |
| native | dp:interview_question |




## LinkML Source

<details>
```yaml
name: interview_question
description: 'The question an interview asks to settle a LINDDUN threat that rules
  cannot evidence from code: unawareness and unintervenability (U), non-repudiation
  (Nr) or non-compliance (Nc). For example, whether people are told that their data
  reaches a vendor. Present only on such threats, whose threat_status is unknown.
  The scanner writes it as interviewQuestion.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- LinddunThreat
- Boundary
- DpiaSlot
- Control
- SlotTemplate
- PillarAssessment
- RiskFactorRating
- Question
range: string

```
</details></div>