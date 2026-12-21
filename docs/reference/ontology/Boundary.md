---
search:
  boost: 10.0
---

# Class: Boundary 


_A boundary across which the level of trust changes (for example "user's browser", "AWS account", "Stripe"). Can itself be inside another boundary. A region boundary (boundary_kind region) is a country, cloud region or legal jurisdiction; a flow between elements in two different region boundaries crosses a border, and each side's region is on its region boundary._



<div data-search-exclude markdown="1">



URI: [dp:Boundary](https://w3id.org/dataparade/ontology/Boundary)





```mermaid
 classDiagram
    class Boundary
    click Boundary href "../Boundary/"
      Evidenced <|-- Boundary
        click Evidenced href "../Evidenced/"
      NamedThing <|-- Boundary
        click NamedThing href "../NamedThing/"
      
      Boundary : asserted_by
        
          
    
        
        
        Boundary --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Boundary : boundary_kind
        
          
    
        
        
        Boundary --> "0..1" BoundaryKind : boundary_kind
        click BoundaryKind href "../BoundaryKind/"
    

        
      Boundary : cloud_region
        
      Boundary : country_code
        
      Boundary : description
        
      Boundary : finding_refs
        
          
    
        
        
        Boundary --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Boundary : id
        
      Boundary : inside
        
          
    
        
        
        Boundary --> "*" Inside : inside
        click Inside href "../Inside/"
    

        
      Boundary : interview_question
        
      Boundary : jurisdiction
        
      Boundary : name
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Boundary** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [boundary_kind](boundary_kind.md) | 0..1 <br/> [BoundaryKind](BoundaryKind.md) |  | direct |
| [inside](inside.md) | * <br/> [Inside](Inside.md) | The inside edge from this node to its innermost containing Boundary | direct |
| [country_code](country_code.md) | 0..1 <br/> [String](String.md) | ISO 3166-1 alpha-2 code of the country a region boundary is in, for example D... | direct |
| [cloud_region](cloud_region.md) | 0..1 <br/> [String](String.md) | The cloud provider's region id of a region boundary, for example eu-central-1... | direct |
| [jurisdiction](jurisdiction.md) | 0..1 <br/> [String](String.md) | Optional legal-jurisdiction grouping of a region boundary, as an uppercase co... | direct |
| [interview_question](interview_question.md) | 0..1 <br/> [String](String.md) | On a region boundary whose country is unknown, the question an interview asks... | direct |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Inside](Inside.md) | [target](target.md) | range | [Boundary](Boundary.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'boundary_kind': {'equals_string': 'region'}}``` | | |
| any_of | |```[{'slot_conditions': {'country_code': {'required': True}}}, {'slot_conditions': {'cloud_region': {'required': True}}}, {'slot_conditions': {'jurisdiction': {'required': True}}}]``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'country_code': {'equals_string': 'unknown'}}``` |```{'interview_question': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'interview_question': {'value_presence': 'PRESENT'}}``` |```{'country_code': {'equals_string': 'unknown'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'country_code': {'value_presence': 'PRESENT'}}``` |```{'boundary_kind': {'equals_string': 'region'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'cloud_region': {'value_presence': 'PRESENT'}}``` |```{'boundary_kind': {'equals_string': 'region'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'jurisdiction': {'value_presence': 'PRESENT'}}``` |```{'boundary_kind': {'equals_string': 'region'}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Boundary |
| native | dp:Boundary |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Boundary
description: A boundary across which the level of trust changes (for example "user's
  browser", "AWS account", "Stripe"). Can itself be inside another boundary. A region
  boundary (boundary_kind region) is a country, cloud region or legal jurisdiction;
  a flow between elements in two different region boundaries crosses a border, and
  each side's region is on its region boundary.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- boundary_kind
- inside
- country_code
- cloud_region
- jurisdiction
- interview_question
slot_usage:
  interview_question:
    name: interview_question
    description: On a region boundary whose country is unknown, the question an interview
      asks to settle it, for example which country the data of a vendor or a cloud
      account is stored in. Present only when country_code is unknown.
rules:
- preconditions:
    slot_conditions:
      boundary_kind:
        name: boundary_kind
        equals_string: region
  postconditions:
    any_of:
    - slot_conditions:
        country_code:
          name: country_code
          required: true
    - slot_conditions:
        cloud_region:
          name: cloud_region
          required: true
    - slot_conditions:
        jurisdiction:
          name: jurisdiction
          required: true
  description: A region boundary says where it is, or says that the country is unknown.
- preconditions:
    slot_conditions:
      country_code:
        name: country_code
        equals_string: unknown
  postconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        required: true
  description: An unknown country carries the interview question that settles it.
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      country_code:
        name: country_code
        equals_string: unknown
  description: Only a region boundary whose country is unknown carries an interview
    question.
- preconditions:
    slot_conditions:
      country_code:
        name: country_code
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      boundary_kind:
        name: boundary_kind
        equals_string: region
  description: Only a region boundary has a country code.
- preconditions:
    slot_conditions:
      cloud_region:
        name: cloud_region
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      boundary_kind:
        name: boundary_kind
        equals_string: region
  description: Only a region boundary has a cloud region.
- preconditions:
    slot_conditions:
      jurisdiction:
        name: jurisdiction
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      boundary_kind:
        name: boundary_kind
        equals_string: region
  description: Only a region boundary has a jurisdiction.

```
</details>

### Induced

<details>
```yaml
name: Boundary
description: A boundary across which the level of trust changes (for example "user's
  browser", "AWS account", "Stripe"). Can itself be inside another boundary. A region
  boundary (boundary_kind region) is a country, cloud region or legal jurisdiction;
  a flow between elements in two different region boundaries crosses a border, and
  each side's region is on its region boundary.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slot_usage:
  interview_question:
    name: interview_question
    description: On a region boundary whose country is unknown, the question an interview
      asks to settle it, for example which country the data of a vendor or a cloud
      account is stored in. Present only when country_code is unknown.
attributes:
  boundary_kind:
    name: boundary_kind
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - Boundary
    range: BoundaryKind
  inside:
    name: inside
    description: The inside edge from this node to its innermost containing Boundary.
      Not data flow. Do not store boundary crossings; calculate them.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - Boundary
    range: Inside
    multivalued: true
    inlined: true
    inlined_as_list: true
  country_code:
    name: country_code
    description: ISO 3166-1 alpha-2 code of the country a region boundary is in, for
      example DE or IE, or unknown when the code shows that data leaves for another
      region but not which country (then interview_question is required). Only on
      region boundaries. Uses the codes DPV's location extension uses (loc:DE).
    from_schema: https://w3id.org/dataparade/ontology
    close_mappings:
    - dpv:hasCountry
    rank: 1000
    owner: Boundary
    domain_of:
    - Boundary
    range: string
    pattern: ^([A-Z]{2}|unknown)$
  cloud_region:
    name: cloud_region
    description: The cloud provider's region id of a region boundary, for example
      eu-central-1 (AWS), europe-west3 (Google Cloud) or westeurope (Azure). Only
      on region boundaries. Omit it when it is not known; do not write unknown.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - Boundary
    range: string
    pattern: ^[a-z0-9]+(-[a-z0-9]+)*$
  jurisdiction:
    name: jurisdiction
    description: Optional legal-jurisdiction grouping of a region boundary, as an
      uppercase code, for example EEA, EU, GB or US. DPV's legal extension uses the
      same codes (loc:EU). Consumers use it to tell a transfer inside one jurisdiction
      (DE to IE, both EEA) from one out of it. Only on region boundaries.
    from_schema: https://w3id.org/dataparade/ontology
    close_mappings:
    - dpv:hasJurisdiction
    rank: 1000
    owner: Boundary
    domain_of:
    - Boundary
    range: string
    pattern: ^[A-Z][A-Z0-9-]*$
  interview_question:
    name: interview_question
    description: On a region boundary whose country is unknown, the question an interview
      asks to settle it, for example which country the data of a vendor or a cloud
      account is stored in. Present only when country_code is unknown.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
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
  asserted_by:
    name: asserted_by
    description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
      Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom
      each Fact.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Boundary
    domain_of:
    - Evidenced
    - DpiaSlot
    range: Fact
    multivalued: true
  finding_refs:
    name: finding_refs
    description: Security-event Findings (OCSF-ish) that support this node or edge.
      Not a substitute for asserted_by / Fact.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Boundary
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
  name:
    name: name
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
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
      boundary_kind:
        name: boundary_kind
        equals_string: region
  postconditions:
    any_of:
    - slot_conditions:
        country_code:
          name: country_code
          required: true
    - slot_conditions:
        cloud_region:
          name: cloud_region
          required: true
    - slot_conditions:
        jurisdiction:
          name: jurisdiction
          required: true
  description: A region boundary says where it is, or says that the country is unknown.
- preconditions:
    slot_conditions:
      country_code:
        name: country_code
        equals_string: unknown
  postconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        required: true
  description: An unknown country carries the interview question that settles it.
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      country_code:
        name: country_code
        equals_string: unknown
  description: Only a region boundary whose country is unknown carries an interview
    question.
- preconditions:
    slot_conditions:
      country_code:
        name: country_code
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      boundary_kind:
        name: boundary_kind
        equals_string: region
  description: Only a region boundary has a country code.
- preconditions:
    slot_conditions:
      cloud_region:
        name: cloud_region
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      boundary_kind:
        name: boundary_kind
        equals_string: region
  description: Only a region boundary has a cloud region.
- preconditions:
    slot_conditions:
      jurisdiction:
        name: jurisdiction
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      boundary_kind:
        name: boundary_kind
        equals_string: region
  description: Only a region boundary has a jurisdiction.

```
</details></div>