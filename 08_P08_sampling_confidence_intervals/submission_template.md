# Submission Template - P08

**Student ID:** 2026CS018
**Student Name:** Swara Ankaram
**Department:** CS
**Date:** 2026-07-06

## Files Submitted

* [x] Completed notebook (`guided_student_notebook_4.ipynb`)
* [ ] Python script, if used
* [x] PDF or HTML report
* [x] Output folder (`outputs/`)



## Required Outputs

* [x] sampling_experiment.csv
* [x] confidence_interval_notes.md



## Short Reflection

### 1. What was the most important statistical idea in this practical?

The most important statistical idea was the practical application of the **Central Limit Theorem and Standard Error decay**. It mathematically demonstrates how scaling up a sample size ($n$) systematically shrinks standard error and compresses the margin of error, allowing us to estimate true population metrics with high precision without processing an entire database.

### 2. Which result surprised you?

I was surprised that **every single simulated sample size (even $n = 30$) successfully captured the true population mean sales** within its 95% confidence interval. Given the heavy right-skew and deep operational outliers identified in previous modules, it was remarkable to see the math hold up so reliably against skewed data distributions.

### 3. What mistake did you correct while coding?

While writing the sampling loop, I initially forgot to set a fixed random seed (`np.random.seed(42)`) before drawing the pandas samples. This caused my sample means and confidence intervals to change unpredictably every time I rerun the notebook; correcting this by enforcing a strict `random_state` ensured reproducible and auditable results.

### 4. What decision can be made from your conclusion?

Engineering teams can make the definitive decision to **deploy low-overhead random sampling pipelines for real-time operational dashboard monitoring**. This allows the business to track revenue trends with high statistical accuracy while saving substantial database processing power and infrastructure costs.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.