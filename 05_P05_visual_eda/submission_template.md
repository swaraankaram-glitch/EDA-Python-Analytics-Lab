# Submission Template - P05

**Student ID:** 2026CS018
**Student Name:** Swara Ankaram
**Department:** CO
**Date:** 

## Files Submitted

* [x] Completed notebook (`guided_student_notebook_5.ipynb`)
* [ ] Python script, if used
* [x] PDF or HTML report
* [x] Output folder (`outputs/`)



## Required Outputs

* [x] sales_distribution.png
* [x] profit_by_category.png
* [x] discount_vs_profit.png



## Short Reflection

### 1. What was the most important statistical idea in this practical?

The most important statistical idea was using **bivariate and distribution visualization techniques to expose patterns that summary statistics hide**. While summary metrics tell us what the data boundaries are, plotting a scatter plot maps out exactly how two variables interact, transforming abstract numbers into visible operational patterns.

### 2. Which result surprised you?

I was surprised by how sharply net profits drop off into heavy losses once promotional discounts are applied. The scatter plot explicitly shows that the most severe financial deficits are tightly concentrated around the higher discount thresholds, indicating that promotions are actively destroying value rather than driving profitable volume.

### 3. What mistake did you correct while coding?

I ran into a `TypeError` because newer versions of Matplotlib have updated their API, causing the old `labels` keyword argument inside `plt.boxplot()` to fail. I corrected this by changing the parameter to `tick_labels=categories`, which restored the category markings to the x-axis and let the script run perfectly.

### 4. What decision can be made from your conclusion?

The operation can decide to immediately enforce hard caps and guardrails on promotional discount rates. By limiting aggressive discounting, management can protect transaction margins from dropping down to that severe -$6,417.80 floor and plug the clear revenue leakage occurring across product categories.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.