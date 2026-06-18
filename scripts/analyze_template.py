import urllib.request
import json
import anthropic
from pathlib import Path
from parse_logs import parse_alerts

LOG_FILE = Path("logs/eve.sample.json")
CLIENT = anthropic.Anthropic(api_key="YOUR_API_KEY_HERE")
def analyze_alerts(alerts):
    alerts_text = json.dumps(alerts, indent=2)

    prompt = f"""You are a network security analyst writing for a non-technical mosque administrator who has no IT background.

Here are the network security alerts from the past week:

{alerts_text}

Respond ONLY with a valid JSON object in this exact format:
{{
  "overall_status": "one of: Safe | Needs Attention | Act Now",
  "summary": "2-3 sentences in plain English explaining what happened this week. No technical jargon.",
  "threats": [
    {{
      "what_happened": "one plain English sentence",
      "severity": "one of: Low | Medium | High",
      "action_required": "one plain English sentence telling the admin exactly what to do, or 'No action needed'"
    }}
  ],
  "recommendation": "one plain English sentence with the single most important thing the admin should do or know"
}}

Rules:
- Never use technical terms like IP address, port, protocol, signature, or CVE
- Write as if explaining to someone who has never used a computer professionally
- Be reassuring when threats were blocked, urgent when action is needed"""

    message = CLIENT.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = message.content[0].text.strip()
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(raw)

if __name__ == "__main__":
    alerts = parse_alerts(LOG_FILE)
    report = analyze_alerts(alerts)
    print(json.dumps(report, indent=2))
    with open("output/report.json", "w") as f:
        json.dump(report, f, indent=2)
    print("\nReport saved to output/report.json")

    WEBHOOK_URL = "https://akb40140.app.n8n.cloud/webhook-test/mosque-report"
    data = json.dumps(report).encode("utf-8")
    req = urllib.request.Request(WEBHOOK_URL, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        print(f"\nWebhook response: {resp.status}")