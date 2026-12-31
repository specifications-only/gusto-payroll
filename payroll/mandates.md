---
id: payroll.mandates
domain: payroll
depends_on: [payroll.runs, organization.firm]
produces: [recurring payroll mandate, cutoff escalation, approval eligibility]
---
# Recurring payroll and authorization

Automatic processing exists to reduce repetitive preparation for predictable payrolls. It cannot authorize a different employer, a materially changed payment, an expired profile or an unknown provider action. Model recurring intent as an independently signed, bounded permission. Record separately the instructions that scheduled a draft, authorized a financial effect and reported a provider outcome.

## Mandate

Required fields include employer, precise pay group and schedule version, permitted active worker set, compensation profile version per worker, immutable destination plan revision per worker, authorized funding source and mandate, eligible earnings and benefits, start occurrence, last occurrence or end instant, per-worker and aggregate monetary bounds, permitted employer debit including fees, review lead time, cancellation contact, fallback owner and signers. Require independently verified signer and eligible provider support. An unlimited or indefinite mandate is invalid.

A mandate may require manual final submission despite authorized automatic preparation. Display permission level as preparation only, preparation and calculation, or preparation through conditional execution. Do not conflate a reminder with authorization. A provider that supports its own native automatic payroll must have exactly one execution owner. If provider automation is active, the product observes and reconciles that run rather than scheduling a second local execution.

Proposal → preview of upcoming occurrences → independent signature → scheduled → active → paused, expired, superseded or revoked. A pause prevents unstarted execution immediately. Resuming requires review of every missed occurrence. A skipped payroll cannot simply be rolled into the next without an approved late-payment plan. Changing authority scope, bound amounts, date or staff set produces a fresh proposal. Revoke future capability on signer revocation, bank mandate change or relevant provider suspension. Preserve past decision evidence.

## Trigger calendar

For each eligible occurrence calculate D, the confirmed processor deadline, using current business calendars and payment method. Let b be approved safety buffer and r the operator notification lead. Planned submission S=D−b. Preview task due P=S−r. Record both in UTC and display provider, employer and viewer time zones. If P falls in a nonstaffed interval, move preview earlier to the last eligible staffed instant or block activation. If D changes, recompute P and S and require explicit review of any earlier execution.

At P, prepare roster and worksheet, collect complete provider calculation and distribute a redacted notice. At S, obtain authoritative comparison and current status. If a blocker exists, transfer to staffed ownership and alert backup. Do not keep waiting past the deadline in the hope the blocker will clear. S sets the conditional execution target. Only provider evidence can establish submission. After dispatch use the same provider evidence reducer as any staffed run.

### Evaluation order

| Check | Pass requirement | Failure routing |
|---|---|---|
| Identity | exact mandate version, eligible employer, current signers and valid interval | deactivate mandate or request renewed authority |
| Execution ownership | no competing provider automation, pending external execution or prior occurrence | recovery lookup, do not create another run |
| Calendar | current provider deadline and valid payment date, buffer remaining | staffed deadline decision and alternative quote |
| Roster | active covered worker set and expected payable entries match | inspect hire, exit, transfer or missing worker |
| Terms | approved fixed amounts, assignments, eligibility, worksite and classification unchanged | prepare revised compensation and comparison |
| Variable inputs | no unreviewed bonus, time, leave, extra reimbursement, order or adjustment | route to preparer with source evidence |
| Destination | same independently verified distribution and payment method, no unresolved account request | independent verification and replacement packet |
| Liability | all applicable codes mapped and no unexpected prior balance, beneficiary or tax basis | resolve variance with responsible specialist |
| Amount bound | each worker and company total within signed limits, with exact permitted component classes | produce line-level difference and obtain authority |
| Funding | verified source, current mandate and required cash headroom or provider approval | treasury escalation, prohibit substitute account |
| Notification | mandatory preparation and decision notices delivered where policy requires | alternative verified notification or staffed review |
| Final serialization | same occurrence, approval and manifest still current, operation absent | refresh latest state and recheck from first guard |

An approved tolerance is a permission only where the mandate expressly allows a specific recurring variation. A 1% net change allowance does not authorize a new deduction, payee or classification. Compare exact cents before rounding a displayed percentage. If prior amount is zero require exact authorized first value instead of an infinite percentage. Inherited cost bounds are the minimum of employer, program and actual signer limits.

## Reviewer staffing

Define a stage as a finite set of slots each requiring a minimum of distinct eligible people. Examples include payroll accuracy, benefit exception, statutory review and funding release. Resolve actual subjects at review time from current grants. Exclude preparer where separation is required, workers for their own restricted decisions and subjects already counting toward an incompatible slot. Display the reason for a blocked signature without revealing private evidence.

For a small stage of at most eight parallel slots, ensure remaining required seats can be filled. For every nonempty subset of slots count distinct eligible subjects in their union. If the count is less than the total remaining seats in that subset the proposed assignment is infeasible. Require reassignment or new eligible reviewer. For example if person A can sign accuracy and funding but person B can sign accuracy only, prevent A using the only funding capacity on accuracy. A valid sequence is B accuracy then A funding. No increase of a per-person monetary limit through delegation is permitted.

A reviewer can return one statement for correction without discarding unrelated evidence, but any material change invalidates whole-run signatures that depended on the prior total. Maintain visible affected scopes. A detached row approval may remain as historical evidence. It cannot be reused as an aggregate debit authorization after a roster change.

## Deadline incident

When an approval is overdue, record responsible party, first affected pay date, impacted worker count, known remaining money, available provider alternatives and last safe action. Route confidential details only to designated recipients. A supported faster service requires an explicit fee and date review. If alternative is a paper check, confirm instrument, payment coverage and provider reporting treatment. Do not submit the original automatically after alternate execution begins. Keep worker payment status accurate even if operational staff cannot yet confirm the revised timing.

A provider outage with uncertain execution is different from an unstarted payroll. Query accepted history and escalate with the original key. Protect sources from emergency duplicate pay. If an extraordinary operator-approved contingency is necessary, document exactly what remains unknown, external confirmation and resulting allocation or recovery plan. No product action may silently convert uncertainty into confirmed no-effect.

## Example boundary

A provider gives deadline 17:00 UTC Friday, mandate buffer two hours and notification lead 24 hours. Preview is due Thursday 15:00 UTC. Conditional submission is due Friday 15:00. A new bonus enters Friday 14:59:59 and commits before the execution guard. Even if the new total is below the monetary cap, it breaks permitted earning classes. The staffed run shows the bonus and unchanged scheduled appointment. If the event arrives after dispatch, preserve the original run and request a supplemental pay review. Never insert the late amount into the accepted instruction.
