---
id: payroll.contractors
domain: payroll
depends_on: [payroll.disbursement]
produces: [contractor onboarding, invoices, payouts and reporting]
---
# Contractor and cross-border workflows

Use reviewed contractor classification and service agreement independent of employee payroll. A contractor may be an individual or a business with an authorized contact. Store verified identity token, service jurisdiction, legal payee, tax documentation status, agreement dates, currency, rate schedule, invoice terms, payout capability and effective destination. Separate provider profile from a prior or simultaneous employee record. Detect ambiguous duplicate engagements for specialist review.

Invite the contact to a restricted portal. Verify address and issue one-time link with 72-hour expiry. Permit agreement review, upload, required tax profile completion through hosted provider, payout registration and invoice submission. Track outstanding documents and provider approval. A contractor-only company still requires employer identity, funding authority, signed payment consent and reporting setup. Do not create employee pay schedules for contractors.

## Service claims

Invoice fields include issuer, original invoice number as text, service dates, units, role, rate, approved fixed work, approved expenses, payment currency, contractual milestones, tax classification reference, due date and evidence. Match uniqueness by employer, contractor and normalized invoice number. Normalization trims and case-folds without removing significant leading zeros. Flag repeated period, amount, receipt and external ID. Reject manual claims overlapping already-paid imported hours. A contractor may submit hours or invoices, with explicit source coverage preventing both charging the same service.

Draft → submitted → engagement owner validation → payment approval → scheduled → processing → paid. Return incorrect invoices with line reasons. Approved terms or bank changes require renewed review. Credit notes reverse only referenced eligible amounts. Keep service fee and expense reimbursement separate for reporting. A recurring fixed fee creates one proposal per contract occurrence and rechecks engagement status. An expired contract blocks new work authorization but leaves previously earned obligations visible.

Contractor payment batches group by currency, source, rail and date. Each payee keeps a separate outcome, stable operation reference, allocation and remittance. Apply [payment safeguards](disbursement.md). A successful batch envelope is not sufficient to mark individual payouts paid. Confirmed external payment requires unique evidence, prevents a new transfer and contributes only as directed to reporting.

## International boundary

Enable international contractor payment only when the provider explicitly supports both locations, payee type, purpose, currency and documents. Quote records source and destination amounts in their native units, rational rate, included and excluded fees, recipient estimate, expiration and delivery window. Let the preparer lock either source cost or destination receipt, never both unless guaranteed by provider. Any expired or changed quote returns to review. Reconcile actual bank debit, delivered amount, fees and realized difference. Provider reviews are visible as pending or additional information requested. A compliance hold cannot be bypassed by changing a label.

International employment through a contracted employer-of-record is a separate case with employing-party identity, agreement, estimated employer cost, currency, onboarding, provider payroll calendar, benefits and termination handoff. Store provider statements and invoice evidence. Do not run domestic withholding or create a duplicate local wage payment for the same period. Unsupported geography offers provider referral or explicit unsupported status.

At year-end reconcile recognized contractor payments, externally paid records, adjustments and excluded categories to provider reporting totals. Display document readiness, corrections, delivery evidence and unresolved classification issues. Filing requirements and form selections come from reviewed rules, never a universal hard-coded payment threshold.
