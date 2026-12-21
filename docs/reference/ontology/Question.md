---
search:
  boost: 10.0
---

# Class: Question 


_One question about the knowledge graph: its text, what it is about, the rule or source that raised it, its status and its current priority. It exists once per element and slot (question_key is the dedup key). It is a prov:Entity: it has a life (created, proposed, answered, reopened, dismissed) that QuestionEvent records, and its proposals and answers point back to it. A question is never deleted. Its subject uses the same asserts and asserted_slot as the Answers and Facts that settle it, so a question and its answers join on those two slots._



<div data-search-exclude markdown="1">



URI: [dp:Question](https://w3id.org/dataparade/ontology/Question)





```mermaid
 classDiagram
    class Question
    click Question href "../Question/"
      ProvenanceEntity <|-- Question
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      Question : answer_targets
        
      Question : ask_priority
        
      Question : ask_priority_band
        
          
    
        
        
        Question --> "0..1" QuestionBand : ask_priority_band
        click QuestionBand href "../QuestionBand/"
    

        
      Question : asserted_slot
        
      Question : asserts
        
      Question : created_at
        
      Question : goal
        
      Question : id
        
      Question : interview_question
        
      Question : label
        
      Question : produced_by_rules
        
          
    
        
        
        Question --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      Question : question_key
        
      Question : question_kind
        
          
    
        
        
        Question --> "0..1" QuestionKind : question_kind
        click QuestionKind href "../QuestionKind/"
    

        
      Question : question_status
        
          
    
        
        
        Question --> "1" QuestionStatus : question_status
        click QuestionStatus href "../QuestionStatus/"
    

        
      Question : raised_by_source
        
          
    
        
        
        Question --> "0..1" FactSource : raised_by_source
        click FactSource href "../FactSource/"
    

        
      Question : settles
        
      Question : slot_target
        
          
    
        
        
        Question --> "1" SlotTarget : slot_target
        click SlotTarget href "../SlotTarget/"
    

        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **Question**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | direct |
| [question_key](question_key.md) | 0..1 <br/> [String](String.md) | The dedup key of the question: element key plus slot, one question per key | direct |
| [question_kind](question_kind.md) | 0..1 <br/> [QuestionKind](QuestionKind.md) | The kind of question: general_context, element_property, flow_categories, thr... | direct |
| [interview_question](interview_question.md) | 1 <br/> [String](String.md) | The text of the question, written for the person answering, for example "What... | direct |
| [asserts](asserts.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | The element the question is about: a component, actor, data flow, or dp:a0/sy... | direct |
| [asserted_slot](asserted_slot.md) | 1 <br/> [String](String.md) | The slot of the element the answer sets: the token an Answer uses as asserted... | direct |
| [slot_target](slot_target.md) | 1 <br/> [SlotTarget](SlotTarget.md) | The kind of element asserts names: system, actor, component or flow (question... | direct |
| [answer_targets](answer_targets.md) | * <br/> [Uriorcurie](Uriorcurie.md) | Every element an answer to the question lands on, one Answer per element (que... | direct |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The rule that raised the question, with an id of the form <pack>/<rule> as in... | direct |
| [raised_by_source](raised_by_source.md) | 0..1 <br/> [FactSource](FactSource.md) | What raised the question: derived for a rule over the knowledge base (the kb ... | direct |
| [goal](goal.md) | 0..1 <br/> [String](String.md) | The interview goal the question belongs to, for example well_architected (que... | direct |
| [settles](settles.md) | * <br/> [Uriorcurie](Uriorcurie.md) | The records whose interview_question this question carries: the LinddunThreat... | direct |
| [question_status](question_status.md) | 1 <br/> [QuestionStatus](QuestionStatus.md) | Open, proposed, answered or dismissed | direct |
| [ask_priority](ask_priority.md) | 0..1 <br/> [Float](Float.md) | The current priority of the question in the ranked list: higher is asked soon... | direct |
| [ask_priority_band](ask_priority_band.md) | 0..1 <br/> [QuestionBand](QuestionBand.md) | The band of ask_priority (high, medium, low) | direct |
| [created_at](created_at.md) | 0..1 <br/> [Datetime](Datetime.md) | When the question first appeared | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Answer](Answer.md) | [answers_question](answers_question.md) | range | [Question](Question.md) |
| [ProposedAnswer](ProposedAnswer.md) | [answers_question](answers_question.md) | range | [Question](Question.md) |
| [QuestionEvent](QuestionEvent.md) | [about_question](about_question.md) | range | [Question](Question.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'question_kind': {'equals_string': 'general_context'}}``` |```{'slot_target': {'equals_string': 'system'}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Question |
| native | dp:Question |
| broad | prov:Entity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Question
description: 'One question about the knowledge graph: its text, what it is about,
  the rule or source that raised it, its status and its current priority. It exists
  once per element and slot (question_key is the dedup key). It is a prov:Entity:
  it has a life (created, proposed, answered, reopened, dismissed) that QuestionEvent
  records, and its proposals and answers point back to it. A question is never deleted.
  Its subject uses the same asserts and asserted_slot as the Answers and Facts that
  settle it, so a question and its answers join on those two slots.'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
slots:
- id
- label
- question_key
- question_kind
- interview_question
- asserts
- asserted_slot
- slot_target
- answer_targets
- produced_by_rules
- raised_by_source
- goal
- settles
- question_status
- ask_priority
- ask_priority_band
- created_at
slot_usage:
  interview_question:
    name: interview_question
    description: 'The text of the question, written for the person answering, for
      example "What does this system do?". The same slot as on threat records, DPIA
      slots, controls, risk factors and pillar assessments: the text of a question
      that is on a record is the text of its Question. questions.json calls it about.
      For the implicit question of an agent proposal the app writes the text from
      the element and the property.'
    aliases:
    - about
    - question_text
    required: true
  asserts:
    name: asserts
    description: 'The element the question is about: a component, actor, data flow,
      or dp:a0/system for the whole system. When one question covers several elements
      (one per target), the first of answer_targets.'
  asserted_slot:
    name: asserted_slot
    description: 'The slot of the element the answer sets: the token an Answer uses
      as asserted_slot, for example purpose, data_categories, context.purpose or linddun.U.
      The app''s propertyKey.'
    required: true
  slot_target:
    name: slot_target
    description: 'The kind of element asserts names: system, actor, component or flow
      (questions.json element.kind). The app''s asset and third_party are both component.'
  produced_by_rules:
    name: produced_by_rules
    description: 'The rule that raised the question, with an id of the form <pack>/<rule>
      as in scanner rule provenance: goal_skill/general_context, sparse_flow_categories/high,
      brief/interview_slot or brief/threat_slot. The slot is not in the rule id; it
      is asserted_slot (questions.json rule). Absent for the implicit question of
      an agent proposal, which no rule raised; raised_by_source says so.'
  goal:
    name: goal
    description: The interview goal the question belongs to, for example well_architected
      (questions.json goal_id).
rules:
- preconditions:
    slot_conditions:
      question_kind:
        name: question_kind
        equals_string: general_context
  postconditions:
    slot_conditions:
      slot_target:
        name: slot_target
        equals_string: system
  description: A general-context question is about the whole system.

```
</details>

### Induced

<details>
```yaml
name: Question
description: 'One question about the knowledge graph: its text, what it is about,
  the rule or source that raised it, its status and its current priority. It exists
  once per element and slot (question_key is the dedup key). It is a prov:Entity:
  it has a life (created, proposed, answered, reopened, dismissed) that QuestionEvent
  records, and its proposals and answers point back to it. A question is never deleted.
  Its subject uses the same asserts and asserted_slot as the Answers and Facts that
  settle it, so a question and its answers join on those two slots.'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
slot_usage:
  interview_question:
    name: interview_question
    description: 'The text of the question, written for the person answering, for
      example "What does this system do?". The same slot as on threat records, DPIA
      slots, controls, risk factors and pillar assessments: the text of a question
      that is on a record is the text of its Question. questions.json calls it about.
      For the implicit question of an agent proposal the app writes the text from
      the element and the property.'
    aliases:
    - about
    - question_text
    required: true
  asserts:
    name: asserts
    description: 'The element the question is about: a component, actor, data flow,
      or dp:a0/system for the whole system. When one question covers several elements
      (one per target), the first of answer_targets.'
  asserted_slot:
    name: asserted_slot
    description: 'The slot of the element the answer sets: the token an Answer uses
      as asserted_slot, for example purpose, data_categories, context.purpose or linddun.U.
      The app''s propertyKey.'
    required: true
  slot_target:
    name: slot_target
    description: 'The kind of element asserts names: system, actor, component or flow
      (questions.json element.kind). The app''s asset and third_party are both component.'
  produced_by_rules:
    name: produced_by_rules
    description: 'The rule that raised the question, with an id of the form <pack>/<rule>
      as in scanner rule provenance: goal_skill/general_context, sparse_flow_categories/high,
      brief/interview_slot or brief/threat_slot. The slot is not in the rule id; it
      is asserted_slot (questions.json rule). Absent for the implicit question of
      an agent proposal, which no rule raised; raised_by_source says so.'
  goal:
    name: goal
    description: The interview goal the question belongs to, for example well_architected
      (questions.json goal_id).
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Question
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
  label:
    name: label
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: rdfs:label
    owner: Question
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
  question_key:
    name: question_key
    description: 'The dedup key of the question: element key plus slot, one question
      per key. The id is derived from it (q_ and 12 hex digits of its SHA-256 in questions.json).
      Stable: rescans and re-ranking keep it.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: string
  question_kind:
    name: question_kind
    description: 'The kind of question: general_context, element_property, flow_categories,
      threat or other. questions.json does not store it; it follows from the rule
      that raised the question.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: QuestionKind
  interview_question:
    name: interview_question
    description: 'The text of the question, written for the person answering, for
      example "What does this system do?". The same slot as on threat records, DPIA
      slots, controls, risk factors and pillar assessments: the text of a question
      that is on a record is the text of its Question. questions.json calls it about.
      For the implicit question of an agent proposal the app writes the text from
      the element and the property.'
    from_schema: https://w3id.org/dataparade/ontology
    aliases:
    - about
    - question_text
    rank: 1000
    owner: Question
    domain_of:
    - LinddunThreat
    - Boundary
    - DpiaSlot
    - Control
    - SlotTemplate
    - PillarAssessment
    - RiskFactorRating
    - Question
    range: string
    required: true
  asserts:
    name: asserts
    description: 'The element the question is about: a component, actor, data flow,
      or dp:a0/system for the whole system. When one question covers several elements
      (one per target), the first of answer_targets.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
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
    description: 'The slot of the element the answer sets: the token an Answer uses
      as asserted_slot, for example purpose, data_categories, context.purpose or linddun.U.
      The app''s propertyKey.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Fact
    - Question
    range: string
    required: true
  slot_target:
    name: slot_target
    description: 'The kind of element asserts names: system, actor, component or flow
      (questions.json element.kind). The app''s asset and third_party are both component.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - SlotTemplate
    - Question
    range: SlotTarget
    required: true
  answer_targets:
    name: answer_targets
    description: Every element an answer to the question lands on, one Answer per
      element (questions.json targets). The same ids as asserts of those Answers.
      Often one element; a question merged across elements by the dedup key has several.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: uriorcurie
    multivalued: true
  produced_by_rules:
    name: produced_by_rules
    description: 'The rule that raised the question, with an id of the form <pack>/<rule>
      as in scanner rule provenance: goal_skill/general_context, sparse_flow_categories/high,
      brief/interview_slot or brief/threat_slot. The slot is not in the rule id; it
      is asserted_slot (questions.json rule). Absent for the implicit question of
      an agent proposal, which no rule raised; raised_by_source says so.'
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:hadPlan
    rank: 1000
    owner: Question
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - RiskFactorRating
    - Question
    range: Rule
    multivalued: true
  raised_by_source:
    name: raised_by_source
    description: 'What raised the question: derived for a rule over the knowledge
      base (the kb next brief), agent when an agent''s proposal created the question,
      review or interview when a person asked it. A FactSource value, reused so the
      channels stay one list. Optional.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: FactSource
  goal:
    name: goal
    description: The interview goal the question belongs to, for example well_architected
      (questions.json goal_id).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - WellArchitectedSlotTemplates
    - Question
    range: string
  settles:
    name: settles
    description: 'The records whose interview_question this question carries: the
      LinddunThreat, DpiaSlot, Control, RiskFactorRating or PillarAssessment that
      stays unknown until the question is answered. Those records keep their own interview_question
      text; this link ties them to the question that has the life.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: uriorcurie
    multivalued: true
  question_status:
    name: question_status
    description: 'Open, proposed, answered or dismissed. A derived summary of the
      question''s QuestionEvents, which are the record: when the two disagree, the
      events win. Stored so a list can be filtered without replaying them.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: QuestionStatus
    required: true
  ask_priority:
    name: ask_priority
    description: 'The current priority of the question in the ranked list: higher
      is asked sooner. Recomputed by kb next after every scan and answer; absent for
      an answered or dismissed question. Named ask_priority to keep it apart from
      the OWASP question_priority of a risk factor, which measures how far an answer
      could move a severity. The rank itself, the rank history, the signals and the
      reranker decisions are not modelled, and hand rankings are an evaluation file,
      not ontology terms (see the decision note).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: float
  ask_priority_band:
    name: ask_priority_band
    description: The band of ask_priority (high, medium, low). Absent when ask_priority
      is absent.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: QuestionBand
  created_at:
    name: created_at
    description: When the question first appeared. The time of its created event.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - prov:generatedAtTime
    rank: 1000
    owner: Question
    domain_of:
    - Question
    range: datetime
rules:
- preconditions:
    slot_conditions:
      question_kind:
        name: question_kind
        equals_string: general_context
  postconditions:
    slot_conditions:
      slot_target:
        name: slot_target
        equals_string: system
  description: A general-context question is about the whole system.

```
</details></div>