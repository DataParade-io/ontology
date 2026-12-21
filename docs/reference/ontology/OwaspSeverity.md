---
search:
  boost: 2.0
---


# Enum: OwaspSeverity 




_Overall risk severity from the OWASP matrix of likelihood level and impact level. Impact low gives note, low or medium for likelihood low, medium or high; impact medium gives low, medium or high; impact high gives medium, high or critical. Values are ordered from least to most severe._



<div data-search-exclude markdown="1">

URI: [dp:OwaspSeverity](https://w3id.org/dataparade/ontology/OwaspSeverity)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| note | None | Likelihood low and impact low |
| low | None | Likelihood medium and impact low, or likelihood low and impact medium |
| medium | None | Likelihood high and impact low, both medium, or likelihood low and impact hig... |
| high | None | Likelihood high and impact medium, or likelihood medium and impact high |
| critical | None | Likelihood high and impact high |




## Slots

| Name | Description |
| ---  | --- |
| [severity](severity.md) | Overall risk severity from the OWASP matrix of likelihood_level and impact_le... |
| [severity_floor](severity_floor.md) | The severity if every unknown factor scored 0: the least severe the threat ca... |
| [severity_ceiling](severity_ceiling.md) | The severity if every unknown factor scored 9: the most severe the threat can... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: OwaspSeverity
description: Overall risk severity from the OWASP matrix of likelihood level and impact
  level. Impact low gives note, low or medium for likelihood low, medium or high;
  impact medium gives low, medium or high; impact high gives medium, high or critical.
  Values are ordered from least to most severe.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  note:
    text: note
    description: Likelihood low and impact low. OWASP's lowest severity, below low.
  low:
    text: low
    description: Likelihood medium and impact low, or likelihood low and impact medium.
  medium:
    text: medium
    description: Likelihood high and impact low, both medium, or likelihood low and
      impact high.
  high:
    text: high
    description: Likelihood high and impact medium, or likelihood medium and impact
      high.
  critical:
    text: critical
    description: Likelihood high and impact high.

```
</details>

</div>