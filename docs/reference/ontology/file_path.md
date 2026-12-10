---
search:
  boost: 5.0
---

# Slot: file_path 

<div data-search-exclude markdown="1">



URI: [dp:file_path](https://w3id.org/dataparade/ontology/file_path)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SourceRegion](SourceRegion.md) | A line range of one file in a source revision |  no  |
| [ControlEvidence](ControlEvidence.md) | One line of code that is evidence for a threat status: a control that mitigat... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [SourceRegion](SourceRegion.md), [ControlEvidence](ControlEvidence.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:file_path |
| native | dp:file_path |




## LinkML Source

<details>
```yaml
name: file_path
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- SourceRegion
- ControlEvidence
range: string

```
</details></div>