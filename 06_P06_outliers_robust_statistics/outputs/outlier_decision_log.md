# Outlier Decision Log - P06
**Execution Date:** 2026-07-06  
**Analyst:** Swara Ankaram  

## 1. Detected Anomalies & Outlier Spans
* **Sales Column:** Heavy right-skewed tail extending past the upper IQR fence threshold.
* **Profit Column:** Double-sided anomalies featuring extreme positive gains and massive losses down to a historical minimum of -$6,417.80.

## 2. Definitive Mitigation Strategy
* **Decision:** **Retain and Explain.** Do not delete or winsorize/cap these rows.
* **Justification:** These extreme values represent genuine, valid operations (large business transactions and severe logistical failures) rather than sensor faults or database corruption errors. Dropping or capping them would obscure major corporate vulnerabilities and mask significant margin drain risks.
