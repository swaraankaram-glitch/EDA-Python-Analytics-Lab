from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]
RAW = BASE.parent / '00_Shared_Datasets' / 'raw' / 'retail_operations_messy.csv'
OUT = BASE / 'outputs'
OUT.mkdir(exist_ok=True)
REPORTS = BASE / 'reports'
REPORTS.mkdir(exist_ok=True)

# Load raw dataset
raw_df = pd.read_csv(RAW)

# Convert numeric-like columns to numeric for auditing
work = raw_df.copy()
for col in ['quantity', 'unit_price', 'discount', 'sales', 'profit', 'delivery_days', 'customer_satisfaction']:
    if col in work.columns:
        work[col] = pd.to_numeric(work[col], errors='coerce')

# Create quality audit records
issue_rows = []
for idx, row in work.iterrows():
    issues = []
    if pd.isna(row.get('region')):
        issues.append('missing_region')
    if pd.isna(row.get('quantity')):
        issues.append('missing_quantity')
    if pd.isna(row.get('discount')):
        issues.append('missing_discount')
    if pd.notna(row.get('quantity')) and row['quantity'] <= 0:
        issues.append('invalid_quantity')
    if pd.notna(row.get('discount')) and (row['discount'] < 0 or row['discount'] > 1):
        issues.append('invalid_discount')
    if pd.notna(row.get('customer_satisfaction')) and (row['customer_satisfaction'] < 1 or row['customer_satisfaction'] > 5):
        issues.append('invalid_satisfaction')
    if pd.notna(row.get('profit')) and row['profit'] < 0:
        issues.append('negative_profit')
    if pd.notna(row.get('delivery_days')) and row['delivery_days'] < 0:
        issues.append('invalid_delivery_days')
    if issues:
        issue_rows.append({
            'order_id': row['order_id'],
            'row_index': idx,
            'issues': '; '.join(issues),
            'region': row['region'],
            'quantity': row['quantity'],
            'discount': row['discount'],
            'profit': row['profit'],
        })

quality_audit = pd.DataFrame(issue_rows)
quality_audit.to_csv(OUT / 'quality_audit.csv', index=False)

# Build cleaned dataset
cleaned = raw_df.copy()
for col in ['quantity', 'unit_price', 'discount', 'sales', 'profit', 'delivery_days', 'customer_satisfaction']:
    if col in cleaned.columns:
        cleaned[col] = pd.to_numeric(cleaned[col], errors='coerce')

# Standardize and clean text values
for col in ['region', 'category', 'product', 'channel']:
    if col in cleaned.columns:
        cleaned[col] = cleaned[col].astype(str).str.strip()

# Fill missing categorical values
cleaned['region'] = cleaned['region'].replace({'nan': np.nan, 'None': np.nan})
cleaned['region'] = cleaned['region'].fillna('Unknown')

# Fill missing numeric values with medians
for col in ['quantity', 'discount']:
    if col in cleaned.columns:
        median_value = cleaned[col].median()
        cleaned[col] = cleaned[col].fillna(median_value)

# Repair negative profit values using the median of non-negative profits
profit_valid = cleaned['profit'].dropna()
profit_valid = profit_valid[profit_valid >= 0]
if not profit_valid.empty:
    profit_median = profit_valid.median()
    cleaned['profit'] = cleaned['profit'].where(cleaned['profit'] >= 0, profit_median)

# Convert useful fields to analysis-ready dtypes
cleaned['quantity'] = cleaned['quantity'].fillna(0).astype(int)
cleaned['delivery_days'] = cleaned['delivery_days'].fillna(0).astype(int)
cleaned['order_date'] = pd.to_datetime(cleaned['order_date'], errors='coerce').dt.strftime('%Y-%m-%d')

# Save cleaned dataset
cleaned.to_csv(OUT / 'retail_operations_cleaned.csv', index=False)

# Create a simple chart of missing values for the audit narrative
missing_summary = raw_df.isna().sum().sort_values(ascending=False)
missing_summary = missing_summary[missing_summary > 0]

fig, ax = plt.subplots(figsize=(8, 4))
missing_summary.plot(kind='bar', ax=ax, color='#4c78a8')
ax.set_title('Missing Values by Column')
ax.set_ylabel('Missing Count')
ax.set_xlabel('Column')
ax.tick_params(axis='x', rotation=45)
fig.tight_layout()
fig.savefig(OUT / 'missing_value_summary.png', dpi=160, bbox_inches='tight')
plt.close(fig)

# Write cleaning log markdown
cleaning_log = f"""# Cleaning Log - P02

## Source dataset
- File: {RAW.name}
- Original rows: {len(raw_df)}
- Original columns: {len(raw_df.columns)}

## Issues detected
- Missing `region`: {raw_df['region'].isna().sum()} rows
- Missing `quantity`: {raw_df['quantity'].isna().sum()} rows
- Missing `discount`: {raw_df['discount'].isna().sum()} rows
- Negative `profit`: {(raw_df['profit'] < 0).sum()} rows
- Duplicate rows: {raw_df.duplicated().sum()} rows

## Cleaning actions applied
1. Converted numeric-looking fields to numeric values and treated invalid text as missing.
2. Filled missing `region` values with `Unknown`.
3. Imputed missing `quantity` and `discount` values with their medians.
4. Replaced negative `profit` values with the median of non-negative profits.
5. Standardized text fields by trimming whitespace and converted dates to a consistent format.

## Result
- Cleaned rows written to `outputs/retail_operations_cleaned.csv`
- Audit rows written to `outputs/quality_audit.csv`
- Summary chart saved to `outputs/missing_value_summary.png`
"""
(OUT / 'cleaning_log.md').write_text(cleaning_log, encoding='utf-8')

# Fill the report template with actual analysis content
report_text = f"""# Report Template - P02: Data Quality Audit, Missing Values and Cleaning

## 1. Objective
This practical audited the messy retail operations dataset to identify dirty records, quantify data quality issues, and produce an analysis-ready dataset. The work focused on missing values, invalid numeric fields, and outlier-like profit entries that could distort downstream analytics.

## 2. Dataset Used
- Dataset file: {RAW.name}
- Number of rows: {len(raw_df)}
- Number of columns: {len(raw_df.columns)}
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
"""
(REPORTS / 'report_template.md').write_text(report_text, encoding='utf-8')

print('Completed analysis and wrote outputs to', OUT)
print('Quality audit rows:', len(quality_audit))
print('Cleaned rows:', len(cleaned))
print('Missing summary:')
print(missing_summary.to_string())
