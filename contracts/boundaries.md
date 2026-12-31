---
id: contracts.boundaries
domain: contracts
depends_on: [contracts.records]
produces: [headless commands, connector obligations, replay and recovery]
---
# Execution boundary

The product coordinates payroll. Contracted providers and authorized employer specialists supply jurisdiction rules, actual tax calculations, identity verification, money movement and agency submission. The headless core validates inputs, preserves versions and proves its own arithmetic and evidence relationships. A calculated amount is not permission to pay. A provider accepting an instruction does not prove the employee received money or an agency accepted a return.

## Command protocol

Command input consists of identity from authenticated session, workspace and employer, immutable command ID, named action, target, expected revision (zero on creation), material version where applicable, typed payload and optional correlation. Result includes committed sequence, target and affected IDs, revisions, visible next actions, pending operations and reason codes. Never accept caller-supplied grants, liability totals or external acceptance without authenticated evidence.

1. Revalidate session, effective access and required assurance. Hidden and absent records receive indistinguishable responses. Reject unknown actions, injected fields and contradictory unit tags.
2. Within one serializable boundary lock affected subjects in canonical scope, type and ID order. Check prior receipt by scope, actor and command ID. Identical normalized body and target return the authorized original receipt. Changed input rejects key reuse. A new command compares expected revisions and authority against current state.
3. Evaluate state, cross-record constraints, effective calendar, signature eligibility and monetary effects. Persist all changed records, evidence links, append-only events, ledger entries, outbox operations and receipt atomically. Never send network requests from inside the transaction.
4. Return explicit errors for stale version, failed assurance, unsupported capability, invalid fields, missing prerequisite, duplicate source, insufficient funds, unknown outcome or temporary unavailability. Preserve drafts on correctable failure. Only transient transport retries use the same command. A deliberate edit receives a fresh key.

Read interfaces return visible records, allowed actions and field-level redactions. Lists accept typed filters, sort, opaque cursor and limit 1–200. Sort ties break by ID. Bind cursors to employer, effective grants, filter, sort, snapshot and 15-minute expiry. Report last observed provider time and projection sequence. Searches, counts and exports must apply the same visibility predicates. Use authoritative data for decisions, with required minimum commit sequence after a write.

## Capability ports

| Port | Input | Required output |
|---|---|---|
| Identity and firm | verified invitation, group change, employment end, credential assurance | stable subject, effective memberships, revocation epoch and actor evidence |
| Registration | employer, worksite, authorized signer and hosted session purpose | readiness by jurisdiction, obligations, missing fields, case and receipt |
| Payroll | employer, roster, schedules, exact inputs and prior totals by version | prepared roster, calculation generation, component trace, blockers, debit schedule, submission, cancellation and correction references |
| Labor rules | assignment classification, segments, site history and remuneration | ordered buckets, eligibility, rate basis, exceptions and versioned approval |
| Tax and filing | year, jurisdictions, taxable inputs, elections, prior balances, agency destinations | withholding and employer components, limits used, filing tasks, submissions, notices and outcomes |
| Funding | verified account token, collection mandate, dated instructions, stable reference | verified capability, cutoff, acceptance, return, settlement and recovery lookup |
| Benefits | restricted application, employee elections, qualifying event and effective dates | plan terms, insurer acceptance, covered dates, premiums and reconciliation evidence |
| Documents | upload intent, media, access category and retention | quarantined object, scan status, signer proof, immutable rendition, disclosure history |
| Time and recruiting | source generation, stable external IDs, employment mapping and changed ranges | validated events, retry cursor, rejected records and source-level coverage |
| Books | effective dimension map, journal and representation | per-entry acceptance, remote ID, readback, drift and repair details |
| Notifications | recipient subject, redacted template, channel and occurrence | delivery evidence, opt-out status or repairable failure |

Every connector declares regions, environments, object ownership, version, supported actions, delivery ordering, idempotency retention and status lookup. Fail closed for unverified writes. An integration without suitable money-movement guarantees is read-only or manually reconciled. A provider's additional restriction can block a locally valid command.

## Durable effects

Persist an operation with immutable target version, approved purpose, normalized payload, stable external key, connection generation, lease generation, attempt count, next lookup time and prior reference. A worker acquires a bounded lease, rechecks the version and reserves execution before I/O. A superseded lease may report evidence but never initiate another effect. If a worker disappears after execution began, use lookup before considering retry.

| Observation | Action |
|---|---|
| Definitive rejection before effect | attach diagnostics, release only unconsumed reservations, return to editable remediation |
| Accepted with remote object | retain obligation and processing status. Fetch authoritative outcome |
| Connection loss, timeout or inconsistent reference | mark uncertain, inhibit equivalent execution, reconcile by stable key or provider case |
| Confirmed success | attach distinct source occurrence, apply exactly once locally and schedule dependent work |
| Return or reversal | link to original fact, create compensating entries and reopen precisely the affected obligations |
| Contradictory terminal evidence | retain both observations, block further automation on affected records and open independent review |

Verify provider callbacks using the supported verification library over original bytes and trusted connection metadata. Persist inbox by connection and event ID before acknowledging. Identical repeat is inert. Changed bytes under one ID open an incident. Deduplicate monetary facts independently by origin, object, effect and occurrence, covering the same event delivered by feed and callback. Order status snapshots by authoritative generation. When ordering is ambiguous fetch current state. Never discard a distinct older payment or correction merely because the run is already complete.

Feed pages apply transactionally with cursor advancement. A partial roster is not proof of termination. On expired cursor rebuild a bounded overlap from the last verified statement and compare source totals before accepting a fresh cursor. Preserve history on reconnect. New provider credentials cannot silently rebind an existing employer or payee.
