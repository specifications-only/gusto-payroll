---
id: benefits.payments
domain: benefits
depends_on: [benefits.coverage, payroll.adjustments]
produces: [benefit bill allocation, collection exceptions, service-date comparison]
---
# Benefit premium operations and reconciliation

Each confirmed enrollment contributes obligations to the coverage calendar. Each payroll contributes deductions and employer funding to a separate cash schedule. Carrier invoices and remittance reports use a third schedule. A single monthly premium can span several paychecks or appear as an adjustment on a later invoice. Avoid matching only by employee and nearest check date.

## Canonical coverage segment

Record member relationship ID, employment, plan version, carrier reference, coverage tier, effective start and exclusive end, reason, payer allocation, evidence and observation date. A change in dependent coverage, employer subsidy, plan version or provider rate splits an interval. Coverage for a dependent with restricted personal details uses a pseudonymous reference in financial views. A payee label or employee number cannot substitute for the carrier's member mapping.

Build coverage intervals from accepted carrier records. A local pending election produces an expected scenario only. If the carrier later rejects it, preserve expected and actual histories for review, cancel only unstarted future deductions and open cases for already collected amounts. A retroactive carrier confirmation records when the coverage was effective and when the employer learned of it. These dates may differ.

### Premium schedule

A charge identifies plan, covered interval, premium class, tier, billed member or household, payer and invoice line. An eligible cost-sharing rule may assign a fixed employee amount, employer cap, percentage or approved tier table. Provider authority controls proration for partial months. Never divide every premium by generic days or paychecks without a reviewed basis.

If a provider-approved local policy authorizes calendar-day proration, compute eligible dates as overlap of coverage interval and billing month in the plan zone. For monthly cents M and covered days c of d, expected monthly total = round(Mc/d). Split the result by approved payer weights and preserve rounding evidence. If policy instead charges full month based on a snapshot date, use the covered status at that date. Do not mix these methods in a single verification.

If employer pays fixed subsidy S capped at premium P, company share is min(P,S) and employee residual P−company. For an authorized percentage split, allocate P using stable payer IDs and the common cent method. If multiple premium components carry different tax treatment, calculate each from its own approved treatment and reconcile sum to carrier invoice. A negative adjustment references the original premium or explicitly assigned carrier credit. Never treat a negative rate as a future recurring enrollment.

## Mapping coverage to payroll

An employee collection schedule references confirmed coverage cost, responsible employment, covered months, designated pay occurrences, chosen installment method and source balance. Deduction occurrences are explicit. A third payroll in a month does not automatically attract another deduction. A missed payroll creates a shortfall case. Keep outstanding employee share distinct from employer funding and carrier receivable.

For a fixed obligation, projection considers recognized collections and active reservations. Amount left to schedule = approved eligible share minus posted collection minus uncertain or approved reservations. If a payroll is canceled with proven no effect, release the reservation before recalculating future shares. If payment processing is uncertain, never treat the deduction as free to collect again. When additional coverage arrives, create a correction or catch-up proposal with separate authority and limits.

Zero-pay periods, leave of absence and unpaid service gaps require explicit approved handling. Choices can include direct employee billing, employer advance, provider-authorized deferral or a change in coverage terms. Each choice needs evidence and effective date. A reduction in net wages alone does not authorize terminating coverage. An employer advance creates a separately tracked balance rather than an unrestricted future deduction.

## Carrier invoice matching

Import issuer, invoice number, service month, issue date, payment due date, currency, plan ID, payer ID, coverage identifiers, premium amounts and credits. Preserve original page references. Reject duplicate source lines and detect reassigned identifiers through effective mapping history. Match exact plan, member or household identity, coverage segment and payer role. If multiple valid enrollments exist, require explicit allocation. Do not assume a similar name identifies a dependent.

