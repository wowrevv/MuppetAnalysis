#!/usr/bin/env python3
"""Scaffold a new raid folder under raids/<YYYY-MM-DD>-<zone-slug>/."""
import json
import re
import sys
from pathlib import Path

if len(sys.argv) < 4:
    sys.exit('Usage: python3 new_raid.py <YYYY-MM-DD> "<Zone Name>" <WCL_CODE> [10-Man|20-Man]')

date_str, zone_name, wcl_code = sys.argv[1], sys.argv[2], sys.argv[3]
size = sys.argv[4] if len(sys.argv) > 4 else "10-Man"
zone_slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"^the\s+", "", zone_name.lower())).strip("-")
raid_id = f"{date_str}-{zone_slug}"

root = Path(__file__).resolve().parents[4]
raid_dir = root / "raids" / raid_id
(raid_dir / "reports").mkdir(parents=True, exist_ok=True)

manifest_path = raid_dir / "raid.json"
if not manifest_path.exists():
    starter = {
        "id": raid_id,
        "date": date_str,
        "zone": zone_name,
        "zone_id": 3003,
        "size": size,
        "wcl_code": wcl_code,
        "wcl_url": f"https://forever.warcraftlogs.com/reports/{wcl_code}",
        "progress": "0/9",
        "wipes": 0,
        "clear_time": "0:00:00",
        "coverage_badge": "Full Roster + Speedrun Audit",
        "summary": "Summary pending analysis.",
        "raid_lead_report": "raid-lead",
        "bosses": [],
        "attendees": [],
    }
    manifest_path.write_text(json.dumps(starter, indent=2) + "\n", encoding="utf-8")

print(f"Scaffolded {raid_dir}")
