---
title: Onyxia's Lair — Boss Guide, Rotation Impact & Alliance Raid Brain
zone: Onyxia's Lair (Wyrmbog, Dustwallow Marsh)
size: 40-Man (1 Boss, 3 Phases)
last_updated: 2026-12-31
sources:
  - https://www.method.gg/wow-forever/raids/onyxias-lair/onyxia
  - wiki/mechanics/forever-global-mechanics.md
  - wiki/mechanics/consumables-and-enchants.md
---

# Onyxia's Lair (40-Man) — Boss Mechanics, Rotation Impact & Alliance Raid Brain

> **Wiki Pillar:** Boss Brain (`Onyxia's Lair`, Classic+ Forever — Alliance `<Muppets>`) · **Last Updated:** `2026-12-31`  
> **Primary Source:** [Method.gg Onyxia WoW Forever Boss Guide](https://www.method.gg/wow-forever/raids/onyxias-lair/onyxia) (`wiki/raw/method/onyxias-lair.md`)  
> **Related Wiki Pages:** [Wiki Index](../index.md) · [Hyjal Summit (20-Man)](./hyjal-summit.md) · [The Barrow Deeps (10-Man)](./barrow-deeps.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md)

---

## 1. Quick Reference, Creature Slaying, Consumables & Fire Resist Summary

| Encounter Property | Verified Classic+ Forever Detail |
| :--- | :--- |
| **Location & Size** | Wyrmbog, Dustwallow Marsh — **40-Player Single-Boss Raid** (Underground Cavern) |
| **Creature Type** | **Dragonkin** (`Onyxia` + `Onyxian Whelps`) |
| **Target Fight Length & Profile** | **`5–8 Minutes`** · Difficulty **`2/5`** · Multi-Phase (`100% → 65%` Ground · `65% → 40%` Air + Whelps · `40% → 0%` Ground + Fear + Lava) |
| **Recommended 40-Man Setup** | **`2–4 Tanks` · `6–8 Healers` · `30 DPS`** |
| **Core Wipe Triggers** | `Knock Away [sp=19633]` threat drop without #2 OT · `Tail Sweep [sp=15847]` punts into Whelp eggs · Airborne `Breath [sp=1297517]` · P2 `Fireball [sp=18392]` wiping MT threat before `40%` · P3 `Bellowing Roar [sp=18431]` MT fear |

### A. Classic+ Forever Zone, Flask & Trinket Traps (Critical Pre-Pull Swaps!)

> [!WARNING]
> **Natural Flask Zone Boundary (`consumables-and-enchants.md`):** Onyxia's Lair is **OUTSIDE** Mount Hyjal, Hyjal Summit, and The Barrow Deeps! Drinking `Flask of Natural Aggression [item=274274]`, `Flask of Natural Accuracy [item=274273]`, `Flask of Natural Precision [item=274275]`, or `Flask of Natural Swiftness [item=274276]` inside Onyxia's Lair grants **ONLY `+30` Stamina and ZERO `+2%` Crit / Hit / Expertise / Haste!**

- **Zone-Agnostic Flasks for Onyxia's Lair:**
  - **Casters, SP Hybrids & Threat Prot Paladins:** **`Flask of Supreme Power [item=13512]`** (`Supreme Power [sp=17628]`, `+150` Spell Damage).
  - **Healers & Mana-Starved Ranged (P2 Burn):** **`Flask of Distilled Wisdom [item=13511]`** (`Distilled Wisdom [sp=17627]`, `+2,000` Max Mana).
  - **Main & Whelp Tanks:** **`Flask of the Titans [item=13510]`** (`[sp=17626]`, `+1,200` Max HP) or **`Flask of Chromatic Resistance [item=13513]`** (`[sp=17629]`, `+25` All Resistances).
- **Dragonkin Slaying & Non-Forest Biome Trinket Swaps:**
  - **Mandatory Dragonkin Caster / Prot Paladin BiS:** **`Draconic Infused Emblem [item=22268]`** (`+15` Fire Resistance + `8%` spell-hit proc **doubled to `+70` Spell Power for `10s` vs. Dragonkin!**).
  - **Dragonkin Ranged Weapon Upgrade:** **`Dragonslayer's Javelin [item=228165]`** (drops from Onyxia; `+27` AP vs. Dragonkin).
  - **Cavern Biome Swap Warning:** Onyxia's Lair is **NOT** a Forest/Grassland zone, so Alliance **`Cleansed Vilebranch Icon [item=270276]`** (`+8` SP base) and **`Cleansed Vilebranch Medallion [item=270275]`** (`+14` AP + `7` Hit base) lose their Hyjal outdoor bonus here. Swap onto **`Draconic Infused Emblem [item=22268]`**, **`Weakness Analyzer [item=272438]`** (`[sp=1291101]`), **`Eye of the Beast [item=13968]`** (`[sp=1287840]`), **`Blackhand's Breadth [item=13965]`** (`[sp=1318944]` — stagger `20s` apart!), **`Heart of Wyrmthalak [item=22321]`** (`+13` Fire Res), or **`Chained Essence of Eranikus [item=10455]`** for P2 Whelp AoE bursts.
  - **Tank Fire Res & Mitigation:** **`Onyxia Blood Talisman [item=18406]`** (`+25` Fire Res, `+8` Def, `+1%` Parry) + **`Greater Stoneshield Potion [item=13455]`** (`[sp=17540]`) + **`Elixir of the Phalanx [item=250329]`** (`[sp=1250920]`, `+400` HP / `+500` Armor) + **`Rumsey Rum Black Label [item=21151]`** (`[sp=25804]`, `+15` Sta).
- **Fire Resistance & Pre-Pot Protocol:**
  - **Pre-Pot `Greater Fire Protection Potion` `>2 min` before pull** so Category `4` (`2m` combat potion cooldown) resets before combat for `Major Spellblasting Potion [item=250937]` (`[sp=1251932]`), `Major Frenzy Potion [item=250943]` (`[sp=1251940]`), `Mighty Rage Potion [item=13442]` (`[sp=17528]`), or `Major Mana Potion [item=13444]` (`[sp=17531]`).
  - **Raid-Wide `+60` Fire Res Coordination:** Both Paladin **`Fire Resistance Aura [sp=19900]`** and Dwarf Shaman **`Fire Resistance Totem [sp=10538]`** (aura `[sp=10535]`) are **`30 yd` raid-wide `+60` Fire Resistance** and do not stack. Assign **one Paladin** to hold `Fire Resistance Aura [sp=19900]` so every Dwarf Shaman keeps their Water totem slot free for `Mana Spring Totem [sp=10497]` / `Mana Tide Totem [sp=1325256]` (or have a Dwarf Shaman cover `Fire Resistance Totem [sp=10538]` if Paladins need party-only `Devotion Aura [sp=10293]`, `Concentration Aura [sp=19746]`, and `Retribution Aura [sp=10301]` — just never drop it inside a `12.5s` `Mana Tide` window!).

### B. Alliance `<Muppets>` Forever Raid Buff, Debuff & Threat Architecture

- **ZERO `Greater Blessing of Salvation` on Classic+ Forever:** `Salvation` is removed server-wide, making **threat throttles (`Knock Away`, P2 `Fireball` wipes, P3 `40%` landing)** and Alliance threat-drop kits (**Night Elf `Shadowmeld [sp=20580]`**, `Feign Death`, `Vanish`, `Ice Block`, `Divine Shield`) mandatory rather than optional.
- **Alliance Dual-Support Advantage (`Paladins + Dwarf Shamans` + All-Race `Fear Ward`):**
  - On Classic+ Forever, **Alliance fields BOTH Paladins (Human/Dwarf) AND Shamans (Dwarf)**, AND **`Fear Ward [sp=6346]` is baseline for ALL Priest races** (Human, Dwarf, Night Elf, Gnome — Discipline, Holy, AND Shadow!).
  - Combine a continuous **Priest `Fear Ward [sp=6346]` rotation on the Main Tank** with **Dwarf Shaman `Tremor Totem [sp=8143]`** across Tank, Healer, Melee, and Caster groups in Phase 3. Because **`Strength of Earth Totem [sp=10441]` / `[sp=25362]`** is `30 yd` raid-wide on Forever, **1 Dwarf Shaman** maintains raid Strength while **all other Dwarf Shamans** drop **`Tremor Totem [sp=8143]`** in Phase 3 with zero raid Strength loss!
- **Armor Shred (`-2,755` Max):** Maintain `Sunder Armor [sp=11597]` or `5-CP` `Expose Armor [sp=11198]` (`-2,250`, Major) + **`Faerie Fire [sp=9907]`** (`-505`, Minor). **`Curse of Recklessness [sp=11717]` (`-505`) does NOT stack with `Faerie Fire [sp=9907]`** — keep Warlocks on **`Curse of the Elements [sp=1311680]`** (`-75` ALL magic resists + `+10%` ALL magic damage taken, covering Fire, Frost, Arcane, Nature, Holy, and Shadow!).
- **Raid-Wide Crit (`RaidCrit` Slot):** **`Moonkin Aura [sp=24907]`** and **`Leader of the Pack [sp=24932]`** both grant the **exact same `45 yd` raid-wide `+3%` Melee, Ranged, AND Spell Crit** in the exclusive `RaidCrit` slot.
- **Shared `Blackhand's Breadth [sp=1318944]` Stagger:** Because `[sp=1318944]` occupies a single shared enemy debuff slot (`20s`), stagger physical activations `20s` apart rather than macroing all users on the pull.
- **Alliance Racial Impact Ledger (Forever Patch 1.60.1):**
  - **Dwarf (incl. Dwarf Shamans):** `Stoneform [sp=20594]` (`-10%` Physical damage taken `8s`, `3m` CD — prime tank EHP button during P1/P3 positioning & post-fear recovery), `Artisan's Precision [sp=1259719]` (`+1%` All Hit).
  - **Night Elf:** `Shadowmeld [sp=20580]` (`2m` CD in-combat threat drop — huge on P1 `Knock Away` & P3 landing!), `Elune's Light [sp=1259799]` (`+10%` All Crit `15s`, `3m` CD — hold for P3 burn), `Quickness [sp=20582]` (`+1%` Dodge + `+2%` move speed for dodging `Breath [sp=1297517]` and lava cracks).
  - **Gnome:** `Expansive Mind [sp=20591]` (`+5%` Max Mana / `105` Max Rage / `105` Max Energy for `5–8m` sustain), `Eureka!` (Rogue `[sp=1259812]` / Warrior `[sp=1259813]` / Mage `[sp=1259817]` / Warlock `[sp=1259821]` / Priest `[sp=1259823]`, `-10%` cost & `+10%` direct dmg/healing `8s`, `2m` CD), `Escape Artist [sp=20589]`.
  - **Human:** `Ruthless [sp=20597]` (`+1%` All Crit), `The Human Spirit [sp=20598]` (`+10%` Spirit for `5–8m` healer mana), `Will to Survive [sp=1259718]`.
  - **High Order Skyborne:** `Wind Blessed [sp=1259710]` (`+2%` All Haste), `Read Leyline [sp=1259705]` (`+50%` HP/Mana regen `15s`, `2m` CD — massive P2/P3 mana bridge; never overlap `Innervate [sp=29166]`), `Walk on Air [sp=1259416]` (`10s` glide).

---

## 2. Master Boss Abilities, Debuffs & Rotation-Impact Matrix

Every Onyxia mechanic below is mapped directly to how it alters **targeting, threat, cast cancelling, movement, defensives, and cooldown windows**:

| Phase | Ability | Verified ID | Mechanic & Effect | Direct Rotation & Playstyle Impact |
| :---: | :--- | :---: | :--- | :--- |
| **P1, P3** | **Flame Breath** | `[sp=18435]` | Heavy frontal Fire cone in front of Onyxia. | **MT only in front arc.** Healers buffer tank spikes (especially during pull & P3 drag); all DPS/Healers stay strictly on flanks. |
| **P1, P3** | **Cleave** | `[sp=19983]` *(alt `[sp=68868]`)* | Frontal melee cleave chaining to nearby players in front of her. | **Melee flank lock:** Stand strictly between front and back feet — even one melee creeping too far forward chains Cleave across the stack and triggers boss Parry Haste. |
| **P1, P3** | **Tail Sweep** | `[sp=15847]` *(alt `[sp=68867]`)* | Heavy rear-arc damage + massive knockback. | **ZERO players behind tail:** Getting knocked into side Whelp alcoves hatches extra eggs and causes an immediate wipe. |
| **P1, P3** | **Wing Buffet** | `[sp=18500]` | Heavy frontal damage + knockback on targets in front of Onyxia. | **MT pins back against the northern wall** so knockbacks cause zero boss drift or melee/caster uptime loss. |
| **P1, P3** | **Knock Away** | `[sp=19633]` | Knocks active tank back and **reduces target Threat by `25%`**. | **#1 P1 Threat Throttle:** An **Off-Tank MUST hold #2 threat** so Onyxia snaps to OT instead of spinning `Flame Breath` / `Cleave` into the raid. DPS throttle bursts right after every `Knock Away` (no `Salvation`!). |
| **P2** | **Onyxian Whelps** | — | Waves hatch from left & right egg alcoves throughout P2. | **Target-swap gate:** Split `1–2` tanks per side; healers **avoid over-pre-healing tanks at liftoff** so healing aggro doesn't rip Whelps. **ALL DPS AoE Wave 1** after tank snap; **Tanks + Melee handle later waves** while Ranged tunnel Onyxia! |
| **P2** | **Fireball** | `[sp=18392]` | Airborne Fireball hitting **#1 on Onyxia's threat table** + splash (`8–10 yd`) and **wiping `100%` of that target's threat**. | **#1 P2→P3 Threat Chess:** Spread `8–10 yd`, keep Onyxia on **`/focus`** so the target steps clear, and **NEVER let the P3 Main Tank sit #1 on threat right before `40%`** or `Fireball` wipes MT threat right before landing! |
| **P2** | **Breath** *(Deep Breath)* | `[sp=1297517]` *(classic `[sp=17086]`)* | Airborne breath cast across a cavern lane; lethal Fire damage + lingering floor fire. | **Hard Cast-Cancel Override:** Immediately stop greedy casts on warning, locate Onyxia, run **far** perpendicular to her path, and **never cross ground fire** until completely gone. |
| **P3** | **Bellowing Roar** | `[sp=18431]` *(alt `[sp=445498]`)* | Arena-wide Fear causing full loss of character control. | **Defines P3 Rotations:** Mandatory MT **`Fear Ward [sp=6346]`** rotation (all Priests incl. Shadow) + **`Berserker Rage [sp=18499]`** + **`Tremor Totem [sp=8143]`** across groups + Holy Paladin **`Divine Shield [sp=642]`** through fear. Snap off cracks & back to flanks instantly on break! |
| **P3** | **Lava Eruptions** | — | Periodic heavy Fire eruptions from glowing cracks in the cavern floor. | **Continuous Micro-Movement:** Never plant on floor cracks while turreting casts or healing; healers prepare for steady raid-wide splash damage throughout P3. |

---

## 3. Phase-by-Phase Execution, Positioning & Cooldown Timeline

```mermaid
flowchart LR
    PRE["Pre-Pull Prep<br/>GFPP >2m before pull<br/>Assign MT, #2 OT, Side Whelp Tanks<br/>Lock Fear Ward & Tremor Groups"] --> P1["Phase 1: Ground (100% → 65%)<br/>MT North Wall (Back to Wall)<br/>Melee Mid-Flank · Ranged Left Flank<br/>OT #2 Threat for Knock Away (-25%)"]
    P1 -->|"65% Liftoff<br/>Hold 3m/5m CDs near 65%"| P2["Phase 2: Air + Whelps (65% → 40%)<br/>ALL DPS AoE Wave 1 (after Tank snap)<br/>Later Waves: Melee/Tanks · Ranged Burn Boss<br/>Spread 8-10yd · Dodge Breath · MT NOT #1 Threat!"]
    P2 -->|"40% Touchdown<br/>HARD STOP DPS!"| P3["Phase 3: Ground + Fear (40% → 0%)<br/>MT Re-Pins North · High-Threat DPS Run to MT<br/>Fear Ward + Berserker Rage + Tremor + Divine Shield<br/>Stay Off Lava Cracks · Align All CDs & <20% Execute!"]
```

### Pre-Pull Raid Lead Checklist (Method.gg)
1. **Assign Tanks:** 1 Main Tank (northern wall) + 1 dedicated **#2 Threat Off-Tank** for `Knock Away [sp=19633]` + **`1–2` Whelp Tanks per side** (left and right alcoves).
2. **Split Whelp Groups:** Divide the raid cleanly into Left and Right Whelp groups for Phase 2 Wave 1.
3. **Lock Flank Geometry:** Ranged DPS & Healers stage on Onyxia's **left side**; Melee stack strictly in the **mid-flank sweet spot** between her front and back legs.
4. **Lock P3 Fear Mitigation:** Assign an explicit **`Fear Ward [sp=6346]`** rotation on the Main Tank using **all Priests (Discipline, Holy, AND Shadow)** and assign **Dwarf Shamans** (Restoration, Elemental, Enhancement) to cover **`Tremor Totem [sp=8143]`** in Tank, Healer, and DPS groups.
5. **Drill `Breath [sp=1297517]` & `40%` Landing:** Confirm every raider knows to cancel casts and clear far out of `Breath` lanes, and enforce a **full DPS stop at `40%` landing** until MT threat is locked.

### Phase 1: Ground (`100% → 65%`)
- **Opening Stabilization (High Tank Danger):** The MT pulls Onyxia straight to the **northern point of the room** with their **back pinned against the wall** (neutralizing `Wing Buffet [sp=18500]` knockbacks). **DPS wait for clean tank snap** before opening—healing is intense while the tank and raid move into position.
- **Strict Flank Discipline:** Ranged and Healers plant to Onyxia's left side; Melee hug the space between her front and back feet to dodge `Flame Breath [sp=18435]`, `Cleave [sp=19983]`, `Wing Buffet [sp=18500]`, and `Tail Sweep [sp=15847]`.
- **`Knock Away [sp=19633]` Relay:** Every periodic `Knock Away` strips **`25%` threat** from the active tank. Keep your **Off-Tank locked at #2 threat** so Onyxia never pivots toward the raid.
- **Cooldown Timing (`65%` Cutoff):** Pop `2m` cooldowns early on pull if kill length allows a P3 refresh, but **DO NOT pop `3m`/`5m` offensive CDs (`Death Wish`, `Recklessness`, `Elune's Light`, `Blackhand's Breadth`) around `72%–65%`**—Onyxia lifts off at `65%`, stranding melee buffs during Phase 2!

### Phase 2: Air + Whelps + Deep Breath (`65% → 40%`)
- **Wave 1 vs. Subsequent Whelp Waves:**
  - At `65%`, `1–2` tanks per side pick up hatching Whelps on the left and right edges. **Healers hold heavy pre-heals on Whelp tanks** at liftoff to avoid healing-aggro rips!
  - **Wave 1:** Once side tanks establish aggro, **ALL DPS (melee + ranged) burst down Wave 1** cleanly with AoE.
  - **Subsequent Waves:** **Tanks + Melee DPS clear incoming Whelps** while **Ranged DPS stay 100% committed to burning Onyxia from `65% → 40%`** as rapidly as possible (shorter P2 = fewer `Breath [sp=1297517]` wipe checks!).
- **`Fireball [sp=18392]` Spread & Threat-Wipe Chess:**
  - Maintain **`8–10 yd` spacing** across the entire cavern to prevent splash hits, and keep Onyxia on **`/focus`** so whichever player she targets steps clear immediately.
  - Because `Fireball [sp=18392]` always hits **#1 on threat and wipes `100%` of their threat**, **tanks should build strong threat on Onyxia after Whelps die, but MUST NOT sit #1 right before `40%`!** Let a ranged DPS take the final pre-landing `Fireball` wipe so the Main Tank cleanly inherits #1 threat as Onyxia descends.
- **`Breath [sp=1297517]` (Deep Breath) Survival Rule:**
  - The instant Onyxia emotes / begins casting `Breath [sp=1297517]`, **cancel every cast**, locate her facing, and move **further out of the lane than feels necessary**. Do **not** run back over residual floor flames until the fire visual completely clears.

### Phase 3: Ground + Bellowing Roar + Lava (`40% → 0%`)
- **Transition Threat Lock (Zero-Wipe Rule):**
  - At `40%`, Onyxia lands and resumes every Phase 1 ability (`Flame Breath`, `Cleave`, `Tail Sweep`, `Wing Buffet`, `Knock Away`) **plus `Bellowing Roar [sp=18431]` and Lava Eruptions**.
  - **NO DPS touches Onyxia at landing** until the Main Tank secures top threat and drags her back to the northern wall.
  - **Emergency Sacrifice Rule (Method.gg):** If `1–3` DPS sit above the MT on threat during touchdown, **those players MUST run straight to the Main Tank's northern-wall position**—letting 1–3 DPS die cleanly instead of turning `Flame Breath` or `Cleave` across the 40-man raid!
- **Fear Neutralization & Lava Positioning:**
  - Keep the Priest **`Fear Ward [sp=6346]`** rotation locked on MT, Warriors cycling **`Berserker Rage [sp=18499]`**, Dwarf Shamans pulsing **`Tremor Totem [sp=8143]`**, and Holy Paladins using **`Divine Shield [sp=642]`** during roars to prevent tank healing gaps.
  - If feared, **reposition immediately** off glowing **floor cracks** (Lava Eruptions) and back to the flank sweet spots before resuming full DPS.
- **Final Burn & `<20%` Execute Cooldown Stack:**
  - Once MT holds northern wall cleanly through the first `Bellowing Roar` (`~35%` HP), unload all saved cooldowns (`Elune's Light [sp=1259799]`, `Eureka!`, staggered `Blackhand's Breadth [sp=1318944]`, `Death Wish [sp=12328]` + `Recklessness [sp=1719]` for Fear immunity + burst, `Mighty Rage` / `Major Frenzy` / `Major Spellblasting` potions) to finish the fight cleanly.

---

## 4. Role-by-Role Playstyle, Rotation Impact & Alliance Utility Guide

### A. Tanks (Main Tank, #2 Threat OT & Side Whelp Tanks)
- **Positioning & Debuff Uptime:** Pin back tightly to the northern wall in P1 & P3 so `Wing Buffet [sp=18500]` causes zero displacement. Maintain `Sunder Armor [sp=11597]`, `Demoralizing Shout [sp=11556]` / `Demoralizing Roar [sp=9898]`, and `Thunder Clap [sp=11581]` (`-20%` boss attack speed).
- **`Knock Away [sp=19633]` 2-Tank Relay:** Dedicated OT stays immediately behind MT on threat (`#2`) so every `-25%` threat drop transitions smoothly without boss turning.
- **P2 Whelp Snap → Boss Threat Setup:** Split `1–2` tanks per side to scoop Whelps cleanly; once Whelps are dead, build #2/#3 threat on Onyxia **without passing #1 right before `40%`** so `Fireball [sp=18392]` never wipes your landing threat!
- **Alliance Tank Toolkit & Fear Immunity:**
  - **[Protection Warrior](../classes/warrior-protection.md):** Pre-cycle **`Berserker Rage [sp=18499]`** (`30s` CD) to stay completely immune/break `Bellowing Roar [sp=18431]` whenever `Fear Ward [sp=6346]` is down. Layer **`Shield Wall [sp=871]`** (`4m` CD talented) and **`Last Stand [sp=12975]`** (`3m` CD) during P3 touchdown stabilization; remember `Shield Wall [sp=871]` + `Recklessness [sp=1719]` can be stacked at `<20%` for Fear immunity + massive `Execute` threat!
  - **[Protection Paladin](../classes/paladin-protection.md):** Premier **P2 Side Whelp Tank** (`Consecration`, `Holy Shield`, `Retribution Aura [sp=10301]`, `Draconic Infused Emblem [item=22268]`, `Chained Essence of Eranikus [item=10455]`, `Dragonbreath Chili [item=12217]`). In P3 emergencies, use Bubble-Taunt (`Divine Shield [sp=1020]` + `Judgement of Fury` + `Swift Judgement`) or instant `/cancelaura` fear clears (`Forbearance` aware).
  - **[Guardian Druid](../classes/druid-guardian.md):** High raw HP buffer against `Flame Breath [sp=18435]` and fast `Swipe` pickup on Whelps; relies strictly on Priest **`Fear Ward [sp=6346]`** + Tank-group **`Tremor Totem [sp=8143]`** in P3 (no native Bear fear break).
  - **Dwarf Tank Racial:** Pop **`Stoneform [sp=20594]`** (`-10%` physical damage taken for `8s`, `3m` CD) during P1/P3 drag-to-wall spikes or post-fear stabilization.

### B. Melee DPS ([Warriors](../classes/warrior-fury.md), [Rogues](../classes/rogue-subtlety.md), [Retribution Paladins](../classes/paladin-retribution.md), [Feral Druids](../classes/druid-feral.md), [Enhancement Shamans](../classes/shaman-enhancement.md))
- **Sweet-Spot Discipline (P1 & P3):** Stay locked strictly between Onyxia's front and back legs — never creep forward into `Cleave [sp=19983]` / Parry Haste and never drift aft into `Tail Sweep [sp=15847]` (egg-cave wipe!).
- **P1/P3 Threat Safety (Zero `Salvation`):** Watch threat tightly after every `Knock Away [sp=19633]` and **full-stop DPS at `40%` touchdown** until MT pins Onyxia north. Use **Night Elf `Shadowmeld [sp=20580]`** (`2m` CD), Rogue `Vanish`, or Paladin `Divine Shield [sp=642]` to clear surprise aggro spikes.
- **P2 Whelp AoE Windows vs. Boss Downtime:**
  - While Onyxia is airborne, **melee own Whelp suppression** (ranged focus Onyxia after Wave 1). Wait `2–3s` for side tanks to snap Whelps, then dump `Whirlwind`, `Cleave`, `Consecration`, `Magma Totem` + `Fire Nova`, `Blade Flurry`, `Goblin Sapper Charge [item=10646]` / `SAF-T Clever Dynamite [item=260814]`, and `Chained Essence of Eranikus [item=10455]` (note `Dragonbreath Chili [item=12217]` stacks with `Well Fed` for free frontal Fire cones across Whelps!).
  - Between Whelp waves, spread `8–10 yd`, keep Onyxia on `/focus` for `Fireball [sp=18392]`, pool resources/cooldowns, and sprint clear of `Breath [sp=1297517]`.
- **P3 Fear Counters & Burst Sync:**
  - **Arms/Fury Warriors:** Cycle **`Berserker Rage [sp=18499]`** on every `Bellowing Roar`, and sync **`Death Wish [sp=12328]`** (`30s` Fear immunity + damage burst) and **`Recklessness [sp=1719]`** (`15s` Fear immunity + `<20%` Execute burst) once MT pins Onyxia north.
  - **Dwarf Enhancement Shamans:** Drop **`Tremor Totem [sp=8143]`** in melee groups during P3 (while another Shaman covers raid-wide `Strength of Earth Totem`), keep `Windfury Totem [sp=10614]` (`30 yd` raid-wide!) active, and use `Totemic Call [sp=437009]` to relocate totems cleanly off lava cracks.
  - **All Melee:** Never stand on floor cracks during P3 Lava Eruptions; hold `Elune's Light [sp=1259799]`, `Eureka!`, and staggered `Blackhand's Breadth [sp=1318944]` for the stabilized P3 execute burn.

### C. Ranged DPS ([Mages](../classes/mage-arcane.md), [Warlocks](../classes/warlock-affliction.md), [Hunters](../classes/hunter-marksmanship.md), [Shadow Priests](../classes/priest-shadow.md), [Balance Druids](../classes/druid-balance.md), [Elemental Shamans](../classes/shaman-elemental.md))
- **P1 Setup & Debuff Ownership:** Plant on Onyxia's left flank (zero `Tail Sweep` risk). Hold openers for tank threat and respect `Knock Away [sp=19633]` drops.
  - **Warlocks:** Maintain `100%` **`Curse of the Elements [sp=1311680]`** (`+10%` ALL magic damage including Shadow — never waste a curse on `Curse of Recklessness [sp=11717]` when `Faerie Fire [sp=9907]` is active!).
  - **Balance Druids:** Maintain `100%` **`Faerie Fire [sp=9907]`** (`-505` armor) + raid-wide **`Moonkin Aura [sp=24907]`** (`+3%` ALL Crit).
  - **Hunters:** Keep **`Trueshot Aura [sp=20906]`** and **`Hunter's Mark [sp=14325]`** active; remember Forever stationary shots cause `0.00s` `Auto Shot` clipping, so plant firmly between `Fireball` and `Breath` moves.
- **P2 Air Phase = Ranged Carry Window:**
  - Help AoE **Whelp Wave 1** ONLY after side tanks establish threat (`Blizzard`, `Arcane Explosion`, `Hellfire`, `Volley` + `Explosive Trap`, `Hurricane [sp=17402]`, `Chain Lightning` + `Fire Nova`).
  - After Wave 1, **hard-tunnel Onyxia from `65% → 40%`** so the raid faces minimal `Breath [sp=1297517]` casts! Equip **`Draconic Infused Emblem [item=22268]`** (`+70` SP proc vs. Dragonkin + `+15` Fire Res) for huge P2 boss uptime.
  - Stay `8–10 yd` spread, keep Onyxia on **`/focus`** to step out if targeted by `Fireball [sp=18392]`, and **cancel casts immediately** on `Breath [sp=1297517]` (`Blink`, `Minor Speed`, Night Elf `Quickness [sp=20582]`).
- **P2→P3 Threat Control & Class Support (Method.gg Mandatory):**
  - Shed threat before `40%` (`Feign Death`, **Night Elf `Shadowmeld [sp=20580]`**, `Ice Block`); if you still hold top threat at touchdown, **run straight to the MT at the north wall** so Onyxia doesn't turn onto the raid.
  - **[Shadow Priests](../classes/priest-shadow.md):** Join the Main Tank **`Fear Ward [sp=6346]`** rotation in Phase 3 (baseline for all Alliance Priest races on Forever!).
  - **Dwarf [Elemental Shamans](../classes/shaman-elemental.md):** Maintain **`Tremor Totem [sp=8143]`** in your caster/healer group throughout Phase 3.
  - **Sustain (`5–8 Min` Fight):** Pop `Major Mana Potion [item=13444]` (`[sp=17531]`), `Dark Rune [item=20520]` / `Demonic Rune [item=12662]`, Mage `Mana Ruby [item=8008]`, and **High Order Skyborne `Read Leyline [sp=1259705]`** (`2m` CD — never overlap `Innervate [sp=29166]`) early (`~2:00` and `~4:30`) for 2–3 cycles. Stay off P3 lava cracks!

### D. Healers ([Holy](../classes/priest-holy.md)/[Discipline Priests](../classes/priest-discipline.md), [Restoration Druids](../classes/druid-restoration.md), [Holy Paladins](../classes/paladin-holy.md), [Restoration Shamans](../classes/shaman-restoration.md))
- **Two Peak Tank-Spike Windows (Method.gg Alert):** Tank damage is deadliest at **Phase 1 pull positioning** and **Phase 3 `40%` landing repositioning**. Pre-shield (`PW:S`), keep HoTs rolling, and stagger large tank heals without pulling opening threat before the MT hits the north wall.
- **P2 Liftoff Aggro Rule & Spread Coverage:**
  - **Avoid over-pre-healing Whelp tanks at `65%` liftoff** so healing aggro doesn't drag newly hatched Whelps into the healer camp!
  - Spread across the arena (`8–10 yd`) to keep every `Fireball [sp=18392]` target in healing range, and recover Fireball splash victims rapidly before `Breath [sp=1297517]` lands.
- **P3 Fear-Proof Healing & Lava Triage:**
  - **Priests (All Races — Holy, Discipline, & Shadow):** Execute the assigned **`Fear Ward [sp=6346]`** rotation on the Main Tank with `100%` reliability — one missed tank fear spins `Flame Breath [sp=18435]` / `Cleave [sp=19983]` across the raid.
  - **[Holy Paladins](../classes/paladin-holy.md):** Pop **`Divine Shield [sp=642]`** through `Bellowing Roar [sp=18431]` to keep uninterrupted tank heals landing while other healers break fear! Cover raid-wide **`Fire Resistance Aura [sp=19900]`** (`+60` Fire Res) or party **`Concentration Aura [sp=19746]`** (`35%` pushback immunity on lava/Fireball hits).
  - **Dwarf [Restoration Shamans](../classes/shaman-restoration.md):** Keep **`Tremor Totem [sp=8143]`** down in Tank and Healer groups throughout P3, triage raid-wide **Lava Eruption** damage with `Chain Heal`, and schedule `Mana Tide Totem [sp=1325256]` early (`<2:00`) for 2 full uses across the `5–8 min` kill.
  - **[Restoration Druids](../classes/druid-restoration.md):** Pre-blanket `Regrowth`, `Rejuvenation`, and `Wild Growth` ahead of every `Bellowing Roar [sp=18431]` so HoTs tick continuously through fear interrupts and Lava Eruptions; keep `100%` **`Faerie Fire [sp=9907]`** if no Balance/Feral is assigned.

---

## 5. Onyxia's Lair Boss Loot Ledger (Classic+ Forever)

Verified directly from [Method.gg Onyxia WoW Forever Boss Loot](https://www.method.gg/wow-forever/raids/onyxias-lair/onyxia) (`26` drops):

| Item | Slot / Type | Notable Classic+ Forever Utility |
| :--- | :--- | :--- |
| **Corrupted Helm of the Harbinger** `[item=279033]` | Head Tier Token | T1 Head token exchange |
| **Corrupted Helm of the Sentinel** `[item=279032]` | Head Tier Token | T1 Head token exchange |
| **Corrupted Helm of the Warden** `[item=279031]` | Head Tier Token | T1 Head token exchange |
| **Eskhandar's Collar** `[item=18205]` | Neck | Humanoid-slayer BiS (`+27` AP vs Humanoids; `2pc` Eskhandar `+30` AP) |
| **Regent's Veil** `[item=278550]` | Back | Custom Forever cloak drop |
| **Sapphiron Drape** `[item=17078]` | Back | Caster cloak |
| **Black Court Bindings** `[item=279047]` | Cloth Wrist | Custom Forever caster bracers |
| **Bracers of Royal Authority** `[item=278549]` | Plate Wrist | Custom Forever plate bracers |
| **Grips of Influence** `[item=278552]` | Leather Hands | Custom Forever leather gloves |
| **Sash of the Broodmother** `[item=278548]` | Cloth Waist | Custom Forever caster belt |
| **Prestor's Stride** `[item=278553]` | Mail Legs | Custom Forever mail leggings |
| **Ring of Binding** `[item=18813]` | Finger | Tank / mitigation ring |
| **Shard of the Scale** `[item=17064]` | Trinket | Healer MP5 regen trinket |
| **Deathbringer** `[item=17068]` | One-Hand Axe | Slow 1H melee weapon (Rogues can wield 1H Axes on Forever!) |
| **Deceit** `[item=228162]` | Main Hand Dagger | Custom Forever main-hand dagger |
| **Key to the Kingdom** `[item=228166]` | Two-Hand Staff | Custom Forever caster staff |
| **Matron's Call** `[item=278551]` | Main Hand Mace | High-healing mace (`184` Heal; summons whelplings on heals — watch stray trash pulls!) |
| **Vis'kag the Bloodletter** `[item=17075]` | One-Hand Sword | Classic physical 1H sword |
| **Ancient Cornerstone Grimoire** `[item=17067]` | Held In Off-hand | Caster off-hand (`21` SP + Skeleton proc) |
| **Dragonslayer's Javelin** `[item=228165]` | Thrown | Dragonkin-slayer ranged stat stick (`+27` AP vs. Dragonkin) |
| **Tome of Frost Ward V** `[item=22890]` | Mage Spellbook | Mage max-rank Frost Ward |
| **Grimoire of Shadow Ward IV** `[item=22891]` | Warlock Spellbook | Warlock max-rank Shadow Ward |
| **Draconic for Dummies** `[item=21106]` | Miscellaneous | Quest / lore book |
| **Head of Onyxia** `[item=18423]` | Quest Item | Alliance Stormwind quest turn-in (`Onyxia Tooth Pendant [item=18404]` / `Onyxia Blood Talisman [item=18406]`) |
| **Mature Black Dragon Sinew** `[item=18705]` | Quest Item | Hunter quiver quest item |
| **Onyxia Hide Backpack** `[item=17966]` | Bag | 18-slot raid bag |
