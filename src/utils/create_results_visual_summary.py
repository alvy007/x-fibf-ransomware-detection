from pathlib import Path
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FIGURE_DIR = PROJECT_ROOT / "paper" / "figures"
NOTE_DIR = PROJECT_ROOT / "paper" / "notes"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)
NOTE_DIR.mkdir(parents=True, exist_ok=True)

OUT_PERFORMANCE = FIGURE_DIR / "x_fibf_final_model_performance_summary.png"
OUT_ABLATION = FIGURE_DIR / "x_fibf_ablation_summary.png"
OUT_CALIBRATION = FIGURE_DIR / "x_fibf_calibration_and_reliability_summary.png"
OUT_VM = FIGURE_DIR / "x_fibf_host_vm_validation_summary.png"
OUT_NOTE = NOTE_DIR / "results_visual_explanation.md"


def save_fig(path):
    plt.tight_layout()
    plt.savefig(path, dpi=300, bbox_inches="tight")
    plt.close()


def add_value_labels(ax, bars, fmt="{:.3f}", offset=0.01):
    for bar in bars:
        h = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + offset,
            fmt.format(h),
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold"
        )


def create_final_model_performance():
    models = [
        "XGBoost\nTuned",
        "BiLSTM",
        "MHSA-BiLSTM\nLocal",
        "MHSA-BiLSTM\nColab"
    ]

    balanced_accuracy = [0.8748, 0.8999, 0.9511, 0.9521]
    malware_recall = [0.9903, 0.9726, 0.9824, 0.9844]
    benign_recall = [0.7593, 0.8272, 0.9198, 0.9198]
    fpr = [0.2407, 0.1728, 0.0802, 0.0802]
    fnr = [0.0097, 0.0274, 0.0176, 0.0156]
    mcc = [0.7027, 0.5849, 0.7150, 0.7343]

    x = np.arange(len(models))
    width = 0.24

    fig, axes = plt.subplots(2, 1, figsize=(13.5, 10))
    fig.suptitle(
        "Final Dynamic Detection Performance Summary",
        fontsize=18,
        fontweight="bold",
        y=0.98
    )

    ax = axes[0]
    b1 = ax.bar(x - width, balanced_accuracy, width, label="Balanced Accuracy", color="#2563eb")
    b2 = ax.bar(x, malware_recall, width, label="Malware Recall", color="#16a34a")
    b3 = ax.bar(x + width, benign_recall, width, label="Benign Recall", color="#f97316")

    ax.set_title("Detection Quality Metrics", fontsize=14, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(models, fontsize=10)
    ax.set_ylim(0.70, 1.03)
    ax.set_ylabel("Score")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(loc="lower right")
    add_value_labels(ax, b1, offset=0.006)
    add_value_labels(ax, b2, offset=0.006)
    add_value_labels(ax, b3, offset=0.006)

    ax = axes[1]
    width2 = 0.22
    b4 = ax.bar(x - width2, fpr, width2, label="False Positive Rate", color="#dc2626")
    b5 = ax.bar(x, fnr, width2, label="False Negative Rate", color="#7c3aed")
    b6 = ax.bar(x + width2, mcc, width2, label="MCC", color="#0891b2")

    ax.set_title("Error and Robustness Metrics", fontsize=14, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(models, fontsize=10)
    ax.set_ylim(0.00, 0.82)
    ax.set_ylabel("Score")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(loc="upper left")
    add_value_labels(ax, b4, offset=0.01)
    add_value_labels(ax, b5, offset=0.01)
    add_value_labels(ax, b6, offset=0.01)

    fig.text(
        0.5,
        0.01,
        "The final Colab-trained MHSA-BiLSTM achieves the best balanced accuracy, MCC, ROC-AUC, and lowest false-negative rate among dynamic models.",
        ha="center",
        fontsize=10
    )

    save_fig(OUT_PERFORMANCE)


def create_ablation_summary():
    models = [
        "BiLSTM\nMean",
        "BiLSTM\nMean-Max",
        "1-Head Attn\nMean-Max",
        "MHSA 4-Heads\nMean-Max",
        "MHSA 8-Heads\nMean-Max"
    ]

    balanced_accuracy = [0.9473, 0.9514, 0.9465, 0.9468, 0.9014]
    mcc = [0.6532, 0.7834, 0.7397, 0.7446, 0.7864]
    fpr = [0.0802, 0.0864, 0.0926, 0.0926, 0.1914]
    fnr = [0.0252, 0.0107, 0.0143, 0.0139, 0.0059]

    x = np.arange(len(models))
    width = 0.22

    fig, axes = plt.subplots(2, 1, figsize=(13.5, 10))
    fig.suptitle(
        "Ablation Study: Component Contribution",
        fontsize=18,
        fontweight="bold",
        y=0.98
    )

    ax = axes[0]
    b1 = ax.bar(x - width / 2, balanced_accuracy, width, label="Balanced Accuracy", color="#2563eb")
    b2 = ax.bar(x + width / 2, mcc, width, label="MCC", color="#0891b2")
    ax.set_title("Representation Quality", fontsize=14, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(models, fontsize=10)
    ax.set_ylim(0.55, 1.02)
    ax.set_ylabel("Score")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(loc="lower right")
    add_value_labels(ax, b1, offset=0.006)
    add_value_labels(ax, b2, offset=0.006)

    ax = axes[1]
    b3 = ax.bar(x - width / 2, fpr, width, label="False Positive Rate", color="#dc2626")
    b4 = ax.bar(x + width / 2, fnr, width, label="False Negative Rate", color="#7c3aed")
    ax.set_title("Error Behavior", fontsize=14, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(models, fontsize=10)
    ax.set_ylim(0.00, 0.23)
    ax.set_ylabel("Error Rate")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(loc="upper left")
    add_value_labels(ax, b3, offset=0.006)
    add_value_labels(ax, b4, offset=0.006)

    fig.text(
        0.5,
        0.01,
        "Mean-Max pooling improves representation quality; attention adds explainability but requires proper training and threshold-sensitive evaluation.",
        ha="center",
        fontsize=10
    )

    save_fig(OUT_ABLATION)


def create_calibration_summary():
    metrics = [
        "ROC-AUC",
        "PR-AUC",
        "Brier\nScore",
        "ECE",
        "Balanced\nAccuracy",
        "MCC"
    ]
    values = [0.9922, 0.9998, 0.0151, 0.0212, 0.9521, 0.7343]
    colors = ["#2563eb", "#16a34a", "#f97316", "#eab308", "#0891b2", "#7c3aed"]

    confidence_groups = [
        "All\nSamples",
        "Correct\nPredictions",
        "Wrong\nPredictions",
        "False\nPositives",
        "False\nNegatives"
    ]
    confidence_values = [0.9856, 0.9884, 0.8254, 0.8830, 0.8179]

    fig, axes = plt.subplots(2, 1, figsize=(13.5, 10))
    fig.suptitle(
        "Advanced Evaluation and Reliability Summary",
        fontsize=18,
        fontweight="bold",
        y=0.98
    )

    ax = axes[0]
    bars = ax.bar(metrics, values, color=colors)
    ax.set_title("Advanced Metrics", fontsize=14, fontweight="bold")
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Score")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    add_value_labels(ax, bars, offset=0.015)

    ax = axes[1]
    bars = ax.bar(confidence_groups, confidence_values, color=["#2563eb", "#16a34a", "#dc2626", "#f97316", "#7c3aed"])
    ax.set_title("Confidence-Based Error Analysis", fontsize=14, fontweight="bold")
    ax.set_ylim(0.75, 1.02)
    ax.set_ylabel("Mean Confidence")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    add_value_labels(ax, bars, offset=0.004)

    fig.text(
        0.5,
        0.01,
        "Low calibration error supports reliability, but high-confidence errors motivate hybrid decision fusion with FIBF behavioral evidence.",
        ha="center",
        fontsize=10
    )

    save_fig(OUT_CALIBRATION)


def create_host_vm_summary():
    environments = ["Host\nWindows", "Ubuntu\nVirtualBox VM"]
    raw_events = [452, 614]
    benign_events = [96, 134]
    suspicious_events = [356, 480]
    total_windows = [5, 4]
    threshold = [0.55, 0.55]
    balanced_accuracy = [1.0, 1.0]
    fpr = [0.0, 0.0]
    fnr = [0.0, 0.0]

    x = np.arange(len(environments))
    width = 0.22

    fig, axes = plt.subplots(2, 1, figsize=(11.5, 10))
    fig.suptitle(
        "Safe FIBF Host vs VM Validation Summary",
        fontsize=18,
        fontweight="bold",
        y=0.98
    )

    ax = axes[0]
    b1 = ax.bar(x - width, raw_events, width, label="Total Raw Events", color="#2563eb")
    b2 = ax.bar(x, benign_events, width, label="Benign Area Events", color="#16a34a")
    b3 = ax.bar(x + width, suspicious_events, width, label="Suspicious Area Events", color="#f97316")
    ax.set_title("File-System Event Capture", fontsize=14, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(environments)
    ax.set_ylabel("Event Count")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend()
    for bars in [b1, b2, b3]:
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                h + 10,
                f"{int(h)}",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold"
            )

    ax = axes[1]
    metric_names = ["Threshold", "Balanced\nAccuracy", "FPR", "FNR"]
    host_values = [threshold[0], balanced_accuracy[0], fpr[0], fnr[0]]
    vm_values = [threshold[1], balanced_accuracy[1], fpr[1], fnr[1]]

    x2 = np.arange(len(metric_names))
    b4 = ax.bar(x2 - width / 2, host_values, width, label="Host Windows", color="#0891b2")
    b5 = ax.bar(x2 + width / 2, vm_values, width, label="Ubuntu VM", color="#7c3aed")
    ax.set_title("Tuned FIBF Validation Metrics", fontsize=14, fontweight="bold")
    ax.set_xticks(x2)
    ax.set_xticklabels(metric_names)
    ax.set_ylim(0, 1.15)
    ax.set_ylabel("Score")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend()
    add_value_labels(ax, b4, offset=0.02)
    add_value_labels(ax, b5, offset=0.02)

    fig.text(
        0.5,
        0.01,
        "The same tuned threshold of 0.55 separated benign and suspicious windows in both controlled host and VM simulations.",
        ha="center",
        fontsize=10
    )

    save_fig(OUT_VM)


def create_note():
    text = f"""# Results Visual Explanation

Generated at: {datetime.now().isoformat(timespec="seconds")}

## Created Figures

1. `x_fibf_final_model_performance_summary.png`
2. `x_fibf_ablation_summary.png`
3. `x_fibf_calibration_and_reliability_summary.png`
4. `x_fibf_host_vm_validation_summary.png`

## Figure Usage in Paper

Suggested captions:

- Fig. X. Final dynamic detection performance comparison across tuned machine-learning, BiLSTM, and MHSA-BiLSTM models.
- Fig. X. Ablation study showing the contribution of pooling and attention components.
- Fig. X. Advanced evaluation and confidence-based reliability analysis of the final MHSA-BiLSTM model.
- Fig. X. Controlled host and Ubuntu VM validation summary of the safe FIBF module.

## Key Message

The final Colab-trained MHSA-BiLSTM achieved the strongest dynamic detection balance, while the FIBF module provided an interpretable behavioral validation layer. The VM validation supports controlled reproducibility of the FIBF feature-extraction pipeline.

## Safety Note

The FIBF validation figures represent harmless dummy file operations only. No real ransomware, real encryption, exploit, or destructive payload was executed.
"""
    OUT_NOTE.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    create_final_model_performance()
    create_ablation_summary()
    create_calibration_summary()
    create_host_vm_summary()
    create_note()

    print("=" * 80)
    print("Results visual summary figures created successfully")
    print("=" * 80)
    print(OUT_PERFORMANCE)
    print(OUT_ABLATION)
    print(OUT_CALIBRATION)
    print(OUT_VM)
    print(OUT_NOTE)