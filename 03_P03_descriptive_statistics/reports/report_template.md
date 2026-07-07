# Report Template - P03: Descriptive Statistics and Distribution Reading

## 1. Objective
This practical summarized the numeric fields in the retail operations dataset using descriptive statistics such as mean, median, standard deviation, quartiles, and IQR. The goal was to identify what is typical, unusual, and potentially risky in the data before deeper analysis.

## 2. Dataset Used
- Dataset file: retail_operations_messy.csv
- Number of rows: 481
- Number of columns: 13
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
