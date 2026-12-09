---
search:
  boost: 2.0
---


# Enum: Purpose 




_Processing or transfer purpose on a sends_data_to edge._



<div data-search-exclude markdown="1">

URI: [dp:Purpose](https://w3id.org/dataparade/ontology/Purpose)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| service_provision | None | Deliver the core product or service the data subject requested |
| analytics | None | Measurement, reporting, or product analytics |
| marketing | None | Advertising, promotion, or outreach |
| security | None | Security, fraud prevention, or abuse detection |
| legal_obligation | None | Required by law, regulation, or legal process |
| research | None | Research not required to provide the service |
| debugging | None | Troubleshooting, logging, or support diagnostics |
| unspecified | None | Purpose not yet asserted (explicit gap, not a silent default) |




## Slots

| Name | Description |
| ---  | --- |
| [purpose](purpose.md) | Why this flow exists |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: Purpose
description: Processing or transfer purpose on a sends_data_to edge.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  service_provision:
    text: service_provision
    description: Deliver the core product or service the data subject requested.
  analytics:
    text: analytics
    description: Measurement, reporting, or product analytics.
  marketing:
    text: marketing
    description: Advertising, promotion, or outreach.
  security:
    text: security
    description: Security, fraud prevention, or abuse detection.
  legal_obligation:
    text: legal_obligation
    description: Required by law, regulation, or legal process.
  research:
    text: research
    description: Research not required to provide the service.
  debugging:
    text: debugging
    description: Troubleshooting, logging, or support diagnostics.
  unspecified:
    text: unspecified
    description: Purpose not yet asserted (explicit gap, not a silent default).

```
</details>

</div>