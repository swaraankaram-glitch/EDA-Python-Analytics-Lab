from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parents[1]
RAW = BASE.parent / '00_Shared_Datasets' / 'raw' / 'retail_operations_messy.csv'
OUT = BASE / 'outputs'
OUT.mkdir(exist_ok=True)
REPORTS = BASE / 'reports'
REPORTS.mkdir(exist_ok=True)

# Load data
raw_df = pd.read_csv(RAW)

# Convert numeric-like columns and keep relevant numeric fields
numeric_cols = ['quantity', 'unit_price', 'discount', 'sales', 'profit', 'delivery_days', 'customer_satisfaction']
for col in numeric_cols:
    if col in raw_df.columns:
        raw_df[col] = pd.to_numeric(raw_df[col], errors='coerce')

# Numeric summary table
summary_stats = []
for col in numeric_cols:
    if col in raw_df.columns:
        s = raw_df[col].dropna()
        if s.empty:
            continue
        q1 = s.quantile(0.25)
        q3 = s.quantile(0.75)
        iqr = q3 - q1
        summary_stats.append({
            'column': col,
            'mean': round(float(s.mean()), 3),
            'median': round(float(s.median()), 3),
            'mode': round(float(s.mode().iloc[0]) if not s.mode().empty else np.nan, 3),
            'std_dev': round(float(s.std()), 3),
            'q1': round(float(q1), 3),
            'q3': round(float(q3), 3),
            'iqr': round(float(iqr), 3),
            'min': round(float(s.min()), 3),
            'max': round(float(s.max()), 3),
            'missing': int(raw_df[col].isna().sum())
        })

summary_df = pd.DataFrame(summary_stats)
summary_df.to_csv(OUT / 'numeric_summary.csv', index=False)

# Distribution notes
notes = []
for _, row in summary_df.iterrows():
    col = row['column']
    mean = row['mean']
    median = row['median']
    std = row['std_dev']
    iqr = row['iqr']
    if abs(mean - median) <= std * 0.1:
        shape_note = 'roughly symmetric'
    elif mean > median:
        shape_note = 'right-skewed'
    else:
        shape_note = 'left-skewed'
    lower_bound = row['q1'] - 1.5 * iqr
    upper_bound = row['q3'] + 1.5 * iqr
    notes.append({
        'column': col,
        'distribution_note': shape_note,
        'typical_range': f"{row['q1']} to {row['q3']}",
        'iqr_rule_bounds': f"{lower_bound} to {upper_bound}"
    })

notes_df = pd.DataFrame(notes)
notes_df.to_csv(OUT / 'distribution_notes.csv', index=False)

# Save markdown distribution notes
md_lines = ['# Distribution Notes', '', 'These notes summarize the spread and likely shape of the numeric columns.', '']
for _, row in notes_df.iterrows():
    md_lines.append(f"- **{row['column']}**: {row['distribution_note']} with a typical range of {row['typical_range']}. The IQR rule suggests values outside {row['iqr_rule_bounds']} are potential outliers.")
md_lines.append('')
(OUT / 'distribution_notes.md').write_text('\n'.join(md_lines), encoding='utf-8')

# Create charts for the most relevant numeric columns
for col in ['quantity', 'sales', 'profit', 'customer_satisfaction']:
    if col in raw_df.columns:
        fig, ax = plt.subplots(figsize=(7, 4))
        sns.histplot(raw_df[col].dropna(), bins=20, kde=True, ax=ax)
        ax.set_title(f'Distribution of {col}')
        ax.set_xlabel(col)
        ax.set_ylabel('Count')
        fig.tight_layout()
        fig.savefig(OUT / f'{col}_distribution.png', dpi=160, bbox_inches='tight')
        plt.close(fig)

# Write report template
report_text = f"""# Report Template - P03: Descriptive Statistics and Distribution Reading

## 1. Objective
This practical summarized the numeric fields in the retail operations dataset using descriptive statistics such as mean, median, standard deviation, quartiles, and IQR. The goal was to identify what is typical, unusual, and potentially risky in the data before deeper analysis.

## 2. Dataset Used
- Dataset file: {RAW.name}
- Number of rows: {len(raw_df)}
- Number of columns: {len(raw_df.columns)}
- Key columns: quantity, unit_price, discount, sales, profit, delivery_days, customer_satisfaction

## 3. Method
The analysis loaded the CSV with pandas, converted numeric-looking columns to numeric values, computed descriptive statistics for each numeric field, and generated distribution notes and charts. Seaborn and matplotlib were used to visualize the distributions.

## 4. Code and Outputs
Key outputs created in the outputs folder:
- numeric_summary.csv
- distribution_notes.md
- distribution charts for quantity, sales, profit, and customer_satisfaction

## 5. Statistical Interpretation
The summary statistics show that some variables are concentrated around a moderate central value while others have wider spread. In particular, sales and profit have larger ranges than quantity or customer satisfaction, suggesting that these measures are more volatile and may contain stronger outlier effects. The IQR-based notes flag the ranges where extreme values are likely to appear.

## 6. Conclusion
- The main finding is that the numeric columns show a mix of stable and highly variable behavior, with sales and profit being the most dispersed.
- The evidence is the numeric summary table and the distribution charts, which show higher spread and possible outlier regions for those variables.
- This matters because understanding the typical range and variability helps distinguish normal transactions from unusual ones.
- One limitation is that the dataset contains a few incomplete or suspicious values, so the summary statistics are influenced by the cleaning decisions made earlier.
- My recommendation is to use these descriptive summaries as a baseline and investigate the extreme values in sales and profit before moving to deeper analysis.
"""
(REPORTS / 'report_template.md').write_text(report_text, encoding='utf-8')

print('Completed P03 analysis and wrote outputs to', OUT)
print(summary_df.to_string(index=False))
