from pathlib import Path
import warnings

import pandas as pd
import shap
import matplotlib.pyplot as plt

from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

warnings.filterwarnings("ignore")

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data" / "processed" / "dataset_01_kaggle_pe"
TABLE_DIR = PROJECT_ROOT / "results" / "tables"
FIGURE_DIR = PROJECT_ROOT / "results" / "figures"

TABLE_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 80)
print("FIBF Dataset 01 SHAP Explainability Analysis")
print("=" * 80)

train_df = pd.read_csv(DATA_DIR / "train.csv")
test_df = pd.read_csv(DATA_DIR / "test.csv")

X_train = train_df.drop(columns=["target"])
y_train = train_df["target"]

X_test = test_df.drop(columns=["target"])
y_test = test_df["target"]

print(f"Train shape: {X_train.shape}")
print(f"Test shape: {X_test.shape}")

# ------------------------------------------------------------
# 1. Train XGBoost model
# ------------------------------------------------------------
model = XGBClassifier(
    n_estimators=300,
    max_depth=6,
    learning_rate=0.05,
    subsample=0.9,
    colsample_bytree=0.9,
    objective="binary:logistic",
    eval_metric="logloss",
    random_state=42,
    n_jobs=-1
)

print("\nTraining XGBoost model...")
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

print("\nTest Performance:")
print(f"Accuracy : {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision: {precision_score(y_test, y_pred):.4f}")
print(f"Recall   : {recall_score(y_test, y_pred):.4f}")
print(f"F1-score : {f1_score(y_test, y_pred):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, y_prob):.4f}")

# ------------------------------------------------------------
# 2. Use a sample for SHAP
# SHAP can be slow on full test set.
# ------------------------------------------------------------
sample_size = min(1000, len(X_test))
X_shap = X_test.sample(n=sample_size, random_state=42)

print(f"\nSHAP sample size: {sample_size}")

# ------------------------------------------------------------
# 3. Compute SHAP values
# ------------------------------------------------------------
print("\nComputing SHAP values...")
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_shap)

# ------------------------------------------------------------
# 4. Global SHAP importance table
# ------------------------------------------------------------
mean_abs_shap = abs(shap_values).mean(axis=0)

shap_importance_df = pd.DataFrame({
    "feature": X_shap.columns,
    "mean_abs_shap_value": mean_abs_shap
}).sort_values("mean_abs_shap_value", ascending=False)

out_csv = TABLE_DIR / "dataset_01_xgboost_shap_importance.csv"
shap_importance_df.to_csv(out_csv, index=False)

print("\nTop 10 SHAP features:")
print(shap_importance_df.head(10).to_string(index=False))

print(f"\nSaved SHAP importance table: {out_csv}")

# ------------------------------------------------------------
# 5. SHAP summary bar plot
# ------------------------------------------------------------
plt.figure()
shap.summary_plot(
    shap_values,
    X_shap,
    plot_type="bar",
    show=False,
    max_display=10
)
plt.tight_layout()
bar_path = FIGURE_DIR / "dataset_01_xgboost_shap_summary_bar.png"
plt.savefig(bar_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Saved SHAP bar plot: {bar_path}")

# ------------------------------------------------------------
# 6. SHAP beeswarm plot
# ------------------------------------------------------------
plt.figure()
shap.summary_plot(
    shap_values,
    X_shap,
    show=False,
    max_display=10
)
plt.tight_layout()
beeswarm_path = FIGURE_DIR / "dataset_01_xgboost_shap_beeswarm.png"
plt.savefig(beeswarm_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Saved SHAP beeswarm plot: {beeswarm_path}")

print("\nSHAP analysis completed successfully.")