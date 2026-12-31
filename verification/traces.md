---
id: verification.traces
domain: verification
depends_on: [screens.specialists, benefits.payments, contracts.formal-invariants]
produces: [reference histories, transactional failure oracle, metamorphic evidence]
---
# Reference histories and race oracles

These are verification-only fixtures. Amounts are integer cents except explicit rates, times are civil or UTC as marked and all tax values are supplied fixture outputs. The cases establish product arithmetic and control flow. Never ship them as jurisdiction rules, names or live data.

## Orchestrator

An isolated harness owns employer and provider test bindings, a controllable UTC clock, account and role fixtures, an append-only observation recorder and a deliberately separate accounting oracle. It accepts one action or external observation at a time. Each step captures input versions, response category, affected records at committed sequence, pending jobs, account deltas and outbound provider effects. Assert the expected state before moving to the next step. A “passed” final state is insufficient if intermediate actors could have issued duplicate payments or read private evidence.

For each successful mutation:

* Reissue the identical request with the same command ID under the same eligible actor. Expect the same acknowledgement and unchanged economic state. Reissue with changed amount or worker, expect a key conflict.
* Replay a stale prior revision with a new command ID. Expect explicit stale conflict unless that command's declared semantics permit generation-independent evidence.
* Observe through both direct authoritative read and eventual projection. Require the projection to reach the committed sequence and agree on every authorized field before timeout.
* Switch to a role lacking the resource. Assert no hidden fields in returned body, search counts, notification previews, download metadata or exported aggregate.

For each rejected mutation, record economic fingerprint before and after. Fingerprint includes ordered source claims, statements, instructions, liabilities, linked provider facts and journal postings. Rejection may append an audit record and explicit diagnostic only. A transaction with tentative holds cannot leave a durable unowned reservation after rollback.

## History A. Payroll with prior-paid tips and benefits

Create employer A with no prior wages, verified identity, confirmed schedules, policy and funding. Worker W has completed 80 regular hours at 2500. An earlier cash tip of 5000 was already received outside payroll. A noncash benefit 1000 and expense reimbursement 5500 are separately evidenced. Provider returns worker taxes 37000, employee deductions 18000, order 2500, employer taxes 15500 and employer benefit 9000. Eligible distribution is 28000 manual check, then 25% of remaining to savings and remainder to checking.

| Stage | Asserted observation |
|---|---|
| Import time | total 288000 seconds, base source 200000 and one prior-paid evidence source, no payout |
| First preparation | one active worker with jobs reconciled, two distinct benefit sides and protected order |
| Calculation | displayed gross 206000, cash wage 200000, reimbursement 5500, worker net 148000 |
| Liability bridge | net + taxes + deduction + order =205500. Total company current obligations 230000 |
| Funding packet | savings 30000, checking 90000, manual check 28000, direct employer benefit 9000 and processor debit 193000 |
| Approval | signer different from preparer, source reservations owned by this exact generation, no posted cash yet |
| Dispatch | one provider request with original key and all signed totals |
| Provider commitment | expense debit 230000, payable credits 230000 and consumed sources. No second payment for cash tip |
| Employer debit | debit clearing 193000, credit bank 193000, individual obligations still awaiting their own evidence |
| Confirmed electronic deposits | debit employee payable 120000, credit clearing 120000. Remaining clearing debit 73000 |
| Confirmed employee and employer taxes, deduction, order | debit respective liabilities 73000 and credit clearing 73000. Clearing balance 0 |
| Manual check and direct benefit paid | employee payable decreases 28000, employer benefit liability decreases 9000 and bank decreases 37000 |
| Close | bank net decrease 230000, no unexplained balance and one worker statement |

Follow-on W's savings payment returns. Record debit bank 30000 and credit employee payable 30000 where bank confirms direct return. If returned to processor clearing, use that account instead. Worker payment summary shows 118000 confirmed received and 30000 open, preserving original net 148000. A duplicate return notification must not reopen 60000. A new verified destination and approved replacement of 30000 clear the liability. Ending bank impact matches original expected total, ignoring any separately evidenced fee.

Branch from calculation with fixed check amount 150000 greater than net. Reject before creating a payment request. Branch with worker deduction changed from 18000 to 17999. Require new material generation and provider result. If all other values remain equal expect net 148001 and percentage savings round according to exact remaining allocation. Never reuse the old debit packet merely because displayed whole dollars appear unchanged.

## History B. Timesheet source races

