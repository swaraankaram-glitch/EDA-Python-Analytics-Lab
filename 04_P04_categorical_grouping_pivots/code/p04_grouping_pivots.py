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
for col in ['quantity', 'unit_price', 'discount', 'sales', 'profit', 'delivery_days', 'customer_satisfaction']:
    if col in raw_df.columns:
        raw_df[col] = pd.to_numeric(raw_df[col], errors='coerce')

# Clean up a few obvious text issues
for col in ['region', 'category', 'product', 'channel']:
    if col in raw_df.columns:
        raw_df[col] = raw_df[col].astype(str).str.strip()

# Create pivot tables
pivot_region = raw_df.pivot_table(index='region', values=['sales', 'profit', 'quantity'], aggfunc='sum').reset_index()
pivot_region = pivot_region.sort_values('sales', ascending=False)
pivot_region.to_csv(OUT / 'pivot_region.csv', index=False)

pivot_category = raw_df.pivot_table(index='category', values=['sales', 'profit', 'quantity'], aggfunc='sum').reset_index()
pivot_category = pivot_category.sort_values('sales', ascending=False)
pivot_category.to_csv(OUT / 'pivot_category.csv', index=False)

pivot_channel = raw_df.pivot_table(index='channel', values=['sales', 'profit', 'quantity'], aggfunc='sum').reset_index()
pivot_channel = pivot_channel.sort_values('sales', ascending=False)
pivot_channel.to_csv(OUT / 'pivot_channel.csv', index=False)

# Create charts
for col, title in [('region', 'Sales by Region'), ('category', 'Sales by Category'), ('channel', 'Sales by Channel')]:
    if col == 'region':
        grouped = raw_df.groupby('region')['sales'].sum().sort_values(ascending=False)
    elif col == 'category':
        grouped = raw_df.groupby('category')['sales'].sum().sort_values(ascending=False)
    else:
        grouped = raw_df.groupby('channel')['sales'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(7, 4))
    grouped.plot(kind='bar', ax=ax, color='#4c78a8')
    ax.set_title(title)
    ax.set_ylabel('Total Sales')
    ax.set_xlabel(col.capitalize())
    fig.tight_layout()
    fig.savefig(OUT / f'{col}_sales.png', dpi=160, bbox_inches='tight')
    plt.close(fig)

# Rank-based insight
ranked_regions = raw_df.groupby('region').agg(
    total_sales=('sales', 'sum'),
    total_profit=('profit', 'sum'),
    total_quantity=('quantity', 'sum')
).reset_index()
ranked_regions['sales_rank'] = ranked_regions['total_sales'].rank(ascending=False, method='min').astype(int)
ranked_regions['profit_rank'] = ranked_regions['total_profit'].rank(ascending=False, method='min').astype(int)
ranked_regions.to_csv(OUT / 'regional_rankings.csv', index=False)

# Report
report_text = f"""# Report Template - P04: Categorical Analysis, Grouping and Pivot Tables

## 1. Objective
This practical grouped the retail operations dataset by categorical fields such as region, category, and channel to compare sales, profit, and quantity. The goal was to identify which segments contribute the most value and where performance differs across business dimensions.

## 2. Dataset Used
- Dataset file: {RAW.name}
- Number of rows: {len(raw_df)}
- Number of columns: {len(raw_df.columns)}
- Key columns: region, category, channel, sales, profit, quantity

## 3. Method
The analysis loaded the shared CSV with pandas, converted the numeric columns to numeric data types, and built pivot tables grouped by region, category, and channel. Bar charts were then created to visualize the aggregated sales performance by each grouping variable.

## 4. Code and Outputs
Key outputs created in the outputs folder:
- pivot_region.csv
- pivot_category.csv
- pivot_channel.csv
- regional_rankings.csv
- sales bar charts by region, category, and channel

## 5. Statistical Interpretation
The pivot tables show that sales, profit, and quantity are not evenly distributed across segments. Some regions and categories clearly outperform others in total sales, while the channel split reveals which route is driving the most revenue and volume. Ranking the regions helps highlight which segments deserve focused attention.

## 6. Conclusion
- The main finding is that performance is concentrated in a few categorical segments rather than spread evenly across the full dataset.
- The evidence is the pivot tables and sales charts, which show clear differences in totals for region, category, and channel.
- This matters because it helps prioritize where to focus sales, inventory, or marketing effort.
- One limitation is that the analysis uses total values rather than averages, so large-volume segments can dominate the picture.
- My recommendation is to use these pivot outputs to identify high-performing segments and examine whether their performance is driven by volume, pricing, or profitability.
"""
(REPORTS / 'report_template.md').write_text(report_text, encoding='utf-8')

print('Completed P04 analysis and wrote outputs to', OUT)
print(pivot_region.to_string(index=False))
print('\n' + pivot_category.to_string(index=False))
print('\n' + pivot_channel.to_string(index=False))
