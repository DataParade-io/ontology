---
search:
  boost: 10.0
---

# Class: RiskFactorRating 


_The score of one OWASP factor on one RiskRating, and where it came from. Which factor it is is the slot that holds it. Without a factor_score the factor is unknown; an unknown factor can carry the interview_question that would settle it and its question_priority. A score a model proposed (factor_source agent) counts only after a person reviews it, as an agent Fact lands only after review. Extension point: DATAP-1061's hand-ranking orders these questions (the unknown factors an interview could ask), as the answer key of the interview ranking eval. Its levels are not in this schema; they will be a separate slot here, with its own vocabulary, next to the computed question_priority, which it does not replace._



<div data-search-exclude markdown="1">



URI: [dp:RiskFactorRating](https://w3id.org/dataparade/ontology/RiskFactorRating)





```mermaid
 classDiagram
    class RiskFactorRating
    click RiskFactorRating href "../RiskFactorRating/"
      RiskFactorRating : answered_by
        
          
    
        
        
        RiskFactorRating --> "0..1" Answer : answered_by
        click Answer href "../Answer/"
    

        
      RiskFactorRating : factor_score
        
      RiskFactorRating : factor_source
        
          
    
        
        
        RiskFactorRating --> "0..1" FactSource : factor_source
        click FactSource href "../FactSource/"
    

        
      RiskFactorRating : interview_question
        
      RiskFactorRating : produced_by_rules
        
          
    
        
        
        RiskFactorRating --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      RiskFactorRating : question_priority
        
      RiskFactorRating : reviewed_at
        
      RiskFactorRating : reviewer
        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [factor_score](factor_score.md) | 0..1 <br/> [Integer](Integer.md) | The factor's OWASP score, 0 to 9 | direct |
| [factor_source](factor_source.md) | 0..1 <br/> [FactSource](FactSource.md) | Where the score came from: scan or derived when a rule set it from code or di... | direct |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The scanner or derivation rules that set the score, when factor_source is sca... | direct |
| [answered_by](answered_by.md) | 0..1 <br/> [Answer](Answer.md) | The interview answer that set the score | direct |
| [reviewer](reviewer.md) | 0..1 <br/> [String](String.md) | The person who accepted an agent-proposed score | direct |
| [reviewed_at](reviewed_at.md) | 0..1 <br/> [Datetime](Datetime.md) | When reviewer accepted the score (paired with reviewer) | direct |
| [interview_question](interview_question.md) | 0..1 <br/> [String](String.md) | The question an interview asks to score this factor, for example who can reac... | direct |
| [question_priority](question_priority.md) | 0..1 <br/> [Integer](Integer.md) | How far answering this unknown factor could move the overall severity, in ste... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [RiskRating](RiskRating.md) | [threat_agent_skill_level](threat_agent_skill_level.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [threat_agent_motive](threat_agent_motive.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [threat_agent_opportunity](threat_agent_opportunity.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [threat_agent_size](threat_agent_size.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [ease_of_discovery](ease_of_discovery.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [ease_of_exploit](ease_of_exploit.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [vulnerability_awareness](vulnerability_awareness.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [intrusion_detection](intrusion_detection.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [loss_of_confidentiality](loss_of_confidentiality.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [loss_of_integrity](loss_of_integrity.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [loss_of_availability](loss_of_availability.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [loss_of_accountability](loss_of_accountability.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [financial_damage](financial_damage.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [reputation_damage](reputation_damage.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [non_compliance_exposure](non_compliance_exposure.md) | range | [RiskFactorRating](RiskFactorRating.md) |
| [RiskRating](RiskRating.md) | [privacy_violation](privacy_violation.md) | range | [RiskFactorRating](RiskFactorRating.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'factor_score': {'value_presence': 'PRESENT'}}``` |```{'factor_source': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'factor_source': {'equals_string_in': ['agent', 'ai']}}``` |```{'reviewer': {'required': True}, 'reviewed_at': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'factor_source': {'equals_string': 'interview'}}``` |```{'answered_by': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'question_priority': {'value_presence': 'PRESENT'}}``` |```{'factor_score': {'value_presence': 'ABSENT'}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:RiskFactorRating |
| native | dp:RiskFactorRating |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: RiskFactorRating
description: 'The score of one OWASP factor on one RiskRating, and where it came from.
  Which factor it is is the slot that holds it. Without a factor_score the factor
  is unknown; an unknown factor can carry the interview_question that would settle
  it and its question_priority. A score a model proposed (factor_source agent) counts
  only after a person reviews it, as an agent Fact lands only after review. Extension
  point: DATAP-1061''s hand-ranking orders these questions (the unknown factors an
  interview could ask), as the answer key of the interview ranking eval. Its levels
  are not in this schema; they will be a separate slot here, with its own vocabulary,
  next to the computed question_priority, which it does not replace.'
from_schema: https://w3id.org/dataparade/ontology
slots:
- factor_score
- factor_source
- produced_by_rules
- answered_by
- reviewer
- reviewed_at
- interview_question
- question_priority
slot_usage:
  reviewer:
    name: reviewer
    description: The person who accepted an agent-proposed score. Must be a person,
      not an agent. Required, with reviewed_at, when factor_source is agent.
  reviewed_at:
    name: reviewed_at
    description: When reviewer accepted the score (paired with reviewer).
  produced_by_rules:
    name: produced_by_rules
    description: The scanner or derivation rules that set the score, when factor_source
      is scan or derived.
  interview_question:
    name: interview_question
    description: The question an interview asks to score this factor, for example
      who can reach the endpoint (threat agent size). Set while the factor is unknown,
      and kept after an interview answers it, as the question the answer settled.
rules:
- preconditions:
    slot_conditions:
      factor_score:
        name: factor_score
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      factor_source:
        name: factor_source
        required: true
  description: A known factor says where its score came from.
- preconditions:
    slot_conditions:
      factor_source:
        name: factor_source
        equals_string_in:
        - agent
        - ai
  postconditions:
    slot_conditions:
      reviewer:
        name: reviewer
        required: true
      reviewed_at:
        name: reviewed_at
        required: true
  description: An agent-proposed score counts only after a person reviews it, as for
    an agent Fact. ai is the deprecated alias of agent.
- preconditions:
    slot_conditions:
      factor_source:
        name: factor_source
        equals_string: interview
  postconditions:
    slot_conditions:
      answered_by:
        name: answered_by
        required: true
  description: A factor scored from an interview cites the answer.
- preconditions:
    slot_conditions:
      question_priority:
        name: question_priority
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      factor_score:
        name: factor_score
        value_presence: ABSENT
  description: Only an unknown factor has a question priority.

```
</details>

### Induced

<details>
```yaml
name: RiskFactorRating
description: 'The score of one OWASP factor on one RiskRating, and where it came from.
  Which factor it is is the slot that holds it. Without a factor_score the factor
  is unknown; an unknown factor can carry the interview_question that would settle
  it and its question_priority. A score a model proposed (factor_source agent) counts
  only after a person reviews it, as an agent Fact lands only after review. Extension
  point: DATAP-1061''s hand-ranking orders these questions (the unknown factors an
  interview could ask), as the answer key of the interview ranking eval. Its levels
  are not in this schema; they will be a separate slot here, with its own vocabulary,
  next to the computed question_priority, which it does not replace.'
from_schema: https://w3id.org/dataparade/ontology
slot_usage:
  reviewer:
    name: reviewer
    description: The person who accepted an agent-proposed score. Must be a person,
      not an agent. Required, with reviewed_at, when factor_source is agent.
  reviewed_at:
    name: reviewed_at
    description: When reviewer accepted the score (paired with reviewer).
  produced_by_rules:
    name: produced_by_rules
    description: The scanner or derivation rules that set the score, when factor_source
      is scan or derived.
  interview_question:
    name: interview_question
    description: The question an interview asks to score this factor, for example
      who can reach the endpoint (threat agent size). Set while the factor is unknown,
      and kept after an interview answers it, as the question the answer settled.
attributes:
  factor_score:
    name: factor_score
    description: 'The factor''s OWASP score, 0 to 9. Absent means unknown: nobody
      has scored the factor yet. Unknown is not 0.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskFactorRating
    domain_of:
    - RiskFactorRating
    range: integer
    minimum_value: 0
    maximum_value: 9
  factor_source:
    name: factor_source
    description: 'Where the score came from: scan or derived when a rule set it from
      code or diagram properties, interview when a person''s answer set it (with answered_by),
      review when a person set it directly, agent when a model proposed it (then reviewer
      and reviewed_at are required). Required when factor_score is set.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskFactorRating
    domain_of:
    - RiskFactorRating
    range: FactSource
  produced_by_rules:
    name: produced_by_rules
    description: The scanner or derivation rules that set the score, when factor_source
      is scan or derived.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:hadPlan
    rank: 1000
    owner: RiskFactorRating
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - RiskFactorRating
    - Question
    range: Rule
    multivalued: true
  answered_by:
    name: answered_by
    description: The interview answer that set the score. Required when factor_source
      is interview.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskFactorRating
    domain_of:
    - RiskFactorRating
    range: Answer
  reviewer:
    name: reviewer
    description: The person who accepted an agent-proposed score. Must be a person,
      not an agent. Required, with reviewed_at, when factor_source is agent.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskFactorRating
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: string
  reviewed_at:
    name: reviewed_at
    description: When reviewer accepted the score (paired with reviewer).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskFactorRating
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: datetime
  interview_question:
    name: interview_question
    description: The question an interview asks to score this factor, for example
      who can reach the endpoint (threat agent size). Set while the factor is unknown,
      and kept after an interview answers it, as the question the answer settled.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskFactorRating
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
  question_priority:
    name: question_priority
    description: 'How far answering this unknown factor could move the overall severity,
      in steps of OwaspSeverity (note, low, medium, high, critical): the largest number
      of steps between the severity with this factor scored 0 and with it scored 9,
      taken over every possible score (0 to 9) of the other unknown factors, with
      the rating''s impact_basis kept. 0 means no answer to this question can change
      the severity, whatever the other answers are. Computed by the producer; higher
      is more worth asking. Only on unknown factors. Not a hand-ranking (DATAP-1061).
      With OWASP''s plain means one factor moves its group''s mean by at most 9/4,
      which crosses at most one level boundary, so the value is 0 or 1; the range
      allows up to 4 so that weighted factors would still fit.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskFactorRating
    domain_of:
    - RiskFactorRating
    range: integer
    minimum_value: 0
    maximum_value: 4
rules:
- preconditions:
    slot_conditions:
      factor_score:
        name: factor_score
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      factor_source:
        name: factor_source
        required: true
  description: A known factor says where its score came from.
- preconditions:
    slot_conditions:
      factor_source:
        name: factor_source
        equals_string_in:
        - agent
        - ai
  postconditions:
    slot_conditions:
      reviewer:
        name: reviewer
        required: true
      reviewed_at:
        name: reviewed_at
        required: true
  description: An agent-proposed score counts only after a person reviews it, as for
    an agent Fact. ai is the deprecated alias of agent.
- preconditions:
    slot_conditions:
      factor_source:
        name: factor_source
        equals_string: interview
  postconditions:
    slot_conditions:
      answered_by:
        name: answered_by
        required: true
  description: A factor scored from an interview cites the answer.
- preconditions:
    slot_conditions:
      question_priority:
        name: question_priority
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      factor_score:
        name: factor_score
        value_presence: ABSENT
  description: Only an unknown factor has a question priority.

```
</details></div>