---
search:
  boost: 5.0
---

# Slot: threat_agent_size 


_OWASP likelihood factor, threat agent size: how large the group of possible attackers is. Anchors: developers (2), system administrators (2), intranet users (4), partners (5), authenticated users (6), anonymous Internet users (9)._



<div data-search-exclude markdown="1">



URI: [dp:threat_agent_size](https://w3id.org/dataparade/ontology/threat_agent_size)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [RiskFactorRating](RiskFactorRating.md) |
| Domain Of | [RiskRating](RiskRating.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:threat_agent_size |
| native | dp:threat_agent_size |




## LinkML Source

<details>
```yaml
name: threat_agent_size
description: 'OWASP likelihood factor, threat agent size: how large the group of possible
  attackers is. Anchors: developers (2), system administrators (2), intranet users
  (4), partners (5), authenticated users (6), anonymous Internet users (9).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>