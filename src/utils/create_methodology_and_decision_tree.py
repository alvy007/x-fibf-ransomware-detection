from pathlib import Path
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FIGURE_DIR = PROJECT_ROOT / "paper" / "figures"
NOTE_DIR = PROJECT_ROOT / "paper" / "notes"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)
NOTE_DIR.mkdir(parents=True, exist_ok=True)

METHODOLOGY_FIG = FIGURE_DIR / "x_fibf_methodology_flow.png"
DECISION_TREE_FIG = FIGURE_DIR / "x_fibf_explainable_decision_tree.png"
NOTE_MD = NOTE_DIR / "methodology_visual_explanation.md"


def add_box(ax, x, y, w, h, text, fontsize=9):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.025,rounding_size=0.025",
        linewidth=1.2,
        edgecolor="black",
        facecolor="#f5f5f5"
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        wrap=True
    )
    return box


def add_arrow(ax, start, end):
    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="->",
        mutation_scale=14,
        linewidth=1.2,
        color="black"
    )
    ax.add_patch(arrow)


def create_methodology_flow():
    fig, ax = plt.subplots(figsize=(16, 9))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(
        0.5, 0.96,
        "Proposed X-FIBF Methodology Flow",
        ha="center",
        va="center",
        fontsize=16,
        fontweight="bold"
    )

    # Row 1: data sources
    add_box(ax, 0.05, 0.80, 0.20, 0.10, "Static PE Feature Dataset\nExecutable metadata features")
    add_box(ax, 0.40, 0.80, 0.20, 0.10, "Dynamic API-Call Dataset\n100-token temporal sequences")
    add_box(ax, 0.75, 0.80, 0.20, 0.10, "Safe FIBF Simulation\nHost + Ubuntu VM validation")

    # Row 2: preprocessing
    add_box(ax, 0.05, 0.62, 0.20, 0.10, "PE Preprocessing\nLabel conversion, split,\nfeature scaling")
    add_box(ax, 0.40, 0.62, 0.20, 0.10, "API Sequence Processing\nDuplicate removal,\ntrain/val/test split")
    add_box(ax, 0.75, 0.62, 0.20, 0.10, "File Event Monitoring\nCreate, modify, move,\ndelete, extension change")

    # Row 3: models/features
    add_box(ax, 0.05, 0.43, 0.20, 0.11, "Static ML Baselines\nLR, RF, XGBoost,\nLightGBM + SHAP")
    add_box(ax, 0.40, 0.43, 0.20, 0.11, "Temporal DL Models\nBiLSTM and\nMHSA-BiLSTM")
    add_box(ax, 0.75, 0.43, 0.20, 0.11, "FIBF Feature Extraction\nEvent rate, rename burst,\nsuspicious extension,\nrisk score")

    # Row 4: evaluation/explainability
    add_box(ax, 0.05, 0.25, 0.20, 0.10, "Static Benchmark\nAccuracy, AUC,\nlatency, SHAP ranking")
    add_box(ax, 0.40, 0.25, 0.20, 0.10, "Model Evaluation\nBalanced accuracy,\nFPR, FNR, MCC,\nROC-AUC, PR-AUC")
    add_box(ax, 0.75, 0.25, 0.20, 0.10, "Threshold Tuning\nControlled pilot\nhost and VM validation")

    # Final fusion row
    add_box(ax, 0.27, 0.07, 0.46, 0.11, "Explainable X-FIBF Decision Layer\nCombines temporal malware probability, attention evidence,\nand file-integrity behavioral risk indicators", fontsize=10)

    # Arrows
    add_arrow(ax, (0.15, 0.80), (0.15, 0.72))
    add_arrow(ax, (0.50, 0.80), (0.50, 0.72))
    add_arrow(ax, (0.85, 0.80), (0.85, 0.72))

    add_arrow(ax, (0.15, 0.62), (0.15, 0.54))
    add_arrow(ax, (0.50, 0.62), (0.50, 0.54))
    add_arrow(ax, (0.85, 0.62), (0.85, 0.54))

    add_arrow(ax, (0.15, 0.43), (0.15, 0.35))
    add_arrow(ax, (0.50, 0.43), (0.50, 0.35))
    add_arrow(ax, (0.85, 0.43), (0.85, 0.35))

    add_arrow(ax, (0.15, 0.25), (0.38, 0.18))
    add_arrow(ax, (0.50, 0.25), (0.50, 0.18))
    add_arrow(ax, (0.85, 0.25), (0.62, 0.18))

    plt.tight_layout()
    fig.savefig(METHODOLOGY_FIG, dpi=300, bbox_inches="tight")
    plt.close(fig)


