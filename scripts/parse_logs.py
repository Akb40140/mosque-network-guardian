import json
from pathlib import Path

LOG_FILE = Path("logs/eve.sample.json")

def parse_alerts(filepath):
    alerts = []
    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            event = json.loads(line)
            if event.get("event_type") != "alert":
                continue
            alert = event.get("alert", {})
            alerts.append({
                "timestamp": event.get("timestamp"),
                "src_ip": event.get("src_ip"),
                "dest_ip": event.get("dest_ip"),
                "dest_port": event.get("dest_port"),
                "action": alert.get("action"),
                "severity": alert.get("severity"),
                "signature": alert.get("signature"),
                "category": alert.get("category"),
            })
    return alerts

if __name__ == "__main__":
    alerts = parse_alerts(LOG_FILE)
    print(f"Parsed {len(alerts)} alerts")
    for a in alerts:
        print(json.dumps(a, indent=2))