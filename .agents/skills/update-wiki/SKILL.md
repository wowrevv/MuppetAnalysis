---
name: update-wiki
description: >-
  Use this skill to perform a weekly refresh of the Classic+ Forever LLM Wiki (wiki/):
  syncing updated APLs from github.com/wowsims/forever, harvesting fresh Top-20 per-spec
  per-boss WCL meta data, ingesting new Wowhead Forever guide updates or patch notes,
  updating spec/boss/meta pages, and running wiki health linting.
---

# Update Wiki — Weekly Classic+ Forever Meta & Sim APL Refresh

Follow the [`wiki/SCHEMA.md`](../../../wiki/SCHEMA.md) LLM Wiki ruleset whenever refreshing our knowledge brain each week or after a Classic+ Forever patch.

## 1. Sync Simulator APLs (`wowsims/forever`)

Pull the latest `.apl.json`, `.apl.siml`, and SIML rotations from `https://github.com/wowsims/forever` into `wiki/apls/`:

```bash
python3 scripts/sync_apls.py --test
```

Review `git diff wiki/apls/` to spot any newly added specs, changed rotation priorities, or updated consumable/imbue defaults.

## 2. Weekly Top-20 Per-Spec Per-Boss Meta Harvest (`wcl-harvest`)

Using **one** `browser` subagent attached to an existing `forever.warcraftlogs.com` tab (never multi-connect Chrome; never bypass Cloudflare):
1. Harvest Top-20 rows (`rank`, `player`, `guild`, `val`, `duration`, `date`, `talents`, `trinkets`, `reportCode`, `fightId`) across all **28 specs** for every active raid zone:
   - **Zone `3002` — Hyjal Summit (20-Man, 13 bosses):** `3337,3344,3339,3340,3341,3342,3343,3338,3345,3346,3347,3348,3349`
   - **Zone `3003` — The Barrow Deeps (10-Man, 9 bosses):** `3483,3489,3484,3486,3491,3485,3487,3490,3488`
   - *(Add any newly released Classic+ Forever raid zones as they unlock.)*
2. Save immutable dated aggregate snapshots into `wiki/raw/weekly-meta/<YYYY-MM-DD>-zone<ID>-<slug>-top20.json`.
3. Deep-dive `#1` parses (`summary` decoded talents/gear/enchants, primary ability table, `casts`, all-category `buffs`) for any spec whose `#1` build, trinket, weapon imbue, or DPS ceiling shifted meaningfully since last week.

## 3. Compile Wiki Updates & Weekly Meta Report

1. Compare the new weekly snapshot against the previous `wiki/raw/weekly-meta/` snapshot to detect:
   - Talent split shifts, rising trinkets/set bonuses, new boss cheese/tips & tricks, and live server hotfixes/nerfs.
2. Update affected pages in `wiki/classes/<spec>.md`, `wiki/bosses/<zone>.md`, and `wiki/mechanics/` (marking superseded facts clearly with dates).
3. Publish a new dated synthesis at `wiki/meta/<YYYY-MM-DD>-weekly-meta.md`.
4. Update `wiki/index.md` and append a chronological entry (`## [YYYY-MM-DD] weekly-meta | ...`) to `wiki/log.md`.

## 4. Lint & Commit

```bash
python3 scripts/lint_wiki.py
python3 scripts/build_site.py --test
```

Verify zero broken links, zero orphan pages, zero forbidden terms, and valid APL JSONs before committing and pushing.
