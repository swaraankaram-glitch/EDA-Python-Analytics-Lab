# Report Template - P02: Data Quality Audit, Missing Values and Cleaning

## 1. Objective
This practical audited the messy retail operations dataset to identify dirty records, quantify data quality issues, and produce an analysis-ready dataset. The work focused on missing values, invalid numeric fields, and outlier-like profit entries that could distort downstream analytics.

## 2. Dataset Used
- Dataset file: retail_operations_messy.csv
- Number of rows: 481
- Number of columns: 13
- Key columns: order_id, order_date, region, category, product, channel, quantity, unit_price, discount, sales, profit, delivery_days, customer_satisfaction

## 3. Method
The analysis started by loading the CSV file and converting numeric-looking columns to numeric values so missing or non-numeric entries could be detected reliably. I then built a row-level quality audit to flag missing values and negative profit records, applied targeted cleaning steps, and saved the repaired dataset alongside a markdown log and a chart summarizing missing values.

## 4. Code and Outputs
Key outputs created in the outputs folder:
- quality_audit.csv
- cleaning_log.md
- retail_operations_cleaned.csv
- missing_value_summary.png

## 5. Statistical Interpretation
The dataset had 481 rows and 13 columns. The main quality issues were concentrated in a small number of records: 2 rows were missing region values, 3 rows were missing quantity, 2 rows were missing discount, and 2 rows had negative profit values. There were no duplicate records, which means the dataset was structurally unique even though some rows were incomplete. The missing-value chart shows the largest gaps were in region, quantity, and discount, so these fields needed the most attention before analysis.

## 6. Conclusion
- The main finding is that the dataset is usable after light cleaning, but it contains a small set of dirty rows that would distort summary metrics if left unchanged.
- The evidence is the audit file with 9 flagged rows and the missing-value summary chart, which shows the most frequent issues in region, quantity, and discount.
- This matters because incomplete or invalid values can bias descriptive statistics, segment comparisons, and business reporting.
- One limitation is that the dataset does not provide a business rule for every suspicious field, so some repairs are based on sensible defaults rather than a perfect source-of-truth correction.
- My recommendation is to use the cleaned dataset for analysis and review the flagged rows with the source system before any operational decision is made.
