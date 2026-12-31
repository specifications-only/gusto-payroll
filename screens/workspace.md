---
id: screens.workspace
domain: screens
depends_on: [organization.access, people.development]
produces: [navigation, setup, hiring and HR work surfaces]
---
# Workspace, hiring and HR views

~~~text
[Company v] [Search employees, runs, documents] [Inbox 4] [Profile]
Home        | Next payday / Submit before / Status    [Run payroll]
People      | Setup blockers     Approval queue        [Assign]
Time        | Cash requirement   Exceptions            [Compare]
Payroll     | Upcoming deadlines by employer-local date
Benefits    | [Day | Week | List]   Calendar time zone
Reports     | Last provider update               [Refresh]
Settings    | [Help] [Support case]
~~~

Render employer context and role on every route. Show only permitted sections. Employee home prioritizes pay, time clock, request leave and outstanding tasks. Manager home shows team reviews. Payroll home shows readiness and latest provider observation. Firm home groups clients by deadline without exposing compensation. Switch employer through a labeled confirmation and server-side reauthorization. A search result contains redacted identity, type and last update. Do not index unrestricted document contents.

All routes share explicit states. Loading preserves labels without false zeros. Empty offers the first permitted action. Empty filters show reset. Failed reads show last success and retry. Missing authority gives a safe return route without confirming a hidden record. Offline is read-only for protected data and monetary actions. Only approved time capture may queue. Stale writes show prior and current values with field-level conflict and deliberate re-entry. An uncertain command offers status lookup using its original ID. Each batch has counts and a retry list limited to unresolved rows. Never show a success banner for background submission until the stated stage is observed.

Use labeled controls, logical focus order, full keyboard operation, text for status and numeric tables alongside plots. Announce asynchronous changes. Display currency, pay-period basis and time zones explicitly. Keep totals, errors and primary action accessible on narrow screens. Drawers become standalone pages. Hide credentials and private field contents by default. Addressable detail views preserve parent filter and scroll. Support print-safe and accessible document versions.

## Entry and setup

~~~text
[Sign in] [Accept invitation] [Recover access]
I work here | I manage payroll | I advise companies
Verified contact [___]  [Continue securely]
Company memberships / Former employer documents [Open]
~~~

Expired invitations show resend path. Address mismatch offers switch and no client details. Recovery requires independent identity verification. Present former-worker access separately from staff access. Closing a session clears private caches.

~~~text
[Setup] Company > Locations > Bank > People > Calendar > Sign
Legal name / Jurisdiction / Responsible signer
Provider case   Missing evidence   Last response    [Resume]
Readiness by location   [Fix] [Compare] [Request activation]
~~~

Each card shows required versus optional task, assigned owner and proof. Add remote worksite with effective date and affected worker preview. Bank link opens hosted provider and returns masked confidence status. Rejected identity links to the exact failed section. Pending verification supports leave and resume. No provider capability available shows setup-only mode.

~~~text
[Firm] Clients / Staff / Invitations   [Request access]
Client    Next run   Open tasks   Assigned adviser   [Enter]
[Roles] Grant scope | Effective dates | Before and after
[Plan] Seats / Terms / Invoice status  [Propose change]
~~~

Preview staff removal with stranded reviews and replacement picker. Grant editor prohibits self-confirmation. Missing client invitation offers request route. Plan confirmation separates subscription billing from employer funds. Billing failure displays only affected features.

## Recruiting

~~~text
[Jobs] Open | Paused | Filled    [New requisition]
Role / Location / Openings / Band / Approvers [Preview posting]
[Pipeline] Received | Interview | Decision | Offer | Accepted
Candidate detail   Evidence   Timeline   [Move] [Withdraw]
~~~

List and stage board share filters. Display blocked candidate movement with missing approval. Keyboard stage selection duplicates drag actions. Duplicates show contact confirmation and separate applications. No candidates offers copied application link. Closing a role lists unresolved candidates.

~~~text
[Applicant] Role details / Location / Terms
Contact [___] Resume [Attach] Notices [Read] [Submit]
[Application status] Interviews | Offer | Withdraw
~~~

Show scan rejection and replacement. Signed status access requires verification. A withdrawn applicant receives a receipt and new-application path. Never expose internal notes.

~~~text
[Interview] Proposed times / Zone / Panel conflicts
Rubric item   Rating   Evidence    [Recuse] [Submit]
[Offer] Original / Revised   Terms / Expires / Signers
[Request approval] [Send] [Revoke] [Accept securely] [Decline]
~~~

Conflicts identify alternative slots. Missing scorecard is visible to authorized lead only. Changed offer disables prior acceptance. Signed offer links to new-hire checklist. Expiry shows request-new-offer path.

## People and development

~~~text
[Directory] List | Organization | As of [date]   [Hire]
Profile | Employment | Pay terms | Tasks | Files | Changes
Role / Locations / Manager / Service intervals [Propose change]
Effective [date] Before | After | Affected payrolls [Review]
~~~

Restrict exact salary to granted readers. Show overlapping terms and missing periods inline. Rehire offers verified person matching and new interval. An empty team links to invite or role assignment. Cross-employer transfer opens distinct exit and hire panels.

~~~text
[Onboarding] Required / Optional / Blocked  [Assign]
Identity   Terms   Forms   Payment   Coverage   Equipment
[Files] Version | Access class | Signature | Delivery
[Upload] [Replace] [Request signature] [View evidence]
~~~

Employees see owned tasks and secure provider links. Missing predecessor shows responsible party. Administrators compare template revisions. Failed scan remains quarantined. Expired signature offers a new authorized request. Bulk delivery reports each recipient.

~~~text
[Growth] Goals | One-to-one | Reviews | Learning | Surveys
Goal     Baseline   Progress    Evidence [Update]
Review self / Peer / Manager / Shared  [Save] [Release]
Course / Due / Certificate    [Resume] [Request correction]
~~~

Display private and shared meeting fields distinctly and preview sharing before disclosure. Suppress insufficient cohorts and unobserved ratings. A missing reviewer offers reassignment. Incomplete learning shows provider status and alternate verification. Survey participation link is separate from anonymous results.

~~~text
[Separation] Last day / Service end / Final pay deadline
Revoke access     Transfer approvals     Provider actions
Leave disposition | Final check | Coverage | Property | Files
[Preview dependencies] [Schedule] [Review correction]
~~~

Preview remaining open wages, obligations and pending transfers. A failed provider update remains an assigned exception. After termination offer former-worker recovery and separate rehire action. Disable destructive deletion of paid history.
