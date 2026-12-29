# MuppetAnalysis

Static `0.01s` Warcraft Logs forensic archive & **Top-10 Speedrun Intelligence Hub** for Classic+ Forever raids.

- **Live Site:** `https://wowrevv.github.io/MuppetAnalysis/`
- **First-Level Structure:** Indexed by **Raid Date & Attendees** (`raids/<YYYY-MM-DD>-<zone-slug>/`), built to accumulate raids over time with instant attendee & zone filtering, class-colored parse heatmaps, Discord OpenGraph link previews, and 1-click **Copy Discord DM** coaching summaries.

## Project Layout

```text
MuppetAnalysis/
├── AGENTS.md                         # Always-on rules for AI raid reviews
├── .agents/skills/                   # Repeatable AI skills for weekly speedrun analysis
│   ├── analyze-raid/                 # End-to-end 2-stage orchestrator (1 harvester -> N spec agents)
│   ├── wcl-harvest/                  # Forever WCL internal endpoints & server combat-log quirks
│   ├── speedrun-pace-audit/          # Boss/Trash/Idle decomposition & trash-skip diffing vs Top 10
│   └── publish-raid/                 # Raid folder scaffolding, site build & Discord link generator
├── assets/style.css                  # WoW class-colored & WCL parse-colored dark theme
├── raids/
│   ├── 2026-12-29-barrow-deeps/      # raid.json + 10/10 raider reports + Raid Lead & Umbrinoth plan
│   └── 2026-12-28-hyjal-summit/      # raid.json + 17 attendees + 2 deep 10-boss spotlights
├── scripts/build_site.py             # Pure-stdlib Python static HTML generator + self-check suite
└── docs/                             # Generated static GitHub Pages output
```

## Adding a New Raid

Open this folder in Antigravity and ask:

> *"Analyze our new raid `https://forever.warcraftlogs.com/reports/<CODE>` using `analyze-raid` and publish it to GitHub Pages."*

Or build locally at any time (requires only Python 3 standard library—zero `pip` or `npm` packages):

```bash
python3 scripts/build_site.py --test
python3 -m http.server 8000 -d docs
```
