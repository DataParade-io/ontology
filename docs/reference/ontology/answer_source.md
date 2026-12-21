---
search:
  boost: 5.0
---

# Slot: answer_source 


_The source of an answer. Answers use interview, review or agent (ai is a deprecated alias of agent); scan and cloud values are deterministic facts and stay in facts.json. An agent answer is a proposal until a person accepts it._



<div data-search-exclude markdown="1">



URI: [dp:answer_source](https://w3id.org/dataparade/ontology/answer_source)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Answer](Answer.md) | An answer about a fact, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [FactSource](FactSource.md) |
| Domain Of | [Answer](Answer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:answer_source |
| native | dp:answer_source |




## LinkML Source

<details>
```yaml
name: answer_source
description: The source of an answer. Answers use interview, review or agent (ai is
  a deprecated alias of agent); scan and cloud values are deterministic facts and
  stay in facts.json. An agent answer is a proposal until a person accepts it.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Answer
range: FactSource

```
</details></div>