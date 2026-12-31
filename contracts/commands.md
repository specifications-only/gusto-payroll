---
id: contracts.commands
domain: contracts
depends_on: [operations.service]
produces: [typed business action catalog, actor guards, write boundaries, repair states]
---
# Business action catalog

The [command envelope](boundaries.md) applies to every mutation. Tables identify fields in addition to the envelope, not transport endpoints. IDs reference scoped records under the [record model](records.md). A named snapshot input always means immutable version plus explicit server-issued selection identity, never merely a client-visible value. Money inputs include currency and unit convention. The guard is evaluated again at commitment after authorization and locking. A command that asks a provider to act returns an operation reference with no invented evidence of completion.

Every successful result includes subject, revision, committed sequence, visible status, affected dependent IDs, named event and the next permitted actions. Every refusal includes the first applicable stable reason category, authorized affected fields and available resolution. For sensitive resources report only that an eligible administrator must intervene. Never send a restricted role a raw provider diagnosis. Machine actions use the same controls as a person, constrained by an approved automation or connector grant.

## Employer, client and identity

| Action | Actor and inputs | Guard and atomic result | Recovery |
|---|---|---|---|
| Create employer | owner, workspace, display profile, zone, jurisdiction, currency, provider selection | verified group membership and available employer identity. Create draft, checklists and authorized signer task | compare apparent duplicate with owner before creating a second registration |
| Request firm access | firm principal, target employer invitation, purpose, service interval and requested capabilities | match invitation to verified firm. Record requested grants only | expired invitation returns to company owner, no inferred affiliation |
| Grant client access | employer owner, requested firm, scope matrix, staff limitations, termination instant | approved reciprocal relationship and no unbounded delegated privilege. Issue effective grant | show unresolved roles or narrow scope before resubmission |
| End client engagement | owner or firm principal, client, replacement duty owners, final access date | all open payroll, filing and notice tasks assigned or escalated. Close future grants | identify stranded obligations and prevent premature handoff |
| Submit legal profile | authorized signer, business identity vault reference, entity type, headquarters, jurisdiction and contact tokens | validate supported entity and profile version, request restricted provider case | return only authorized missing-field paths, retain prior active identity |
| Confirm registration | verified provider or independent reviewer, case, effective interval, authority and proof | matching employer and purpose, no contradictory overlapping authorizations. Record effective registration | route duplicate agency references to case review |
| Add establishment | people administrator, address evidence, local zone, jurisdiction evidence, planned first service date | approved location validation, affected roster comparison and new coverage tasks | allow correction before using the location on payroll |
| Replace funding account | authorized signer, hosted bank reference, verification proof, scope and effective date | fresh assurance, distinct verifier and impact plan. Stage new mandate without replacing sent instructions | pause unsent affected instructions and reverify |
| Revoke mandate | authorized signer, mandate, effective time, cause | immediately prohibit new execution through revoked source and raise affected deadline tasks | identify provider-accepted operations needing separate intervention |
| Activate capability | owner and designated reviewer, capability, readiness receipt, effective instant | all mandatory source gates current. Publish scoped capability version | list failing gate owners without exposing restricted evidence |
| Invite user | administrator, verified contact, intended grant, employer, invitation purpose | unique live invite in scope or approved replacement. Create one-time access flow | resend with prior generation invalidation |
| Accept invitation | verified subject, invite token, required assurance | same contact and current purpose before expiry. Bind membership or pending elevation | wrong person must switch identity, expired invite cannot be revived |
| Amend membership | authorized administrator, before and after scope, approvers, change instant | retain recovery capability, prevent manager cycles and privileged self-elevation. Publish effective intervals | preview stranded tasks and request independent signer |
| Suspend account | identity provider or administrator, membership, incident reason and effective instant | verified source. Revoke sessions, queued grants and unresolved disclosure links | recover by independent verification and new activation, never restore unreviewed privileges |
| Request disclosure | authorized viewer, object version, purpose and rendition | permission checked against current relationship and data category. Issue one short-lived access handle | expired handle follows fresh authorization, never reuse an old download permission |

## Recruiting and worker changes

