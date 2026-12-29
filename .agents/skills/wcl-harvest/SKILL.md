---
name: wcl-harvest
description: >-
  Use this skill whenever harvesting combat log data, rankings, cast timelines, gear summaries,
  or death forensics from forever.warcraftlogs.com via the browser subagent.
---

# Warcraft Logs (`forever.warcraftlogs.com`) Bulk Harvester Skill

`forever.warcraftlogs.com` sits behind Cloudflare browser verification, so `curl` and headless scripts return `403`. Always use **one** `browser` subagent attached to the user's real Chrome session, and fetch all internal endpoints asynchronously inside the page via `evaluate_script`.

## Operating Rules

1. **Never bypass or solve human-verification gates:** If a Cloudflare `"Just a moment..."` prompt appears, leave it untouched in the visible browser window for the user to complete.
2. **Reuse an existing `forever.warcraftlogs.com` tab:** Call `list_pages` first and stay on one `forever.warcraftlogs.com` page. Do not call `navigate_page` repeatedly—use `evaluate_script` with `await fetch(...)` so zero additional navigation prompts trigger.
3. **One browser subagent only:** Never launch multiple `browser` subagents in parallel; Chrome queues separate remote-debugging dialogs that time out after 60s.
4. **Read the verified endpoint & server-quirk manual first:** [`./references/wcl_endpoints_and_quirks.md`](./references/wcl_endpoints_and_quirks.md).

## Harvesting Checklist

- Pull `/reports/fights-and-participants/${code}/0?lang=en&` first to map fight IDs, `boss` encounter IDs, `start_time`/`end_time`, friendly `sourceId`s, and `pet` owners.
- Pull `/reports/summary/...` on **both** the first boss kill and final boss kill to catch mid-raid trinket, ring, shield, or weapon swaps!
- Always pull **both** per-boss tables AND `ALL_TRASH_COMBINED` (`fight=-1` or `boss=0` across `firstPull..lastEnd`) because trash combat exceeds boss combat time in 10/20-man clears.
- Include `?translate=true` when fetching non-English `#1` ranking reports so ability names normalize to English.
