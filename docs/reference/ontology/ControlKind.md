---
search:
  boost: 2.0
---


# Enum: ControlKind 




_What a control does. One value per control._



<div data-search-exclude markdown="1">

URI: [dp:ControlKind](https://w3id.org/dataparade/ontology/ControlKind)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| encryption_at_rest | None | Stored data is encrypted, for example a database or bucket with AES-256 turne... |
| encryption_in_transit | None | Data is encrypted on the wire, for example TLS on every flow |
| key_management | None | Encryption keys are created, stored, rotated and revoked in a managed way |
| data_classification | None | Data is labelled by sensitivity, so other controls know what to protect |
| data_inventory_and_mapping | None | The systems that process data, and the data they hold and send, are listed an... |
| data_retention_and_disposal | None | Data is kept only as long as decided and then deleted |
| backup_and_restore | None | Data is backed up and restores are tested |
| role_based_access_control | None | Access is granted to roles, not people one by one, for example only the ops r... |
| least_privilege | None | Each identity has only the permissions it needs |
| access_review | None | Access rights are reviewed on a schedule and removed when no longer needed |
| multi_factor_authentication | None | People sign in with more than one factor |
| secrets_management | None | Credentials and keys are kept in a secrets store, not in code or config |
| network_segmentation | None | Networks are split so that a component reaches only what it needs |
| environment_separation | None | Production is separate from development and test |
| vulnerability_management | None | Systems are scanned and patched for known vulnerabilities |
| audit_logging | None | Security-relevant actions, such as reads of sensitive records, are logged |
| monitoring_and_alerting | None | Logs and metrics are watched and raise alerts on security events |
| incident_response | None | There is a practised plan for handling security incidents |
| change_management | None | Changes are reviewed, approved and tested before they reach production |
| code_review | None | A second person reviews code changes before they merge |
| dependency_scanning | None | Third-party dependencies are checked for known vulnerabilities |
| input_validation | None | Inputs are checked so that processing is complete and accurate |
| vendor_risk_review | None | Vendors and sub-processors are reviewed before use and on a schedule |
| security_awareness_training | None | People are trained on security and privacy duties |
| risk_assessment | None | Security and privacy risks are identified and assessed on a schedule |
| privacy_notice | None | People are told what personal data is collected and why |
| privacy_policy | None | The organisation has written privacy policies, such as what data it uses and ... |
| consent_management | None | Consent is recorded and honoured where processing depends on it |
| data_subject_access | None | People can see, correct and delete their personal data |




## Slots

| Name | Description |
| ---  | --- |
| [control_kind](control_kind.md) | What the control does, from the shared ControlKind vocabulary |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ControlKind
description: What a control does. One value per control.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  encryption_at_rest:
    text: encryption_at_rest
    description: Stored data is encrypted, for example a database or bucket with AES-256
      turned on.
  encryption_in_transit:
    text: encryption_in_transit
    description: Data is encrypted on the wire, for example TLS on every flow.
  key_management:
    text: key_management
    description: Encryption keys are created, stored, rotated and revoked in a managed
      way.
  data_classification:
    text: data_classification
    description: Data is labelled by sensitivity, so other controls know what to protect.
  data_inventory_and_mapping:
    text: data_inventory_and_mapping
    description: The systems that process data, and the data they hold and send, are
      listed and mapped, for example a data flow diagram kept up to date.
  data_retention_and_disposal:
    text: data_retention_and_disposal
    description: Data is kept only as long as decided and then deleted.
  backup_and_restore:
    text: backup_and_restore
    description: Data is backed up and restores are tested.
  role_based_access_control:
    text: role_based_access_control
    description: Access is granted to roles, not people one by one, for example only
      the ops role can read production.
  least_privilege:
    text: least_privilege
    description: Each identity has only the permissions it needs.
  access_review:
    text: access_review
    description: Access rights are reviewed on a schedule and removed when no longer
      needed.
  multi_factor_authentication:
    text: multi_factor_authentication
    description: People sign in with more than one factor.
  secrets_management:
    text: secrets_management
    description: Credentials and keys are kept in a secrets store, not in code or
      config.
  network_segmentation:
    text: network_segmentation
    description: Networks are split so that a component reaches only what it needs.
  environment_separation:
    text: environment_separation
    description: Production is separate from development and test.
  vulnerability_management:
    text: vulnerability_management
    description: Systems are scanned and patched for known vulnerabilities.
  audit_logging:
    text: audit_logging
    description: Security-relevant actions, such as reads of sensitive records, are
      logged.
  monitoring_and_alerting:
    text: monitoring_and_alerting
    description: Logs and metrics are watched and raise alerts on security events.
  incident_response:
    text: incident_response
    description: There is a practised plan for handling security incidents.
  change_management:
    text: change_management
    description: Changes are reviewed, approved and tested before they reach production.
  code_review:
    text: code_review
    description: A second person reviews code changes before they merge.
  dependency_scanning:
    text: dependency_scanning
    description: Third-party dependencies are checked for known vulnerabilities.
  input_validation:
    text: input_validation
    description: Inputs are checked so that processing is complete and accurate.
  vendor_risk_review:
    text: vendor_risk_review
    description: Vendors and sub-processors are reviewed before use and on a schedule.
  security_awareness_training:
    text: security_awareness_training
    description: People are trained on security and privacy duties.
  risk_assessment:
    text: risk_assessment
    description: Security and privacy risks are identified and assessed on a schedule.
  privacy_notice:
    text: privacy_notice
    description: People are told what personal data is collected and why.
  privacy_policy:
    text: privacy_policy
    description: The organisation has written privacy policies, such as what data
      it uses and how long it keeps it, and its staff know them. Internal policy,
      unlike privacy_notice, which tells the people whose data it is.
  consent_management:
    text: consent_management
    description: Consent is recorded and honoured where processing depends on it.
  data_subject_access:
    text: data_subject_access
    description: People can see, correct and delete their personal data.

```
</details>

</div>