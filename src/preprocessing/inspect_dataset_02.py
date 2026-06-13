from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

csv_path = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "dataset_02_api_sequences"
    / "archive"
    / "dynamic_api_call_sequence_per_malware_100_0_306.csv"
)

print("=" * 80)
print("FIBF Dataset 02 API Sequence Inspection")
print("=" * 80)

print(f"\nCSV path: {csv_path}")

if not csv_path.exists():
    raise FileNotFoundError(f"CSV file not found: {csv_path}")

df = pd.read_csv(csv_path)

print("\n[1] Dataset shape")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\n[2] Column names")
for i, col in enumerate(df.columns, start=1):
    print(f"{i:02d}. {col}")

print("\n[3] First 5 rows")
print(df.head())

print("\n[4] Data types")
print(df.dtypes)

print("\n[5] Missing values")
missing = df.isnull().sum()
missing = missing[missing > 0]
if len(missing) == 0:
    print("No missing values found.")
else:
    print(missing)

print("\n[6] Unique count per column")
for col in df.columns:
    print(f"{col}: {df[col].nunique()} unique values")

print("\n[7] Possible label columns")
keywords = ["label", "class", "type", "malware", "family", "target"]
possible_label_cols = []

for col in df.columns:
    if any(k in col.lower() for k in keywords):
        possible_label_cols.append(col)

if possible_label_cols:
    for col in possible_label_cols:
        print(f"\nColumn: {col}")
        print(df[col].value_counts(dropna=False).head(20))
else:
    print("No obvious label column found.")
    print("\nValue counts of last 5 columns:")
    for col in df.columns[-5:]:
        print(f"\nColumn: {col}")
        print(df[col].value_counts(dropna=False).head(20))

print("\n[8] Sample row details")
sample = df.iloc[0]
for col in df.columns:
    value = sample[col]
    value_str = str(value)
    if len(value_str) > 300:
        value_str = value_str[:300] + "..."
    print(f"{col}: {value_str}")

print("\nInspection completed successfully.")