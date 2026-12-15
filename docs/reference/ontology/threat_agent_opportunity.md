---
search:
  boost: 5.0
---

# Slot: threat_agent_opportunity 


_OWASP likelihood factor, threat agent opportunity: what resources and access the attackers need. Anchors: full access or expensive resources required (0), special access or resources required (4), some access or resources required (7), no access or resources required (9)._



<div data-search-exclude markdown="1">



URI: [dp:threat_agent_opportunity](https://w3id.org/dataparade/ontology/threat_agent_opportunity)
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
| self | dp:threat_agent_opportunity |
| native | dp:threat_agent_opportunity |




## LinkML Source

<details>
```yaml
name: threat_agent_opportunity
description: 'OWASP likelihood factor, threat agent opportunity: what resources and
  access the attackers need. Anchors: full access or expensive resources required
  (0), special access or resources required (4), some access or resources required
  (7), no access or resources required (9).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- RiskRating
range: RiskFactorRating
inlined: true

```
</details></div>