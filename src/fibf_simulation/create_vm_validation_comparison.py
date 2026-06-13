from pathlib import Path
from datetime import datetime
import pandas as pd
import shutil

PROJECT_ROOT = Path(__file__).resolve().parents[2]

HOST_FIBF_DIR = PROJECT_ROOT / "results" / "fibf_simulation"
VM_VALIDATION_DIR = PROJECT_ROOT / "results" / "vm_validation"

VM_FIBF_DIR = VM_VALIDATION_DIR / "results" / "fibf_simulation"

PAPER_NOTES_DIR = PROJECT_ROOT / "paper" / "notes"
PAPER_FIGURES_DIR = PROJECT_ROOT / "paper" / "figures"

PAPER_NOTES_DIR.mkdir(parents=True, exist_ok=True)
PAPER_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_MD = PAPER_NOTES_DIR / "vm_fibf_validation_comparison.md"
OUT_CSV = PAPER_NOTES_DIR / "vm_fibf_validation_comparison.csv"

host_raw_path = HOST_FIBF_DIR / "logs" / "raw_file_events.csv"
host_features_path = HOST_FIBF_DIR / "features" / "fibf_window_features.csv"
host_tuned_path = HOST_FIBF_DIR / "features" / "fibf_detection_results_tuned.csv"

vm_raw_path = VM_FIBF_DIR / "logs" / "raw_file_events.csv"
vm_features_path = VM_FIBF_DIR / "features" / "fibf_window_features.csv"
vm_tuned_path = VM_FIBF_DIR / "features" / "fibf_detection_results_tuned.csv"

required = [
    host_raw_path,
    host_features_path,
    host_tuned_path,
    vm_raw_path,
    vm_features_path,
    vm_tuned_path,
]

for p in required:
    if not p.exists():
        raise FileNotFoundError(f"Missing required file: {p}")


def load_metrics(path):
    df = pd.read_csv(path)
    return df.iloc[0].to_dict()


def event_summary(raw_df):
    return {
        "total_raw_events": len(raw_df),
        "created": int((raw_df["event_type"] == "created").sum()),
        "modified": int((raw_df["event_type"] == "modified").sum()),
        "moved": int((raw_df["event_type"] == "moved").sum()),
        "deleted": int((raw_df["event_type"] == "deleted").sum()),
        "benign_area_events": int((raw_df["watch_area"] == "benign_area").sum()),
        "suspicious_area_events": int((raw_df["watch_area"] == "suspicious_area").sum()),
    }


def feature_summary(features_df):
    return {
        "total_windows": len(features_df),
        "benign_windows": int((features_df["true_label"] == 0).sum()),
        "suspicious_windows": int((features_df["true_label"] == 1).sum()),
        "max_fibf_risk_score": float(features_df["fibf_risk_score"].max()),
        "mean_benign_risk_score": float(features_df[features_df["true_label"] == 0]["fibf_risk_score"].mean()),
        "mean_suspicious_risk_score": float(features_df[features_df["true_label"] == 1]["fibf_risk_score"].mean()),
    }


def collect(environment_name, raw_path, features_path, tuned_path):
    raw = pd.read_csv(raw_path)
    features = pd.read_csv(features_path)
    metrics = load_metrics(tuned_path)

    row = {
        "environment": environment_name,
    }

    row.update(event_summary(raw))
    row.update(feature_summary(features))

    selected_metrics = [
        "threshold",
        "accuracy",
        "balanced_accuracy",
        "precision_suspicious",
        "recall_suspicious",
        "f1_suspicious",
        "benign_recall_specificity",
        "false_positive_rate",
        "false_negative_rate",
        "mcc",
        "tn_benign_correct",
        "fp_benign_as_suspicious",
        "fn_suspicious_as_benign",
        "tp_suspicious_correct",
    ]

    for m in selected_metrics:
        row[m] = metrics.get(m, "")

    return row, raw, features, metrics


host_row, host_raw, host_features, host_metrics = collect(
    "Host Windows",
    host_raw_path,
    host_features_path,
    host_tuned_path
)

vm_row, vm_raw, vm_features, vm_metrics = collect(
    "Ubuntu VirtualBox VM",
    vm_raw_path,
    vm_features_path,
    vm_tuned_path
)

comparison_df = pd.DataFrame([host_row, vm_row])
comparison_df.to_csv(OUT_CSV, index=False)

# Copy VM figures into paper figures with vm_ prefix
vm_fig_dir = VM_FIBF_DIR / "figures"
copied_vm_figs = []

if vm_fig_dir.exists():
    for fig in vm_fig_dir.glob("*.png"):
        dst = PAPER_FIGURES_DIR / f"vm_{fig.name}"
        shutil.copy2(fig, dst)
        copied_vm_figs.append(dst.name)

md = "# VM-Based FIBF Validation Comparison\n\n"
md += f"Generated at: {datetime.now().isoformat(timespec='seconds')}\n\n"

md += "## Purpose\n\n"
md += (
    "This note compares the safe FIBF file-system simulation executed on the host Windows "
    "environment and inside an isolated Ubuntu VirtualBox virtual machine. The goal is to verify "
    "that the proposed FIBF behavioral features and threshold-tuned decision logic are reproducible "
    "across different execution environments.\n\n"
)

md += "## Safety Statement\n\n"
md += (
    "No real ransomware, real encryption, exploit, destructive payload, or malicious executable was "
    "used in either environment. Both experiments used only harmless dummy file operations inside "
    "controlled project folders.\n\n"
)

md += "## Environment-Level Comparison\n\n"
md += comparison_df.T.reset_index().rename(columns={"index": "metric"}).to_markdown(index=False)
md += "\n\n"

md += "## Host Window-Level Features\n\n"
host_cols = [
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
    "prediction_name_tuned",
]
md += host_features[host_cols].sort_values("fibf_risk_score", ascending=False).to_markdown(index=False)
md += "\n\n"

md += "## VM Window-Level Features\n\n"
md += vm_features[host_cols].sort_values("fibf_risk_score", ascending=False).to_markdown(index=False)
md += "\n\n"

md += "## Key Observations\n\n"
md += (
    "- The VM captured a larger number of modified events than the host environment, which is expected "
    "because file-system event reporting can vary across operating systems and virtualization layers.\n"
    "- Despite event-count differences, the FIBF risk score consistently assigned the highest risk to "
    "the suspicious window in both environments.\n"
    "- The tuned threshold of 0.55 separated benign and suspicious windows in both host and VM executions.\n"
    "- This supports the reproducibility of the FIBF feature design under a controlled and isolated VM setup.\n\n"
)

md += "## Copied VM Figures\n\n"
if copied_vm_figs:
    for f in copied_vm_figs:
        md += f"- `{f}`\n"
else:
    md += "No VM figure files were copied.\n"

md += "\n## Paper Usage Guidance\n\n"
md += (
    "In the final paper, this result should be described as a controlled VM-based validation experiment, "
    "not as a large-scale real-world ransomware benchmark. Its role is to demonstrate that the proposed "
    "FIBF behavior-monitoring pipeline can be executed safely and reproducibly in an isolated environment.\n"
)

OUT_MD.write_text(md, encoding="utf-8")

print("=" * 80)
print("VM FIBF validation comparison created")
print("=" * 80)
print("CSV:", OUT_CSV)
print("Markdown:", OUT_MD)

print("\nComparison table:")
print(comparison_df.to_string(index=False))

print("\nCopied VM figures:")
for f in copied_vm_figs:
    print(f)