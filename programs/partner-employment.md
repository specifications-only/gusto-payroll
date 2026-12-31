---
id: programs.partner-employment
domain: programs
depends_on: [payroll.contractors, people.lifecycle, finance.books]
produces: [partner employment cases, country capability discovery, payroll input handoff, partner billing controls]
---

# Employment through a contracted partner

Extend the [international workflow](../payroll/contractors.md) for an employer working with a provider that administers employment in the selected country. A coordinator compares a proposed arrangement, collects approved inputs and follows provider confirmation. The person receiving the offer can inspect the identity of the employing party and the source of their tasks. The product does not determine whether a jurisdiction permits the arrangement, classify someone for tax purposes, calculate local statutory amounts or guarantee a start date.

## Service boundary

A case has a commissioning employer and a separately identified employing party. The commissioning employer's workforce view may include the person after a permitted status is confirmed. That organization is not automatically the local wage-paying authority. Model the partner agreement, worker agreement, payroll input, partner invoice and actual employee payment as separate records. Do not represent an employee working through a partner as an ordinary domestic employee paid by the same payroll run.

The partner adapter must expose an approved service catalog or return a referral-only capability. A descriptive country listing is not sufficient to authorize an engagement. Require confirmation for the commissioning employer, intended country and work location, role, supported service, provider entity and relevant currency. Treat any restriction, local review obligation, identity verification, work eligibility determination or notice requirement as an external decision. Store only the permitted outcome, deadline, evidence handle and responsible authority.

| Capability | When present | When absent or unknown |
|---|---|---|
| Indicative cost | show a dated estimate and covered assumptions | request assisted quote |
| Binding offer terms | capture exact provider version and expiry | manual specialist review, no automated offer |
| Worker identity verification | direct worker to protected partner surface | show pending or unavailable, no improvised ordinary upload |
| Signature workflow | preserve agreement version and completion evidence | require independent verified confirmation |
| Payroll inputs | submit allowed classes under the partner calendar | provide approved export or named handoff with acknowledgment |
| Pay statement access | scoped direct view or approved deep link | identify issuing partner and contact route |
| Invoice line detail | reconcile by case, period and component | keep unsupported amounts unallocated pending evidence |
| Exit handling | partner case and confirmed status | named specialist handoff with ongoing obligations tracked |

A provider connection binds its own tenant and operating entity. A delegated firm user must have access to the exact commissioning employer as well as the requested partner operation. Reconnecting a different partner account does not move workers, invoice history or active operations. A worker who changes country needs a new capability review. Selecting another country cannot be used to bypass an unavailable service.

## Case and document records

A case stores internal ID, commissioning employer, project or department, proposed worker reference, provider company binding, service jurisdiction, provider case ID when known, state, current owner, estimate revision, approved terms, proposed and confirmed start dates, partner status, input calendar, linked agreements and unresolved decisions. Track effective time separately from observation and recording time. A worksite, citizenship, payment currency and display language are different fields. Never infer one from another.

Keep each version of job title, location reference, hours basis, compensation amount and interval, intended currency, planned start, recurring benefits references, discretionary items and notice supplied by the partner. A corrected name or date before issuance invalidates affected forms. A term change after issuance requires a reviewed amendment or replacement, retaining the original acceptance record and current provider disposition. Translated versions identify their source and purpose. Do not assume two localized files have identical legal meaning without the provider's confirmation.

A document request carries type, audience, accepted channel, owner, reason, due instant, subject, required or optional indicator and current result. The employer may need to know only that a requirement is pending or satisfied. Retain protected evidence at the partner where possible. A rejected document returns the partner-provided correction route to the entitled person. A failed direct link is recoverable through a fresh authorized session rather than a general share link.

## Planning and approval

The first meaningful action is a capability and cost review. An administrator selects the hiring employer and location, enters proposed terms and chooses a permissible contract path. Show which fields are requests, which are provider constraints and which are already confirmed. A blocked capability cannot advance to a signed offer merely because the planned start is near. A user can save the draft, request a specialist or cancel without activating a payroll record.

A quote records provider account, prospective employing entity when known, contract version, compensation basis and period, covered dates, native payable amounts, employer charge currency, rational conversion basis, fees, deposit, recurring services, estimated third-party charges, exclusions, expiry and identity of the approving authority. Label each amount estimated, fixed, capped, refundable, conditional or pending. Keep one-time cash requirements separate from recurring employer cost. A provider deposit that may be returned is never silently treated as a repeating wage expense.

For estimates, present amounts as named components instead of deriving local rates from domestic tables. Only sum amounts in the same currency and equivalent time horizon. A monthly estimate cannot be annualized by an unreviewed multiplier if the provider calendar has additional occurrences. When a provider supplies both an indicative range and a maximum authorized value, persist both. A change to any term affecting quote identity prevents submission until the current quote is reviewed. A charge under a prior approved contract does not become invalid solely because new estimates changed.

