---
id: payroll.adjustments
domain: payroll
depends_on: [payroll.disbursement, payroll.worksheet]
produces: [retroactive replay, correction cases, settlements and counterfactuals]
---
# Corrections, reversals and recovery

A correction case records the discovered discrepancy, who identified it, affected people, originating records, provider incident, tax periods, monetary risk and communications obligations. The original submitted statement, actual cash transfer and filed return remain evidence. A proposed replacement is a counterfactual until accepted. Correcting a calculation does not itself move money or amend a government filing.

## Classification tree

| Question | Branch | Required next action |
|---|---|---|
| Has the run entered dispatch? | no | correct source, invalidate generation and return to ordinary review |
| Can provider prove no external effects? | yes | cancel prior operation, release matching coverage and submit corrected successor |
| Is execution ambiguous? | yes | reserve coverage, request authenticated lookup and open incident. No replacement yet |
| Did a bank reject an otherwise correct wage? | yes | retain wage and tax history, reissue only unpaid principal after destination review |
| Is only the cost dimension wrong? | yes | accounting reclassification and export repair with no additional payroll payment |
| Is worker identity or reporting wrong without money change? | yes | provider-supported record and document amendment, verify no unintended transfer |
| Did earnings, taxable basis, deduction or entitlement change? | yes | build chronological recalculation and component delta before any execution |
| Are multiple questions true? | yes | coordinate independent workstreams with shared case ID and explicit prerequisites |

For every case set service period, original pay date, intended correction date, authoritative reporting date and accounting adjustment date independently. A reversal restoring dollars to a bank account cannot establish the tax treatment. A provider may require separate corrective payroll in a later period. Capture the authorized option, explanation, expected outputs and any deadline.

## Affected history closure

Begin with the smallest correctable source such as a work segment, benefit activation, employer rate or tax election. Identify direct statement consumers. Expand to every later dependent balance sharing worker, employer, tax program, workweek, plan year or other declared scope. Include later periods until a verified reset boundary and independent subsequent state has been reached. Crossing a year can still affect opening carry, loan residuals, benefits and filing tasks.

Build ordered graph nodes for previous recognition, earlier adjustments, cash applications, statutory components, deposits and exported books. Keep a baseline vector identifying exactly what was accepted before starting the case. Recompute the corrected scenario through a provider-approved process in increasing dependency order. At each node show prior effective amount, proposed effective amount, delta and input cause. If an upstream correction is accepted while comparison is in progress, mark the baseline stale and recalculate. Never apply two independent deltas both derived from the same obsolete original state.

For component c at period i define current value Vᵢ,c as original plus accepted deltas through the selected cutoff. Proposed corrected value Uᵢ,c comes from the recalculated chain. Candidate delta Δᵢ,c=Uᵢ,c−Vᵢ,c. For each recognized amount assert V+Δ=U. For a provider reporting a full replacement, derive the delta exactly once. Do not combine full replacement wages with earlier wages in year-to-date totals. When a provider supplies delta-only data, confirm the referenced baseline and material scope.

## Case states

Reported → triaged → evidence incomplete or comparing → reviewed → awaiting authority → executing → reconciling → resolved. A declined proposal retains the original dispute and records why, with path for new evidence. An execution late enough to change applicable provider treatment returns to comparison. A case can split by employer, period or worker but each affected source has one live owning adjustment version. Keep a parent record with child totals to avoid loss of scope.

Approval packet includes pre-change and corrected worker statements, gross-to-net differences, prior confirmed cash, new payment obligation, affected tax and third-party remittances, benefit changes, employee communications, bank source and accounting period. Require independent payroll review. Add tax specialist when reporting history changes, benefits review when premiums or coverage change, and treasury authorization for cash effects. No approver may authorize an unbounded future delta.

### Settlement branches

