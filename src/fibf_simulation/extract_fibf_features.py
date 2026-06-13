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

LOG_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "logs"
FEATURE_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "features"
FEATURE_DIR.mkdir(parents=True, exist_ok=True)

RAW_EVENT_LOG = LOG_DIR / "raw_file_events.csv"
WINDOW_FEATURES_CSV = FEATURE_DIR / "fibf_window_features.csv"
DETECTION_RESULTS_CSV = FEATURE_DIR / "fibf_detection_results.csv"
SUMMARY_MD = FEATURE_DIR / "fibf_simulation_summary.md"


def safe_text(x):
    if pd.isna(x):
        return ""
    return str(x)


def filename_entropy(text):
    text = safe_text(text).lower()
    if len(text) == 0:
        return 0.0

    chars = list(text)
    _, counts = np.unique(chars, return_counts=True)
    probs = counts / counts.sum()
    return float(-(probs * np.log2(probs)).sum())


def path_depth(path_value):
    text = safe_text(path_value)
    if text.strip() == "":
        return 0
    return len(Path(text).parts)


def extension_changed(row):
    if row["event_type"] != "moved":
        return 0

    src = safe_text(row.get("relative_src_path", ""))
    dest = safe_text(row.get("relative_dest_path", ""))

    if src == "" or dest == "":
        return 0

    return int(Path(src).suffix.lower() != Path(dest).suffix.lower())


def has_suspicious_extension(path_value):
    text = safe_text(path_value).lower()
    markers = [".xfibf_locked", ".locked", ".encrypted", ".crypt", ".enc"]
    return int(any(m in text for m in markers))


def has_marker_note(path_value):
    text = safe_text(path_value).lower()
    markers = ["notice", "readme", "restore", "decrypt", "simulated_notice"]
    return int(any(m in text for m in markers))


def is_temp_file(path_value):
    text = safe_text(path_value).lower()
    return int(text.endswith(".tmp") or "temp" in text or "staging" in text)


def compute_fibf_risk(row):
    score = 0.0

    score += 0.18 * min(row["total_events"] / 30.0, 1.0)
    score += 0.18 * min(row["event_rate_per_sec"] / 8.0, 1.0)
    score += 0.18 * min(row["modified_count"] / 20.0, 1.0)
    score += 0.18 * min(row["extension_change_count"] / 10.0, 1.0)
    score += 0.12 * min(row["suspicious_extension_count"] / 10.0, 1.0)
    score += 0.08 * min(row["created_count"] / 20.0, 1.0)
    score += 0.05 * min(row["deleted_count"] / 5.0, 1.0)
    score += 0.03 * min(row["temp_file_count"] / 5.0, 1.0)

    return float(min(score, 1.0))


