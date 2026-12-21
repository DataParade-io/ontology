---
search:
  boost: 5.0
---

# Slot: brief_sha 


_Full SHA of the brief pin when asserted under an interview skill/brief._



<div data-search-exclude markdown="1">



URI: [dp:brief_sha](https://w3id.org/dataparade/ontology/brief_sha)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [InterviewBrief](InterviewBrief.md) | The knowledge base snapshot an interview question was asked from |  no  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Fact](Fact.md), [InterviewBrief](InterviewBrief.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:brief_sha |
| native | dp:brief_sha |




## LinkML Source

<details>
```yaml
name: brief_sha
description: Full SHA of the brief pin when asserted under an interview skill/brief.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Fact
- InterviewBrief
range: string

```
</details></div>