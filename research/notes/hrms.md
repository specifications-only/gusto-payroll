# Component sequencing

[hrms · hrms/payroll/doctype/salary_slip/salary_slip.py](https://github.com/frappe/hrms/blob/5e1ebac62ae1186b9c46b9e8a893ecf52d3c5f67/hrms/payroll/doctype/salary_slip/salary_slip.py)

calculate_net_pay builds earnings before deductions, invokes loan and regional handlers, and computes a base gross with its own precision. Adjacent payroll entry tests exercise cost centers and multiple currencies.

Expose a per-component trace and common preview and final source version. A stale deduction preview must not survive an earnings change.
