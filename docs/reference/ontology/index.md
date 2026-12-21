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
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |
| [ControlEvidence](ControlEvidence.md) | One line of code that is evidence for a threat status: a control that mitigat... |
| [ControlReferencing](ControlReferencing.md) | For anything that claims, requires or asks about controls: a policy claim (DA... |
| [DpiaSlot](DpiaSlot.md) | The status of one DPIA slot (dpia_slot) on one element (asserts): unknown, wi... |
| [Evidenced](Evidenced.md) | Optional citation of supporting evidence |
| [FrameworkMapping](FrameworkMapping.md) | A reference from a control to one criterion of an external framework: the fra... |
| [FrameworkReference](FrameworkReference.md) | One best practice or recommendation of a cloud framework that a cloud-neutral... |
| [Mitigation](Mitigation.md) | One measure that addresses DPIA risks (Art |
| [NamedThing](NamedThing.md) | Identifiable node in the architecture or privacy graph |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Actor](Actor.md) | Person, role, or persona that interacts with systems |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Component](Component.md) | Logical building block inside a Container |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Container](Container.md) | An application or data store inside a System (C4 container) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DeploymentNode](DeploymentNode.md) | Nestable runtime node (physical, VM, Kubernetes, pod, execution environment) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Environment](Environment.md) | Named deploy environment (production, staging, development, …) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ExternalSystem](ExternalSystem.md) | A system outside the in-scope boundary (C4 "external system") |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Answer](Answer.md) | An answer about a graph element, as answers |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Discovery](Discovery.md) | Former name of Fact |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Finding](Finding.md) | Security-event record, OCSF-shaped or OCSF-compatible (GuardDuty, Security La... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InfrastructureNode](InfrastructureNode.md) | Supporting infrastructure (load balancer, DNS, firewall, …) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Instance](Instance.md) | A deployed occurrence of a System or Container in an Environment |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Scope](Scope.md) | Enterprise, organization, or department grouping for landscape diagrams |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[System](System.md) | A software system |
| [PersonAgent](PersonAgent.md) | A person who gave or confirmed an answer |
| [PersonalDataProcessing](PersonalDataProcessing.md) | The GDPR facts about one processing operation that a DPIA and a record of pro... |
| [PillarScoped](PillarScoped.md) | Belongs to one Well-Architected pillar |
| [PropertyEvidence](PropertyEvidence.md) | One diagram property that is evidence for a threat status: the property path ... |
| [ProvenanceActivity](ProvenanceActivity.md) | Something that happened over time and produced or changed graph facts |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AgentSession](AgentSession.md) | A model's work proposing property values for elements or flows |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InferenceRun](InferenceRun.md) | DataParade's own AI inference over the output of a scan: a model proposes val... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CloudObservation](CloudObservation.md) | An observation of cloud infrastructure through a provider API |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DerivationRun](DerivationRun.md) | A run of deterministic rules over the properties already on a diagram, for ex... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InterviewSession](InterviewSession.md) | The interview that produced a developer-confirmed answer |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[QuestionEvent](QuestionEvent.md) | One step in the life of a question or of one of its proposals: created, propo... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ReviewSession](ReviewSession.md) | A person's review of graph facts: a decision about a scanned fact or an agent... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ScanRun](ScanRun.md) | One run of the DataParade scanner over a source revision |
| [ProvenanceEntity](ProvenanceEntity.md) | A thing whose provenance DataParade records |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Dpia](Dpia.md) | A data protection impact assessment (GDPR Art |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InterviewBrief](InterviewBrief.md) | The knowledge base snapshot an interview question was asked from |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InterviewSkill](InterviewSkill.md) | The interview skill contract |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[PatternCatalog](PatternCatalog.md) | The scanner's pattern catalog, identified by its hash |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[RiskRating](RiskRating.md) | The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates) |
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
| [Recipient](Recipient.md) | One recipient of the assessed personal data (GDPR Art |
| [RiskFactorRating](RiskFactorRating.md) | The score of one OWASP factor on one RiskRating, and where it came from |
| [SlotTemplate](SlotTemplate.md) | One slot an interview goal adds |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[PillarSlotTemplate](PillarSlotTemplate.md) | A design question of the Well-Architected goal: a slot template that belongs ... |
| [SoftwareAgent](SoftwareAgent.md) | Software that ran an activity, such as dataparade-cli, AI inference or a codi... |
| [ThreatRecord](ThreatRecord.md) | The pattern STRIDE and LINDDUN threat records share: applies_to, element_shap... |
| [WellArchitectedPractice](WellArchitectedPractice.md) | A cloud-neutral best practice that belongs to one pillar, for example "define... |
| [WellArchitectedSlotTemplates](WellArchitectedSlotTemplates.md) | The practices and slot templates of the Well-Architected goal, as one documen... |



## Slots

| Slot | Description |
| --- | --- |
| [about_question](about_question.md) | The question the event is about |
| [accepted_proposal](accepted_proposal.md) | The proposal a person accepted to give this answer |
| [agent](agent.md) |  |
| [ai_inference](ai_inference.md) |  |
| [answer_action](answer_action.md) |  |
| [answer_id](answer_id.md) | The id of the entry in answers |
| [answer_source](answer_source.md) | Former name of Answer |
| [answer_targets](answer_targets.md) | Every element an answer to the question lands on, one Answer per element (que... |
| [answered_by](answered_by.md) | The interview answer that set the score |
| [answers_question](answers_question.md) | The question a proposal or an answer is for |
| [applies_to](applies_to.md) | The component or data flow this threat is about |
| [ask_priority](ask_priority.md) | The current priority of the question in the ranked list: higher is asked soon... |
| [ask_priority_band](ask_priority_band.md) | The band of ask_priority (high, medium, low) |
| [asserted_at](asserted_at.md) | When the assertion was made or observed |
| [asserted_by](asserted_by.md) | Facts that assert this graph fact |
| [asserted_slot](asserted_slot.md) | Which attribute on asserts is being set (e |
| [asserted_value](asserted_value.md) | Ontology-shaped value for asserted_slot (enum token, JSON-encoded enum list, ... |
| [asserts](asserts.md) | URI of the graph entity or association instance this Fact asserts (e |
| [assesses](assesses.md) | URIs of what the DPIA covers: the System, or the sends_data_to edges of one p... |
| [assessment_status](assessment_status.md) | Whether the workload follows the practice: unknown until evidence sets met, g... |
| [boundary_kind](boundary_kind.md) |  |
| [brief_sha](brief_sha.md) | Full SHA of the brief pin when asserted under an interview skill/brief |
| [catalog_hash](catalog_hash.md) |  |
| [category](category.md) | Rollup bucket for an ExternalSystem |
| [channel](channel.md) |  |
| [cli_version](cli_version.md) |  |
| [cloud_framework](cloud_framework.md) | The cloud framework the reference belongs to |
| [cloud_region](cloud_region.md) | The cloud provider's region id of a region boundary, for example eu-central-1... |
| [commit_sha](commit_sha.md) |  |
| [component_type](component_type.md) |  |
| [confidence](confidence.md) | How sure the scanner is of this edge, from 0 to 1 |
| [config_hash](config_hash.md) |  |
| [container_kind](container_kind.md) |  |
| [contains](contains.md) | Structural nesting (specialize range per class) |
| [control_evidence](control_evidence.md) | The code lines that set the status |
| [control_family](control_family.md) | The family of the control |
| [control_id](control_id.md) | The id of the control the line shows, for example tls or plaintext_http |
| [control_kind](control_kind.md) | What the control does, from the shared ControlKind vocabulary |
| [controls](controls.md) | The controls this policy claim, goal or goal slot is about |
| [country_code](country_code.md) | ISO 3166-1 alpha-2 code of the country a region boundary is in, for example D... |
| [covers](covers.md) | The graph elements this control covers, for example the data stores that are ... |
| [created_at](created_at.md) | When the question first appeared |
| [criterion](criterion.md) | The criterion's id in its framework, for example PR |
| [data_actions](data_actions.md) | What this element does with data |
| [data_categories](data_categories.md) | Kinds of data on this flow |
| [data_subject_categories](data_subject_categories.md) | Whose personal data this processing concerns |
| [deployed_on](deployed_on.md) | Deployment node that hosts this Instance |
| [description](description.md) |  |
| [dfd3_shape](dfd3_shape.md) | The DFD3 shape this element is drawn with |
| [dirty](dirty.md) |  |
| [discovery_source](discovery_source.md) | Former name of fact_source |
| [dpia_slot](dpia_slot.md) | Which DPIA slot this status is for |
| [dpia_slots](dpia_slots.md) | The status of each DPIA slot on each element the assessment covers |
| [ease_of_discovery](ease_of_discovery.md) | OWASP likelihood factor, ease of discovery: how easy it is for the attackers ... |
| [ease_of_exploit](ease_of_exploit.md) | OWASP likelihood factor, ease of exploit: how easy it is for the attackers to... |
| [edited_from_proposal](edited_from_proposal.md) | True when the person changed the value while accepting: asserted_value of thi... |
| [element_shape](element_shape.md) | The DFD3 shape of the element, as the STRIDE table or the LINDDUN mapping tab... |
| [end_line](end_line.md) |  |
| [ended_at_time](ended_at_time.md) |  |
| [environment](environment.md) | Environment this node or instance belongs to |
| [event_actor](event_actor.md) | Who did it: the PersonAgent for a decision (accepted, rejected, answered, dis... |
| [event_answers](event_answers.md) | The Answers an answered event names (questions |
| [event_kind](event_kind.md) | What happened |
| [event_proposal](event_proposal.md) | The proposal the event is about (proposed, accepted, rejected, withdrawn) |
| [evidence](evidence.md) | Evidence for this edge (file path, package, deployment config, section) |
| [evidence_channel](evidence_channel.md) |  |
| [evidence_kind](evidence_kind.md) |  |
| [evidence_ref](evidence_ref.md) | The file path, package name, deployment resource or section id |
| [exposes](exposes.md) | Endpoints or nodes this infrastructure makes reachable |
| [fact_id](fact_id.md) |  |
| [fact_source](fact_source.md) | The source of the Facts this activity generates |
| [factor_score](factor_score.md) | The factor's OWASP score, 0 to 9 |
| [factor_source](factor_source.md) | Where the score came from: scan or derived when a rule set it from code or di... |
| [file_path](file_path.md) |  |
| [financial_damage](financial_damage.md) | OWASP business impact factor, financial damage: how much money an exploit cou... |
| [finding_refs](finding_refs.md) | Security-event Findings (OCSF-ish) that support this node or edge |
| [flow_type](flow_type.md) |  |
| [framework](framework.md) | The external framework of the criterion |
| [framework_mappings](framework_mappings.md) | The control's references to external framework criteria |
| [framework_refs](framework_refs.md) | The cloud framework best practices this practice maps to |
| [generated_at_time](generated_at_time.md) |  |
| [git_branch](git_branch.md) |  |
| [goal](goal.md) | The interview goal id, for example well_architected |
| [had_plan](had_plan.md) |  |
| [has_data](has_data.md) | W3C DPV concepts (prefixes dpv, pd or dpx), the values of the DataCategory vo... |
| [id](id.md) |  |
| [identity_key](identity_key.md) | The fact's identity key, stable across scans of the same code |
| [impact_basis](impact_basis.md) | Which impact factors the impact uses: business when the four business factors... |
| [impact_level](impact_level.md) | Level of the impact: low below 3, medium below 6, high from 6 |
| [impact_score](impact_score.md) | Mean of the four impact factor scores named by impact_basis (technical or bus... |
| [implementation_status](implementation_status.md) | How far the control is implemented, as far as the evidence shows |
| [in_portfolio](in_portfolio.md) | Systems that belong to this Scope |
| [in_revision](in_revision.md) |  |
| [in_scope](in_scope.md) | The confirmed scope of this System, in plain text, for example which reposito... |
| [infrastructure_kind](infrastructure_kind.md) |  |
| [inside](inside.md) | The inside edge from this node to its innermost containing Boundary |
| [instantiates](instantiates.md) | The System or Container this Instance is an occurrence of |
| [interacts_with](interacts_with.md) | Architecture dependency |
| [interview_question](interview_question.md) | The question an interview asks to settle a LINDDUN threat that rules cannot e... |
| [intrusion_detection](intrusion_detection.md) | OWASP likelihood factor, intrusion detection: how likely an exploit is to be ... |
| [jurisdiction](jurisdiction.md) | Optional legal-jurisdiction grouping of a region boundary, as an uppercase co... |
| [kind](kind.md) | Person, role, or persona |
| [label](label.md) |  |
| [lawful_basis](lawful_basis.md) | The GDPR Art |
| [likelihood_level](likelihood_level.md) | Level of the likelihood: low below 3, medium below 6, high from 6 |
| [likelihood_score](likelihood_score.md) | Mean of the eight likelihood factor scores |
| [linddun_categories](linddun_categories.md) | LINDDUN privacy threat categories that apply to this element, as stride_categ... |
| [linddun_category](linddun_category.md) | The LINDDUN category of this threat |
| [line](line.md) | Line number in the file, counted from 1 |
| [location](location.md) | Optional file, span, resource, or event locator |
| [loss_of_accountability](loss_of_accountability.md) | OWASP technical impact factor, loss of accountability: whether the attackers'... |
| [loss_of_availability](loss_of_availability.md) | OWASP technical impact factor, loss of availability: how much service could b... |
| [loss_of_confidentiality](loss_of_confidentiality.md) | OWASP technical impact factor, loss of confidentiality: how much data could b... |
| [loss_of_integrity](loss_of_integrity.md) | OWASP technical impact factor, loss of integrity: how much data could be corr... |
| [mapping_relation](mapping_relation.md) | How the control relates to the criterion |
| [mcp_client](mcp_client.md) | The MCP client (assistant) that ran an AgentSession, for example its product ... |
| [measure_type](measure_type.md) | Whether the measure is technical, organisational, legal or physical |
| [mitigated_by](mitigated_by.md) | The controls that mitigate this threat, by id |
| [mitigates](mitigates.md) | The ids of the threat records (LINDDUN or STRIDE) this measure mitigates |
| [mitigations](mitigations.md) | The measures that address the risks |
| [name](name.md) |  |
| [necessity_assessment](necessity_assessment.md) | The conclusion of the necessity and proportionality assessment (Art |
| [necessity_justification](necessity_justification.md) | Why the processing is, or is not, necessary and proportionate, in plain text |
| [node_kind](node_kind.md) |  |
| [non_compliance_exposure](non_compliance_exposure.md) | OWASP business impact factor, non-compliance: how much exposure to regulatory... |
| [occurrence_count](occurrence_count.md) |  |
| [ocsf_category](ocsf_category.md) | Optional OCSF category name or uid |
| [ocsf_class_uid](ocsf_class_uid.md) | Optional OCSF class_uid or equivalent class identifier |
| [on_behalf_of](on_behalf_of.md) | The PersonAgent the agent acted for: the signed-in user of the MCP session |
| [pack](pack.md) | The rule pack the rule belongs to, the first part of the rule id (for example... |
| [pack_version](pack_version.md) | Version of the rule pack, for example v3, when the rule id does not already c... |
| [pillar](pillar.md) | The Well-Architected pillar this belongs to |
| [practice](practice.md) | The practice this assessment is about |
| [practices](practices.md) | The practices an answer to this slot is evidence for |
| [privacy_violation](privacy_violation.md) | OWASP business impact factor, privacy violation: how many people's personal d... |
| [produced_by_rules](produced_by_rules.md) | The scanner rules that produced this fact |
| [project_name](project_name.md) |  |
| [property_evidence](property_evidence.md) | The diagram properties that set the status or made the threat apply |
| [property_path](property_path.md) | Path of the property on the element, for example flow |
| [property_value](property_value.md) | The value the property had when the rule ran, written as text, for example no... |
| [proposal_status](proposal_status.md) | Pending, accepted, rejected or withdrawn |
| [proposed_at](proposed_at.md) | When the proposal was filed |
| [proposed_by](proposed_by.md) | The SoftwareAgent that proposed: the model or tool, named in its label (for e... |
| [proposed_value](proposed_value.md) | The value the agent proposes for the question's asserted_slot, in the shape o... |
| [protocol](protocol.md) |  |
| [provenance_method](provenance_method.md) | How the value is known: read_from_code, inferred, ambiguous, name_matched or ... |
| [purpose](purpose.md) | Why this flow exists |
| [qualified_association](qualified_association.md) |  |
| [question_key](question_key.md) | The dedup key of the question: element key plus slot, one question per key |
| [question_kind](question_kind.md) | The kind of question: general_context, element_property, flow_categories, thr... |
| [question_priority](question_priority.md) | How far answering this unknown factor could move the overall severity, in ste... |
| [question_status](question_status.md) | Open, proposed, answered or dismissed |
| [raised_by_source](raised_by_source.md) | What raised the question: derived for a rule over the knowledge base (the kb ... |
| [rates](rates.md) | The STRIDE Threat or LinddunThreat this rating is for |
| [rationale](rationale.md) | Why the code or the context shows this value, in a sentence or two, as the ag... |
| [raw_evidence_ref](raw_evidence_ref.md) | Pointer to unedited transcript, notes, API dump, or the agent's cited code lo... |
| [reason](reason.md) | One-line, human-readable reason the rule exists or fired |
| [recipient](recipient.md) | URI of the element that receives the data, such as an ExternalSystem |
| [recipient_role](recipient_role.md) | The recipient's GDPR role |
| [recipients](recipients.md) | The recipients of the assessed personal data and their GDPR roles |
| [reference](reference.md) | The framework's id for the best practice or recommendation (REL13-BP01, RE:04... |
| [relationship](relationship.md) |  |
| [reputation_damage](reputation_damage.md) | OWASP business impact factor, reputation damage: whether an exploit would har... |
| [retention_duration](retention_duration.md) | The kind of limit on how long the recipient keeps the data: transient, a fixe... |
| [retention_period](retention_period.md) | How long the data is kept, as an ISO 8601 duration, for example P90D or P6Y |
| [retention_policy](retention_policy.md) | The retention policy or schedule entry that sets the limit: a name, section o... |
| [retention_trigger](retention_trigger.md) | The event or date that ends retention, in plain text or as an ISO 8601 date, ... |
| [reviewed_at](reviewed_at.md) | When reviewer approved the land (paired with reviewer) |
| [reviewer](reviewer.md) | Human who approved landing an interview- or agent-sourced Fact into living KB... |
| [risks](risks.md) | The risks to data subjects that the DPIA weighs, as the ids of threat records... |
| [root_commit_sha](root_commit_sha.md) |  |
| [routes_to](routes_to.md) | Where this infrastructure forwards traffic |
| [runs_on](runs_on.md) | Alias of hosted-on when emphasizing runtime rather than placement |
| [scan_root](scan_root.md) |  |
| [scanner_commit](scanner_commit.md) |  |
| [scanner_control_ids](scanner_control_ids.md) | The scanner's control ids that are evidence of this control, as written in Co... |
| [scanner_version](scanner_version.md) |  |
| [sends_data_to](sends_data_to.md) | Privacy/data-flow edges originating at this node |
| [settles](settles.md) | The records whose interview_question this question carries: the LinddunThreat... |
| [severity](severity.md) | Overall risk severity from the OWASP matrix of likelihood_level and impact_le... |
| [severity_ceiling](severity_ceiling.md) | The severity if every unknown factor scored 9: the most severe the threat can... |
| [severity_floor](severity_floor.md) | The severity if every unknown factor scored 0: the least severe the threat ca... |
| [skill_sha](skill_sha.md) | Full SHA of the skill contract when asserted under an interview |
| [slot_name](slot_name.md) | The token answers use as asserted_slot, in snake case |
| [slot_status](slot_status.md) | Whether the slot is unknown, answered, or not applicable |
| [slot_target](slot_target.md) | What an answer to the slot is about (the kind of element asserts names) |
| [slot_template](slot_template.md) | The slot whose answer settles this assessment |
| [slot_templates](slot_templates.md) | The goal's slot templates |
| [source](source.md) | Origin of a reified association (Association |
| [special_category_condition](special_category_condition.md) | The GDPR Art |
| [start_line](start_line.md) |  |
| [started_at_time](started_at_time.md) |  |
| [status_rule](status_rule.md) | The status rule that set a mitigated or open status |
| [stride_categories](stride_categories.md) | STRIDE threat categories that apply to this element |
| [stride_category](stride_category.md) | The STRIDE category of this threat |
| [structure_graph](structure_graph.md) |  |
| [sub_type](sub_type.md) |  |
| [supersedes](supersedes.md) | Prior Fact this assertion replaces |
| [target](target.md) | Destination of a reified association |
| [target_scope](target_scope.md) |  |
| [third_country](third_country.md) | The country outside the EEA that the data is transferred to, as an ISO 3166-1... |
| [threat_agent_motive](threat_agent_motive.md) | OWASP likelihood factor, threat agent motive: how motivated the attackers are... |
| [threat_agent_opportunity](threat_agent_opportunity.md) | OWASP likelihood factor, threat agent opportunity: what resources and access ... |
| [threat_agent_size](threat_agent_size.md) | OWASP likelihood factor, threat agent size: how large the group of possible a... |
| [threat_agent_skill_level](threat_agent_skill_level.md) | OWASP likelihood factor, threat agent skill level: how technically skilled th... |
| [threat_status](threat_status.md) | The status the rules gave this threat: unknown, or mitigated or open when evi... |
| [transfer_mechanism](transfer_mechanism.md) | The GDPR Chapter V mechanism for the transfer to third_country, or none |
| [transport](transport.md) |  |
| [triage_status](triage_status.md) | Where the threat is in triage: proposed until a person confirms it, accepts t... |
| [used](used.md) |  |
| [uses](uses.md) | Use/dependency edge distinct from data movement |
| [value_enum](value_enum.md) | The name of the ontology enum whose values an enum-valued slot takes, for exa... |
| [value_kind](value_kind.md) | The shape of asserted_value in an answer to the slot |
| [value_when_proposed](value_when_proposed.md) | The value of the slot when the agent proposed, so accepting can warn that it ... |
| [vulnerability_awareness](vulnerability_awareness.md) | OWASP likelihood factor, awareness: how well known the weakness is to the att... |
| [was_associated_with](was_associated_with.md) | SoftwareAgent or PersonAgent |
| [was_attributed_to](was_attributed_to.md) |  |
| [was_derived_from](was_derived_from.md) | The entities this one was derived from, such as the source regions that are a... |
| [was_generated_by](was_generated_by.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... |
| [was_informed_by](was_informed_by.md) | Activities whose output this activity used, such as the ScanRun an InferenceR... |
| [was_revision_of](was_revision_of.md) |  |


## Enumerations

| Enumeration | Description |
| --- | --- |
| [ActorKind](ActorKind.md) | How an Actor should be interpreted on C4 context/landscape views |
| [AnswerAction](AnswerAction.md) |  |
| [AnswerSource](AnswerSource.md) | The activity that produced an answer in the knowledge base |
| [BoundaryEvidenceKind](BoundaryEvidenceKind.md) | Where the evidence for an inside edge comes from |
| [BoundaryKind](BoundaryKind.md) | What kind of boundary a Boundary node is |
| [CloudFramework](CloudFramework.md) | A cloud provider's Well-Architected framework, cited as a reference only |
| [ContainerKind](ContainerKind.md) | C4 container is an application or a data store inside a System |
| [ControlFamily](ControlFamily.md) | The family of a control |
| [ControlFramework](ControlFramework.md) | A framework a control maps to |
| [ControlImplementationStatus](ControlImplementationStatus.md) | The implementation status of a control |
| [ControlKind](ControlKind.md) | What a control does |
| [DataAction](DataAction.md) | What an element does with data |
| [DataCategory](DataCategory.md) | Kind of data moving on a sends_data_to edge, as a DPV, DPV-PD or dpx concept |
| [DataSubjectCategory](DataSubjectCategory.md) | Category of data subject whose personal data a flow carries or a system proce... |
| [DeploymentNodeKind](DeploymentNodeKind.md) | Nestable deployment node kinds (C4 deployment) |
| [Dfd3Shape](Dfd3Shape.md) | The DFD3 shape an element is drawn with |
| [DpiaSlotName](DpiaSlotName.md) | The slots of the DPIA interview goal |
| [EvidenceChannel](EvidenceChannel.md) | Where the evidence for a fact was read |
| [ExternalSystemCategory](ExternalSystemCategory.md) | Category for an external (out-of-scope) system |
| [FactSource](FactSource.md) | Immutable channel a Fact came from: the kind of activity that generated it |
| [ImpactBasis](ImpactBasis.md) | Which OWASP impact factors gave the impact score of a rating |
| [InfrastructureNodeKind](InfrastructureNodeKind.md) | Supporting infrastructure on a deployment diagram |
| [LawfulBasis](LawfulBasis.md) | GDPR Art |
| [LinddunCategory](LinddunCategory.md) | LINDDUN privacy threat category of a threat record |
| [MappingRelation](MappingRelation.md) | How a control relates to a framework criterion, as the SKOS mapping propertie... |
| [MeasureType](MeasureType.md) | Kind of measure that mitigates a privacy risk |
| [NecessityAssessment](NecessityAssessment.md) | Conclusion of a DPIA's necessity and proportionality assessment |
| [OwaspLevel](OwaspLevel.md) | Level of an OWASP likelihood or impact score (the mean of its factors, 0 to 9... |
| [OwaspSeverity](OwaspSeverity.md) | Overall risk severity from the OWASP matrix of likelihood level and impact le... |
| [PillarAssessmentStatus](PillarAssessmentStatus.md) | Whether a workload follows a Well-Architected practice |
| [ProposalStatus](ProposalStatus.md) | Status of one ProposedAnswer |
| [ProvenanceMethod](ProvenanceMethod.md) | How a value is known: read from code, inferred, ambiguous, matched by name, o... |
| [Purpose](Purpose.md) | Processing or transfer purpose on a sends_data_to edge |
| [QuestionBand](QuestionBand.md) | The priority band of a Question |
| [QuestionEventKind](QuestionEventKind.md) | The kind of a QuestionEvent |
| [QuestionKind](QuestionKind.md) | The kind of a Question |
| [QuestionStatus](QuestionStatus.md) | Status of one Question |
| [RecipientRole](RecipientRole.md) | GDPR role of a recipient of personal data |
| [RetentionDuration](RetentionDuration.md) | Kind of retention limit on personal data |
| [SlotStatus](SlotStatus.md) | Status of one slot of an interview goal on one element |
| [SlotTarget](SlotTarget.md) | The kind of graph element an answer to a slot is about: the Fact's asserts |
| [SlotValueKind](SlotValueKind.md) | The shape of the asserted_value an answer to a slot carries |
| [Soc2CriteriaSeries](Soc2CriteriaSeries.md) | The series of the SOC 2 Trust Services Criteria, by id, with DataParade's sho... |
| [SpecialCategoryCondition](SpecialCategoryCondition.md) | GDPR Art |
| [StrideCategory](StrideCategory.md) | STRIDE threat category that applies to a diagram element |
| [ThreatStatus](ThreatStatus.md) | The status the scanner rules give a threat |
| [ThreatTriageStatus](ThreatTriageStatus.md) | Triage status of a threat record |
| [TransferMechanism](TransferMechanism.md) | GDPR Chapter V mechanism for a transfer of personal data to a third country |
| [WellArchitectedPillar](WellArchitectedPillar.md) | A Well-Architected pillar: a non-functional area of a workload that design qu... |
| [WellArchitectedSecurityQuestion](WellArchitectedSecurityQuestion.md) | The questions of the AWS Well-Architected security pillar, by id, with DataPa... |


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
