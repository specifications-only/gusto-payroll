---
id: finance.books
domain: finance
depends_on: [finance.tax]
produces: [payroll journals, accounting exports, reports and close]
---
# Accounting and reports

Use a balanced, append-only subledger per employer. Entry contains unique source fact and posting role, accounting date, economic interval, payroll occurrence, mapping version, currency, employee detail token where authorized, lines and referenced reversal. Each leg is a positive integer debit or credit to a mapped account with department, job, worksite and project dimensions. Suppress zero legs. Debits equal credits exactly. A locked period receives a current open-period adjustment retaining original economic date, subject to reviewed accounting policy.

### Recognition and settlement

For the [statement model](../payroll/calculation.md), debit payable wage expense W, reimbursed expense or approved clearing R, employer tax expense H and employer benefit expense B. Credit employee net payable, worker tax payable T, employee deduction liabilities D, garnishment payable G, employer tax payable H and employer contribution payable B. Use separate liabilities per remittance source. Prior-paid P and noncash F carry their own source accounting. Verify existing recognition or linked accounting treatment, never post duplicate wage expense or worker cash.

| Event | Debit | Credit |
|---|---|---|
| Confirmed employer collection by processor | processor cash clearing | employer bank |
| Confirmed processor disbursement | specific net or third-party liability | processor cash clearing |
| Confirmed direct employer payment | liability | employer bank |
| Processor remittance confirmed before funding arrives | liability | processor clearing, show funding due |
| Failed employee deposit after settlement | processor clearing or bank, as confirmed | reopened employee payable |
| Bank or processor fee | expense | bank or processor clearing |
| Returned collection | bank | processor clearing |
| Approved recovery receivable | worker recovery account | original expense adjustment per reviewed instruction |
| Credited return of overpaid worker funds | bank or clearing | worker recovery account |
| Contractor invoice | vendor expense and permitted reimbursements | contractor payable |

A full reversal swaps original legs and links once. Partial corrections carry explicit affected lines and original remaining reversible amounts. A mismatch uses suspense and investigation. Never book a suspense offset merely to force a period closed.

Example W=200000,R=5500,H=15500,B=9000,T=37000,D=18000,G=2500 yields debit 230000 and credit 148000+37000+18000+2500+15500+9000=230000. Collection 193000 moves to clearing. Processor settles net deposits 120000, worker tax 37000, deduction 18000, order 2500 and employer tax 15500. Clearing reaches zero. Direct check 28000 and benefits 9000 clear remaining liabilities. Before confirming the check the corresponding payable remains visible.

## Mapping and delivery

Import chart, cost centers, dimensions and effective status. Match remote IDs, never text label alone. Assign defaults per component and account, then explicit overrides by employer, department and worker class. Equal-priority conflicting rules block preparation. Split labor costs using frozen assignment weights or approved actual-time basis and exact allocation. Preserve each dimension on reversals. Warn on inactive codes affecting future schedules. Bind one primary representation per economic event, such as payroll journal or individual payable, avoiding duplicate cost posting.

Prepare → validate → authorized queue → remote accepted with ID → verified readback. Use deterministic source and version key. A batch reports per-object results including validation errors inside otherwise successful responses. If a response is lost, recover by remote lookup and reconcile before retry. Attachment errors must not cause another journal submission. Compare last accepted remote values with observed remote and local versions before any overwrite. Route disagreement to review with linked correction and explicit owner.

Bank reconciliation first uses exact account, currency, provider reference and amount. Otherwise suggest unique amount and value date within three business days. Require human confirmation for suggested or grouped matches. Preserve a signed allocation matrix from statement line to underlying movement. Require sum per line equals its bank amount, sum per cleared movement equals booked movement and locked lines are excluded from new work. Require opening balance plus signed verified movements equals closing balance. Unmatched internal or bank rows remain visible, including late fees and outstanding checks.

## Reports

| Report | Basis and drilldown |
|---|---|
| Payroll register | worker, check date, pay group and run. Gross, taxes, deductions, reimbursements, net and delivery status |
| Company cost | newly recognized employer components and approved expense allocations. Display prior-paid and noncash items separately to avoid double counting |
| Cash requirement | source and scheduled debit date, processor versus direct, reserved, actual and returned amounts |
| Tax and deductions | authority or collector, period, opening, new, paid, adjusted and outstanding |
| Labor and leave | site, workweek, assignment, actual and paid time, approved premium seconds, entitlements and balances |
| Headcount | distinct active employments at instant, starts and ends in interval. Show separate unique-person count in authorized scope |
| Pay changes | current terms, prior terms, effective date and authorizing evidence. Suppress private rows and aggregate leakage |
| Benefits | provider, plan month, confirmed coverage, employee and employer deductions, billed amount and difference |
| Contractor | service date or payment date explicitly labeled, gross service fee, expense, currency, external payments and reporting status |

Every report includes scope, basis, local zone, as-of commit, excluded records, correction mode and provider coverage. Allow original as filed versus effective corrected totals. Compare like periods at explicit denominators, show absolute difference and percentage using absolute prior denominator. Zero baseline displays new, unchanged or unavailable. Exports use a stable snapshot with access revalidation and redaction before issuance and download.

Close open → reviewing → certified. Require balanced postings, reconciled funding, identified outstanding items with authorized carry, completed target exports and no unexplained suspense. Filing and payment completion remain independent deadlines. Freeze statement links, balances, corrections, pending responsibilities and export IDs. Reopening requires two distinct authorized people, reason and revised downstream opening balances. Preserve every previously issued snapshot.
