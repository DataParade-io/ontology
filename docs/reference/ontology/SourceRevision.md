---
search:
  boost: 10.0
---

# Class: SourceRevision 


_The code a scan read: a Git commit, or a working copy when the folder is not in Git. dirty is true when the checkout had uncommitted changes._



<div data-search-exclude markdown="1">



URI: [dp:SourceRevision](https://w3id.org/dataparade/ontology/SourceRevision)





```mermaid
 classDiagram
    class SourceRevision
    click SourceRevision href "../SourceRevision/"
      ProvenanceEntity <|-- SourceRevision
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      SourceRevision : commit_sha
        
      SourceRevision : dirty
        
      SourceRevision : git_branch
        
      SourceRevision : id
        
      SourceRevision : label
        
      SourceRevision : root_commit_sha
        
      SourceRevision : scan_root
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **SourceRevision**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [commit_sha](commit_sha.md) | 0..1 <br/> [String](String.md) |  | direct |
| [root_commit_sha](root_commit_sha.md) | 0..1 <br/> [String](String.md) |  | direct |
| [dirty](dirty.md) | 0..1 <br/> [Boolean](Boolean.md) |  | direct |
| [scan_root](scan_root.md) | 0..1 <br/> [String](String.md) |  | direct |
| [git_branch](git_branch.md) | 0..1 <br/> [String](String.md) |  | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [SourceRegion](SourceRegion.md) | [in_revision](in_revision.md) | range | [SourceRevision](SourceRevision.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:SourceRevision |
| native | dp:SourceRevision |
| broad | prov:Entity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SourceRevision
description: 'The code a scan read: a Git commit, or a working copy when the folder
  is not in Git. dirty is true when the checkout had uncommitted changes.'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
slots:
- commit_sha
- root_commit_sha
- dirty
- scan_root
- git_branch

```
</details>

### Induced

<details>
```yaml
name: SourceRevision
description: 'The code a scan read: a Git commit, or a working copy when the folder
  is not in Git. dirty is true when the checkout had uncommitted changes.'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
attributes:
  commit_sha:
    name: commit_sha
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRevision
    domain_of:
    - SourceRevision
    range: string
  root_commit_sha:
    name: root_commit_sha
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRevision
    domain_of:
    - SourceRevision
    range: string
  dirty:
    name: dirty
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRevision
    domain_of:
    - SourceRevision
    range: boolean
  scan_root:
    name: scan_root
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRevision
    domain_of:
    - SourceRevision
    range: string
  git_branch:
    name: git_branch
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRevision
    domain_of:
    - SourceRevision
    range: string
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: SourceRevision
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
    owner: SourceRevision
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

```
</details></div>