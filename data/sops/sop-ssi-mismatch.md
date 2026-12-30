# SOP: SSI mismatch

## Detection
An SSI mismatch occurs when the custodian, BIC or account on the counterparty confirmation
differs from the standing settlement instruction held in the SSI database.

## Resolution
1. Look up the golden SSI record for the counterparty.
2. If our record is current, email the counterparty asking them to amend their instruction.
3. Never include full account numbers in outbound email.
4. Outbound messages require four-eyes approval.
