---
id: attendance.leave
domain: attendance
depends_on: [attendance.time]
produces: [leave entitlements, requests, calendars, payroll treatment]
---
# Leave administration

A plan version fixes eligibility, service-date basis, unit seconds, earning cadence, annual grant or accrual ratio, balance cap, carryover rule, availability delay, expiry, allowed negative floor, observed holidays, request increments, evidence route and payout treatment provided by reviewed employer policy. Enrollment attaches a worker, effective interval and opening balance evidence. Store leave in integer seconds even when displayed in days. Convert a day through that worker's dated scheduled duration, never a global assumed shift length.

## Ledger

Immutable events grant, accrue, carry, adjust, expire, reserve, release, consume or reverse. A grant produces a lot with earning, availability and expiration dates. Consume earliest expiring eligible lot first, then earliest earned and ID. At any instant usable balance = eligible posted grants + adjustments − expiries − consumption − active reservations. A linked reversal restores the original lot subject to its original availability. An expired restoration requires explicit administrative disposition. Carry transactions transfer residual between plan years with equal and opposite entries and record forfeiture separately.

For accrual ratio p/q seconds earned per eligible second, store remainder r initially zero. On approved eligible seconds h compute total hp+r, grant floor(total/q), retain total mod q. Apply cap to available balance before new grant. Record withheld excess with the policy's disposition. Do not later regenerate capped excess by rounding unreconciled history. A rate change closes the old remainder under its stated policy. Recompute historical adjustments from original ledger and publish difference only. Accrual occurrence unique by plan version, employment, earning interval and source generation.

Example rate 1/30. Two postings of 100 seconds each give grants 3 then 3 and remainders 10 then 20. A third 100 yields 4 and zero remainder. At a cap allowing only 2 more seconds, post 2 and show 2 disallowed. The policy's explicit cap decision must reconcile with the calculated 4.

## Requests

Select dates, partial hours, plan and optional private reason. Intersect local request with published eligible intervals, exclude nonworking time and holidays only when policy says so, then merge adjoining equal-kind intervals. Display exact deduction per day, projected balance and expected coverage. If no schedule exists require administrator-confirmed hours. Separate sensitive supporting evidence from manager-facing request. Calendar entries expose unavailable periods only.

Draft → submitted → approved with reservations or denied with reason. Pending requests appear as projected demand, never guaranteed funds. At approval simulate ordered ledger through the last requested date including existing reservations, guaranteed dated grants and expiries. Reject any day below allowed floor, overlapping work or another absence, or excess duration. For plans permitting projected future accrual, mark contingent and recheck before use. If eligibility changes, flag for administrator resolution rather than silently converting to unpaid time.

Employee may withdraw before approval or request cancellation later. Approval of cancellation releases exactly unused reservations. When taken, convert reserved seconds atomically to consumed and create paid or unpaid leave payroll input. A no-show or worked overlap requires reviewed correction. Already paid leave uses a linked correction case. A leave of absence independently controls benefit continuity, service status and return-to-work tasks. Do not automatically end employment when accrual or leave balance is exhausted.

At period end recalculate balance, publish earned and used detail, carry approved amounts and flag gaps. At separation request a policy-authorized treatment and payout preview. Never delete outstanding leave or assume a cash payout. Include a signed zero-disposition outcome when appropriate.
