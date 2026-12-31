---
id: operations.readiness
domain: operations
depends_on: [verification.traces]
produces: [capability certification, pilot sequence, incident responsibility and restore drill]
---
# Operational readiness and launch

The application is ready for evaluation when it can reproduce an approved register against an isolated provider environment. It is ready for an employer only when its configured capabilities, authority boundaries and recovery procedures have been independently verified for that employer. These are separate gates. Never promote a demo employer, historical shadow run or simulated connector to live execution by changing a display flag.

## Evidence register

Maintain one release record per deployment, employer, provider generation and capability. Each entry includes release version, verification instant, operator, independent reviewer, scope, supporting evidence location, required follow-up date, outstanding exceptions, resulting capability state and invalidation trigger. The operator who performed a sensitive verification cannot alone approve its override.

| Capability | Required positive evidence | Negative or failure evidence | Invalidation trigger |
|---|---|---|---|
| Employer identity | confirmed client binding and authorized signer | attempted cross-company mapping refused | provider organization or legal entity changes |
| People administration | approved employee creation and effective change | worker and manager access restrictions enforced | role model, directory or identity release changes |
| Timekeeping | approved source interval arrives at payroll exactly once | duplicate, missing stop and daylight issue enter repair | time connector or worksite rule changes |
| Leave | entitlement, reservation and consumption reconcile | overlapping approval and cap treatment verified | plan or service calendar version changes |
| Benefits | confirmed employee and employer amounts appear in correct periods | retroactive coverage and rejected dependent enrollment handled | carrier, plan or mapping change |
| Tax treatment | validated provider calculation for applicable year and scope | missing registration and stale release block execution | jurisdiction, effective rule or account change |
| Funding | verified employer source and payout method | missing mandate, cutoff and unknown transmission exercise | account, provider or lead-time change |
| Payroll execution | complete provider test receipt and balanced source claims | interrupted submission, duplicate callback and cancellation race | transport or calculation contract change |
| Contractors | verified payee, supported corridor and invoice classification | expired quote, unsupported corridor and duplicate invoice | payout provider or service jurisdiction change |
| Filings | supported test acknowledgement and evidence retrieval | rejected filing remains distinct from employee payment | form year, authorized party or filing assignment change |
| Books | accepted journal, correct dimensions and readback | partial batch and attachment retry preserve primary ID | account or connector mapping changes |
| Worker documents | confirmed release to verified subject | alternate access after termination without staff exposure | delivery provider or identity policy changes |
| Restoration | isolated recovery reproduces balances and unresolved operations | outgoing requests blocked during restore | storage topology or key management changes |

A capability failing its check becomes restricted within the smallest verified scope. Do not deactivate unrelated companies merely because a single provider organization has a mapping exception. Do not hide dependent effects either. A payroll capability that relies on invalid tax coverage cannot stay unconditionally active. Show the dependency chain, affected upcoming occurrences and emergency contact.

## Pilot sequence

First configure a nonproduction employer using provider-approved identities, documented test money and isolated channels. Disable all live bank and agency integrations at the network and application boundaries. Confirm that a user attempting to paste a production connection into the test workspace is refused. Run the verification histories, include expected provider refusals and compare complete payroll components with independent evidence held by the reviewer.

Next connect the live employer with read-only capabilities supported by its grant. Inventory legal entities, working jurisdictions, prior filing duties, employees, payment directions, plan scope, eligible calendars and pending predecessor operations. Compare planned access with actual source coverage. Never infer that no previous transfers exist because the current credential lacks payment history permission. Resolve incomplete coverage before financial activation.

A shadow cycle uses an authorized, nontransmitting calculation. It cannot be executed through the shadow run ID. Show differences by type and require reviewer evidence for every unexplained effect. If a provider cannot make a preview without a financial action, use isolated test or externally approved historical evidence rather than generating an unintended live transaction.

Before enabling a first real payroll, complete the [cutover gates](../payroll/migration.md), assign a primary and backup for each service day, confirm last safe submission, agree employee communications and document the recovery path for a missed debit. Enable execution only for the approved legal employer and occurrence. Keep recurring automatic permission disabled until a separately reviewed mandate is active.

Immediately after the first authorized run reconcile the provider register, employee distribution, company bank collection, filing responsibilities and accounting export. Compare pending and completed items against stated provider timing. A missing outcome requires follow-up at the right stage, not an assumption that the entire launch succeeded or failed. Capture root cause and prevention for each discrepancy and close the pilot only with a verified owner for remaining future obligations.

