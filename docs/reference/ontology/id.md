---
search:
  boost: 5.0
---

# Slot: id 

<div data-search-exclude markdown="1">



URI: [dp:id](https://w3id.org/dataparade/ontology/id)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [NamedThing](NamedThing.md) | Identifiable node in the architecture or privacy graph |  no  |
| [SoftwareAgent](SoftwareAgent.md) | Software that ran an activity, such as dataparade-cli, AI inference or a codi... |  no  |
| [PersonAgent](PersonAgent.md) | A person who gave or confirmed an answer |  no  |
| [ProvenanceEntity](ProvenanceEntity.md) | A thing whose provenance DataParade records |  no  |
| [Rule](Rule.md) | One scanner rule, for example data-action/collect-geolocation-js |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |  no  |
| [WellArchitectedPractice](WellArchitectedPractice.md) | A cloud-neutral best practice that belongs to one pillar, for example "define... |  no  |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  no  |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  no  |
| [QuestionEvent](QuestionEvent.md) | One step in the life of a question or of one of its proposals: created, propo... |  no  |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
| [Finding](Finding.md) | Security-event record, OCSF-shaped or OCSF-compatible (GuardDuty, Security La... |  no  |
| [System](System.md) | A software system |  no  |
| [Actor](Actor.md) | Person, role, or persona that interacts with systems |  no  |
| [ExternalSystem](ExternalSystem.md) | A system outside the in-scope boundary (C4 "external system") |  no  |
| [Container](Container.md) | An application or data store inside a System (C4 container) |  no  |
| [Component](Component.md) | Logical building block inside a Container |  no  |
| [Scope](Scope.md) | Enterprise, organization, or department grouping for landscape diagrams |  no  |
| [Environment](Environment.md) | Named deploy environment (production, staging, development, …) |  no  |
| [DeploymentNode](DeploymentNode.md) | Nestable runtime node (physical, VM, Kubernetes, pod, execution environment) |  no  |
| [InfrastructureNode](InfrastructureNode.md) | Supporting infrastructure (load balancer, DNS, firewall, …) |  no  |
| [Instance](Instance.md) | A deployed occurrence of a System or Container in an Environment |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  no  |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |  no  |
| [Dpia](Dpia.md) | A data protection impact assessment (GDPR Art |  no  |
| [SourceRevision](SourceRevision.md) | The code a scan read: a Git commit, or a working copy when the folder is not ... |  no  |
| [SourceRegion](SourceRegion.md) | A line range of one file in a source revision |  no  |
| [ScanConfiguration](ScanConfiguration.md) | The scan settings that change the output, identified by their hash |  no  |
| [PatternCatalog](PatternCatalog.md) | The scanner's pattern catalog, identified by its hash |  no  |
| [InterviewBrief](InterviewBrief.md) | The knowledge base snapshot an interview question was asked from |  no  |
| [InterviewSkill](InterviewSkill.md) | The interview skill contract |  no  |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  no  |
| [RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [NamedThing](NamedThing.md), [SoftwareAgent](SoftwareAgent.md), [PersonAgent](PersonAgent.md), [ProvenanceEntity](ProvenanceEntity.md), [Rule](Rule.md), [Answer](Answer.md), [Control](Control.md), [WellArchitectedPractice](WellArchitectedPractice.md), [Question](Question.md), [ProposedAnswer](ProposedAnswer.md), [QuestionEvent](QuestionEvent.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Identifier | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:id |
| native | dp:id |




## LinkML Source

<details>
```yaml
name: id
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
identifier: true
domain_of:
- NamedThing
- SoftwareAgent
- PersonAgent
- ProvenanceEntity
- Rule
- Answer
- Control
- WellArchitectedPractice
- Question
- ProposedAnswer
- QuestionEvent
range: uriorcurie
required: true

```
</details></div>