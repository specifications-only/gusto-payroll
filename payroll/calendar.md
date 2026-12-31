---
id: payroll.calendar
domain: payroll
depends_on: [attendance.leave, benefits.coverage]
produces: [pay groups, scheduling, cutover and eligible roster]
---
# Pay groups and migration

A pay group specifies employer, eligible assignments, frequency, period anchor, period zone, normal pay-date convention, preferred delivery method, bank calendar, funding terms, active interval and approval route. Keep pay-period end, workweek end, contractual payday, adjusted payday, processing deadline, debit date and expected receipt dates distinct. Display provider deadlines in employer and viewer zones with original offset.

## Period generation

* Weekly and biweekly periods start on a declared civil day and advance by 7 or 14 calendar days in the period zone. Duration is not defined by multiplying days by 86400.
* Semimonthly uses day 1 and a configured second start day from 2 through 28. A 16th anchor generates [first,16th) and [16th,next first). Monthly uses one day anchor clamped to the last valid day in each month. Always calculate from the original anchor.
* Define a pay date by a declared ordinal, month-end or day offset from period end. A date adjustment rule is reviewed explicitly, such as preceding or following valid business day supplied by the provider. If adjusting would violate an authoritative calendar requirement, create a blocker. Never silently choose a later employee receipt date.
* Resolve provider-specific cutoff by method, funding terms, employer eligibility and holiday calendar. For a provider rule of k complete processing days before payday, walk backward over eligible days and take the configured local cutoff. A timestamp exactly at the cutoff misses it. Authoritative deadline overrides local estimates. Stale or missing calendars disable unattended submission.

Preview 18 months and compare old and new groups for overlaps, gaps, changed contribution periods and year crossings. Detect an extra periodic paycheck. Require explicit annual salary allocation choice and specialist review of withholding or benefit implications. Effective pay-group transfers split at a reviewed service boundary. A bridging period is explicit, no accidental missing or duplicate dates. Freeze published occurrence ID across adjusted dates. Create one regular run per employer and group occurrence, including empty roster review. Manual exceptions use distinct source IDs.

A run roster includes employment active within the earning interval or with an authorized payable adjustment. Include inactive employees with outstanding approved pay by explicit reason. Each person has one regular statement per run and combined earnings across jobs. A provider requiring separate employment IDs gets separately reconciled statements. Show omitted subjects and disposition with owner. If someone started or ended mid-period require an authorized proration method. No inference from active flag at payment date alone.

## Migration

Migration starts with explicit cutover instant and last paid period per prior system. Freeze the prior source scope, collect original run IDs, check dates, people, wage and taxable bases, employee and employer taxes by jurisdiction, benefit and retirement totals, net disbursements, filing history, outstanding obligations and cleared deposits. Classify as historical fact, opening balance, pending external obligation or future native run. One economic occurrence enters one class. A historical import can never trigger a fresh wage transfer.

| Gate | Checks | Repair |
|---|---|---|
| Source mapping | unique worker IDs, employers, tax agencies, calendar and codes | resolve collisions and rejected rows |
| Monetary conservation | gross to net, tax components, employer costs, employee totals against registers | identify absent checks, voids or rounding basis |
| Coverage | each previous interval, reported adjustment and prior payment represented once | reconcile provider statement and bank evidence |
| Jurisdiction | confirmed prior deposits, filing or unfiled ownership, quarter and year bases | assign outstanding liabilities to responsible operator |
| Provider acceptance | acknowledged import and readback of opening totals | isolate failed records, retry only confirmed failures |
| Release | compare shadow calculation with authorized prior register for agreed sample | document material differences and obtain independent signoff |

A file contract includes manifest ID, employer, schema version, declared unit scale, record type, provider, source row ID, worker mapping, check date, period dates, component ID, jurisdiction, signed amount and status. Preserve source correction links. Reject rows overlapping a live payment unless linked as a verified duplicate. A reimport with identical content is inert. A changed source row generates a migration correction proposal with affected balances and provider readback. Never overwrite prior accepted evidence.

After cutover, maintain separate opening and in-period ledgers. Year-to-date measures include accepted history once plus current recognized facts and linked adjustments using authoritative reporting dates. When a prior employer or prior provider remains responsible for a filing, record its evidence and scope, not an implied submission by this application.
