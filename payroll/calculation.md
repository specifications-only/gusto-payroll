---
id: payroll.calculation
domain: payroll
depends_on: [payroll.calendar]
produces: [gross to net graph, reconciliation formulas, deduction gates]
---
# Payroll calculation and reconciliation

Each run has a content-addressed manifest of exact versions. Capture employer, provider version, jurisdiction and rule releases, check date, period, workweek context, roster, employment and pay terms, time, leave, piece units, tips already paid, commission and bonus inputs, payable expenses, election schedules, orders, tax profile references, funding, prior balances and correction lineage. Never embed private raw identity documents in a calculation snapshot. References must identify the correct protected version.

Keep three views side by side. Entered includes reviewed input. Expected is an independent arithmetic and coverage check with declared assumptions. Authoritative is the current accepted provider result. Display variance by worker and component. A locally estimated run cannot be submitted as an actual payroll.

## Earnings

| Component | Amount and evidence |
|---|---|
| Hourly work | approved seconds × hourly cents / 3600 by assignment and applicable rate interval |
| Premium | approved premium seconds × provider basis × additional multiplier / 3600 if straight time already paid. Otherwise use full multiplier exactly once |
| Salary | provider-approved periodic allocation and effective service fraction. Split by dated changes and avoid averaging across incompatible annual schedules |
| Piece work | approved rational units × unit cents, retain work-time coverage for rule review |
| Commission | signed earning reference, basis, period recognized, provider treatment and prior payment flag |
| Bonus | exact approved amount, reason, earned interval and provider withholding treatment |
| Reported external tips or cash paid | approved source reference and prior receipt evidence. Include required reporting basis without paying cash twice |
| Noncash fringe | valued amount, effective date, type and taxability supplied by provider, zero direct cash here |
| Expense reimbursement | approved reimbursement identity, receipts, classification and prior-payment check. Include in the wage basis only when directed by provider |

Group like-valued exact hourly segments at the declared calculation boundary before rounding. For a synthetic hourly job at 1999 cents per hour with three 20-minute segments, round the combined amount to 1999. Three rounded 666 amounts instead lose one cent. If the contracted provider uses a different documented rounding boundary, reproduce that boundary for comparison and show the reason.

Salary allocation must state whether the authoritative source uses an annual denominator, fixed periodic amount or exact remaining-goal schedule. Under the test-only equal schedule, 10000001 annual cents over 26 periods gives 11 payments of 384616 and 15 of 384615. Compute actual quotient and residual before posting. For partial periods freeze ordinary eligible denominator and eligible service numerator, both from the approved method. Never prorate a salaried role automatically from punches. An unpaid leave reduction and a service reduction cannot consume the same fraction twice.

## Tax and deduction graph

A provider-approved dependency graph links earning categories, eligible deduction bases, taxable bases by authority, worker withholding, employer contributions or taxes, protected earnings, court-ordered amounts and voluntary deductions. Each node records basis inputs and exclusions, formula or external reference, amount, rounding boundary, cap and year-to-date basis. Validate acyclicity before local evaluation. For externally solved coupled rules treat the authoritative combined result as one node with inspectable components. Do not repeatedly guess gross-up amounts.

Employer and worker tax treatment can differ by program. A pretax election may reduce one basis but leave another unchanged. Store an explicit inclusion matrix by tax type and jurisdiction. For verification only, expected base for authority j = sum of included earning components − sum of eligible reductions + directed adjustments. Compare to provider base after declared floors and prior taxable wage limits. A mismatch or missing applicable authority blocks approval until provider resolution. Never infer local rules from a postal code alone.

For each court or agency order hold restricted document, case reference, issuing authority, effective dates, priority, remaining authorized amount, payee, remittance due date and provider-computed allowable amount. Simultaneous orders require explicit allocation and priority evidence. A payroll administrator cannot manually raise a protected amount. Cap exhaustion, expired instructions, overlapping orders or insufficient disposable earnings create review tasks. Distinguish agency remittance from a payroll deduction and preserve rejection or return evidence. A manager sees no case details.

## Statement identity

Use integer cents and mutually exclusive source classes. Let W be cash wages earned and still payable, P prior-paid reportable earnings, F noncash earnings, R additional payable nonwage reimbursements, T worker taxes withheld, D employee deductions excluding withholding and orders, G garnishments, H employer taxes and B employer-funded benefits. Payable taxable reimbursements are reclassified into W exactly once when required. Record P and F separately even if reporting rules combine them.

~~~text
statement gross for this presentation = W + P + F
net due = W + R − T − D − G
equivalently net due = gross − P − F + R − T − D − G
worker obligations = net due + T + D + G
new cash-related obligations = W + R + H + B
~~~

Identify any additional authorized component explicitly and amend the identity before use. Compare sum of net distributions to net due, tax and deduction remittances to liabilities and provider cash draw to actual provider-funded obligations. Exclude manual checks and prior-paid amounts from the provider debit. Employer contributions paid directly to a carrier remain obligations outside the processor draw. Fees are separate. A negative net is a blocker with corrective routes, never an instruction to debit an employee. A zero net may retain reportable amounts and tax liabilities and still needs a statement.

### Shortfall, limits and variance

For a positive cap C, prior recognized eligible amount y and unconsumed approved reservations r, new permitted amount ≤ max(0,C−y−r). Scope cap by authority, person, employer group, plan, year and treatment as directed. A retroactive change may require a refund or catch-up correction. Never free cap room merely because a draft expired while a submission remains uncertain.

Calculate required and discretionary deductions using provider rules. If an amount is reduced, persist requested, collected, deferred with authority, forgiven or unresolved amount. Verify requested equals these exclusive buckets. An out-of-order adjustment requires provider confirmation. The interface must explain each variance in permitted terms. A negative input is permitted only on a typed correction with original reference.

Synthetic example W=200000, P=5000, F=1000, R=5500, T=37000, D=18000, G=2500, H=15500, B=9000. Display gross 206000, net 148000, new cash-related obligations 230000. If net includes a 28000 manual check and employer benefit 9000 is paid directly, the remaining authorized processor draw would be 193000 assuming it pays all other components and no fees. This is a reconciliation fixture. No statutory rates are asserted.
