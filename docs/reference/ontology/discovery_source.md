---
search:
  boost: 5.0
---

# Slot: discovery_source 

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
| Range | [DiscoverySource](DiscoverySource.md) |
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
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ScanRun
- CloudObservation
range: DiscoverySource

```
</details></div>