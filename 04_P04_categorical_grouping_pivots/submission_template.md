# Submission Template - P04

**Student ID:** 2026CS018
**Student Name:** Swara Ankaram
**Department:** CO
**Date:** 

## Files Submitted

* [x] Completed notebook (`guided_student_notebook_4.ipynb`)
* [ ] Python script, if used
* [x] PDF or HTML report
* [x] Output folder (`outputs/`)



## Required Outputs

* [x] pivot_region.csv
* [x] pivot_category.csv
* [x] pivot_channel.csv



## Short Reflection

### 1. What was the most important statistical idea in this practical?

The most important statistical concept was **multi-dimensional categorical aggregation and ranking via grouping**. Instead of looking at global data statistics, breaking down measures by independent dimensions allows us to expose how local performance varies wildly under the surface of aggregate averages.

### 2. Which result surprised you?

I was surprised by how significantly a group's total revenue volume can diverge from its actual margin efficiency. A particular region or channel can move an immense quantity of products and log high top-line sales, yet yield a disproportionately low or compressed performance ratio due to structural costs or deep discounts.

### 3. What mistake did you correct while coding?

Initially, my `.groupby()` operations were skewing slightly because of localized missing elements in the categorical columns. I corrected this by explicitly running a mode imputation step to clean up missing values before building the final tables, ensuring that every record was accurately bucketed without losing row volume.

### 4. What decision can be made from your conclusion?

Management can decide to immediately shift away from a volume-first scaling strategy and instead reallocate resources toward high-efficiency channels. This will allow us to stabilize underperforming regional segments and protect net corporate margins rather than chasing empty revenue growth.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.