| Action | Actor and inputs | Guard and atomic result | Recovery |
|---|---|---|---|
| Propose opening | hiring lead, role, location, band, openings, required approvals and closing window | valid assigned reviewers and effective location. Save requisition proposal | unstaffed approval route returns named staffing gap |
| Publish job | recruiter, approved opening, applicant-facing content, fields and candidate notice | approval binds published terms, open headcount positive. Issue public listing revision | changed compensation returns for approval |
| Submit application | applicant, listing version, answers, contact verification, attachments and consent | listing open and scanned evidence. Create applicant record and acknowledgement | conflicting submissions preserve both declared identities until reviewed |
| Move applicant | recruiter, current and requested stage, reason and reviewer assignment | allowed transition and prerequisites. Append stage movement and downstream tasks | rejected or withdrawn case requires authorized reopening or a new application |
| Book interview | coordinator, applicant, panel, interval, zone, rubric and contact delivery | active panel and no unresolved conflicting interviews. Reserve slots and schedule notices | present next eligible slots, never overwrite calendars |
| Submit evaluation | assigned panelist, rubric version, anchored ratings and evidence | current assignment, no recusal, open collection. Seal reviewer submission | changed rubric requires explicit draft translation or restart |
| Issue offer | recruiter, approved employment terms, template, signers and expiry | exact approved band or exception and available position. Record immutable issued rendition | revoke superseded offer before replacing terms |
| Decide offer | authorized candidate, active offer, exact rendition, accept or decline, signer proof | no revocation, unexpired and right actor. On acceptance create one onboarding case and fill one authorized opening | if an offer was invalidated, explain current status without substituting terms |
| Open employment | people administrator, verified person, signed agreement, classification, start, worksite, pay group and supervisor | distinct service episode and active predecessor decisions. Add employment and task set | a duplicate person match requires verified reconciliation |
| Create assignment | people administrator, employment, job, location, effective dates, compensation basis, rate and cost weights | complete service and approved compensation coverage. Add effective assignment with dated time and payroll impact | invalid coverage returns gaps and conflicting jobs |
| Propose change | authorized specialist, prior terms, new effective section, reason and supporting document | valid boundaries and comparison across payroll, time and benefit consumers. Save plan only | preview retroactive corrections and frozen dependencies |
| Confirm change | independent reviewer, exact impact plan and effective date | no changed dependencies. Split terms, invalidate unsubmitted snapshots and create committed-run cases | regenerate the difference on conflict |
| Submit task | task owner, assignment, evidence, claimed effective date | predecessor gates complete and proof matches required category. Record reviewed or pending outcome | rejected evidence retains typed repair task |
| Complete signature | authorized provider, envelope ID, signer, exact document version, evidence and instant | matching live rendition and signer order. Record signature independently from task acceptance | conflicting renditions enter restricted investigation |
| Initiate separation | authorized people lead, service end, pay deadline evidence, revocation and handoff plan | current service interval, reviewed coverage and complete handoff ownership. Create final payment tasks | changed last day regenerates exposure before irreversible acts |
| Complete separation | scheduler, effective separation, roster changes, responsibilities | exact service end reached under trusted clock. End internal access and future assignment, retain outstanding pay duties | preserve employee recovery even if directory disconnect fails |
| Rehire | people administrator, verified person and new terms, prior service links, applicable balance treatment | no accidental duplicate active employment. Create fresh effective service and required onboarding | prior bank or staff membership cannot be reused without fresh eligibility |

## Scheduling, time and absences

| Action | Actor and inputs | Guard and atomic result | Recovery |
|---|---|---|---|
| Publish schedule | manager, site and interval, shift set, approval and prior version | valid schedule references, no blocking overlaps. Publish shift occurrences and notices | return conflicts by person and local interval |
| Request coverage | worker, shift, acceptable replacement or open invitation, reason and expiry | current assignee and shift not completed. Create coverage request | show replacement eligibility without private leave details |
| Confirm transfer | supervisor, request, exact old and proposed assignments | no intervening assignment change, coverage and role checks pass. Swap atomically | leave original assignments intact on conflict |
| Record punch | worker, authenticated device, event identity, source sequence, UTC instant, offset, assignment, kind and optional site proof | accept exact immutable input once. Apply valid transition or record unresolved event without inventing time | inconsistent sequence opens correction case while preserving observations |
| Propose correction | worker or time specialist, source IDs, replacement interval, evidence, reason | current relationship or authorized former-worker case. Create old/new comparison | reconstruct affected contiguous interval from adjacent verified off states |
| Approve correction | independent supervisor, comparison, signed decision | exact source generation. Replace normalized interval, invalidate approvals or generate paid delta | a later payroll lock redirects to correction workflow |
| Submit timecard | employee or authorized import, work interval, exact segment IDs, attestations | full coverage of claimed period with explicit exceptions. Freeze submission | unresolved open punches require review before approval |
| Review timecard | assigned approver, timecard submission, accept or return and field reasons | no conflict or unresolved mandatory issue. Create approved source claims | returned segment references remain available for repair |
| Enroll in leave plan | authorized administrator, plan version, employment, opening lot evidence and effective date | specialist-reviewed service eligibility and no incompatible overlap. Create dated enrollment | compare prior plan disposition and pending requests |
| Accrue leave | scheduler, approved earning segments, rate, cap and opening remainder | unconsumed earning interval. Post new lot, withheld amount and remainder | conflict recalculates from authoritative earlier lot |
| Request absence | worker, enrollment, requested intervals, category and optional evidence token | valid working intervals. Create projected day-by-day effect and manager task | missing schedule prompts confirmed duration request |
| Approve absence | named approver, request version, verified calendar and projected ledger | no overlaps, available or explicitly contingent coverage. Reserve precise lots | refresh failed date and maximum eligible duration |
| Cancel absence | worker or manager, request and exact canceled intervals, reason | consent and status permit. Release unconsumed reservation or open pay correction | return only still-reversible units to eligible lots |
| Consume absence | scheduler or supervisor, approved interval, observed time and applicable pay treatment | no conflicting worked interval. Exchange reserved amount for consumption and leave input | preserve both claims until overlap resolved |
| Carry or expire | scheduler, plan year, cutoff, affected lots and policy | one rollover per plan, enrollment and period. Post paired transfer or explicit expiry | a late amendment produces a corrective entry, never a second rollover |

