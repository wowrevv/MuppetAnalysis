---
name: publish-raid
description: >-
  Use this skill when scaffolding a new raid directory under raids/, generating or validating
  the static GitHub Pages site in docs/, pushing to GitHub, or formatting Discord share links.
---

# Publish Raid — Scaffolding, Build, Self-Check & GitHub Pages Deploy

## 1. Scaffold a New Raid Folder

Run [`./scripts/new_raid.py`](./scripts/new_raid.py) to create `raids/<YYYY-MM-DD>-<zone-slug>/` with a starter `raid.json` and `reports/` folder:

```bash
python3 .agents/skills/publish-raid/scripts/new_raid.py 2027-01-05 "The Barrow Deeps" GDajkbXBRAv4wfgd
```

## 2. Populate Reports & `raid.json`

Place markdown reports inside `raids/<id>/reports/`:
- `raid-lead.md` — Overall Pace vs Top-10, Trash Route Skips, Boss Mechanics Forensics, Next-Boss Plan & 10+ Raid Lead Tips.
- `<player-slug>.md` — Individual raider's unabridged forensic report (`8–12` `0.01s`-verified tips, executive boss + trash scorecard, gear/enchant audit).
- Optional `master-summary.md` — All-in-one raid sheet.

Fill `raids/<id>/raid.json` (follow `raids/2026-12-29-barrow-deeps/raid.json` as the canonical schema):
- `id`, `date`, `zone`, `zone_id`, `size`, `wcl_code`, `wcl_url`, `progress`, `wipes`, `clear_time`, `coverage_badge`, `summary`
- `speed_comparison` (`target_top10_cutoff`, `projected_next_week`, `runs[]` with `boss_sec`, `trash_sec`, `idle_sec`, `total`, `note`)
- `bosses[]` (`fight`, `short`, `name`, `our_time`, `prog_time`, `raid_dps`, `deaths`)
- `attendees[]` (`name`, `slug`, `class`, `spec`, `role`, `talents`, `ilvl`, `metric`, `boss_val`, `avg_parse`, `best_parse`, `trash_val`, `trash_rank`, `active_boss`, `active_trash`, `deaths`, `boss_parses[]`, `report`, `headline`, `tips_count`, `discord_dm`)

## 3. Build & Run Self-Checks

```bash
python3 scripts/build_site.py --test
```

This rebuilds `docs/` cleanly and verifies:
- Every relative `.html` link resolves on disk.
- Zero `file:///` paths leaked into HTML.
- Zero forbidden private-tool terms appear anywhere in generated pages.
- Every page contains Discord OpenGraph preview tags (`og:title`, `og:description`, class `theme-color`).

## 4. Commit, Push & Share Links

```bash
git add raids/ docs/ assets/ scripts/
git commit -m "Add <YYYY-MM-DD> <Zone> raid analysis (<progress>, <clear_time>)"
git push origin main
```

Shareable URLs immediately go live at:
- Hub: `https://wowrevv.github.io/MuppetAnalysis/raids/<id>/`
- Raid Lead: `https://wowrevv.github.io/MuppetAnalysis/raids/<id>/raid-lead.html`
- Each Raider: `https://wowrevv.github.io/MuppetAnalysis/raids/<id>/<player-slug>.html`
