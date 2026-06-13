from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

PROJECT_ROOT = Path(__file__).resolve().parents[2]

LOG_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "logs"
FEATURE_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "features"
FIGURE_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "figures"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)

RAW_EVENT_LOG = LOG_DIR / "raw_file_events.csv"
FEATURES_CSV = FEATURE_DIR / "fibf_window_features.csv"
SWEEP_CSV = FEATURE_DIR / "fibf_threshold_sweep.csv"
TUNED_RESULTS_CSV = FEATURE_DIR / "fibf_detection_results_tuned.csv"

FIG_SUMMARY_MD = FIGURE_DIR / "fibf_visualization_summary.md"


def save_event_type_distribution(raw_df):
    counts = raw_df.groupby(["watch_area", "event_type"]).size().unstack(fill_value=0)

    ax = counts.plot(kind="bar", figsize=(8, 5))
    ax.set_title("FIBF Event Type Distribution by Watch Area")
    ax.set_xlabel("Watch Area")
    ax.set_ylabel("Number of Events")
    plt.xticks(rotation=0)
    plt.tight_layout()

    out = FIGURE_DIR / "fibf_event_type_distribution.png"
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def save_risk_timeline(features):
    plot_df = features.sort_values(["window_id", "watch_area"]).copy()

    plt.figure(figsize=(9, 5))

    for area in plot_df["watch_area"].unique():
        area_df = plot_df[plot_df["watch_area"] == area]
        plt.plot(
            area_df["window_id"],
            area_df["fibf_risk_score"],
            marker="o",
            label=area
        )

    plt.axhline(0.55, linestyle="--", label="Tuned threshold = 0.55")
    plt.xlabel("Time Window ID")
    plt.ylabel("FIBF Risk Score")
    plt.title("FIBF Risk Score Timeline")
    plt.legend()
    plt.tight_layout()

    out = FIGURE_DIR / "fibf_risk_score_timeline.png"
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def save_window_event_rate(features):
    plot_df = features.sort_values(["window_id", "watch_area"]).copy()

    plt.figure(figsize=(9, 5))

    for area in plot_df["watch_area"].unique():
        area_df = plot_df[plot_df["watch_area"] == area]
        plt.plot(
            area_df["window_id"],
            area_df["event_rate_per_sec"],
            marker="o",
            label=area
        )

    plt.xlabel("Time Window ID")
    plt.ylabel("Event Rate per Second")
    plt.title("File-System Event Burst Rate by Time Window")
    plt.legend()
    plt.tight_layout()

    out = FIGURE_DIR / "fibf_event_rate_timeline.png"
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def save_key_feature_comparison(features):
    feature_cols = [
        "total_events",
        "modified_count",
        "moved_count",
        "extension_change_count",
        "suspicious_extension_count",
        "deleted_count",
        "fibf_risk_score"
    ]

    avg_df = features.groupby("watch_area")[feature_cols].mean()

    ax = avg_df.plot(kind="bar", figsize=(10, 5))
    ax.set_title("Average FIBF Behavioral Features by Watch Area")
    ax.set_xlabel("Watch Area")
    ax.set_ylabel("Average Value")
    plt.xticks(rotation=0)
    plt.tight_layout()

    out = FIGURE_DIR / "fibf_average_feature_comparison.png"
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def save_threshold_sweep(sweep_df):
    plt.figure(figsize=(9, 5))

    plt.plot(
        sweep_df["threshold"],
        sweep_df["balanced_accuracy"],
        marker="o",
        label="Balanced Accuracy"
    )

    plt.plot(
        sweep_df["threshold"],
        sweep_df["false_positive_rate"],
        marker="o",
        label="False Positive Rate"
    )

    plt.plot(
        sweep_df["threshold"],
        sweep_df["false_negative_rate"],
        marker="o",
        label="False Negative Rate"
    )

    plt.axvline(0.55, linestyle="--", label="Selected threshold = 0.55")
    plt.xlabel("FIBF Risk Threshold")
    plt.ylabel("Metric Value")
    plt.title("FIBF Threshold Sweep")
    plt.legend()
    plt.tight_layout()

    out = FIGURE_DIR / "fibf_threshold_sweep.png"
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def save_confusion_matrix(features):
    y_true = features["true_label"].values
    y_pred = features["predicted_label_tuned"].values

    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])

    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=["Benign", "Suspicious"]
    )

    disp.plot(values_format="d")
    plt.title("FIBF Tuned Detection Confusion Matrix")
    plt.tight_layout()

    out = FIGURE_DIR / "fibf_tuned_confusion_matrix.png"
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def main():
    print("=" * 80)
    print("FIBF Visualization")
    print("=" * 80)

    if not RAW_EVENT_LOG.exists():
        raise FileNotFoundError(f"Missing raw event log: {RAW_EVENT_LOG}")

    if not FEATURES_CSV.exists():
        raise FileNotFoundError(f"Missing features CSV: {FEATURES_CSV}")

    if not SWEEP_CSV.exists():
        raise FileNotFoundError(f"Missing threshold sweep CSV: {SWEEP_CSV}")

    raw_df = pd.read_csv(RAW_EVENT_LOG)
    features = pd.read_csv(FEATURES_CSV)
    sweep_df = pd.read_csv(SWEEP_CSV)

    print("Raw events:", len(raw_df))
    print("Feature windows:", len(features))

    required_tuned_col = "predicted_label_tuned"
    if required_tuned_col not in features.columns:
        raise ValueError("predicted_label_tuned not found. Run tune_fibf_threshold.py first.")

    saved_figs = []

    saved_figs.append(save_event_type_distribution(raw_df))
    saved_figs.append(save_risk_timeline(features))
    saved_figs.append(save_window_event_rate(features))
    saved_figs.append(save_key_feature_comparison(features))
    saved_figs.append(save_threshold_sweep(sweep_df))
    saved_figs.append(save_confusion_matrix(features))

    md = "# FIBF Visualization Summary\n\n"
    md += "The following figures were generated from the safe FIBF file-system simulation.\n\n"

    for fig in saved_figs:
        md += f"- {fig.name}\n"

    md += "\n## Interpretation\n\n"
    md += (
        "The generated plots compare benign and suspicious file-system behavior using event "
        "type distribution, burst rate, FIBF risk score, threshold sweep, and tuned detection "
        "confusion matrix. The suspicious simulation shows higher event density, extension-changing "
        "rename behavior, and suspicious extension markers compared with benign activity.\n"
    )

    FIG_SUMMARY_MD.write_text(md, encoding="utf-8")

    print("\nSaved figures:")
    for fig in saved_figs:
        print(fig)

    print("\nSaved summary:", FIG_SUMMARY_MD)
    print("\nFIBF visualization completed successfully.")


if __name__ == "__main__":
    main()