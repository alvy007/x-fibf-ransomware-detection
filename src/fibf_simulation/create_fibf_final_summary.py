from pathlib import Path
import pandas as pd
import shutil

PROJECT_ROOT = Path(__file__).resolve().parents[2]

LOG_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "logs"
FEATURE_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "features"
FIGURE_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "figures"

PAPER_NOTES_DIR = PROJECT_ROOT / "paper" / "notes"
PAPER_FIGURES_DIR = PROJECT_ROOT / "paper" / "figures"

PAPER_NOTES_DIR.mkdir(parents=True, exist_ok=True)
PAPER_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

raw_path = LOG_DIR / "raw_file_events.csv"
features_path = FEATURE_DIR / "fibf_window_features.csv"
initial_result_path = FEATURE_DIR / "fibf_detection_results.csv"
tuned_result_path = FEATURE_DIR / "fibf_detection_results_tuned.csv"
threshold_sweep_path = FEATURE_DIR / "fibf_threshold_sweep.csv"

summary_out = PAPER_NOTES_DIR / "fibf_safe_simulation_final_summary.md"

raw = pd.read_csv(raw_path)
features = pd.read_csv(features_path)
initial = pd.read_csv(initial_result_path)
tuned = pd.read_csv(tuned_result_path)
sweep = pd.read_csv(threshold_sweep_path)

selected_figures = [
    "fibf_event_type_distribution.png",
    "fibf_risk_score_timeline.png",
    "fibf_event_rate_timeline.png",
    "fibf_average_feature_comparison.png",
    "fibf_threshold_sweep.png",
    "fibf_tuned_confusion_matrix.png",
]

for fig in selected_figures:
    src = FIGURE_DIR / fig
    dst = PAPER_FIGURES_DIR / fig
    if src.exists():
        shutil.copy2(src, dst)

md = "# FIBF Safe File-System Simulation: Final Summary\n\n"

md += "## Purpose\n\n"
md += (
    "This experiment was conducted to validate the File Integrity Behavioral Fingerprinting "
    "(FIBF) component of the proposed X-FIBF framework using a safe and controlled file-system "
    "simulation. No real ransomware, no real encryption, and no malicious executable were used. "
    "The experiment used harmless dummy file operations to emulate benign and ransomware-like "
    "file-system behaviors.\n\n"
)

md += "## Experimental Setup\n\n"
md += "- Environment: Windows local test environment\n"
md += "- Monitored directory: `fibf_watch_folder`\n"
md += "- Benign activity folder: `benign_area`\n"
md += "- Suspicious activity folder: `suspicious_area`\n"
md += "- Monitoring method: Watchdog-based file-system event logging\n"
md += "- Window size: 5 seconds\n\n"

md += "## Raw Event Summary\n\n"
md += f"- Total raw events: {len(raw)}\n\n"

md += "### Event Type Distribution\n\n"
md += raw["event_type"].value_counts().to_markdown()
md += "\n\n"

md += "### Watch Area Distribution\n\n"
md += raw["watch_area"].value_counts().to_markdown()
md += "\n\n"

md += "## Extracted FIBF Window Features\n\n"
md += f"- Total windows: {len(features)}\n"
md += f"- Benign windows: {(features['true_label'] == 0).sum()}\n"
md += f"- Suspicious windows: {(features['true_label'] == 1).sum()}\n\n"

feature_cols = [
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
]

md += "### Window-Level Feature Table\n\n"
md += features[feature_cols].sort_values("fibf_risk_score", ascending=False).to_markdown(index=False)
md += "\n\n"

md += "## Initial FIBF Detection Result\n\n"
md += initial.T.reset_index().rename(columns={"index": "metric", 0: "value"}).to_markdown(index=False)
md += "\n\n"

md += "## Tuned FIBF Detection Result\n\n"
md += tuned.T.reset_index().rename(columns={"index": "metric", 0: "value"}).to_markdown(index=False)
md += "\n\n"

md += "## Threshold Tuning Result\n\n"
top_sweep = sweep.sort_values(["balanced_accuracy", "mcc"], ascending=[False, False]).head(10)
md += top_sweep.to_markdown(index=False)
md += "\n\n"

md += "## Generated Figures\n\n"
for fig in selected_figures:
    md += f"- `{fig}`\n"

md += "\n## Key Findings\n\n"
md += (
    "The suspicious simulation produced a higher event burst rate, greater modification density, "
    "extension-changing rename behavior, suspicious extension markers, and staging/deletion activity. "
    "The initial FIBF threshold was sensitive and successfully detected suspicious windows but produced "
    "one benign false positive. After threshold tuning, a threshold of 0.55 separated the benign and "
    "suspicious windows in this controlled pilot simulation.\n\n"
)

md += "## Research Interpretation\n\n"
md += (
    "This result supports the feasibility of using FIBF-style behavioral features as a lightweight "
    "pre-encryption staging indicator. However, because this is a controlled pilot simulation with a "
    "small number of time windows, the result should not be presented as a general ransomware detection "
    "claim. In the final paper, it should be described as a safe validation experiment demonstrating "
    "the proposed FIBF feature design and threshold-tuning concept.\n\n"
)

md += "## Safety Statement\n\n"
md += (
    "No real ransomware, real encryption, destructive behavior, exploit, or malicious payload was used. "
    "All file operations were performed on dummy files inside a controlled research folder.\n"
)

summary_out.write_text(md, encoding="utf-8")

print("Saved final FIBF summary:", summary_out)
print("Copied figures to:", PAPER_FIGURES_DIR)

print("\nPaper figure files:")
for fig in selected_figures:
    p = PAPER_FIGURES_DIR / fig
    print(p.exists(), p.name, p.stat().st_size if p.exists() else "missing")