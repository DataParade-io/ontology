---
search:
  boost: 5.0
---

# Slot: threat_agent_skill_level 


_OWASP likelihood factor, threat agent skill level: how technically skilled the attackers are. Anchors: no technical skills (1), some technical skills (3), advanced computer user (5), network and programming skills (6), security penetration skills (9)._



<div data-search-exclude markdown="1">



URI: [dp:threat_agent_skill_level](https://w3id.org/dataparade/ontology/threat_agent_skill_level)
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
| self | dp:threat_agent_skill_level |
| native | dp:threat_agent_skill_level |




## LinkML Source

<details>
```yaml
name: threat_agent_skill_level
description: 'OWASP likelihood factor, threat agent skill level: how technically skilled
  the attackers are. Anchors: no technical skills (1), some technical skills (3),
  advanced computer user (5), network and programming skills (6), security penetration
  skills (9).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>