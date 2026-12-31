# Implementation and publication decisions

Collect explicit operating answers before activating a real employer. Unconfigured live capabilities remain disabled. Never paste private values or worker records into this document.

| Question | Required decision |
|---|---|
| What implementation and verification target? | Client platforms, application languages, server and job runtime, framework, accessibility target, supported locales, browser and mobile versions, optional proof assistant and model-checking bounds |
| Where does it run? | Hosting provider and region, tenant isolation, public origin and domains, transactional database tier, object vault, queue, cache, audit archive, expected employer and worker volumes, peak payroll load and monthly cost cap |
| Who signs in and signs payroll? | Identity issuer, account recovery provider, login and verification policy, owner and independent approver, role grants, firm delegation, service principals and signing authority |
| Which legal employers are enabled? | Legal names and restricted identifiers in provider vault, locations, jurisdictions, currencies, time zones, tax and filing responsibility, specialist contacts, approved labor and benefit rule versions |
| Which payroll and payment providers? | Contracted API versions, test and production environments, capability scope, payout and funding rails, account references, cutoff source, holiday calendars, event verification, lookup and idempotency windows |
| Which rules and elections are approved? | Pay frequencies, period anchors, salary proration, leave accrual and expiry, overtime source, benefit classifications, cap periods, garnishment review, recurring mandate limits and escalation contacts |
| What data enters the system? | Cutover date, historical register, year-to-date opening evidence, prior deposits and filings, roster, timekeeping, leave, recruiting, benefits, accounting mappings and import owners |
| What data may leave? | Approved agency, carrier, bank, screening, e-signature, directory, analytics and mail integrations, storage geography, consent, retention, disposal and incident response |
| What constitutes successful delivery? | Local runnable build or deployed URL, release owner, provider testing credentials, representative payroll register, independent validation, read-only live smoke checks, rollback evidence and recovery time and loss targets |

Provision secret references below /payroll/{environment}/{workspace}/{connection}/ through the deployment's secret manager. Host bindings include DATABASE_URL, OBJECT_STORE_IDENTITY, QUEUE_IDENTITY, AUDIT_IDENTITY, SESSION_SECRET, KEY_SERVICE_REFERENCE, IDENTITY_CLIENT_ID and IDENTITY_CLIENT_SECRET. Provider connections may require CLIENT_ID, CLIENT_SECRET, REFRESH_TOKEN_REFERENCE, API_KEY, WEBHOOK_SECRET and SIGNING_CERTIFICATE_REFERENCE. Assign each only to authorized workloads. Document rotation and emergency revocation.

Register verified origin plus /identity/callback for sign-in, /connect/{provider}/callback for provider consent and /events/{provider}/{connection} for callbacks. Map employer from server-side verified connection. Confirm contact routes for operational escalation, worker document support and each external controller. Use dedicated test credentials and test identities in isolated acceptance only. No mock sources, placeholder amounts, seeded identities or simulated payment success in live releases.
