# Gusto client · reimbursements and contribution elections

[Recurring reimbursements](https://github.com/Gusto/gusto-python-client/blob/bdc47f39fb779193cb2da34be0242e1a8f774da7/gusto_embedded/src/gusto_embedded/reimbursements.py) and [employee benefit model](https://github.com/Gusto/gusto-python-client/blob/bdc47f39fb779193cb2da34be0242e1a8f774da7/gusto_embedded/src/gusto_embedded/models/employee_benefit.py)

The client binds a recurring reimbursement to an employee and exposes a date-versioned operation with a numeric amount. The benefit record carries object version, separate employer and employee maximums, percentage election and tiers with inclusive upper thresholds. Field representation varies even within the same product family.

Keep money exact at the core. Require the connector to prove the declared amount survived serialization and readback. Bind a benefit election to its effective revision and provider definition. Display the plan ceiling, actual withheld amount, employer amount and acknowledged transmission separately. Never create a recurring instruction to pay one approved receipt.

## Asynchronous payroll

[Payroll calculation and blocker operations](https://github.com/Gusto/gusto-python-client/blob/bdc47f39fb779193cb2da34be0242e1a8f774da7/gusto_embedded/src/gusto_embedded/payrolls.py)

A payroll detail can include compensation and totals once calculated or processed. Editing a previously calculated record can clear those totals and its calculation timestamp. Blockers have their own operation. Poll by run and calculation generation. Withdraw a stale preview immediately when inputs change and require the current blocker state before submission. An empty or incomplete response cannot stand for zero wages.
