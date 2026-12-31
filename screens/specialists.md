---
id: screens.specialists
domain: screens
depends_on: [screens.payroll, payroll.migration, payroll.mandates, payroll.adjustments, organization.identity, finance.analytics, operations.integrations]
produces: [exception workbench, approval packet, firm portfolio, specialist recovery surfaces]
---
# Specialist workflows and comparison views

These routes extend the [shared shell](workspace.md). Every financial action shows an unambiguous employer, pay group or service scope, exact affected amount, material version and destination of the next action. Keep user-visible distinction between a proposed adjustment, a signed instruction, an accepted operation and a completed transfer throughout every view.

## Portfolio and responsibilities

~~~text
[My clients] Service package [v]  Reviewer [v]  Zone [v]
              Today          Next 48 hours         This week
Client A       Payroll at risk   Deposit due      Confirm scope
Client B       No duties         Access expiring  Handoff
[Unassigned] [Missing deadline] [Provider issue] [Open client]
~~~

Rows use actual due instants with both client and viewer-local labels. A paper obligation without known cutoff is visible under missing deadline. Selecting a task enters client context, shows actual scope and opens only the approved task. A preparer cannot submit from this portfolio. When client access expires in another session, remove the affected tasks without displaying historical private totals. An operator without assignments has a request-access route. A disconnected provider shows coverage gap, never “done.”

~~~text
[Engagement] Company grants    Firm assignments      Effective
Duty         Owner       Backup       Signer          End date
Payroll      [Select]    [Select]     Client only     [Date]
Filing       [Select]    [Select]     Granted         [Date]
[Compare permissions] [Submit change] [Start handoff]
~~~

Select a service line to see client consent, firm staffing and effective permissions side by side. Highlight omitted employer, restricted data class, unavailable backup and self-review conflict. On handoff list responsibilities transferred, accepted, awaiting contact or retained under client staff. A direct revocation records unfinished duties in the client's queue. Empty delegated scope permits viewing agreement metadata only.

## Onboarding and identity cases

~~~text
[Identity cases] Needs proof | Verified | Conflict | Closed
Subject [Masked]    Requested access     Recovery provider
Employment evidence | Verification result | Existing grants
[Ask for proof] [Link relationship] [Reject] [Restrict access]
~~~

Use masked candidate values and purpose-specific access. An unresolved possible duplicate never exposes the other account's employer or documents. An authorized identity operator can compare verified references with independent approval. An expired hosted challenge offers a new session without marking identity verified. For former workers show eligibility for released documents and personal access separately from deactivated internal employment.

~~~text
[Hire checklist] Worker task   Owner   Due   Blocking payroll
Identity       Provider pending        [Resume]
Location       Missing region          [Assign specialist]
Pay direction  Proposed                [Review impact]
Start date [date] -> Source dependencies -> Upcoming run
[Preview eligibility] [Notify owners] [Record exception]
~~~

A completion ring always links to actual required tasks. A mandatory unknown cannot appear complete. Intake changes display which completed tasks require renewed approval. Distinguish missing identity evidence from provider unavailability. The worker version omits restricted operational notes and allows verified corrections. An overdue item that cannot be waived shows staffed escalation rather than a disabled dead end.

## Cutover and opening reconciliation

~~~text
[Cutover] Collections > Mapping > Balances > Shadow > Release
Prior system last run           New system first interval
Source         Expected   Read    Rejected   Superseded
Roster             32      32         0            0
Payments           34      34         1            1
[View rejects] [Compare opening values] [Assign responsibility]
~~~

Figures in the wireframe illustrate layout only. Live views always show observed counts. A company with no history must affirm the period and absence of predecessor effects. A company with unconfirmed prior data sees unresolved checks and cannot certify zero. A pending historical upload shows provider progress and last successful readback. An expired integration opens reauthorization without resubmitting the prior file.

~~~text
[Compare history] Worker | Authority | Provider | Bank | Books
                  Source       Accepted        Difference
Gross             [amount]     [amount]         [amount]
Tax accrued       [amount]     [amount]         [amount]
Deposits          [amount]     [amount]         [amount]
[Expand occurrences] [Classify difference] [Review cutover]
~~~

Every difference links to source occurrences, corrected versions and intended treatment. The operator can compare monetary reconciliation with worker mapping quality. Even when a total matches, display mismatched rows. A held payment offers a choice of predecessor ownership or independently reviewed responsibility transfer. A pending item never presents a button to pay again. Confirmation lists next native payday and all surviving predecessor duties.

## Worksheet conflicts

~~~text
[Inputs changed] Row / Component / Source / Owner
Prior source        Current edit      Incoming source
40:00 worked        41:00             39:30 approved
[Show time segments] [Use approved source] [Request review]
Impacts   Labor basis   Deductions   Taxes   Net   Funding
~~~

Show hours and minutes with explicit units, not ambiguous decimal hours. Choosing a source replaces only the named conflict and records why. An unsupported combination offers source correction, never an unconditional “keep mine” for authoritative fields. A payroll preview returned while this panel is open remains stale until the conflict resolves. Use a visible count of unresolved cells and next-error navigation. A keyboard operator can move to the first failed dependency without scanning a wide grid.

