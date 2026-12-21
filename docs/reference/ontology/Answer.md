---
search:
  boost: 10.0
---

# Class: Answer 


_An answer about a graph element, as answers.json keeps it, and a kind of Fact: a sourced assertion whose source is interview, review or agent (not scan, cloud or derived, which stay in facts.json; DATAP-894's ai is the deprecated alias of agent). It inherits what a Fact has (source, asserted_at, asserts, asserted_slot, asserted_value, raw_evidence_ref, reviewer, reviewed_at, was_generated_by, supersedes, provenance_method), including the rule that an agent Fact names a reviewer. It adds what makes it an answer: the Question it answers (answers_question), the proposal a person accepted (accepted_proposal, with edited_from_proposal when the person changed the value), the action (set or remove) and the KB's own ids (DATAP-1079). A later answer for the same element and slot replaces an earlier one through supersedes. Before 0.10.0 an Answer was a separate kind of provenance entity with answer_source, generated_at_time and was_revision_of; see docs/migrations/0.10.0.md._



<div data-search-exclude markdown="1">



URI: [dp:Answer](https://w3id.org/dataparade/ontology/Answer)





```mermaid
 classDiagram
    class Answer
    click Answer href "../Answer/"
      Fact <|-- Answer
        click Fact href "../Fact/"
      
      Answer : accepted_proposal
        
          
    
        
        
        Answer --> "0..1" ProposedAnswer : accepted_proposal
        click ProposedAnswer href "../ProposedAnswer/"
    

        
      Answer : answer_action
        
          
    
        
        
        Answer --> "0..1" AnswerAction : answer_action
        click AnswerAction href "../AnswerAction/"
    

        
      Answer : answer_id
        
      Answer : answers_question
        
          
    
        
        
        Answer --> "0..1" Question : answers_question
        click Question href "../Question/"
    

        
      Answer : asserted_at
        
      Answer : asserted_slot
        
      Answer : asserted_value
        
      Answer : asserts
        
      Answer : brief_sha
        
      Answer : description
        
      Answer : edited_from_proposal
        
      Answer : has_data
        
      Answer : id
        
      Answer : identity_key
        
      Answer : location
        
      Answer : name
        
      Answer : produced_by_rules
        
          
    
        
        
        Answer --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      Answer : provenance_method
        
          
    
        
        
        Answer --> "0..1" ProvenanceMethod : provenance_method
        click ProvenanceMethod href "../ProvenanceMethod/"
    

        
      Answer : raw_evidence_ref
        
      Answer : reviewed_at
        
      Answer : reviewer
        
      Answer : skill_sha
        
      Answer : source
        
          
    
        
        
        Answer --> "1" FactSource : source
        click FactSource href "../FactSource/"
    

        
      Answer : supersedes
        
          
    
        
        
        Answer --> "0..1" Fact : supersedes
        click Fact href "../Fact/"
    

        
      Answer : was_attributed_to
        
          
    
        
        
        Answer --> "0..1" PersonAgent : was_attributed_to
        click PersonAgent href "../PersonAgent/"
    

        
      Answer : was_generated_by
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Fact](Fact.md)
        * **Answer**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [answer_id](answer_id.md) | 0..1 <br/> [String](String.md) | The id of the entry in answers | direct |
| [answer_action](answer_action.md) | 0..1 <br/> [AnswerAction](AnswerAction.md) |  | direct |
| [identity_key](identity_key.md) | 0..1 <br/> [String](String.md) | The fact's identity key, stable across scans of the same code | direct |
| [has_data](has_data.md) | * <br/> [Uriorcurie](Uriorcurie.md) | W3C DPV concepts (prefixes dpv, pd or dpx), the values of the DataCategory vo... | direct |
| [was_attributed_to](was_attributed_to.md) | 0..1 <br/> [PersonAgent](PersonAgent.md) | The person who gave the answer, or who accepted the proposal it comes from | direct |
| [answers_question](answers_question.md) | 0..1 <br/> [Question](Question.md) | The question a proposal or an answer is for | direct |
| [accepted_proposal](accepted_proposal.md) | 0..1 <br/> [ProposedAnswer](ProposedAnswer.md) | The proposal a person accepted to give this answer | direct |
| [edited_from_proposal](edited_from_proposal.md) | 0..1 <br/> [Boolean](Boolean.md) | True when the person changed the value while accepting: asserted_value of thi... | direct |
| [source](source.md) | 1 <br/> [FactSource](FactSource.md) | Immutable after create | [Fact](Fact.md) |
| [asserted_at](asserted_at.md) | 1 <br/> [Datetime](Datetime.md) | When the assertion was made or observed | [Fact](Fact.md) |
| [asserts](asserts.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | URI of the graph entity or association instance this Fact asserts (e | [Fact](Fact.md) |
| [asserted_slot](asserted_slot.md) | 0..1 <br/> [String](String.md) | Which attribute on asserts is being set (e | [Fact](Fact.md) |
| [asserted_value](asserted_value.md) | 0..1 <br/> [String](String.md) | Ontology-shaped value for asserted_slot (enum token, JSON-encoded enum list, ... | [Fact](Fact.md) |
| [location](location.md) | 0..1 <br/> [String](String.md) | Optional file, span, resource, or event locator | [Fact](Fact.md) |
| [raw_evidence_ref](raw_evidence_ref.md) | 0..1 <br/> [String](String.md) | Pointer to unedited transcript, notes, API dump, or the agent's cited code lo... | [Fact](Fact.md) |
| [reviewer](reviewer.md) | 0..1 <br/> [String](String.md) | The person who confirmed the Fact: who approved landing an interview- or agen... | [Fact](Fact.md) |
| [reviewed_at](reviewed_at.md) | 0..1 <br/> [Datetime](Datetime.md) | When reviewer approved the land (paired with reviewer) | [Fact](Fact.md) |
| [brief_sha](brief_sha.md) | 0..1 <br/> [String](String.md) | Full SHA of the brief pin when asserted under an interview skill/brief | [Fact](Fact.md) |
| [skill_sha](skill_sha.md) | 0..1 <br/> [String](String.md) | Full SHA of the skill contract when asserted under an interview | [Fact](Fact.md) |
| [supersedes](supersedes.md) | 0..1 <br/> [Fact](Fact.md) | Prior Fact this assertion replaces | [Fact](Fact.md) |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced the answer: an InterviewSession or ReviewSession f... | [Fact](Fact.md) |
| [provenance_method](provenance_method.md) | 0..1 <br/> [ProvenanceMethod](ProvenanceMethod.md) | How the value is known: read_from_code, inferred, ambiguous, name_matched or ... | [Fact](Fact.md) |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The rules that fired to produce this Fact, as on a ScanFact (DATAP-1009): for... | [Fact](Fact.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [RiskFactorRating](RiskFactorRating.md) | [answered_by](answered_by.md) | range | [Answer](Answer.md) |
| [QuestionEvent](QuestionEvent.md) | [event_answers](event_answers.md) | range | [Answer](Answer.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'accepted_proposal': {'value_presence': 'PRESENT'}}``` |```{'source': {'equals_string_in': ['agent', 'ai', 'review']}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'edited_from_proposal': {'value_presence': 'PRESENT'}}``` |```{'source': {'equals_string': 'review'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'accepted_proposal': {'value_presence': 'PRESENT'}, 'source': {'equals_string': 'review'}}``` |```{'edited_from_proposal': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'edited_from_proposal': {'value_presence': 'PRESENT'}}``` |```{'accepted_proposal': {'required': True}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Answer |
| native | dp:Answer |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Answer
description: 'An answer about a graph element, as answers.json keeps it, and a kind
  of Fact: a sourced assertion whose source is interview, review or agent (not scan,
  cloud or derived, which stay in facts.json; DATAP-894''s ai is the deprecated alias
  of agent). It inherits what a Fact has (source, asserted_at, asserts, asserted_slot,
  asserted_value, raw_evidence_ref, reviewer, reviewed_at, was_generated_by, supersedes,
  provenance_method), including the rule that an agent Fact names a reviewer. It adds
  what makes it an answer: the Question it answers (answers_question), the proposal
  a person accepted (accepted_proposal, with edited_from_proposal when the person
  changed the value), the action (set or remove) and the KB''s own ids (DATAP-1079).
  A later answer for the same element and slot replaces an earlier one through supersedes.
  Before 0.10.0 an Answer was a separate kind of provenance entity with answer_source,
  generated_at_time and was_revision_of; see docs/migrations/0.10.0.md.'
from_schema: https://w3id.org/dataparade/ontology
is_a: Fact
slots:
- id
- answer_id
- answer_action
- identity_key
- has_data
- was_attributed_to
- answers_question
- accepted_proposal
- edited_from_proposal
slot_usage:
  was_attributed_to:
    name: was_attributed_to
    description: The person who gave the answer, or who accepted the proposal it comes
      from. The same person as reviewer, as a PersonAgent.
  was_generated_by:
    name: was_generated_by
    description: 'The activity that produced the answer: an InterviewSession or ReviewSession
      for a person''s answer (including an edited accept), or the AgentSession of
      the proposal for an accepted proposal that nobody edited.'
rules:
- preconditions:
    slot_conditions:
      accepted_proposal:
        name: accepted_proposal
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      source:
        name: source
        equals_string_in:
        - agent
        - ai
        - review
  description: An answer that comes from an accepted proposal has source agent (unedited,
    and so a reviewer) or review (edited).
- preconditions:
    slot_conditions:
      edited_from_proposal:
        name: edited_from_proposal
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      source:
        name: source
        equals_string: review
  description: A person who edits the value while accepting a proposal gives their
    own answer, with source review.
- preconditions:
    slot_conditions:
      accepted_proposal:
        name: accepted_proposal
        value_presence: PRESENT
      source:
        name: source
        equals_string: review
  postconditions:
    slot_conditions:
      edited_from_proposal:
        name: edited_from_proposal
        required: true
  description: An answer from an accepted proposal with source review is an edit of
    it.
- preconditions:
    slot_conditions:
      edited_from_proposal:
        name: edited_from_proposal
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      accepted_proposal:
        name: accepted_proposal
        required: true
  description: Only an answer that comes from an accepted proposal can be an edit
    of it.

```
</details>

### Induced

<details>
```yaml
name: Answer
description: 'An answer about a graph element, as answers.json keeps it, and a kind
  of Fact: a sourced assertion whose source is interview, review or agent (not scan,
  cloud or derived, which stay in facts.json; DATAP-894''s ai is the deprecated alias
  of agent). It inherits what a Fact has (source, asserted_at, asserts, asserted_slot,
  asserted_value, raw_evidence_ref, reviewer, reviewed_at, was_generated_by, supersedes,
  provenance_method), including the rule that an agent Fact names a reviewer. It adds
  what makes it an answer: the Question it answers (answers_question), the proposal
  a person accepted (accepted_proposal, with edited_from_proposal when the person
  changed the value), the action (set or remove) and the KB''s own ids (DATAP-1079).
  A later answer for the same element and slot replaces an earlier one through supersedes.
  Before 0.10.0 an Answer was a separate kind of provenance entity with answer_source,
  generated_at_time and was_revision_of; see docs/migrations/0.10.0.md.'
from_schema: https://w3id.org/dataparade/ontology
is_a: Fact
slot_usage:
  was_attributed_to:
    name: was_attributed_to
    description: The person who gave the answer, or who accepted the proposal it comes
      from. The same person as reviewer, as a PersonAgent.
  was_generated_by:
    name: was_generated_by
    description: 'The activity that produced the answer: an InterviewSession or ReviewSession
      for a person''s answer (including an edited accept), or the AgentSession of
      the proposal for an accepted proposal that nobody edited.'
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Answer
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
  answer_id:
    name: answer_id
    description: The id of the entry in answers.json or interview-facts.json.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Answer
    range: string
  answer_action:
    name: answer_action
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Answer
    range: AnswerAction
  identity_key:
    name: identity_key
    description: The fact's identity key, stable across scans of the same code.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - ScanFact
    - Answer
    range: string
  has_data:
    name: has_data
    description: W3C DPV concepts (prefixes dpv, pd or dpx), the values of the DataCategory
      vocabulary.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: dpv:hasData
    owner: Answer
    domain_of:
    - DataFlowFact
    - DataItemFact
    - Answer
    range: uriorcurie
    multivalued: true
  was_attributed_to:
    name: was_attributed_to
    description: The person who gave the answer, or who accepted the proposal it comes
      from. The same person as reviewer, as a PersonAgent.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasAttributedTo
    owner: Answer
    domain_of:
    - Answer
    range: PersonAgent
  answers_question:
    name: answers_question
    description: The question a proposal or an answer is for. In questions.json the
      proposals and the answer are nested in the question; here they point at it.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Answer
    - ProposedAnswer
    range: Question
  accepted_proposal:
    name: accepted_proposal
    description: 'The proposal a person accepted to give this answer. Absent when
      a person answered directly. The answer''s asserted_value is the final value:
      the proposal''s proposed_value, or the person''s edit of it (edited_from_proposal).'
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Answer
    domain_of:
    - Answer
    range: ProposedAnswer
  edited_from_proposal:
    name: edited_from_proposal
    description: 'True when the person changed the value while accepting: asserted_value
      of this Answer differs from the proposed_value of accepted_proposal. Then the
      Answer is the person''s own: source review, the person in was_attributed_to
      and reviewer. False or absent when the accepted value is the proposed one: source
      agent. Only on an Answer with accepted_proposal. The final value is always the
      Answer''s own asserted_value; the proposal keeps the agent''s original proposed_value,
      so both are retained. Write it only when true and leave it out otherwise: the
      schema treats a present value as an edit (LinkML rules cannot test for the boolean
      value itself).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Answer
    range: boolean
  source:
    name: source
    description: Immutable after create. Never retcon source (e.g. interview → scan).
      Corrections use a new Fact with supersedes.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Association
    - Fact
    - ThreatRecord
    - DataFlowFact
    - PillarAssessment
    range: FactSource
    required: true
  asserted_at:
    name: asserted_at
    description: When the assertion was made or observed.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - prov:generatedAtTime
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    range: datetime
    required: true
  asserts:
    name: asserts
    description: URI of the graph entity or association instance this Fact asserts
      (e.g. Actor, System, SendsDataTo edge object).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - DpiaSlot
    - PillarAssessment
    - Question
    - ProposedAnswer
    range: uriorcurie
    required: true
  asserted_slot:
    name: asserted_slot
    description: Which attribute on asserts is being set (e.g. actor_kind, data_categories,
      purpose, in_scope). Omit when the Fact asserts entity existence only.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - Question
    range: string
  asserted_value:
    name: asserted_value
    description: Ontology-shaped value for asserted_slot (enum token, JSON-encoded
      enum list, or approved text per slot rules).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    range: string
  location:
    name: location
    description: Optional file, span, resource, or event locator.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - prov:atLocation
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - Finding
    range: string
  raw_evidence_ref:
    name: raw_evidence_ref
    description: Pointer to unedited transcript, notes, API dump, or the agent's cited
      code locations. Required for interview-sourced Facts that land in living KB;
      recommended for scan, cloud and agent. Not mapper-only JSON.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - prov:hadPrimarySource
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - PillarAssessment
    range: string
  reviewer:
    name: reviewer
    description: 'The person who confirmed the Fact: who approved landing an interview-
      or agent-sourced Fact, who set the value of a review-sourced Fact, or who confirmed
      a Fact whose provenance_method is confirmed_by_person. Must be a person, not
      a model, coding agent or automated rubric pass.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: string
  reviewed_at:
    name: reviewed_at
    description: When reviewer approved the land (paired with reviewer).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: datetime
  brief_sha:
    name: brief_sha
    description: Full SHA of the brief pin when asserted under an interview skill/brief.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - InterviewBrief
    range: string
  skill_sha:
    name: skill_sha
    description: Full SHA of the skill contract when asserted under an interview.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - InterviewSkill
    range: string
  supersedes:
    name: supersedes
    description: Prior Fact this assertion replaces. Use for audit; no silent overwrite
      or source retcon.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - prov:wasRevisionOf
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    range: Fact
  was_generated_by:
    name: was_generated_by
    description: 'The activity that produced the answer: an InterviewSession or ReviewSession
      for a person''s answer (including an edited accept), or the AgentSession of
      the proposal for an accepted proposal that nobody edited.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasGeneratedBy
    owner: Answer
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - PillarAssessment
    - RiskRating
    - ProposedAnswer
    range: uriorcurie
  provenance_method:
    name: provenance_method
    description: 'How the value is known: read_from_code, inferred, ambiguous, name_matched
      or confirmed_by_person (DATAP-1059). Optional. Source says who or what produced
      the Fact; method says how sure we are of each step that supports it. Not specific
      to Fact, so other records can reuse it.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    range: ProvenanceMethod
  produced_by_rules:
    name: produced_by_rules
    description: 'The rules that fired to produce this Fact, as on a ScanFact (DATAP-1009):
      for example the scanner rule that read the value, or the rule that matched a
      name. Each resolves to a Rule with its reason.'
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:hadPlan
    rank: 1000
    owner: Answer
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - RiskFactorRating
    - Question
    range: Rule
    multivalued: true
  name:
    name: name
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Answer
    domain_of:
    - NamedThing
    - Mitigation
    - Control
    - SlotTemplate
    - WellArchitectedPractice
    - PillarAssessment
    range: string
rules:
- preconditions:
    slot_conditions:
      accepted_proposal:
        name: accepted_proposal
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      source:
        name: source
        equals_string_in:
        - agent
        - ai
        - review
  description: An answer that comes from an accepted proposal has source agent (unedited,
    and so a reviewer) or review (edited).
- preconditions:
    slot_conditions:
      edited_from_proposal:
        name: edited_from_proposal
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      source:
        name: source
        equals_string: review
  description: A person who edits the value while accepting a proposal gives their
    own answer, with source review.
- preconditions:
    slot_conditions:
      accepted_proposal:
        name: accepted_proposal
        value_presence: PRESENT
      source:
        name: source
        equals_string: review
  postconditions:
    slot_conditions:
      edited_from_proposal:
        name: edited_from_proposal
        required: true
  description: An answer from an accepted proposal with source review is an edit of
    it.
- preconditions:
    slot_conditions:
      edited_from_proposal:
        name: edited_from_proposal
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      accepted_proposal:
        name: accepted_proposal
        required: true
  description: Only an answer that comes from an accepted proposal can be an edit
    of it.

```
</details></div>