---
search:
  boost: 2.0
---


# Enum: DataSubjectCategory 




_Category of data subject whose personal data a flow carries or a system processes._



<div data-search-exclude markdown="1">

URI: [dp:DataSubjectCategory](https://w3id.org/dataparade/ontology/DataSubjectCategory)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| customer | dpv:Customer | People who buy goods or services from the organisation |
| user | dpv:User | People who use the service, whether or not they pay for it |
| subscriber | dpv:Subscriber | People who subscribe to a service, such as a newsletter or a plan |
| website_visitor | None | People who visit a website or app without an account |
| employee | dpv:Employee | Employees of the organisation |
| job_applicant | dpv:JobApplicant | People who apply for a job with the organisation |
| business_contact | None | Contact people at suppliers, partners and business customers |
| child | dpv:Child | People below the age of digital consent in their jurisdiction (GDPR Art |
| patient | dpv:Patient | People who receive health care or health-related services |
| student | dpv:Student | Students of an educational institution |
| citizen | dpv:Citizen | Citizens of a jurisdiction, usually as users of public services |




## Slots

| Name | Description |
| ---  | --- |
| [data_subject_categories](data_subject_categories.md) | Whose personal data this processing concerns |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: DataSubjectCategory
description: Category of data subject whose personal data a flow carries or a system
  processes.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  customer:
    text: customer
    description: People who buy goods or services from the organisation.
    meaning: dpv:Customer
    aliases:
    - customers
  user:
    text: user
    description: People who use the service, whether or not they pay for it.
    meaning: dpv:User
  subscriber:
    text: subscriber
    description: People who subscribe to a service, such as a newsletter or a plan.
    meaning: dpv:Subscriber
  website_visitor:
    text: website_visitor
    description: People who visit a website or app without an account.
    aliases:
    - website_visitors
    close_mappings:
    - dpv:Visitor
  employee:
    text: employee
    description: Employees of the organisation.
    meaning: dpv:Employee
    aliases:
    - employees
  job_applicant:
    text: job_applicant
    description: People who apply for a job with the organisation.
    meaning: dpv:JobApplicant
    aliases:
    - job_applicants
  business_contact:
    text: business_contact
    description: Contact people at suppliers, partners and business customers. DPV
      has no concept for them yet, so the value has no mapping.
    aliases:
    - business_contacts
  child:
    text: child
    description: People below the age of digital consent in their jurisdiction (GDPR
      Art. 8). Children are vulnerable data subjects, which a DPIA must weigh.
    meaning: dpv:Child
    aliases:
    - minors
  patient:
    text: patient
    description: People who receive health care or health-related services.
    meaning: dpv:Patient
    aliases:
    - patients
  student:
    text: student
    description: Students of an educational institution.
    meaning: dpv:Student
    aliases:
    - students
  citizen:
    text: citizen
    description: Citizens of a jurisdiction, usually as users of public services.
    meaning: dpv:Citizen
    aliases:
    - citizens

```
</details>

</div>