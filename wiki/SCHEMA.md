# MuppetAnalysis Classic+ Forever LLM Wiki — Compiler Schema

This directory (`wiki/`) implements the **LLM Wiki** knowledge architecture for **Classic+ Forever** (`Patch 1.60.1+`). Instead of re-researching custom Forever mechanics, APLs, or Top-20 meta from scratch on every raid log, every analyst reads [`index.md`](./index.md) first, targets the relevant compiled spec/boss/mechanics pages, and writes new discoveries back into the wiki.

## 1. Directory Layers

| Layer | Path | Mutability | Purpose |
| :--- | :--- | :--- | :--- |
| **Schema** | `wiki/SCHEMA.md` | Maintainer-edited | Ruleset for Ingest, Query, Weekly-Meta, and Lint operations. |
| **Catalog** | `wiki/index.md` | LLM-maintained | Content-oriented master catalog of EVERY wiki page + 1-line summary. **Always read this first.** |
| **Audit Trail** | `wiki/log.md` | Append-only | Chronological log (`## [YYYY-MM-DD] <action> \| <title>`) of every ingest, meta refresh, and lint pass. |
| **Raw Sources** | `wiki/raw/` | **Immutable** | Snapshots from Wowhead Forever guides (`raw/wowhead/`) and dated WCL Top-20 meta dumps (`raw/weekly-meta/`). Never hand-edit raw files; add new dated snapshots instead. |
| **Sim APL Repo** | `wiki/apls/` | Synced via script | Exact `.apl.json`, `.apl.siml`, and SIML rotations mirrored from `https://github.com/wowsims/forever` via `python3 scripts/sync_apls.py`. |
| **Spec Brains** | `wiki/classes/` | LLM-compiled | One authoritative page per Classic+ Forever spec (28 total), triangulating Wowhead Guides + Wowsims APLs/Go code + Live Top-20 & `#1` WCL parses. |
| **Boss Brains** | `wiki/bosses/` | LLM-compiled | Per-zone, per-boss Top-20 spec dominance, fight mechanics, trinket/talent swaps, tips & tricks, and speedrun routing. |
| **Global Mechanics** | `wiki/mechanics/` | LLM-compiled | Server-wide Classic+ Forever engine rules, racials, consumables/enchants (`sp=` / `ench=` IDs), buff/debuff stacking, and WCL logging quirks. |
| **Weekly Meta** | `wiki/meta/` | LLM-compiled | Dated weekly cross-spec Top-20 meta reports tracking rising builds, trinket shifts, and live patch nerfs. |

## 2. Mandatory Conventions

1. **Zero Private Tool References:** This repo is public and shared with guildmates. Never reference private addons, automation tools, UI checkboxes, or local absolute paths anywhere in `wiki/`.
2. **Relative Markdown Cross-Links:** Always link between wiki pages using standard relative paths (`../classes/warrior-arms.md`, `../apls/warrior/dps/arms.apl.json`, `../mechanics/forever-global-mechanics.md`) so links work both in GitHub and in automated linting (`scripts/lint_wiki.py`).
3. **Exact Spell & Item IDs:** Always verify and cite `[sp=ID]`, `[item=ID]`, and `[ench=ID]` rather than relying on ambiguous display names (e.g., `Supreme Power [sp=17628]` vs `Distilled Wisdom [sp=17627]`, stat `Well Fed` vs `Well Fed XP Boost [sp=1243969]`).
4. **Explicitly Document Discrepancies:** When Wowhead guides, `wowsims/forever` APLs, and live WCL Top-20 logs disagree (e.g., post-nerf `Shadow Oil` vs `Elemental Sharpening Stone`), document the conflict explicitly and cite the live Top-20 adoption ratio (`N/260`).

## 3. Core Operational Loops

### A. Query (Before Every Raid Analysis)
1. Read `wiki/index.md`.
2. Every per-raider Stage 2 analyst reads:
   - `wiki/classes/<spec-slug>.md`
   - The linked APL file(s) under `wiki/apls/<class>/`
   - `wiki/mechanics/forever-global-mechanics.md` & `wiki/mechanics/consumables-and-enchants.md`
   - The relevant `wiki/bosses/<zone>.md` page.
3. Never invent Vanilla/TBC assumptions that contradict the compiled spec brain.

### B. Ingest (New Patch, New Guide Update, or Raid Discovery)
1. Drop immutable snapshot into `wiki/raw/` (or run `python3 scripts/sync_apls.py` for sim updates).
2. Update affected `wiki/classes/`, `wiki/mechanics/`, or `wiki/bosses/` pages — marking superseded claims clearly with dates.
3. Refresh `wiki/index.md` and append an entry to `wiki/log.md`.

### C. Weekly Top-20 Meta Refresh (`.agents/skills/update-wiki/SKILL.md`)
1. Sync `wiki/apls/` via `python3 scripts/sync_apls.py --test`.
2. Harvest fresh Top-20 per-spec per-boss WCL tables across active zones into `wiki/raw/weekly-meta/<YYYY-MM-DD>-*.json`.
3. Update Boss-by-Boss Top-20 tables & Tips/Tricks inside `wiki/classes/*.md` and `wiki/bosses/*.md`, publish `wiki/meta/<YYYY-MM-DD>-weekly-meta.md`, and append to `wiki/log.md`.

### D. Lint (Health Check)
Run `python3 scripts/lint_wiki.py` after any wiki edit to verify:
- Every compiled page under `wiki/{classes,bosses,mechanics,meta}/` is indexed in `wiki/index.md`.
- Zero broken relative links (`.md`, `.json`, `.siml`) across the entire wiki.
- Zero orphan compiled pages (every page is reachable from `index.md` and cross-linked).
- Zero leaked local absolute paths or forbidden private-tool terms.
- All APL files pass `scripts/sync_apls.py --test`.
