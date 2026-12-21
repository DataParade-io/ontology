---
search:
  boost: 10.0
---

# Class: RiskRating 


_The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates). Each factor slot holds a RiskFactorRating; an absent factor, or one without a factor_score, is unknown. The derived values (likelihood, impact, severity and their bounds) are written by the producer that computed them from the factors; the schema checks only that severity follows the OWASP matrix. A new rating of the same threat is a new RiskRating; the threat record is not changed. Threats are not hand-ranked; the hand-ranking of DATAP-1061 orders questions (see RiskFactorRating)._



<div data-search-exclude markdown="1">



URI: [dp:RiskRating](https://w3id.org/dataparade/ontology/RiskRating)





```mermaid
 classDiagram
    class RiskRating
    click RiskRating href "../RiskRating/"
      ProvenanceEntity <|-- RiskRating
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      RiskRating : ease_of_discovery
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : ease_of_discovery
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : ease_of_exploit
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : ease_of_exploit
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : financial_damage
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : financial_damage
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : generated_at_time
        
      RiskRating : id
        
      RiskRating : impact_basis
        
          
    
        
        
        RiskRating --> "0..1" ImpactBasis : impact_basis
        click ImpactBasis href "../ImpactBasis/"
    

        
      RiskRating : impact_level
        
          
    
        
        
        RiskRating --> "0..1" OwaspLevel : impact_level
        click OwaspLevel href "../OwaspLevel/"
    

        
      RiskRating : impact_score
        
      RiskRating : intrusion_detection
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : intrusion_detection
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : label
        
      RiskRating : likelihood_level
        
          
    
        
        
        RiskRating --> "0..1" OwaspLevel : likelihood_level
        click OwaspLevel href "../OwaspLevel/"
    

        
      RiskRating : likelihood_score
        
      RiskRating : loss_of_accountability
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : loss_of_accountability
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : loss_of_availability
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : loss_of_availability
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : loss_of_confidentiality
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : loss_of_confidentiality
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : loss_of_integrity
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : loss_of_integrity
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : non_compliance_exposure
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : non_compliance_exposure
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : privacy_violation
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : privacy_violation
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : rates
        
      RiskRating : reputation_damage
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : reputation_damage
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : severity
        
          
    
        
        
        RiskRating --> "0..1" OwaspSeverity : severity
        click OwaspSeverity href "../OwaspSeverity/"
    

        
      RiskRating : severity_ceiling
        
          
    
        
        
        RiskRating --> "0..1" OwaspSeverity : severity_ceiling
        click OwaspSeverity href "../OwaspSeverity/"
    

        
      RiskRating : severity_floor
        
          
    
        
        
        RiskRating --> "0..1" OwaspSeverity : severity_floor
        click OwaspSeverity href "../OwaspSeverity/"
    

        
      RiskRating : threat_agent_motive
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : threat_agent_motive
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : threat_agent_opportunity
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : threat_agent_opportunity
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : threat_agent_size
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : threat_agent_size
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : threat_agent_skill_level
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : threat_agent_skill_level
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : vulnerability_awareness
        
          
    
        
        
        RiskRating --> "0..1" RiskFactorRating : vulnerability_awareness
        click RiskFactorRating href "../RiskFactorRating/"
    

        
      RiskRating : was_generated_by
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **RiskRating**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [rates](rates.md) | 1 <br/> [String](String.md)&nbsp;or&nbsp;<br />[Threat](Threat.md)&nbsp;or&nbsp;<br />[LinddunThreat](LinddunThreat.md) | The STRIDE Threat or LinddunThreat this rating is for | direct |
| [threat_agent_skill_level](threat_agent_skill_level.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP likelihood factor, threat agent skill level: how technically skilled th... | direct |
| [threat_agent_motive](threat_agent_motive.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP likelihood factor, threat agent motive: how motivated the attackers are... | direct |
| [threat_agent_opportunity](threat_agent_opportunity.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP likelihood factor, threat agent opportunity: what resources and access ... | direct |
| [threat_agent_size](threat_agent_size.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP likelihood factor, threat agent size: how large the group of possible a... | direct |
| [ease_of_discovery](ease_of_discovery.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP likelihood factor, ease of discovery: how easy it is for the attackers ... | direct |
| [ease_of_exploit](ease_of_exploit.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP likelihood factor, ease of exploit: how easy it is for the attackers to... | direct |
| [vulnerability_awareness](vulnerability_awareness.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP likelihood factor, awareness: how well known the weakness is to the att... | direct |
| [intrusion_detection](intrusion_detection.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP likelihood factor, intrusion detection: how likely an exploit is to be ... | direct |
| [loss_of_confidentiality](loss_of_confidentiality.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP technical impact factor, loss of confidentiality: how much data could b... | direct |
| [loss_of_integrity](loss_of_integrity.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP technical impact factor, loss of integrity: how much data could be corr... | direct |
| [loss_of_availability](loss_of_availability.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP technical impact factor, loss of availability: how much service could b... | direct |
| [loss_of_accountability](loss_of_accountability.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP technical impact factor, loss of accountability: whether the attackers'... | direct |
| [financial_damage](financial_damage.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP business impact factor, financial damage: how much money an exploit cou... | direct |
| [reputation_damage](reputation_damage.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP business impact factor, reputation damage: whether an exploit would har... | direct |
| [non_compliance_exposure](non_compliance_exposure.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP business impact factor, non-compliance: how much exposure to regulatory... | direct |
| [privacy_violation](privacy_violation.md) | 0..1 <br/> [RiskFactorRating](RiskFactorRating.md) | OWASP business impact factor, privacy violation: how many people's personal d... | direct |
| [likelihood_score](likelihood_score.md) | 0..1 <br/> [Float](Float.md) | Mean of the eight likelihood factor scores | direct |
| [likelihood_level](likelihood_level.md) | 0..1 <br/> [OwaspLevel](OwaspLevel.md) | Level of the likelihood: low below 3, medium below 6, high from 6 | direct |
| [impact_score](impact_score.md) | 0..1 <br/> [Float](Float.md) | Mean of the four impact factor scores named by impact_basis (technical or bus... | direct |
| [impact_level](impact_level.md) | 0..1 <br/> [OwaspLevel](OwaspLevel.md) | Level of the impact: low below 3, medium below 6, high from 6 | direct |
| [impact_basis](impact_basis.md) | 0..1 <br/> [ImpactBasis](ImpactBasis.md) | Which impact factors the impact uses: business when the four business factors... | direct |
| [severity](severity.md) | 0..1 <br/> [OwaspSeverity](OwaspSeverity.md) | Overall risk severity from the OWASP matrix of likelihood_level and impact_le... | direct |
| [severity_floor](severity_floor.md) | 0..1 <br/> [OwaspSeverity](OwaspSeverity.md) | The severity if every unknown factor scored 0: the least severe the threat ca... | direct |
| [severity_ceiling](severity_ceiling.md) | 0..1 <br/> [OwaspSeverity](OwaspSeverity.md) | The severity if every unknown factor scored 9: the most severe the threat can... | direct |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... | direct |
| [generated_at_time](generated_at_time.md) | 0..1 <br/> [Datetime](Datetime.md) |  | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |







## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'low'}, 'impact_level': {'equals_string': 'low'}}``` |```{'severity': {'required': True, 'equals_string': 'note'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'medium'}, 'impact_level': {'equals_string': 'low'}}``` |```{'severity': {'required': True, 'equals_string': 'low'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'high'}, 'impact_level': {'equals_string': 'low'}}``` |```{'severity': {'required': True, 'equals_string': 'medium'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'low'}, 'impact_level': {'equals_string': 'medium'}}``` |```{'severity': {'required': True, 'equals_string': 'low'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'medium'}, 'impact_level': {'equals_string': 'medium'}}``` |```{'severity': {'required': True, 'equals_string': 'medium'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'high'}, 'impact_level': {'equals_string': 'medium'}}``` |```{'severity': {'required': True, 'equals_string': 'high'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'low'}, 'impact_level': {'equals_string': 'high'}}``` |```{'severity': {'required': True, 'equals_string': 'medium'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'medium'}, 'impact_level': {'equals_string': 'high'}}``` |```{'severity': {'required': True, 'equals_string': 'high'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'likelihood_level': {'equals_string': 'high'}, 'impact_level': {'equals_string': 'high'}}``` |```{'severity': {'required': True, 'equals_string': 'critical'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'impact_score': {'value_presence': 'PRESENT'}}``` |```{'impact_basis': {'required': True}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:RiskRating |
| native | dp:RiskRating |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: RiskRating
description: The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates).
  Each factor slot holds a RiskFactorRating; an absent factor, or one without a factor_score,
  is unknown. The derived values (likelihood, impact, severity and their bounds) are
  written by the producer that computed them from the factors; the schema checks only
  that severity follows the OWASP matrix. A new rating of the same threat is a new
  RiskRating; the threat record is not changed. Threats are not hand-ranked; the hand-ranking
  of DATAP-1061 orders questions (see RiskFactorRating).
from_schema: https://w3id.org/dataparade/ontology
is_a: ProvenanceEntity
slots:
- rates
- threat_agent_skill_level
- threat_agent_motive
- threat_agent_opportunity
- threat_agent_size
- ease_of_discovery
- ease_of_exploit
- vulnerability_awareness
- intrusion_detection
- loss_of_confidentiality
- loss_of_integrity
- loss_of_availability
- loss_of_accountability
- financial_damage
- reputation_damage
- non_compliance_exposure
- privacy_violation
- likelihood_score
- likelihood_level
- impact_score
- impact_level
- impact_basis
- severity
- severity_floor
- severity_ceiling
- was_generated_by
- generated_at_time
rules:
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: low
      impact_level:
        name: impact_level
        equals_string: low
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: note
  description: Likelihood low and impact low give severity note.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: medium
      impact_level:
        name: impact_level
        equals_string: low
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: low
  description: Likelihood medium and impact low give severity low.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: high
      impact_level:
        name: impact_level
        equals_string: low
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: medium
  description: Likelihood high and impact low give severity medium.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: low
      impact_level:
        name: impact_level
        equals_string: medium
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: low
  description: Likelihood low and impact medium give severity low.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: medium
      impact_level:
        name: impact_level
        equals_string: medium
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: medium
  description: Likelihood medium and impact medium give severity medium.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: high
      impact_level:
        name: impact_level
        equals_string: medium
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: high
  description: Likelihood high and impact medium give severity high.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: low
      impact_level:
        name: impact_level
        equals_string: high
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: medium
  description: Likelihood low and impact high give severity medium.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: medium
      impact_level:
        name: impact_level
        equals_string: high
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: high
  description: Likelihood medium and impact high give severity high.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: high
      impact_level:
        name: impact_level
        equals_string: high
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: critical
  description: Likelihood high and impact high give severity critical.
- preconditions:
    slot_conditions:
      impact_score:
        name: impact_score
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      impact_basis:
        name: impact_basis
        required: true
  description: An impact score says which impact factors it came from.

```
</details>

### Induced

<details>
```yaml
name: RiskRating
description: The OWASP risk rating of one STRIDE Threat or LinddunThreat (rates).
  Each factor slot holds a RiskFactorRating; an absent factor, or one without a factor_score,
  is unknown. The derived values (likelihood, impact, severity and their bounds) are
  written by the producer that computed them from the factors; the schema checks only
  that severity follows the OWASP matrix. A new rating of the same threat is a new
  RiskRating; the threat record is not changed. Threats are not hand-ranked; the hand-ranking
  of DATAP-1061 orders questions (see RiskFactorRating).
from_schema: https://w3id.org/dataparade/ontology
is_a: ProvenanceEntity
attributes:
  rates:
    name: rates
    description: The STRIDE Threat or LinddunThreat this rating is for.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: string
    required: true
    any_of:
    - range: Threat
    - range: LinddunThreat
  threat_agent_skill_level:
    name: threat_agent_skill_level
    description: 'OWASP likelihood factor, threat agent skill level: how technically
      skilled the attackers are. Anchors: no technical skills (1), some technical
      skills (3), advanced computer user (5), network and programming skills (6),
      security penetration skills (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  threat_agent_motive:
    name: threat_agent_motive
    description: 'OWASP likelihood factor, threat agent motive: how motivated the
      attackers are to find and exploit the weakness. Anchors: low or no reward (1),
      possible reward (4), high reward (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  threat_agent_opportunity:
    name: threat_agent_opportunity
    description: 'OWASP likelihood factor, threat agent opportunity: what resources
      and access the attackers need. Anchors: full access or expensive resources required
      (0), special access or resources required (4), some access or resources required
      (7), no access or resources required (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  threat_agent_size:
    name: threat_agent_size
    description: 'OWASP likelihood factor, threat agent size: how large the group
      of possible attackers is. Anchors: developers (2), system administrators (2),
      intranet users (4), partners (5), authenticated users (6), anonymous Internet
      users (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  ease_of_discovery:
    name: ease_of_discovery
    description: 'OWASP likelihood factor, ease of discovery: how easy it is for the
      attackers to find the weakness. Anchors: practically impossible (1), difficult
      (3), easy (7), automated tools available (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  ease_of_exploit:
    name: ease_of_exploit
    description: 'OWASP likelihood factor, ease of exploit: how easy it is for the
      attackers to exploit the weakness. Anchors: theoretical (1), difficult (3),
      easy (5), automated tools available (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  vulnerability_awareness:
    name: vulnerability_awareness
    description: 'OWASP likelihood factor, awareness: how well known the weakness
      is to the attackers. Anchors: unknown (1), hidden (4), obvious (6), public knowledge
      (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  intrusion_detection:
    name: intrusion_detection
    description: 'OWASP likelihood factor, intrusion detection: how likely an exploit
      is to be detected. Anchors: active detection in application (1), logged and
      reviewed (3), logged without review (8), not logged (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  loss_of_confidentiality:
    name: loss_of_confidentiality
    description: 'OWASP technical impact factor, loss of confidentiality: how much
      data could be disclosed and how sensitive it is. Anchors: minimal non-sensitive
      data disclosed (2), minimal critical data disclosed (6), extensive non-sensitive
      data disclosed (6), extensive critical data disclosed (7), all data disclosed
      (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  loss_of_integrity:
    name: loss_of_integrity
    description: 'OWASP technical impact factor, loss of integrity: how much data
      could be corrupted and how badly. Anchors: minimal slightly corrupt data (1),
      minimal seriously corrupt data (3), extensive slightly corrupt data (5), extensive
      seriously corrupt data (7), all data totally corrupt (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  loss_of_availability:
    name: loss_of_availability
    description: 'OWASP technical impact factor, loss of availability: how much service
      could be lost and how vital it is. Anchors: minimal secondary services interrupted
      (1), minimal primary services interrupted (5), extensive secondary services
      interrupted (5), extensive primary services interrupted (7), all services completely
      lost (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  loss_of_accountability:
    name: loss_of_accountability
    description: 'OWASP technical impact factor, loss of accountability: whether the
      attackers'' actions can be traced to them. Anchors: fully traceable (1), possibly
      traceable (7), completely anonymous (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  financial_damage:
    name: financial_damage
    description: 'OWASP business impact factor, financial damage: how much money an
      exploit could cost. Anchors: less than the cost to fix the weakness (1), minor
      effect on annual profit (3), significant effect on annual profit (7), bankruptcy
      (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  reputation_damage:
    name: reputation_damage
    description: 'OWASP business impact factor, reputation damage: whether an exploit
      would harm the business''s reputation. Anchors: minimal damage (1), loss of
      major accounts (4), loss of goodwill (5), brand damage (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  non_compliance_exposure:
    name: non_compliance_exposure
    description: 'OWASP business impact factor, non-compliance: how much exposure
      to regulatory or contractual non-compliance an exploit introduces. Not the LINDDUN
      non-compliance (Nc) category, which is a kind of threat. Anchors: minor violation
      (2), clear violation (5), high profile violation (7).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  privacy_violation:
    name: privacy_violation
    description: 'OWASP business impact factor, privacy violation: how many people''s
      personal data could be disclosed. Anchors: one individual (3), hundreds of people
      (5), thousands of people (7), millions of people (9).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: RiskFactorRating
    inlined: true
  likelihood_score:
    name: likelihood_score
    description: Mean of the eight likelihood factor scores. Present only when all
      eight are known.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: float
    minimum_value: 0
    maximum_value: 9
  likelihood_level:
    name: likelihood_level
    description: 'Level of the likelihood: low below 3, medium below 6, high from
      6. Present when it is determined: when likelihood_score is, or when every possible
      score of the unknown likelihood factors gives the same level.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: OwaspLevel
  impact_score:
    name: impact_score
    description: Mean of the four impact factor scores named by impact_basis (technical
      or business). Present only when those four are known.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: float
    minimum_value: 0
    maximum_value: 9
  impact_level:
    name: impact_level
    description: 'Level of the impact: low below 3, medium below 6, high from 6. Present
      when it is determined, as for likelihood_level.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: OwaspLevel
  impact_basis:
    name: impact_basis
    description: 'Which impact factors the impact uses: business when the four business
      factors are known, otherwise technical, as OWASP recommends. Required with impact_score.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: ImpactBasis
  severity:
    name: severity
    description: Overall risk severity from the OWASP matrix of likelihood_level and
      impact_level. Present when both levels are present, and then required to follow
      the matrix. Absent while unknown factors could still change it; see severity_floor
      and severity_ceiling.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: OwaspSeverity
  severity_floor:
    name: severity_floor
    description: 'The severity if every unknown factor scored 0: the least severe
      the threat can be once all factors are known. Equal to severity when severity
      is present.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: OwaspSeverity
  severity_ceiling:
    name: severity_ceiling
    description: 'The severity if every unknown factor scored 9: the most severe the
      threat can be once all factors are known. Equal to severity when severity is
      present.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: RiskRating
    domain_of:
    - RiskRating
    range: OwaspSeverity
  was_generated_by:
    name: was_generated_by
    description: 'The activity that produced this entity (prov:wasGeneratedBy): a
      ScanRun, CloudObservation, DerivationRun, AgentSession (including InferenceRun),
      InterviewSession or ReviewSession (provenance.yaml).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasGeneratedBy
    owner: RiskRating
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - PillarAssessment
    - RiskRating
    - ProposedAnswer
    range: uriorcurie
  generated_at_time:
    name: generated_at_time
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:generatedAtTime
    owner: RiskRating
    domain_of:
    - RiskRating
    range: datetime
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: RiskRating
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
    owner: RiskRating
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
rules:
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: low
      impact_level:
        name: impact_level
        equals_string: low
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: note
  description: Likelihood low and impact low give severity note.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: medium
      impact_level:
        name: impact_level
        equals_string: low
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: low
  description: Likelihood medium and impact low give severity low.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: high
      impact_level:
        name: impact_level
        equals_string: low
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: medium
  description: Likelihood high and impact low give severity medium.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: low
      impact_level:
        name: impact_level
        equals_string: medium
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: low
  description: Likelihood low and impact medium give severity low.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: medium
      impact_level:
        name: impact_level
        equals_string: medium
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: medium
  description: Likelihood medium and impact medium give severity medium.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: high
      impact_level:
        name: impact_level
        equals_string: medium
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: high
  description: Likelihood high and impact medium give severity high.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: low
      impact_level:
        name: impact_level
        equals_string: high
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: medium
  description: Likelihood low and impact high give severity medium.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: medium
      impact_level:
        name: impact_level
        equals_string: high
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: high
  description: Likelihood medium and impact high give severity high.
- preconditions:
    slot_conditions:
      likelihood_level:
        name: likelihood_level
        equals_string: high
      impact_level:
        name: impact_level
        equals_string: high
  postconditions:
    slot_conditions:
      severity:
        name: severity
        required: true
        equals_string: critical
  description: Likelihood high and impact high give severity critical.
- preconditions:
    slot_conditions:
      impact_score:
        name: impact_score
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      impact_basis:
        name: impact_basis
        required: true
  description: An impact score says which impact factors it came from.

```
</details></div>