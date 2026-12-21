---
search:
  boost: 2.0
---


# Enum: ThreatTriageStatus 




_Triage status of a threat record. Every threat starts as proposed; a person moves it to one of the other values._



<div data-search-exclude markdown="1">

URI: [dp:ThreatTriageStatus](https://w3id.org/dataparade/ontology/ThreatTriageStatus)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| proposed | None | Not triaged yet ||
| confirmed | None | A person confirmed the threat applies and needs action ||
| accepted_risk | None | A person accepted the risk: the threat applies, and no further mitigation is ... | Title: Accepted risk<br>|
| not_applicable | None | A person decided the threat does not apply to this element | Title: Not applicable<br>|
| false_positive | None | A person decided the rule or agent was wrong: the conditions it reported do n... | Title: False positive<br>|




## Slots

| Name | Description |
| ---  | --- |
| [triage_status](triage_status.md) | Where the threat is in triage: proposed until a person confirms it, accepts t... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ThreatTriageStatus
description: Triage status of a threat record. Every threat starts as proposed; a
  person moves it to one of the other values.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  proposed:
    text: proposed
    description: Not triaged yet. The starting status of every threat, and the only
      one a rule or an agent can set.
  confirmed:
    text: confirmed
    description: A person confirmed the threat applies and needs action.
  accepted_risk:
    text: accepted_risk
    description: 'A person accepted the risk: the threat applies, and no further mitigation
      is planned.'
    title: Accepted risk
  not_applicable:
    text: not_applicable
    description: A person decided the threat does not apply to this element.
    title: Not applicable
  false_positive:
    text: false_positive
    description: 'A person decided the rule or agent was wrong: the conditions it
      reported do not hold.'
    title: False positive

```
</details>

</div>