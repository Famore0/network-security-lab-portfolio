"""Week 4, Section 5: combine file checks with simulated network alerts.

Reads the lab files and simulated events. Does not monitor live traffic or
automatically block, quarantine or restore anything.
"""

from collections import Counter
import csv
from pathlib import Path

from detect_changes import compare_hashes
from file_integrity import BASELINE, SAMPLE_FOLDER, scan_folder
from signature_scan import SAMPLE_FOLDER as SIGNATURE_FOLDER, scan_text


ROOT = Path(__file__).resolve().parent
EVENTS_FILE = ROOT / "worm_events.csv"
ALERTS_FILE = ROOT / "monitor_alerts.csv"
THRESHOLD = 3


def read_csv(path, required_fields):
    with path.open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if not set(required_fields).issubset(reader.fieldnames or []):
            raise ValueError(f"Missing required CSV columns in {path.name}.")
        rows = list(reader)
    if not rows or any(not row.get(field) for row in rows for field in required_fields):
        raise ValueError(f"Empty or incomplete records in {path.name}.")
    return rows


def rate_alerts(events, threshold=THRESHOLD):
    counts = Counter((int(event["round"]), event["source"]) for event in events)
    return [
        {"category": "SIMULATED_OUTBOUND_RATE", "subject": host,
         "round": round_number,
         "detail": f"{count} attempts; threshold is more than {threshold} per round"}
        for (round_number, host), count in sorted(counts.items())
        if count > threshold
    ]


def main():
    print("Section 5 - Layered monitoring prototype")
    if not SAMPLE_FOLDER.is_dir() or not SIGNATURE_FOLDER.is_dir():
        raise FileNotFoundError("Keep the sample folders from Sections 1 and 3 beside this script.")

    baseline_rows = read_csv(BASELINE, ["filename", "sha256"])
    baseline = {row["filename"]: row["sha256"] for row in baseline_rows}
    if len(baseline) != len(baseline_rows):
        raise ValueError("Duplicate filenames in baseline.csv.")
    changes = compare_hashes(baseline, scan_folder(SAMPLE_FOLDER))
    integrity_alerts = [
        {"category": "FILE_" + status, "subject": filename, "round": "",
         "detail": "Difference from the saved baseline; investigate authorisation"}
        for status in ("MODIFIED", "DELETED", "ADDED")
        for filename in changes[status]
    ]

    signature_alerts = []
    samples = sorted(SIGNATURE_FOLDER.glob("*.txt"))
    if not samples:
        raise ValueError("No signature samples found. Run signature_scan.py first.")
    for path in samples:
        matches = scan_text(path.read_text(encoding="utf-8"))
        if matches:
            signature_alerts.append({
                "category": "SIGNATURE_MATCH", "subject": path.name, "round": "",
                "detail": f"{len(matches)} pattern matches; may be harmless documentation",
            })

    events = read_csv(EVENTS_FILE, ["round", "source", "target", "result"])
    network_alerts = rate_alerts(events)
    alerts = integrity_alerts + signature_alerts + network_alerts
    with ALERTS_FILE.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=["category", "subject", "round", "detail"])
        writer.writeheader()
        writer.writerows(alerts)

    print("File change alerts:", len(integrity_alerts))
    print("Signature file alerts:", len(signature_alerts))
    print(f"Simulated outbound-rate alerts (more than {THRESHOLD}/round):", len(network_alerts))
    print("With a threshold of more than 4/round:", len(rate_alerts(events, threshold=4)))
    print("Total alerts logged:", len(alerts))
    print("Alert log saved to:", ALERTS_FILE)
    print("\nExample alerts:")
    for alert in integrity_alerts + signature_alerts + network_alerts[:3]:
        interval = f" | round {alert['round']}" if alert["round"] != "" else ""
        print(f"{alert['category']}: {alert['subject']}{interval} | {alert['detail']}")

    print("\nThe rate check counts simulated attempts per host per round, not real connections.")
    print("Raising the threshold misses this fixed-rate scenario; alerts need context and tuning.")
    print("No automatic containment or baseline changes were performed.")


if __name__ == "__main__":
    main()
