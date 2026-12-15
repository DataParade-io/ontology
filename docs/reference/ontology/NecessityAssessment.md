---
search:
  boost: 2.0
---


# Enum: NecessityAssessment 




_Conclusion of a DPIA's necessity and proportionality assessment._



<div data-search-exclude markdown="1">

URI: [dp:NecessityAssessment](https://w3id.org/dataparade/ontology/NecessityAssessment)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| necessary_and_proportionate | None | The processing is necessary for its purposes, and limited to what they need |
| not_proportionate | None | The processing is necessary, but takes more data, keeps it longer or shares i... |
| not_necessary | None | The purposes can be met without this processing, or with clearly less intrusi... |




## Slots

| Name | Description |
| ---  | --- |
| [necessity_assessment](necessity_assessment.md) | The conclusion of the necessity and proportionality assessment (Art |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: NecessityAssessment
description: Conclusion of a DPIA's necessity and proportionality assessment.
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- dpv:Necessity
rank: 1000
permissible_values:
  necessary_and_proportionate:
    text: necessary_and_proportionate
    description: The processing is necessary for its purposes, and limited to what
      they need.
  not_proportionate:
    text: not_proportionate
    description: The processing is necessary, but takes more data, keeps it longer
      or shares it more widely than the purposes need. A risk to mitigate, often a
      LINDDUN data disclosure (Dd) threat.
  not_necessary:
    text: not_necessary
    description: The purposes can be met without this processing, or with clearly
      less intrusive processing.

```
</details>

</div>