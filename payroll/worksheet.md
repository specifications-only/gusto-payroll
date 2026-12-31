---
id: payroll.worksheet
domain: payroll
depends_on: [payroll.calculation]
produces: [cell validation, earnings provenance, differential recalculation]
---
# Payroll worksheet and source coverage

The worksheet is a projection over approved sources plus explicit, reviewed changes. For every displayed number show its source, prior value, downstream effects of an edit and any amount already paid.

## Row identity

A row key consists of run, employment, provider worker identity and statement occurrence. A child line key additionally contains source kind, originating record, effective source segment and earning purpose. A visible employee name is a label only. Use immutable column keys for the placement of custom earnings, benefits and taxes. Preserve labels from the publication applied to each calculated generation.

Each cell stores one of absent, pending import, inherited, explicit, overridden, rejected, locked or superseded. Inherited values carry source version and effective interval. A manual override stores the prior term and reason, never just the replacement. A rejected value remains visible in the editor with a machine-readable reason. An absent hourly input is not 0. An explicit zero may waive an expected discretionary amount but cannot erase a mandatory outstanding source.

| Field | Editing rule | Authority and invalidation |
|---|---|---|
| Worker inclusion | add with service evidence, remove only with disposition | changes roster, group totals, affected signature graph and provider generation |
| Home and work location | navigate to effective profile correction | re-evaluate jurisdiction coverage, labor treatment and provider registration |
| Pay rate | read-only from compensation within ordinary run | a retroactive change creates reviewed terms and recalculates affected segments |
| Worked time | select approved timecard, import or authorized manual record | provenance and source exclusivity required. Lock paid segments |
| Overtime | display provider-classified time and approved adjustment | manual classification needs specialist role and basis evidence |
| Fixed salary | period amount and approved fraction | service denominator and prior allocations must reconcile |
| Tips | split received already and to be paid | affects reporting and cash differently. Reconciliation references original restaurant or employee record |
| Bonus or commission | positive amount, earning reason, earned interval and basis | new independently identifiable source, no implicit copying |
| Expense | linked approved claim or reviewed reimbursable record | verify missing evidence, business classification and prior payment |
| Benefit contribution | inherited effective election | change through authoritative plan or one-time exception with expiry and approval |
| Garnishment | restricted provider preview | show cause and remittance only to authorized specialists, no free amount edit |
| Tax | component preview by authority | changes require tax profile or source correction, never adjustment of displayed net alone |
| Payment method | select eligible verified instruction plan | invalidate funding estimate, distribution and execution signatures |
| Department | approved dated assignments or reviewed distribution weights | recompute expense allocation and accounting export |

## Source graph

A source claim binds worker, origin system, immutable record ID, segment or service range, semantic purpose, quantity, amount and prior occurrence. At import expand one timecard into disjoint interval cells. Base wages and an approved incremental premium can reference the same interval with distinct purposes. Paid leave and worked base cannot both claim the same interval without an explicit provider-authorized simultaneous treatment. A commission identified by one earning event may have several installments only if their amounts and responsibility are individually allocated.

Build a source index with three views.

* Expected coverage lists active jobs, payable segments and planned recurring obligations. It includes imported prior facts needed for calculation even when they are not payable again.
* Candidate coverage lists worksheet claims, held by-other-run references, deliberate exclusions and reported previous payments.
* Effective coverage includes accepted results and their correction chains. A pending submission remains reserved rather than effective unless a provider confirms an individual component.

For every expected source interval collect its ends, worksheet claim ends, boundaries from planned exclusions and consumed or reserved claims. Sort unique points. On each resulting elementary interval determine the set of current consuming claims and exclusion decisions. Reject multiple consuming claims of the same purpose, an exclusion and consumption conflict, or missing coverage without explicit unresolved state. Reassemble adjacent intervals only when origin, purpose, authority and consumption status match. Keep a link to original boundaries for correction. For amount-only claims replace time spans with minor-unit ranges within an approved principal. For scheduled recurring items use the schedule occurrence ID rather than a free-text label.

Example timecard 08:00–12:00 and 12:30–17:00. Worksite changed at 11:00. A prior external payment covered 08:00–10:00. The remaining work includes 10:00–11:00 at first site, 11:00–12:00 and 12:30–17:00 at second. Count all 8.5 hours for applicable classification under an authority that requires them. Only 6.5 hours are candidates for new base wages. The half-hour gap is a distinct break record. An early import that reports the entire 08:00–17:00 as paid must be corrected rather than silently overwriting the prior payment.

