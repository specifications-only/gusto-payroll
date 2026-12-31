# Threshold arithmetic

[openfisca-core · openfisca_core/taxscales/marginal_rate_tax_scale.py](https://github.com/openfisca/openfisca-core/blob/294e98684ecadd0764e1a35ca55abb7116e5932f/openfisca_core/taxscales/marginal_rate_tax_scale.py)

Marginal rate calculation forms per-bracket widths from max(0,min(base,upper)−lower). It offers threshold rounding and uses floating arrays with an epsilon adjustment.

Maintain a synthetic exact-rational bracket oracle for boundary tests. Never treat it as the applicable tax law or a substitute for a payroll provider.
