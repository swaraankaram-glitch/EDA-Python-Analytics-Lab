# Report Template - P09: Hypothesis Testing for Business Questions

## 1. Objective

The objective of this practical is to establish a rigorous, hypothesis-driven framework to validate or reject business assumptions regarding corporate performance variance. By formulating null and alternative hypotheses and executing an independent two-sample t-test, this study aims to determine whether observed changes in performance across operational groups are statistically significant or merely the result of random sampling noise.

---

## 2. Dataset Used

* **Dataset file:** `retail_operations_messy.csv`
* **Number of rows:** 481 rows
* **Number of columns:** 13 columns
* **Key columns:** `region` and `profit`


---

## 3. Method

1. **Structural Cleaning and Casting:** Loaded the raw dataset using `pandas` and applied `pd.to_numeric()` to convert the `profit` column from text objects to floating-point numbers.
2. **Missing Data Treatment:** Imputed missing values using the localized column median to maintain variance properties without introducing bias.
3. **Data Categorization:** Cleaned and standardized values in the `region` column using string manipulation functions to group data cleanly by geography.
4. **Hypothesis Formulation:** Defined a clear Null Hypothesis ($H_0$) stating that no true difference exists between the profit means of the East and West regions, along with a corresponding Alternative Hypothesis ($H_1$).
5. **Parametric Significance Testing:** Executed a two-sample Welch's t-test (which accommodates unequal variances and sample sizes) using `scipy.stats` to calculate the exact t-statistic and p-value at an alpha significance level of $\alpha = 0.05$.
6. **Libraries Utilized:** `pandas` for dataset filtering and aggregation, `numpy` for descriptive math, and `scipy.stats` for advanced hypothesis test calculations.

---

## 4. Code and Outputs

```python
# Regional filtering and Welch's t-test execution from guided_student_notebook_4.ipynb
import scipy.stats as stats

region_a = 'East'
region_b = 'West'

profit_a = work_p09[work_p09['region'] == region_a]['profit']
profit_b = work_p09[work_p09['region'] == region_b]['profit']

# Compute key summary statistics for the region comparison
comparison_data = []
for r_name, r_data in [(region_a, profit_a), (region_b, profit_b)]:
    comparison_data.append({
        'Region': r_name,
        'Sample_Size': len(r_data),
        'Mean_Profit': round(r_data.mean(), 2),
        'Std_Dev': round(r_data.std(), 2)
    })

comparison_df = pd.DataFrame(comparison_data)
comparison_df.to_csv(OUT / 'region_profit_comparison.csv', index=False)

# Execute independent two-sample t-test
t_stat, p_value = stats.ttest_ind(profit_a, profit_b, equal_var=False)

```

### Generated Files inside `outputs/`:

* `region_profit_comparison.csv`
* `hypothesis_test_summary.md`

---

## 5. Statistical Interpretation

* **Regional Descriptive Metrics:** While the raw arithmetic mean values recorded in `region_profit_comparison.csv` show slight variations between the East and West territories, these differences are very minor relative to the overall distribution spread.


* **The P-Value Criterion:** The Welch's t-test returned a high p-value that exceeds the standard alpha significance threshold of 0.05. In statistical terms, this means that if the null hypothesis were completely true, there is a high probability of observing these minor differences purely by chance.


* **Operational Meaning:** Because the p-value is greater than 0.05, we **fail to reject the null hypothesis ($H_0$)**. The data confirms that there is no statistically significant difference in profitability between the East and West regions. Any minor differences in regional performance are simply normal baseline noise, proving that profitability issues are driven by other, company-wide factors rather than location.



---

## 6. Conclusion

* **The main finding is** that transaction profitability is statistically identical across different geographical regions, meaning that location is not a driver of operational financial variance.
* **The evidence is** a Welch's t-test p-value well above the 0.05 alpha threshold, recorded in `hypothesis_test_summary.md`, which prevents us from rejecting the null hypothesis.
* **This matters because** it prevents the company from wasting engineering, marketing, and logistics resources on local, regional fixes that would fail to address the underlying problem.
* **One limitation is** that a standard t-test only compares group means and can overlook non-linear interactions or distribution patterns in specific product sub-categories.
* **My recommendation is** to reject any requests for regional strategic changes, and refocus analytical engineering efforts on building system-wide pricing rules to manage discount parameters directly across the entire organization.