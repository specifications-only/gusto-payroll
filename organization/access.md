---
id: organization.access
domain: organization
depends_on: [contracts.boundaries]
produces: [employer activation, delegated access, setup control]
---
# Employer setup and permissions

Entry routes are first employer, invited company user, employee self-service and accounting firm. One verified identity can hold independent roles. Require explicit workspace and employer selection. A firm view shows assigned employers and redacted deadlines. Selecting a client creates a scoped session. Switching clears prior cached search results, downloads and unresolved local edits after warning.

### Setup graph

| Gate | Required evidence | Recovery |
|---|---|---|
| Company identity | legal name, tax identity token, primary address, business type, authorized signer and provider case | correct rejected fields through hosted session |
| Locations and registrations | validated work addresses including remote jurisdictions, effective registrations, account status and unresolved agency tasks | add missing location, register externally or supply accepted proof |
| Funding authority | linked and verified account, employer ownership, signer consent, current mandate, method, amount limit and processor lead times | replace rejected link, reauthorize or select an eligible alternate |
| People and history | roster review, employment classifications, scheduled assignments, payroll-to-date comparison and prior deposits | import or certify true zero history with reviewer |
| Calendar and controls | pay groups, schedules, priorities, approval route, coverage and bank cutoff tests | preview and revise dates, designate independent fallback |
| Activation | all required gates active, provider readiness and authorized signoff | show missing capability and responsible party, remain draft or limited |

Tasks proceed independently until dependencies bind. Draft → submitted → needs information, rejected or active per capability. A failed tax registration in one location does not hide other employees' data. Block affected live duties with explicit owner and provider deadline. Do not omit a worker to make a run appear ready. Suspension prevents discretionary outgoing operations while preserving access to submitted history, bank returns, due filing work and escalation. Closure requires offboarding plan, payroll and tax reconciliation, outstanding payment resolution, continuing document delivery, export and retained support ownership.

### Authority matrix

| Principal | Allowed activity | Denied by default |
|---|---|---|
| Owner or authorized signer | setup, mandate, provider authorizations, billing and confirmed policy changes | automatic payroll release merely for owning the workspace |
| Payroll preparer | assigned compensation, approved time, input edits, provider previews and repairs | final signature on own preparation |
| Payroll approver | full reviewed run, funding deadline and independent submission authority | altering the approved snapshot |
| People administrator | employment terms, policies, onboarding and exit | bank token access and unrestricted tax forms |
| Benefits administrator | plan, coverage, carrier reconciliation and authorized evidence | unrelated pay and performance details |
| Manager | assigned team's time, leave, hiring feedback and shared goals | tax identifiers, medical attachments and protected deductions |
| Accountant | scoped journals, aggregate payroll and filing evidence with explicit extension | altering employment or signing payment |
| Worker or contractor | own tasks, elections, masked destination and released documents | peer records or internal deliberation |
| Auditor | approved evidence classes in finite date scope | mutation or implicit personal data export |
| Firm operator | explicit client grants per employer, expiry and purpose | inherited access to all firm clients |

Intersect employer, action, assignment relationship, data category and time. An explicit denial prevails over combined grants. No actor can confirm their own role elevation, payout-destination verification or prepared financial proposal. For payroll containing an approver as an employee, require an independent reviewer for that person's compensation, destination or extraordinary payment changes before the batch can proceed. Log represented principal and delegate. Delegation lasts at most the specified interval, is one hop and cannot evade conflict checks. Missing eligible signer creates a staffed escalation, never approval by timeout.

Invitations bind verified address, target role, employer and expiry 72 hours after issue. Redeem once. Resending invalidates the old invitation. Privileged changes require verification in the preceding five minutes and an independent eligible approver. Bootstrap first owner and approver through verified setup. Unsupported staffing remains in preview mode with option to invite a qualified firm reviewer. Prevent removal of last recovery contacts.

Directory changes preview role expansion, orphaned tasks, manager cycles and inactive assignments. Reject cycles. Termination revokes company access and outstanding invitations immediately at effective time. Reassign open approvals and preserve former-worker document access through separately verified individual credentials. A person whose work email is unavailable must have a recovery route that does not require employer inbox access.

### Subscription and firm operations

Maintain plan, licensed capabilities, billing basis, price quote, renewal date and invoice state independently from wages. A proposal shows billable-worker rules, billed service month, unit counts and prorations returned by billing provider. Only authorized owner accepts a plan change. Track trial, active, billing attention, restricted and ended. Payment failures open billing support with explicit affected capabilities. Never debit employee payroll or hide required documents to collect a subscription balance. A firm can request client access, see invitation state, assign staff within granted scope and relinquish access with an export receipt and unresolved task handover.
