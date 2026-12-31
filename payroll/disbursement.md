---
id: payroll.disbursement
domain: payroll
depends_on: [payroll.runs]
produces: [destination controls, funding, payment returns and check register]
---
# Funding and delivery

Represent employer collection, employee payout, tax remittance, vendor remittance and fee as separate economic objects. Each has an immutable principal, currency, due scope, funding party, destination token version, external source, purpose, schedule and allocation list. Domain actions reference provider tokens. Do not collect unmasked banking details in ordinary product forms or logs.

## Employee destination

A worker starts a provider-hosted enrollment after recent verification. Record masked institution, account suffix, routing capability, ownership evidence, provider token, observed verification and effective date. Proposed destination → verification pending → verified → approved for use, rejected or suspended. Notify the existing verified channel independently on any change. A recently changed account requires independent review before payroll release. Keep the prior version through already transmitted instructions. Never redirect an in-flight deposit by editing a profile. If the new token is not ready, offer only explicitly authorized alternatives with confirmed worker delivery instructions.

An allocation plan supports one residual destination and up to an approved provider maximum of additional fixed or percentage destinations. Validate distinct active token versions and compatible rails. Apply fixed amounts in explicit order against net, then percentage shares of the remaining amount, then residual. For percentages summing below 100%, add a residual share to reach one million millionths and use largest remainder by stable line ID for the whole remainder set. Any fixed demand exceeding net blocks or follows an explicitly signed partial allocation rule. Never silently truncate an account. If an instruction rounds to zero, preserve the allocation explanation and do not issue a zero-value transfer.

Example net 148000, fixed 28000 check, 25% of residual to savings and remainder to checking produces 28000, 30000 and 90000. A contract disallowing mixed physical and electronic methods blocks that plan and requires a compatible replacement. Right before dispatch compare every token version to confirmed state.

## Employer funding

Store provider balance and as-of time, local obligations, outstanding operations not yet reflected, authorized buffer and verified draw limits. Estimated headroom equals available balance minus unreflected reserved debits minus buffer. Never double subtract a reflected draw or count pending inbound credits. Refresh at approval and release. If the product cannot observe balance, require provider-specific funding readiness evidence and visible unknown status. Never render unknown as sufficient cash.

The funding preview separates processor debit by source and date, manual checks, directly paid benefits, fees, agency amounts and prior-paid earnings. For each component split by payment party and ensure coverage equals the liability. The same liability cannot be marked processor-funded and manually payable for its full amount. Require independently confirmed resolution of duplicate obligations or schedule conflict.

| Instruction status | Monetary treatment | Permitted next step |
|---|---|---|
| proposed | no active transfer | validate source and allocation |
| approved | reserve source and unpaid obligation | cancel locally or dispatch after checks |
| sent or unknown | retain reservation | status lookup, supported cancellation or escalation |
| accepted | track provider reference and expected settlement | await confirmation, do not resend |
| settled | exchange reservation for payment application | reconcile feed and issue receipt |
| failed with no effect | release unused reservations | verify corrected destination and create fresh authorized replacement |
| returned | restore returned principal only, record separate fee | investigate and reissue approved residual |

For liability L after authorized adjustments, net paid P equals cumulative settled principal minus linked returns. Outstanding reservations R cover unresolved transfers. New instruction x requires 0 < x ≤ L−P−R at commit. Extra bank amounts route to suspense rather than overapplying a liability. A return cannot exceed original payment less earlier returns. An ambiguous partial return without worker mapping blocks reissue until independently allocated. No transfer failure alone cancels wages, tax or benefit recognition.

## Physical checks

Maintain employer and account check-number namespace. Allocate number at committed issue, never on preview. Print or export authorized check in a protected session. Track issued, printed, handed over or mailed with evidence, cleared, stop requested, stop confirmed, voided and replacement reference. Printing failure preserves the assigned number. Record every additional copy, stamp nonnegotiable copies for records and use issuer-approved controls for a lost original. Never automatically reprint a negotiable check after an uncertain spool result. Require proof of invalidation or confirmed stop before replacing. Cleared while stop pending routes to reconciliation, no duplicate payment.

Treat an external manual check as a reported event with employee, amount, date, unique instrument, independent confirmation and payment evidence. Associate the bank movement later without creating another payroll. An unclaimed or undeliverable payment remains an explicit unresolved liability with responsible administrator, follow-up date and jurisdiction-specific provider guidance.

### Returned employer debit

On a failed employer draw, inspect each provider obligation separately. A provider may have already funded workers. Preserve confirmed payouts, create funding shortfall and replacement collection review, suspend automatic submissions and show the affected deadline. Never ask the employer to send a second set of worker wages merely because collection failed. Link all retry fees, bank evidence and provider case. Resume automation only after provider clearance and reconciled obligations.
