---
search:
  boost: 2.0
---


# Enum: RetentionDuration 




_Kind of retention limit on personal data. Use it with retention_period, retention_trigger or both._



<div data-search-exclude markdown="1">

URI: [dp:RetentionDuration](https://w3id.org/dataparade/ontology/RetentionDuration)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| transient | None | Not stored: the data is deleted as soon as the processing it was sent for is ... |
| fixed_period | dpv:TemporalDuration | Kept for a fixed period, such as 90 days or 6 years |
| until_event | dpv:UntilEventDuration | Kept until an event happens, such as account closure or the end of a contract... |
| until_date | dpv:UntilTimeDuration | Kept until a fixed date |
| indefinite | dpv:EndlessDuration | Kept with no end, on purpose |
| indeterminate | dpv:IndeterminateDuration | The organisation cannot say how long the data is kept, for example because th... |




## Slots

| Name | Description |
| ---  | --- |
| [retention_duration](retention_duration.md) | The kind of limit on how long the recipient keeps the data: transient, a fixe... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: RetentionDuration
description: Kind of retention limit on personal data. Use it with retention_period,
  retention_trigger or both.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  transient:
    text: transient
    description: 'Not stored: the data is deleted as soon as the processing it was
      sent for is done, for example a request a service handles in memory. DPV has
      no concept for it.'
  fixed_period:
    text: fixed_period
    description: Kept for a fixed period, such as 90 days or 6 years. retention_period
      holds the period.
    meaning: dpv:TemporalDuration
  until_event:
    text: until_event
    description: Kept until an event happens, such as account closure or the end of
      a contract, sometimes plus a fixed period. retention_trigger names the event.
    meaning: dpv:UntilEventDuration
  until_date:
    text: until_date
    description: Kept until a fixed date. retention_trigger holds the date.
    meaning: dpv:UntilTimeDuration
  indefinite:
    text: indefinite
    description: Kept with no end, on purpose. A DPIA should justify it or treat it
      as a risk.
    meaning: dpv:EndlessDuration
  indeterminate:
    text: indeterminate
    description: 'The organisation cannot say how long the data is kept, for example
      because the recipient sets its own retention. Not the same as an unknown slot:
      someone answered, and the answer is that no limit can be determined.'
    meaning: dpv:IndeterminateDuration

```
</details>

</div>