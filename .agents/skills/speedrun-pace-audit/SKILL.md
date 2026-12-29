---
name: speedrun-pace-audit
description: >-
  Use this skill when comparing our raid clear speed, trash routing, composition, raid buffs,
  or progression boss strategy against the Top-10 speedrun leaderboard on forever.warcraftlogs.com.
---

# Speedrun Pace & Raid-Lead Strategy Audit Skill

Our guild's long-term goal is **Top-10 Zone Speed**. Every raid review must include a surgical pace & route audit against the Zone `#1–#3` clears and the `#10` cutoff clear.

## 5-Step Speedrun Audit Procedure

1. **Clock Decomposition (`Boss 1 Pull → Final Boss Kill` + Pre-Boss-1 Staging):**
   - Pull `/zone/rankings/table/<zoneId>/speed/30001/...` (`Top 10`) and `/reports/fights-and-participants/<code/>0` for our run and `#1–#3`.
   - Split everyboss-to-boss segment (`Segment k: Boss_{k-1} End → Boss_k End`) into:
     - **Boss Combat Time** (`f.boss != 0`)
     - **Trash Combat Time** (`f.boss == 0` inside the gap)
     - **Out-of-Combat Idle / Loot / Rez / Staging Time** (`gap_wall_time - trash_combat_time`)
   - Rank the **top 8 single largest out-of-combat idle pauses** to the tenth of a second (`>45s` post-boss loot freezes, `>20s` pack-to-pack pauses, post-death recovery).

2. **Trash HP Diff by Enemy Type (Skipped Packs vs. Over-Pulls):**
   - Compare `ALL_TRASH` (`boss=0`) enemy damage-taken totals by mob name (`Ours` vs `#1` vs `#2`).
   - Divide excess damage by single-mob HP (`~total / count`) to name the **exact optional packs `#1/#2` skipped** AND inspect any single trash pull `>90s` for enemy heals (`Healing Wave`, `Renew`, `Prayer of Healing`, `Tranquility`), un-purged enemy `Bloodlust`, or 0-AoE mega-pulls.

3. **Composition & Tank/Healer Flex Audit:**
   - Compare tank count (`1T` vs `2T`) and combined tank `DTPS` per boss. If two tanks split `<650` combined DTPS, quantify the exact combat minutes saved by moving Tank #2 to a **7th DPS** on farm bosses and flexing **3rd Healer** only on high-DTPS final bosses (e.g., `Umbrinoth`).

4. **Free Raid-DPS & Mitigation Matrix:**
   - Check [`./references/speedrun_checklist.md`](./references/speedrun_checklist.md) across all bosses: `Sunder Armor`, `Faerie Fire` (`-505` Armor), `Curse of Recklessness` (`-640` Armor in 0-Mage/0-SPriest physical comps) vs `Curse of the Elements`, `Battle Shout`, `Trueshot Aura`, `Paladin Auras` (`Ret` + `Devotion`/`Frost`/`Fire`/`Shadow` Res), melee 5-man party integrity (`Enh Shaman` never moved to healer group!), `Grounding Totem` / `Poison Cleansing Totem`, and `20s` staggered `Blackhand's Breadth [1318944]`.

5. **Next-Reset Progression Call Sheet (If Any Boss Was Unkilled):**
   - Pull `#1` and `#2` speed clears' kills of the unkilled boss: extract exact Boss + Add HP pools, tank/healer count, Resistance Aura & Protection/Slaying potions, periodic cast intervals (`Marks`, raid-wide AoEs), and timestamped add/portal waves so the Raid Lead walks into next reset with a one-shot script.
