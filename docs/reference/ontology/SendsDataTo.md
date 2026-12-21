---
search:
  boost: 10.0
---

# Class: SendsDataTo 


_Data/privacy flow from source to target. data_categories and purpose are vocabulary terms, not free text. The DPIA facts of the flow (lawful basis, data subjects, retention, transfer) come from PersonalDataProcessing._



<div data-search-exclude markdown="1">



URI: [dp:SendsDataTo](https://w3id.org/dataparade/ontology/SendsDataTo)





```mermaid
 classDiagram
    class SendsDataTo
    click SendsDataTo href "../SendsDataTo/"
      PersonalDataProcessing <|-- SendsDataTo
        click PersonalDataProcessing href "../PersonalDataProcessing/"
      Association <|-- SendsDataTo
        click Association href "../Association/"
      
      SendsDataTo : asserted_by
        
          
    
        
        
        SendsDataTo --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      SendsDataTo : data_categories
        
          
    
        
        
        SendsDataTo --> "*" DataCategory : data_categories
        click DataCategory href "../DataCategory/"
    

        
      SendsDataTo : data_subject_categories
        
          
    
        
        
        SendsDataTo --> "*" DataSubjectCategory : data_subject_categories
        click DataSubjectCategory href "../DataSubjectCategory/"
    

        
      SendsDataTo : finding_refs
        
          
    
        
        
        SendsDataTo --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      SendsDataTo : lawful_basis
        
          
    
        
        
        SendsDataTo --> "0..1" LawfulBasis : lawful_basis
        click LawfulBasis href "../LawfulBasis/"
    

        
      SendsDataTo : purpose
        
          
    
        
        
        SendsDataTo --> "0..1" Purpose : purpose
        click Purpose href "../Purpose/"
    

        
      SendsDataTo : retention_duration
        
          
    
        
        
        SendsDataTo --> "0..1" RetentionDuration : retention_duration
        click RetentionDuration href "../RetentionDuration/"
    

        
      SendsDataTo : retention_period
        
      SendsDataTo : retention_policy
        
      SendsDataTo : retention_trigger
        
      SendsDataTo : source
        
          
    
        
        
        SendsDataTo --> "1" NamedThing : source
        click NamedThing href "../NamedThing/"
    

        
      SendsDataTo : special_category_condition
        
          
    
        
        
        SendsDataTo --> "0..1" SpecialCategoryCondition : special_category_condition
        click SpecialCategoryCondition href "../SpecialCategoryCondition/"
    

        
      SendsDataTo : target
        
          
    
        
        
        SendsDataTo --> "1" NamedThing : target
        click NamedThing href "../NamedThing/"
    

        
      SendsDataTo : third_country
        
      SendsDataTo : transfer_mechanism
        
          
    
        
        
        SendsDataTo --> "0..1" TransferMechanism : transfer_mechanism
        click TransferMechanism href "../TransferMechanism/"
    

        
      
```





## Inheritance
* [Association](Association.md) [ [Evidenced](Evidenced.md)]
    * **SendsDataTo** [ [PersonalDataProcessing](PersonalDataProcessing.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [data_categories](data_categories.md) | * <br/> [DataCategory](DataCategory.md) | Kinds of data on this flow | direct |
| [purpose](purpose.md) | 0..1 <br/> [Purpose](Purpose.md) | Why this flow exists | direct |
| [lawful_basis](lawful_basis.md) | 0..1 <br/> [LawfulBasis](LawfulBasis.md) | The GDPR Art | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [special_category_condition](special_category_condition.md) | 0..1 <br/> [SpecialCategoryCondition](SpecialCategoryCondition.md) | The GDPR Art | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [data_subject_categories](data_subject_categories.md) | * <br/> [DataSubjectCategory](DataSubjectCategory.md) | Whose personal data this processing concerns | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [retention_duration](retention_duration.md) | 0..1 <br/> [RetentionDuration](RetentionDuration.md) | The kind of limit on how long the recipient keeps the data: transient, a fixe... | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [retention_period](retention_period.md) | 0..1 <br/> [String](String.md) | How long the data is kept, as an ISO 8601 duration, for example P90D or P6Y | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [retention_trigger](retention_trigger.md) | 0..1 <br/> [String](String.md) | The event or date that ends retention, in plain text or as an ISO 8601 date, ... | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [retention_policy](retention_policy.md) | 0..1 <br/> [String](String.md) | The retention policy or schedule entry that sets the limit: a name, section o... | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [third_country](third_country.md) | 0..1 <br/> [String](String.md) | The country outside the EEA that the data is transferred to, as an ISO 3166-1... | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [transfer_mechanism](transfer_mechanism.md) | 0..1 <br/> [TransferMechanism](TransferMechanism.md) | The GDPR Chapter V mechanism for the transfer to third_country, or none | [PersonalDataProcessing](PersonalDataProcessing.md) |
| [source](source.md) | 1 <br/> [NamedThing](NamedThing.md) | Sender | [Association](Association.md) |
| [target](target.md) | 1 <br/> [NamedThing](NamedThing.md) | Receiver | [Association](Association.md) |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:SendsDataTo |
| native | dp:SendsDataTo |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SendsDataTo
description: Data/privacy flow from source to target. data_categories and purpose
  are vocabulary terms, not free text. The DPIA facts of the flow (lawful basis, data
  subjects, retention, transfer) come from PersonalDataProcessing.
from_schema: https://w3id.org/dataparade/ontology
is_a: Association
mixins:
- PersonalDataProcessing
slots:
- data_categories
- purpose
slot_usage:
  source:
    name: source
    description: Sender.
  target:
    name: target
    description: Receiver.

```
</details>

### Induced

<details>
```yaml
name: SendsDataTo
description: Data/privacy flow from source to target. data_categories and purpose
  are vocabulary terms, not free text. The DPIA facts of the flow (lawful basis, data
  subjects, retention, transfer) come from PersonalDataProcessing.
from_schema: https://w3id.org/dataparade/ontology
is_a: Association
mixins:
- PersonalDataProcessing
slot_usage:
  source:
    name: source
    description: Sender.
  target:
    name: target
    description: Receiver.
attributes:
  data_categories:
    name: data_categories
    description: Kinds of data on this flow.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - SendsDataTo
    range: DataCategory
    multivalued: true
  purpose:
    name: purpose
    description: Why this flow exists. Use unspecified rather than omitting the slot
      when unknown.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - SendsDataTo
    range: Purpose
  lawful_basis:
    name: lawful_basis
    description: The GDPR Art. 6(1) lawful basis of this processing.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - dpv:hasLegalBasis
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: LawfulBasis
  special_category_condition:
    name: special_category_condition
    description: The GDPR Art. 9(2) condition for processing the special category
      data on this flow, in addition to its lawful_basis. Only for flows that carry
      special category data.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - dpv:hasLegalBasis
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: SpecialCategoryCondition
  data_subject_categories:
    name: data_subject_categories
    description: Whose personal data this processing concerns.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - dpv:hasDataSubject
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: DataSubjectCategory
    multivalued: true
  retention_duration:
    name: retention_duration
    description: 'The kind of limit on how long the recipient keeps the data: transient,
      a fixed period, until an event or date, indefinite, or indeterminate.'
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - dpv:hasStorageCondition
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: RetentionDuration
  retention_period:
    name: retention_period
    description: How long the data is kept, as an ISO 8601 duration, for example P90D
      or P6Y. Required when retention_duration is fixed_period; with until_event it
      is the time kept after the event.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - dpv:hasDuration
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: string
    pattern: ^P(\d+Y)?(\d+M)?(\d+W)?(\d+D)?(T(\d+H)?(\d+M)?(\d+S)?)?$
  retention_trigger:
    name: retention_trigger
    description: The event or date that ends retention, in plain text or as an ISO
      8601 date, for example "account closure" or 2027-12-31. Required when retention_duration
      is until_event or until_date.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: string
  retention_policy:
    name: retention_policy
    description: 'The retention policy or schedule entry that sets the limit: a name,
      section or URL. Not the policy text.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: string
  third_country:
    name: third_country
    description: The country outside the EEA that the data is transferred to, as an
      ISO 3166-1 alpha-2 code, for example US. Leave it out when the flow stays in
      the EEA.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - dpv:hasThirdCountry
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: string
    pattern: ^[A-Z]{2}$
  transfer_mechanism:
    name: transfer_mechanism
    description: The GDPR Chapter V mechanism for the transfer to third_country, or
      none.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - dpv:hasLegalBasis
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - PersonalDataProcessing
    range: TransferMechanism
  source:
    name: source
    description: Sender.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - Association
    - Fact
    - ThreatRecord
    - DataFlowFact
    - PillarAssessment
    range: NamedThing
    required: true
  target:
    name: target
    description: Receiver.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - Association
    - DataFlowFact
    range: NamedThing
    required: true
  asserted_by:
    name: asserted_by
    description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
      Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom
      each Fact.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: SendsDataTo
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
    owner: SendsDataTo
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true

```
</details></div>