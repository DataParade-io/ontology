---
search:
  boost: 5.0
---

# Slot: country_code 


_ISO 3166-1 alpha-2 code of the country a region boundary is in, for example DE or IE, or unknown when the code shows that data leaves for another region but not which country (then interview_question is required). Only on region boundaries. Uses the codes DPV's location extension uses (loc:DE)._



<div data-search-exclude markdown="1">



URI: [dp:country_code](https://w3id.org/dataparade/ontology/country_code)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Boundary](Boundary.md) |
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^([A-Z]{2}|unknown)$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:country_code |
| native | dp:country_code |
| close | dpv:hasCountry |




## LinkML Source

<details>
```yaml
name: country_code
description: ISO 3166-1 alpha-2 code of the country a region boundary is in, for example
  DE or IE, or unknown when the code shows that data leaves for another region but
  not which country (then interview_question is required). Only on region boundaries.
  Uses the codes DPV's location extension uses (loc:DE).
from_schema: https://w3id.org/dataparade/ontology
close_mappings:
- dpv:hasCountry
rank: 1000
domain_of:
- Boundary
range: string
pattern: ^([A-Z]{2}|unknown)$

```
</details></div>