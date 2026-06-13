# ============================================================
# FIBF File Integrity Behavior Monitor
# Project: X-FIBF Ransomware Detection Research
# Purpose:
#   Monitor harmless file-system activity inside fibf_watch_folder
#   and save raw file events for later behavioral feature extraction.
#
# Safety:
#   This script does NOT encrypt, delete, damage, or modify files.
#   It only observes file-system events.
# ============================================================

from pathlib import Path
from datetime import datetime
import csv
import time
import os
import sys

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


# ------------------------------------------------------------
# Project paths
# ------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]

WATCH_DIR = PROJECT_ROOT / "fibf_watch_folder"

LOG_DIR = PROJECT_ROOT / "results" / "fibf_simulation" / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

RAW_EVENT_LOG = LOG_DIR / "raw_file_events.csv"


# ------------------------------------------------------------
# CSV header
# ------------------------------------------------------------
CSV_FIELDS = [
    "timestamp",
    "event_type",
    "src_path",
    "dest_path",
    "relative_src_path",
    "relative_dest_path",
    "is_directory",
    "file_extension",
    "file_size_bytes",
    "watch_area",
    "process_label",
]


def get_relative_path(path_value):
    if not path_value:
        return ""

    try:
        return str(Path(path_value).resolve().relative_to(WATCH_DIR.resolve()))
    except Exception:
        return str(path_value)


def get_file_extension(path_value):
    if not path_value:
        return ""

    try:
        p = Path(path_value)
        if p.is_dir():
            return ""
        return p.suffix.lower()
    except Exception:
        return ""


def get_file_size(path_value):
    if not path_value:
        return 0

    try:
        p = Path(path_value)
        if p.exists() and p.is_file():
            return p.stat().st_size
        return 0
    except Exception:
        return 0


def get_watch_area(path_value):
    """
    Classify event source area:
    - benign_area
    - suspicious_area
    - unknown
    """
    if not path_value:
        return "unknown"

    path_str = str(path_value).lower()

    if "benign_area" in path_str:
        return "benign_area"

    if "suspicious_area" in path_str:
        return "suspicious_area"

    return "unknown"


def ensure_csv_header():
    if not RAW_EVENT_LOG.exists():
        with open(RAW_EVENT_LOG, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
            writer.writeheader()


def write_event(event_type, src_path, dest_path="", is_directory=False):
    timestamp = datetime.now().isoformat(timespec="milliseconds")

    src_path = str(src_path) if src_path else ""
    dest_path = str(dest_path) if dest_path else ""

    # For moved event, final file size is usually at destination.
    size_path = dest_path if dest_path else src_path

    row = {
        "timestamp": timestamp,
        "event_type": event_type,
        "src_path": src_path,
        "dest_path": dest_path,
        "relative_src_path": get_relative_path(src_path),
        "relative_dest_path": get_relative_path(dest_path),
        "is_directory": bool(is_directory),
        "file_extension": get_file_extension(size_path),
        "file_size_bytes": get_file_size(size_path),
        "watch_area": get_watch_area(src_path if src_path else dest_path),
        "process_label": "file_monitor",
    }

    with open(RAW_EVENT_LOG, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writerow(row)

    print(
        f"[{timestamp}] {event_type.upper():<9} | "
        f"area={row['watch_area']:<15} | "
        f"file={row['relative_src_path']} "
        f"{'-> ' + row['relative_dest_path'] if row['relative_dest_path'] else ''}"
    )


class FIBFEventHandler(FileSystemEventHandler):
    def on_created(self, event):
        write_event(
            event_type="created",
            src_path=event.src_path,
            is_directory=event.is_directory,
        )

    def on_modified(self, event):
        write_event(
            event_type="modified",
            src_path=event.src_path,
            is_directory=event.is_directory,
        )

    def on_deleted(self, event):
        write_event(
            event_type="deleted",
            src_path=event.src_path,
            is_directory=event.is_directory,
        )

    def on_moved(self, event):
        write_event(
            event_type="moved",
            src_path=event.src_path,
            dest_path=event.dest_path,
            is_directory=event.is_directory,
        )


def main():
    print("=" * 80)
    print("FIBF File Integrity Behavior Monitor")
    print("=" * 80)
    print("Project root:", PROJECT_ROOT)
    print("Watch directory:", WATCH_DIR)
    print("Raw event log:", RAW_EVENT_LOG)
    print("=" * 80)

    if not WATCH_DIR.exists():
        print("ERROR: Watch directory does not exist.")
        print("Expected:", WATCH_DIR)
        sys.exit(1)

    ensure_csv_header()

    event_handler = FIBFEventHandler()
    observer = Observer()
    observer.schedule(event_handler, str(WATCH_DIR), recursive=True)

    observer.start()

    print("\nMonitoring started.")
    print("Keep this terminal open.")
    print("Press CTRL + C to stop.\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping monitor...")
        observer.stop()

    observer.join()
    print("Monitor stopped.")
    print("Saved raw events to:", RAW_EVENT_LOG)


if __name__ == "__main__":
    main()