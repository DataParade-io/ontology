---
search:
  boost: 2.0
---


# Enum: DpiaSlotName 




_The slots of the DPIA interview goal. Each names the ontology slots that hold its value and the element they are on. A goal skill (cli/skills/dpia/, DATAP-1062) declares its slot templates with these names._



<div data-search-exclude markdown="1">

URI: [dp:DpiaSlotName](https://w3id.org/dataparade/ontology/DpiaSlotName)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| purpose | None | Why the flow exists (Art |
| data_categories | None | What personal data the flow carries |
| data_subject_categories | None | Whose data the flow carries |
| lawful_basis | None | The Art |
| special_category_condition | None | The Art |
| retention | None | How long the recipient keeps the data |
| transfer | None | Whether the flow sends data to a third country, and under which mechanism |
| recipients | None | Who receives the data, and in which GDPR role |
| necessity | None | Whether the processing is necessary and proportionate (Art |
| risks | None | The risks to data subjects (Art |
| mitigations | None | The measures that address the risks (Art |




## Slots

| Name | Description |
| ---  | --- |
| [dpia_slot](dpia_slot.md) | Which DPIA slot this status is for |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: DpiaSlotName
description: The slots of the DPIA interview goal. Each names the ontology slots that
  hold its value and the element they are on. A goal skill (cli/skills/dpia/, DATAP-1062)
  declares its slot templates with these names.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  purpose:
    text: purpose
    description: Why the flow exists (Art. 35(7)(a)). The purpose slot of a sends_data_to
      edge.
  data_categories:
    text: data_categories
    description: What personal data the flow carries. The data_categories slot of
      a sends_data_to edge.
  data_subject_categories:
    text: data_subject_categories
    description: Whose data the flow carries. The data_subject_categories slot of
      a sends_data_to edge.
  lawful_basis:
    text: lawful_basis
    description: The Art. 6 lawful basis of the flow. The lawful_basis slot of a sends_data_to
      edge.
  special_category_condition:
    text: special_category_condition
    description: The Art. 9(2) condition of a flow that carries special category data.
      The special_category_condition slot of a sends_data_to edge; not applicable
      when the flow carries none.
  retention:
    text: retention
    description: How long the recipient keeps the data. The retention_duration, retention_period,
      retention_trigger and retention_policy slots of a sends_data_to edge.
  transfer:
    text: transfer
    description: Whether the flow sends data to a third country, and under which mechanism.
      The third_country and transfer_mechanism slots of a sends_data_to edge; not
      applicable when the flow stays in the EEA.
  recipients:
    text: recipients
    description: Who receives the data, and in which GDPR role. The recipients slot
      of a Dpia.
  necessity:
    text: necessity
    description: Whether the processing is necessary and proportionate (Art. 35(7)(b)).
      The necessity_assessment and necessity_justification slots of a Dpia.
  risks:
    text: risks
    description: The risks to data subjects (Art. 35(7)(c)), as LINDDUN and STRIDE
      threat records. The risks slot of a Dpia.
  mitigations:
    text: mitigations
    description: The measures that address the risks (Art. 35(7)(d)). The mitigations
      slot of a Dpia.

```
</details>

</div>