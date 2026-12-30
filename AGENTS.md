# MuppetAnalysis — Workspace Rules & Speedrun Analysis Standards

This repository hosts **MuppetAnalysis**, our guild's static raid-forensics archive and Top-10 speedrun intelligence hub (`https://wowrevv.github.io/MuppetAnalysis/`).

## Mandatory Public-Repo Rules

1. **Strictly Pure Raid-Log Coaching (Zero Private Tool References):**
   - Every file in this repository (`raids/`, `docs/`, `wiki/`, commit messages, PRs) is **public and shared directly with guildmates**.
   - Never reference any private addon, rotation helper, UI checkbox, or local workspace outside this repo. Frame all findings strictly around Warcraft Logs events, `0.01s` cast timestamps, spell IDs, gear/enchants, and `#1` server benchmarks.
   - Always run `python3 scripts/build_site.py --test` before committing; its self-check asserts zero forbidden terms, zero leaked `file:///` paths, and zero broken relative links.

2. **Two-Stage Warcraft Logs Harvesting (Never Multi-Connect Chrome):**
   - When analyzing a new `forever.warcraftlogs.com` report, **never** spawn multiple concurrent `browser` subagents (which triggers competing Chrome remote-debugging prompts).
   - Follow the `.agents/skills/analyze-raid/SKILL.md` two-stage architecture:
     1. **Stage 1 (`wcl-harvest`):** One `browser` subagent reuses a single `forever.warcraftlogs.com` tab and runs batched `evaluate_script` `fetch()` calls, saving raw outputs to disk. Never bypass or solve Cloudflare/human challenges—leave them visible for the user if one ever appears.
     2. **Stage 2 (`run_workflow` parallel analysts):** Slice raw tables into per-player + pace dossiers in `scratch/`, then launch **1 dedicated `self` analyst per attendee class/spec + 1 Raid Pace & Lead strategist** in parallel.

3. **Verify by Exact Spell ID (`sp=`), Never by Deduplicated Buff Names:**
   - On Classic+ Forever, Warcraft Logs lists `Flask of Supreme Power` as `Supreme Power [sp=17628]` and `Flask of Distilled Wisdom` as `Distilled Wisdom [sp=17627]`, and each stat food uses a distinct `Well Fed` spell ID (`1248406`–`1249927`) alongside `Well Fed XP Boost [sp=1243969]`. Always inspect per-player `[BUFFS]` with exact `sp=` IDs before flagging missing flasks or food.

4. **Depth & Speedrun Standard:**
   - Every full-raid review must evaluate **both all boss fights and all trash combat** (`ALL_TRASH_COMBINED` + slow/lethal pulls), benchmark clear pace against Zone `#1–#3` and `#10` (Top-10 cutoff) speed clears, and deliver **at least 7–10 specific, `0.01s`-backed, non-obvious tips** per raider and for the Raid Lead.

5. **Consult & Maintain the Classic+ Forever LLM Wiki (`wiki/`):**
   - Always read [`wiki/index.md`](wiki/index.md) before analyzing a raid or answering Classic+ Forever class/boss questions.
   - Every Stage 2 per-raider analyst MUST read their spec's compiled brain (`wiki/classes/<class>-<spec>.md`), synced sim APLs (`wiki/apls/<class>/`), global mechanics (`wiki/mechanics/forever-global-mechanics.md`, `wiki/mechanics/consumables-and-enchants.md`), and zone boss guide (`wiki/bosses/<zone>.md`) so zero 2004 Vanilla/TBC myths slip into coaching.
   - Whenever a raid log reveals a new server hotfix, nerf, or boss trick, ingest it back into `wiki/` following `wiki/SCHEMA.md` and run `python3 scripts/lint_wiki.py`. Use `.agents/skills/update-wiki/SKILL.md` for weekly Top-20 meta + `wowsims/forever` APL refreshes.

6. **Rebuild, Verify, Commit & Push to GitHub Pages by Default:**
   - After completing any site, report, asset, or wiki update, always run `python3 scripts/build_site.py --test` (and `python3 scripts/lint_wiki.py` if `wiki/` changed), then commit all updated files and push directly to `origin main` so live GitHub Pages (`https://wowrevv.github.io/MuppetAnalysis/`) stays up to date automatically.
