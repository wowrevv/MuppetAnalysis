"""Template for run_workflow Stage 2: 1 dedicated analyst per raider + 1 Raid Pace/Lead strategist.

Copy to scratch/run_analysts.py, populate SPECS from the harvested roster, and run via `run_workflow`.
"""
import os

DOSSIERS = "/abs/path/to/scratch/dossiers"
REVIEWS = "/abs/path/to/scratch/reviews"
os.makedirs(REVIEWS, exist_ok=True)

RULES = """
STRICT OPERATING RULES:
1. NEVER mention any private addon, automation helper, UI checkbox, or local workspace path. Write 100% pure Warcraft Logs coaching.
2. Consult the Classic+ Forever LLM Wiki FIRST (`wiki/index.md`, your spec page `wiki/classes/<class>-<spec>.md`, synced APLs under `wiki/apls/<class>/`, `wiki/mechanics/forever-global-mechanics.md`, and `wiki/bosses/<zone>.md`) so every claim reflects live Classic+ Forever mechanics.
3. Read your ENTIRE assigned dossier file and run `python3` scripts via `run_command` to compute exact 0.01s cast/cooldown/clip/parry/downrank math across BOTH all bosses AND all trash pulls.
4. Verify Classic+ Forever custom mechanics directly from decoded talent trees, exact spell IDs (`sp=`), and `#1` parse breakdowns in your dossier.
5. Deliver: (a) Executive Scorecard (all bosses + ALL_TRASH_COMBINED), (b) Legitimate data-backed strengths, and (c) At least 8-10 ultra-specific, non-obvious, numbers-backed tips ("things they will not know").
"""

# Populate one tuple per attendee + ("raid-lead", "Raid Pace, Route & Raid Leader Strategist", "...")
SPECS = [
    # ("player-slug", "Player Name — Spec Class Reviewer", "Specific mathematical angles to audit..."),
]

async def run_one(slug, role, brief):
    prompt = f"You are the dedicated **{role}**.\n{RULES}\nDOSSIER: `{DOSSIERS}/{slug}.txt`\n\nASSIGNMENT:\n{brief}\n\nReturn your full markdown report as your finish result."
    md = await agent(prompt, schema={"type": "string"}, role=role, type_name="self", model="inherit")
    open(f"{REVIEWS}/{slug}.md", "w").write(md)
    return f"{slug}: {len(md)} bytes"

phase("Parallel Class/Spec & Speedrun Analysts")
res = await parallel(SPECS, lambda s: run_one(s[0], s[1], s[2]))
for r in res:
    log(r)
