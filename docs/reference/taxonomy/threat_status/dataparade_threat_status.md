# dataparade_threat_status 

The statuses the scanner gives a STRIDE threat: unknown, mitigated, open. The values are generated from the scanner type ThreatStatus, which is TypeScript. The STRIDE rule pack (version 3) sets mitigated and open through its status rules and leaves every other threat unknown; the script fails when the pack and the type differ. Statuses that a person sets (accepted, not applicable) are not scanner statuses and are not in this vocabulary. Do not edit the values by hand.

URI: https://w3id.org/dataparade/ontology/taxonomy/threat-status