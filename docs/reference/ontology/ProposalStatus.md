---
search:
  boost: 2.0
---


# Enum: ProposalStatus 




_Status of one ProposedAnswer._



<div data-search-exclude markdown="1">

URI: [dp:ProposalStatus](https://w3id.org/dataparade/ontology/ProposalStatus)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| pending | None | Filed and waiting for a person to review it |
| accepted | None | A person accepted it |
| rejected | None | A person rejected it |
| withdrawn | None | The agent retracted its own proposal before a person reviewed it |




## Slots

| Name | Description |
| ---  | --- |
| [proposal_status](proposal_status.md) | Pending, accepted, rejected or withdrawn |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ProposalStatus
description: Status of one ProposedAnswer.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  pending:
    text: pending
    description: Filed and waiting for a person to review it. Changes nothing in the
      graph.
  accepted:
    text: accepted
    description: A person accepted it. An Answer links to the proposal (accepted_proposal)
      and the Facts that Answer created have source agent. Needs reviewer and reviewed_at.
  rejected:
    text: rejected
    description: A person rejected it. The question stays open. Needs reviewer and
      reviewed_at.
  withdrawn:
    text: withdrawn
    description: The agent retracted its own proposal before a person reviewed it.
      Neither questions.json nor the app writes this status yet (see the decision
      note).

```
</details>

</div>