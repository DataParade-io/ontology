---
search:
  boost: 2.0
---


# Enum: MeasureType 




_Kind of measure that mitigates a privacy risk._



<div data-search-exclude markdown="1">

URI: [dp:MeasureType](https://w3id.org/dataparade/ontology/MeasureType)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| technical | dpv:TechnicalMeasure | A measure in the system itself, such as encryption, pseudonymisation or acces... |
| organisational | dpv:OrganisationalMeasure | A measure in how the organisation works, such as a policy, training or a revi... |
| legal | dpv:LegalMeasure | A legal measure, such as a processing agreement, standard contractual clauses... |
| physical | dpv:PhysicalMeasure | A physical measure, such as locked rooms or secure disposal of hardware |




## Slots

| Name | Description |
| ---  | --- |
| [measure_type](measure_type.md) | Whether the measure is technical, organisational, legal or physical |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: MeasureType
description: Kind of measure that mitigates a privacy risk.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  technical:
    text: technical
    description: A measure in the system itself, such as encryption, pseudonymisation
      or access control.
    meaning: dpv:TechnicalMeasure
  organisational:
    text: organisational
    description: A measure in how the organisation works, such as a policy, training
      or a review process.
    meaning: dpv:OrganisationalMeasure
  legal:
    text: legal
    description: A legal measure, such as a processing agreement, standard contractual
      clauses or a consent record.
    meaning: dpv:LegalMeasure
  physical:
    text: physical
    description: A physical measure, such as locked rooms or secure disposal of hardware.
    meaning: dpv:PhysicalMeasure

```
</details>

</div>