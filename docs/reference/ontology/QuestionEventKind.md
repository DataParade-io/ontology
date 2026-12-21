---
search:
  boost: 2.0
---


# Enum: QuestionEventKind 




_The kind of a QuestionEvent._



<div data-search-exclude markdown="1">

URI: [dp:QuestionEventKind](https://w3id.org/dataparade/ontology/QuestionEventKind)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| created | None | The question first appeared, raised by a rule or by an agent's proposal |
| proposed | None | An agent filed a ProposedAnswer |
| accepted | None | A person accepted a ProposedAnswer |
| rejected | None | A person rejected a ProposedAnswer |
| withdrawn | None | The proposer took a pending ProposedAnswer back |
| answered | None | A person answered the question, by accepting a proposal or directly |
| reopened | None | An answered question is open again, because the scan no longer shows the answ... |
| dismissed | None | A person decided the question needs no answer |




## Slots

| Name | Description |
| ---  | --- |
| [event_kind](event_kind.md) | What happened |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: QuestionEventKind
description: The kind of a QuestionEvent.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  created:
    text: created
    description: The question first appeared, raised by a rule or by an agent's proposal.
  proposed:
    text: proposed
    description: An agent filed a ProposedAnswer.
  accepted:
    text: accepted
    description: A person accepted a ProposedAnswer. The Answer follows in an answered
      event.
  rejected:
    text: rejected
    description: A person rejected a ProposedAnswer.
  withdrawn:
    text: withdrawn
    description: The proposer took a pending ProposedAnswer back.
  answered:
    text: answered
    description: A person answered the question, by accepting a proposal or directly.
      Names the Answers.
  reopened:
    text: reopened
    description: An answered question is open again, because the scan no longer shows
      the answer or a person asked it again.
  dismissed:
    text: dismissed
    description: A person decided the question needs no answer.

```
</details>

</div>