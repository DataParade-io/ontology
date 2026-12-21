---
search:
  boost: 2.0
---


# Enum: QuestionKind 




_The kind of a Question._



<div data-search-exclude markdown="1">

URI: [dp:QuestionKind](https://w3id.org/dataparade/ontology/QuestionKind)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| general_context | None | A standard high-level question about the business, the organization or the pu... |
| element_property | None | The value of one property of one element or flow (for example the purpose of ... |
| flow_categories | None | Which categories of data a data flow carries, asked because the scanner found... |
| threat | None | The interview question that settles a threat record the rules cannot evidence... |
| other | None | A question that fits none of the other kinds, such as a follow-up question a ... |




## Slots

| Name | Description |
| ---  | --- |
| [question_kind](question_kind.md) | The kind of question: general_context, element_property, flow_categories, thr... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: QuestionKind
description: The kind of a Question.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  general_context:
    text: general_context
    description: A standard high-level question about the business, the organization
      or the purpose of the system, asked about the whole system (for example "What
      does this system do?"). Raised by the interview goal skill, before the specific
      questions.
  element_property:
    text: element_property
    description: The value of one property of one element or flow (for example the
      purpose of a flow, or the authentication method of a component). Includes the
      implicit question an agent answers when it proposes a property value over MCP
      (record_discovery).
  flow_categories:
    text: flow_categories
    description: Which categories of data a data flow carries, asked because the scanner
      found few (one category ranks high, two lower). A special case of element_property,
      kept apart because the rule that raises it ranks it.
  threat:
    text: threat
    description: The interview question that settles a threat record the rules cannot
      evidence from code, such as a LINDDUN U, Nr or Nc threat.
  other:
    text: other
    description: A question that fits none of the other kinds, such as a follow-up
      question a model chose.

```
</details>

</div>