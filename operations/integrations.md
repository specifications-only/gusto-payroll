---
id: operations.integrations
domain: operations
depends_on: [operations.service, contracts.commands]
produces: [connector ownership, sync cursors, webhook reduction and version rollout]
---
# Integration ownership and reconciliation

Every external system has an explicitly scoped relationship, owner, release and supported operation matrix. Do not implement an ambiguous two-way sync in which the most recent wall clock automatically wins. The same connected account can expose several organizations. Select the authorized legal employer through a verified binding and preserve the source identifier independently from mutable display name.

## Ownership map

| Object | Authoritative source | Local responsibility | Conflict behavior |
|---|---|---|---|
| Employee identity | approved employer and identity provider | effective history, recovery and grants | a directory rename does not rewrite prior forms |
| Compensation terms | employer approval record or designated HR import | implementation and source coverage | conflict requires explicit selection and dependent recalculation |
| Worked intervals | approved time source per worker and date | normalize, review and allocate | two providers may contribute distinct ranges, never overlapping ordinary wages |
| Leave | named plan administrator | ledger, requests and payroll mapping | compare imported balance with detailed events and reviewed opening |
| Benefit coverage | carrier or designated administrator | elections, confirmed dates and deductions | correction creates case without overwriting prior paid check |
| Statutory calculations | current contracted provider and authorized specialist | coverage and arithmetic reconciliation | missing or stale rule blocks live authority |
| Wage payment | confirmed bank or processor operation | allocation, reconciliation and worker status | direct bank evidence and processor status conflict opens suspense |
| Filing | responsible submitting authority and agency response | obligation, evidence and amendment | a transmitted package cannot override a rejection |
| External journal | accounting destination for acceptance, local ledger for source | mapping, readback and adjustment | remote modification requires reviewed reconciliation |
| Billing | commercial subscription provider | plan agreement and service access | billing failure cannot modify a payroll liability |

A connector version records environment, provider tenant, employer mapping, scopes, consent evidence, API revision, capability flags, supported units, status dictionary, precision contract, known webhook versions, pagination method, idempotency window, lookup guarantees, rate limits and contact escalation. Bind a distinct generation to each authorization. Reconnection to the same authorized provider identity can refresh credentials without rewriting historical IDs. Reconnection to a different legal identity requires mapping approval and revalidation. Never switch pending money operations to the new connection as a convenience.

## Bootstrap and incremental reads

Authorize through provider consent with a short-lived request bound to initiating subject and approved employer. Verify returned identity, actual scopes and environment. Reject a test authorization for a production employer. Present read-only versus execution permissions before storing a restricted reference to refresh credentials. Avoid requesting financial write scope when a connector only provides reporting. Review scope changes before upgrading.

Initial pull records start watermark, named object kinds, pagination strategy and known coverage. If the source supports a consistent snapshot use it. Otherwise capture a high-water instant, read pages and apply a bounded overlap afterward. A mutable list may reorder objects while being read. Use stable provider cursor and ID ordering when available. If cursor expires, obtain the last verified checkpoint and restart from a safe overlap or full extract. Never discard staged evidence until replacement reconciles.

For each page validate schema version, verify scope and normalize source rows. Enforce one external object identity per connection generation and persistent lineage across rotations. In one commit apply accepted records, write repair tasks for quarantined rows, persist page control totals and advance checkpoint. A page with an undecodable envelope or unknown employer does not advance. A page with isolated documented row errors can advance only with durable references, a visible incomplete flag and a method to replay each row independently.

Deletion requires explicit tombstone or a verified complete snapshot with an agreed removal policy. A missing item on a partial page does not terminate an employee or cancel a payment. A removed item referenced by history becomes inactive for new use. Unauthorized personal details received through overly broad scope are quarantined or minimized according to approved policy, never surfaced through search.

## Callback processing

Validate signature, connection, environment and acceptable freshness through maintained provider-supported libraries. Persist raw evidence only where authorized, separately protected and with a defined purge window. Retain normalized evidence and correlation even when raw data expires. Accept callback delivery only after a durable inbox record. Transport keys are distinct from normalized economic effect identities.

