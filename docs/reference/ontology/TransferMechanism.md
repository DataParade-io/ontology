---
search:
  boost: 2.0
---


# Enum: TransferMechanism 




_GDPR Chapter V mechanism for a transfer of personal data to a third country._



<div data-search-exclude markdown="1">

URI: [dp:TransferMechanism](https://w3id.org/dataparade/ontology/TransferMechanism)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| adequacy_decision | eu-gdpr:A45-3 | Art | Title: Adequacy decision<br>|
| standard_contractual_clauses | eu-gdpr:A46-2-c | Art | Title: Standard contractual clauses<br>|
| binding_corporate_rules | eu-gdpr:A46-2-b | Art | Title: Binding corporate rules<br>|
| code_of_conduct | eu-gdpr:A46-2-e | Art | Title: Code of conduct<br>|
| certification | eu-gdpr:A46-2-f | Art | Title: Certification<br>|
| derogation | None | Art | Title: Derogation<br>|
| explicit_consent | eu-gdpr:A49-1-a | Art | Title: Explicit consent to the transfer<br> Is-A: NONE<br>|
| none | None | The transfer has no Chapter V mechanism ||




## Slots

| Name | Description |
| ---  | --- |
| [transfer_mechanism](transfer_mechanism.md) | The GDPR Chapter V mechanism for the transfer to third_country, or none |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: TransferMechanism
description: GDPR Chapter V mechanism for a transfer of personal data to a third country.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  adequacy_decision:
    text: adequacy_decision
    description: 'Art. 45(3): the European Commission decided that the third country
      ensures an adequate level of protection.'
    meaning: eu-gdpr:A45-3
    title: Adequacy decision
  standard_contractual_clauses:
    text: standard_contractual_clauses
    description: 'Art. 46(2)(c): standard data protection clauses adopted by the Commission
      (SCCs).'
    meaning: eu-gdpr:A46-2-c
    title: Standard contractual clauses
    close_mappings:
    - eu-gdpr:A46-2-d
  binding_corporate_rules:
    text: binding_corporate_rules
    description: 'Art. 46(2)(b) and Art. 47: binding corporate rules approved for
      a group of companies (BCRs).'
    meaning: eu-gdpr:A46-2-b
    title: Binding corporate rules
  code_of_conduct:
    text: code_of_conduct
    description: 'Art. 46(2)(e): an approved code of conduct with binding commitments
      of the importer.'
    meaning: eu-gdpr:A46-2-e
    title: Code of conduct
  certification:
    text: certification
    description: 'Art. 46(2)(f): an approved certification mechanism with binding
      commitments of the importer.'
    meaning: eu-gdpr:A46-2-f
    title: Certification
  derogation:
    text: derogation
    description: 'Art. 49: a derogation for a specific situation, such as a transfer
      necessary for a contract or for legal claims. Meant for occasional transfers,
      not routine ones.'
    title: Derogation
    broad_mappings:
    - dpv:DataTransferLegalBasis
  explicit_consent:
    text: explicit_consent
    description: 'Art. 49(1)(a): the data subject explicitly consented to the transfer
      after being told of its risks.'
    meaning: eu-gdpr:A49-1-a
    is_a: derogation
    title: Explicit consent to the transfer
  none:
    text: none
    description: 'The transfer has no Chapter V mechanism. A finding to mitigate,
      not an unknown: use an unknown slot when nobody has said yet.'

```
</details>

</div>