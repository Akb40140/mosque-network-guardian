content = """# Mosque Network Guardian

## Problem
Small community organizations like mosques run live networks with no IT staff and zero visibility into security threats. When something malicious happens, no one knows until it is already a problem. Staff cannot read raw network logs.

## Solution
An automated pipeline that reads Suricata network security alerts, uses Claude AI to translate them into plain English, and delivers a weekly report to the admin inbox with no technical knowledge required.

## How Claude is used
Claude is the reasoning layer. It receives raw IDS alert data and produces three outputs:
- Plain English summary of the week's activity
- Severity classification for each threat
- Specific action instructions written for a non-technical reader

Claude is not a chatbot here. It is a translator between machine data and human decision-making.

## Stack
- Python: log parsing and Claude API call
- Suricata: network intrusion detection (eve.json output)
- Claude API (claude-haiku-4-5): threat analysis and plain English generation
- n8n: workflow automation and Gmail delivery
- Gmail: report delivery to admin

## How to run
1. Clone this repo
2. Install dependencies: pip install anthropic
3. Add your Claude API key to scripts/analyze.py
4. Import n8n_workflow.json into your n8n instance
5. Connect your Gmail account in n8n
6. Run: python scripts/analyze.py
7. Check your inbox

## Who this is for
Any small nonprofit, community center, or faith organization running a network with no dedicated IT personnel. The tool requires zero technical knowledge to receive and act on the reports.

## Demo
Raw Suricata alerts go in. A plain English email comes out. The admin knows exactly what happened and what to do.
"""

with open("README.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(content)

print("README.md written successfully")