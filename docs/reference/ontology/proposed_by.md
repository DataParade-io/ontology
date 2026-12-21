---
search:
  boost: 5.0
---

# Slot: proposed_by 


_The SoftwareAgent that proposed: the model or tool, named in its label (for example the model name and the assistant). questions.json proposed_by is a string; the app has the OAuth client (mcp_client_id) or the API key. A broad match of prov:wasAttributedTo._



<div data-search-exclude markdown="1">



URI: [dp:proposed_by](https://w3id.org/dataparade/ontology/proposed_by)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [ProposedAnswer](ProposedAnswer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:proposed_by |
| native | dp:proposed_by |
| broad | prov:wasAttributedTo |




## LinkML Source

<details>
```yaml
name: proposed_by
description: 'The SoftwareAgent that proposed: the model or tool, named in its label
  (for example the model name and the assistant). questions.json proposed_by is a
  string; the app has the OAuth client (mcp_client_id) or the API key. A broad match
  of prov:wasAttributedTo.'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:wasAttributedTo
rank: 1000
domain_of:
- ProposedAnswer
range: uriorcurie

```
</details></div>