## Updating inputs

A direct worksheet patch includes base run revision, target material version, source revision, line identity, field, prior observed value, proposed value, unit, reason and evidence. A group edit can target selected eligible rows with one declared column and transformation. Allowed transformations are set a new one-time amount, apply an approved rate to explicit source units, remove an uncommitted optional line, reset to inherited or change valid accounting allocation. No arbitrary formulas from a spreadsheet or employee-provided text. Preview recipient count, excluded rows, cash increase, expected tax recalculation and review expansion.

Validate representation first, then source authority, scope, date, overlap, basis, total limits and policy. A valid edit increments material version and invalidates dependent computations. Editing an unrelated display annotation changes revision only. When several users edit different statements, permit server-side merge only for disjoint field patches against identical material dependencies and no downstream approval or calculation underway. Return precise conflicts rather than accepting last writer wins. The default is an explicit comparison and retry.

On import refresh, compare base source B seen at prior edit, local L and incoming R. If L=B adopt R. If R=B keep L. If both become equal retain agreement and shared provenance. If both differ and L≠R, preserve both candidates and require an authorized choice. Never take this shortcut for sensitive identity changes, bank terms or provider rules requiring independent confirmation. A conflicting update after dispatch always enters correction review.

## Recalculation graph

Treat every input as an immutable node and each derived quantity as a function of predecessor versions. Maintain adjacency from job and time to classification, classification to authored earning components, earnings to component bases, taxable bases to worker and employer taxes, withholding to protected earnings, deductions to net, net to payment plans, all monetary values to liability and accounting projections. A benefit eligibility or tax change can affect several employees through shared limits or group rules.

For a changed set X, enqueue each source in X once. Visit outgoing edges, mark every discovered target stale, then evaluate affected nodes in topological order. Shared nodes are revisited only when a newer predecessor generation appears. A provider-wide opaque result is one node invalidating all included statements. Never reuse a prior result merely because displayed totals happen to match. Every cached node stores dependency vector, rule release, source scope and version. A cyclic mapping outside a recognized provider solve is a configuration blocker.

Distinguish three invalidation boundaries.

1. Local arithmetic edits refresh provisional earnings and display provisional values, but leave final provider comparison unavailable.
2. Changes affecting provider inputs require a new calculation generation. A response completed for any other generation is retained for evidence and ignored for approval.
3. Authority or payout changes may not require retaxing if the provider certifies the prior calculation remains valid. They still invalidate distribution, debit timing, signatures and submission. Use the broader invalidation when capability is unknown.

## Roster movement and setup race

An employee may join after the draft opens. Compare current eligible service roster to the frozen preparation. Add a missing employee with location and schedule evidence, or require approved deferral supported by the real payroll process. An excluded employee who submits a new timecard reopens the exception even when the prior reason was valid. When a worker changes service entity during a period, build two independent rosters and preserve the assignment boundary. Never allow the first payroll to absorb the other employer's unpaid units.

A preparer may save pending payroll changes while provider setup is incomplete. Display actionable issues grouped by company, location, employee, input and provider state. The next step button offers repair in dependency order and returns to the same row. When multiple preparers share a run, display current editor presence for coordination only. Presence does not grant write authority and must never keep a record locked after a disconnected session.

## Worked differential generation

A run with worker W contains approved 40 hours at 2500 cents per hour and a bonus of 10000. Entered wages 110000. Calculation request C1 begins. Worker submits an approved correction reducing ordinary hours to 39. New entered wages 107500. Accepting the correction increments material version and sends C2 when requested. A delayed callback for C1 includes a valid provider result for 110000. Attach it only to the superseded preview and keep C2 pending. A response labeled C2 but claiming 110000 fails manifest reconciliation even if provider calculated an internally balanced net. Require source comparison or fresh preparation.

After C2 succeeds, a worker proposes a new destination. Protect the active run by blocking final release until the destination is explicitly resolved. If the verified current plan remains effective and reviewer authorizes using it, attach that decision. Otherwise calculate a new distribution and funding packet. If the payroll has already committed, show the first future effective payday and investigate only where the processor permits a prior instruction change.
