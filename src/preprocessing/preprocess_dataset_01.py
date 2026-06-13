from pathlib import Path
import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_CSV = PROJECT_ROOT / "data" / "raw" / "dataset_01_kaggle_pe" / "archive" / "data_file.csv"
OUT_DIR = PROJECT_ROOT / "data" / "processed" / "dataset_01_kaggle_pe"
OUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 80)
print("FIBF Dataset 01 Preprocessing")
print("=" * 80)

df = pd.read_csv(RAW_CSV)

print(f"Original shape: {df.shape}")

# ------------------------------------------------------------
# 1. Define label
# Dataset column: Benign
# Benign = 1 means benign
# Benign = 0 means ransomware/malicious
# For our experiments:
# target = 1 means ransomware/malicious
# target = 0 means benign
# ------------------------------------------------------------
df["target"] = 1 - df["Benign"]

print("\nClass distribution after target conversion:")
print(df["target"].value_counts().rename(index={0: "Benign", 1: "Ransomware/Malicious"}))

# ------------------------------------------------------------
# 2. Drop non-feature columns
# FileName and md5Hash are identifiers, not learning features.
# Benign is original label, target is new label.
# ------------------------------------------------------------
drop_cols = ["FileName", "md5Hash", "Benign", "target"]
feature_cols = [col for col in df.columns if col not in drop_cols]

X = df[feature_cols].copy()
y = df["target"].copy()

print(f"\nNumber of features: {len(feature_cols)}")
print("Features:")
for col in feature_cols:
    print(f"- {col}")

# ------------------------------------------------------------
# 3. Safety cleaning
# ------------------------------------------------------------
X = X.replace([float("inf"), float("-inf")], pd.NA)
X = X.fillna(0)

# ------------------------------------------------------------
# 4. Train/validation/test split
# 70% train, 15% validation, 15% test
# Stratified split keeps class ratio stable.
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

# ------------------------------------------------------------
# 5. Scaling
# StandardScaler is fitted only on training data.
# This avoids data leakage.
# ------------------------------------------------------------
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

X_train_scaled = pd.DataFrame(X_train_scaled, columns=feature_cols)
X_val_scaled = pd.DataFrame(X_val_scaled, columns=feature_cols)
X_test_scaled = pd.DataFrame(X_test_scaled, columns=feature_cols)

# ------------------------------------------------------------
# 6. Save processed datasets
# ------------------------------------------------------------
train_df = X_train_scaled.copy()
train_df["target"] = y_train.reset_index(drop=True)

val_df = X_val_scaled.copy()
val_df["target"] = y_val.reset_index(drop=True)

test_df = X_test_scaled.copy()
test_df["target"] = y_test.reset_index(drop=True)

train_df.to_csv(OUT_DIR / "train.csv", index=False)
val_df.to_csv(OUT_DIR / "val.csv", index=False)
test_df.to_csv(OUT_DIR / "test.csv", index=False)

# Also save unscaled feature version for tree models if needed
raw_feature_df = X.copy()
raw_feature_df["target"] = y
raw_feature_df.to_csv(OUT_DIR / "full_unscaled.csv", index=False)

metadata = {
    "dataset_name": "Kaggle Ransomware Detection PE Feature Dataset",
    "raw_csv": str(RAW_CSV),
    "original_shape": list(df.shape),
    "feature_count": len(feature_cols),
    "features": feature_cols,
    "label_source": "Benign",
    "label_mapping": {
        "Benign=1": "benign",
        "Benign=0": "ransomware_or_malicious",
        "target=0": "benign",
        "target=1": "ransomware_or_malicious"
    },
    "split": {
        "train": len(train_df),
        "validation": len(val_df),
        "test": len(test_df)
    },
    "random_state": 42,
    "scaling": "StandardScaler fitted on training set only"
}

with open(OUT_DIR / "metadata.json", "w", encoding="utf-8") as f:
    json.dump(metadata, f, indent=4)

print("\nSaved files:")
print(OUT_DIR / "train.csv")
print(OUT_DIR / "val.csv")
print(OUT_DIR / "test.csv")
print(OUT_DIR / "full_unscaled.csv")
print(OUT_DIR / "metadata.json")

print("\nPreprocessing completed successfully.")