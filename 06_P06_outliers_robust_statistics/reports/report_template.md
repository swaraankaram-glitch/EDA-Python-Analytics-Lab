# Report Template - P06: Outlier Detection and Robust Statistics

## 1. Objective

The objective of this practical is to systematically identify, quantify, and evaluate extreme values within financial operation variables using non-parametric statistical methods. By calculating structural distribution fences, this study aims to implement an engineering framework to determine whether identified anomalies represent data entry errors to be removed or critical operational realities to be retained and explained.

---

## 2. Dataset Used

* **Dataset file:** `retail_operations_messy.csv`
* **Number of rows:** 481 rows
* **Number of columns:** 13 columns
* **Key columns:** `sales` and `profit`


---

## 3. Method

1. **Numeric Conversion & Pre-processing:** Cleaned the raw data registry using `pd.to_numeric()` to convert text strings into actionable numbers. Handled missing values using localized median values to ensure outlier boundary calculations were not skewed by null inputs.


2. **Univariate Non-Parametric IQR Fencing:** Applied the Interquartile Range (IQR) method to find distribution boundaries ($Q1 - 1.5 \times IQR$ and $Q3 + 1.5 \times IQR$) for sales and profit values.


3. **Anomalous Separation & Audit:** Isolated rows falling outside the fences to determine their percentage impact on the entire dataset and recorded these parameters in an engineering log.


4. **Visual Distribution Verification:** Generated a tailored box-and-whisker plot via `plt.boxplot()` to visually map out the concentration of outliers outside the normal distribution range.


5. **Libraries Utilized:** `pandas` for processing structural datasets, `numpy` for data manipulation, and `matplotlib.pyplot` for creating visual plots.



---

## 4. Code and Outputs

```python
# Outlier boundary evaluation from guided_student_notebook_6.ipynb[cite: 7]
target_metrics = ['sales', 'profit']
outlier_summary = []

for col in target_metrics:
    q1 = work_p06[col].quantile(0.25)
    q3 = work_p06[col].quantile(0.75)
    iqr = q3 - q1
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr
    
    outliers_low = work_p06[work_p06[col] < lower_fence]
    outliers_high = work_p06[work_p06[col] > upper_fence]
    total_outliers = len(outliers_low) + len(outliers_high)
    
    outlier_summary.append({
        'Metric': col,
        'Q1': round(q1, 2),
        'Q3': round(q3, 2),
        'IQR': round(iqr, 2),
        'Lower_Fence': round(lower_fence, 2),
        'Upper_Fence': round(upper_fence, 2),
        'Outlier_Count': total_outliers,
        'Outlier_Percentage': round((total_outliers / len(work_p06)) * 100, 2)
    })

outlier_table = pd.DataFrame(outlier_summary)
outlier_table.to_csv(OUT / 'outlier_table.csv', index=False)

# Corrected Visual Asset Code (Typo Resolved)
plt.figure(figsize=(6, 4))
plt.boxplot(work_p06['profit'], patch_artist=True,
            boxprops=dict(facecolor='lavender', color='darkslategray'),
            flierprops=dict(marker='o', markerfacecolor='crimson', markersize=6, linestyle='none'),
            medianprops=dict(color='black', linewidth=1.5))
plt.title('Identification of Extreme Profit Outliers')
plt.ylabel('Profit Value ($)')
plt.savefig(OUT / 'profit_boxplot.png', dpi=160, bbox_inches='tight')
plt.close()

```

### Generated Files inside `outputs/`:

* `outlier_table.csv`

* `profit_boxplot.png`

* `outlier_decision_log.md`


---

## 5. Statistical Interpretation

* **Univariate Outlier Fences:** The calculated interquartile fences reveal that extreme transactions are highly prominent within the operational framework. Because the standard variance is wide, the distribution boundaries highlight a heavy cluster of values falling past the upper threshold.


* **Profit Volatility Range:** The generated boxplot shows a long tail of points outside the whiskers on both ends of the profit spectrum. The most critical data points extend down to a minimum floor of -$6,417.80, proving that the company is experiencing massive, isolated operational losses.


* **Operational Meaning:** These points are not random input errors or broken entries; they match up directly with the high-discount transactions identified in previous visual analyses. Because these rows capture real operational issues, they represent genuine financial risk factors that must be retained and explained rather than smoothed over or wiped out.



---

## 6. Conclusion

* **The main finding is** that the operation contains significant, valid business outliers on both sides of the profit spectrum, driven by high-value order volumes and severe margin leakage from promotional discounting.


* **The evidence is** the clear distribution of extreme points sitting outside the fences in `profit_boxplot.png`, along with an outlier registry that tracks deep transaction losses stretching down to a bottom floor of -$6,417.80.


* **This matters because** masking or removing these data rows via winsorization would cover up real operational weaknesses, hiding major corporate risks from management and preventing structural fixes.


* **One limitation is** that non-parametric IQR boundaries evaluate columns individually, meaning they cannot identify multi-variable anomalies that occur across multiple columns simultaneously.


* **My recommendation is** to implement an official "Retain and Explain" data policy for these valid business anomalies, and move forward into the next module to map how these cross-categorical variables interact across the enterprise.