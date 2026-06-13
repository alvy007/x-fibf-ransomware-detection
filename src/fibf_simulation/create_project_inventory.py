from pathlib import Path
from datetime import datetime
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "paper" / "notes"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

INVENTORY_CSV = OUTPUT_DIR / "final_project_inventory.csv"
INVENTORY_MD = OUTPUT_DIR / "final_project_inventory.md"


TARGET_DIRS = {
    "source_code": PROJECT_ROOT / "src",
    "results_tables": PROJECT_ROOT / "results" / "tables",
    "results_figures": PROJECT_ROOT / "results" / "figures",
    "results_models": PROJECT_ROOT / "results" / "models",
    "fibf_logs": PROJECT_ROOT / "results" / "fibf_simulation" / "logs",
    "fibf_features": PROJECT_ROOT / "results" / "fibf_simulation" / "features",
    "fibf_figures": PROJECT_ROOT / "results" / "fibf_simulation" / "figures",
    "paper_notes": PROJECT_ROOT / "paper" / "notes",
    "paper_figures": PROJECT_ROOT / "paper" / "figures",
    "paper_draft": PROJECT_ROOT / "paper" / "draft",
    "processed_dataset_01": PROJECT_ROOT / "data" / "processed" / "dataset_01_kaggle_pe",
    "processed_dataset_02": PROJECT_ROOT / "data" / "processed" / "dataset_02_api_sequences",
}


def file_category(path: Path):
    suffix = path.suffix.lower()

    if suffix in [".py", ".ipynb"]:
        return "code"
    if suffix in [".csv", ".json", ".md", ".txt"]:
        return "table_or_note"
    if suffix in [".png", ".jpg", ".jpeg", ".svg", ".pdf"]:
        return "figure_or_document"
    if suffix in [".pt", ".pth", ".pkl", ".joblib"]:
        return "model"
    if suffix in [".npy", ".npz", ".parquet"]:
        return "processed_data"

    return "other"


def human_size(num_bytes):
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 ** 2:
        return f"{num_bytes / 1024:.2f} KB"
    if num_bytes < 1024 ** 3:
        return f"{num_bytes / (1024 ** 2):.2f} MB"
    return f"{num_bytes / (1024 ** 3):.2f} GB"


def main():
    rows = []

    for group_name, root_dir in TARGET_DIRS.items():
        if not root_dir.exists():
            rows.append({
                "group": group_name,
                "category": "missing_directory",
                "file_name": "",
                "relative_path": str(root_dir.relative_to(PROJECT_ROOT)),
                "size_bytes": 0,
                "size_readable": "0 B",
                "modified_time": "",
                "exists": False,
            })
            continue

        for path in root_dir.rglob("*"):
            if path.is_file():
                stat = path.stat()
                rows.append({
                    "group": group_name,
                    "category": file_category(path),
                    "file_name": path.name,
                    "relative_path": str(path.relative_to(PROJECT_ROOT)),
                    "size_bytes": stat.st_size,
                    "size_readable": human_size(stat.st_size),
                    "modified_time": datetime.fromtimestamp(stat.st_mtime).isoformat(timespec="seconds"),
                    "exists": True,
                })

    inventory = pd.DataFrame(rows)
    inventory = inventory.sort_values(["group", "category", "relative_path"]).reset_index(drop=True)

    inventory.to_csv(INVENTORY_CSV, index=False)

    md = "# Final Project Inventory\n\n"
    md += f"Generated at: {datetime.now().isoformat(timespec='seconds')}\n\n"
    md += f"Project root: `{PROJECT_ROOT}`\n\n"

    md += "## Summary by Group\n\n"
    group_summary = (
        inventory[inventory["exists"] == True]
        .groupby("group")
        .agg(
            file_count=("file_name", "count"),
            total_size_bytes=("size_bytes", "sum")
        )
        .reset_index()
    )
    group_summary["total_size"] = group_summary["total_size_bytes"].apply(human_size)
    md += group_summary[["group", "file_count", "total_size"]].to_markdown(index=False)
    md += "\n\n"

    md += "## Summary by Category\n\n"
    cat_summary = (
        inventory[inventory["exists"] == True]
        .groupby("category")
        .agg(
            file_count=("file_name", "count"),
            total_size_bytes=("size_bytes", "sum")
        )
        .reset_index()
    )
    cat_summary["total_size"] = cat_summary["total_size_bytes"].apply(human_size)
    md += cat_summary[["category", "file_count", "total_size"]].to_markdown(index=False)
    md += "\n\n"

    important_files = [
        "dataset_02_final_model_comparison.csv",
        "colab_experiment_1_ablation_study.csv",
        "colab_experiment_2_multiseed_raw_results.csv",
        "colab_experiment_2_multiseed_summary.csv",
        "colab_experiment_3_advanced_metrics.csv",
        "dataset_02_attention_explainability_summary.md",
        "day5_attention_xai_final_summary.md",
        "fibf_safe_simulation_final_summary.md",
        "fibf_detection_results_tuned.csv",
        "fibf_threshold_sweep.csv",
        "fibf_window_features.csv",
        "fibf_tuned_confusion_matrix.png",
        "fibf_risk_score_timeline.png",
        "colab_mhsa_bilstm_best.pt",
    ]

    md += "## Important Implementation Artifacts\n\n"
    important_df = inventory[inventory["file_name"].isin(important_files)].copy()

    if len(important_df) > 0:
        md += important_df[[
            "group",
            "category",
            "file_name",
            "relative_path",
            "size_readable",
            "modified_time"
        ]].to_markdown(index=False)
    else:
        md += "No important artifacts matched the predefined list.\n"

    md += "\n\n"

    md += "## Full Inventory\n\n"
    md += inventory[[
        "group",
        "category",
        "file_name",
        "relative_path",
        "size_readable",
        "modified_time",
        "exists"
    ]].to_markdown(index=False)

    INVENTORY_MD.write_text(md, encoding="utf-8")

    print("=" * 80)
    print("Project inventory created successfully")
    print("=" * 80)
    print("CSV:", INVENTORY_CSV)
    print("Markdown:", INVENTORY_MD)
    print("\nGroup summary:")
    print(group_summary[["group", "file_count", "total_size"]].to_string(index=False))

    print("\nImportant artifacts found:")
    if len(important_df) > 0:
        print(important_df[["file_name", "relative_path", "size_readable"]].to_string(index=False))
    else:
        print("No important artifacts found.")


if __name__ == "__main__":
    main()