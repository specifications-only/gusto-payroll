# Statement identity

[horilla · payroll/migrations/0006_payslip_unique_payslip_per_employee_period.py](https://github.com/horilla-opensource/horilla/blob/54ee57a7d263bcaa6392a5e22bac21ef66b23c2f/payroll/migrations/0006_payslip_unique_payslip_per_employee_period.py)

The migration enforces uniqueness on employee and start and end dates. That key expresses one statement per employee-period.

Keep one regular statement per employment and period but permit independently identified off-cycle corrections and replacements.
