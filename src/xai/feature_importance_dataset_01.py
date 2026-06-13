from pathlib import Path
import warnings

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier

warnings.filterwarnings("ignore")

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data" / "processed" / "dataset_01_kaggle_pe"
TABLE_DIR = PROJECT_ROOT / "results" / "tables"
FIGURE_DIR = PROJECT_ROOT / "results" / "figures"

TABLE_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

train_path = DATA_DIR / "train.csv"
test_path = DATA_DIR / "test.csv"

print("=" * 80)
print("FIBF Dataset 01 Feature Importance Analysis")
print("=" * 80)

train_df = pd.read_csv(train_path)
test_df = pd.read_csv(test_path)

X_train = train_df.drop(columns=["target"])
y_train = train_df["target"]

X_test = test_df.drop(columns=["target"])
y_test = test_df["target"]

feature_names = X_train.columns.tolist()

models = {
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    ),

    "XGBoost": XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.9,
        colsample_bytree=0.9,
        objective="binary:logistic",
        eval_metric="logloss",
        random_state=42,
        n_jobs=-1
    ),

    "LightGBM": LGBMClassifier(
        n_estimators=300,
        learning_rate=0.05,
        num_leaves=31,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )
}

all_importances = []

for model_name, model in models.items():
    print(f"\nTraining {model_name} for feature importance...")
    model.fit(X_train, y_train)

    if hasattr(model, "feature_importances_"):
        importances = model.feature_importances_
    else:
        raise ValueError(f"{model_name} does not provide feature_importances_")

    importance_df = pd.DataFrame({
        "model": model_name,
        "feature": feature_names,
        "importance": importances
    })

    importance_df = importance_df.sort_values("importance", ascending=False)
    all_importances.append(importance_df)

    print(f"\nTop features for {model_name}:")
    print(importance_df.head(10).to_string(index=False))

    # Plot top 10 feature importance
    top_df = importance_df.head(10).sort_values("importance", ascending=True)

    plt.figure(figsize=(10, 6))
    plt.barh(top_df["feature"], top_df["importance"])
    plt.xlabel("Feature Importance")
    plt.ylabel("Feature")
    plt.title(f"Top 10 Feature Importances - {model_name}")
    plt.tight_layout()

    safe_name = model_name.lower().replace(" ", "_")
    fig_path = FIGURE_DIR / f"dataset_01_{safe_name}_feature_importance.png"
    plt.savefig(fig_path, dpi=300)
    plt.close()

    print(f"Saved figure: {fig_path}")

final_importance_df = pd.concat(all_importances, ignore_index=True)

out_csv = TABLE_DIR / "dataset_01_feature_importance.csv"
final_importance_df.to_csv(out_csv, index=False)

print("\n" + "=" * 80)
print("Feature importance analysis completed.")
print("=" * 80)
print(f"Saved table: {out_csv}")