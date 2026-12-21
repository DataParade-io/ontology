---
search:
  boost: 0.5
---


# Enum: AnswerSource  <span style="color: red;"><strong> (DEPRECATED) </strong></span> 




_The activity that produced an answer in the knowledge base. Use FactSource._



<div data-search-exclude markdown="1">

URI: [dp:AnswerSource](https://w3id.org/dataparade/ontology/AnswerSource)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| interview | None | A developer-confirmed interview answer |
| review | None | A person's review decision about a scanned fact |













## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: AnswerSource
description: The activity that produced an answer in the knowledge base. Use FactSource.
deprecated: Replaced by FactSource in 0.9.0; answer_source now ranges over FactSource,
  which keeps interview and review and adds agent (DATAP-1037, covering DATAP-894's
  ai).
from_schema: https://w3id.org/dataparade/ontology
deprecated_element_has_exact_replacement: FactSource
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