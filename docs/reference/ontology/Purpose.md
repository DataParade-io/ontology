---
search:
  boost: 2.0
---


# Enum: Purpose 




_Processing or transfer purpose on a sends_data_to edge._



<div data-search-exclude markdown="1">

URI: [dp:Purpose](https://w3id.org/dataparade/ontology/Purpose)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| service_provision | dpv:ServiceProvision | Deliver the core product or service the data subject requested ||
| technical_service_provision | dpv:TechnicalServiceProvision | Run the infrastructure the service needs: hosting, compute, networking and ma... | Is-A: NONE<br>|
| authentication | dpv:IdentityAuthentication | Verify who a user or service is before granting access (sign-in, tokens, MFA) | Is-A: NONE<br>|
| payment_processing | dpv:PaymentManagement | Take, process and record payments, including invoicing ||
| customer_management | dpv:CustomerManagement | Manage relationships and records of past, current and future customers ||
| customer_support | dpv:CustomerCare | Help customers, resolve their issues and answer their requests | Is-A: NONE<br>|
| transactional_messaging | dpv:CommunicationManagement | Messages the service sends because of something the user did or must know: re... ||
| analytics | dpv:ServiceUsageAnalytics | Measurement, reporting, or product analytics ||
| performance_monitoring | dpv:ServiceMonitoring | Monitor the performance, availability and utilisation of the service ||
| marketing | dpv:Marketing | Advertising, promotion, or outreach ||
| advertising | dpv:Advertising | Show or target advertisements, including ad networks and ad measurement | Is-A: NONE<br>|
| direct_marketing | dpv:DirectMarketing | Marketing sent directly to a person, such as newsletters and promotional emai... | Is-A: NONE<br>|
| security | dpv:EnforceSecurity | Security, fraud prevention, or abuse detection ||
| fraud_prevention | dpv:FraudPreventionAndDetection | Detect, prevent and mitigate fraud | Is-A: NONE<br>|
| backup_recovery | None | Back up data and restore the service after loss or disaster, to keep it resil... ||
| legal_obligation | dpv:LegalCompliance | Required by law, regulation, or legal process ||
| research | dpv:ResearchAndDevelopment | Research not required to provide the service ||
| debugging | None | Troubleshooting, logging, or support diagnostics ||
| unspecified | None | Purpose not yet asserted (explicit gap, not a silent default) ||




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
    meaning: dpv:ServiceProvision
  technical_service_provision:
    text: technical_service_provision
    description: 'Run the infrastructure the service needs: hosting, compute, networking
      and managed platforms.'
    meaning: dpv:TechnicalServiceProvision
    is_a: service_provision
    aliases:
    - infrastructure_management
    - hosting_services
  authentication:
    text: authentication
    description: Verify who a user or service is before granting access (sign-in,
      tokens, MFA).
    meaning: dpv:IdentityAuthentication
    is_a: security
  payment_processing:
    text: payment_processing
    description: Take, process and record payments, including invoicing.
    meaning: dpv:PaymentManagement
  customer_management:
    text: customer_management
    description: Manage relationships and records of past, current and future customers.
    meaning: dpv:CustomerManagement
  customer_support:
    text: customer_support
    description: Help customers, resolve their issues and answer their requests.
    meaning: dpv:CustomerCare
    is_a: customer_management
  transactional_messaging:
    text: transactional_messaging
    description: 'Messages the service sends because of something the user did or
      must know: receipts, password resets, account and security notices. Not marketing.'
    meaning: dpv:CommunicationManagement
    aliases:
    - transactional_emails
  analytics:
    text: analytics
    description: Measurement, reporting, or product analytics.
    meaning: dpv:ServiceUsageAnalytics
  performance_monitoring:
    text: performance_monitoring
    description: Monitor the performance, availability and utilisation of the service.
    meaning: dpv:ServiceMonitoring
  marketing:
    text: marketing
    description: Advertising, promotion, or outreach.
    meaning: dpv:Marketing
  advertising:
    text: advertising
    description: Show or target advertisements, including ad networks and ad measurement.
    meaning: dpv:Advertising
    is_a: marketing
  direct_marketing:
    text: direct_marketing
    description: Marketing sent directly to a person, such as newsletters and promotional
      email.
    meaning: dpv:DirectMarketing
    is_a: marketing
    aliases:
    - marketing_communications
  security:
    text: security
    description: Security, fraud prevention, or abuse detection.
    meaning: dpv:EnforceSecurity
    aliases:
    - security_monitoring
  fraud_prevention:
    text: fraud_prevention
    description: Detect, prevent and mitigate fraud.
    meaning: dpv:FraudPreventionAndDetection
    is_a: security
  backup_recovery:
    text: backup_recovery
    description: Back up data and restore the service after loss or disaster, to keep
      it resilient.
    aliases:
    - backup_services
    - disaster_recovery
    close_mappings:
    - dpv:IncreaseServiceRobustness
  legal_obligation:
    text: legal_obligation
    description: Required by law, regulation, or legal process.
    meaning: dpv:LegalCompliance
    aliases:
    - legal_compliance
  research:
    text: research
    description: Research not required to provide the service.
    meaning: dpv:ResearchAndDevelopment
  debugging:
    text: debugging
    description: Troubleshooting, logging, or support diagnostics.
    close_mappings:
    - dpv:ServiceMonitoring
  unspecified:
    text: unspecified
    description: Purpose not yet asserted (explicit gap, not a silent default).

```
</details>

</div>