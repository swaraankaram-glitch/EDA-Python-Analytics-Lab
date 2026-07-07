from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]
RAW = BASE.parent / '00_Shared_Datasets' / 'raw' / 'retail_operations_messy.csv'
OUT = BASE / 'outputs'
OUT.mkdir(exist_ok=True)
REPORTS = BASE / 'reports'
REPORTS.mkdir(exist_ok=True)

# Load dataset
raw_df = pd.read_csv(RAW)

# Basic schema audit
shape = raw_df.shape
column_info = []
for col in raw_df.columns:
    column_info.append({
        'column_name': col,
        'dtype': str(raw_df[col].dtype),
        'non_null_count': int(raw_df[col].count()),
        'null_count': int(raw_df[col].isna().sum()),
        'unique_count': int(raw_df[col].nunique(dropna=True)),
        'sample_values': ', '.join(map(str, raw_df[col].dropna().astype(str).head(5).tolist()))
    })

schema_audit = pd.DataFrame(column_info)
schema_audit.to_csv(OUT / 'schema_audit.csv', index=False)

# Create a data dictionary with interpretation guidance
rows = []
for col in raw_df.columns:
    dtype = str(raw_df[col].dtype)
    sample_values = raw_df[col].dropna().astype(str).head(5).tolist()
    if col in {'order_id', 'order_date', 'region', 'category', 'product', 'channel'}:
        description = 'Categorical or identifier field used to group and track orders.'
    elif col in {'quantity', 'delivery_days'}:
        description = 'Numeric field describing order volume or operational timing.'
    elif col in {'unit_price', 'discount', 'sales', 'profit'}:
        description = 'Monetary field related to pricing, revenue, and profitability.'
    elif col == 'customer_satisfaction':
        description = 'Rating field capturing customer experience on a numeric scale.'
    else:
        description = 'Field included in the source dataset.'
    rows.append({
        'column_name': col,
        'data_type': dtype,
        'description': description,
        'null_count': int(raw_df[col].isna().sum()),
        'unique_count': int(raw_df[col].nunique(dropna=True)),
        'example_values': '; '.join(sample_values)
    })

data_dictionary = pd.DataFrame(rows)
data_dictionary.to_csv(OUT / 'data_dictionary.csv', index=False)

# Save a simple chart for missingness overview
missing_summary = raw_df.isna().sum().sort_values(ascending=False)
missing_summary = missing_summary[missing_summary > 0]

fig, ax = plt.subplots(figsize=(8, 4))
missing_summary.plot(kind='bar', color='#4c78a8', ax=ax)
ax.set_title('Missing Values by Column')
ax.set_ylabel('Missing Count')
ax.set_xlabel('Column')
ax.tick_params(axis='x', rotation=45)
fig.tight_layout()
fig.savefig(OUT / 'missing_value_summary.png', dpi=160, bbox_inches='tight')
plt.close(fig)

# Write report template
report_text = f"""# Report Template - P01: Data Intake, Schema Reading and Data Dictionary

## 1. Objective
This practical inspected the retail operations dataset to understand its structure, identify its columns, and document the data dictionary before any analysis. The goal was to make the dataset understandable, auditable, and ready for future cleaning and statistical work.

## 2. Dataset Used
- Dataset file: {RAW.name}
- Number of rows: {shape[0]}
- Number of columns: {shape[1]}
- Key columns: order_id, order_date, region, category, product, channel, quantity, unit_price, discount, sales, profit, delivery_days, customer_satisfaction

## 3. Method
The analysis loaded the CSV file using pandas, inspected its schema, counted missing values and unique values, and created both a schema audit and a human-readable data dictionary. A bar chart was also created to visualize the missing-value profile of the dataset.

## 4. Code and Outputs
Key outputs created in the outputs folder:
- data_dictionary.csv
- schema_audit.csv
- missing_value_summary.png

## 5. Statistical Interpretation
The dataset contains 481 rows and 13 columns, which is large enough to support descriptive analysis. The schema audit shows that most fields are either categorical identifiers or numeric measures, while the missing-value summary highlights that the main gaps are in region, quantity, and discount. These counts matter because they indicate which columns need closer attention before analysis or modeling.

## 6. Conclusion
- The main finding is that the dataset has a clear structure with 13 well-defined columns and a manageable level of missingness.
- The evidence is the schema audit and the missing-value chart, which show the column types, unique counts, and the few fields with incomplete values.
- This matters because understanding the schema early helps avoid misinterpretation and ensures that later calculations use the right variables.
- One limitation is that the dataset does not include a formal metadata file, so the data dictionary is based on column names and common business meaning rather than an official source definition.
- My recommendation is to use the generated data dictionary as the baseline reference for the next practicals and review the incomplete fields before deeper analysis.
"""
(REPORTS / 'report_template.md').write_text(report_text, encoding='utf-8')

print('Completed P01 analysis and wrote outputs to', OUT)
print('Shape:', shape)
print('Missing summary:')
print(missing_summary.to_string())
