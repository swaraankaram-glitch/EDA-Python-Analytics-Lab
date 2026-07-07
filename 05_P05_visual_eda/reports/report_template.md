# Report Template - P05: Visual EDA: Charts That Explain Data

## 1. Objective

The objective of this practical is to utilize exploratory data visualization techniques to systematically decode structural distributions, group comparisons, and bivariate relationships within operational data. By transitioning from raw data tables to visual plots, this study aims to reveal skewness, identify financial volatility across categories, and isolate how promotional discount rates impact net profit margins.

---

## 2. Dataset Used

* **Dataset file:** `retail_operations_messy.csv`

* **Number of rows:** 481 rows


* **Number of columns:** 13 columns


* **Key columns:** `sales`, `profit`, `discount`, and `category`


---

## 3. Method

1. **Data Cleanse & Safe Type Casting:** Imported the raw operational registry and used `pd.to_numeric()` with `errors='coerce'` to safely transform numbers from text formats. Applied localized median and mode imputations to handle missing data points seamlessly and preserve row volume before plotting.


2. **Distribution Profiling:** Constructed a 30-bin frequency histogram using `plt.hist()` to evaluate the geometric distribution of sales volume.


3. **Cross-Categorical Group Variance Evaluation:** Programmatically isolated records by their distinct `category` group and mapped out a box-and-whisker plot via `plt.boxplot()` to compare profit distributions and locate anomalous outliers.


4. **Bivariate Relationship Analysis:** Used `plt.scatter()` to cross-examine interaction trends between promotional discount rates and net profit outcomes.


5. **Libraries Utilized:** `pandas` for structural manipulation, `numpy` for missing value configurations, and `matplotlib.pyplot` for creating and saving the visualizations.



---

## 4. Code and Outputs

```python
# Core visualization segment from guided_student_notebook_5.ipynb[cite: 6]
plt.rcParams.update({'font.size': 10, 'axes.grid': True, 'grid.alpha': 0.3})

# Chart 1: Sales Distribution Profile
plt.figure(figsize=(7, 4))
plt.hist(work_vEDA['sales'], bins=30, color='royalblue', edgecolor='black', alpha=0.7)
plt.title('Sales Volume Distribution Profile')
plt.xlabel('Sales Value ($)')
plt.ylabel('Frequency (Transaction Count)')
plt.savefig(OUT / 'sales_distribution.png', dpi=160, bbox_inches='tight')
plt.close()

# Chart 2: Profit Distribution Across Categories (API Fix Applied)
plt.figure(figsize=(7, 4))
categories = work_vEDA['category'].unique()
profit_data = [work_vEDA[work_vEDA['category'] == cat]['profit'].dropna() for cat in categories]
plt.boxplot(profit_data, tick_labels=categories, patch_artist=True, 
            boxprops=dict(facecolor='lightblue', color='navy'),
            medianprops=dict(color='crimson', linewidth=1.5))
plt.title('Profit Distribution Variability Across Product Categories')
plt.xlabel('Product Category')
plt.ylabel('Profit Margin ($)')
plt.savefig(OUT / 'profit_by_category.png', dpi=160, bbox_inches='tight')
plt.close()

# Chart 3: Discount vs Profit Relationship
plt.figure(figsize=(7, 4))
plt.scatter(work_vEDA['discount'], work_vEDA['profit'], color='darkorange', alpha=0.6, edgecolor='white')
plt.title('Impact of Promotional Discounts on Net Profit Margins')
plt.xlabel('Discount Rate (Percentage/Ratio)')
plt.ylabel('Net Profit ($)')
plt.savefig(OUT / 'discount_vs_profit.png', dpi=160, bbox_inches='tight')
plt.close()

```

### Generated Visual Assets (`outputs/`):

* `sales_distribution.png`

* `profit_by_category.png`

* `discount_vs_profit.png`


---

## 5. Statistical Interpretation

* **Sales Distribution:** The resulting histogram reveals a heavily right-skewed distribution profile. While the typical transaction is small to moderate, the long right tail stretches to an extreme upper bound of $26,323.26, indicating that overall revenue is highly reliant on a small number of massive orders.


* **Profit Variance by Category:** The box-and-whisker plot demonstrates that while median profit values sit within a functional range across categories, the distribution spreads out dramatically into negative territory, dropping to an extreme lower bound of -$6,417.80 across multiple product classes.


* **Discount vs. Profit Relationship:** The scatter plot uncovers a strong negative bivariate relationship between the two variables. As the promotional discount rate edges closer to its 20% limit, net profit outcomes systematically drop, transforming high-volume orders into major financial losses. This confirms that aggressive discounting directly drives margin erosion across the operation.



---

## 6. Conclusion

* **The main finding is** that extreme operational profit volatility and deep margin deficits are systematically driven by high promotional discount rates across all product categories.


* **The evidence is** the clear downward trend in the bivariate scatter plot as discount rates increase, alongside comparative category box plots that reveal wide margin variations stretching down to a minimum loss of -$6,417.80.


* **This matters because** continuing to push high volume through aggressive promotional discounting will lead to further margin erosion and severe bottom-line losses instead of driving sustainable business growth.


* **One limitation is** that these visual correlations show a clear relationship between variables but do not quantify precise statistical significance or account for interacting factors like product type or region.


* **My recommendation is** to immediately implement strict guardrails on promotional discount limits to stop margin leakage, and transition directly to the next practical module to formally validate and isolate outliers.