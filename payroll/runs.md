---
id: payroll.runs
domain: payroll
depends_on: [payroll.calculation]
produces: [payroll workflow, recurring execution, amendments and cancellation]
---
# Run lifecycle

One payroll is a versioned decision containing several employee outcomes. Keep processing state independent from payment, tax and document completion. Never infer that every worker was paid from a run-level success.

## Create and prepare

Scheduled occurrence creates one regular draft with the expected roster, provider identity and preparation checklist. Manual launch opens the existing draft if present. Request preparation from the payroll provider. Compare external employees and earning types against local expected subjects. Show missing, inactive, transferred, held and externally changed employees with resolution. Record version conflict if another operator edits the provider object outside the workspace.

The worksheet groups workers by pay group and filters by issue, assignment, compensation change or exception. Fields are typed by earnings basis. Editing a total does not rewrite approved time. A time error opens source correction and returns via fresh import. Every copied recurring earning carries origin, effective dates and occurrence key. Missing timesheet is unknown, not zero. Mark explicit zero only with allowed reason and independent review.

Before calculation reconcile all source coverage, tax registrations, destination readiness, employer bank mandate, external holds, provider deadline, unavailable dependencies and unresolved corrections that can alter opening balances. Preserve all errors by worker, amount and affected date. Distinguish warnings from hard failures by reviewed policy. No operator can downgrade a provider blocker.

## State reducer

| State | Command or observation | Result |
|---|---|---|
| draft | prepare current roster | preparing, immutable generation reference and external lookup |
| preparing | roster accepted | editable with required fields or blocked with remediation |
| editable | validate and calculate | calculating with exact input snapshot |
| calculating | complete successful generation | reviewable after gross-to-net, roster and liability reconciliation |
| calculating | rejection or stale response | blocked or superseded generation, preserve later edits |
| reviewable | submit for signoff | pending approval with frozen totals and funding preview |
| pending approval | reviewer returns with reason | editable successor, prior decisions invalidated |
| pending approval | final eligible signature | approved, reserve funds, balances and source input claims atomically |
| approved | release before cutoff after fresh checks | dispatching, persist immutable operation key |
| dispatching | confirmed processing or uncertain transmission | processing or uncertain, source locks retained |
| processing or uncertain | authoritative outcome | accepted, rejected without effect, partial or investigation |
| accepted | provider commits wage records | committed, realize source claims and produce obligations |
| committed | payments, filings and statements proceed | operational tracker per child, retain committed register |
| committed | all release and accounting checks met | reconciled register, later returns remain linked exceptions |

An asynchronous calculator response belongs to one provider generation and local material version. An old success arriving after edit is archived without changing the active preview. Poll immediately on callback, otherwise after 2, 5, 15 and 30 seconds, then every minute for 15 minutes. Show a manual status lookup and incident route. Timing out never grants readiness. A user can leave and reopen the run safely.

A blocked run has an owner and typed reason. Fix source data and prepare again if input versions changed. Retry an unchanged lookup when transport is temporary. Recalculate after rule, amount, date or provider generation changes. A missed cutoff opens explicit alternatives by worker and method, with expected dates, extra costs and provider approval requirements. Never shift pay dates without visible reauthorization.

### Reviewer packet

Show roster count, expected and missing timecards, new or departing workers, wage and hours changes, first deductions, affected jurisdictions, negative or zero checks, manual disbursements, tax liabilities, fees, debit dates, funding accounts and compared prior-period totals. Freeze both current values and prior comparison references. For each worker expose the gross-to-net bridge and previous run variances. Suppress percentage when prior amount is zero. A default anomaly trigger is a net change greater than 25% of prior absolute net or any destination change within seven days, configurable and explicitly advisory unless a stricter policy requires approval. Exclude sensitive case content from general manager views.

Approval policy specifies preparer exclusion, required payroll reviewer, optional funding signer and exception reviewer. Record quorum per stage and reject conflicting signatures. A revoked signer or changed authorization before dispatch reopens review. Submission authorizes exactly the displayed provider, pay date, roster, input manifest, totals, fee bounds, debit schedule and destinations. After dispatch a change requires recovery rather than mutation.

### Cancellation and partial outcomes

Before dispatch withdraw locally and release unconsumed reservations. During or after dispatch, request cancellation only when provider capability and deadline allow. Show cancellation pending. An acknowledgement of the request cannot release a reservation. On confirmed no effect return source claims to available, cancel dependent unexecuted drafts, preserve evidence and issue a new version if resubmitting. If any wages or taxes committed, process that scope through a correction instead. A successful submission racing cancellation prevails for actual economic facts.

A partial result attaches status per immutable occurrence. Preserve successful people, obligations and statements. Isolate rejected subjects with evidence of no payment. Uncertain subjects remain locked. A replacement run cites only confirmed missing amounts and cannot include a consumed source. If the provider does not support partial acceptance but reports inconsistent detail, freeze all related automation and start reconciliation. No blanket retry.

## Supported run kinds

| Kind | Source and special guard |
|---|---|
| Regular | scheduled occurrence with unique input coverage and recurring elections |
| Off-cycle bonus | authorized one-time earning and explicit provider treatment for deductions, period and reporting |
| Missed pay | current uncovered source or signed positive delta, original period retained |
| Final | separation case, leave disposition, final payment timing and delivery verified |
| Check recorded outside | proof of prior disbursement, no duplicate cash instruction, outstanding reporting tasks |
| Historical | import reconciliation only, never create new transfers |
| Correction | references affected statements, explicit delta and provider amendment chain |

For gross-up requests capture target employee cash increase, treatment assumptions and provider quote expiry. Require a provider solve with itemized employer cost. Reject a returned target variance unless reviewer explicitly approves an alternative target in a new version. No optimistic approximation.

## Automatic recurring payroll

An owner and independent reviewer may authorize a bounded recurring mandate where supported. Specify eligible fixed-salary group, period range, maximum employer debit, allowed compensation list, per-worker variance threshold, cutoff buffer and cancellation route. Notify before draft, at preview and before last cancellation opportunity. Evaluate every guard at generation and immediately before dispatch. Changed roster, pay terms, leave, variable hours, one-time earnings, garnishment, plan event, bank details, failed registration, unexpected deductions, provider exception, missing approver, expiring quote or limit breach stops automation and routes to staffed review. Never renew a mandate implicitly. A pause affects future dispatch only and surfaces operations already started.

## Corrections

Open a case with original run, statements, source evidence, category and period. Recompute affected chain in chronological order through every consumed cap and subsequent year-to-date amount using provider-authorized correction logic. Show original, corrected and signed delta per component. Route for independent approval. A positive worker difference creates supplemental liability. A negative difference creates a recovery review subject to authorized treatment, never a silent deduction or bank pull. A reporting-only correction can have zero cash change. Track payment, journal, amendment, employee notice and replacement statement separately, closing only when every required outcome is evidenced.
