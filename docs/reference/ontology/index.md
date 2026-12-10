# DataParade Ontology

Public LinkML schema for DataParade architecture and privacy knowledge graphs (C4 projections). Author here; OWL/SKOS may be generated later under generated/.

URI: https://w3id.org/dataparade/ontology

Name: dataparade_ontology



## Classes

| Class | Description |
| --- | --- |
| [Association](Association.md) | Reified edge |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Inside](Inside.md) | Source (an element or a Boundary) is inside the target Boundary |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SendsDataTo](SendsDataTo.md) | Data/privacy flow from source to target |
| [BoundaryEvidence](BoundaryEvidence.md) | One piece of evidence for an inside edge |
| [ControlEvidence](ControlEvidence.md) | One line of code that is evidence for a threat status: a control that mitigat... |
| [Evidenced](Evidenced.md) | Optional citation of supporting evidence |
| [NamedThing](NamedThing.md) | Identifiable node in the architecture or privacy graph |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Actor](Actor.md) | Person, role, or persona that interacts with systems |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Component](Component.md) | Logical building block inside a Container |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Container](Container.md) | An application or data store inside a System (C4 container) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DeploymentNode](DeploymentNode.md) | Nestable runtime node (physical, VM, Kubernetes, pod, execution environment) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Discovery](Discovery.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Environment](Environment.md) | Named deploy environment (production, staging, development, …) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ExternalSystem](ExternalSystem.md) | A system outside the in-scope boundary (C4 "external system") |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Finding](Finding.md) | Security-event record, OCSF-shaped or OCSF-compatible (GuardDuty, Security La... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InfrastructureNode](InfrastructureNode.md) | Supporting infrastructure (load balancer, DNS, firewall, …) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Instance](Instance.md) | A deployed occurrence of a System or Container in an Environment |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Scope](Scope.md) | Enterprise, organization, or department grouping for landscape diagrams |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[System](System.md) | A software system |
| [PersonAgent](PersonAgent.md) | A person who gave or confirmed an answer |
| [ProvenanceActivity](ProvenanceActivity.md) | Something that happened over time and produced or changed graph facts |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CloudObservation](CloudObservation.md) | An observation of cloud infrastructure through a provider API |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InterviewSession](InterviewSession.md) | The interview that produced a developer-confirmed answer |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ReviewSession](ReviewSession.md) | A person's review of a scanned fact |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ScanRun](ScanRun.md) | One run of the DataParade scanner over a source revision |
| [ProvenanceEntity](ProvenanceEntity.md) | A thing whose provenance DataParade records |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Answer](Answer.md) | A person's answer about a fact, as answers |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InterviewBrief](InterviewBrief.md) | The knowledge base snapshot an interview question was asked from |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InterviewSkill](InterviewSkill.md) | The interview skill contract |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[PatternCatalog](PatternCatalog.md) | The scanner's pattern catalog, identified by its hash |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Rule](Rule.md) | One scanner rule, for example data-action/collect-geolocation-js |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ScanConfiguration](ScanConfiguration.md) | The scan settings that change the output, identified by their hash |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ScanFact](ScanFact.md) | A node or edge the scanner found |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DataFlowFact](DataFlowFact.md) | A data flow between two components |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SourceRegion](SourceRegion.md) | A line range of one file in a source revision |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SourceRevision](SourceRevision.md) | The code a scan read: a Git commit, or a working copy when the folder is not ... |
| [QualifiedAssociation](QualifiedAssociation.md) | Which agent ran an activity and under which plan |
| [SoftwareAgent](SoftwareAgent.md) | Software that ran an activity, such as dataparade-cli or AI inference |



## Slots

