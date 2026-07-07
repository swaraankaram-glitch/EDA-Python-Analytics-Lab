# Report Template - P04: Categorical Analysis, Grouping and Pivot Tables

## 1. Objective
This practical grouped the retail operations dataset by categorical fields such as region, category, and channel to compare sales, profit, and quantity. The goal was to identify which segments contribute the most value and where performance differs across business dimensions.

## 2. Dataset Used
- Dataset file: retail_operations_messy.csv
- Number of rows: 481
- Number of columns: 13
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
