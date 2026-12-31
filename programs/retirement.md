---
id: programs.retirement
domain: programs
depends_on: [benefits.payments, payroll.disbursement, finance.books]
produces: [retirement elections, contribution reconciliation, period adjustments, provider exceptions]
---

# Retirement elections and provider reconciliation

The connected retirement program carries employee instructions into eligible payroll and reconciles the result with the recordkeeper. It extends [benefit election and contribution rules](../benefits/coverage.md). Plan documents and the accepted provider contract supply the authoritative definitions, eligibility, legal limits, correction methods and timing. A fixed example cannot establish the correct treatment of a real plan or participant.

## Authority and record model

Identify the legal employer, benefit program, provider account, plan reference, plan-year identity, source type, member binding and covered employment separately. A worker can have multiple covered jobs or prior employment history. A provider might aggregate a limit across a scope broader than one payroll. Never invent that scope from a matching name or email. Bind it only from approved evidence. The plan mapping specifies who may alter each field and which direction a change can travel.

| Record | Content |
|---|---|
| Plan release | version, authority, effective interval, eligible compensation categories, contribution source codes, permitted elections, calculation rules and required approvals |
| Participant binding | immutable external participant ID, legal employer, employment scope, eligibility dates, plan release and confirmation status |
| Election instruction | identity, participant, source code, effective date, requested value with unit, received and confirmed times, origin, provider outcome and supersession |
| Accumulator | named scope and period, authoritative prior amount, local effective postings, external adjustments, active reservations and freshness |
| Payroll component | run version, covered earnings, gross basis, requested and accepted participant amount, company amount, reduction reason, treatment code and provider calculation |
| Remittance row | exact obligation, source class, recordkeeper account, participant, pay date, amount, currency, external line ID, delivery and allocation status |
| Variance | two compared inputs, basis of disagreement, owner, blocked operations, due review, evidence and resolution |

An employee election can select a fixed amount or a rate only where supported. A company contribution can be independent of the employee deduction, limited by it or contingent on participation. A loan repayment has a different obligation identity from both. Keep each payroll component separately coded even if the recordkeeper accepts one combined transfer. The interface must never sum contributions and loan payments into a single figure labeled “employee savings.”

## Enrollment and effective dating

Start with an approved plan release and an eligibility or onboarding confirmation. A worker can review current choices, effective timing, where to make changes and which confirmation is still missing. When the provider owns elections, link to the provider's approved experience and read back the accepted revision. A local note or copied confirmation image can support investigation but cannot create a live deduction without the required authority. When an employer can initiate a change on behalf of a worker, preserve the supporting request, actor and required independent review.

State progression is draft, awaiting authorization, transmitted, provider pending, confirmed for future effect, currently effective, superseded, rejected or withdrawn. A confirmed instruction may be future-effective. Select by actual applicable plan event and payroll cutoff, not by last received time. Preserve both when the provider uses a service date for one component and payday for another. A late correction updating a finalized interval generates a review linked to affected checks. Do not overwrite the historical election used on a statement.

Two channels may observe the same change. Compare provider instruction identity, version and participant before creating a successor. A repeated observation with no change updates observed freshness only. Distinct instructions with overlapping effective intervals in a single-choice source require a provider precedence decision. An explicit zero is an election to contribute zero under its authority. Unknown or missing cannot be substituted for zero or the last positive value unless the provider explicitly establishes continuity.

### Pay calendar trace

Assume a synthetic plan using check date, with a provider-confirmed change effective 15 April and a separate submission cutoff. A 12 April check uses the old confirmed election. A 19 April check prepared on 11 April can use the future instruction if confirmed and eligible for that occurrence. If the 19 April run was already approved when the new instruction arrived, compare its exact governing snapshot. A material change invalidates an editable preview. If provider commitment already occurred, initiate review for an accepted correction path. Publishing a new election cannot quietly alter the existing check.

## Component calculation

Use the [payroll calculation graph](../payroll/calculation.md). Resolve the eligibility of each earning line against the effective release. Show the original earning amount, covered fraction or inclusion, excluded amount and rule source. Compute each source's eligible compensation base from the covered amounts only. A category excluded from an employer match need not be excluded from the worker's elective contribution. Never infer tax treatment or matching eligibility from the display label.

For a local comparison where authorized, evaluate the confirmed source formula as exact rationals and round once at the documented component boundary. A percentage applied to earnings uses millionths of one under the shared value system. Validate that the input represents a percentage rather than a money amount. Require explicit handling for ranges, maximums, original provider precision and any unsupported values. An uncovered edge in a tier schedule is a configuration error unless the plan defines a zero rate there. A cutoff point belongs to one incremental band for purposes of its width. Reconcile inclusive provider thresholds by comparing cumulative contributions at and around every breakpoint.

