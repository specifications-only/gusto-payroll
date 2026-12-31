# Comparative evidence

| Source and implementation notes | Pattern | Product decision and failure prevented |
|---|---|---|
| [hrms](research/notes/hrms.md) | Component sequencing | Expose a per-component trace and common preview and final source version. A stale deduction preview must not survive an earnings change. |
| [embedded-react-sdk](research/notes/embedded-react-sdk.md) | Wire units | Normalize by unit tag and exact decimal grammar, reject malformed cells instead of treating a percentage as currency. |
| [gusto-python-client](research/notes/gusto-python-client.md) | Asynchronous payroll | Explicitly distinguish processing from a complete preview. Show blockers and poll a specific run and calculation generation. |
| [kimai](research/notes/kimai.md) | Clock evidence | Present a local-time editor beside elapsed UTC seconds. Preserve source punches and record every override as a new reviewed interval. |
| [timeoff-management-application](research/notes/timeoff-management-application.md) | Leave balance | Use a dated leave ledger with explicit reservations. Separate available today from projected availability on the requested date. |
| [orangehrm](research/notes/orangehrm.md) | Partial absence validation | Reject simultaneous overlaps and excess total time independently. Re-evaluate when a shift is edited. |
| [horilla](research/notes/horilla.md) | Statement identity | Keep one regular statement per employment and period but permit independently identified off-cycle corrections and replacements. |
| [openfisca-core](research/notes/openfisca-core.md) | Threshold arithmetic | Maintain a synthetic exact-rational bracket oracle for boundary tests. Never treat it as the applicable tax law or a substitute for a payroll provider. |
| [dateutil](research/notes/dateutil.md) | Civil schedules | Store explicit pay-period anchors and short-month rules. A skipped calendar event must not silently skip a paycheck. |
| [money](research/notes/money.md) | Penny allocation | Specify deterministic line identity as the tie breaker and test positive allocations and exact reversals. |
| [beancount](research/notes/beancount.md) | Accounting assertions | Use exact zero discrepancy for posted cents. Expose the employee and posting behind an imbalance instead of silently tolerating small errors. |
| [csvutil](research/notes/csvutil.md) | Delimited exchange | Show employee and column errors before committing an import. Never truncate a bank allocation or tax field. |
| [ical4j](research/notes/ical4j.md) | Recurrence expansion | Bound time-off and shift schedule expansion and maintain a separate authoritative pay calendar. |
| [eventuate-tram-sagas-examples-customers-and-orders](research/notes/eventuate-tram-sagas-examples-customers-and-orders.md) | Long-lived operation | Retain an unresolved submission until provider lookup. A payroll cancellation can fail even if local editing has stopped. |
| [Sagas](research/notes/sagas.md) | Failure recovery | Retain physical and external effects while a compensating operation is pending. |
| [RFC 4180](research/notes/rfc4180.md) | Tabular exchange | Parse multiline records before validating column count. |
| [RFC 5545](research/notes/rfc5545.md) | Calendar interchange | Expand only within a finite horizon and retain skipped occurrence diagnostics. |

## Product references

These public workflows inform product scope. The defaults, numeric examples, state transitions and access policies here are independent design choices. Provider integration requires its own current capability contract.

| Evidence | Scope retained |
|---|---|
| [Hiring and onboarding](https://gusto.com/product/hr/hiring-onboarding) and [HR](https://gusto.com/product/hr) | Reuse a worker identity across recruiting, employee self-service, performance and exit. Preserve access boundaries between those functions. |
| [Payroll fundamentals](https://docs.gusto.com/embedded-payroll/docs/payroll-fundamentals), [schedules](https://docs.gusto.com/embedded-payroll/docs/pay-schedule-info) and [off-cycle](https://docs.gusto.com/embedded-payroll/docs/create-an-off-cycle-payroll) | Distinguish preparation, calculation, review and submission. Maintain independent exceptions to regular payroll. |
| [Historical payroll](https://docs.gusto.com/embedded-payroll/docs/create-a-historical-payroll) and [events](https://docs.gusto.com/embedded-payroll/docs/payroll-events) | Reconcile previously paid history separately from active disbursement. Treat provider events as evidence. |
| [Employee benefits](https://docs.gusto.com/embedded-payroll/docs/manage-employee-benefits) and [contractor payments](https://docs.gusto.com/embedded-payroll/docs/process-contractor-payments) | Separate plan and enrollment, and maintain a contractor-specific payment path. |
| [IRS employer guide](https://www.irs.gov/publications/p15), [withholding methods](https://www.irs.gov/publications/p15t) and [deposit and reporting](https://www.irs.gov/businesses/small-businesses-self-employed/depositing-and-reporting-employment-taxes) | Pin year-specific authority and operational evidence for withholding, deposits and filing. Never derive a live obligation from the suite's synthetic examples. |
| [IRS worker classification](https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee) and [DOL regular rate](https://www.dol.gov/agencies/whd/fact-sheets/56a-regular-rate/) | Require reviewed employment classification and independently maintained rules for remuneration and time. |
| [DOL overtime](https://www.dol.gov/general/topic/wages/overtimepay) and [garnishment](https://www.dol.gov/agencies/whd/fact-sheets/30-cppa/) | Preserve workweek evidence and provider-calculated deduction limits. This is a product design, not a legal determination. |

## Connected programs

| Evidence | Application | Risk controlled |
|---|---|---|
| [Gusto client](research/notes/gusto-python-client.md) and [benefits interface](https://docs.gusto.com/embedded-payroll/docs/manage-employee-benefits) | Normalize election basis, tier boundaries and object versions. | A percentage cannot become a fixed monetary deduction during a retry. |
| [Expense review](https://support.gusto.com/article/100010030100000/reimbursements-and-expenses-for-admins) | Preserve the original submission separately from the approved payroll item. | Repeated claims and recurring instructions cannot silently pay one expense twice. |
| [Provider payroll connection](https://support.gusto.com/article/178052165552947/understand-your-401k-and-payroll-connection) | Reconcile contribution records across provider and payroll. | A pay statement alone is insufficient evidence of an external posting. |
| [Partner employment onboarding](https://support.gusto.com/article/231027160926237/add-and-pay-non-us-employees-with-employer-of-record-eor-powered-by-remote) | Make the employment partner a separate authority with its own acceptance and service evidence. | A local draft must not promise employment, filings or a payout before external confirmation. |
