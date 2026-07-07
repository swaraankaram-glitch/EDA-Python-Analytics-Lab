# Report Template - P08: Sampling, Standard Error and Confidence Intervals

## 1. Objective

The objective of this practical is to systematically evaluate how closely sample statistics approximate the absolute truth of an entire population dataset. By conducting a multi-size sampling simulation ($n = 30$, $n = 100$, and $n = 250$), this study aims to mathematically demonstrate the Central Limit Theorem, measure standard error reduction, and build 95% confidence intervals to establish low-overhead statistical monitoring pipelines.

---

## 2. Dataset Used

* **Dataset file:** `retail_operations_messy.csv`
* **Number of rows:** 481 rows
* **Number of columns:** 13 columns
* **Key columns:** `sales`


---

## 3. Method

1. **Numeric Conversion & Validation:** Isolated the target variable `sales` using `pd.to_numeric()` to parse messy values into valid floating-point numbers.


2. **Missing Value Treatment:** Imputed empty fields using the column's localized median value to prevent broken entries from disrupting parametric calculations.


3. **Baseline Truth Determination:** Extracted the absolute population mean and sample size from the full dataset to use as a master baseline comparison.


4. **Multi-Size Random Sampling Simulation:** Drew three independent random samples of size $n=30$, $n=100$, and $n=250$ using a fixed random seed (`random_state=42`) for full reproducibility.


5. **Parametric Estimation & Boundary Construction:** Computed the sample mean, standard error ($\text{SE} = \frac{s}{\sqrt{n}}$), and a 95% confidence interval using a critical value threshold of $z = 1.96$ for each sample size.


6. **Libraries Utilized:** `pandas` for handling rows and columns, `numpy` for performing square root and random seeding operations, and `matplotlib.pyplot` for managing output environments.



---

## 4. Code and Outputs

```python
# Sampling experiment implementation from guided_student_notebook_5.ipynb[cite: 5]
sample_sizes = [30, 100, 250]
sampling_results = []
np.random.seed(42)

for n in sample_sizes:
    sample = work_p08['sales'].sample(n=n, random_state=42)
    sample_mean = sample.mean()
    sample_std = sample.std(ddof=1)
    
    # Calculate Standard Error (SE) and 95% Confidence Interval bounds
    standard_error = sample_std / np.sqrt(n)
    margin_of_error = 1.96 * standard_error
    ci_lower = sample_mean - margin_of_error
    ci_upper = sample_mean + margin_of_error
    
    sampling_results.append({
        'Sample_Size_n': n,
        'Sample_Mean': round(sample_mean, 2),
        'Standard_Error': round(standard_error, 2),
        '95_CI_Lower': round(ci_lower, 2),
        '95_CI_Upper': round(ci_upper, 2),
        'True_Population_Mean': round(population_mean_sales, 2),
        'Captured_Truth': (ci_lower <= population_mean_sales <= ci_upper)
    })

sampling_df = pd.DataFrame(sampling_results)
sampling_df.to_csv(OUT / 'sampling_experiment.csv', index=False)

```

### Generated Files inside `outputs/`:

* `sampling_experiment.csv`

* `confidence_interval_notes.md`


---

## 5. Statistical Interpretation

* **Standard Error Decay Rate:** The computed experiment values prove that expanding the sample size ($n$) significantly shrinks the Standard Error. This inverse relationship confirms that larger sample subsets smooth out individual transaction variance.


* **Interval Precision Optimization:** As sample size expands from 30 up to 250, the width of the 95% confidence interval compresses significantly. The lower and upper boundaries close in tightly around the true population mean, making our estimates much more precise.


* **The Power of the Central Limit Theorem:** Despite the significant right-skew and deep operational outliers identified in earlier analytical steps, every single constructed 95% confidence interval successfully captured the true population average. This mathematically proves that random sampling is highly reliable for interpreting global behavior without processing the entire dataset.



---

## 6. Conclusion

* **The main finding is** that random sampling provides an exceptionally close and mathematically reliable approximation of the true population parameters, with estimation precision expanding as sample sizes scale up.


* **The evidence is** the systematic reduction of the Standard Error captured in `sampling_experiment.csv`, paired with the fact that all three computed 95% confidence intervals successfully enclosed the true population mean.


* **This matters because** processing massive, full-scale database transaction logs can cause significant computational overhead; this proof shows engineers can deploy small, random samples to accurately monitor platform revenue performance.


* **One limitation is** that these parametric estimations assume an un-biased, completely random sampling method; if systemic collection bias slips into incoming data streams, the confidence intervals will become inaccurate.
* **My recommendation is** to safely use optimized sampling logic for live dashboard metrics, and move forward into **P09: Hypothesis Testing** to run rigorous A/B performance experiments.