## Benefits and compensation inputs

| Action | Actor and inputs | Guard and atomic result | Recovery |
|---|---|---|---|
| Publish benefit | benefits administrator and independent reviewer, plan, tier schedule, eligibility, provider mapping and dates | all required treatments approved. Publish enrollment invitations for eligible workers | resolve unsupported coverage group before publication |
| Submit event | worker, enrollment or life event, event date, dependent changes and evidence | active verified identity and supported event type. Record restricted case | out-of-window events become specialist review |
| Elect or waive | worker, option, covered dependents, contribution authorization, signed evidence | verified enrollment window and valid cost comparison. Freeze election | changed carrier quote requires deliberate review |
| Confirm coverage | provider or specialist, election version, enrollment reference, exact persons and dates | matching evidence and no duplicate coverage commitment. Activate schedule and correction tasks | partial confirmation remains partial, not whole household acceptance |
| Add earning | preparer, source evidence, employment, earned period, component, amount or quantity-rate basis, prior-paid status | approved source and no consumed coverage. Add input revision with trace | unsupported component requires mapping review |
| Enter withholding order | restricted specialist, order proof, priority, authority, dates, uncollected balance and payee | verified authority and provider capability. Store restricted directive and validation operation | conflicting instructions suspend automated allocation |
| Record benefit bill | specialist, provider invoice, enrollment allocations, coverage period, signed adjustments | unique source and reconciled totals. Create payable or exception | retain unmapped lines instead of posting to arbitrary workers |
| Correct plan deduction | authorized specialist, original component, carrier evidence and prior collected amounts | supported direction and approved schedule. Create adjustment and review case | never use an unreviewed future paycheck to settle a shortfall |

## Payroll and disbursements

