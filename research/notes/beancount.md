# Accounting assertions

[beancount · beancount/ops/balance.py](https://github.com/beancount/beancount/blob/73451b15e834427327914315d04e1f01ff8ad7e3/beancount/ops/balance.py)

get_balance_tolerance supports explicit tolerance and derives a fallback from the amount exponent and tolerance multiplier.

Use exact zero discrepancy for posted cents. Expose the employee and posting behind an imbalance instead of silently tolerating small errors.
