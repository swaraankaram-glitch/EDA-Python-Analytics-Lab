# Submission Template - P09

**Student ID:** 2026CS018
**Student Name:** Swara Ankaram
**Department:** CS
**Date:** 

## Files Submitted

* [x] Completed notebook (`guided_student_notebook_4.ipynb`)
* [ ] Python script, if used
* [x] PDF or HTML report
* [x] Output folder (`outputs/`)



## Required Outputs

* [x] hypothesis_test_summary.md
* [x] region_profit_comparison.csv



## Short Reflection

### 1. What was the most important statistical idea in this practical?

The most important statistical concept was learning to formulate a formal **Null Hypothesis ($H_0$) and Alternative Hypothesis ($H_1$) to test business assumptions using an exact probability threshold (p-value)**. This structure ensures that we rely on rigorous mathematical evidence rather than making assumptions based on raw, unfiltered averages that may simply look different due to chance.

### 2. Which result surprised you?

I was surprised to discover that **there is no statistically significant difference in profitability between the East and West regions**. Even though the raw sample figures showed minor variations on the surface, the high p-value proved that these fluctuations are completely indistinguishable from normal, random background noise.

### 3. What mistake did you correct while coding?

While preparing the regional data chunks, I noticed that inconsistent formatting and trailing spaces in the `region` column were generating messy subgroups. I corrected this by applying string normalization code (`.astype(str).str.strip().str.title()`) to guarantee a clean, uniform split before running the Welch's t-test calculation.

### 4. What decision can be made from your conclusion?

Management can make the definitive decision to **completely reject any requests to shift or alter marketing, pricing, or logistical resources based on regional groupings**. Since location is not a driver of profit variation, leadership can save valuable organizational bandwidth and refocus efforts on company-wide pricing guardrails.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.