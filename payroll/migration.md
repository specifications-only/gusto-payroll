---
id: payroll.migration
domain: payroll
depends_on: [payroll.calendar, contracts.commands]
produces: [migration manifest, balance reconciliation, cutover and reversal]
---
# Migration and opening balances

A new employer may arrive before first payroll, after several checks, in the middle of a quarter, during a provider change, with late-year adjustments or with one subsidiary already active. The migration engine must answer which prior records contribute to current calculation, which obligations are still open, who remains responsible for each payment or return, and which records must be kept solely for evidence. One account connection is insufficient proof that payroll history is complete.

## Source inventory

Begin with a cutover plan approved by payroll operator and independent reviewer. Record target employer, calendar, predecessor provider, next native pay event, planned final prior-provider event, prior provider processing status, payroll register sources, outstanding remittances, bank evidence, benefit statements and accounting control accounts. Each source has named owner, expected date range, generation date, extraction time, control totals, identity mapping method, format and sensitivity. Persist the original evidence in protected storage and derive a separate validated manifest.

| Source | Identify explicitly | Must reconcile with |
|---|---|---|
| Employee census | prior worker ID, legal employer, service intervals, work and residence jurisdictions, terminated workers with current-year activity | known provider people and employment evidence |
| Paid register | run ID, statement ID, original and adjusted status, check date, period, components and payment method | payroll bank settlement, check register and year totals |
| Tax liability ledger | agency, period, employee and employer bases, recognized amount, adjustments and exemptions | tax returns, deposits and balance notices |
| Deduction and benefit register | plan, purpose, employee and employer contribution, year or plan scope and remittance | benefit and retirement administrator statements |
| Deposit history | external reference, amount, authority, applied periods, actual disposition and responsible party | bank debits, confirmations and agency application |
| Open obligations | approved but unsent, processing, returned, unresolved or manual items | current provider status and named recovery owner |
| General ledger | accounts, dimensions, currency, cutoff balances and existing payroll journals | opening posting plan and duplicate prevention |
| Time and absence | previously paid source IDs, unprocessed shifts, granted and consumed leave, carryovers and pending requests | covered intervals and reviewed opening lot schedule |

Retain both document date and service dates. A pay period beginning in December and paid in January must not be assigned by selecting a year from its period start. Use the reporting dates supplied by the accountable provider. Corrections issued after the cutover can affect older provider history and require an assigned owner.

## Canonical import

A manifest has source system, employer, extraction ID, version, expected complete-through instant, file identity, row count, currency and exact declared totals. A record key has origin, record kind, external object ID, component code and source revision. Keep immutable economic identity separate from file identity so a re-export containing the same payments cannot issue another opening balance.

Each imported row has original text identifier, source field names, canonical field mapping, parsing disposition, value precision, employee reference, document reference, occurrence role and external state. Date cells use explicit format and scope. Parse wages in declared minor or major units. Reject an ambiguous salary or malformed rate before generating any live output. Retain negative values only in explicitly identified reversal or adjustment records. When an older system represents reversal by duplicating a positive record with a void flag, normalize it to the documented effect and retain evidence. Never add historical totals and the detailed records underlying them as two independent movements.

Mapping precedence is exact recorded external alias, explicit operator binding confirmed by identity evidence, then unbound candidate. Names, last digits and shared emails may suggest possible matches to an authorized operator but cannot complete binding. Unresolved candidate remains excluded from released balances and blocks affected native processing. A contractor and employee with the same identity still have separate earning purposes.

### Classification by fact

Each original fact has one active import treatment.

1. Historical settled. Include in the relevant earnings or tax history exactly once. No new payout action.
2. Historical report only. Includes registers already represented by independently approved openings. Link to their control row without contributing another movement.
3. Opening balance. Create one synthetic opening record per verified scope when detailed history is unavailable and the provider supports opening totals. Mark precision of history and date coverage. Do not imply employee-level records exist where they do not.
4. Prior unresolved. Preserve external responsibility and create an observed obligation with no automatic new send. A later authoritative outcome determines its application.
5. Future unconsumed. Make eligible for native preparation only after verifying it has not been transmitted or paid elsewhere.
6. Duplicate or superseded. Retain source reference and proof but exclude from effective sums.

