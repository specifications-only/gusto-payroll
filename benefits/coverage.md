---
id: benefits.coverage
domain: benefits
depends_on: [people.lifecycle]
produces: [benefit enrollment, provider reconciliation, deduction schedules]
---
# Coverage, contributions and deductions

The benefits area supports employer plans administered through a carrier, broker, recordkeeper or external administrator. Store only the data necessary for a selected plan. Separate administration, eligibility, election, confirmed coverage, payroll deduction and premium remittance. A payroll deduction alone is never proof an employee is covered.

## Plan records

Catalog kind includes medical, dental, vision, life or disability, savings or spending arrangement, retirement, workers' compensation service and employer-defined benefit. Fields include provider, plan year, eligible classes, service requirement, enrollment window, coverage tiers, contribution method, eligible earnings basis, employee rate, employer subsidy or match, effective and termination rules, period frequency, treatment code, review owner and required carrier fields. Do not infer tax treatment from plan labels. Confirm provider mapping separately for employee and company amounts.

Benefits administrator proposes a version with plan summary, restricted eligibility source, premium tables, employer and employee split and external service reference. Validate nonnegative rates, complete coverage tiers, effective dates and decision paths. Require independent review of new funding or payroll mappings. Published terms remain immutable. A renewal clones plan terms into a new year and presents old and proposed coverage side by side. A carried election requires explicit provider and policy permission. Never roll annual caps across their reset boundary by accident.

## Enrollment lifecycle

1. Evaluate eligibility on the effective date from employment group, service dates, enrollment event and policy revision. Return eligible, ineligible with explanation or needs review with missing data. Never derive health eligibility from a manager's note.
2. Create an invitation for initial enrollment, annual renewal or authorized life event. Record event date, submission deadline in employer zone, earliest coverage date and proof requirements. Restrict supporting documents to benefits personnel and authorized provider.
3. Worker compares coverage tier, covered people, employee per-check amount, monthly premium, employer contribution, effective date and exclusions supplied by provider. Dependents require verified relationship and coverage period data, segregated from the directory. Validate beneficiary percentage totals exactly where required. Record explicit waiver, signed selection or request for help.
4. Submitted election → reviewed → sent to provider → pending, accepted or correction required. A carrier rejection leaves previous valid coverage intact until confirmed otherwise. Expired window creates administrator review, not an assumed waiver. A midyear change retains prior coverage through the confirmed replacement boundary.
5. Confirm coverage only with verifiable source status, effective date and provider enrollment ID. Reconcile roster daily and on provider notification. Deduction activation follows the reviewed treatment schedule. A carrier correction after payment opens a retrospective adjustment case.

## Contribution arithmetic

Represent each payroll component by collector, beneficiary, employer, payer side, tax treatment code, approved calculation basis and currency. Fixed per-run, annual goal spread over explicit occurrences, percentage of eligible earnings and tiered employer match are separate methods. Reserve goal room on run approval and consume at confirmed posting. Concurrent employers or plans that share a limit require a provider-supplied common scope. Missing external balances block assumptions.

For fixed remaining goal G and n remaining designated deduction occurrences, use equal-weight [allocation](../contracts/records.md) with ties by occurrence sequence. Recalculate only against remaining unpaid, unreserved occurrences after a new effective election. Example 10000 cents over three gives 3334, 3333, 3333. A skipped payment releases room for an explicitly approved reschedule. Adding an off-cycle payroll does not automatically add another deduction.

For synthetic test plan with eligible pay B, employee deferral x and ordered contribution bands [a,b) expressed as millionths of B, width=max(0,min(x,Bb/10⁶)−Ba/10⁶). Sum width × approved match rate and round once at plan boundary. Example B=100000, x=5000, first 3000 matched at 100%, next 2000 at 50%, employer amount 4000. A remaining authorized cap of 2500 limits the actual employer posting to 2500. Preserve raw, adjusted, cap used and reason. Live plans use provider-confirmed formulas and annual limits.

## Shortfalls and reconciliation

If available wages are insufficient, comply with the authorized deduction priority and permitted partial treatment. Record amount requested, approved, collected, employer-paid difference, permitted arrears and amount needing resolution. Do not auto-collect arrears on a future paycheck without explicit authority. Show missing funds separately from plan termination. Preserve an employee-facing explanation and restricted case evidence.

Match provider bill by plan version, member reference, coverage month, tier and side. Compare confirmed premium with sum of posted deductions, employer funding, approved prior adjustments and direct payments. Distinguish timing, missing enrollment, duplicate premium, retroactive term and rounding discrepancies. Do not net unrelated members. Require independent approval of credits and correction payrolls. Track provider payment and confirmed application. A billing dispute must not silently revoke coverage.

Workers' compensation integrations receive only mapped wage and class exposure, with policy dates and provider-confirmed premium basis. Retirement remittance exports distinguish employee withholding, employer contributions, loan repayments, rejected lines and reissued lines. Continuation or termination notifications at employment end are assigned to the designated provider or operator. Display confirmation separately from the employment end date.
