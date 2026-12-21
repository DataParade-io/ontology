---
search:
  boost: 2.0
---


# Enum: QuestionStatus 




_Status of one Question._



<div data-search-exclude markdown="1">

URI: [dp:QuestionStatus](https://w3id.org/dataparade/ontology/QuestionStatus)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| open | None | Nobody has answered the question and no proposal waits for review |
| proposed | None | At least one ProposedAnswer is pending: an agent proposed a value and no pers... |
| answered | None | A person answered it, directly or by accepting a proposal |
| dismissed | None | A person decided the question does not need an answer |




## Slots

| Name | Description |
| ---  | --- |
| [question_status](question_status.md) | Open, proposed, answered or dismissed |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: QuestionStatus
description: Status of one Question.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  open:
    text: open
    description: Nobody has answered the question and no proposal waits for review.
  proposed:
    text: proposed
    description: 'At least one ProposedAnswer is pending: an agent proposed a value
      and no person has accepted or rejected it. The question is still unanswered.'
  answered:
    text: answered
    description: A person answered it, directly or by accepting a proposal. The Answer
      and the Facts it created are linked to the question.
  dismissed:
    text: dismissed
    description: A person decided the question does not need an answer. A dismissed
      question is kept as provenance and is not asked again unless it is reopened.

```
</details>

</div>