def evaluate_detection(y_true, y_pred):
    labels = [0, 1]
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=labels).ravel()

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
    print("=" * 80)
    print("FIBF Feature Extraction and Detection")
    print("=" * 80)

    if not RAW_EVENT_LOG.exists():
        raise FileNotFoundError(f"Raw event log not found: {RAW_EVENT_LOG}")

    df = pd.read_csv(RAW_EVENT_LOG)

    print("Raw event log:", RAW_EVENT_LOG)
    print("Raw events:", len(df))

    if len(df) == 0:
        raise ValueError("Raw event log is empty.")

    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df = df.dropna(subset=["timestamp"]).copy()
    df = df.sort_values("timestamp").reset_index(drop=True)

    if "is_directory" in df.columns:
        df["is_directory_bool"] = df["is_directory"].astype(str).str.lower().isin(["true", "1"])
        df_files = df[df["is_directory_bool"] == False].copy()
    else:
        df_files = df.copy()

    print("File-level events:", len(df_files))

    df_files["relative_src_path"] = df_files["relative_src_path"].fillna("").astype(str)
    df_files["relative_dest_path"] = df_files["relative_dest_path"].fillna("").astype(str)

    df_files["active_path"] = np.where(
        df_files["relative_dest_path"].str.len() > 0,
        df_files["relative_dest_path"],
        df_files["relative_src_path"]
    )

    df_files["is_extension_change"] = df_files.apply(extension_changed, axis=1)
    df_files["is_suspicious_extension"] = df_files["active_path"].apply(has_suspicious_extension)
    df_files["is_marker_note"] = df_files["active_path"].apply(has_marker_note)
    df_files["is_temp_file"] = df_files["active_path"].apply(is_temp_file)
    df_files["path_depth"] = df_files["active_path"].apply(path_depth)
    df_files["filename_entropy"] = df_files["active_path"].apply(filename_entropy)

    df_files["file_size_bytes"] = pd.to_numeric(
        df_files["file_size_bytes"],
        errors="coerce"
    ).fillna(0)

    window_seconds = 5
    start_time = df_files["timestamp"].min()

    df_files["elapsed_seconds"] = (
        df_files["timestamp"] - start_time
    ).dt.total_seconds()

    df_files["window_id"] = (
        df_files["elapsed_seconds"] // window_seconds
    ).astype(int)

    df_files["window_start_time"] = start_time + pd.to_timedelta(
        df_files["window_id"] * window_seconds,
        unit="s"
    )

    feature_rows = []

    for (watch_area, window_id, window_start_time), g in df_files.groupby(
        ["watch_area", "window_id", "window_start_time"]
    ):
        event_counts = g["event_type"].value_counts()

        total_events = int(len(g))
        created_count = int(event_counts.get("created", 0))
        modified_count = int(event_counts.get("modified", 0))
        moved_count = int(event_counts.get("moved", 0))
        deleted_count = int(event_counts.get("deleted", 0))

        unique_files = int(g["active_path"].nunique())

        row = {
            "watch_area": watch_area,
            "window_id": int(window_id),
            "window_start_time": window_start_time,
            "window_seconds": window_seconds,

            "total_events": total_events,
            "created_count": created_count,
            "modified_count": modified_count,
            "moved_count": moved_count,
            "deleted_count": deleted_count,

            "event_rate_per_sec": total_events / window_seconds,
            "unique_files_touched": unique_files,
            "unique_file_ratio": unique_files / total_events if total_events > 0 else 0,

            "extension_change_count": int(g["is_extension_change"].sum()),
            "suspicious_extension_count": int(g["is_suspicious_extension"].sum()),
            "marker_note_count": int(g["is_marker_note"].sum()),
            "temp_file_count": int(g["is_temp_file"].sum()),

            "avg_path_depth": float(g["path_depth"].mean()),
            "avg_filename_entropy": float(g["filename_entropy"].mean()),

            "file_size_mean": float(g["file_size_bytes"].mean()),
            "file_size_max": float(g["file_size_bytes"].max()),
            "file_size_total": float(g["file_size_bytes"].sum()),

            "true_label": 1 if watch_area == "suspicious_area" else 0
        }

        feature_rows.append(row)

    features = pd.DataFrame(feature_rows)

    if len(features) == 0:
        raise ValueError("No features generated.")

    features["fibf_risk_score"] = features.apply(compute_fibf_risk, axis=1)

    threshold = 0.35
    features["predicted_label"] = (features["fibf_risk_score"] >= threshold).astype(int)
    features["prediction_name"] = features["predicted_label"].map({
        0: "benign",
        1: "suspicious"
    })

    features.to_csv(WINDOW_FEATURES_CSV, index=False)

    metrics = evaluate_detection(
        features["true_label"].values,
        features["predicted_label"].values
    )

    metrics["threshold"] = threshold
    metrics["window_seconds"] = window_seconds
    metrics["total_windows"] = int(len(features))
    metrics["benign_windows"] = int((features["true_label"] == 0).sum())
    metrics["suspicious_windows"] = int((features["true_label"] == 1).sum())

    detection_df = pd.DataFrame([metrics])
    detection_df.to_csv(DETECTION_RESULTS_CSV, index=False)

    md = "# FIBF Safe File-System Simulation Summary\n\n"
    md += "## Raw Event Summary\n\n"
    md += f"- Total raw events: {len(df)}\n"
    md += f"- File-level events used for feature extraction: {len(df_files)}\n\n"

    md += "### Event Type Counts\n\n"
    md += df["event_type"].value_counts().to_markdown()
    md += "\n\n"

    md += "### Watch Area Counts\n\n"
    md += df["watch_area"].value_counts().to_markdown()
    md += "\n\n"

    md += "## Window Feature Summary\n\n"
    md += f"- Window size: {window_seconds} seconds\n"
    md += f"- Total windows: {metrics['total_windows']}\n"
    md += f"- Benign windows: {metrics['benign_windows']}\n"
    md += f"- Suspicious windows: {metrics['suspicious_windows']}\n\n"

    md += "## FIBF Detection Metrics\n\n"
    md += detection_df.T.reset_index().rename(
        columns={"index": "metric", 0: "value"}
    ).to_markdown(index=False)

    md += "\n\n## Interpretation\n\n"
    md += (
        "The FIBF simulation generated benign and ransomware-like harmless file-system "
        "activity inside controlled folders. The rule-based FIBF score used burst rate, "
        "modification density, extension-changing rename behavior, suspicious extension "
        "markers, deletion behavior, and temporary staging activity to classify each "
        "time window as benign or suspicious.\n\n"
    )

    md += (
        "This experiment did not use real ransomware, real encryption, or malicious code. "
        "It only simulated behavioral file-system patterns for safe research evaluation.\n"
    )

    SUMMARY_MD.write_text(md, encoding="utf-8")

    print("\nSaved window features:", WINDOW_FEATURES_CSV)
    print("Saved detection results:", DETECTION_RESULTS_CSV)
    print("Saved summary:", SUMMARY_MD)

    print("\nWindow counts:")
    print(features["true_label"].value_counts().rename(index={0: "benign", 1: "suspicious"}))

    print("\nDetection metrics:")
    for k, v in metrics.items():
        if isinstance(v, float):
            print(f"{k}: {v:.4f}")
        else:
            print(f"{k}: {v}")

    print("\nTop suspicious windows:")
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
        "prediction_name"
    ]

    print(
        features.sort_values("fibf_risk_score", ascending=False)[cols]
        .head(10)
        .to_string(index=False)
    )

    print("\nFIBF feature extraction completed successfully.")


if __name__ == "__main__":
    main()