| Incoming event | Existing state | Action |
|---|---|---|
| exact duplicate event ID | matching normalized body | return receipt and do no new work |
| event ID reused for different body | prior evidence exists | preserve both evidence references and block affected automation |
| new event ID for previously seen payment occurrence | local monetary fact exists | attach transport evidence only |
| older run status | later authoritative status stored | preserve history without state regression |
| older separate return | original settlement exists | apply return once even when run status is complete |
| beneficial confirmation before local operation receipt | stable key and counterpart match | bind to immutable intent, apply once and end uncertainty |
| apparent outcome before its parent | parent unknown | store unresolved evidence, fetch history, block duplicate dispatch |
| unrecognized status or unit | unsupported schema | preserve safe metadata and create mapping issue |
| worker belongs to another employer | invalid binding | isolate event, no worker disclosure, escalate integration incident |

An event may mean “object changed” without containing full state. Record the indication, then fetch the current object. Do not infer a money change by subtracting unordered total snapshots. A changed total that cannot be explained by distinct occurrence IDs requires history lookup. If several provider operations share amount, date and worker, do not match by those fields alone.

## Request budgets and recovery

Partition provider work by employer and criticality. Deadline-sensitive submissions and unknown payment lookups have priority over analytical backfills. Fairly interleave employers with a bounded batch to prevent one large import from starving another employer. Respect provider retry instructions and rate limits. Distinguish invalid credentials, insufficient scope, rejected content, conflict, quota exhaustion, outage and uncertain transmission. Reauthentication cannot prove whether a prior money request executed.

For a read operation retry with bounded delay and jitter within the deadline. For a write use the original stable operation key, confirm status and check retention before retry. Never create a fresh external key merely because an earlier error response was cached. If the provider cannot prove no effect and the key guarantee expired, disable automated execution and expose provider escalation. Store the operator's evidence, scope, precise financial consequence and independent resolution signature.

### End-to-end example

At 14:00 a provider accepts a native submission but the connection drops before local receipt. The worker marks the operation uncertain and preserves all source reservations. At 14:01 a callback identifies the run and key as accepted. The reducer associates it with the existing intent, saves the reference and fetches canonical detail. A delayed original response arrives at 14:02. It cannot create a second submission. At 14:05 the roster read shows one worker's transfer unstarted. Keep that worker's assignment in processing while confirming other reported effects. A return the next day creates a separate application correction. The run-level timestamp is never used to discard it.

## Normalization and upgrades

Pin wire versions and field-level codecs. Record whether a decimal denotes major currency, minor currency, percent points, fraction, hours, seconds or quantity. Preserve exact decimal text before scaling. Distinguish omitted optional field from explicitly cleared value. An additive unknown field can be ignored only under the version's approved compatibility rules. An unknown enumeration affecting money, identity or authority blocks dependent execution.

Test a new provider release against anonymized or approved sandbox samples for preparation, regular calculation, off-cycle creation, correction, cancellation, payment returns, employer contribution and authority failures. Compare typed outputs, open duties, arithmetic and evidence. Run dual read-only normalization where supported. Never submit one real payroll through two adapters for comparison. Approve version change by employer cohort and retain old decoder for delayed events. If rollback is required, stop new dispatch and finish observing previously accepted operations through their original contract.

## Connection dashboard

~~~text
[Connection] Employer / Environment / Provider ID / Version
Authorized scopes     Effective capability       Expiration
Data source     Last complete pull    Gap count   [Repair]
Operations pending    Key guarantees   [View evidence]
[Reauthorize] [Compare mapping] [Pause] [Disconnect]
~~~

Show separate health indicators for inbound history, outbound authority and known operation status. A disconnected connection with outstanding effects retains a recovery owner and lookup instructions. Preview disconnection effects before pausing capabilities. A provider incident panel links to every affected cutoff and named client, filtered by access. A staff member can verify whether a record was processed without seeing raw tokens, identity details or unrelated payrolls.