| Condition | Disposition |
|---|---|
| Confirmed coverage and exact amount | mark matched, permit authorized funding review |
| Covered locally, missing bill | retain accrual, ask provider whether delayed or missing |
| Bill for confirmed termination | freeze affected incremental payment and request credit or explanation |
| Pending new hire on carrier record | request authoritative effective date, preserve employee communication task |
| Retroactive rate change | compare earlier months and affected payrolls, request independent adjustment |
| Same member twice in one invoice | compare plan components and actual duplicate evidence before suppression |
| Credit with no attributable member | hold as unapplied carrier credit, do not reduce a worker's deduction arbitrarily |
| Employer billed in error | identify responsible policy group and escalate, no cross-employer netting |
| Same invoice imported through mailbox and API | one canonical bill with evidence aliases, no duplicate payable |

For each covered period calculate expected carrier total E, actual billed total I, matched approved employee deductions D, direct employee payments X, employer obligation B and unapplied credit C. Display coverage variance I−E, planned employee shortfall employee share−D−X and provider outstanding by billed less approved credits, applied deposits and confirmed payments. Do not combine these into a single misleading “balance.” An employer can have paid the carrier in full while collection from the employee remains unresolved.

## Remittance

Before releasing a carrier payment verify beneficiary, payment party, covered invoice set, applied credits, source authority and exact remaining amount. An employee payroll deduction does not prove carrier payment. A processor debit that includes premium funds is a funding fact until the carrier applies it. For a carrier direct debit record scheduled collection and reconcile against bank feed to prevent an accidental duplicate manual transfer. Partial acceptance preserves rejected allocations and credited portion independently.

A returned remittance reopens carrier liability. It does not recreate a payroll deduction. A carrier refund can reimburse the employer, require an employee correction or both. Store approved direction before allocating. Use the original plan, coverage period and payee evidence for reversals.

## Worked examples

A monthly premium is 51001 cents. Employer covers a fixed 30000 and employee share is 21001. Two designated payroll installments collect 10501 and 10500. The first payroll collects only 8000 under approved shortfall treatment. The next payroll remains scheduled for 10500 unless a reviewed revised schedule authorizes another amount. Expected employee shortfall 2501 remains visible. The employer may pay the entire 51001 to avoid a carrier balance while the 2501 remains an employer-side exception. Never report that shortfall as an additional carrier invoice.

A retroactive dependent removal produces a verified carrier credit 9000, originally funded 3000 by employee and 6000 by employer. Preserve the 9000 external credit. Open a 3000 worker correction proposal and a 6000 employer cost adjustment. If tax treatment changes the payroll provider must calculate the actual net difference. Do not promise cash of 3000 merely from the premium credit.

A carrier invoice includes the same 25000 line twice, one with an adjustment code and one without. Do not deduplicate by amount alone. Resolve each unique occurrence and signed direction against the member's covered intervals. A duplicate verified as an error remains disputed until corrected invoice or credit, not silently dropped from statement reconciliation.

## Workbench

~~~text
[Coverage calendar] Plan / Service month / Carrier / Worker group
Eligible | Elected | Confirmed | Scheduled | Collected | Billed
Worker    Expected    Actual     Difference    Resolution owner
[Coverage timeline] [Compare invoice] [Open payroll correction]
~~~

At monthly aggregate show expected, verified, pending and missing as different series. Selecting a worker opens a restricted calendar of eligibility, coverage and pay dates. A payroll specialist can inspect approved financial amount without dependent identity. A benefits specialist sees carrier evidence with access-limited compensation data.

~~~text
[Carrier payment] Invoice / Applied credits / Scheduled draw
Matched rows     Unmatched rows     Pending provider proof
[Assign credit] [Request corrected bill] [Record application]
[Worker recovery] Shortfall / Authorized plan / Outcome
~~~

A payment already scheduled through a carrier connector cannot be proposed again. Reconciliation shows prior provider evidence and bank movement. Missing carrier confirmation remains visible even after the payment leaves the employer's bank. A user can cancel unstarted local proposals without falsely changing the carrier collection state.
