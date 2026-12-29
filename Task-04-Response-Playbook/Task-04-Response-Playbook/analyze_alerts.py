#!/usr/bin/env python3
"""Analyze fictional practice alerts and produce a defensive triage output.

This script performs offline analysis only. It does not connect to systems,
block accounts, change configurations, or conduct live testing.
"""
from pathlib import Path
import argparse
import csv
import sys

REQUIRED = ["alert_id", "timestamp", "asset", "event", "severity", "source"]
ALLOWED_SEVERITIES = {"low", "medium", "high", "critical"}

def load_rows(path):
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("Input is empty or has no header.")
        missing = [c for c in REQUIRED if c not in reader.fieldnames]
        if missing:
            raise ValueError("Missing required columns: " + ", ".join(missing))
        return list(reader)

def triage(row):
    severity = (row.get("severity") or "").strip().lower()
    if severity not in ALLOWED_SEVERITIES:
        raise ValueError(f"Unsupported severity {severity!r} for alert {row.get('alert_id','(unknown)')}")
    actions = {
        "low": ("Record and monitor", "Service owner; include in routine review"),
        "medium": ("Validate alert context; preserve relevant logs", "Security analyst; escalate if repeated or corroborated"),
        "high": ("Prioritize investigation; recommend containment review", "Security lead and asset owner immediately"),
        "critical": ("Initiate incident coordination; recommend urgent containment decision", "Incident lead and designated management immediately"),
    }
    action, escalation = actions[severity]
    return {
        **row,
        "recommended_action": action,
        "escalation_path": escalation,
        "live_action_taken": "No - guidance only",
    }

def write_csv(path, rows):
    fields = REQUIRED + ["recommended_action", "escalation_path", "live_action_taken"]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def main():
    parser = argparse.ArgumentParser(description="Offline defensive alert triage")
    parser.add_argument("--input", default="input/practice-data.csv")
    parser.add_argument("--output", default="output/processed-alerts.csv")
    args = parser.parse_args()
    src, dst = Path(args.input), Path(args.output)
    rows = load_rows(src)
    if not rows:
        raise ValueError("Input contains a header but no alert records.")
    result = [triage(r) for r in rows]
    dst.parent.mkdir(parents=True, exist_ok=True)
    write_csv(dst, result)
    print(f"Processed {len(result)} alerts -> {dst}")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
