# Penny allocation

[money · src/Money.php](https://github.com/moneyphp/money/blob/6f282ef46b5b8b8229be6950173755e9bc5ed97e/src/Money.php)

allocate rejects nonpositive total weight and negative ratios, divides weighted shares and adds remaining units to the greatest fractional residuals.

Specify deterministic line identity as the tie breaker and test positive allocations and exact reversals.
