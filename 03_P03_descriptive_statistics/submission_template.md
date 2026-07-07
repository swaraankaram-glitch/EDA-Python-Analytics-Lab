# Submission Template - P03

**Student ID:** 2026CS018
**Student Name:** Swara Ankaram
**Department:** CO
**Date:** 

## Files Submitted

* [x] Completed notebook (`guided_student_notebook_3.ipynb`)
* [ ] Python script, if used
* [x] PDF or HTML report
* [x] Output folder (`outputs/`)


## Required Outputs

* [x] numeric_summary.csv
* [x] distribution_notes.md


## Short Reflection

### 1. What was the most important statistical idea in this practical?

The most important statistical concept was identifying the difference between symmetrical distributions and heavily skewed distributions using non-parametric measures like medians and Interquartile Range (IQR). For highly skewed variables, the mean is pulled by extreme values, making the median a much more accurate representation of typical behavior.

### 2. Which result surprised you?

I was surprised by the extreme volatility in the profit metric. While delivery times are highly regular and tightly bounded between 1 and 10 days, the profit numbers fluctuate wildly from a deep loss of -$6,417.80 to an impressive high of +$8,674.00, resulting in an exceptionally wide standard deviation.

### 3. What mistake did you correct while coding?

Initially, I calculated the standard summary statistics using `.describe().T` but realized it omitted critical non-parametric benchmarks required for robust distribution reading. I corrected this by programmatically appending the median, IQR, and the lower/upper fences ($Q1 - 1.5 \times IQR$ and $Q3 + 1.5 \times IQR$) to isolate statistical outliers.

### 4. What decision can be made from your conclusion?

From these findings, the operation can decide to halt uniform scaling strategies and instead launch a targeted operational investigation into the transactions falling below the profit outlier lower boundary. This will allow us to address severe financial drains without interfering with the stable logistical framework.

## Final Confirmation

[x] I confirm that all code cells were executed and all output files are included.