---
search:
  boost: 5.0
---

# Slot: threat_agent_motive 


_OWASP likelihood factor, threat agent motive: how motivated the attackers are to find and exploit the weakness. Anchors: low or no reward (1), possible reward (4), high reward (9)._



<div data-search-exclude markdown="1">



URI: [dp:threat_agent_motive](https://w3id.org/dataparade/ontology/threat_agent_motive)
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
| self | dp:threat_agent_motive |
| native | dp:threat_agent_motive |




## LinkML Source

<details>
```yaml
name: threat_agent_motive
description: 'OWASP likelihood factor, threat agent motive: how motivated the attackers
  are to find and exploit the weakness. Anchors: low or no reward (1), possible reward
  (4), high reward (9).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>