"""Week 4, Section 2: compare current files with the saved baseline."""

import csv

from file_integrity import BASELINE, SAMPLE_FOLDER, scan_folder


def compare_hashes(baseline, current):
    results = {"UNCHANGED": [], "MODIFIED": [], "DELETED": [], "ADDED": []}
    for filename in sorted(set(baseline) | set(current)):
        if filename not in current:
            status = "DELETED"
        elif filename not in baseline:
            status = "ADDED"
        elif baseline[filename] != current[filename]:
            status = "MODIFIED"
        else:
            status = "UNCHANGED"
        results[status].append(filename)
    return results


def main():
    print("Section 2 - Detecting suspicious file changes")
    if not BASELINE.is_file():
        raise FileNotFoundError("Run file_integrity.py first to create baseline.csv.")
    if not SAMPLE_FOLDER.is_dir():
        raise FileNotFoundError("Keep the sample_files folder beside this script.")

    with BASELINE.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    if not rows or any(not row.get("filename") or not row.get("sha256") for row in rows):
        raise ValueError("baseline.csv must contain filenames and SHA-256 hashes.")
    baseline = {row["filename"]: row["sha256"] for row in rows}
    if len(baseline) != len(rows):
        raise ValueError("baseline.csv contains duplicate filenames.")

    results = compare_hashes(baseline, scan_folder(SAMPLE_FOLDER))
    for status, filenames in results.items():
        for filename in filenames:
            print(f"{status}: {filename}")

    print("Summary:", ", ".join(f"{len(names)} {status.lower()}" for status, names in results.items()))
    if any(results[status] for status in ("MODIFIED", "DELETED", "ADDED")):
        print("Changes detected. Investigate before deciding whether they are authorised.")
    else:
        print("No changes detected against the saved baseline.")
    print("The baseline has not been changed.")


if __name__ == "__main__":
    main()
