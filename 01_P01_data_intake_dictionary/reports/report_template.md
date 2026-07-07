# Report Template - P01: Data Intake, Schema Reading and Data Dictionary

## 1. Objective
This practical inspected the retail operations dataset to understand its structure, identify its columns, and document the data dictionary before any analysis. The goal was to make the dataset understandable, auditable, and ready for future cleaning and statistical work.

## 2. Dataset Used
- Dataset file: retail_operations_messy.csv
- Number of rows: 481
- Number of columns: 13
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
