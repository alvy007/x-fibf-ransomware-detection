from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

csv_path = PROJECT_ROOT / "data" / "raw" / "dataset_01_kaggle_pe" / "archive" / "data_file.csv"

print("=" * 80)
print("FIBF Dataset 01 Inspection")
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

print("\n[6] Possible label columns")
possible_label_cols = []
keywords = ["label", "class", "target", "type", "category", "malware", "ransomware"]

for col in df.columns:
    col_lower = str(col).lower()
    if any(key in col_lower for key in keywords):
        possible_label_cols.append(col)

if possible_label_cols:
    print("Possible label columns found:")
    for col in possible_label_cols:
        print(f"- {col}")
        print(df[col].value_counts(dropna=False))
else:
    print("No obvious label column found by name.")
    print("Showing unique counts for last 5 columns:")
    for col in df.columns[-5:]:
        print(f"\nColumn: {col}")
        print(df[col].value_counts(dropna=False).head(10))

print("\n[7] Numeric column summary")
numeric_cols = df.select_dtypes(include=["int64", "float64", "int32", "float32"]).columns
print(f"Numeric columns: {len(numeric_cols)}")
print(df[numeric_cols].describe().T.head(20))

print("\n[8] Duplicate rows")
print(f"Duplicate rows: {df.duplicated().sum()}")

print("\nInspection completed successfully.")