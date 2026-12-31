# Payroll and people operations

A Gusto-inspired product for small and growing employers, workers, contractors and accounting firms. Hire a person, collect approved terms and time, explain their pay, authorize funding, reconcile each obligation and keep later corrections traceable. The worker can inspect the result without seeing the company's payroll register.

## Operating assumptions

US employer payroll is the primary scope. One firm can serve many separately authorized employers. International contractors and employment through an employer-of-record require capable providers. The application orchestrates verified services. It does not itself originate bank transfers, issue legal opinions, adjudicate classification or supply hard-coded tax tables. Dollar examples are synthetic verification fixtures.

A principal experience starts in the employer calendar. Investigate a changed salary, missing shift, coverage adjustment or bank change directly from a row. Compare the proposed run with the prior one, sign the precise version and follow actual employee payments, remittances and filings independently. Employees and contractors have separate task and document views. For a correction preserve the original payment, calculate the delta and track every new outcome.

## Global constraints

* One authorized employer per economic record. Sharing a person, firm or provider never merges payroll scope.
* Every payable source has explicit coverage, one ordinary consumption and linked corrections. Use exact units and effective-dated terms.
* Money authority is tied to exact inputs, signers and current provider capabilities. A changed payroll invalidates prior authorization.
* Keep preparation, calculation, dispatch, provider commitment, employee settlement and agency acceptance separate. A timeout never establishes failure.
* Every posting balances. Every critical exception has an owner and recovery route. No salary, bank, health or tax detail is exposed merely by participating in another HR workflow.

## First design exercise

Start with the [payroll review](screens/payroll.md). The administrator has 18 workers, two changes since yesterday and a funding deadline approaching. A corrected shift adds two hours. A receipt for 187.65 includes personal and company-paid portions. The manager approved 120.00 of the employee-funded business expense and 25.00 was already reimbursed. Show why only 95.00 is available, how reserving 75.00 in this run leaves 20.00 and why a simultaneous off-cycle request for 30.00 fails. Use the [expense trace](programs/expenses.md) to let the reviewer inspect the difference without leaving the run.

Design five alternatives for this same decision. Try a change list sorted by urgency, a roster with expandable rows, a side-by-side prior-run comparison, a guided exception queue and a funding summary with drill-down. After the reviewer approves, change a worker's payment destination. Each design must explain why the previous approval no longer applies, what changed, who can verify it and how to return to the current review. On a narrow screen, verify the employer and pay date remain visible throughout.

## Implementation map

Read [product and implementation evidence](comparative.md) and [deployment decisions](QUERIES.md). The graph defines prerequisite contracts for design and development. Independent branches can proceed in parallel. Research archives are excluded from the build context.

| Domain specification | Delivers |
|---|---|
| [contracts.records](contracts/records.md) | identity and temporal model, exact units, aggregate ownership |
| [contracts.boundaries](contracts/boundaries.md) | headless commands, connector obligations, replay and recovery |
| [organization.access](organization/access.md) | employer activation, delegated access, setup control |
| [organization.firm](organization/firm.md) | client engagement controls, approval delegation, portfolio calendar |
| [organization.identity](organization/identity.md) | worker account recovery, contact changes, protected disclosures |
| [people.lifecycle](people/lifecycle.md) | recruiting, employment, onboarding, exit and rehire |
| [attendance.time](attendance/time.md) | punch normalization, scheduling, overtime inputs, approved timecards |
| [benefits.coverage](benefits/coverage.md) | benefit enrollment, provider reconciliation, deduction schedules |
| [people.development](people/development.md) | organization directory, feedback, reviews, learning and documents |
| [attendance.leave](attendance/leave.md) | leave entitlements, requests, calendars, payroll treatment |
| [screens.workspace](screens/workspace.md) | navigation, setup, hiring and HR work surfaces |
| [payroll.calendar](payroll/calendar.md) | pay groups, scheduling, cutover and eligible roster |
| [payroll.calculation](payroll/calculation.md) | gross to net graph, reconciliation formulas, deduction gates |
| [payroll.runs](payroll/runs.md) | payroll workflow, recurring execution, amendments and cancellation |
| [payroll.worksheet](payroll/worksheet.md) | cell validation, earnings provenance, differential recalculation |
| [payroll.disbursement](payroll/disbursement.md) | destination controls, funding, payment returns and check register |
| [payroll.mandates](payroll/mandates.md) | recurring payroll mandate, cutoff escalation, approval eligibility |
| [payroll.adjustments](payroll/adjustments.md) | retroactive replay, correction cases, settlements and counterfactuals |
| [payroll.contractors](payroll/contractors.md) | contractor onboarding, invoices, payouts and reporting |
| [benefits.payments](benefits/payments.md) | benefit bill allocation, collection exceptions, service-date comparison |
| [finance.tax](finance/tax.md) | tax lifecycle, deposits, filing reconciliation and year-end |
| [screens.worker](screens/worker.md) | time, leave, benefits, pay and contractor self service |
| [finance.books](finance/books.md) | payroll journals, accounting exports, reports and close |
| [finance.analytics](finance/analytics.md) | report semantics, dimensional filters, period comparisons and disclosure control |
| [operations.service](operations/service.md) | connector lifecycle, schedules, privacy and incident recovery |
| [programs.expenses](programs/expenses.md) | expense claims, receipt matching, reimbursement allocation, employee resolution |
| [programs.partner-employment](programs/partner-employment.md) | partner employment cases, country capability discovery, payroll input handoff, partner billing controls |
| [programs.retirement](programs/retirement.md) | retirement elections, contribution reconciliation, period adjustments, provider exceptions |
| [contracts.commands](contracts/commands.md) | typed business action catalog, actor guards, write boundaries, repair states |
| [contracts.formal-invariants](contracts/formal-invariants.md) | safety predicates, progress and replay obligations |
| [screens.payroll](screens/payroll.md) | payroll, tax, accounting and incident screens |
| [operations.integrations](operations/integrations.md) | connector ownership, sync cursors, webhook reduction and version rollout |
| [payroll.migration](payroll/migration.md) | migration manifest, balance reconciliation, cutover and reversal |
| [screens.specialists](screens/specialists.md) | exception workbench, approval packet, firm portfolio, specialist recovery surfaces |
| [verification.traces](verification/traces.md) | reference histories, transactional failure oracle, metamorphic evidence |
| [operations.readiness](operations/readiness.md) | capability certification, pilot sequence, incident responsibility and restore drill |
| [verification.acceptance](verification/acceptance.md) | independent oracles, failure cases, release checklist |

