---
id: finance.tax
domain: finance
depends_on: [payroll.contractors]
produces: [tax lifecycle, deposits, filing reconciliation and year-end]
---
# Tax operations and annual reporting

The processor or authorized specialist determines applicable authorities, registrations, taxable treatment, rates, calendar obligations and form versions. This suite specifies evidence, computation boundaries and review. No synthetic example defines a live legal rule. See [research references](../comparative.md) and require current, jurisdiction-specific activation evidence.

## Jurisdiction coverage

Maintain an effective registration per employer, authority, account purpose, filing frequency and worksite where applicable. Fields include authority ID, restricted account token, active dates, rate notice reference, electronic filing permission, responsible party, renewal and required document types. Keep pending application, agency-assigned account and confirmed filing authority separate. An employer may have prior registrations outside provider responsibility. Never infer account activation from a successfully validated address.

Build a coverage matrix from each worker's home and worksite history, actual work segments, remote locations, effective elections and payroll dates. Send changes to the provider. Show expected jurisdiction set and actual authoritative result, unresolved registrations and effective date mismatches. Route reciprocal or multiple-state determination to specialist review. A tax profile change is visible to the worker and payroll specialist only. Preserve former versions for historical calculation. Re-entry of sensitive fields uses hosted forms.

A tax rule artifact is identified by provider version, authority, program, calendar period, effective interval, publication reference and checksum. Record authority-approved inclusion rules, rate precision and rounding stage when available. Freeze a validated release into every committed run. Preview a rule update against a selected approved baseline before enabling. Recalculate pending runs whose underlying rule changed. Open impact assessment for already reported periods.

## Obligations and deposits

Create an obligation slice for each statement component with authority, liability account, wage base, payer side, recognized amount, applicable due date, collector and period. A provider-collected employer debit is evidence of funding only. Preserve explicit agency remittance and posting status. A processor-funded tax obligation can remain pending after employee checks clear.

| Stage | Required evidence | If blocked |
|---|---|---|
| projected | live preview and tax basis | obtain missing rule or profile |
| accrued | committed register and exact component | reconcile employee and employer halves |
| funding reserved | schedule, source and amount | review mandate, timing or account failure |
| submitted | external deposit reference and agency details | retain uncertainty, compare provider statement |
| accepted or posted | authoritative confirmation and applied amount | allocate difference to open liability or overpayment review |
| adjusted | linked notice, refund or approved correction | preserve original filing and revised balance |

Let liability be sum of recognized components and authorized increases minus credits. Unapplied deposits and prior overpayments remain separate until explicitly allocated. Open amount = liability − applied confirmed deposits. Reserve unsettled deposits independently to prevent duplicate payment. A negative liability is a credit case, never an instruction to originate a negative deposit. Allocate a combined deposit with a matrix over authorities and periods. Each row must reconcile to the confirmed payment, each column no greater than its open liability absent explicit agency credit evidence.

## Returns and notices

A filing task binds employer, authority, form family and revision, reporting period, due instant, authoritative preparer, signer, predecessor and submission channel. Build a manifest of contributing statement and adjustment IDs. Draft → reconciled → awaiting authorized signature → submitted → accepted or rejected. Store evidence of transmission separately from acknowledgement and acceptance. A successful upload alone is insufficient. Rejected filings expose provider diagnostics and owner deadline, preserve original and issue a corrected version. External filings require independent documentary evidence and an explicit responsible party. Do not submit again through a different route.

Notice inbox accepts designated mailbox and protected upload. Extract employer, agency, period, response date, requested action, amount and reference for human confirmation. Archive duplicate copies by authority and normalized reference. Assign severity, responsible specialist and backup. A proposed amount does not become an obligation until independently verified. Track outreach, response package, delivery and agency resolution. Alert on approaching dates even when payroll has been suspended. Close only with resolution or reviewed transfer of responsibility.

## Annual checklist

1. Reconcile roster, accepted history, employee and contractor identifiers, addresses, elections and every live or voided statement. Include former workers. Verify provider eligibility for each document family.
2. Compare per-worker year totals, authority totals, filed returns, deposits and employer books. Show original, amended and effective totals with differences. Every discrepancy has a source breakdown and owner. Never transfer an employee discrepancy to another person's line.
3. Produce preview documents such as wage or contractor statements only through approved providers or authoritative templates with signoff. Expose draft watermark, review issues, consent and delivery channel. Pin reporting-year version independently from current app version.
4. Submit approved filing package once, follow acknowledgements, repair rejected records and preserve accepted ones. For employee delivery record availability, notification, download or authorized paper handling separately.
5. A corrected identity, wage or tax amount creates a linked amendment and replacement statement. Superseded copies remain clearly labeled under authorized access. Notify recipients and preserve evidence of new delivery. Track unresolved items after annual close, maintaining read access and a controlled amendment route.

In a synthetic reconciliation, worker withholding 12000 and employer component 7500 create liability 19500. A deposit of 19000 leaves 500 open. Provider acceptance of a return for 19500 cannot clear that 500. A verified amended liability reduction of 300 leaves 200. A further accepted payment of 200 closes the deposit side while the amendment remains independently tracked.
