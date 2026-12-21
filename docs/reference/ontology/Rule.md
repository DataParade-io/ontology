---
search:
  boost: 10.0
---

# Class: Rule 


_One scanner rule, for example data-action/collect-geolocation-js. The id is namespaced <pack>/<rule>. A Rule is a prov:Plan: the scanner followed it to produce a fact. It is finer than the PatternCatalog, which identifies the whole rule set a ScanRun used. Rules are optional; a fact without rules stays valid._



<div data-search-exclude markdown="1">



URI: [prov:Plan](http://www.w3.org/ns/prov#Plan)





```mermaid
 classDiagram
    class Rule
    click Rule href "../Rule/"
      ProvenanceEntity <|-- Rule
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      Rule : id
        
      Rule : label
        
      Rule : pack
        
      Rule : pack_version
        
      Rule : reason
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **Rule**


## Class Properties

| Property | Value |
| --- | --- |
| Class URI | [prov:Plan](http://www.w3.org/ns/prov#Plan) |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [reason](reason.md) | 0..1 <br/> [String](String.md) | One-line, human-readable reason the rule exists or fired | direct |
| [pack](pack.md) | 0..1 <br/> [String](String.md) | The rule pack the rule belongs to, the first part of the rule id (for example... | direct |
| [pack_version](pack_version.md) | 0..1 <br/> [String](String.md) | Version of the rule pack, for example v3, when the rule id does not already c... | direct |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Fact](Fact.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [Discovery](Discovery.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [Threat](Threat.md) | [status_rule](status_rule.md) | range | [Rule](Rule.md) |
| [Threat](Threat.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [LinddunThreat](LinddunThreat.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [ScanFact](ScanFact.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [ComponentFact](ComponentFact.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [DataFlowFact](DataFlowFact.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [DataItemFact](DataItemFact.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [Answer](Answer.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [RiskFactorRating](RiskFactorRating.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |
| [Question](Question.md) | [produced_by_rules](produced_by_rules.md) | range | [Rule](Rule.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | prov:Plan |
| native | dp:Rule |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Rule
description: 'One scanner rule, for example data-action/collect-geolocation-js. The
  id is namespaced <pack>/<rule>. A Rule is a prov:Plan: the scanner followed it to
  produce a fact. It is finer than the PatternCatalog, which identifies the whole
  rule set a ScanRun used. Rules are optional; a fact without rules stays valid.'
from_schema: https://w3id.org/dataparade/ontology
is_a: ProvenanceEntity
slots:
- id
- reason
- pack
- pack_version
class_uri: prov:Plan

```
</details>

### Induced

<details>
```yaml
name: Rule
description: 'One scanner rule, for example data-action/collect-geolocation-js. The
  id is namespaced <pack>/<rule>. A Rule is a prov:Plan: the scanner followed it to
  produce a fact. It is finer than the PatternCatalog, which identifies the whole
  rule set a ScanRun used. Rules are optional; a fact without rules stays valid.'
from_schema: https://w3id.org/dataparade/ontology
is_a: ProvenanceEntity
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Rule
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
  reason:
    name: reason
    description: One-line, human-readable reason the rule exists or fired. Plain sentence,
      no markup.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Rule
    domain_of:
    - Rule
    range: string
  pack:
    name: pack
    description: The rule pack the rule belongs to, the first part of the rule id
      (for example data-action or stride).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Rule
    domain_of:
    - Rule
    range: string
  pack_version:
    name: pack_version
    description: Version of the rule pack, for example v3, when the rule id does not
      already carry it.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Rule
    domain_of:
    - Rule
    range: string
  label:
    name: label
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: rdfs:label
    owner: Rule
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
class_uri: prov:Plan

```
</details></div>