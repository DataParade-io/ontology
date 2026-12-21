---
search:
  boost: 2.0
---


# Enum: ProvenanceMethod 




_How a value is known: read from code, inferred, ambiguous, matched by name, or confirmed by a person (DATAP-1059). Source says who or what produced the Fact; method says how sure we are of each step that supports it. A scan can read a value from code or only match it by name; an interview can only confirm it. Ordered from code evidence to a person's confirmation; ambiguous marks evidence that does not settle the value. Used on Fact (provenance_method), and kept free of Fact-specific wording so that per-hop provenance of a data flow (DATAP-1057) can reuse it._



<div data-search-exclude markdown="1">

URI: [dp:ProvenanceMethod](https://w3id.org/dataparade/ontology/ProvenanceMethod)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| read_from_code | None | Stated directly in source code, configuration or infrastructure as code, and ... | Title: Read from code<br>|
| inferred | None | Deduced from indirect evidence rather than read: a heuristic over several sig... | Title: Inferred<br>|
| ambiguous | None | The evidence points to more than one value, or does not settle the value | Title: Ambiguous<br>|
| name_matched | None | Known only because a name matched a known one, for example a package or host ... | Title: Name matched<br>|
| confirmed_by_person | None | A person confirmed the value, in an interview, a review, or by accepting a pr... | Title: Confirmed by a person<br>|




## Slots

| Name | Description |
| ---  | --- |
| [provenance_method](provenance_method.md) | How the value is known: read_from_code, inferred, ambiguous, name_matched or ... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ProvenanceMethod
description: 'How a value is known: read from code, inferred, ambiguous, matched by
  name, or confirmed by a person (DATAP-1059). Source says who or what produced the
  Fact; method says how sure we are of each step that supports it. A scan can read
  a value from code or only match it by name; an interview can only confirm it. Ordered
  from code evidence to a person''s confirmation; ambiguous marks evidence that does
  not settle the value. Used on Fact (provenance_method), and kept free of Fact-specific
  wording so that per-hop provenance of a data flow (DATAP-1057) can reuse it.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  read_from_code:
    text: read_from_code
    description: 'Stated directly in source code, configuration or infrastructure
      as code, and read by a rule: for example a URL literal, an SDK import or a resource
      block. The location cites where.'
    title: Read from code
  inferred:
    text: inferred
    description: 'Deduced from indirect evidence rather than read: a heuristic over
      several signals, a model''s proposal, or a rule over other properties. Not stated
      anywhere directly.'
    title: Inferred
  ambiguous:
    text: ambiguous
    description: The evidence points to more than one value, or does not settle the
      value. Recorded so the evidence is not lost; treat the value as unconfirmed
      until a person decides.
    title: Ambiguous
  name_matched:
    text: name_matched
    description: 'Known only because a name matched a known one, for example a package
      or host name matched to a catalog alias. Weaker than read_from_code: the same
      name can mean something else.'
    title: Name matched
  confirmed_by_person:
    text: confirmed_by_person
    description: A person confirmed the value, in an interview, a review, or by accepting
      a proposal. The record names the person and when.
    title: Confirmed by a person

```
</details>

</div>