## Deadline and incident desk

Maintain employer-local service windows and escalation coverage including observed holidays. An incident has scope, responsible service team, affected processor generation, contact channel, verified incident reference, financial exposure and nearest material deadline. Link all blocked runs, deposits, employer accounts and worker tasks. A count of employees affected can be visible to a coordinator without access to individual money.

Priority is determined by actual harm or imminent irreversible deadline. Uncertain live money, unauthorized access or mismatched employer mapping requires immediate containment. A payroll or filing blocker before the next staffed interval goes to active escalation. A delayed read-only projection with safe authoritative detail remains a service repair. Escalation changes response ownership, never authorization level.

### Provider incident before submission

Confirm latest accepted operation by direct provider lookup. If the provider cannot verify a prior dispatch, classify as uncertain and suspend duplicate release. If there is proof that no dispatch began, preserve the approved packet and calculate remaining safe time. Ask designated provider owner to verify available methods and dates. A changed method, fee, source or pay date requires a revised authorization. Log every contact, provider reference and next decision instant. Keep the affected company's status visible independently from generic platform health.

### Missing employee deposit

Start with the worker's authenticated report and identify the exact allocation by statement and destination suffix. Compare provider state and any bank return. A pending transfer is not a confirmed return. Explain current evidence without revealing employer bank details. If a trace can be requested, track trace reference and due response. When a return is proven, open payment-only replacement for that amount. If the bank reports settlement while recipient disputes receipt, hold for specialist investigation. Never change the worker's routing based solely on a message.

### Unauthorized change or incorrect recipient

Suspend relevant ability to change or release further amounts. Invalidate sensitive sessions, collect protected provider references and notify incident owners through trusted channels. Identify whether the change is proposed, approved, transmitted or already settled. A credential reset may stop future access but cannot cancel a bank action. Check provider-supported intervention, document actual outcome and protect unaffected worker payments. Review every grant and active instruction related to the incident. Do not put sensitive account or employee details in general support chat.

### Late registration or agency response

Identify the affected jurisdiction, actual authority requirement, workers, pay periods, accountable filing party and current provider guidance. Preserve original deadlines and timestamps. Never backdate an acknowledgement. Assign the pending action and communication path, show the responsible specialist the submission and delivery evidence and create any linked payment or return adjustment. A notice should not trigger automatic withholding changes without verified authority.

## Restore qualification

Choose a recovery point preceding at least one committed payroll, one payment return and one access revocation. Restore database, protected object references, key versions and audit sequence to an isolated environment. Block external sends at the gateway and operation scheduler. Verify missing protected evidence becomes an explicit unavailable record rather than an empty accepted form.

Reconstruct current effective terms, earning-source ownership, active leave reservations, signed calculation generations, remaining payment allocations, provider statement status and tax liabilities from retained facts. Compare each against a separately captured control file. Verify account balances per employer and currency, not just across the entire deployment. A debit in one employer cannot offset a missing credit in another.

Recover provider events after the checkpoint by read-only lookup and replay. For each operation started before the failure, identify actual provider state and next permitted action. A local outbox record restored as ready may already have been executed in production. Hold it until its immutable provider key is reconciled. Unresolved cases remain blocked. Reapply access revocations, terminated relationships, retention tombstones and latest permission rules before any human retrieval.

Verify a recorded employee statement can be opened by its authorized recipient and refused to a revoked staff account. Confirm a previously closed employer has no new execution rights. Confirm receipt keys prevent duplicate preparation and registration. Record elapsed restoration time, observed unrecoverable intervals, provider lag, exceptions and supervisor signoff. Compare with the approved recovery objectives and remediate failures before claiming readiness.

## Version transition and maintenance

A release affecting pay periods, calculation boundaries or disclosure must contain an impact manifest. Identify existing snapshots whose interpretation may change, the prior and new codecs, migration steps, supported rollback reader and financial operations that cannot be rolled back. Keep old evidence readable. A new calendar or tax release applies only to the correct effective range. A change to a previously unhandled edge requires an example in the owning domain and a regression trace.

For migrations of financial storage, compare old and new read projections over frozen employer samples with zero tolerance in posted money. Review each difference explicitly. Do not correct a historic bug by invisibly changing previously issued totals. Record an identified adjustment case or display the older historical interpretation separately as appropriate. Resume native dispatch only when every active generation can be interpreted and its operation identity preserved.
