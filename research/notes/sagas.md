# Compensation and recovery

[García-Molina and Salem, Sagas](https://www.cs.princeton.edu/techreports/1987/070.pdf) and [independent implementation](eventuate-tram-sagas-examples-customers-and-orders.md). Archived scan in research/papers/sagas.pdf.

The paper models sequential committed steps with recovery by forward completion or compensations Cᵢ through C₁ for a committed prefix T₁ through Tᵢ. Compensation corrects the business effect without promising a return to identical database contents. Interleaving is observable. A submitted payroll, tax deposit or released check may require a separately approved adjustment. A bank reversal does not reverse an accepted tax filing.
