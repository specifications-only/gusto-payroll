---
id: programs.expenses
domain: programs
depends_on: [payroll.disbursement, finance.books]
produces: [expense claims, receipt matching, reimbursement allocation, employee resolution]
---

# Employee expenses and reimbursement

An employee can report a business expense, attach evidence, answer a manager's question and see which payment covered which amount. An administrator can combine approved lines into an eligible payroll, prove that the same cost was not paid elsewhere and distinguish a cash reimbursement from a reporting-only adjustment. Use the [record and rounding rules](../contracts/records.md) and [gross-to-net identities](../payroll/calculation.md). All classifications and treatment codes come from the employer's approved authority. The examples below are synthetic product fixtures.

## Parties and visibility

The claimant is one employment under one legal employer. A person with two jobs at that employer can allocate an expense between eligible assignments. A person working for two employers must file separate employer-specific claims. A delegated assistant can enter a draft on behalf of a claimant when granted permission, with both actors retained. A draft entered by a manager cannot count as that manager's independent approval. Separate review of business purpose from payroll treatment, funding and destination changes.

A manager sees the evidence necessary for the assigned business decision, permitted line allocations and policy exceptions. Payroll sees approved payable lines and the provider classification required for processing. Finance sees approved accounting categories and settlement. A receipt can contain confidential information outside any one role's needs. Offer a redacted review projection, retaining the protected original under the evidence policy. A payroll register need not contain receipt images. A rejection or request for clarification can have an employee-visible explanation and a separate restricted control note.

## Records

| Record | Required values |
|---|---|
| Policy revision | legal employer, effective range, covered engagements, categories, supported currencies, evidence requirements, review routes, thresholds, deadlines, permitted payment methods and authority for exceptions |
| Report | immutable ID, employment, submitter, title, source, version, submission dates, claim lines, declarations and current owner |
| Claim line | business date, merchant or expense description, category, business purpose, original receipt allocation, employee-funded share, approved conversion, assignment shares and evidence |
| Expense evidence | original source, object version, readable rendition, classification, permitted audiences, upload status, review status and retention |
| Review decision | exact line revision, approved amount or returned amount, reason, approver, effective role and policy revision |
| Settlement slice | source line, payable component, employer currency, amount, treatment, chosen route, associated run or outside reference and binding status |
| Recurring instruction | effective schedule, defined purpose, amount, allowed occurrences, source authority, stop condition and last generated slot |
| Exception | affected identity, reason, evidence gap, accountable owner, next action, deadline and final disposition |

An amount on a receipt is not always the amount the employee paid. Keep total, excluded personal share, employer-paid portion, other reimbursing party share, employee-funded eligible amount and unresolved remainder separately. On a single-currency purchase require their observed parts to reconcile to the stated receipt total without overlap. A tip included in the observed total cannot be added again as a separate eligible line unless the original split explicitly excluded it. A receipt with an unknown component may remain draft but cannot become a fully reconciled approval.

## Entry and import

The claimant enters one line, submits a multi-line report, selects an existing receipt or creates a permitted mileage or fixed-allowance record. Record the source of a suggested merchant, date, amount and currency. Extraction is a proposal. Each value used for approval must be confirmed or supplied by an authoritative feed. A low-confidence date near a pay-period boundary requires a direct choice. Do not use an upload timestamp as the business date. A photo with two receipts can be split into two evidence associations without doubling a total.

Validate a stable image or document reference before permitting payment review. A failed upload keeps the draft fields and identifies which file needs replacement. If a required receipt cannot be supplied, route the line to the documented exception procedure. A manager's approval of business purpose does not itself waive an evidence rule. Keep an immutable relationship between each reviewed amount and the evidence version displayed at approval.

A corporate card import may identify a matching merchant purchase. Show card owner, permitted last digits or account label, date, amount and verified settlement status. A pending authorization is different from a final corporate charge. A match can change who funded the purchase. If the card provider has already paid the merchant and the employee has no personal share, preserve any expense reporting obligation but do not generate a cash reimbursement. If the employee personally paid a separate approved portion, map only that portion to the cash route.

### Duplicate detection

A trusted source identity is unique within employer and feed. An exact import replay returns the existing record. A corrected body with the same source ID creates a revision conflict. For manual evidence, use evidence identity plus allocated ranges where known, normalized merchant, currency, amount, business date and claimant as review signals. A receipt shared between attendees can legitimately support several nonoverlapping employee amounts. Merchant similarity alone cannot prove duplication.

