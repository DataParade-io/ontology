---
search:
  boost: 5.0
---

# Slot: answers_question 


_The question a proposal or an answer is for. In questions.json the proposals and the answer are nested in the question; here they point at it._



<div data-search-exclude markdown="1">



URI: [dp:answers_question](https://w3id.org/dataparade/ontology/answers_question)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Question](Question.md) |
| Domain Of | [Answer](Answer.md), [ProposedAnswer](ProposedAnswer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:answers_question |
| native | dp:answers_question |




## LinkML Source

<details>
```yaml
name: answers_question
description: The question a proposal or an answer is for. In questions.json the proposals
  and the answer are nested in the question; here they point at it.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Answer
- ProposedAnswer
range: Question

```
</details></div>