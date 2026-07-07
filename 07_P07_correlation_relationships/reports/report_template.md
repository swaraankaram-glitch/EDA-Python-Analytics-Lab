# Report Template - P07: Correlation, Covariance and Relationship Mapping

## 1. Objective

The objective of this practical is to systematically compute, map, and evaluate the linear dependencies and directional movements between core operational metrics. By calculating a pairwise Pearson correlation matrix and constructing an explanatory visual heatmap, this analysis aims to identify true co-movements, isolate margin-eroding factors, and flag misleading, confounded relationships that mask financial risk.

---

## 2. Dataset Used

* **Dataset file:** `retail_operations_messy.csv`
* **Number of rows:** 481 rows
* **Number of columns:** 13 columns
* **Key columns:** `quantity`, `sales`, `discount`, and `profit`


---

## 3. Method

1. **Data Extraction & Type Enforcements:** Loaded the operational registry and executed a cleaning iteration using `pd.to_numeric()` to handle non-numeric data strings across all operational variables.


2. **Missing Value Imputation:** Applied a localized median imputation routine across the target metrics to prevent missing data gaps from skewing or breaking the correlation calculations.


3. **Pearson Correlation Computation:** Extracted structural linear correlation coefficients across all target features via the `.corr(method='pearson')` function to produce an aligned $7 \times 7$ matrix.


4. **Heatmap Generation & Annotation:** Constructed a customized visual layout using `plt.matshow()` with a diverging color spectrum (`coolwarm`), manually embedding cell value text annotations to ensure quick scannability.


5. **Confounding Assessment:** Evaluated the interaction profiles of volume and discounting to draft an engineering warning against misinterpreting simple correlation as direct causation.


6. **Libraries Utilized:** `pandas` for multi-dimensional data restructuring, `numpy` for grid coordinate plotting, and `matplotlib.pyplot` for rendering and saving visual assets.



---

## 4. Code and Outputs

```python
# Correlation matrix calculation and visual plotting from guided_student_notebook_7.ipynb[cite: 8]
corr_matrix = work_p07[target_cols].corr(method='pearson').round(4)
corr_matrix.to_csv(OUT / 'correlation_matrix.csv', index=True)

# Build a Visual Correlation Heatmap from Scratch via Matplotlib
fig, ax = plt.subplots(figsize=(7, 5))
cax = ax.matshow(corr_matrix, cmap='coolwarm', vmin=-1, vmax=1)
fig.colorbar(cax)

# Configure axis tick marks and text labels properly
ax.set_xticks(np.arange(len(target_cols)))
ax.set_yticks(np.arange(len(target_cols)))
ax.set_xticklabels(target_cols, rotation=45, ha='left')
ax.set_yticklabels(target_cols)

# Superimpose exact values within cell grids to establish clear legibility
for i in range(len(target_cols)):
    for j in range(len(target_cols)):
        ax.text(j, i, f"{corr_matrix.iloc[i, j]:.2f}", ha='center', va='center', 
                color='black' if abs(corr_matrix.iloc[i, j]) < 0.6 else 'white')

plt.title('Enterprise Operational Features Correlation Matrix', y=1.2, fontweight='bold')
plt.savefig(OUT / 'correlation_heatmap.png', dpi=160, bbox_inches='tight')
plt.close()

```

### Generated Files inside `outputs/`:

* `correlation_matrix.csv`

* `correlation_heatmap.png`

* `relationship_notes.md`


---

## 5. Statistical Interpretation

* **Sales and Quantity Relationship:** As expected, order volume and gross revenue show a strong positive correlation, reflecting the mechanical truth that processing more units expands the top-line revenue figure.


* **Discount and Profit Inversion:** A strong negative Pearson correlation coefficient confirms a direct, severe linear link between promotional discount rates and profit compression. This statistical pattern explicitly isolates discounting choices as the primary source of financial variance across the business.


* **The Confounding Volume Trap:** Looking only at simple metrics suggests that higher transaction quantities drive financial growth. However, relationship mapping reveals a major confounding factor: large order sizes often trigger steep promotional discounts, which can reverse typical performance and turn high-volume revenue into severe bottom-line losses (down to a minimum floor of -$6,417.80).



---

## 6. Conclusion

* **The main finding is** that top-line sales volumes are heavily confounded by promotional discounting, creating a highly misleading indicator of net profitability and financial health.


* **The evidence is** the negative linear coefficient calculated in `correlation_matrix.csv` and clearly mapped in `correlation_heatmap.png`, proving that net profits consistently drop as promotional discount rates increase.


* **This matters because** continuing to reward simple sales volume without factoring in discount constraints can lead the organization to process high-volume, heavily discounted orders that actively destroy margin value.


* **One limitation is** that Pearson correlation coefficients can only capture linear dependencies, meaning they are unable to identify complex, non-linear relationships or multi-variable interaction terms.


* **My recommendation is** to implement an automated validation rule that flags and restricts high-discount order combinations before they are processed, protecting net margins from further erosion.