---
search:
  boost: 5.0
---

# Slot: ask_priority 


_The current priority of the question in the ranked list: higher is asked sooner. Recomputed by kb next after every scan and answer; absent for an answered or dismissed question. Named ask_priority to keep it apart from the OWASP question_priority of a risk factor, which measures how far an answer could move a severity. The rank itself, the rank history, the signals and the reranker decisions are not modelled, and hand rankings are an evaluation file, not ontology terms (see the decision note)._



<div data-search-exclude markdown="1">



URI: [dp:ask_priority](https://w3id.org/dataparade/ontology/ask_priority)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [Question](Question.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ask_priority |
| native | dp:ask_priority |




## LinkML Source

<details>
```yaml
name: ask_priority
description: 'The current priority of the question in the ranked list: higher is asked
  sooner. Recomputed by kb next after every scan and answer; absent for an answered
  or dismissed question. Named ask_priority to keep it apart from the OWASP question_priority
  of a risk factor, which measures how far an answer could move a severity. The rank
  itself, the rank history, the signals and the reranker decisions are not modelled,
  and hand rankings are an evaluation file, not ontology terms (see the decision note).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Question
range: float

```
</details></div>