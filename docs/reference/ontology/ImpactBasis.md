---
search:
  boost: 2.0
---


# Enum: ImpactBasis 




_Which OWASP impact factors gave the impact score of a rating. OWASP prefers the business impact when the business factors are known, and falls back to the technical impact._



<div data-search-exclude markdown="1">

URI: [dp:ImpactBasis](https://w3id.org/dataparade/ontology/ImpactBasis)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| technical | None | The mean of the four technical impact factors (loss of confidentiality, integ... |
| business | None | The mean of the four business impact factors (financial damage, reputation da... |




## Slots

| Name | Description |
| ---  | --- |
| [impact_basis](impact_basis.md) | Which impact factors the impact uses: business when the four business factors... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ImpactBasis
description: Which OWASP impact factors gave the impact score of a rating. OWASP prefers
  the business impact when the business factors are known, and falls back to the technical
  impact.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  technical:
    text: technical
    description: The mean of the four technical impact factors (loss of confidentiality,
      integrity, availability, accountability).
  business:
    text: business
    description: The mean of the four business impact factors (financial damage, reputation
      damage, non-compliance, privacy violation).

```
</details>

</div>