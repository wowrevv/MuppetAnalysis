---
name: analyze-raid
description: >-
  Use this skill when the user wants a full raid review of a Warcraft Logs report on
  forever.warcraftlogs.com, per-player class/spec coaching tips, overall speedrun pace
  analysis against Top-10 clears, and publication to MuppetAnalysis GitHub Pages.
---

# Analyze Raid — End-to-End Speedrun & Per-Raider Forensic Workflow

Run this 3-stage pipeline whenever a new `https://forever.warcraftlogs.com/reports/<CODE>` URL arrives. It guarantees **only 1 Chrome remote-debugging prompt** while still running **a separate dedicated AI analyst for every attendee's class/spec plus a dedicated Raid Pace & Raid Lead strategist**.

## Stage 1 — Single-Browser Bulk Harvest (`wcl-harvest`)

1. Read [`../wcl-harvest/SKILL.md`](../wcl-harvest/SKILL.md) and [`../wcl-harvest/references/wcl_endpoints_and_quirks.md`](../wcl-harvest/references/wcl_endpoints_and_quirks.md).
2. Invoke **one** `browser` subagent (`Model: "inherit"`) to connect to an open `forever.warcraftlogs.com` tab and run structured `evaluate_script` `fetch(...)` batches covering:
   - **Batch 1:** Fights & timestamps, all players' first-boss vs final-boss `/reports/summary/...` (gear, enchants, oils/stones, swaps, stats, talents), raid-wide `ALL_BOSSES` (`-2`) and `ALL_TRASH` (`0`) tables, all `interrupts-events`, all `dispels-events`, and all fights with deaths or `>60s` trash duration.
   - **Batches 2..N (2 raiders per batch):** Decoded talents, report-wide exact spell-ID cast counts, all boss kills + `ALL_TRASH_COMBINED` (`damage-done`, `healing`, `damage-taken`, `casts`, `buffs`, `debuffs`), `0.01s` `casts-events` sequences, AND Zone `dps`/`hps` Top-5 rankings + `#1` parse full breakdowns across every boss.
   - **Final Batch (Pace & Death Forensics):** Pre-death `20s` event logs for every death (solving `KB = -` mechanics), boss-vs-adds target splits vs `#1` speed guild, pull-by-pull trash HP comparison vs `#1` and `#2` speed clears, and any unkilled progression boss dossier from `#1`/`#2` clears.
3. Unpack the subagent's `.system_generated/steps/*/output.txt` JSON strings into `scratch/raw/` and slice self-contained per-raider dossiers (`scratch/dossiers/<NN_player_spec>.txt` + `scratch/dossiers/raid_pace_and_lead.txt`), then kill the idle browser subagent.

## Stage 2 — Parallel Per-Spec & Speedrun Analysts (`run_workflow`)

1. Read the `run-workflow` skill and [`../speedrun-pace-audit/SKILL.md`](../speedrun-pace-audit/SKILL.md).
2. Adapt [`./scripts/workflow_template.py`](./scripts/workflow_template.py) for the current roster (`1` agent per attendee + `1` Raid Pace & Raid Lead strategist, all `type_name="self"`, `model="inherit"`).
3. Require every analyst to:
   - Read their spec's Classic+ Forever LLM Wiki brain (`wiki/classes/<class>-<spec>.md`), synced sim APLs (`wiki/apls/<class>/`), `wiki/mechanics/forever-global-mechanics.md`, `wiki/mechanics/consumables-and-enchants.md`, and `wiki/bosses/<zone>.md` BEFORE evaluating casts or gear.
   - Run `python3` scripts against their assigned dossier to compute exact `0.01s` cooldown drifts, channel/shot clips, seal twists, downrank HoT blocks, frontal-arc parries, and F1→Final gear swaps.
   - Deliver an executive scorecard (bosses + `ALL_TRASH_COMBINED`), data-backed strengths, and **at least 8–10 specific, non-obvious, numbers-backed tips** with **zero references to any private addon or UI tool**.
4. Cross-check cross-analyst claims (e.g., verify flasks & `Well Fed` by exact `sp=` ID across per-player `[BUFFS]`, and verify unbroken cocoons/CC before blaming a tank for missed taunts), and ingest any newly discovered Classic+ Forever mechanics or live patch shifts back into `wiki/` (`python3 scripts/lint_wiki.py`).

## Stage 3 — Scaffold, Verify & Publish (`publish-raid`)

1. Follow [`../publish-raid/SKILL.md`](../publish-raid/SKILL.md):
   - Scaffold `raids/<YYYY-MM-DD>-<zone-slug>/` (`raid.json` + `reports/<player-slug>.md` + `reports/raid-lead.md` + `reports/master-summary.md`).
   - Run `python3 scripts/build_site.py --test` to generate `docs/` and assert zero broken links, zero `file:///` leaks, and zero forbidden terms.
   - Commit and `git push origin main`, then print the ready-to-paste Discord summary with direct GitHub Pages URLs for every raider!
