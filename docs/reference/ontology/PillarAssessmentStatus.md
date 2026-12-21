---
search:
  boost: 2.0
---


# Enum: PillarAssessmentStatus 




_Whether a workload follows a Well-Architected practice. unknown means nobody has evidence either way; met, gap and not_applicable are the known statuses._



<div data-search-exclude markdown="1">

URI: [dp:PillarAssessmentStatus](https://w3id.org/dataparade/ontology/PillarAssessmentStatus)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| unknown | None | No evidence either way, so the interview still has to ask |
| met | None | Evidence shows the workload follows the practice |
| gap | None | Evidence shows the workload does not follow the practice, or follows it only ... |
| not_applicable | None | Evidence shows the practice does not apply to this workload, for example back... |




## Slots

| Name | Description |
| ---  | --- |
| [assessment_status](assessment_status.md) | Whether the workload follows the practice: unknown until evidence sets met, g... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: PillarAssessmentStatus
description: Whether a workload follows a Well-Architected practice. unknown means
  nobody has evidence either way; met, gap and not_applicable are the known statuses.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  unknown:
    text: unknown
    description: No evidence either way, so the interview still has to ask. This does
      not mean the practice is missing.
  met:
    text: met
    description: Evidence shows the workload follows the practice.
  gap:
    text: gap
    description: Evidence shows the workload does not follow the practice, or follows
      it only in part.
  not_applicable:
    text: not_applicable
    description: Evidence shows the practice does not apply to this workload, for
      example backups for a workload that stores no data.

```
</details>

</div>