Worker W has approved time from 08:00 to 16:00 UTC. A regular and an off-cycle run both request the same source. The regular preparer claims the entire interval, the special preparer requests 14:00–16:00. Execute both approval commands in each possible commit order. At most one may reserve overlapping ordinary pay units. When the special command commits first, the regular run must expose the covered two-hour segment and refresh the remaining six hours for review. A silently reduced wage is an error.

Add a distinct incremental premium for 15:00–16:00 under an eligible provider rule. Permit coexistence with straight-time coverage only if the purpose label and amount are additional. An input labeled full premium cannot add another complete base amount on top of the paid hour. Compare provider line breakdown against exact authorized treatment.

At 16:05 W requests a missed 30-minute noncompensable break. Before payroll dispatch, an accepted correction rebuilds normalized work, reduces base seconds from 28800 to 27000 and invalidates time and payroll approvals. After confirmed commitment of the original run, the same accepted correction instead creates a comparison case and no direct edit to prior statement. When original execution is uncertain, accept correction evidence but hold further payment-related resolution until source outcome is known.

### Clock edge set

| Event sequence | Expected normalized result |
|---|---|
| start, start, stop | inconsistent second start retained as exception, no invented interval |
| start, break, stop | work and break close at their own boundaries. Unresolved break treatment is visible |
| same source event ID twice | one recorded physical input |
| duplicate ID with changed time | integrity issue and no silent replacement |
| stop received before start due to transport | preserve both. Rebuild by effective time and verified sequence before approval |
| end exactly at next assignment start | adjacent intervals accepted without overlap |
| local 01:30 at −04 followed by 01:30 at −05 | 3600 elapsed seconds despite identical labels |
| 01:30 at −05 followed by 03:30 at −04 | 3600 elapsed seconds despite a two-hour wall change |
| two jobs sharing one eight-hour shift with 60/40 cost split | exactly 28800 base seconds and two allocations summing to the original wage |

## History C. Asynchronous provider calls

Prepare manifest M1. Start calculation C1. Change a benefit election and prepare M2. Start calculation C2. Deliver C2 complete, C1 complete, C2 duplicate and C1 rejected in every feasible order. Final eligible preview must identify M2 and C2 only. An internally inconsistent historical observation is not an instruction to revoke an unrelated later result. Conflicting observations for C2 require authoritative lookup even if one message says approved.

Then approve and dispatch completed generation. Drop the network after provider acceptance and before local acknowledgement. Restart job executor. Deliver a provider event before the first lookup. Process lookup response and duplicate callback. Assert one dispatch, one source consumption and one accepted run. Run the same scenario without a callback and require recovery from reference lookup. If reference lookup remains inconclusive at key expiry, assert no new key, no source release and visible deadline escalation.

Exercise partial status for A, B and C. Provider confirms A, definitively rejects B with no effect and cannot resolve C. A's statement and payment status proceed. B becomes available for a reviewed replacement. C remains locked. Deliver a later confirmation for C and a rejection duplicate for B. No component of A or C belongs in the replacement. A second local issue while B's new instruction is pending must block.

## History D. Annual basis correction

Two artificial periods have eligible wages 8000 and 4000 under a synthetic annual threshold 10000 and rate 10%. Initial taxable amounts 8000 and 2000. Correct first-period eligible wages to 6000. Expected revised bases 6000 and 4000, tax amounts 600 and 400, signed differences −200 and +200. Annual sum remains 1000. The prior-year report as originally issued stays unchanged. Current corrected mode shows different period totals and a common amendment case.

Test a second correction to first-period wages of 7000. Baseline must be the previously accepted corrected 6000, not original 8000. Remaining second-period base becomes 3000, tax 300. Signed differences versus the accepted prior correction are now +100 and −100. Replay both corrections from the original and compare results to storing the latest corrected state. Reject any statement chain that references an obsolete baseline.

## History E. Leave entitlement and plan boundary

Worker has a 36000-second carry lot expiring at the plan boundary and 72000 seconds current-year balance. Request 28800 for a day before expiration and 28800 for a later day after expiration. The first reservation consumes 28800 carry capacity. At the boundary the unused 7200 expires, not the already reserved portion for the earlier day. The later request uses 28800 current. Remaining usable balance 43200. Cancellation of the later request restores current capacity 72000. Cancellation of a previously consumed and paid earlier request does not revive expired carry without a reviewed disposition.