When an imported line resembles an approved report, show both source identities and linked payable amounts. Permit confirm same cost, confirm distinct cost, allocate shared receipt, request claimant explanation or mark provider data wrong. Require a reason and actor for an override. An already settled candidate cannot be deleted to clear an alert. Correct the new claim or open a correction on the old one. Compare active reservations under a serialized receipt-coverage check so simultaneous approvals cannot both consume the remaining eligible amount.

## Calculation and allocation

For an employee purchase, let E be the eligible employee-funded amount in employer cents following an approved conversion. Let Q be authorized payable amount, bounded by E except for an explicitly different allowance source. Let O be previously paid or verified outside coverage, P confirmed payroll coverage, H active reservations and A unallocated approved amount. Require Q=O+P+H+A and every term nonnegative. A payment returned after settlement creates a separately linked reopened amount. Recalculate the effective settled coverage only through actual reversal evidence. Never treat a returned bank payment as a second approved expense.

For a foreign receipt retain native currency, exponent, original amount, selected conversion source, rate date, exact rational employer-minor-units per original minor unit, rounding method, fees and any verified statement amount. A verified employer-currency posting can be authoritative under a named policy. Otherwise use the approved rate exactly once at its specified boundary. A conversion discrepancy opens review. A manager may approve a smaller employer-currency amount with a reason. Never apply a current rate to a historical correction by default.

For a distance-based line, record travel date, approved route description, claimed distance in integer meters, policy revision, eligible distance and approved exact rate in cents per meter. Apply exclusions before multiplying. For an original unit entered in kilometers retain the original decimal and prove exact conversion to meters or show the rounded distance for explicit review. The expense policy owns allowable routes, limits, treatment and rounding. The application must not supply an unsourced statutory rate. A corrected route creates a new distance calculation. An attached fuel receipt overlapping the same expense basis must be reviewed before both are paid.

For a recurring amount, generate a proposal per eligible schedule occurrence with a stable instruction and occurrence identity. Recheck active employment, date bounds, leave or classification exceptions, overlapping one-time payments and remaining authorization. An extra payroll in a period does not automatically create an extra occurrence. A missed occurrence enters the approval queue with its original date. Pausing the instruction prevents new occurrences. Canceling a future schedule cannot undo confirmed payroll.

Distribute an approved line among assignments using the shared largest-remainder rule. Persist exact origin shares and cost-center mapping versions. A downstream correction reverses the original posted shares and uses a separate new distribution if requested. A missing account mapping can block that accounting export and assign an owner. It does not silently erase a valid worker obligation.

### Example

A receipt totals 18,765 cents. The employee identifies 2,000 personal, 4,500 company-paid and 12,265 employee-funded for business. The manager approves 12,000 and returns 265 for explanation. Allocate the 12,000 across assignments weighted 5,3,2. Shares are 6,000, 3,600 and 2,400. A bank reference proves 2,500 already reimbursed outside payroll. Payroll availability is 9,500. A regular run reserves 7,500 and an off-cycle run attempts 3,000. The second request fails because availability is 2,000. Reducing it to 2,000 with a fresh decision consumes the remainder.

Suppose the regular run is accepted and the off-cycle run is definitively canceled before payment. Effective coverage is 2,500 outside, 7,500 confirmed, zero reserved and 2,000 available. A second off-cycle proposal may spend only that 2,000. If the returned 265 is later approved, create an additional authorized slice with its own evidence. The confirmed 7,500 is untouched. If the original outside payment was recorded in error, require a reviewed correction linked to that evidence. Do not simply increase a future paycheck by an unexplained 2,500.

## Review and routing

| State | Guard and allowed transition | Recovery |
|---|---|---|
| Draft | claimant or authorized delegate supplies lines | save incomplete fields with explicit errors |
| Submitted | current evidence, business purpose and required declaration | freeze submitted version and assign review |
| Needs information | missing evidence or disputed allocation | revise affected lines and show differences |
| Business approved | independent reviewer selects eligible amount | route exceptions and provider classification |
| Ready | required evidence, authority and payroll treatment verified | allocate approved cents to a permitted route |
| Reserved | run or outside settlement owns the selected amount | compare with fresh payroll preview |
| Processing | financial action potentially accepted | inspect status, never reallocate on timeout |
| Settled | confirmed cash delivery or verified prior-paid coverage | expose payment evidence and related statement |
| Correcting | later fact changes a settled amount | open original-versus-corrected comparison |
| Declined or withdrawn | decision with reason and no unresolved settlement | preserve history and offer authorized resubmission |

