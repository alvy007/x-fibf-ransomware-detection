# ============================================================
# Suspicious File Activity Simulator
# Project: X-FIBF Ransomware Detection Research
#
# Purpose:
#   Generate harmless ransomware-like file behavior patterns:
#   - rapid file creation
#   - burst modification
#   - extension-change renaming
#   - high-frequency operations
#   - temporary marker files
#
# Safety:
#   This script does NOT run malware.
#   This script does NOT perform real encryption.
#   This script only modifies dummy files inside:
#   fibf_watch_folder/suspicious_area
# ============================================================

from pathlib import Path
from datetime import datetime
import time
import random
import string


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SUSPICIOUS_DIR = PROJECT_ROOT / "fibf_watch_folder" / "suspicious_area"

SUSPICIOUS_DIR.mkdir(parents=True, exist_ok=True)


def random_payload(length=500):
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(chars) for _ in range(length))


def write_file(path, content):
    with open(path, "w", encoding="utf-8", errors="ignore") as f:
        f.write(content)


def append_file(path, content):
    with open(path, "a", encoding="utf-8", errors="ignore") as f:
        f.write("\n" + content)


def main():
    print("=" * 80)
    print("Suspicious Ransomware-like File Activity Simulator")
    print("=" * 80)
    print("Target directory:", SUSPICIOUS_DIR)
    print("Safety: harmless dummy simulation only; no real encryption.")
    print("=" * 80)

    random.seed(2026)

    dummy_files = []

    # --------------------------------------------------------
    # 1. Rapid creation of dummy victim-like files
    # --------------------------------------------------------
    print("\n[1] Rapidly creating dummy files...")
    for i in range(50):
        file_path = SUSPICIOUS_DIR / f"victim_file_{i:03d}.txt"
        content = (
            f"Dummy victim file ID: {i}\n"
            f"Created at: {datetime.now().isoformat()}\n"
            f"This is harmless research simulation data.\n\n"
            f"{random_payload(600)}\n"
        )
        write_file(file_path, content)
        dummy_files.append(file_path)
        print("Created:", file_path.name)
        time.sleep(random.uniform(0.01, 0.04))

    # --------------------------------------------------------
    # 2. Burst modification, similar to pre-encryption staging
    # --------------------------------------------------------
    print("\n[2] Burst modifying files...")
    for file_path in list(dummy_files):
        if file_path.exists():
            append_file(
                file_path,
                f"SIMULATED_TRANSFORM_BLOCK at {datetime.now().isoformat()} :: {random_payload(400)}"
            )
            print("Modified:", file_path.name)
            time.sleep(random.uniform(0.005, 0.02))

    # --------------------------------------------------------
    # 3. Extension-change renaming, ransomware-like but harmless
    # --------------------------------------------------------
    print("\n[3] Renaming files with harmless .xfibf_locked extension...")
    renamed_files = []

    for file_path in list(dummy_files):
        if file_path.exists():
            new_path = file_path.with_suffix(file_path.suffix + ".xfibf_locked")
            file_path.rename(new_path)
            renamed_files.append(new_path)
            print("Renamed:", file_path.name, "->", new_path.name)
            time.sleep(random.uniform(0.005, 0.02))

    # --------------------------------------------------------
    # 4. Create marker/readme-like dummy notes
    # --------------------------------------------------------
    print("\n[4] Creating harmless marker notes...")
    for i in range(5):
        note_path = SUSPICIOUS_DIR / f"SIMULATED_NOTICE_{i:03d}.txt"
        note_text = (
            "This is a harmless simulation marker file.\n"
            "No real ransomware, encryption, or malicious behavior is used.\n"
            f"Generated at: {datetime.now().isoformat()}\n"
        )
        write_file(note_path, note_text)
        print("Marker created:", note_path.name)
        time.sleep(random.uniform(0.01, 0.03))

    # --------------------------------------------------------
    # 5. Delete a small number of temporary dummy files
    # --------------------------------------------------------
    print("\n[5] Creating and deleting temporary staging files...")
    for i in range(10):
        temp_path = SUSPICIOUS_DIR / f"staging_temp_{i:03d}.tmp"
        write_file(temp_path, random_payload(300))
        print("Temp created:", temp_path.name)
        time.sleep(random.uniform(0.005, 0.02))

        temp_path.unlink()
        print("Temp deleted:", temp_path.name)
        time.sleep(random.uniform(0.005, 0.02))

    print("\nSuspicious harmless simulation completed successfully.")
    print("Total dummy files created:", len(dummy_files))
    print("Total renamed files:", len(renamed_files))


if __name__ == "__main__":
    main()