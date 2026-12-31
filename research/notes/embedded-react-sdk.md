# Wire units

[embedded-react-sdk · src/contexts/ApiProvider/compatibilityHooks/payrollDeductionAmountHook.ts](https://github.com/gusto/embedded-react-sdk/blob/0d5faf91651b9a9e460f631257bf065fbd72282d/src/contexts/ApiProvider/compatibilityHooks/payrollDeductionAmountHook.ts)

The response compatibility hook inspects nested deduction amounts for decimal strings in prepare, update and off-cycle operations. It handles a schema where numeric and encoded decimal representations differ.

Normalize by unit tag and exact decimal grammar, reject malformed cells instead of treating a percentage as currency.