### Decision trace

A commissioning employer requests a start on a named date. The provider returns conditional service availability, a later earliest confirmed review date and a quote that expires before onboarding is expected to finish. Display the requested and earliest available dates separately. The operator accepts the estimate to continue gathering information. That decision does not accept a different final price or issue an employment offer. When the partner returns final terms, compare every changed component and request approval for that exact version. If the original desired date has passed, obtain the revised date explicitly.

## Onboarding stages

| Stage | Evidence required to leave | Recoverable exception |
|---|---|---|
| Draft | authoritative capability and minimum requested information | unsupported service or missing owner |
| Feasibility | provider case, reviewed fees, expected timeline, permitted terms | clarifications or alternative engagement review |
| Internal approval | employer-approved exact financial and role scope | expired quote or material revision |
| Partner review | verified acceptance or required additional tasks | pending, rejected or referred |
| Worker review | worker-specific summary and required acknowledgment evidence | questions, withdrawal or corrected terms |
| Agreement pending | documented required parties and current agreement revisions | signer changed, version withdrawn or evidence incomplete |
| Start pending | provider confirmation of remaining gates and actual effective start | delayed start, location change or cancellation |
| Active | confirmed engagement and permitted payroll-calendar binding | partner service hold or pending change |
| Ending | reviewed instruction and provider exit case | additional information or revised effective date |
| Ended | partner confirmation and retained downstream obligations | unresolved final invoice, pay evidence or documents |

The partner can require a different ordering of independent tasks. Record a versioned dependency graph and only expose actions whose prerequisites are met. A dashboard percent-complete is tasks satisfied divided by currently required tasks. Display no task count as unknown when the partner has not supplied a complete list. A live active engagement requires explicit partner confirmation independently of a 100% task bar.

Invitation delivery, opening an invitation, viewing an agreement, signing, countersigning and confirming effectiveness are separate facts. A link opened by a mail preview is not acknowledgment. A changed recipient requires a new verified identity path. A partner callback with a stale status can complete a historical event but cannot undo the latest signed-version binding.

## Payroll input windows

The partner calendar declares local civil pay period, submission deadline and time zone, expected decision date, pay date, supported input types, conversion policy and correction rules. Store the exact UTC instant resolved by the partner for each cutoff. Compare the employer's local display separately. A holiday or deadline adjustment creates a new version and reevaluates pending inputs. Never calculate partner submission dates by applying the domestic pay calendar.

An input line has case, occurrence, provider component code, type, service window, currency or time unit, value, supporting evidence, approval, prior partner reference if correcting and expected status. Supported examples can include time, leave observation, approved bonus, expense or salary change. The partner decides applicability and treatment. Keep attendance and expense source coverage distinct from a payroll accounting record. An employee paid through a partner must not also have the same reimbursable amount sent to a domestic payroll just because the employer uses both products.

Seal a batch by partner account, jurisdictional scope, employer, calendar occurrence and supported currency. Validate active case, authorized sender, open window, effective dates, current mapping, exact source references, absence of conflicting submissions and known authority. A successful network call can acknowledge transport while individual rows remain unvalidated. Track accepted, pending, rejected, superseded and returned separately. A rejected row preserves the original request and reason. Correct only that row unless the provider requires a replacement file. For a replacement, identify which exact accepted lines remain active.

A deadline can pass while a provider response is unknown. Freeze the original intent and investigate. Do not submit the amount again as next month's new input. If the partner confirms it missed the processing window, create a referenced late-adjustment case with the proposed target period, proposed treatment and current owner. Show that the expected check has changed only when the partner verifies it. Keep the worker informed through an approved status route without sending confidential details to an unauthorized manager.

## Employer invoice and settlement

A partner invoice has issue date, service interval, contractual account, amount in provider currency, distinct source lines, any converted payment amount, deposit movements, prior credits, fees and payment instructions. Protect it under the commissioning employer's finance authority. A line may identify a specific worker case, an aggregate service charge or an explicit unapplied balance. Match by verified partner reference and interval. A partial invoice cannot establish whether a worker received the correct local pay.

Reconcile in layers. First compare native invoice lines and the invoice total. Then reconcile linked terms, approved inputs and provider explanations. Next compare payment instruction, bank settlement, authorized conversion and credit application. Finally compare any separately authorized employee payment evidence or statement. A variance in one layer cannot be canceled by an unrelated offsetting difference in another. The authorized accounting adapter decides account mapping. Partner-paid obligations cannot be reproduced as domestic withholding or a second salary cash transfer.

### Example with two currencies

