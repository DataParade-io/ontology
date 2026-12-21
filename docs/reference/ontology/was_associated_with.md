---
search:
  boost: 5.0
---

# Slot: was_associated_with 


_SoftwareAgent or PersonAgent._



<div data-search-exclude markdown="1">



URI: [prov:wasAssociatedWith](http://www.w3.org/ns/prov#wasAssociatedWith)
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
| [QuestionEvent](QuestionEvent.md) | One step in the life of a question or of one of its proposals: created, propo... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [ProvenanceActivity](ProvenanceActivity.md) |
| Slot URI | [prov:wasAssociatedWith](http://www.w3.org/ns/prov#wasAssociatedWith) |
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
| self | prov:wasAssociatedWith |
| native | dp:was_associated_with |




## LinkML Source

<details>
```yaml
name: was_associated_with
description: SoftwareAgent or PersonAgent.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
slot_uri: prov:wasAssociatedWith
domain_of:
- ProvenanceActivity
range: uriorcurie
multivalued: true

```
</details></div>