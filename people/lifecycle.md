---
id: people.lifecycle
domain: people
depends_on: [organization.access]
produces: [recruiting, employment, onboarding, exit and rehire]
---
# Candidate to former employee

## Recruiting and offers

Create a requisition with employer, work location, approved compensation band and basis, hiring lead, hiring stages, assigned interviewers, openings and internal approvers. Draft → approved → open → paused or filled → archived. A paused role permits existing evaluations but no new applications. Publish a role-specific application with accessible fields, privacy notice, document limits and optional public description. Applicants receive a scoped status link, not access to staff records. Limit recruiter searches to explicitly authorized openings.

Candidate identity is separate from employee master. Deduplicate repeated submissions by application key. Detect identical verified contacts and invite recruiter comparison rather than auto-merging two people. Record candidate source and consent, contact, submitted evidence, stage, stage history and withdrawal. Candidate can withdraw at any time before hire. Default stages received → screened → interviewing → decision → offer. Return to an earlier stage with reason. Rejected and withdrawn retain disposition and approved retention schedule. A renewed application gets a new record and prior reference.

Interviews specify participants, local time and zone, assigned rubric and visibility. Reject conflicting interviewer slots. Schedule changes issue updated calendar versions. Scorecards preserve submitted ratings and evidence independently. Hide peer evaluations until reviewer submits or recuses. A lead can reopen for correction with prior version visible to authorized readers. Automated scoring cannot reject candidates or determine eligibility. A contracted background check requires separate authorized request and consent evidence. Show only permitted case state and route disputed results to the provider and authorized reviewer.

Offer draft freezes title, employer, worksite, start date, manager, terms, compensation basis, expiration instant, contingencies, signer and template version. Require independent compensation approval above band or for changed terms. Sent → viewed → signed, declined, expired or revoked. Accept against the precise active version before expiry. Superseding a sent offer invalidates prior signing access. An accepted offer creates exactly one onboarding case keyed by offer identity. Do not automatically activate payroll on signature. Preserve signed original separately from later employment changes.

## Onboarding tasks

Each template item carries owner class, relative due date, required evidence, relevance condition, access category, dependencies, whether payroll-blocking and explicit refusal or exception route. Validate a finite acyclic graph before publishing. Evaluate conditions against a versioned hire record. Changes re-evaluate incomplete tasks and invalidate dependent completions that used superseded facts.

| Workstream | Employee action | Employer or provider gate |
|---|---|---|
| Identity | confirm legal identity, address and recovery method in protected forms | resolve duplicate person, worksite and identity exceptions |
| Employment | review role, effective pay terms and reporting line | approve classification, workweek, pay group, location and cost allocation |
| Forms | complete assigned forms, attest and sign using authorized service | verify required evidence, receipt, rejected fields and status |
| Payment | enter masked payout destination through hosted collection or choose permitted check | verify destination status and effective date, protect last-minute changes |
| Benefits and leave | acknowledge enrollment dates, elect or waive where allowed | record eligibility and coverage confirmation independently |
| Workplace | equipment, handbook, training and account requests | assign owners and track confirmations or outstanding returns |

Task states waiting, ready, in progress, submitted, accepted, rejected for revision, waived by authorized actor or canceled by inapplicability. A waived item requires scope, reason and evidence of authorization. No waiver of externally mandatory gates. Reminder at assignment, 48 hours before due and each business day overdue until resolved or escalated. Missing mandatory payroll inputs create visible payroll blockers even after actual start date. Managers receive completion status only.

## Employment changes

Engagement type is recorded by an authorized specialist with evidence. Never infer employee or contractor treatment from selected payout method. A classification change creates linked service intervals, explicit review of overlap and retroactive impact, separate provider profiles if required and preserved prior statements.

Support hourly, periodic salary, piece-rate and commission components with exact basis, effective date, rate, applicable job, currency, cost dimensions and rule source. A worker can hold several jobs. Every paid segment references exactly one active assignment. One controlling pay group per employment per instant. Allocate shared salaries by dated department weights. Promotions, location moves, salary changes and transfers require before-and-after comparison, reviewer, effective date, upcoming run impact and communications approval. Transfers across legal employers close one employment and create another, preserving historical ownership.

## Separation and rehire

Authorized administrator proposes last working date, service end, final compensation and expense items, leave treatment supplied by policy, provider deadline, final method, benefit end, access revocation and property checklist. Keep restricted reason separate. Schedule final pay only after provider requirement review. A regular and final run cannot consume the same time. Do not hold earned pay behind equipment return or interview completion.

At the effective instant revoke staff capabilities, reassign approvals, block future time entry outside service, notify benefit provider and preserve a former-worker document account. Track final pay unresolved, checks returned, benefits confirmation and document delivery independently. If separation changes before effective time, re-evaluate downstream tasks and cancel only unexecuted effects. Later changes use a correction case.

Rehire matches verified person, creates a new service interval, re-evaluates all forms, pay elections, benefits waiting rules and prior-year balances under provider direction. Do not reactivate a prior staff role, bank instruction, leave balance or classification by default. Show a restricted link between service intervals to authorized HR and payroll staff.
