---
search:
  boost: 0.5
---

# Slot: discovery_source  <span style="color: red;"><strong> (DEPRECATED) </strong></span> 


_Former name of fact_source. Use fact_source._



<div data-search-exclude markdown="1">



URI: [dp:discovery_source](https://w3id.org/dataparade/ontology/discovery_source)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ScanRun](ScanRun.md) | One run of the DataParade scanner over a source revision |  no  |
| [CloudObservation](CloudObservation.md) | An observation of cloud infrastructure through a provider API |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [FactSource](FactSource.md) |
| Domain Of | [ScanRun](ScanRun.md), [CloudObservation](CloudObservation.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:discovery_source |
| native | dp:discovery_source |




## LinkML Source

<details>
```yaml
name: discovery_source
description: Former name of fact_source. Use fact_source.
deprecated: Renamed to fact_source in 0.9.0. Kept because dataparade-cli writes dp:discovery_source
  on the ScanRun in provenance.jsonld.
from_schema: https://w3id.org/dataparade/ontology
deprecated_element_has_exact_replacement: fact_source
rank: 1000
domain_of:
- ScanRun
- CloudObservation
range: FactSource

```
</details></div>