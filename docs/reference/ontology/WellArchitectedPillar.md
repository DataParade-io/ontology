---
search:
  boost: 2.0
---


# Enum: WellArchitectedPillar 




_A Well-Architected pillar: a non-functional area of a workload that design questions, best practices, interview slots and pillar assessments belong to._



<div data-search-exclude markdown="1">

URI: [dp:WellArchitectedPillar](https://w3id.org/dataparade/ontology/WellArchitectedPillar)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| operational_excellence | None | Run and change the workload safely: observability, deployment and rollback, r... | Title: Operational excellence<br>|
| security | None | Protect data, systems and identities: access control, encryption, detection a... | Title: Security<br>|
| reliability | None | Keep the workload available and recover it when it fails: recovery targets, b... | Title: Reliability<br>|
| performance_efficiency | None | Meet performance targets with the resources the workload uses: targets, capac... | Title: Performance efficiency<br>|
| cost_optimization | None | Know and control what the workload costs: cost ownership and allocation, budg... | Title: Cost optimization<br>|
| sustainability | None | Reduce the environmental impact of the workload: region choice, utilization, ... | Title: Sustainability<br>|




## Slots

| Name | Description |
| ---  | --- |
| [pillar](pillar.md) | The Well-Architected pillar this belongs to |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: WellArchitectedPillar
description: 'A Well-Architected pillar: a non-functional area of a workload that
  design questions, best practices, interview slots and pillar assessments belong
  to.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  operational_excellence:
    text: operational_excellence
    description: 'Run and change the workload safely: observability, deployment and
      rollback, runbooks, incident handling and learning from events.'
    annotations:
      aws_name:
        tag: aws_name
        value: Operational excellence
      azure_name:
        tag: azure_name
        value: Operational Excellence
      google_cloud_name:
        tag: google_cloud_name
        value: Operational excellence
    title: Operational excellence
    close_mappings:
    - awswa:operational-excellence.html
    - azwaf:operational-excellence/
    - gcwaf:operational-excellence
  security:
    text: security
    description: 'Protect data, systems and identities: access control, encryption,
      detection and security incident response.'
    annotations:
      aws_name:
        tag: aws_name
        value: Security
      azure_name:
        tag: azure_name
        value: Security
      google_cloud_name:
        tag: google_cloud_name
        value: Security, privacy, and compliance
    title: Security
    close_mappings:
    - awswa:security.html
    - azwaf:security/
    - gcwaf:security
  reliability:
    text: reliability
    description: 'Keep the workload available and recover it when it fails: recovery
      targets, backups and restore, redundancy and disaster recovery.'
    annotations:
      aws_name:
        tag: aws_name
        value: Reliability
      azure_name:
        tag: azure_name
        value: Reliability
      google_cloud_name:
        tag: google_cloud_name
        value: Reliability
    title: Reliability
    close_mappings:
    - awswa:reliability.html
    - azwaf:reliability/
    - gcwaf:reliability
  performance_efficiency:
    text: performance_efficiency
    description: 'Meet performance targets with the resources the workload uses: targets,
      capacity planning, scaling and performance testing.'
    annotations:
      aws_name:
        tag: aws_name
        value: Performance efficiency
      azure_name:
        tag: azure_name
        value: Performance Efficiency
      google_cloud_name:
        tag: google_cloud_name
        value: Performance optimization
    title: Performance efficiency
    close_mappings:
    - awswa:performance-efficiency.html
    - azwaf:performance-efficiency/
    - gcwaf:performance-optimization
  cost_optimization:
    text: cost_optimization
    description: 'Know and control what the workload costs: cost ownership and allocation,
      budgets, spend alerts and removing waste.'
    annotations:
      aws_name:
        tag: aws_name
        value: Cost optimization
      azure_name:
        tag: azure_name
        value: Cost Optimization
      google_cloud_name:
        tag: google_cloud_name
        value: Cost optimization
    title: Cost optimization
    close_mappings:
    - awswa:cost-optimization.html
    - azwaf:cost-optimization/
    - gcwaf:cost-optimization
  sustainability:
    text: sustainability
    description: 'Reduce the environmental impact of the workload: region choice,
      utilization, and scaling down resources that are idle.'
    annotations:
      aws_name:
        tag: aws_name
        value: Sustainability
      azure_name:
        tag: azure_name
        value: Sustainability (workload guidance, not a pillar)
      google_cloud_name:
        tag: google_cloud_name
        value: Sustainability
    title: Sustainability
    close_mappings:
    - awswa:sustainability.html
    - gcwaf:sustainability
    related_mappings:
    - azwaf:sustainability/

```
</details>

</div>