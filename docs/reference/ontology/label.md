---
search:
  boost: 5.0
---

# Slot: label 

<div data-search-exclude markdown="1">



URI: [rdfs:label](http://www.w3.org/2000/01/rdf-schema#label)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProvenanceActivity](ProvenanceActivity.md) | Something that happened over time and produced or changed graph facts |  no  |
| [SoftwareAgent](SoftwareAgent.md) | Software that ran an activity, such as dataparade-cli, AI inference or a codi... |  no  |
| [PersonAgent](PersonAgent.md) | A person who gave or confirmed an answer |  no  |
| [ProvenanceEntity](ProvenanceEntity.md) | A thing whose provenance DataParade records |  no  |
| [SlotTemplate](SlotTemplate.md) | One slot an interview goal adds |  no  |
| [WellArchitectedPractice](WellArchitectedPractice.md) | A cloud-neutral best practice that belongs to one pillar, for example "define... |  yes  |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  no  |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  no  |
| [Dpia](Dpia.md) | A data protection impact assessment (GDPR Art |  no  |
| [ScanRun](ScanRun.md) | One run of the DataParade scanner over a source revision |  no  |
| [CloudObservation](CloudObservation.md) | An observation of cloud infrastructure through a provider API |  no  |
| [DerivationRun](DerivationRun.md) | A run of deterministic rules over the properties already on a diagram, for ex... |  no  |
| [AgentSession](AgentSession.md) | A model's work proposing property values for elements or flows |  no  |
| [InferenceRun](InferenceRun.md) | DataParade's own AI inference over the output of a scan: a model proposes val... |  no  |
| [InterviewSession](InterviewSession.md) | The interview that produced a developer-confirmed answer |  no  |
| [ReviewSession](ReviewSession.md) | A person's review of graph facts: a decision about a scanned fact or an agent... |  no  |
| [SourceRevision](SourceRevision.md) | The code a scan read: a Git commit, or a working copy when the folder is not ... |  no  |
| [SourceRegion](SourceRegion.md) | A line range of one file in a source revision |  no  |
| [ScanConfiguration](ScanConfiguration.md) | The scan settings that change the output, identified by their hash |  no  |
| [PatternCatalog](PatternCatalog.md) | The scanner's pattern catalog, identified by its hash |  no  |
| [Rule](Rule.md) | One scanner rule, for example data-action/collect-geolocation-js |  no  |
| [InterviewBrief](InterviewBrief.md) | The knowledge base snapshot an interview question was asked from |  no  |
| [InterviewSkill](InterviewSkill.md) | The interview skill contract |  no  |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |
| [PillarSlotTemplate](PillarSlotTemplate.md) | A design question of the Well-Architected goal: a slot template that belongs ... |  no  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  no  |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |
| [QuestionEvent](QuestionEvent.md) | One step in the life of a question or of one of its proposals: created, propo... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ProvenanceActivity](ProvenanceActivity.md), [SoftwareAgent](SoftwareAgent.md), [PersonAgent](PersonAgent.md), [ProvenanceEntity](ProvenanceEntity.md), [SlotTemplate](SlotTemplate.md), [WellArchitectedPractice](WellArchitectedPractice.md), [Question](Question.md), [ProposedAnswer](ProposedAnswer.md) |
| Slot URI | [rdfs:label](http://www.w3.org/2000/01/rdf-schema#label) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | rdfs:label |
| native | dp:label |




## LinkML Source

<details>
```yaml
name: label
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
slot_uri: rdfs:label
domain_of:
- ProvenanceActivity
- SoftwareAgent
- PersonAgent
- ProvenanceEntity
- SlotTemplate
- WellArchitectedPractice
- Question
- ProposedAnswer
range: string

```
</details></div>