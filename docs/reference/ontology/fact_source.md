---
search:
  boost: 5.0
---

# Slot: fact_source 


_The source of the Facts this activity generates._



<div data-search-exclude markdown="1">



URI: [dp:fact_source](https://w3id.org/dataparade/ontology/fact_source)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ScanRun](ScanRun.md) | One run of the DataParade scanner over a source revision |  no  |
| [CloudObservation](CloudObservation.md) | An observation of cloud infrastructure through a provider API |  no  |
| [DerivationRun](DerivationRun.md) | A run of deterministic rules over the properties already on a diagram, for ex... |  no  |
| [AgentSession](AgentSession.md) | A model's work proposing property values for elements or flows |  no  |
| [InterviewSession](InterviewSession.md) | The interview that produced a developer-confirmed answer |  no  |
| [ReviewSession](ReviewSession.md) | A person's review of graph facts: a decision about a scanned fact or an agent... |  no  |
| [InferenceRun](InferenceRun.md) | DataParade's own AI inference over the output of a scan: a model proposes val... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [FactSource](FactSource.md) |
| Domain Of | [ScanRun](ScanRun.md), [CloudObservation](CloudObservation.md), [DerivationRun](DerivationRun.md), [AgentSession](AgentSession.md), [InterviewSession](InterviewSession.md), [ReviewSession](ReviewSession.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:fact_source |
| native | dp:fact_source |




## LinkML Source

<details>
```yaml
name: fact_source
description: The source of the Facts this activity generates.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ScanRun
- CloudObservation
- DerivationRun
- AgentSession
- InterviewSession
- ReviewSession
range: FactSource

```
</details></div>