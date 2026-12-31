---
id: screens.worker
domain: screens
depends_on: [screens.workspace, payroll.contractors]
produces: [time, leave, benefits, pay and contractor self service]
---
# Worker and manager experiences

Use the [shared navigation and states](workspace.md). On mobile expose Home, Time, Pay, Tasks and More. Display saved, pending synchronization and accepted as different labels. Work on one device can make another device stale.

~~~text
[Today] Scheduled 09:00–17:00 Site A    [My shifts]
Recorded start / Elapsed / Current assignment / Break
[Start] [Break] [Return] [Switch job] [Stop]
Recent events   Device time   Server status [Correct]
~~~

Enable only actions compatible with the confirmed state plus local pending sequence. No scheduled shift offers unscheduled work capture when authorized or manual exception. Offline acceptance is explicitly local. Duplicate-source conflict opens a supervisor task. Corrections show original, proposed time and reason. Every display retains time zone and offset when ambiguous.

~~~text
[Schedule] Team | My week | Open roles     [Publish]
Time rows      Mon   Tue   Wed   Thu   Fri   Sat   Sun
[Swap] [Offer] [Claim] [Review conflict] [Notify]
[Timecard] Planned | Actual | Breaks | Premium | Changes
[Submit] [Approve selected] [Return] [View source]
~~~

Calendar includes table view. Show uncovered shifts, role gaps and leave conflicts. Submission review flags nonchronological events, unanswered edits and actual versus approved differences. For an already paid segment, correction creates a delta task rather than enabling direct revision.

~~~text
[Leave] Available today  Projected   Reserved   Expires
[Calendar | Dated ledger]  Plan [v]  From / To / Partial
Date    Scheduled hours   Deducted hours   Remaining
[Request] [Withdraw] [Cancel approved] [Review team]
~~~

A missing schedule requests confirmed coverage. Manager sees overlap and coverage, not private evidence. A negative projected day opens the exact failed day. Expiration risk links to date selection. Paid leave cancellation explains correction handling.

~~~text
[Benefits] Eligible plans / Current coverage / Life event
Option    Covered people    Monthly cost   Per paycheck
Employer share | My share | Effective date | Evidence
[Compare] [Enroll] [Waive] [Review selection] [Submit]
~~~

Display pending and confirmed separately. Missing dependent verification opens restricted correction. A closed window offers a reviewed case, never a forged completion date. Coverage cards show plan documents, effective dates and contact path.

~~~text
[Benefits admin] Plans | Enrollment | Invoices | Exceptions
Worker  Elected  Confirmed  Deducted  Billed  Difference
[Publish terms] [Compare year] [Send] [Reconcile] [Repair]
~~~

Preview contribution and coverage changes before publication. Unknown provider results remain pending with status lookup. Overlapping elections show effective interval comparison. Empty billing list offers authorized import.

~~~text
[My pay] Latest payday  Net delivered  [All statements]
Period   Gross   Paid earlier   Noncash     Withholdings
Benefits   Other deductions  Expenses  Net   Delivery status
[Compare prior] [Print] [Download] [Report discrepancy]
~~~

Show explanatory calculation bridge, adjustment links, paid versus scheduled paths and masked distributions. A zero net explains remaining reportable items. Replaced statements show effective successor. Unreleased documents show expected availability only when known. Tax forms list year, provider status, recipient delivery and corrections. Verify identity on sensitive retrieval.

~~~text
[Payment details] Account suffix   Method   Effective date
Fixed amount / Percentage / Remainder [Preview allocation]
[Add securely] [Change] [Cancel proposal] [Review status]
~~~

No verified account directs to hosted enrollment or authorized paper option. Overallocated amounts show the unmet amount. Locked payroll shows the first eligible effective pay date. Notify previous contact separately.

~~~text
[Contractor] Agreement | Payee details | Invoices | Reports
Period   Units   Rate   Expenses   Total   Payment currency
[Attach] [Submit] [Review correction] [View remittance]
[Cross-border] Source total  Recipient quote  Fee  Expires
~~~

Missing agreement blocks submission without hiding prior payments. A duplicate invoice shows matching prior record for the same contractor. Expired quote prompts authorized requote. Failed destination verification gives secure change instructions. An international employer-of-record case shows provider contact, task status and statement archive, with local wage controls unavailable.
