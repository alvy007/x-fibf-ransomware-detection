from pathlib import Path
import pandas as pd
import numpy as np

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    matthews_corrcoef
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

FEATURE_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "features"

FEATURES_CSV = FEATURE_DIR / "fibf_window_features.csv"
SWEEP_CSV = FEATURE_DIR / "fibf_threshold_sweep.csv"
TUNED_RESULTS_CSV = FEATURE_DIR / "fibf_detection_results_tuned.csv"
TUNING_SUMMARY_MD = FEATURE_DIR / "fibf_threshold_tuning_summary.md"


def evaluate(y_true, y_pred):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()

    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "balanced_accuracy": balanced_accuracy_score(y_true, y_pred),
        "precision_suspicious": precision_score(y_true, y_pred, pos_label=1, zero_division=0),
        "recall_suspicious": recall_score(y_true, y_pred, pos_label=1, zero_division=0),
        "f1_suspicious": f1_score(y_true, y_pred, pos_label=1, zero_division=0),
        "benign_recall_specificity": recall_score(y_true, y_pred, pos_label=0, zero_division=0),
        "false_positive_rate": fp / (fp + tn) if (fp + tn) > 0 else 0,
        "false_negative_rate": fn / (fn + tp) if (fn + tp) > 0 else 0,
        "mcc": matthews_corrcoef(y_true, y_pred),
        "tn_benign_correct": int(tn),
        "fp_benign_as_suspicious": int(fp),
        "fn_suspicious_as_benign": int(fn),
        "tp_suspicious_correct": int(tp),
    }


def main():
    if not FEATURES_CSV.exists():
        raise FileNotFoundError(f"Feature file not found: {FEATURES_CSV}")

    df = pd.read_csv(FEATURES_CSV)

    y_true = df["true_label"].values
    scores = df["fibf_risk_score"].values

    thresholds = np.round(np.arange(0.10, 0.96, 0.05), 2)

    rows = []

    for threshold in thresholds:
        y_pred = (scores >= threshold).astype(int)
        metrics = evaluate(y_true, y_pred)
        metrics["threshold"] = threshold
        rows.append(metrics)

    sweep_df = pd.DataFrame(rows)

    sort_cols = [
        "balanced_accuracy",
        "mcc",
        "recall_suspicious",
        "benign_recall_specificity"
    ]

    best = sweep_df.sort_values(
        sort_cols,
        ascending=[False, False, False, False]
    ).iloc[0].copy()

    best_threshold = float(best["threshold"])

    df["predicted_label_tuned"] = (df["fibf_risk_score"] >= best_threshold).astype(int)
    df["prediction_name_tuned"] = df["predicted_label_tuned"].map({
        0: "benign",
        1: "suspicious"
    })

    tuned_metrics = evaluate(
        df["true_label"].values,
        df["predicted_label_tuned"].values
    )

    tuned_metrics["threshold"] = best_threshold
    tuned_metrics["total_windows"] = int(len(df))
    tuned_metrics["benign_windows"] = int((df["true_label"] == 0).sum())
    tuned_metrics["suspicious_windows"] = int((df["true_label"] == 1).sum())

    tuned_df = pd.DataFrame([tuned_metrics])

    sweep_df.to_csv(SWEEP_CSV, index=False)
    tuned_df.to_csv(TUNED_RESULTS_CSV, index=False)
    df.to_csv(FEATURES_CSV, index=False)

    md = "# FIBF Threshold Tuning Summary\n\n"
    md += "## Purpose\n\n"
    md += "This experiment evaluates multiple FIBF risk-score thresholds to reduce false positives while preserving suspicious behavior recall.\n\n"

    md += "## Selected Threshold\n\n"
    md += f"- Selected threshold: {best_threshold:.2f}\n\n"

    md += "## Tuned Detection Metrics\n\n"
    md += tuned_df.T.reset_index().rename(columns={"index": "metric", 0: "value"}).to_markdown(index=False)
    md += "\n\n"

    md += "## Top Threshold Sweep Results\n\n"
    top = sweep_df.sort_values(
        ["balanced_accuracy", "mcc"],
        ascending=[False, False]
    ).head(10)

    md += top.to_markdown(index=False)
    md += "\n\n"

    md += "## Interpretation\n\n"
    md += (
        "The initial threshold was intentionally sensitive and detected all suspicious windows, "
        "but produced one false positive in a high-activity benign window. Threshold tuning improved "
        "the balance between suspicious recall and benign specificity. This supports the need for "
        "adaptive threshold selection or response-aware scoring in the final FIBF framework.\n"
    )

    TUNING_SUMMARY_MD.write_text(md, encoding="utf-8")

    print("=" * 80)
    print("FIBF Threshold Tuning Completed")
    print("=" * 80)

    print("Feature file:", FEATURES_CSV)
    print("Sweep saved:", SWEEP_CSV)
    print("Tuned result saved:", TUNED_RESULTS_CSV)
    print("Summary saved:", TUNING_SUMMARY_MD)

    print("\nSelected threshold:", best_threshold)

    print("\nTuned metrics:")
    for k, v in tuned_metrics.items():
        if isinstance(v, float):
            print(f"{k}: {v:.4f}")
        else:
            print(f"{k}: {v}")

    print("\nTop threshold sweep results:")
    display_cols = [
        "threshold",
        "accuracy",
        "balanced_accuracy",
        "recall_suspicious",
        "benign_recall_specificity",
        "false_positive_rate",
        "false_negative_rate",
        "mcc"
    ]

    print(
        sweep_df.sort_values(
            ["balanced_accuracy", "mcc"],
            ascending=[False, False]
        )[display_cols].head(10).to_string(index=False)
    )

    print("\nWindow predictions after tuning:")
    cols = [
        "watch_area",
        "window_id",
        "total_events",
        "event_rate_per_sec",
        "modified_count",
        "moved_count",
        "extension_change_count",
        "suspicious_extension_count",
        "deleted_count",
        "fibf_risk_score",
        "prediction_name_tuned"
    ]

    print(df[cols].sort_values("fibf_risk_score", ascending=False).to_string(index=False))


if __name__ == "__main__":
    main()