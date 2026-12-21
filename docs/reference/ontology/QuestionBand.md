---
search:
  boost: 2.0
---


# Enum: QuestionBand 




_The priority band of a Question._



<div data-search-exclude markdown="1">

URI: [dp:QuestionBand](https://w3id.org/dataparade/ontology/QuestionBand)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| high | None | At or near the top priority of the ranked list |
| medium | None | Between the high and the low band |
| low | None | Well below the top priority |




## Slots

| Name | Description |
| ---  | --- |
| [ask_priority_band](ask_priority_band.md) | The band of ask_priority (high, medium, low) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: QuestionBand
description: The priority band of a Question.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  high:
    text: high
    description: At or near the top priority of the ranked list.
  medium:
    text: medium
    description: Between the high and the low band.
  low:
    text: low
    description: Well below the top priority.

```
</details>

</div>