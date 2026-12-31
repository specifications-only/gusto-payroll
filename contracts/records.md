---
id: contracts.records
domain: contracts
depends_on: []
produces: [identity and temporal model, exact units, aggregate ownership]
---
# Shared records and boundaries

A payroll workspace represents one employer group. A firm can administer several workspaces only through named, independently revocable grants. Each workspace owns legal employers. A legal employer is the boundary of payroll, registrations, bank authorizations, books, filing and identity with the processor. One worker may have multiple employments. Never join or merge employers on address, tax number fragments, email, bank account or legal name.

All durable entities have opaque identity, workspace, owning employer or explicit workspace scope, immutable creation time and actor, latest revision and archival status. References include scope and kind. Reject cross-employer economic references. Shared company templates are copied into versioned employer policy before use. Membership alone gives no general access to private information.

| Aggregate | Required attributes beyond the shared envelope |
|---|---|
| Employer | display name, verified legal profile reference, tax identity token, office zone, home currency, capability states, authorized signer, funding consent, current period |
| Establishment | employer, validated address reference, location zone, jurisdiction assignments, effective interval, reporting code |
| Person | owner account, preferred identity, legal identity vault reference, verified contacts, communication preferences |
| Employment | person, legal employer, engagement type, original hire, current service interval, reporting unit, manager, work authorization task status, effective classification reference |
| Job assignment | employment, role, location, pay basis, rate schedule, standard hours, compensation policy, effective dates |
| Work segment | start and end instants, zone, assignment, work site, kind, source, approvals and edit lineage |
| Leave lot | employment, plan version, source, signed time units, available and expiry dates, reservation reference |
| Election | worker, plan, coverage class, beneficiaries or dependents in restricted store, dates, employee and employer formulas, external confirmation |
| Run | employer, kind, immutable period and pay-date snapshot, run identity, material version, roster, input manifest, calculation generations, approval graph and external operation |
| Statement | run version, employment, occurrence, gross-to-net breakdown, allocations, provider calculation reference, delivery state and successor |
| Liability | employer, component and counterparty, jurisdiction, source, amount, due date, payment evidence, open amount |
| Payment instruction | obligation, source and destination versions, amount, method, execution deadline, external key, processing history |
| Filing | agency, form family, tax year and interval, version, amount references, signer, delivery evidence, acceptance and amendment chain |
| Evidence | subject, data class, uploader, scan state, proof and object references, retention policy, access log |
| Activity | subject revision, committed sequence, command ID, actor and represented principal, effective time, observed time, changes and reason |

Extend these records in each domain. A draft may omit fields required at the next gate. Persist incompleteness with explicit missing-field paths. Unknown, zero, absent and waived are different states. Completion derives from required tasks and fresh provider acknowledgements.

## Effective time and history

Store UTC instants with millisecond resolution. Use half-open intervals [from,to). Keep local civil dates, jurisdiction zones, source offsets and time-zone database version when an instant is derived. Employee-facing inclusive end dates become the next local date internally. Record effective time separately from when the change was known. To answer “what terms applied on D as known at K,” select revisions recorded by K, remove only those already superseded by K, then filter effective interval containing D. For one-valued fields require exactly one active value where required. Reject overlaps and uncovered days in active assignments.

A retroactive change never rewrites a finalized run. Split the prior effective interval into unaffected prefix and suffix plus replacement section. Preserve superseded record and reason. Enumerate timecards, benefits, filings and statements that intersect changed dates. Invalidate unsubmitted dependent snapshots. Create comparison tasks for finalized results. Show changed facts under both previous and corrected meaning. Confidential corrections cannot leak prior legal names or identifiers into ordinary activity history.

## Exact representation

Initial employer payroll currency is USD with cents. Contractor quotes may carry a supported currency, pinned exponent 0–4 and a rational exchange rate in source-account minor units per destination minor unit. Keep provider amounts at their declared precision on ingestion. Reject ambiguous locale separators, exponent notation, mixed unit tags and fractional digits beyond declared precision. Never store approximate amounts. A single voluntary input magnitude is at most 10¹⁴ minor units. Use exact unbounded intermediate arithmetic. Split larger imports at document boundaries. Preserve out-of-contract provider observations in restricted quarantine with blocked reconciliation.

Rates are nonnegative rationals in cents per hour, day, unit or pay year. Percentages are integer millionths of one unless the provider supplies a finer rational. Work time uses integer seconds. The clock port supplies raw instants. Do not round every punch to a minute. A provider requiring fixed decimal hours gets one explicitly reviewed conversion preserving original seconds and variance. Monetary totals sum already posted integer components.

Define nearest-even(x) for signed rational x by rounding absolute magnitude to nearest integer, choosing the even neighbor at a tie, then restoring sign. Default local estimates use this rule at the specified component boundary. A versioned authoritative instruction may require a different boundary or direction. Record exact input, operation, rounding mode, result and source version. Never recompute a posted cent from a displayed rate.

For signed total S and nonnegative weights w with W=sum w>0, distribute floor(abs(S)wᵢ/W), then one extra unit to each largest positive numerator remainder until exhausted, ties by durable line ID ascending. Restore sign. A zero weight receives zero. If S=0 return zero shares for any nonempty vector. Reject positive allocation to empty or all-zero recipients. Reversals reuse original shares.

## Mutability

Revision increments on every state mutation. Material version changes when a financial or decision input changes, including employment, date, direction, jurisdiction, terms, amounts, evidence used for approval, calculation, payee or funding. Comments, delivery receipts and viewing preferences do not invalidate monetary approval. One command may alter multiple aggregates atomically. Audit history is append-only. Archive affects new selection only. Effective correction, compensation and irreversible destruction under an approved retention plan are distinct operations.