| Slot | Description |
| --- | --- |
| [agent](agent.md) |  |
| [ai_inference](ai_inference.md) |  |
| [answer_action](answer_action.md) |  |
| [answer_id](answer_id.md) |  |
| [answer_source](answer_source.md) |  |
| [applies_to](applies_to.md) | The component or data flow this threat is about |
| [asserted_at](asserted_at.md) | When the assertion was made or observed |
| [asserted_by](asserted_by.md) | Discoveries that assert this graph fact |
| [asserted_slot](asserted_slot.md) | Which attribute on asserts is being set (e |
| [asserted_value](asserted_value.md) | Ontology-shaped value for asserted_slot (enum token, JSON-encoded enum list, ... |
| [asserts](asserts.md) | URI of the graph entity or association instance this Discovery asserts (e |
| [boundary_kind](boundary_kind.md) |  |
| [brief_sha](brief_sha.md) | Full SHA of the brief pin when asserted under an interview skill/brief |
| [catalog_hash](catalog_hash.md) |  |
| [category](category.md) | Rollup bucket for an ExternalSystem |
| [channel](channel.md) |  |
| [cli_version](cli_version.md) |  |
| [commit_sha](commit_sha.md) |  |
| [component_type](component_type.md) |  |
| [confidence](confidence.md) | How sure the scanner is of this edge, from 0 to 1 |
| [config_hash](config_hash.md) |  |
| [container_kind](container_kind.md) |  |
| [contains](contains.md) | Structural nesting (specialize range per class) |
| [control_evidence](control_evidence.md) | The code lines that set the status |
| [control_id](control_id.md) | The id of the control the line shows, for example tls or plaintext_http |
| [data_actions](data_actions.md) | What this element does with data |
| [data_categories](data_categories.md) | Kinds of data on this flow |
| [deployed_on](deployed_on.md) | Deployment node that hosts this Instance |
| [description](description.md) |  |
| [dfd3_shape](dfd3_shape.md) | The DFD3 shape this element is drawn with |
| [dirty](dirty.md) |  |
| [discovery_source](discovery_source.md) |  |
| [element_shape](element_shape.md) | The DFD3 shape of the element, as the STRIDE table sees it |
| [end_line](end_line.md) |  |
| [ended_at_time](ended_at_time.md) |  |
| [environment](environment.md) | Environment this node or instance belongs to |
| [evidence](evidence.md) | Evidence for this edge (file path, package, deployment config, section) |
| [evidence_channel](evidence_channel.md) |  |
| [evidence_kind](evidence_kind.md) |  |
| [evidence_ref](evidence_ref.md) | The file path, package name, deployment resource or section id |
| [exposes](exposes.md) | Endpoints or nodes this infrastructure makes reachable |
| [fact_id](fact_id.md) |  |
| [file_path](file_path.md) |  |
| [finding_refs](finding_refs.md) | Security-event Findings (OCSF-ish) that support this node or edge |
| [flow_type](flow_type.md) |  |
| [generated_at_time](generated_at_time.md) |  |
| [git_branch](git_branch.md) |  |
| [had_plan](had_plan.md) |  |
| [has_data](has_data.md) | W3C DPV concepts (prefixes dpv, pd or dpx), the values of the DataCategory vo... |
| [id](id.md) |  |
| [identity_key](identity_key.md) | The fact's identity key, stable across scans of the same code |
| [in_portfolio](in_portfolio.md) | Systems that belong to this Scope |
| [in_revision](in_revision.md) |  |
| [in_scope](in_scope.md) | True when this System is the focus of a system-context diagram |
| [infrastructure_kind](infrastructure_kind.md) |  |
| [inside](inside.md) | The inside edge from this node to its innermost containing Boundary |
| [instantiates](instantiates.md) | The System or Container this Instance is an occurrence of |
| [interacts_with](interacts_with.md) | Architecture dependency |
| [kind](kind.md) | Person, role, or persona |
| [label](label.md) |  |
| [line](line.md) | Line number in the file, counted from 1 |
| [location](location.md) | Optional file, span, resource, or event locator |
| [name](name.md) |  |
| [node_kind](node_kind.md) |  |
| [occurrence_count](occurrence_count.md) |  |
| [ocsf_category](ocsf_category.md) | Optional OCSF category name or uid |
| [ocsf_class_uid](ocsf_class_uid.md) | Optional OCSF class_uid or equivalent class identifier |
| [pack](pack.md) | The rule pack the rule belongs to, the first part of the rule id (for example... |
| [pack_version](pack_version.md) | Version of the rule pack, for example v3, when the rule id does not already c... |
| [produced_by_rules](produced_by_rules.md) | The scanner rules that produced this fact |
| [project_name](project_name.md) |  |
| [protocol](protocol.md) |  |
| [purpose](purpose.md) | Why this flow exists |
| [qualified_association](qualified_association.md) |  |
| [raw_evidence_ref](raw_evidence_ref.md) | Pointer to unedited transcript, notes, or API dump |
| [reason](reason.md) | One-line, human-readable reason the rule exists or fired |
| [relationship](relationship.md) |  |
| [reviewed_at](reviewed_at.md) | When reviewer approved the land (paired with reviewer) |
| [reviewer](reviewer.md) | Human who approved landing an interview-sourced Discovery into living KB |
| [root_commit_sha](root_commit_sha.md) |  |
| [routes_to](routes_to.md) | Where this infrastructure forwards traffic |
| [runs_on](runs_on.md) | Alias of hosted-on when emphasizing runtime rather than placement |
| [scan_root](scan_root.md) |  |
| [scanner_commit](scanner_commit.md) |  |
| [scanner_version](scanner_version.md) |  |
| [sends_data_to](sends_data_to.md) | Privacy/data-flow edges originating at this node |
| [skill_sha](skill_sha.md) | Full SHA of the skill contract when asserted under an interview |
| [source](source.md) | Origin of a reified association (Association |
| [start_line](start_line.md) |  |
| [started_at_time](started_at_time.md) |  |
| [status_rule](status_rule.md) | The status rule that set a mitigated or open status |
| [stride_categories](stride_categories.md) | STRIDE threat categories that apply to this element |
| [stride_category](stride_category.md) | The STRIDE category of this threat |
| [structure_graph](structure_graph.md) |  |
| [sub_type](sub_type.md) |  |
| [supersedes](supersedes.md) | Prior Discovery this assertion replaces |
| [target](target.md) | Destination of a reified association |
| [target_scope](target_scope.md) |  |
| [threat_status](threat_status.md) | The status the scanner rules gave this threat |
| [transport](transport.md) |  |
| [used](used.md) |  |
| [uses](uses.md) | Use/dependency edge distinct from data movement |
| [was_associated_with](was_associated_with.md) | SoftwareAgent or PersonAgent |
| [was_attributed_to](was_attributed_to.md) |  |
| [was_derived_from](was_derived_from.md) | The entities this one was derived from, such as the source regions that are a... |
| [was_generated_by](was_generated_by.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... |
| [was_revision_of](was_revision_of.md) |  |


## Enumerations

| Enumeration | Description |
| --- | --- |
| [ActorKind](ActorKind.md) | How an Actor should be interpreted on C4 context/landscape views |
| [AnswerAction](AnswerAction.md) |  |
| [AnswerSource](AnswerSource.md) | The activity that produced an answer in the knowledge base |
| [BoundaryEvidenceKind](BoundaryEvidenceKind.md) | Where the evidence for an inside edge comes from |
| [BoundaryKind](BoundaryKind.md) | What kind of boundary a Boundary node is |
| [ContainerKind](ContainerKind.md) | C4 container is an application or a data store inside a System |
| [DataAction](DataAction.md) | What an element does with data |
| [DataCategory](DataCategory.md) | Kind of data moving on a sends_data_to edge, as a DPV, DPV-PD or dpx concept |
| [DeploymentNodeKind](DeploymentNodeKind.md) | Nestable deployment node kinds (C4 deployment) |
| [Dfd3Shape](Dfd3Shape.md) | The DFD3 shape an element is drawn with |
| [DiscoverySource](DiscoverySource.md) | Immutable evidence channel for a Discovery |
| [EvidenceChannel](EvidenceChannel.md) | Where the evidence for a fact was read |
| [ExternalSystemCategory](ExternalSystemCategory.md) | Category for an external (out-of-scope) system |
| [InfrastructureNodeKind](InfrastructureNodeKind.md) | Supporting infrastructure on a deployment diagram |
| [Purpose](Purpose.md) | Processing or transfer purpose on a sends_data_to edge |
| [StrideCategory](StrideCategory.md) | STRIDE threat category that applies to a diagram element |
| [ThreatStatus](ThreatStatus.md) | The status the scanner rules give a threat |


## Types

| Type | Description |
| --- | --- |
| [Boolean](Boolean.md) | A binary (true or false) value |
| [Curie](Curie.md) | a compact URI |
| [Date](Date.md) | a date (year, month and day) in an idealized calendar |
| [DateOrDatetime](DateOrDatetime.md) | Either a date or a datetime |
| [Datetime](Datetime.md) | The combination of a date and time |
| [Decimal](Decimal.md) | A real number with arbitrary precision that conforms to the xsd:decimal speci... |
| [Double](Double.md) | A real number that conforms to the xsd:double specification |
| [Float](Float.md) | A real number that conforms to the xsd:float specification |
| [Integer](Integer.md) | An integer |
| [Jsonpath](Jsonpath.md) | A string encoding a JSON Path |
| [Jsonpointer](Jsonpointer.md) | A string encoding a JSON Pointer |
| [Ncname](Ncname.md) | Prefix part of CURIE |
| [Nodeidentifier](Nodeidentifier.md) | A URI, CURIE or BNODE that represents a node in a model |
| [Objectidentifier](Objectidentifier.md) | A URI or CURIE that represents an object in the model |
| [Sparqlpath](Sparqlpath.md) | A string encoding a SPARQL Property Path |
| [String](String.md) | A character string |
| [Time](Time.md) | A time object represents a (local) time of day, independent of any particular... |
| [Uri](Uri.md) | a complete URI |
| [Uriorcurie](Uriorcurie.md) | a URI or a CURIE |


## Subsets

| Subset | Description |
| --- | --- |
