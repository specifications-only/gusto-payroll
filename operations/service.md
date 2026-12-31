---
id: operations.service
domain: operations
depends_on: [finance.books, people.development]
produces: [connector lifecycle, schedules, privacy and incident recovery]
---
# Operational requirements

Deploy environment-isolated identity, transactional state, protected evidence storage, key management, provider integrations, job leases and audit archive. No programming language or hosting vendor is required. Separate read-only analysis from authority to initiate financial operations. Verify connectivity and authorization per capability at startup. Refuse to start live money movement with a test provider, simulated signatures or unverified callback binding.

## Data handling

Store only opaque vault references for bank and government identifiers. Collect sensitive details through an authorized provider-hosted session. Return masked values and the minimum visible status. Isolate medical evidence, court orders, candidate evaluation, employee relations, tax, compensation and general directory data. Use encrypted transit and storage, rotating managed secrets, scoped service principals and authenticated object access. Never log raw statements, hosted tokens, personal contacts, unredacted documents or processor request bodies. Restrict audit export independently from financial posting privileges.

Require fresh identity verification for sensitive disclosure, bank edits, privileged access, bulk export, filing signatures and release. Session idle limits default to 15 minutes for privileged work. Revocation closes active sessions and invalidates cached grants, queued exports and links. Support staff access needs explicit scoped, time-limited approval, incident reference, visible audit and no payment release. Log both successful and denied access by subject class, purpose and correlation without raw private values.

Retention rules are approved by employer, jurisdiction, record category, service agreement and legal hold. Preserve required records and hold evidence. Archive stale personal data when no longer operational. Purge only after all applicable obligations expire, with review and disposition log. Apply deletion markers on restore. A provider account closure never implies automatic destruction of required filings.

## Import and output

Use UTF-8, explicit headers, RFC 4180 quoting, logical row IDs, locale-independent exact amounts with unit labels and civil dates. Preserve identifiers as text. Detect duplicate headers, width drift, embedded newlines, repeated source IDs, missing references, unsupported currencies and ambiguous day formatting. Limit an interactive import to 10000 logical rows. Larger migrations use separately reconciled manifests. Inspect staging results with accepted, unchanged, rejected, conflicting and newly created records. Commit against the previewed mapping and employer revision only. A changed source requires new preview. Provide spreadsheet-safe text output for user downloads and a separate exact typed exchange for connectors.

## Job contract

| Trigger | Work and recovery |
|---|---|
| After commit and every 15 seconds | claim up to 100 due operations, lease 60 seconds, use conditional generation and refresh if needed. Reclaim started dispatch through lookup |
| Every minute | compare provider deadlines and approved automatic mandates. Skip paused or invalidated versions |
| Every five minutes | reconcile live run processing, transfers and recent provider pages. Cover previous day with deduplication |
| Missing callback or network timeout | lookup after 30 seconds, 2 minutes, 10 minutes and hourly. Alert immediately if cutoff within one hour, otherwise after 15 minutes |
| Ordinary notification failure | retry after 1, 5, 30 and 120 minutes with stable occurrence then show delivery exception |
| Hourly | expand due reminders, benefit windows, expiring invitations, coverage and filing deadlines. Deduplicate by task, threshold and local day |
| Daily at 02:00 employer time | compare roster, plan billing, provider funding, payroll, tax, year balances and books. Rebuild projections and verify raw source counts |
| First business day of period | generate calendar review, missing statement and reconciliation tasks |
| Nightly | retention review, backup integrity and capacity checks. Recovery drill at least monthly |

Notifications show employer, task label, deadline and authenticated deep link only. Provide portal queue independent of email or text delivery. Offer channel preferences for optional reminders. A failed channel cannot alter payroll or count as verified statement delivery.

## Incidents and restoration

Monitor unacknowledged submissions, duplicate reference collisions, stale feeds, expired mandates, calculation divergence, balance mismatches, approaching cutoffs, worker access failures and document backlog. Page incident owner for money ambiguity, privacy breach or missed deadline risk. Pause affected automation. Preserve inbound callback collection, restrict affected disclosures and contact designated provider through trusted support. Assign a named owner to unresolved wages, tax or benefits duties.

Use continuous transaction log capture, daily backups and protected object versions. Restore in isolation with all outbound operations disabled. Compare recovery watermark, refreshed provider statements, committed checks and outstanding leases. Recover externally accepted instructions by original keys. Rebuild balances, source claims and role revocations. Verify audit sequence, active holds and redaction before signoff by two authorized people. Never resend an old payroll merely because the local record predates a crash.

Roll out new connector contracts in shadow reads, compare normalized examples and failure cases, then activate per employer after review. Use additive schema migrations with reversible readers. Rollback pauses new writes, preserves already accepted facts and reinstates the last compatible adapter only after reconciliation. Publish operator runbook for manual escalation, holiday calendar outages, temporary read-only mode and worker document recovery.
