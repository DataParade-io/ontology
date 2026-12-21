---
search:
  boost: 2.0
---


# Enum: OwaspLevel 




_Level of an OWASP likelihood or impact score (the mean of its factors, 0 to 9)._



<div data-search-exclude markdown="1">

URI: [dp:OwaspLevel](https://w3id.org/dataparade/ontology/OwaspLevel)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| low | None | Score from 0 up to, but not including, 3 |
| medium | None | Score from 3 up to, but not including, 6 |
| high | None | Score from 6 to 9 |




## Slots

| Name | Description |
| ---  | --- |
| [likelihood_level](likelihood_level.md) | Level of the likelihood: low below 3, medium below 6, high from 6 |
| [impact_level](impact_level.md) | Level of the impact: low below 3, medium below 6, high from 6 |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: OwaspLevel
description: Level of an OWASP likelihood or impact score (the mean of its factors,
  0 to 9).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  low:
    text: low
    description: Score from 0 up to, but not including, 3.
  medium:
    text: medium
    description: Score from 3 up to, but not including, 6.
  high:
    text: high
    description: Score from 6 to 9.

```
</details>

</div>