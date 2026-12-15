---
search:
  boost: 2.0
---


# Enum: BoundaryKind 




_What kind of boundary a Boundary node is. Found from code evidence alone (DATAP-913)._



<div data-search-exclude markdown="1">

URI: [dp:BoundaryKind](https://w3id.org/dataparade/ontology/BoundaryKind)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| system | None | The system under analysis |
| browser | None | Frontend code that runs in the user's browser |
| service | None | Backend or API code that the team runs |
| worker | None | Background workers and serverless functions, for example Lambdas |
| data_store | None | A database, cache, queue or object store |
| third_party | None | A vendor, third-party API or SDK outside the system |
| external_actor | None | People and other actors outside the system |
| region | None | A geographic region or legal jurisdiction (a country, a cloud region, or a gr... |
| other | None | Code that fits no other kind |




## Slots

| Name | Description |
| ---  | --- |
| [boundary_kind](boundary_kind.md) |  |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: BoundaryKind
description: What kind of boundary a Boundary node is. Found from code evidence alone
  (DATAP-913).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  system:
    text: system
    description: The system under analysis. Outermost boundary of first-party code.
  browser:
    text: browser
    description: Frontend code that runs in the user's browser.
  service:
    text: service
    description: Backend or API code that the team runs.
  worker:
    text: worker
    description: Background workers and serverless functions, for example Lambdas.
  data_store:
    text: data_store
    description: A database, cache, queue or object store.
  third_party:
    text: third_party
    description: A vendor, third-party API or SDK outside the system.
  external_actor:
    text: external_actor
    description: People and other actors outside the system.
  region:
    text: region
    description: A geographic region or legal jurisdiction (a country, a cloud region,
      or a grouping such as the EEA) that the elements inside it run or store data
      in. A flow between two region boundaries crosses a border. The region is in
      country_code, cloud_region and jurisdiction on the Boundary (DATAP-1071).
  other:
    text: other
    description: Code that fits no other kind.

```
</details>

</div>