* Positive unpaid principal becomes a new supplemental obligation. Preserve original source reference, avoid replaying unmodified recurring benefits and require a new confirmed date and distribution.
* Negative worker difference goes to an authorized recovery review. Show amount paid, amount now owed, unresolved ownership and legally approved options. No implied consent to a future withholding or debit. Keep the original payment settled.
* A result changing tax and worker cash by equal and opposite amounts requires separate authority dispositions even when total company cost is unchanged.
* A return of bank funds may be an unpaid wage, an employer funding issue, a failed agency remittance or a worker recovery. Classify by original instruction and external evidence before posting.
* A filing-only change requires provider readback, amendment evidence, revised employee copy where applicable and a check for unaffected deposit balances.
* A posted accounting period uses approved reversal or reclassification entries in an open period. A regulator may require a different effective reporting period. Keep the two linked without forcing dates to match.

## Reconciliation duties

Give every child action a reason, required authority, due time, dependency list, original reference, positive or negative amount where applicable and completion evidence. Release unrelated duties independently. A signed correction may still leave a benefit refund, rejected tax form, undelivered statement or unsettled bank recovery. A case is financially resolved only when every applied delta is allocated to an actual corrected posting or an approved outstanding recovery. Administrative closure requires every needed document and case owner to have disposition.

A worker notification explains affected checks, error description in appropriate language, original and corrected amounts, actual cash status, date of supplemental payment if confirmed and contact for dispute. Do not expose internal assessment, other workers or restricted company notes. A revised statement includes predecessor and correction reason. A failed notification escalates into document delivery without recreating the monetary instruction.

## Worked cases

### Time correction across a premium boundary

Under a synthetic policy with 40-hour threshold, prior accepted hours 38 at 2000 base cents, additional missing 4 hours, premium 50% incremental. Original base 76000. Revised base 84000, incremental premium 2000, total 86000. Difference 10000. Suppose provider reports additional employee tax 1800 and employer cost 700 with no deduction change. Net supplemental 8200 and new employer obligations 10700. Debit wage expense 10000 and employer tax expense 700. Credit employee payable 8200, employee tax payable 1800, employer tax payable 700. A second discovery adding one more eligible hour starts from 42 hours and its incremental premium, never from the original 38.

### Benefit coverage corrected retroactively

A confirmed carrier start turns out to be one period later than the payroll record. An employee deduction of 3000 and employer contribution of 7000 already posted. Compare confirmed carrier credit against affected member and month. If an authoritative recalculation says worker withholding increases by 500 when the prior deduction is removed, worker difference is +2500. Reverse the inappropriate 3000 deduction and reclassify 500 tax, preserving carrier recovery and agency tasks separately. Do not assume the same result for another benefit, election or tax base.

### Prior taxable ceiling changes a later period

Use an artificial ceiling 10000 and rate 10%. Period A eligible amount 8000, B 4000. Initial subject amounts 8000 and 2000, total tax 1000. Correct A down to 6000. Revised subject amounts 6000 and 4000, period deltas −200 and +200. Total annual tax remains 1000, but both underlying statements, period liabilities and affected filings require review. A system comparing only year totals would miss the conflict.

### Correct payment, wrong deposit

A committed wage of 90000 splits 60000 and 30000. The first settles and the second returns because the account is closed. Preserve recognized wage and payroll taxes. Outstanding liability 30000, no new wages. Verify updated destination, reserve only 30000, issue and settle. A late duplicate return of the original occurrence is inert. If the original bank does not confirm a return, the 30000 remains unresolved and a new transfer is not permitted merely because the employee reports nonreceipt.

### Company funding returned after wages settled

Employer draw of 100000 fails after 76000 of worker payments and 24000 of related remittances have been confirmed. Mark employer funding due and reconcile clearing. A verified replacement draw of 100000 returns clearing to zero. It creates no additional wage or tax postings. Any separately confirmed bank fee posts as fee expense. A worker payment that also returns opens a distinct worker obligation, even though the two returns concern the same cycle.
