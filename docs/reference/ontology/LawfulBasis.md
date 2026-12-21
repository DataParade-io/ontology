---
search:
  boost: 2.0
---


# Enum: LawfulBasis 




_GDPR Art. 6(1) lawful basis of a processing operation, such as a sends_data_to flow._



<div data-search-exclude markdown="1">

URI: [dp:LawfulBasis](https://w3id.org/dataparade/ontology/LawfulBasis)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| consent | eu-gdpr:A6-1-a | Art | Title: Consent<br>|
| contract | eu-gdpr:A6-1-b | Art | Title: Contract<br>|
| legal_obligation | eu-gdpr:A6-1-c | Art | Title: Legal obligation<br>|
| vital_interest | eu-gdpr:A6-1-d | Art | Title: Vital interest<br>|
| public_task | eu-gdpr:A6-1-e | Art | Title: Public task<br>|
| legitimate_interest | eu-gdpr:A6-1-f | Art | Title: Legitimate interest<br>|




## Slots

| Name | Description |
| ---  | --- |
| [lawful_basis](lawful_basis.md) | The GDPR Art |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: LawfulBasis
description: GDPR Art. 6(1) lawful basis of a processing operation, such as a sends_data_to
  flow.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  consent:
    text: consent
    description: 'Art. 6(1)(a): the data subject consented to the processing for one
      or more specific purposes.'
    meaning: eu-gdpr:A6-1-a
    title: Consent
    broad_mappings:
    - dpv:Consent
  contract:
    text: contract
    description: 'Art. 6(1)(b): the processing is necessary to perform a contract
      with the data subject, or to take steps they asked for before entering into
      one.'
    meaning: eu-gdpr:A6-1-b
    title: Contract
    aliases:
    - contractual_necessity
    broad_mappings:
    - dpv:Contract
  legal_obligation:
    text: legal_obligation
    description: 'Art. 6(1)(c): the processing is necessary to comply with a legal
      obligation of the controller.'
    meaning: eu-gdpr:A6-1-c
    title: Legal obligation
    broad_mappings:
    - dpv:LegalObligation
  vital_interest:
    text: vital_interest
    description: 'Art. 6(1)(d): the processing is necessary to protect the vital interests
      of the data subject or another person.'
    meaning: eu-gdpr:A6-1-d
    title: Vital interest
    broad_mappings:
    - dpv:VitalInterest
  public_task:
    text: public_task
    description: 'Art. 6(1)(e): the processing is necessary for a task carried out
      in the public interest or in the exercise of official authority vested in the
      controller.'
    meaning: eu-gdpr:A6-1-e
    title: Public task
    aliases:
    - public_interest
    broad_mappings:
    - dpv:PublicInterest
    - dpv:OfficialAuthorityOfController
  legitimate_interest:
    text: legitimate_interest
    description: 'Art. 6(1)(f): the processing is necessary for the legitimate interests
      of the controller or a third party, and those interests are not overridden by
      the data subject''s rights.'
    meaning: eu-gdpr:A6-1-f
    title: Legitimate interest
    broad_mappings:
    - dpv:LegitimateInterest

```
</details>

</div>