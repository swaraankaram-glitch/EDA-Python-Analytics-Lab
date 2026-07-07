from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

candidates = [
    Path('..') / '00_Shared_Datasets',
    Path('00_Shared_Datasets'),
    Path.cwd().parent / '00_Shared_Datasets',
    Path.cwd() / '00_Shared_Datasets',
]
BASE = next((path for path in candidates if (path / 'raw' / 'retail_operations_messy.csv').exists()), candidates[0])
RAW = BASE / 'raw' / 'retail_operations_messy.csv'
print('Dataset path:', RAW)

df = pd.read_csv(RAW)
df.head()


# --- P01 Step 1: Basic shape ---
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")
print()
print("Column names:")
print(list(df.columns))


# --- P01 Step 2: Schema table (dtype, missing, unique, sample) ---
schema = pd.DataFrame({
    'column': df.columns,
    'dtype': [str(df[col].dtype) for col in df.columns],
    'missing_count': [df[col].isna().sum() for col in df.columns],
    'missing_pct': [round(df[col].isna().mean() * 100, 2) for col in df.columns],
    'unique_count': [df[col].nunique(dropna=True) for col in df.columns],
    'sample_value': [df[col].dropna().iloc[0] if df[col].dropna().shape[0] else '' for col in df.columns],
})
schema


# --- P01 Step 3: Quick look at value ranges for numeric columns ---
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
df[numeric_cols].describe().T


# --- P01 Step 4: Quick look at categories for object/text columns ---
categorical_cols = df.select_dtypes(include='object').columns.tolist()

for col in categorical_cols:
    n_unique = df[col].nunique(dropna=True)
    print(f"\n{col} — {n_unique} unique values")
    if n_unique <= 15:
        print(df[col].value_counts(dropna=False))
    else:
        print(df[col].value_counts(dropna=False).head(10))

    

# --- P01 Step 5: Flag columns that look date-like but aren't parsed as dates ---
date_like_cols = [c for c in df.columns if 'date' in c.lower()]
for col in date_like_cols:
    print(f"{col}: dtype = {df[col].dtype}")
    print(df[col].dropna().head(3).tolist())


# --- P01 Step 6: Manual data dictionary (student deliverable) ---
data_dictionary = pd.DataFrame([
    {'column': 'order_id',              'type': 'identifier',  'role': 'unique key',        'notes': 'One row per order; check for duplicates'},
    {'column': 'order_date',            'type': 'date-like',   'role': 'time grouping',     'notes': 'Likely needs pd.to_datetime(); check for bad formats'},
    {'column': 'region',                'type': 'categorical', 'role': 'grouping',          'notes': 'Check for inconsistent casing/spelling'},
    {'column': 'category',              'type': 'categorical', 'role': 'grouping',          'notes': 'Product category'},
    {'column': 'product',               'type': 'categorical', 'role': 'grouping/detail',   'notes': 'Specific product name'},
    {'column': 'channel',               'type': 'categorical', 'role': 'grouping',          'notes': 'e.g. Store, Online'},
    {'column': 'quantity',              'type': 'numeric',     'role': 'measure',           'notes': 'Check for negatives/zeros'},
    {'column': 'unit_price',            'type': 'numeric',     'role': 'measure',           'notes': 'Check for negatives/outliers'},
    {'column': 'discount',              'type': 'numeric',     'role': 'measure (0-1?)',    'notes': 'Verify range is a valid proportion'},
    {'column': 'sales',                 'type': 'numeric',     'role': 'target/measure',    'notes': 'Should roughly = quantity * unit_price * (1-discount)'},
    {'column': 'profit',                'type': 'numeric',     'role': 'target/measure',    'notes': 'Can be negative; check consistency vs sales'},
    {'column': 'delivery_days',         'type': 'numeric',     'role': 'measure',           'notes': 'Check for unrealistic values (0, negative, huge)'},
    {'column': 'customer_satisfaction', 'type': 'numeric',     'role': 'measure (rating)',  'notes': 'Check expected scale, e.g. 1-5'},
])
data_dictionary


# --- P01 Step 7: Student write-up prompt (fill in as markdown/text) ---
for col in df.columns:
    dtype = df[col].dtype
    missing = df[col].isna().sum()
    print(f"- `{col}`: {dtype} dtype, {missing} missing values → "
          f"{'needs cleaning' if missing > 0 else 'looks complete'}")