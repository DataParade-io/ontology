---
search:
  boost: 5.0
---

# Slot: started_at_time 

<div data-search-exclude markdown="1">



URI: [prov:startedAtTime](http://www.w3.org/ns/prov#startedAtTime)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProvenanceActivity](ProvenanceActivity.md) | Something that happened over time and produced or changed graph facts |  no  |
| [ScanRun](ScanRun.md) | One run of the DataParade scanner over a source revision |  no  |
| [CloudObservation](CloudObservation.md) | An observation of cloud infrastructure through a provider API |  no  |
| [DerivationRun](DerivationRun.md) | A run of deterministic rules over the properties already on a diagram, for ex... |  no  |
| [AgentSession](AgentSession.md) | A model's work proposing property values for elements or flows |  no  |
| [InferenceRun](InferenceRun.md) | DataParade's own AI inference over the output of a scan: a model proposes val... |  no  |
| [InterviewSession](InterviewSession.md) | The interview that produced a developer-confirmed answer |  no  |
| [ReviewSession](ReviewSession.md) | A person's review of graph facts: a decision about a scanned fact or an agent... |  no  |
| [QuestionEvent](QuestionEvent.md) | One step in the life of a question or of one of its proposals: created, propo... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Datetime](Datetime.md) |
| Domain Of | [ProvenanceActivity](ProvenanceActivity.md) |
| Slot URI | [prov:startedAtTime](http://www.w3.org/ns/prov#startedAtTime) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | prov:startedAtTime |
| native | dp:started_at_time |




## LinkML Source

<details>
```yaml
name: started_at_time
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
slot_uri: prov:startedAtTime
domain_of:
- ProvenanceActivity
range: datetime

```
</details></div>