The fictional partner charges 300,000 destination minor units for compensation-related costs and 30,000 for additional provider-specified charges. A fixed conversion quote is 11 source minor units per 10 destination minor units. The converted amount is 363,000 source units. An additional source-currency service fee of 12,000 produces 375,000. A one-time deposit of 50,000 brings the approved initial cash requirement to 425,000 source units. The recurring subtotal remains 375,000 for this quoted interval only. The worker statement amount cannot be inferred from these invoice components.

A later invoice shows 377,000 in recurring costs with the same stated conversion and a 2,000 fee variance. The operator can see the exact difference before authorizing payment. If the provider issues a 2,000 credit, link it to the original invoice. Do not also deduct it from another bill. A returned deposit of 50,000 at exit applies to the tracked deposit balance. It cannot be shown as a reduction of the employee's final pay.

## Changes, exit and transfer

A compensation change, team transfer, relocation or adjusted hours creates a change case with intended effective date, owner, provider acknowledgment and agreement impact. Preserve prior terms and affected input periods. A role change within one commercial account may still need a different provider entity. Treat a provider-confirmed entity switch as an explicitly linked predecessor and successor. A suspended case stops new unapproved instructions but keeps unresolved payments, final filings and statement access with their proper authorities.

Exit initiation requests the partner's process. It is distinct from revoking internal tool access or scheduling final compensation. Store requested and confirmed dates separately, tasks, responsible parties, evidence, final-input windows, outstanding leave reconciliation, expense decisions and invoice expectations. The application cannot compute a jurisdiction-specific notice or severance obligation from a generic example. Require an authorized partner determination. Worker-facing status should identify who can answer and what is still pending.

A transition to direct employment creates a separately authorized domestic or other supported engagement. Freeze boundary dates and compare service coverage, reported payments, benefits and unreconciled items. A single person can retain both historical profiles without combining their economic scopes. An expense incurred before cutover but approved later retains the authority selected by the approved transition agreement. Require explicit ownership where unknown. Neither predecessor nor successor may silently consume the same business occurrence.

## Screens

```
International case      Country / worksite      Provider
Proposed start           Earliest review       Confirmed start
Role and pay             Local amount          Quote expiry
Employer cost            Recurring 3,750.00    Deposit 500.00
[Review exclusions]     [Request feasibility] [Save draft]
```

The employer preview compares native and employer currencies without inventing a combined total. A stale quote disables submit and offers a component comparison. A missing location capability offers referral. A provider change returns to capability lookup. A hiring manager sees progress and authorized role information, not bank or personal documents.

```
Worker onboarding        Employing party      Partner contact
Review summary           Version 3            Open comparison
Identity check           Pending at provider  Continue securely
Agreement                Waiting for countersignature
Start date               Not confirmed        Ask a question
```

Show the worker's service issuer, accepted language options, next task and pending actions owned by others. Expired sessions require verified return. An earlier signed document remains read-only with a superseded label. Empty documents distinguish none issued from unavailable provider service. An ended case retains only approved statement and support access.

```
Partner inputs      Period v        Local cutoff / My time
Case      Component       Submitted     Accepted   Action
Kai       Bonus           250.00        pending    Inspect
Ren       Expense         100.00        rejected   Correct
[Preview batch] [Submit eligible] [View prior receipts]

Billing     Estimate    Invoice     Payment     Deposit
Partner A   3,750.00    3,770.00    on hold     500.00
[Explain variance] [Link credit] [Review funding]
```

Toggle by period and case. A missing acknowledgment remains pending with original intent, next lookup and escalation. The finance view shows line totals, unmatched rows, currencies, conversion source, confirmed cash and remaining amount. A paid invoice cannot implicitly mark every member statement delivered. Closing a case lists surviving payments and named follow-up owners.

## Verification

Generate a case with distinct requested and accepted start dates, a late corrected term and a missing worker acknowledgment. A 100% completion flag without provider activation cannot make it active. Repeat a signature notification and verify one effective agreement. Change the agreement after an earlier signature and check that the old signature cannot authorize the new version.

Submit two input rows, one accepted and one rejected. Drop the response, then deliver both observations in reverse order with a duplicate accepted row. A retry can target only the proven unaccepted item under the provider contract. Move the cutoff earlier and require explicit late handling. Confirm no duplicate domestic cash item exists. Reconcile the worked invoice example, an unmatched charge and an independent deposit refund. Verify per-currency identities and absence of a synthetic worker net.

Prove each confirmed input maps to one applicable submitting authority and source coverage interval. A change of location or case generation invalidates all incompatible future approvals. A provider-accepted external fact remains in the original case. Under fair polling a pending case gains a provider outcome or reaches an assigned escalation. A pending clinical, immigration, employment or financial determination cannot be manufactured locally to satisfy a progress target.