Reject an import where a single money unit participates in both opening total and live claim. Split a partially paid obligation using explicitly recorded coverage amounts. Preserve adjustments as linked differences, including their original effective period and new observation date.

## Reconciliation passes

First reconcile within file format. Verify each row belongs to the declared employer and period, every detailed statement conserves gross to net, all company totals equal stated signed sums and every payment method has a supporting distribution. A malformed document blocks its dependent run. Other independent records may stage but cannot be certified as a full period.

Second reconcile across evidence. For each employee and program compare accepted earnings history, reported taxable bases, employee taxes, employer taxes, year-limited deductions and net received. Use independent subtotals by authority, pay date and source. Compare prior cumulative balances against the effective previous period plus changes. Identify both a total variance and compensating line differences. Do not accept a zero overall difference when two workers are swapped.

Third reconcile cash and duties. For each payroll separate deposited wages, issued but uncleared checks, employer collection, carrier funding and agency deposits. A cleared combined debit may fund several duties. Allocate by provider statement evidence. Keep unmatched differences in migration review until supported. Record agency return responsibility separately from funding. A prepaid deposit may precede liability recognition and must remain evidenced.

Fourth inspect target provider readback. After a supported historical upload, compare returned employee IDs, source identity, signed components, check dates, filing ownership, year bases, cap utilization and future check coverage against the accepted manifest. An asynchronous import is pending until readback matches. Partial import failure marks acknowledged rows complete and retries only failed identities with proof they were not applied. A prior provider that will still file a quarter must retain delegated evidence access through the agreed process.

## Cutover execution

The cutover controller has collecting, mapped, validated, shadow, ready, activated and amendment states. Shadow means calculate a target payroll without granting transfer authority. Compare expected row count, included periods, company and worker costs, deductions and opening year values. Differences classify as known method change, source correction, provider rounding, missing data or unresolved. Every acceptable variation has documented authority, reason and monetary delta.

Freeze a cutover generation with cutover timestamp, source coverage vector, outstanding previous actions and active owner matrix. Independent reviewer signs the exact generation. Switch native schedule eligibility only after required provider readiness and source locks are in place. A new prior-system payment received between signature and cutover invalidates the generation. After native dispatch, rollback means suspending further activity and reconciling both systems, never deleting the import or reauthorizing the predecessor for the same service periods.

### Worked migration

Two employees A and B have a January register. A gross 300000, employee tax 60000 and deductions 10000 yield 230000 net. B gross 200000, tax 30000 and deductions 5000 yield 165000. Total wages 500000, tax 90000, deductions 15000 and net 395000. Employer costs 40000 give total obligations 540000. Prior provider confirms deposits of 395000 net and 130000 tax, and the employer paid 15000 directly to the benefit administrator. The employer bank statement contains 525000 provider debit plus 15000 direct payment. All components reconcile. A file with employee totals exchanged still fails per-employee identity reconciliation.

Suppose B's 165000 deposit returned just before cutover. The prior register remains historical settled wage recognition. B now has one unresolved payment obligation for 165000. If the predecessor handles reissue, native operations remain blocked for that amount. If a documented responsibility transfer occurs, record a native payment-only instruction against the existing liability. A native gross-earnings line would double both wages and tax basis and must fail.

## Corrections after activation

A late amended prior statement includes original occurrence ID and version. Resolve against the exact historical record, identify amount already included, compute the difference by component and compare downstream utilization. If an aggregated opening was used, replace only the attributable share with detailed evidence and reduce the remaining opening by the original share. Review corrected history with the new provider before using revised limits. Keep both historical register views accessible with clear scope limitations. Reissue employee documents only under authorized ownership.