Decision state belongs to a line or amount slice. A report with one settled expense and another pending clarification must remain mixed. A partial payment does not mark the entire report paid. Derive summary counts by distinct line and sum amounts by current state. The claimant sees the amount paid, held for a selected payday, unallocated and returned for action. If an administrative cutoff moved the expected pay date, update the forecast without declaring a missed or successful payment until the underlying evidence exists.

Editing the merchant, date, classification, amount, purpose, assignment, evidence or payee supersedes the affected decision. If a payroll is still editable invalidate its preview and release or replace the reservation in the same transaction. If payroll might have been accepted preserve the reserved amount and open a reconciliation task. If settled, produce a correction proposal using the original check and tax authority. A worker's employment ending does not eliminate the existing reimbursement obligation. An authorized operator chooses a supported route and records delivery.

## Payroll and accounting bridge

Map each approved amount exactly once to the appropriate payroll or already-paid classification. A nonwage payable amount contributes to R. A provider-directed taxable payable portion belongs in W under its approved code. The same amount cannot appear in both W and R. An externally paid reportable amount uses the provider's applicable reporting treatment and zero new cash. An unexpected classification or missing evidence blocks only the affected proposal and escalates review. Never infer classification from a receipt's category name alone.

An administrator selecting an outside route supplies payee, amount, payment source, actual reference, payment date, responsible party and proof. A pending intent is a hold. A manual “paid” flag without evidence cannot consume the obligation. A payroll run referencing an outside settlement must preserve that identity in its calculation trace. If an external settlement callback arrives after a correction created another proposal, check the original coverage before committing any new payment. Show possible double funding as a reconciliation incident.

For a previously recognized expense, use the approved clearing account so the payroll journal does not recognize the purchase twice. Where the reimbursement is the initial recognized cost, link the authorized expense allocation to the payroll component. Show source receipt, accounting period, assigned accounts and payment clearing in one trace. A reversal and corrected posting retain both event sequences. The person approving an expense cannot silently alter a posted payroll journal.

## Screens

```
My expenses       Drafts | In review | Scheduled | Paid
Conference        Requested   Approved   Paid    Action
Travel            122.65      120.00     25.00   Explain 2.65
[Add receipt] [Enter distance] [View payment timeline]

Receipt detail    Source currency   Employee share
Business date     Category          Assignment v
Personal amount   Company paid      Remaining unassigned
Evidence   Replace   Preview reviewer view   Submit
```

A claimant can switch between grouped reports and individual lines. The amount strip reconciles who paid what and shows the unresolved amount before submission. A missing receipt opens an upload or permitted exception flow. A failed upload retains the typed values. A possible duplicate shows only the claimant's own permitted history. A pending report offers withdraw where no payment action has begun. Empty state explains first submission and how recurring payments differ from receipt-based claims.

```
Review queue      My team       3 evidence questions
Claim             Policy result        Prior payment
Conference        Above threshold      25.00 matched
[Receipt]         [Company charge]     [Allocation]
Approve amount    Return question      Decline line
```

The manager can compare original and redacted evidence, category ceiling, exception authority and current decision. A policy conflict identifies the governing revision. A previously approved similar claim links to a controlled reconciliation view. Self-approval displays an alternate reviewer. A disagreement between current policy and the historical business date requires selecting the applicable version with reason, not an invisible recalculation.

```
Payroll expenses   Check date   Ready | Reserved | Returned
Employee    Source      Approved   Other paid   Available
Riley       Travel      120.00     25.00        95.00
Select amount   Review treatment   Preview pay impact
Run binding    Payment proof      Accounting trace
```

A payroll preparer can compare the report total with eligible cents, current run, processing amount and prior payment. A conflict names the other run when visible and offers refresh, not force allocation. Clicking a scheduled item opens its expected payday and whether funds are actually confirmed. A payroll failure opens the relevant payment route while keeping the original claim approved. Accounting users can trace source coverage without browsing confidential receipt images.

## Headless checks

Prove receipt allocations are nonnegative and do not exceed approved coverage. Only a new approved revision can increase authorized cents. The allocation reducer serializes by employee, claim slice and any shared receipt. Terminal receipts and reversals are unique by external line. For any sequence of cancellations and valid reassignments, recomputing coverage from approved amounts and effective payment events reproduces current availability.

Test a report edited during manager approval, a shared receipt funded by two employees, a corporate charge discovered after payroll preview and an occurrence generated both by schedule and manual operator. Each needs a positive path and a denied duplicate. Replay the worked example with external acknowledgment arriving first, last and twice. Verify the receipt and outside payment do not alter taxable wages unless the approved classification directs it. An expense marked settled without provider or outside payment proof is a release failure.
