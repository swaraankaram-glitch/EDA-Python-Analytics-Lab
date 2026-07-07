# Submission Template - P06

**Student ID:** 2026CS018
**Student Name:** Swara Ankaram
**Department:** CS
**Date:** 

## Files Submitted

* [x] Completed notebook (`guided_student_notebook_6.ipynb`)
* [ ] Python script, if used
* [x] PDF or HTML report
* [x] Output folder (`outputs/`)



## Required Outputs

* [x] outlier_table.csv
* [x] outlier_decision_log.md
* [x] profit_boxplot.png



## Short Reflection

### 1. What was the most important statistical idea in this practical?

The most important statistical concept was using **non-parametric Interquartile Range (IQR) fences to systematically detect anomalies without assuming a normal data distribution**. This provides a robust baseline for evaluating mathematical variance and sets up an engineering framework to decide whether extreme values represent erroneous noise or valid business data.

### 2. Which result surprised you?

I was surprised by the magnitude of the extreme negative values, with individual order losses dropping to a floor of -$6,417.80. Seeing these data points clearly plotted outside the boxplot whiskers highlighted that these were not random outliers, but severe operational failures tied to high discount rates.

### 3. What mistake did you correct while coding?

I had to fix a `ValueError` in the boxplot visualization code caused by a typo in the color configuration string (`'darkslateğray'` with a Turkish character `ğ` instead of a standard `g`). Replacing it with the valid Matplotlib color string `'darkslategray'` resolved the issue and allowed the asset to generate correctly.

### 4. What decision can be made from your conclusion?

Management can make the definitive decision to implement a **"Retain and Explain"** policy for these extreme values rather than deleting or winsorizing them. Because these data rows represent genuine logistical issues and margin leakage, keeping them intact ensures that critical operational vulnerabilities remain fully visible for structural fixes.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.