## Dependency graph

```mermaid
flowchart TD
  N0["contracts.records"]
  N1["contracts.boundaries"]
  N2["organization.access"]
  N3["organization.firm"]
  N4["organization.identity"]
  N5["people.lifecycle"]
  N6["attendance.time"]
  N7["benefits.coverage"]
  N8["people.development"]
  N9["attendance.leave"]
  N10["screens.workspace"]
  N11["payroll.calendar"]
  N12["payroll.calculation"]
  N13["payroll.runs"]
  N14["payroll.worksheet"]
  N15["payroll.disbursement"]
  N16["payroll.mandates"]
  N17["payroll.adjustments"]
  N18["payroll.contractors"]
  N19["benefits.payments"]
  N20["finance.tax"]
  N21["screens.worker"]
  N22["finance.books"]
  N23["finance.analytics"]
  N24["operations.service"]
  N25["programs.expenses"]
  N26["programs.partner-employment"]
  N27["programs.retirement"]
  N28["contracts.commands"]
  N29["contracts.formal-invariants"]
  N30["screens.payroll"]
  N31["operations.integrations"]
  N32["payroll.migration"]
  N33["screens.specialists"]
  N34["verification.traces"]
  N35["operations.readiness"]
  N36["verification.acceptance"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
  N2 --> N4
  N2 --> N5
  N5 --> N6
  N5 --> N7
  N5 --> N8
  N6 --> N9
  N2 --> N10
  N8 --> N10
  N9 --> N11
  N7 --> N11
  N11 --> N12
  N12 --> N13
  N12 --> N14
  N13 --> N15
  N13 --> N16
  N3 --> N16
  N15 --> N17
  N14 --> N17
  N15 --> N18
  N7 --> N19
  N17 --> N19
  N18 --> N20
  N10 --> N21
  N18 --> N21
  N20 --> N22
  N22 --> N23
  N3 --> N23
  N22 --> N24
  N8 --> N24
  N15 --> N25
  N22 --> N25
  N18 --> N26
  N5 --> N26
  N22 --> N26
  N19 --> N27
  N15 --> N27
  N22 --> N27
  N24 --> N28
  N24 --> N29
  N21 --> N30
  N24 --> N30
  N24 --> N31
  N28 --> N31
  N11 --> N32
  N28 --> N32
  N30 --> N33
  N32 --> N33
  N16 --> N33
  N17 --> N33
  N4 --> N33
  N23 --> N33
  N31 --> N33
  N33 --> N34
  N19 --> N34
  N29 --> N34
  N34 --> N35
  N35 --> N36
  N29 --> N36
  N30 --> N36
  N25 --> N36
  N27 --> N36
  N26 --> N36
```

## Completion

Require [headless and human acceptance](verification/acceptance.md), provider test evidence and an isolated recovery drill. When implementation exposes an ambiguity, update the owning domain and its verification example together.
