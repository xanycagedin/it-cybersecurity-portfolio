import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

FAIL = re.compile(r"Failed password for (?:invalid user )?(\S+) from ([0-9.]+)")
OK = re.compile(r"Accepted (?:password|publickey) for (\S+) from ([0-9.]+)")

def analyze(lines, threshold=3):
    failed, successful = Counter(), Counter()
    events = []
    for number, line in enumerate(lines, 1):
        match = FAIL.search(line)
        if match:
            user, ip = match.groups()
            failed[ip] += 1
            events.append({"line": number, "event": "failed_login", "user": user, "ip": ip})
            continue
        match = OK.search(line)
        if match:
            user, ip = match.groups()
            successful[ip] += 1
            events.append({"line": number, "event": "successful_login", "user": user, "ip": ip})
    alerts = [
        {"severity": "medium", "ip": ip, "count": count,
         "message": f"{count} failed logins from {ip}; investigate context."}
        for ip, count in failed.items() if count >= threshold
    ]
    return {
        "summary": {"events": len(events), "failed": sum(failed.values()),
                    "successful": sum(successful.values())},
        "failed_by_ip": dict(failed), "successful_by_ip": dict(successful),
        "alerts": alerts, "events": events
    }

def main():
    parser = argparse.ArgumentParser(description="Analyze SSH authentication logs.")
    parser.add_argument("logfile", nargs="?", default="sample_auth.log")
    args = parser.parse_args()
    path = Path(args.logfile)
    if not path.is_file():
        parser.error("Log file not found.")
    report = analyze(path.read_text(encoding="utf-8", errors="replace").splitlines())
    print("SOC LOG ANALYZER")
    print("Events:", report["summary"]["events"], "Failed:", report["summary"]["failed"],
          "Successful:", report["summary"]["successful"])
    for alert in report["alerts"]:
        print("[ALERT]", alert["message"])
    if not report["alerts"]:
        print("No threshold-based alerts.")
    Path("soc_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    with open("soc_events.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["line", "event", "user", "ip"])
        writer.writeheader()
        writer.writerows(report["events"])
    print("Reports saved: soc_report.json and soc_events.csv")

if __name__ == "__main__":
    main()
