---
search:
  boost: 2.0
---


# Enum: MappingRelation 




_How a control relates to a framework criterion, as the SKOS mapping properties say it. Most references are related: the control helps meet the criterion._



<div data-search-exclude markdown="1">

URI: [dp:MappingRelation](https://w3id.org/dataparade/ontology/MappingRelation)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| related | skos:relatedMatch | The control helps meet the criterion but does not cover it alone |
| close | skos:closeMatch | The control and the criterion mean nearly the same thing |
| exact | skos:exactMatch | The control and the criterion mean the same thing |
| narrow | skos:narrowMatch | The control covers part of the criterion |
| broad | skos:broadMatch | The control covers the criterion and more |




## Slots

| Name | Description |
| ---  | --- |
| [mapping_relation](mapping_relation.md) | How the control relates to the criterion |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: MappingRelation
description: 'How a control relates to a framework criterion, as the SKOS mapping
  properties say it. Most references are related: the control helps meet the criterion.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  related:
    text: related
    description: The control helps meet the criterion but does not cover it alone.
    meaning: skos:relatedMatch
  close:
    text: close
    description: The control and the criterion mean nearly the same thing.
    meaning: skos:closeMatch
  exact:
    text: exact
    description: The control and the criterion mean the same thing.
    meaning: skos:exactMatch
  narrow:
    text: narrow
    description: The control covers part of the criterion.
    meaning: skos:narrowMatch
  broad:
    text: broad
    description: The control covers the criterion and more.
    meaning: skos:broadMatch

```
</details>

</div>