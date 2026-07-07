# Distribution Notes - P03 Summary Profiling
**Generated:** 2026-07-06
**Analyst:** Swara Ankaram

## 1. Metric Distribution Profiles
* **Sales Volume:** Strongly right-skewed distribution. Standard order baseline (Median) sits near $2,500, scaling to a maximum single outlier entry of $26,323.26.
* **Profit Margin:** Possesses extreme variability (Standard Deviation: ~1,530). Features significant negative outliers down to -$6,417.80 alongside high gains up to $8,674.00.
* **Delivery Windows:** Highly regular, symmetrically clustered bounded variable operating strictly between 1 and 10 days.
* **Customer Satisfaction:** Left-skewed cluster. The standard typical baseline rests at a positive 4.0 score, with an unusual low-satisfaction floor dropping to 1.4.

## 2. Threshold Definition Tables (IQR Outlier Boundaries)
* Sales Outlier Upper Boundary: $10404.11
* Profit Outlier Lower Boundary: $-1410.51
