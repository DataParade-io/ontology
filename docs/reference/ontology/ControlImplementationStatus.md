---
search:
  boost: 2.0
---


# Enum: ControlImplementationStatus 




_The implementation status of a control. Every control starts as unknown; evidence or a person's answer moves it. No evidence never sets not_implemented._



<div data-search-exclude markdown="1">

URI: [dp:ControlImplementationStatus](https://w3id.org/dataparade/ontology/ControlImplementationStatus)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| unknown | None | No evidence either way yet |
| implemented | None | The evidence shows the control in place for everything it covers |
| partially_implemented | None | The evidence shows the control in place for some of what it covers, for examp... |
| planned | None | A person said the control is not in place yet but is planned |
| not_implemented | None | Evidence or a person's answer shows the control is not in place, for example ... |
| not_applicable | None | A person decided the control does not apply to this system, for example physi... |




## Slots

| Name | Description |
| ---  | --- |
| [implementation_status](implementation_status.md) | How far the control is implemented, as far as the evidence shows |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ControlImplementationStatus
description: The implementation status of a control. Every control starts as unknown;
  evidence or a person's answer moves it. No evidence never sets not_implemented.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  unknown:
    text: unknown
    description: No evidence either way yet. This does not mean the control is missing.
      A control with this status carries the interview question that would settle
      it.
  implemented:
    text: implemented
    description: The evidence shows the control in place for everything it covers.
  partially_implemented:
    text: partially_implemented
    description: The evidence shows the control in place for some of what it covers,
      for example encryption at rest on one data store but not another.
  planned:
    text: planned
    description: A person said the control is not in place yet but is planned.
  not_implemented:
    text: not_implemented
    description: Evidence or a person's answer shows the control is not in place,
      for example a data store with encryption turned off.
  not_applicable:
    text: not_applicable
    description: A person decided the control does not apply to this system, for example
      physical access controls for a team with no premises.

```
</details>

</div>