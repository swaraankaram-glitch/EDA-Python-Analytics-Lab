# Submission Template - P07

**Student ID:** 2026CS018

**Student Name:** Swara Ankaram

**Department:** CS

**Date:** 

## Files Submitted

* [x] Completed notebook (`guided_student_notebook_7.ipynb`)
* [ ] Python script, if used
* [x] PDF or HTML report
* [x] Output folder (`outputs/`)



## Required Outputs

* [x] correlation_matrix.csv
* [x] correlation_heatmap.png
* [x] relationship_notes.md



## Short Reflection

### 1. What was the most important statistical idea in this practical?

The most critical statistical concept was **understanding confounding variables and distinguishing linear correlation from direct causation**. Evaluating pairwise relationships in a matrix forces us to realize that an apparent positive connection between two variables can be completely misleading if a third factor is interacting underneath the surface.

### 2. Which result surprised you?

I was surprised by how sharply the high negative correlation coefficient quantified the relationship between discount rates and net profitability. Seeing it vividly highlighted as a cool-blue block on the heatmap made it undeniable that bulk ordering trends are actively weaponized against our own profit margins when unchecked promotions are allowed.

### 3. What mistake did you correct while coding?

While mapping the heatmap from scratch using `plt.matshow()`, my text labels were heavily overlapping because of the default axis alignment. I corrected this by adjusting the layout parameters, explicitly rotating the x-axis tick labels 45 degrees, and applying a `ha='left'` text alignment to make the final matrix perfectly scannable.

### 4. What decision can be made from your conclusion?

Leadership can make the decision to shift away from simple volume-based sales targets and immediately build automated discount-adjusted margin guardrails into the software architecture. This technical change will flag and block high-volume, heavily discounted order combinations before they are processed, ensuring we stop generating net transactional losses.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.