---
search:
  boost: 10.0
---

# Class: PersonalDataProcessing 


_The GDPR facts about one processing operation that a DPIA and a record of processing need beyond its data categories and purpose: lawful basis, Art. 9 condition, data subjects, retention, and third-country transfer. sends_data_to edges take this mixin, matching the privacy and security properties of a data flow in the DataParade app (legalBasis, dataSubjectCategories, dataRetention, thirdCountry, transferSafeguards). Leave a slot out when its value is unknown; the DpiaSlot record says so and holds the interview question._



<div data-search-exclude markdown="1">



URI: [dp:PersonalDataProcessing](https://w3id.org/dataparade/ontology/PersonalDataProcessing)





```mermaid
 classDiagram
    class PersonalDataProcessing
    click PersonalDataProcessing href "../PersonalDataProcessing/"
      PersonalDataProcessing <|-- SendsDataTo
        click SendsDataTo href "../SendsDataTo/"
      
      PersonalDataProcessing : data_subject_categories
        
          
    
        
        
        PersonalDataProcessing --> "*" DataSubjectCategory : data_subject_categories
        click DataSubjectCategory href "../DataSubjectCategory/"
    

        
      PersonalDataProcessing : lawful_basis
        
          
    
        
        
        PersonalDataProcessing --> "0..1" LawfulBasis : lawful_basis
        click LawfulBasis href "../LawfulBasis/"
    

        
      PersonalDataProcessing : retention_duration
        
          
    
        
        
        PersonalDataProcessing --> "0..1" RetentionDuration : retention_duration
        click RetentionDuration href "../RetentionDuration/"
    

        
      PersonalDataProcessing : retention_period
        
      PersonalDataProcessing : retention_policy
        
      PersonalDataProcessing : retention_trigger
        
      PersonalDataProcessing : special_category_condition
        
          
    
        
        
        PersonalDataProcessing --> "0..1" SpecialCategoryCondition : special_category_condition
        click SpecialCategoryCondition href "../SpecialCategoryCondition/"
    

        
      PersonalDataProcessing : third_country
        
      PersonalDataProcessing : transfer_mechanism
        
          
    
        
        
        PersonalDataProcessing --> "0..1" TransferMechanism : transfer_mechanism
        click TransferMechanism href "../TransferMechanism/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Mixin | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [lawful_basis](lawful_basis.md) | 0..1 <br/> [LawfulBasis](LawfulBasis.md) | The GDPR Art | direct |
| [special_category_condition](special_category_condition.md) | 0..1 <br/> [SpecialCategoryCondition](SpecialCategoryCondition.md) | The GDPR Art | direct |
| [data_subject_categories](data_subject_categories.md) | * <br/> [DataSubjectCategory](DataSubjectCategory.md) | Whose personal data this processing concerns | direct |
| [retention_duration](retention_duration.md) | 0..1 <br/> [RetentionDuration](RetentionDuration.md) | The kind of limit on how long the recipient keeps the data: transient, a fixe... | direct |
| [retention_period](retention_period.md) | 0..1 <br/> [String](String.md) | How long the data is kept, as an ISO 8601 duration, for example P90D or P6Y | direct |
| [retention_trigger](retention_trigger.md) | 0..1 <br/> [String](String.md) | The event or date that ends retention, in plain text or as an ISO 8601 date, ... | direct |
| [retention_policy](retention_policy.md) | 0..1 <br/> [String](String.md) | The retention policy or schedule entry that sets the limit: a name, section o... | direct |
| [third_country](third_country.md) | 0..1 <br/> [String](String.md) | The country outside the EEA that the data is transferred to, as an ISO 3166-1... | direct |
| [transfer_mechanism](transfer_mechanism.md) | 0..1 <br/> [TransferMechanism](TransferMechanism.md) | The GDPR Chapter V mechanism for the transfer to third_country, or none | direct |



## Mixin Usage

| mixed into | description |
| --- | --- |
| [SendsDataTo](SendsDataTo.md) | Data/privacy flow from source to target |






## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'retention_duration': {'equals_string': 'fixed_period'}}``` |```{'retention_period': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'retention_duration': {'equals_string_in': ['until_event', 'until_date']}}``` |```{'retention_trigger': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'transfer_mechanism': {'value_presence': 'PRESENT'}}``` |```{'third_country': {'required': True}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:PersonalDataProcessing |
| native | dp:PersonalDataProcessing |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: PersonalDataProcessing
description: 'The GDPR facts about one processing operation that a DPIA and a record
  of processing need beyond its data categories and purpose: lawful basis, Art. 9
  condition, data subjects, retention, and third-country transfer. sends_data_to edges
  take this mixin, matching the privacy and security properties of a data flow in
  the DataParade app (legalBasis, dataSubjectCategories, dataRetention, thirdCountry,
  transferSafeguards). Leave a slot out when its value is unknown; the DpiaSlot record
  says so and holds the interview question.'
from_schema: https://w3id.org/dataparade/ontology
mixin: true
slots:
- lawful_basis
- special_category_condition
- data_subject_categories
- retention_duration
- retention_period
- retention_trigger
- retention_policy
- third_country
- transfer_mechanism
rules:
- preconditions:
    slot_conditions:
      retention_duration:
        name: retention_duration
        equals_string: fixed_period
  postconditions:
    slot_conditions:
      retention_period:
        name: retention_period
        required: true
  description: A fixed retention period states the period.
- preconditions:
    slot_conditions:
      retention_duration:
        name: retention_duration
        equals_string_in:
        - until_event
        - until_date
  postconditions:
    slot_conditions:
      retention_trigger:
        name: retention_trigger
        required: true
  description: Retention until an event or a date names the event or the date.
- preconditions:
    slot_conditions:
      transfer_mechanism:
        name: transfer_mechanism
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      third_country:
        name: third_country
        required: true
  description: A transfer mechanism is for a transfer to a named third country.

```
</details>

### Induced

<details>
```yaml
name: PersonalDataProcessing
description: 'The GDPR facts about one processing operation that a DPIA and a record
  of processing need beyond its data categories and purpose: lawful basis, Art. 9
  condition, data subjects, retention, and third-country transfer. sends_data_to edges
  take this mixin, matching the privacy and security properties of a data flow in
  the DataParade app (legalBasis, dataSubjectCategories, dataRetention, thirdCountry,
  transferSafeguards). Leave a slot out when its value is unknown; the DpiaSlot record
  says so and holds the interview question.'
from_schema: https://w3id.org/dataparade/ontology
mixin: true
attributes:
  lawful_basis:
    name: lawful_basis
    description: The GDPR Art. 6(1) lawful basis of this processing.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - dpv:hasLegalBasis
    rank: 1000
    owner: PersonalDataProcessing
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
    owner: PersonalDataProcessing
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
    owner: PersonalDataProcessing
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
    owner: PersonalDataProcessing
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
    owner: PersonalDataProcessing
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
    owner: PersonalDataProcessing
    domain_of:
    - PersonalDataProcessing
    range: string
  retention_policy:
    name: retention_policy
    description: 'The retention policy or schedule entry that sets the limit: a name,
      section or URL. Not the policy text.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PersonalDataProcessing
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
    owner: PersonalDataProcessing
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
    owner: PersonalDataProcessing
    domain_of:
    - PersonalDataProcessing
    range: TransferMechanism
rules:
- preconditions:
    slot_conditions:
      retention_duration:
        name: retention_duration
        equals_string: fixed_period
  postconditions:
    slot_conditions:
      retention_period:
        name: retention_period
        required: true
  description: A fixed retention period states the period.
- preconditions:
    slot_conditions:
      retention_duration:
        name: retention_duration
        equals_string_in:
        - until_event
        - until_date
  postconditions:
    slot_conditions:
      retention_trigger:
        name: retention_trigger
        required: true
  description: Retention until an event or a date names the event or the date.
- preconditions:
    slot_conditions:
      transfer_mechanism:
        name: transfer_mechanism
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      third_country:
        name: third_country
        required: true
  description: A transfer mechanism is for a transfer to a named third country.

```
</details></div>