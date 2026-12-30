# Classic+ Forever LLM Wiki — Chronological Audit Log (`log.md`)

Append-only history of wiki ingests, weekly meta refreshes, sim APL syncs, and lint passes.

## [2026-12-30] init | Classic+ Forever LLM Wiki Bootstrap (Patch 1.60.1)
- **Sim APL Repo Sync (`scripts/sync_apls.py`):** Mirrored `52` `.apl.json` / `.apl.siml` / SIML rotation files from `github.com/wowsims/forever` commit `3fd7059` into `wiki/apls/`.
- **Wowhead Forever Ingest (`wiki/raw/wowhead/`):** Extracted `200/200` Patch 1.60.1 endgame class guide pages (`3.43M` resolved chars across all 28 specs + Racials + Hunter Pets + Shaman Tank) into `31` immutable raw snapshots.
- **Weekly Top-20 WCL Meta Ingest (`wiki/raw/weekly-meta/`):** Harvested `12,257` Top-20 parses across all `28` specs × `22` raid bosses (`7,280` Zone 3002 Hyjal Summit + `4,977` Zone 3003 Barrow Deeps) with exact talent splits & named trinkets, plus `78` `#1` full parse deep-dives covering all `28/28` specs.
- **Compiled Knowledge Base (`33` Pages):** Compiled all `28` spec brains (`wiki/classes/*.md`), `2` global mechanics/consumables references (`wiki/mechanics/*.md`), `2` boss meta encyclopedias (`wiki/bosses/*.md`), and inaugural weekly report (`wiki/meta/2026-12-30-weekly-meta.md`).

## [2026-12-31] lint | Fix RaidCrit Contradiction (Moonkin Aura & Leader of the Pack)
- **Root Cause Fixed:** `wiki/bosses/hyjal-summit.md`, `wiki/classes/druid-guardian.md`, and `wiki/classes/druid-balance.md` had a Vanilla-era contradiction claiming `Moonkin Aura [sp=24907]` only granted Spell Crit or hurt melee by overwriting `Leader of the Pack [sp=24932]`. Verified directly against `wowsims/forever/sim/core/buffs/buffs_auto_gen.go` (`RaidCrit` `SingleAura`): **BOTH are `45 yd` raid-wide AND grant the exact same `+3%` ALL Crit (Melee, Ranged, AND Spell)**, and WCL omits untouched static passive rows when no Druid shifts mid-fight.
- **Propagated Fix:** Corrected all 4 wiki pages, added a regression check in `scripts/lint_wiki.py`, and cleaned all 9 affected `2026-12-30-hyjal-summit` reports & Discord DMs.

