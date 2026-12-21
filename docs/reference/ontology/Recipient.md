---
search:
  boost: 10.0
---

# Class: Recipient 


_One recipient of the assessed personal data (GDPR Art. 4(9)) and its role. Usually the target of a sends_data_to edge, such as an ExternalSystem._



<div data-search-exclude markdown="1">



URI: [dp:Recipient](https://w3id.org/dataparade/ontology/Recipient)





```mermaid
 classDiagram
    class Recipient
    click Recipient href "../Recipient/"
      Recipient : recipient
        
      Recipient : recipient_role
        
          
    
        
        
        Recipient --> "0..1" RecipientRole : recipient_role
        click RecipientRole href "../RecipientRole/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [recipient](recipient.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | URI of the element that receives the data, such as an ExternalSystem | direct |
| [recipient_role](recipient_role.md) | 0..1 <br/> [RecipientRole](RecipientRole.md) | The recipient's GDPR role | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dpia](Dpia.md) | [recipients](recipients.md) | range | [Recipient](Recipient.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Recipient |
| native | dp:Recipient |
| close | dpv:Recipient |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Recipient
description: One recipient of the assessed personal data (GDPR Art. 4(9)) and its
  role. Usually the target of a sends_data_to edge, such as an ExternalSystem.
from_schema: https://w3id.org/dataparade/ontology
close_mappings:
- dpv:Recipient
slots:
- recipient
- recipient_role

```
</details>

### Induced

<details>
```yaml
name: Recipient
description: One recipient of the assessed personal data (GDPR Art. 4(9)) and its
  role. Usually the target of a sends_data_to edge, such as an ExternalSystem.
from_schema: https://w3id.org/dataparade/ontology
close_mappings:
- dpv:Recipient
attributes:
  recipient:
    name: recipient
    description: URI of the element that receives the data, such as an ExternalSystem.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - dpv:hasRecipient
    rank: 1000
    owner: Recipient
    domain_of:
    - Recipient
    range: uriorcurie
    required: true
  recipient_role:
    name: recipient_role
    description: The recipient's GDPR role.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Recipient
    domain_of:
    - Recipient
    range: RecipientRole

```
</details></div>