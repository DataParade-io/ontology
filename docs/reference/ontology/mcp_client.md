---
search:
  boost: 5.0
---

# Slot: mcp_client 


_The MCP client (assistant) that ran an AgentSession, for example its product name._



<div data-search-exclude markdown="1">



URI: [dp:mcp_client](https://w3id.org/dataparade/ontology/mcp_client)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AgentSession](AgentSession.md) | A model's work proposing property values for elements or flows |  no  |
| [InferenceRun](InferenceRun.md) | DataParade's own AI inference over the output of a scan: a model proposes val... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [AgentSession](AgentSession.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:mcp_client |
| native | dp:mcp_client |




## LinkML Source

<details>
```yaml
name: mcp_client
description: The MCP client (assistant) that ran an AgentSession, for example its
  product name.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- AgentSession
range: string

```
</details></div>