For an independently limited source, let L be the authorized period ceiling, Y the effective confirmed prior amount under the same scope and H all unconsumed reservations from other runs. Remaining room is max(0,L−Y−H). Record a conflict when Y+H already exceeds L. Compare proposed contribution to the room and any separate payroll-based restriction. A provider might prescribe another adjustment or ordering. Display that authoritative decision and the local comparison separately. Do not perform an unreviewed reduction to clear a negative net pay or a missing provider balance.

If several sources share a ceiling, a vector of independent per-source minima is insufficient. Resolve the approved priority, proportional split or provider allocation over the vector as a whole. Reserve the joint result under the shared scope. Retain a row per contributing source and the remaining unused room. Under no circumstances can two simultaneous runs each reserve the entire last available allowance. A withdrawn run releases only its own proven unconsumed reservation.

### Test plan with shared room

An imaginary employer has two employee contribution sources X and Y in the same test scope. Verified remaining room before current reservations is 9,000 cents. Another confirmed in-progress run holds 1,000. Source X requests 5,000 and Y requests 4,500. With an approved X-first comparison and no other limit, X gets 5,000 and Y 3,000. An alternative proportional comparison for the same 8,000 room yields exact numerators 40,000,000 and 36,000,000 over total weight 9,500. Floors are 4,210 and 3,789 with one cent remaining. X has the larger fraction, so final amounts are 4,211 and 3,789. These alternatives are mutually exclusive policy fixtures. The employee-facing explanation must identify which decision applied.

If the separate 1,000 hold is released after the current calculation, the previously authorized 8,000 does not expand on its own. Recalculate to use additional room. If the payroll provider reports a prior amount higher than the local verified opening balance, show the difference and block any affected unsubmitted posting until the authority is reconciled. Do not subtract a prior-year amount from a new year solely because a payment settled late. The governing period follows the approved provider definition.

## Matching and periodic adjustments

A match comparison uses the approved formula and basis. For a test plan using 100% of the first 3% and 50% of the next 2% of eligible earnings, eligible basis 200,000 cents and participant contribution 9,000 yield company amount 6,000 + 1,500 = 7,500. At participant contributions 5,999, 6,000, 6,001 and 10,000 evaluate each boundary with the declared rounding. Under a nearest-even final rounding the 6,001 case gives 6,000.5 and rounds to 6,000. An adapter that rounds each intermediate percentage before multiplying may produce another value. Flag unexpected differences instead of normalizing them away.

The provider may calculate periodic true-ups or supply a year-end adjustment. Bind the authorized reconciliation period, included earnings and contribution sources, prior match postings, exclusions and provider version. A positive correction to the employer amount is an additional employer obligation. A negative comparison is not an automatic debit to a participant. Open the prescribed correction route. Record if a provisional estimate is unavailable rather than assuming that no adjustment will arise.

A synthetic two-check example illustrates the difference between period and aggregate matching. Both checks have eligible pay 100,000 cents. The employee contributes 10,000 on the first and zero on the second. The test formula above produces company matches 4,000 and zero per check. On an aggregate basis, eligible pay 200,000 with employee contribution 10,000 could produce 8,000 under the same band widths. A confirmed period reconciliation using that basis would identify a difference of 4,000. A plan with no such reconciliation must not create that obligation. Preserve the explicit source of authority for either outcome.

## Loan repayment stream

Track each provider-authorized repayment with loan reference, installment ID, amount, due occurrence, frequency, status and termination instruction. Several loans may have the same amount and pay date. Their identity is not interchangeable. A payroll calendar shift or an additional check does not create an extra installment unless the provider specifies it. A final installment smaller than the ordinary amount requires explicit remaining-balance confirmation.

A missing installment, a corrected provider schedule, a returned payment and a suspended employment each produce separate questions. Do not accelerate all remaining payments or switch contribution sources automatically. A previously withheld installment remains a remittance obligation even if the next schedule is paused. A participant can see the authorized per-check amount and recordkeeper link where permitted. A manager cannot view the loan balance through the ordinary team dashboard.

## Remittance

After confirmed payroll posting, create one obligation per relevant component. Decide from the connection contract whether the payroll processor, employer or benefits partner initiates the remittance. A mirrored record for a provider-managed transfer cannot start a second bank instruction. Keep delivery of participant detail and settlement of money as distinct operations. A correct cash total cannot reconcile a file that allocated an amount to the wrong member.