In a concurrent branch submit two 54000-second requests against 72000 seconds on separate dates with no additional accrual. One approval can reserve 54000 leaving 18000. The other must fail the projected balance guard and offer a revised request. If the approved policy allows a 36000-second negative floor and the earlier dated ledger remains valid, both can be approved with explicit negative projection. Do not conflate configured permission with a retrospective variance.

## History F. Employer and worker access

A firm has two employers, A with payroll preparation and B with aggregate cost read. Open details for A, switch to B and replay the prior detail reference. No employee identity from A may appear in B's response, search or cached report. Select a report for A, queue export and revoke the firm grant before the job starts. No downloadable file is produced. Repeat after file creation but before retrieval. The link must fail even if possession of the handle remains valid.

A separate staff account is the payroll approver and an employee. Modify that person's extraordinary compensation. Reject sole approval from their own account and any alias representing the same identity. Accept a distinct eligible reviewer according to the published control. Test expiry at exactly the delegated interval end. At that instant permission is gone. A queued instruction must independently recheck authority.

An employee leaves the company and loses corporate authentication. Independent verification through a personal account restores only released personal statements and permitted employment records. The employee cannot open former team schedules, direct reports, unpublished employee reviews or company tax payments. A work email reused by a new hire must not link old payroll history.

## History G. Ledger, reporting and presentation

A payroll journal has one debit split across three cost lines and one net payable paid through two transfers. A naive join gives six rows. Assert register totals equal base statement once, total distributed equals net and all department subtotals reconcile. A filter for an unauthorized department must not expose its amount through an available total. A report with missing time coverage shows an incomplete labor rate, not zero cost.

Simulate acceptance of one accounting entry and an attachment failure. Reissue only attachment operation. Simulate remote account rename, preserving stable ID, and verify mapping remains valid after readback. Deactivate the account before a new run and require mapping review. Backdated correction for a certified period leaves original certificate readable and creates an open-period adjustment or explicit reopening plan.

## Differential properties

1. Splitting an interval at any internal instant without changing rate, workweek or calculation boundary preserves exact gross. A split at an effective change applies the appropriate new source only after the boundary.
2. Reordering rows cannot change aggregate amounts. Remainder winners depend on immutable IDs or declared occurrence ordering, never visible row order.
3. Replacing each amount by its exact inverse in a full reversal cancels every ledger dimension, not merely total debit and credit. No new provider transfer occurs from an accounting-only reversal.
4. Processing distinct provider facts through webhook-first and feed-first histories converges to identical monetary and source-claim projections after authoritative catch-up. Arrival audit remains distinct.
5. A display currency transformation, date format or accessibility preference never changes the signed payroll payload. Locale changes may change input parsing only after explicit field confirmation.
6. Suppressing an employee contact cannot alter the payroll calculation. Marking a bounced message delivered cannot change document availability or agency acceptance.

## Mutation checklist

Disable one guard at a time in a test-only model. Remove source exclusion, ignore one employer scope, lower an expiry comparison from strict to inclusive, pay already-received tips, accept an obsolete provider generation, release on timeout, forget prior cap usage, reverse one corrected employee twice and duplicate one export row. Each mutation must fail at least one named assertion with an identifiable prefix. Reject a test harness that passes by never creating an actual run, omitting positive payouts, suppressing all privileged reads or treating every provider result as failure.

## History H. Multi-worker external replacement

An employer imports an external run with two employees. R earned 120000 and S earned 80000. The processor records a combined net payment of 153000 after withholding and deductions of 47000. R's allocated net is 92000, S's is 61000. The external source provides one statement version per worker and a control document summarizing the same two amounts. The import classifies control totals as corroborating evidence only. Effective gross is 200000, never 400000.

Later the external system supplies a new revision of R's statement with gross 121000 and net 92800, leaving S unchanged. Compare original and corrected information, record gross difference 1000 and net difference 800. The remaining 200 belongs to a separately explained component. The old provider reports that it already paid the 800 as an external correction. Record that occurrence and match funding proof. The local payroll never sends the 800. The replacement hides neither the original receipt nor the source of the supplemental payment.

Now replay the original export in a newly named file. Canonical identities already exist. The pipeline records duplicate evidence and does not reactivate R's earlier values. A different file with changed content but the old version is an integrity exception. Prevent the native calculation from silently consuming a contradictory opening balance. A reviewer must obtain the provider's actual effective chronology.

## History I. Payroll group transfer across short months

