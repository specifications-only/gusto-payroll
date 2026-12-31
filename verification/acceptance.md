---
id: verification.acceptance
domain: verification
depends_on: [operations.readiness, contracts.formal-invariants, screens.payroll, programs.expenses, programs.retirement, programs.partner-employment]
produces: [independent oracles, failure cases, release checklist]
---
# Verification

Run a headless deterministic state machine with explicit actor, instant and source observations. Use an independent replay oracle recording time intervals, earning sources and signed money deltas. Build the reference calculation from rational arithmetic and explicit fixtures. Never wrap the production reducer and call that an independent test. Require approved provider test environments for connector compatibility and no financial test doubles, fictional workers, sample tax tables or simulated success paths in live deployments.

The [reference histories](traces.md) define exact intermediate observations. The [release evidence register](../operations/readiness.md) defines per-employer and per-provider activation.

## Required cases

| Scenario | Expected observations |
|---|---|
| Terms change effective Wednesday, recorded Friday | A Thursday as-known query returns previous terms. A Saturday query returns amended Wednesday terms. Finalized payroll remains intact |
| Duplicate email, two employers | No automatic person merge, no cross-entity file, search or total disclosure |
| Offer acceptance races revocation | Exactly one effective result, no duplicate onboarding |
| Split shift across daylight transition | 01:30 at −05 through 03:30 at −04 produces 3600 seconds. An ambiguous offset is a blocking correction |
| Premium across pay periods | Prior 39 countable hours, next two at 2000 and synthetic 40-hour threshold produce 5000 new cents, no duplication of prior base |
| Three 20-minute segments at 1999 per hour | 1999 combined at the declared rounding boundary |
| Leave accrual | Three 100-second inputs at 1/30 yield 3,3,4. An approved reservation prevents a second claim against the same lot |
| Salary denominator | 10000001 cents across 26 equal scheduled occurrences gives 11×384616 and 15×384615 |
| Plan contribution | 5% deferral of 100000, test match tiers 100% up to 3% then 50% through 5%, produces 4000 before cap |
| Statement bridge | W=200000,P=5000,F=1000,R=5500,T=37000,D=18000,G=2500 gives gross 206000, net 148000. With H=15500,B=9000 total obligations 230000 |
| Funding | Net 148000 split 28000 check, 30000 savings, 90000 checking. Exclude check and 9000 direct employer benefit from processor debit → 193000 |
| Bank return | After clearing 120000 electronic net, return 30000 from savings. Only 30000 becomes eligible for reviewed reissue. Repeat notification changes nothing |
| Filing | Liability 19500, deposit 19000 and accepted filing leave 500 outstanding. Acceptance alone never clears deposit |
| Repeated historical import | Same IDs and content change no totals, create zero payments. Changed source opens impact review |
| Automatic mandate | Revoke address-dependent rule or update bank one second before dispatch. No send, visible blocked reviewer task |
| Partial provider failure | Three workers with one confirmed, one rejected and one unknown. Only rejected worker may enter a replacement without further proof |
| Accounting export | First two entries accepted, one fails mapping. Repair and retry only the failed entry, keep primary IDs |
| Private review | Former manager loses report access, former worker retains only released own documents. Expired export grants return no bytes |

## Generated and differential checks

Generate calendars over leap years, month-end, holiday collisions and workweeks straddling tax years. Verify complete coverage without gaps except reviewed exclusions. Test zero wages, all noncash, ceiling exhaustion exactly at threshold, fractional rate ties, currencies with different scales and multiple cap consumers. Against a synthetic bracket table with [0,10000) at 5% and excess 10%, input 12000 gives 700. This tests arithmetic only. Require independently maintained current payroll-provider fixtures for live rule validation, with release, year, jurisdiction and authority recorded.

Enumerate all permutations of two racing commands and up to three external observations including late settlement, cancellation, return, newer generation and duplicate. Inject interruption before intent, after provider call, after local commit and during notification. Require source exclusivity and matching balances after authoritative catch-up. Run invariant checks after each prefix. Check operation recovery with changed permissions, lost callback and provider outages. Fail if an expected edge is unreachable, fixtures are silently skipped, no positive and negative cases run for a guard or a deliberately disabled key guard survives mutation tests.

## Delivery signoff

A representative acceptance run hires a new worker, approves time and leave, enrolls a benefit, previews payroll, releases through a provider test environment, reconciles bank and books, corrects a prior interval and issues revised statement. A separate contractor flow includes verified external pay. Exercise provider failure and recovery, rejected filing, former-worker access and backup restoration with dispatch disabled.

Human checks use keyboard-only input, screen reader, narrow device, inaccessible work email recovery, alias-safe search, comparison of employee and employer statement totals, sensitive data masking, printed check exception and expired quote. Production smoke checks are read-only unless separately authorized for an actual employer and actual payment. Record release evidence, environment, provider version, test counts, signoff roles and remaining exceptions.

## Program release cases

Run the [expense coverage trace](../programs/expenses.md), [retirement reconciliation](../programs/retirement.md) and [partner employment handoff](../programs/partner-employment.md) under separate worker, manager, administrator and finance accounts. Confirm effective source coverage across a mid-period transition. Each provider's authority ends at its contracted scope. A successful transport cannot substitute for worker-level confirmation. Disabled programs must prevent submission, retain prior evidence under policy and explain the missing capability.
