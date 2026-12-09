---
search:
  boost: 2.0
---


# Enum: AnswerSource 




_The activity that produced an answer in the knowledge base._



<div data-search-exclude markdown="1">

URI: [dp:AnswerSource](https://w3id.org/dataparade/ontology/AnswerSource)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| interview | None | A developer-confirmed interview answer |
| review | None | A person's review decision about a scanned fact |




## Slots

| Name | Description |
| ---  | --- |
| [answer_source](answer_source.md) |  |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: AnswerSource
description: The activity that produced an answer in the knowledge base.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  interview:
    text: interview
    description: A developer-confirmed interview answer.
  review:
    text: review
    description: A person's review decision about a scanned fact.

```
</details>

</div>