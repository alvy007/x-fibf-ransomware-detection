# ============================================================
# Benign File Activity Simulator
# Project: X-FIBF Ransomware Detection Research
#
# Purpose:
#   Generate harmless normal user-like file activity:
#   - create small text files
#   - modify files slowly
#   - rename a few files
#   - delete a few temporary files
#
# Safety:
#   This script works only inside fibf_watch_folder/benign_area.
# ============================================================

from pathlib import Path
from datetime import datetime
import time
import random
import string


PROJECT_ROOT = Path(__file__).resolve().parents[2]
BENIGN_DIR = PROJECT_ROOT / "fibf_watch_folder" / "benign_area"

BENIGN_DIR.mkdir(parents=True, exist_ok=True)


def random_text(length=200):
    words = [
        "report", "student", "project", "meeting", "normal",
        "document", "note", "research", "analysis", "summary"
    ]
    return " ".join(random.choice(words) for _ in range(length // 7))


def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def append_file(path, content):
    with open(path, "a", encoding="utf-8") as f:
        f.write("\n" + content)


def main():
    print("=" * 80)
    print("Benign File Activity Simulator")
    print("=" * 80)
    print("Target directory:", BENIGN_DIR)
    print("Safety: only harmless dummy files will be created/modified.")
    print("=" * 80)

    random.seed(42)

    created_files = []

    # 1. Create normal files slowly
    print("\n[1] Creating benign files slowly...")
    for i in range(20):
        file_path = BENIGN_DIR / f"benign_document_{i:03d}.txt"
        content = (
            f"Benign document ID: {i}\n"
            f"Created at: {datetime.now().isoformat()}\n\n"
            f"{random_text(300)}\n"
        )
        write_file(file_path, content)
        created_files.append(file_path)
        print("Created:", file_path.name)
        time.sleep(random.uniform(0.15, 0.45))

    # 2. Modify selected files slowly
    print("\n[2] Modifying some benign files...")
    selected_for_modify = random.sample(created_files, 8)

    for file_path in selected_for_modify:
        append_file(
            file_path,
            f"Normal user update at {datetime.now().isoformat()}: {random_text(100)}"
        )
        print("Modified:", file_path.name)
        time.sleep(random.uniform(0.2, 0.6))

    # 3. Rename a few files
    print("\n[3] Renaming a few benign files...")
    selected_for_rename = random.sample(created_files, 4)

    for old_path in selected_for_rename:
        if old_path.exists():
            new_path = old_path.with_name(old_path.stem + "_renamed.txt")
            old_path.rename(new_path)
            print("Renamed:", old_path.name, "->", new_path.name)

            # Update list
            created_files.remove(old_path)
            created_files.append(new_path)

            time.sleep(random.uniform(0.3, 0.7))

    # 4. Delete a few temporary files
    print("\n[4] Creating and deleting temporary benign files...")
    for i in range(5):
        temp_path = BENIGN_DIR / f"benign_temp_{i:03d}.tmp"
        write_file(temp_path, "temporary benign content")
        print("Temp created:", temp_path.name)
        time.sleep(random.uniform(0.2, 0.4))

        temp_path.unlink()
        print("Temp deleted:", temp_path.name)
        time.sleep(random.uniform(0.2, 0.4))

    print("\nBenign simulation completed successfully.")


if __name__ == "__main__":
    main()