---
search:
  boost: 2.0
---


# Enum: RecipientRole 




_GDPR role of a recipient of personal data._



<div data-search-exclude markdown="1">

URI: [dp:RecipientRole](https://w3id.org/dataparade/ontology/RecipientRole)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| controller | dpv:DataController | Decides the purposes and means of its own processing of the data it receives ... |
| joint_controller | dpv:JointDataControllers | Decides the purposes and means together with the organisation doing the DPIA ... |
| processor | dpv:DataProcessor | Processes the data on behalf of the controller, under an Art |
| sub_processor | dpv:DataSubProcessor | A processor that a processor engaged, with the controller's authorisation (Ar... |
| third_party | dpv:ThirdParty | Neither controller nor processor, nor a person under their direct authority (... |
| public_authority | dpv:Authority | A public authority, such as a regulator or a tax office, that receives data u... |




## Slots

| Name | Description |
| ---  | --- |
| [recipient_role](recipient_role.md) | The recipient's GDPR role |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: RecipientRole
description: GDPR role of a recipient of personal data.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  controller:
    text: controller
    description: Decides the purposes and means of its own processing of the data
      it receives (Art. 4(7)).
    meaning: dpv:DataController
  joint_controller:
    text: joint_controller
    description: Decides the purposes and means together with the organisation doing
      the DPIA (Art. 26).
    meaning: dpv:JointDataControllers
  processor:
    text: processor
    description: Processes the data on behalf of the controller, under an Art. 28
      agreement (Art. 4(8)).
    meaning: dpv:DataProcessor
  sub_processor:
    text: sub_processor
    description: A processor that a processor engaged, with the controller's authorisation
      (Art. 28(2) and (4)).
    meaning: dpv:DataSubProcessor
  third_party:
    text: third_party
    description: Neither controller nor processor, nor a person under their direct
      authority (Art. 4(10)).
    meaning: dpv:ThirdParty
  public_authority:
    text: public_authority
    description: A public authority, such as a regulator or a tax office, that receives
      data under the law.
    meaning: dpv:Authority

```
</details>

</div>