| Action | Actor and inputs | Guard and atomic result | Recovery |
|---|---|---|---|
| Publish pay group | authorized owner, schedule options, bank calendar, projected occurrences and assignments | exact preview coverage and cutoff checks. Publish current version and calendar | resolve invalid month-end or split schedule before activation |
| Accept historical file | authorized migration lead, source manifest, mapping revision, reconciliation and signoff | no overlap with live effect. Record historical statements, opening balances and external duties | reimport changed rows through reviewed correction |
| Create run | preparer or scheduler, occurrence or special reason, pay date, covered workers, employer and group | unique regular occurrence or approved special purpose. Open draft with source expectations | return existing run on exact occurrence collision |
| Prepare | preparer, run version, roster and requested provider capabilities | signed connection usable. Record immutable preparation operation and generation | provider blocker opens source-specific repair |
| Refresh roster | preparer, prepared generation, explicit additions or exclusions and reviewed reasons | no missing active worker silently excluded. Record roster difference and input locks | reject paid worker removal or unexplained gap |
| Save worksheet | preparer, affected statement IDs, field patches, source versions and assumption acknowledgements | editable generation, permissible data origin. Replace inputs and invalidate active calculation | report field conflicts without erasing independent edits |
| Calculate | preparer, exact manifest and calculation scope | all mandatory data available. Persist asynchronous calculation generation | rejected calculation produces issue queue, missing result remains pending |
| Accept provider result | authenticated connection, generation, complete trace, roster, totals, funding and deadlines | matching current generation and balanced identities. Set reviewable | stale result becomes historical comparison, no approval path |
| Request review | preparer, calculation version and resolved issue evidence | material exceptions resolved or routed to required reviewers. Freeze review packet | return unstaffed or disallowed stage |
| Sign payroll | authorized approver, exact packet, funding comparison, displayed totals, decision and verification | current reviewer set and no self-preparation. Record signature. Final quorum reserves funds and source claims | after material change require new signatures |
| Execute payroll | authorized releaser or bounded mandate, approved snapshot, execution window and expected provider reference | valid funding, provider readiness, current terms and time. Commit dispatch operation with unique external key | missed deadline requires reviewed new terms or method |
| Request cancellation | authorized signer, submitted operation, reason and capability evidence | provider-supported path or local unsent state. Preserve uncertain effects until resolved | accepted processing leads to correction case |
| Apply payroll evidence | authenticated connection, source occurrence, affected workers and execution details | verified employer and operation. Attach facts once per occurrence and reconcile consumed inputs | investigate contradictory or partial status individually |
| Replace unpaid worker item | preparer, confirmed failure, remaining obligation and revised payment direction | no competing reservation or prior payment. Create reviewed replacement for uncovered amount only | unknown predecessor prevents replacement |
| Change destination | worker, hosted account token, verification event, effective date and allocation plan | authorized account change, prior channel notification and affected-run impact. Stage new version | unsupported rail or unknown ownership stays pending |
| Issue check | authorized preparer, uncovered allocation, employer account, check sequence and pay date | approved obligation and unique number. Reserve principal and issue protected document | uncertain printing requires controlled resolution |
| Record cleared check | bank connection or approved reconciler, instrument identity and statement occurrence | exact amount, correct account and no previous application. Apply once | prior stop request and contradictory clearance trigger investigation |
| Confirm return | verified connection, payment application, return ID, amount, fee and cause | confirmed prior principal, within unreversed residual. Reopen only returned coverage | unmatched return routes to suspense |
| Approve correction | independent reviewer, original statements, recalculation, signed deltas and follow-up plan | accurate affected periods and covered liabilities. Create linked adjustment, supplemental pay or recovery review | changed source or amended quarter requires recomputed impact |

## Contractor, reporting and compliance

| Action | Actor and inputs | Guard and atomic result | Recovery |
|---|---|---|---|
| Submit contractor invoice | verified payee, agreement, eligible service inputs, currency and evidence | unique vendor number, allowed units and no repeated service. Request business approval | uncertain duplicates require explicit comparison |
| Schedule contractor payout | preparer, approved invoice, beneficiary, funding, quote and date | supported jurisdiction, valid quote and independent approval. Reserve obligation | revised quote returns to reviewer |
| Record external payment | authorized reviewer, payee, proof, unique reference, date, components | no active local equivalent effect. Apply once as external and classify reporting | duplicate identity opens reconciliation without new transfer |
| Approve deposit | authorized signer, exact obligation coverage and due account, provider schedule | authoritative liability and no existing covered deposit. Reserve remittance | compare partial prior remittances and adjust remaining |
| Submit return | authorized signer, immutable form, assigned party, period and signer evidence | matching figures and authority, no prior accepted same version. Start submission | rejected package remains preserved and repairable |
| Resolve notice | assigned specialist, original notice, response and authoritative outcome | verified outcome and no unresolved required action. Close case or open adjustment | disputed status cannot create a wage deduction automatically |
| Deliver statement | authorized system, released document and eligible channel | current consent and verified recipient. Create per-document delivery attempt | preserve portal access during alternate delivery |
| Export register | accountant, approved period, target representation and mapping version | balanced entry set and no prior conflicting export. Create per-entry operations | ambiguous remote receipt resolved by original key |
| Lock reconciliation | independent reviewer, scoped bank lines, exact allocation and balance proof | zero unexplained residual and current statement generation. Freeze allocation set | updated feed forces preview refresh |
| Close reporting period | controller, reconciled snapshot and documented carry items | complete eligible proofs and no unexplained suspense. Issue immutable snapshot | late facts post linked corrections |
| Open recovery incident | authorized operator, affected scope, provider cases, deadline and assigned owners | current incident permissions. Pause affected execution only | resolution requires independent confirmation and verified balances |

## Compound actions

A command acting on a run is atomic over local roster, approval and reservation changes. Submission outcomes may be partial because external execution is outside that boundary. A bulk action on independent records uses a parent selection receipt and one child ID per requested record. Preserve successes, refusals, stale items and unresolved effects separately. A user updating the same filtered list later receives a new selection identity. Sorting, loading a new page or receiving an event cannot silently expand a signed bulk command.

If a user saves multiple worksheet cells, group patches by statement. Validate all changes to one statement together and retain rejected cells in the editor. Do not present a new total until recalculation succeeds. Draft editing never shares its command key with payroll execution. A password or provider reauthentication challenge does not change the signed business content. If a challenge spans a material edit, abandon authorization and show the updated packet.
