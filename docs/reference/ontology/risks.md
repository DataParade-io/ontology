---
search:
  boost: 5.0
---

# Slot: risks 


_The risks to data subjects that the DPIA weighs, as the ids of threat records (ThreatRecord): LINDDUN threats for privacy, STRIDE threats for security. A threat's triage_status says what a person decided about it. Ids rather than ThreatRecord references because the STRIDE Threat is a Fact, and Fact has no identifier in the resolved schema (privacy.yaml re-declares NamedThing without id), so a reference to it does not validate._



<div data-search-exclude markdown="1">



URI: [dp:risks](https://w3id.org/dataparade/ontology/risks)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Dpia](Dpia.md) | A data protection impact assessment (GDPR Art |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Dpia](Dpia.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:risks |
| native | dp:risks |
| related | dpv:hasRisk |




## LinkML Source

<details>
```yaml
name: risks
description: 'The risks to data subjects that the DPIA weighs, as the ids of threat
  records (ThreatRecord): LINDDUN threats for privacy, STRIDE threats for security.
  A threat''s triage_status says what a person decided about it. Ids rather than ThreatRecord
  references because the STRIDE Threat is a Fact, and Fact has no identifier in the
  resolved schema (privacy.yaml re-declares NamedThing without id), so a reference
  to it does not validate.'
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- dpv:hasRisk
rank: 1000
domain_of:
- Dpia
range: uriorcurie
multivalued: true

```
</details></div>