~~~text
[Bulk edit] Selected 21   Eligible 18   Excluded 3
Field [One-time bonus]  Amount [____]  Reason [____]
Worker    Previous    Proposed    Basis    Review needed
[Preview totals] [Save eligible draft changes] [Download rejects]
~~~

Membership is fixed to the selected snapshot. Scrolling, filters or a new hire cannot expand the batch. State clearly whether an action is all-or-none or per-row. A full-run monetary release cannot be converted into a partial release by selecting fewer rows in this editor. Show a receipt for each outcome. Never reapply successful rows through a generic retry.

## Automated payroll review

~~~text
[Recurring permission] Prepare | Calculate | Execute if eligible
Group / Schedule version / First occurrence / Last occurrence
Bound workers      Pay limits     Funding     Required notice
[Simulate next runs] [Review authorization] [Pause] [Revoke]
Next preview        Conditional send          Provider cutoff
~~~

The preview shows eligible and blocked occurrences separately. Expand a blocked occurrence into a decision trace including actual value, authorized value, affected person where allowed and remedy. Display scope reduction from expired signer or changed pay group before asking for a new signature. A mandate with no valid occurrence cannot activate. Pausing lists unstarted work, operations already in flight and restart responsibilities.

~~~text
[Staffed intervention] Time remaining   Deadline source
Blocked by changed bonus outside recurring authority
[Compare amount] [Assign preparer] [Invite eligible approver]
Methods      Earliest receipt      Fee      Provider status
[Request alternative] [Return to run] [Open incident]
~~~

Provide two separate routes for “not submitted” and “submission unknown.” The first can request a supported replacement and approval. The second offers status lookup, evidence and provider escalation. A late alternative that cannot meet expected pay time is visibly late. Do not frame an unconfirmed action as a guaranteed solution.

## Corrections and recovery

~~~text
[Correction case] Source > Affected history > Delta > Authority
Period   Worker    Original    Previously corrected    Proposed
A        [ID]      [Amount]    [Amount]                 [Amount]
B        [ID]      [Amount]    [Amount]                 [Amount]
[Expand downstream] [Compare agency basis] [Generate actions]
~~~

A case with zero aggregate delta may have significant period-level differences. Display period and worker deltas even when company impact is zero. Filters for money, reporting, benefits and accounting preserve one common baseline. A missing original requires evidence reconstruction. A changed earlier correction invalidates later comparisons and identifies exactly which source changed.

~~~text
[Resolution plan]           Amount   Authority   Evidence   Due
Supplemental wage           +...     Payroll     Pending    ...
Agency amendment            ...      Specialist  Sent       ...
Replacement statement       ...      HR          Ready      ...
[Request signature] [Trace funds] [Record acceptance] [Close]
~~~

Show amounts only where meaningful. A document delivery task never has a fictitious zero-dollar obligation. A negative result opens a separate recovery route with original payment and permitted options. No ordinary payroll button can collect from the worker. Closing requires supported disposition for every mandatory action. If a provider rejects an amendment, retain accepted payments and move only the filing branch back to correction.

## Agency, banking and documents

~~~text
[Agency responsibility] Site / Worker / Authority / Period
Registered    Tax calculation    Deposit        Filing
Pending       Ready              Unassigned     Former provider
[Open account evidence] [Resolve coverage] [Transfer duty]
~~~

A location map is optional. The table is complete and keyboard accessible. Changing worksite shows prior and proposed authorities and every dependent pending run. A missing filing signer is distinct from a missing calculation release. An external tax deposit proof prompts allocation against eligible periods only.

~~~text
[Payment trace] Intended net  Outstanding  Held  Applied
Account 1      Verified      Sent        Confirmed
Account 2      Verified      Sent        Returned
[Check history] [Inspect return] [Review only unpaid amount]
Instrument number   Printed   Delivered   Cleared   Stop status
~~~

Never offer a whole-paycheck reissue when one allocation failed. A pending stop disables replacement. A duplicate print displays a nonnegotiable copy action or approved incident recovery. A bank amount outside the original authorization needs independent investigation. Worker view hides employer funding details and includes contact for discrepancy.

~~~text
[Document center] Recipient / Category / Period / Delivery
Preview watermark   Active revision   Superseded versions
Consent             Portal ready      Notification confirmed
[View securely] [Update delivery] [Request paper] [Report issue]
~~~

A statement can be released yet its notification can fail. Show the two statuses. An expired download offers fresh verification. An employer operator can inspect eligibility or delivery without seeing restricted form contents when lacking that grant. Revised statements clearly identify the replacement relationship.

## Service failures

~~~text
[Incident] Provider / Employer scope / Risk / Last evidence
Deadline   Unresolved effect   Money held   Current owner
[Lookup only] [Compare statement] [Attach proof] [Escalate]
Action history       Recovery authorization       [Resolve]
~~~

The operator sees a chronological sequence of intents, evidence and authoritative facts. Private fields remain redacted. Do not conceal a financial incident behind a generic connector health label. A retry is available only when guards establish safety. Otherwise explain why evidence is pending, provide the designated escalation route and keep the task on the deadline dashboard. When closing an incident, show resumed capabilities and any unresolved downstream responsibilities.
