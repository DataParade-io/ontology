---
search:
  boost: 10.0
---

# Class: QuestionEvent 


_One step in the life of a question or of one of its proposals: created, proposed, accepted, rejected, withdrawn, answered, reopened or dismissed (QuestionEventKind), who did it and when. The events of a question are its decision provenance, in the order of started_at_time. An event happens at one moment: started_at_time is that moment and ended_at_time is left out. A prov:Activity, so the acting person or agent is its prov:wasAssociatedWith. The events are the record. question_status and proposal_status are derived summaries of them, stored for filtering._



<div data-search-exclude markdown="1">



URI: [dp:QuestionEvent](https://w3id.org/dataparade/ontology/QuestionEvent)





```mermaid
 classDiagram
    class QuestionEvent
    click QuestionEvent href "../QuestionEvent/"
      ProvenanceActivity <|-- QuestionEvent
        click ProvenanceActivity href "../ProvenanceActivity/"
      
      QuestionEvent : about_question
        
          
    
        
        
        QuestionEvent --> "1" Question : about_question
        click Question href "../Question/"
    

        
      QuestionEvent : ended_at_time
        
      QuestionEvent : event_actor
        
      QuestionEvent : event_answers
        
          
    
        
        
        QuestionEvent --> "*" Answer : event_answers
        click Answer href "../Answer/"
    

        
      QuestionEvent : event_kind
        
          
    
        
        
        QuestionEvent --> "1" QuestionEventKind : event_kind
        click QuestionEventKind href "../QuestionEventKind/"
    

        
      QuestionEvent : event_proposal
        
          
    
        
        
        QuestionEvent --> "0..1" ProposedAnswer : event_proposal
        click ProposedAnswer href "../ProposedAnswer/"
    

        
      QuestionEvent : id
        
      QuestionEvent : label
        
      QuestionEvent : qualified_association
        
          
    
        
        
        QuestionEvent --> "0..1" QualifiedAssociation : qualified_association
        click QualifiedAssociation href "../QualifiedAssociation/"
    

        
      QuestionEvent : started_at_time
        
      QuestionEvent : used
        
          
    
        
        
        QuestionEvent --> "*" ProvenanceEntity : used
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      QuestionEvent : was_associated_with
        
      
```





## Inheritance
* [ProvenanceActivity](ProvenanceActivity.md)
    * **QuestionEvent**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [event_kind](event_kind.md) | 1 <br/> [QuestionEventKind](QuestionEventKind.md) | What happened | direct |
| [about_question](about_question.md) | 1 <br/> [Question](Question.md) | The question the event is about | direct |
| [event_proposal](event_proposal.md) | 0..1 <br/> [ProposedAnswer](ProposedAnswer.md) | The proposal the event is about (proposed, accepted, rejected, withdrawn) | direct |
| [event_answers](event_answers.md) | * <br/> [Answer](Answer.md) | The Answers an answered event names (questions | direct |
| [event_actor](event_actor.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | Who did it: the PersonAgent for a decision (accepted, rejected, answered, dis... | direct |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [started_at_time](started_at_time.md) | 1 <br/> [Datetime](Datetime.md) | When the step happened (questions | [ProvenanceActivity](ProvenanceActivity.md) |
| [ended_at_time](ended_at_time.md) | 0..1 <br/> [Datetime](Datetime.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [used](used.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [was_associated_with](was_associated_with.md) | * <br/> [Uriorcurie](Uriorcurie.md) | SoftwareAgent or PersonAgent | [ProvenanceActivity](ProvenanceActivity.md) |
| [qualified_association](qualified_association.md) | 0..1 <br/> [QualifiedAssociation](QualifiedAssociation.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |







## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'event_kind': {'equals_string_in': ['proposed', 'accepted', 'rejected', 'withdrawn']}}``` |```{'event_proposal': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'event_kind': {'equals_string': 'answered'}}``` |```{'event_answers': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'event_kind': {'equals_string_in': ['proposed', 'accepted', 'rejected', 'withdrawn', 'answered', 'dismissed']}}``` |```{'event_actor': {'required': True}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:QuestionEvent |
| native | dp:QuestionEvent |
| broad | prov:Activity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: QuestionEvent
description: 'One step in the life of a question or of one of its proposals: created,
  proposed, accepted, rejected, withdrawn, answered, reopened or dismissed (QuestionEventKind),
  who did it and when. The events of a question are its decision provenance, in the
  order of started_at_time. An event happens at one moment: started_at_time is that
  moment and ended_at_time is left out. A prov:Activity, so the acting person or agent
  is its prov:wasAssociatedWith. The events are the record. question_status and proposal_status
  are derived summaries of them, stored for filtering.'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Activity
is_a: ProvenanceActivity
slots:
- id
- event_kind
- about_question
- event_proposal
- event_answers
- event_actor
slot_usage:
  started_at_time:
    name: started_at_time
    description: When the step happened (questions.json at; the app's createdAt or
      reviewedAt).
    required: true
  event_kind:
    name: event_kind
    required: true
  about_question:
    name: about_question
    required: true
rules:
- preconditions:
    slot_conditions:
      event_kind:
        name: event_kind
        equals_string_in:
        - proposed
        - accepted
        - rejected
        - withdrawn
  postconditions:
    slot_conditions:
      event_proposal:
        name: event_proposal
        required: true
  description: An event about a proposal names the proposal.
- preconditions:
    slot_conditions:
      event_kind:
        name: event_kind
        equals_string: answered
  postconditions:
    slot_conditions:
      event_answers:
        name: event_answers
        required: true
  description: An answered event names the Answers.
- preconditions:
    slot_conditions:
      event_kind:
        name: event_kind
        equals_string_in:
        - proposed
        - accepted
        - rejected
        - withdrawn
        - answered
        - dismissed
  postconditions:
    slot_conditions:
      event_actor:
        name: event_actor
        required: true
  description: A step that someone decided names who.

```
</details>

### Induced

<details>
```yaml
name: QuestionEvent
description: 'One step in the life of a question or of one of its proposals: created,
  proposed, accepted, rejected, withdrawn, answered, reopened or dismissed (QuestionEventKind),
  who did it and when. The events of a question are its decision provenance, in the
  order of started_at_time. An event happens at one moment: started_at_time is that
  moment and ended_at_time is left out. A prov:Activity, so the acting person or agent
  is its prov:wasAssociatedWith. The events are the record. question_status and proposal_status
  are derived summaries of them, stored for filtering.'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Activity
is_a: ProvenanceActivity
slot_usage:
  started_at_time:
    name: started_at_time
    description: When the step happened (questions.json at; the app's createdAt or
      reviewedAt).
    required: true
  event_kind:
    name: event_kind
    required: true
  about_question:
    name: about_question
    required: true
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: QuestionEvent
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
  event_kind:
    name: event_kind
    description: What happened.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: QuestionEvent
    domain_of:
    - QuestionEvent
    range: QuestionEventKind
    required: true
  about_question:
    name: about_question
    description: The question the event is about.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: QuestionEvent
    domain_of:
    - QuestionEvent
    range: Question
    required: true
  event_proposal:
    name: event_proposal
    description: The proposal the event is about (proposed, accepted, rejected, withdrawn).
      questions.json proposal_id.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: QuestionEvent
    domain_of:
    - QuestionEvent
    range: ProposedAnswer
  event_answers:
    name: event_answers
    description: The Answers an answered event names (questions.json answer_ids).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: QuestionEvent
    domain_of:
    - QuestionEvent
    range: Answer
    multivalued: true
  event_actor:
    name: event_actor
    description: 'Who did it: the PersonAgent for a decision (accepted, rejected,
      answered, dismissed), the SoftwareAgent for proposed. Absent for created and
      reopened, which the system does. questions.json actor, a string.'
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasAssociatedWith
    rank: 1000
    owner: QuestionEvent
    domain_of:
    - QuestionEvent
    range: uriorcurie
  label:
    name: label
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: rdfs:label
    owner: QuestionEvent
    domain_of:
    - ProvenanceActivity
    - SoftwareAgent
    - PersonAgent
    - ProvenanceEntity
    - SlotTemplate
    - WellArchitectedPractice
    - Question
    - ProposedAnswer
    range: string
  started_at_time:
    name: started_at_time
    description: When the step happened (questions.json at; the app's createdAt or
      reviewedAt).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:startedAtTime
    owner: QuestionEvent
    domain_of:
    - ProvenanceActivity
    range: datetime
    required: true
  ended_at_time:
    name: ended_at_time
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:endedAtTime
    owner: QuestionEvent
    domain_of:
    - ProvenanceActivity
    range: datetime
  used:
    name: used
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:used
    owner: QuestionEvent
    domain_of:
    - ProvenanceActivity
    range: ProvenanceEntity
    multivalued: true
  was_associated_with:
    name: was_associated_with
    description: SoftwareAgent or PersonAgent.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasAssociatedWith
    owner: QuestionEvent
    domain_of:
    - ProvenanceActivity
    range: uriorcurie
    multivalued: true
  qualified_association:
    name: qualified_association
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:qualifiedAssociation
    owner: QuestionEvent
    domain_of:
    - ProvenanceActivity
    range: QualifiedAssociation
    inlined: true
rules:
- preconditions:
    slot_conditions:
      event_kind:
        name: event_kind
        equals_string_in:
        - proposed
        - accepted
        - rejected
        - withdrawn
  postconditions:
    slot_conditions:
      event_proposal:
        name: event_proposal
        required: true
  description: An event about a proposal names the proposal.
- preconditions:
    slot_conditions:
      event_kind:
        name: event_kind
        equals_string: answered
  postconditions:
    slot_conditions:
      event_answers:
        name: event_answers
        required: true
  description: An answered event names the Answers.
- preconditions:
    slot_conditions:
      event_kind:
        name: event_kind
        equals_string_in:
        - proposed
        - accepted
        - rejected
        - withdrawn
        - answered
        - dismissed
  postconditions:
    slot_conditions:
      event_actor:
        name: event_actor
        required: true
  description: A step that someone decided names who.

```
</details></div>