Employee T moves from a semimonthly group to a monthly group effective February 16 in a leap year. The previous group covers February 1 through 15. Its final boundary is February 16 at local midnight. The new group normally begins on the first day of the month. Create an authorized bridge covering February 16 through 29 and the next regular monthly period beginning March 1. The bridge is fourteen civil days, subject to its own confirmed salary treatment. No day belongs to both groups. Repeat in a nonleap year with thirteen bridge days.

Under a verification-only salary policy using calendar day fractions of a February amount 290000, the leap-year first portion is 150000 and second is 140000. The annual salary source does not justify applying the full 290000 to each group. Change the transfer date to February 15 after the first group is committed. The new approved plan cannot directly remove the fifteenth from the earlier payroll. It requires a correction case covering both groups. Preserve the earlier paid evidence while reviewing the net change.

Set a provider processing cutoff at exactly 17:00 in the employer zone. At 16:59:59.999 the local time guard may pass when all upstream safety conditions are satisfied. At 17:00 it fails even on a device displaying rounded minutes. A prior authorization signed at 16:55 does not permit a 17:01 execution. A delayed event timestamp claiming to precede the cutoff cannot replace authoritative execution evidence.

## History J. Payment split, rounding and recipient controls

Worker V has 10001 cents net. Allocate fixed 1000 to destination A. Remaining 9001 is divided 50% to B and residual to C. With B preceding C by stable allocation ID, B receives 4501 and C receives 4500. Reorder visible rows. Expected allocations remain exactly the same. Round-trip the same account order through local display, exported statement and provider readback. The sum must be 10001 at all three boundaries.

A proposed bank replacement for C arrives while B's transfer has already settled. Do not rebuild B or reallocate its 4501. If C was already transmitted, lookup its status before offering a replacement. If C is definitively unstarted and the payment provider permits independent replacement, preserve the authorized residual 4500 in a new instruction with fresh review. A duplicate bank reference linked to B's already settled account does not establish that C received money.

Use an all-zero percentage vector and no residual recipient on a positive net. Reject the plan and produce a visible correction. Use a valid residual account and a one-cent check split across several configured percentages. Verify exactly one nonzero allocation and retain explanations for all zero shares. A zero net should generate a statement when otherwise required but no zero-valued outgoing transfer.

## History K. Invalidation under provider change

Start an active mandate authorizing a fixed group and maximum debit 500000. A provider release changes the meaning of one deduction field from currency units to percent of eligible pay. Version V1 supplied amount text 10.00 as a monetary value. Version V2 supplies 10.00 as percentage points. Against an eligible wage 200000 cents these mean 1000 and 20000 cents respectively. A numeric conversion alone cannot distinguish them. Require the adapter version and unit discriminator. When absent block the calculation and surface the affected field.

First run V2 in read-only comparison. Verify changes propagate to tax basis where authorized, net, deduction liability and recipient remittance. The processor debit might coincidentally remain unchanged because payment destination shifted between worker and collector. Equal aggregate cost is insufficient proof of identical authority. A signed V1 snapshot cannot authorize V2 execution. Confirm the new calculation and independent approval before release.

Test a delayed V1 webhook arriving after a V2 release. The event decoder must retain its original semantics and match its original operation. Reject conversion by the current default parser. Historical evidence stays interpretable after an adapter rollback.

## History L. Filing and correction race

A filing packet F1 reaches external submission with verified signature. Before agency acknowledgement, a wage correction generates a different authoritative liability and an amendment candidate F2. Preserve F1 as submitted. Do not have a scheduler issue F2 as another original filing. Query agency and provider state, identify accepted or rejected scope and choose the approved correction route. If F1 is rejected before agency acceptance, follow the provider's supported corrected-original path. If F1 is accepted, link F2 to its predecessor and preserve both acknowledgement records.

An employee-facing annual document already released under F1 is not automatically removed from history. Show whether the updated value is under review, released or awaiting authority. A failed replacement notification leaves the revised document available through the verified portal. A successful document download must not mark the agency amendment accepted.

## Evidence package per scenario

Attach the ordered command and observation identities, clocks, source generation vector, actor permissions at decision time, expected and observed component sums, status of external operations, projection watermark, redaction checks and final accounting comparison. When a discrepancy appears, retain the shortest failing prefix and the prior accepted invariant values. Do not retain personally identifying test-provider content in broadly accessible logs. The release reviewer should be able to reproduce a difference from the permitted trace without access to other employers.