Use rows keyed by provider account, plan, pay date, participant, contribution class, payroll source and unique line. Include corrections as separately referenced entries. Validate recordkeeper membership, source code, required fields, payable date, currency and total against approved obligations. Preserve the exact generation of the file or request. A transport acknowledgment is different from participant-level posting. If only a batch acknowledgment is available, show batch received and member posting unconfirmed until sufficient evidence exists.

| Event | Accounting or delivery result | Forbidden interpretation |
|---|---|---|
| Company accepts payroll | approved payroll evidence | all participant accounts funded |
| Processor confirms employee withholding | record worker liability under the payroll rules | employee elected amount equals settled amount |
| Contribution file delivered | track accepted and rejected rows | successful movement of money |
| Bank draw confirmed | reconcile cash and clearing | every participant row allocated correctly |
| Participant row accepted | close data exception for the exact row | unresolved cash discrepancy disappeared |
| Participant row rejected | keep underlying liability and correct its data | generate another employee deduction |
| Transfer returned | reopen original settlement obligation | create a new earnings source |
| Recordkeeper adjustment | post reviewed correction with original references | overwrite the original register |

Reconcile scheduled liability, received detail, bank settlement and participant acknowledgment by component and currency. Keep unapplied cash and unpaid accepted data visible. A rerun of failed rows preserves successful line identities. Where the provider requires a full replacement batch, identify exactly which prior rows it supersedes and obtain a current status before sending. An unacknowledged partial replacement cannot be sent as a new independent batch.

### Cross-worker error

Worker A has a confirmed 5,000 contribution, worker B has 3,000 and employer additions are 4,000 and 2,000 respectively. The expected total transfer is 14,000. The bank confirms 14,000. The provider accepts a file showing employee amounts 3,000 and 5,000 in the wrong order, with company amounts correctly assigned. The total difference is zero. The row differences are −2,000 and +2,000. Open two linked allocation exceptions. An operator must obtain the provider's corrected member-level evidence without triggering a second bank debit or repeating either payroll withholding. Preserve the first file for investigation.

## Screens

```
My retirement   Current | Future | History
Plan effective  15 Apr      Recordkeeper confirmed
Employee source    Election    Last withheld   Posted
X                  5.00%       50.00           Pending
Company match      Plan rule   40.00           Pending
Change at provider    View confirmation    Ask for help
```

The employee can switch between check-level amounts and period totals, with a visible note about coverage and data age. Open one amount to see eligible pay, applied instruction, adjustment and responsible party. If the provider controls changes, link to it and show when the local system last refreshed. If a member cannot be matched, do not expose another participant's information. Provide an identified support route. A pending instruction should not obscure the current effective one.

```
Retirement setup        Plan year      Version 6
Eligibility     Sources    Tiers    Loan mapping   Validate
Source   Basis       Start   End    Rate     Authority
Match    Eligible    0%      3%     100%     Provider
Match    Eligible    3%      5%     50%      Provider
Compare previous   Check breakpoints   Review activation
```

An administrator can inspect imported plan definitions, mapping, dates and provider provenance. A tier gap, inconsistent threshold unit, unsupported code or duplicate participant opens a mapping exception. Display the exact component at the lower limit, limit and upper neighbor. A test preview must be marked synthetic. Publishing a mapping revision shows affected future runs, unsubmitted previews and historical checks requiring investigation.

```
Contributions    Check 19 Apr     Transfer 41
Expected 140.00    Detail 140.00    Cash 140.00
Participant   Source   Expected   Reported   Variance
A             X        50.00      30.00      -20.00
B             X        30.00      50.00      +20.00
Review two exceptions   Inspect prior file   Correct details
```

Offer totals, worker-level comparison and a timeline of data versus funding. A cash match with member differences remains an exception. Restrict downloads and reveal only the required source identifiers. A corrected row opens its original and replacement observations. A returned transfer offers reconciliation against the original settlement. An empty period distinguishes no eligible workers from a pending file. A disconnected recordkeeper shows stale data, next check and a named owner.

## Verification and operational checks

Test fixed and percentage instructions with the same displayed digits, an explicit zero, missing election, provider-only unknown value, final installment, shared ceiling collision and order-independent repeated receipt. Compare an independent exact-rational worksheet against each synthetic breakpoint. Require at least one fixture where rounding at the wrong boundary changes the final result. For the two-worker example assert that total-only reconciliation fails to satisfy the acceptance predicate.

Prove that each posted line has a single active remittance identity or explicit remediating successor. Each active employer obligation remains represented in exactly one confirmed or open settlement partition. An effective election cannot change a previously finalized amount in place. A future instruction cannot authorize an earlier deduction without an approved retroactive correction. Under eventual provider evidence and a fair worker, each queued row reaches accepted, rejected or an assigned exception. A constantly unavailable provider can prevent settlement but cannot silently erase the outstanding liability.
