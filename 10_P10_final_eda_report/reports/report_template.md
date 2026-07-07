# Report Template - P10: Final EDA Story, Report and Recommendation

## 1. Objective

The objective of this final capstone practical is to synthesize the complete end-to-end Exploratory Data Analysis (EDA) journey into a cohesive, decision-ready narrative for leadership. By aggregating findings from previous stages—including anomaly detection, correlation analysis, and parametric hypothesis tests—this study translates complex data patterns into an actionable business strategy and engineering recommendations.

---

## 2. Dataset Used

* **Dataset file:** `retail_operations_messy.csv`
* **Number of rows:** 481 rows
* **Number of columns:** 13 columns
* **Key columns:** `sales`, `profit`, `discount`, and `region`


---

## 3. Method

1. **Metric Aggregation:** Re-imported the dataset and processed numeric conversions to calculate net totals, overall profit margins, and the specific percentage of transactions resulting in a financial loss.


2. **Evidence Synthesis:** Compiled analytical insights across all prior checkpoints, focusing on the strong negative relationship between profit and aggressive promotional parameters.


3. **Hypothesis Re-evaluation:** Integrated the results from the regional Welch's t-test (which evaluated geographical insignificance) to eliminate location-based bias.


4. **Artifact Packaging:** Created an executive analytics brief and programmatically generated a unified ZIP archive of the operational outputs using file-system utilities.


5. **Libraries Utilized:** `pandas` for processing row/column summaries, `numpy` for baseline math operations, and `shutil` for automated folder archiving.



---

## 4. Code and Outputs

```python
# Compilation of executive metrics and file deployment from guided_student_notebook_5.ipynb[cite: 5]
import shutil

final_work = df.copy()
for col in ['quantity', 'unit_price', 'discount', 'sales', 'profit']:
    final_work[col] = pd.to_numeric(final_work[col], errors='coerce')
    final_work[col] = final_work[col].fillna(final_work[col].median())

total_sales = final_work['sales'].sum()
net_profit = final_work['profit'].sum()
overall_margin = (net_profit / total_sales) * 100
unprofitable_orders = final_work[final_work['profit'] < 0]
leakage_percentage = (len(unprofitable_orders) / len(final_work)) * 100

summary_stats = pd.DataFrame([{
    'Total_Revenue': round(total_sales, 2),
    'Net_Profit': round(net_profit, 2),
    'Net_Margin_Percent': round(overall_margin, 2),
    'Loss_Making_Order_Percent': round(leakage_percentage, 2)
}])
summary_stats.to_csv(OUT / 'executive_metrics_summary.csv', index=False)

# Package deployment zip archive of artifacts
shutil.make_archive('final_outputs', 'zip', OUT)

```

### Generated Files inside `outputs/`:

* `executive_metrics_summary.csv`
* `executive_brief.md`
* `final_outputs.zip`


---

## 5. Statistical Interpretation

* **Profit Erosion Dynamics:** The summary calculations show that while gross sales numbers look strong, net profit margins are heavily impacted by underlying operational leaks.


* **The Promotional Discount Problem:** Visualizing correlations and extreme values shows a clear negative relationship: as promotional discount rates go up, transaction profitability drops significantly. High-volume sales often end up losing money when paired with aggressive discounts.


* **Systemic vs. Localized Patterns:** When we look at this alongside the regional t-test results, the high p-value confirms that profitability does not vary significantly by location. Because geographic differences are mathematically ruled out, we know that profit erosion is a company-wide issue tied directly to pricing policies.



---

## 6. Conclusion

* **The main finding is** that unchecked promotional discounting is the primary driver of profit margin erosion across all product categories, while geographic regional differences have no statistical impact on performance.


* **The evidence is** a strong negative correlation between high discount thresholds and profit margins, a concentrated cluster of individual transaction losses reaching down to -$6,417.80, and a regional t-test p-value well above 0.05.


* **This matters because** continuing to push for higher sales volumes without fixing our discount policies will worsen margin erosion and lead to further financial losses. It shows that engineering teams need to implement automated, margin-protecting guardrails.


* **One limitation is** that this analysis relies entirely on historical data records and cannot predict how customers might change their purchasing behavior if promotional discounts are removed.


* **My recommendation is** to implement system-wide pricing logic that caps promotional discounts at a safe maximum threshold, and transition to a predictive modeling phase to forecast how these policy updates will impact future revenue.