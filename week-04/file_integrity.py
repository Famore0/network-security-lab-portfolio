"""Week 4, Section 1: record a SHA-256 baseline for sample files."""

import csv
from datetime import datetime, timezone
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SAMPLE_FOLDER = ROOT / "sample_files"
BASELINE = ROOT / "baseline.csv"


def file_hash(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scan_folder(folder):
    """Return relative file paths and hashes in a consistent order."""
    return {
        path.relative_to(folder).as_posix(): file_hash(path)
        for path in sorted(folder.rglob("*"))
        if path.is_file()
    }


def main():
    print("Section 1 - File integrity baseline")
    if BASELINE.exists():
        print("baseline.csv already exists. Keep it for the Section 2 comparison.")
        return
    if not SAMPLE_FOLDER.is_dir():
        raise FileNotFoundError("Keep the sample_files folder beside this script.")

    hashes = scan_folder(SAMPLE_FOLDER)
    if not hashes:
        raise ValueError("The sample_files folder must contain files to hash.")
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")

    # Exclusive creation protects an existing baseline from accidental replacement.
    with BASELINE.open("x", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=["filename", "sha256", "timestamp_utc"])
        writer.writeheader()
        for filename, digest in hashes.items():
            writer.writerow({"filename": filename, "sha256": digest, "timestamp_utc": timestamp})
            print(f"{filename}: {digest}")

    print("Files recorded:", len(hashes))
    print("Baseline saved to:", BASELINE)
    print("Each CSV row contains the filename, SHA-256 hash and UTC baseline timestamp.")
    print("Keep the baseline and sample files for Section 2.")


if __name__ == "__main__":
    main()
