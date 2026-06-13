from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_CSV = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "dataset_02_api_sequences"
    / "archive"
    / "dynamic_api_call_sequence_per_malware_100_0_306.csv"
)

OUT_DIR = PROJECT_ROOT / "data" / "processed" / "dataset_02_api_sequences"
OUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 80)
print("FIBF Dataset 02 API Sequence Preprocessing")
print("=" * 80)

df = pd.read_csv(RAW_CSV)

print(f"Original shape: {df.shape}")

# ------------------------------------------------------------
# 1. Basic validation
# ------------------------------------------------------------
sequence_cols = [f"t_{i}" for i in range(100)]

missing_cols = [col for col in sequence_cols + ["malware"] if col not in df.columns]
if missing_cols:
    raise ValueError(f"Missing required columns: {missing_cols}")

print("\nOriginal class distribution:")
print(df["malware"].value_counts().rename(index={0: "Benign", 1: "Malware"}))

# ------------------------------------------------------------
# 2. Remove exact duplicate rows
# ------------------------------------------------------------
before = len(df)
df = df.drop_duplicates()
after = len(df)

print(f"\nExact duplicate rows removed: {before - after}")

# ------------------------------------------------------------
# 3. Keep only sequence + label
# hash is an identifier, not a learning feature.
# ------------------------------------------------------------
data = df[sequence_cols + ["malware"]].copy()

# Ensure integer type
for col in sequence_cols + ["malware"]:
    data[col] = data[col].astype(int)

X = data[sequence_cols].copy()
y = data["malware"].copy()

print(f"\nFeature shape: {X.shape}")
print(f"Label shape: {y.shape}")

print("\nClass distribution after duplicate removal:")
print(y.value_counts().rename(index={0: "Benign", 1: "Malware"}))

# ------------------------------------------------------------
# 4. Vocabulary information
# API calls are already encoded as integer IDs.
# We need vocab_size for embedding layer.
# Add +1 because embedding index starts from 0.
# ------------------------------------------------------------
max_api_id = int(X.max().max())
min_api_id = int(X.min().min())
vocab_size = max_api_id + 1

print(f"\nMinimum API ID: {min_api_id}")
print(f"Maximum API ID: {max_api_id}")
print(f"Vocabulary size for embedding: {vocab_size}")
print(f"Sequence length: {len(sequence_cols)}")

# ------------------------------------------------------------
# 5. Stratified train/val/test split
# 70% train, 15% validation, 15% test
# ------------------------------------------------------------
X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)

print("\nSplit shapes:")
print(f"Train: {X_train.shape}, {y_train.shape}")
print(f"Validation: {X_val.shape}, {y_val.shape}")
print(f"Test: {X_test.shape}, {y_test.shape}")

print("\nTrain class distribution:")
print(y_train.value_counts().rename(index={0: "Benign", 1: "Malware"}))

print("\nValidation class distribution:")
print(y_val.value_counts().rename(index={0: "Benign", 1: "Malware"}))

print("\nTest class distribution:")
print(y_test.value_counts().rename(index={0: "Benign", 1: "Malware"}))

# ------------------------------------------------------------
# 6. Save CSV files
# ------------------------------------------------------------
train_df = X_train.copy()
train_df["malware"] = y_train

val_df = X_val.copy()
val_df["malware"] = y_val

test_df = X_test.copy()
test_df["malware"] = y_test

train_df.to_csv(OUT_DIR / "train.csv", index=False)
val_df.to_csv(OUT_DIR / "val.csv", index=False)
test_df.to_csv(OUT_DIR / "test.csv", index=False)

# ------------------------------------------------------------
# 7. Save NumPy arrays for deep learning
# Shape:
# X = [samples, sequence_length]
# y = [samples]
# ------------------------------------------------------------
np.save(OUT_DIR / "X_train.npy", X_train.to_numpy(dtype=np.int64))
np.save(OUT_DIR / "y_train.npy", y_train.to_numpy(dtype=np.int64))

np.save(OUT_DIR / "X_val.npy", X_val.to_numpy(dtype=np.int64))
np.save(OUT_DIR / "y_val.npy", y_val.to_numpy(dtype=np.int64))

np.save(OUT_DIR / "X_test.npy", X_test.to_numpy(dtype=np.int64))
np.save(OUT_DIR / "y_test.npy", y_test.to_numpy(dtype=np.int64))

# ------------------------------------------------------------
# 8. Save metadata
# ------------------------------------------------------------
metadata = {
    "dataset_name": "Kaggle Malware API Call Sequence Dataset",
    "raw_csv": str(RAW_CSV),
    "original_shape": list(df.shape),
    "sequence_length": 100,
    "sequence_columns": sequence_cols,
    "label_column": "malware",
    "label_mapping": {
        "0": "benign",
        "1": "malware"
    },
    "min_api_id": min_api_id,
    "max_api_id": max_api_id,
    "vocab_size": vocab_size,
    "class_distribution": {
        "benign": int((y == 0).sum()),
        "malware": int((y == 1).sum())
    },
    "split": {
        "train": int(len(X_train)),
        "validation": int(len(X_val)),
        "test": int(len(X_test))
    },
    "random_state": 42,
    "notes": [
        "API calls are already integer encoded.",
        "This dataset is highly imbalanced.",
        "Use class weighting and report false positive rate."
    ]
}

with open(OUT_DIR / "metadata.json", "w", encoding="utf-8") as f:
    json.dump(metadata, f, indent=4)

print("\nSaved files:")
print(OUT_DIR / "train.csv")
print(OUT_DIR / "val.csv")
print(OUT_DIR / "test.csv")
print(OUT_DIR / "X_train.npy")
print(OUT_DIR / "y_train.npy")
print(OUT_DIR / "X_val.npy")
print(OUT_DIR / "y_val.npy")
print(OUT_DIR / "X_test.npy")
print(OUT_DIR / "y_test.npy")
print(OUT_DIR / "metadata.json")

print("\nPreprocessing completed successfully.")