# Partial absence validation

[orangehrm · src/plugins/orangehrmLeavePlugin/Service/AbstractLeaveAllocationService.php](https://github.com/orangehrm/orangehrm/blob/230e9cfbe33c45a81e0186d5077709171cea2c7e/src/plugins/orangehrmLeavePlugin/Service/AbstractLeaveAllocationService.php)

The allocation service exposes separate overlap, shift length and balance checks. Partial-day start and end time feed duration in hours.

Reject simultaneous overlaps and excess total time independently. Re-evaluate when a shift is edited.