def create_decision_tree():
    fig, ax = plt.subplots(figsize=(15, 10))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(
        0.5, 0.96,
        "Explainable X-FIBF Decision Logic",
        ha="center",
        va="center",
        fontsize=16,
        fontweight="bold"
    )

    # Nodes
    add_box(ax, 0.37, 0.84, 0.26, 0.08, "Input Observation\nAPI sequence + file activity", fontsize=10)

    add_box(ax, 0.08, 0.68, 0.25, 0.09, "Temporal Detector\nMHSA-BiLSTM malware probability\nand attention evidence")
    add_box(ax, 0.67, 0.68, 0.25, 0.09, "FIBF Behavioral Detector\nWindow-level file integrity\nrisk score")

    add_box(ax, 0.08, 0.50, 0.25, 0.10, "Explainability Evidence\nImportant API-call positions,\nmalware-like token regions,\nfalse-positive/false-negative review")
    add_box(ax, 0.67, 0.50, 0.25, 0.10, "Behavioral Evidence\nHigh event rate, burst modification,\nextension-changing rename,\nsuspicious extension marker")

    add_box(ax, 0.37, 0.34, 0.26, 0.10, "Decision Fusion\nCheck model confidence,\nattention pattern,\nand FIBF risk score", fontsize=10)

    add_box(ax, 0.05, 0.14, 0.23, 0.10, "Benign / Low Risk\nNo aggressive response\nContinue monitoring")
    add_box(ax, 0.385, 0.14, 0.23, 0.10, "Suspicious / Medium Risk\nRaise warning\nIncrease monitoring")
    add_box(ax, 0.72, 0.14, 0.23, 0.10, "High Risk\nTrigger response policy\nIsolate / backup / block action")

    # Arrows
    add_arrow(ax, (0.45, 0.84), (0.22, 0.77))
    add_arrow(ax, (0.55, 0.84), (0.78, 0.77))

    add_arrow(ax, (0.205, 0.68), (0.205, 0.60))
    add_arrow(ax, (0.795, 0.68), (0.795, 0.60))

    add_arrow(ax, (0.205, 0.50), (0.42, 0.44))
    add_arrow(ax, (0.795, 0.50), (0.58, 0.44))

    add_arrow(ax, (0.46, 0.34), (0.18, 0.24))
    add_arrow(ax, (0.50, 0.34), (0.50, 0.24))
    add_arrow(ax, (0.56, 0.34), (0.82, 0.24))

    # Decision labels
    ax.text(0.23, 0.31, "Low probability\nLow FIBF risk", fontsize=8, ha="center")
    ax.text(0.50, 0.29, "Uncertain / partial evidence", fontsize=8, ha="center")
    ax.text(0.77, 0.31, "High probability\nHigh FIBF risk", fontsize=8, ha="center")

    # Small note
    ax.text(
        0.5, 0.045,
        "Note: The FIBF validation uses safe dummy file operations only. No real ransomware or destructive payload is executed.",
        ha="center",
        fontsize=9
    )

    plt.tight_layout()
    fig.savefig(DECISION_TREE_FIG, dpi=300, bbox_inches="tight")
    plt.close(fig)


def create_note():
    text = f"""# Methodology Visual Explanation

Generated at: {datetime.now().isoformat(timespec="seconds")}

## Created Figures

1. `x_fibf_methodology_flow.png`
2. `x_fibf_explainable_decision_tree.png`

## Figure 1: Proposed X-FIBF Methodology Flow

This figure summarizes the complete methodological pipeline of the X-FIBF framework. It shows three parallel input branches:

- Static PE feature analysis
- Dynamic API-call sequence modeling
- Safe file-integrity behavioral fingerprinting simulation

The figure explains how static baselines, temporal deep-learning models, attention-based explainability, and FIBF behavioral validation are combined into a unified explainable decision layer.

## Figure 2: Explainable X-FIBF Decision Logic

This figure presents the conceptual decision tree of the proposed framework. The decision process combines:

- MHSA-BiLSTM malware probability
- Attention-based temporal evidence
- FIBF window-level behavioral risk score
- File-system evidence such as burst modification, rename activity, suspicious extensions, and deletion/staging behavior

The final decision is grouped into three interpretable states:

1. Benign / low risk
2. Suspicious / medium risk
3. High risk requiring response policy

## Safety Note

The FIBF component was validated using harmless dummy file operations in controlled host and Ubuntu VM environments. No real ransomware, encryption payload, exploit code, or destructive behavior was executed.

## Paper Usage

Suggested figure captions:

- Fig. 1. Proposed X-FIBF methodology integrating static PE analysis, temporal API-call learning, explainability, and safe file-integrity behavioral fingerprinting.
- Fig. 2. Explainable decision logic of the X-FIBF framework combining model confidence, attention evidence, and FIBF behavioral risk scoring.
"""
    NOTE_MD.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    create_methodology_flow()
    create_decision_tree()
    create_note()

    print("=" * 80)
    print("Methodology and explainable decision figures created successfully")
    print("=" * 80)
    print("Methodology flow:", METHODOLOGY_FIG)
    print("Decision tree:", DECISION_TREE_FIG)
    print("Note:", NOTE_MD)