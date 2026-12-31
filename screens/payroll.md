---
id: screens.payroll
domain: screens
depends_on: [screens.worker, operations.service]
produces: [payroll, tax, accounting and incident screens]
---
# Payroll administrator and finance views

Apply [shared rules](workspace.md) and persistent employer and deadline context. Monetary confirmations are full review views with immutable server-supplied amounts. Navigation away from a pending submission must not cancel it.

~~~text
[Calendar] Group [v]   Period   Pay date   Deadline   Method
[Month | List] [Preview 18 months] [Compare revision]
[History import] Map > Validate > Reconcile > Accept
Employee count  Gross  Net  Deposits  Differences [Drill in]
~~~

Show nominal and adjusted dates, calendar source and first uncovered assignment. A holiday conflict offers reviewed alternatives. Empty prior history requires positive zero-history confirmation. Import conflicts retain original identifiers and field-level errors.

~~~text
[Run payroll] Employer / Group / Period / Pay date / Deadline
[Prepare] > [Hours and earnings] > [Review] > [Authorize] > [Track]
Roster expected / Included / Exceptions     [Refresh sources]
Employee   Hours   Salary   Bonus   Expense   Prior paid   Flag
[Source detail] [Add one-time item] [Validate] [Calculate]
~~~

Keyboard-edit grid with pinned person and totals columns and accessible row editor. Never lose unsubmitted local cell edits on validation. Highlight stale source and returned field. Cash already paid is visibly separate from new earnings. No eligible staff opens roster explanation. Calculating shows generation, last update and leave-and-return action. Blocked rows link to exact source tasks.

~~~text
[Worker preview] Prior | Entered | Provider | Difference
Earnings      Basis        Rate      Exact input      Posted
Tax by agency / Benefits / Court orders / Net distributions
[Inspect source] [Review anomaly] [Return for correction]
~~~

Personal information appears only if authorized. Present rounded display plus exact input trace, tax-basis exceptions and provider mapping. A missing tax result blocks submission. Negative net offers permitted remediation. Download preview is watermarked and cannot be mistaken for final pay.

~~~text
[Review payroll] Roster / Gross / Net / Employer cost / Fees
Funding source      Debit date    Processor   Direct    Available
Exceptions and decisions   Changes since last pay   [Inspect]
[Return] [Approve frozen version] [Verify and submit]
~~~

Show exact submission authority, processing deadline and cancellation terms. Expired quote or changed destination invalidates buttons and offers comparison. Conflicted reviewers see replacement options. Recurring mandates show eligible period range, limits, active exceptions and pause. A blocked automatic run opens the same staffed workflow.

~~~text
[Tracker] Run reference   Provider reference    As of
Funding / Employee payments / Documents / Taxes / Books
Worker    Method    Amount    Status    Expected date
[Check status] [Request cancellation] [Resolve return]
~~~

Distinguish accepted instruction, committed wages, actual settlement and filing. Pending or contradictory evidence offers case escalation. Confirmed failure opens a replacement preview restricted to unpaid amounts. Check register displays instrument status and stop confirmation. An uncertain print cannot create a second negotiable check.

~~~text
[Special run] Bonus | Missed pay | Final | External | Correction
Original reference   Source claims   Previously consumed
Prior / Corrected / Delta  Payment effect | Filing effect
[Calculate impact] [Approve change] [Track amendments]
~~~

Show schedule and recurring election switches with provider treatment. Duplicate source conflicts link to existing run. A negative difference routes to recovery review. No automatic withdrawal option. Replacement document timeline shows delivery progress.

~~~text
[Tax center] Registrations | Deposits | Filings | Notices | Year end
Agency  Period   Accrued  Applied  Open   Due   Responsible
[Preview form] [Sign] [Submit] [Record external proof] [Amend]
[Notice] Source / Deadline / Assignment / Resolution
~~~

Missing registration highlights affected payrolls. Submitted status shows external reference and next lookup. Failed forms identify rejected rows while accepted forms remain fixed. Annual grid distinguishes worker copy delivery from agency acceptance. A disputed notice has an explicit specialist route.

~~~text
[Books] Mapping | Journal | Bank match | Close
Source item  Local debit/credit  Target  Readback   Difference
[Compare] [Sync selected] [Allocate payment] [Certify]
[Reports] Register | Cost | Cash | Time | Tax | People
[Period / Basis / Scope] [Chart | Table] [Trace] [Export]
~~~

Report filters preserve as-of time and correction mode. Missing dimension shows mapping action. Remote acceptance and readback error are distinct. Lock preview lists unresolved suspense, check exceptions and pending responsibilities. Reopen explains downstream effects. Empty comparison never implies zero wages.

~~~text
[Operations] Connections | Audit | Uncertain effects | Access
Integration   Scope   Last event   Lag   Health    [Reconnect]
[Evidence trail] Actor / Version / Reason / External reference
[Assign incident] [Lookup] [Review resolution] [Restore capability]
~~~

Show redacted payload summaries and provider follow-up. Status recovery is available without resending. A stale credential opens verified reauthorization with mapping preview. Incident resolution requires independent signoff. No operation offers direct editing of a committed financial fact.
