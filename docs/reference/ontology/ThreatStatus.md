---
search:
  boost: 2.0
---


# Enum: ThreatStatus 




_The status the scanner rules give a threat. Every threat starts as unknown; control evidence in code sets mitigated or open. No evidence never sets open._



<div data-search-exclude markdown="1">

URI: [dp:ThreatStatus](https://w3id.org/dataparade/ontology/ThreatStatus)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| unknown | None | The scanner found no evidence either way |
| mitigated | None | The scanner found code that is a control for this threat, such as TLS or a re... |
| open | None | The scanner found code that weakens a control for this threat, such as plain ... |




## Slots

| Name | Description |
| ---  | --- |
| [threat_status](threat_status.md) | The status the rules gave this threat: unknown, or mitigated or open when evi... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ThreatStatus
description: The status the scanner rules give a threat. Every threat starts as unknown;
  control evidence in code sets mitigated or open. No evidence never sets open.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  unknown:
    text: unknown
    description: The scanner found no evidence either way. This does not mean the
      threat is absent or that the element is safe.
  mitigated:
    text: mitigated
    description: The scanner found code that is a control for this threat, such as
      TLS or a request timeout.
  open:
    text: open
    description: The scanner found code that weakens a control for this threat, such
      as plain HTTP or a disabled certificate check.

```
</details>

</div>