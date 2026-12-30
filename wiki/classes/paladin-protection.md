# Protection Paladin — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Sim Commit:** `3fd7059` | **Live Meta Snapshot:** `2026-12-30` (Hyjal Summit 20m `n=260` · The Barrow Deeps 10m `n=180`)
> **Synced APLs:** [Protection Default APL](../apls/paladin/protection/default.apl.siml) · [Protection Sim Defaults](../apls/paladin/protection/defaults.siml) · [Retribution Holy Shock Reference APL](../apls/paladin/retribution/holy_shock.apl.siml)
> **Cross-References:** [Retribution Paladin](./paladin-retribution.md) · [Holy Paladin](./paladin-holy.md) · [Protection Warrior](./warrior-protection.md) · [Guardian Druid](./druid-guardian.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit Bosses](../bosses/hyjal-summit.md) · [Barrow Deeps Bosses](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Protection Paladin in Classic+ Forever is a **mana-driven, spell-power-scaling hybrid tank** and the premier **anti-magic and multi-target (up to 4-mob) raid tank**. Forever solves every 2004 Vanilla showstopper — adding a dedicated Taunt (`Judgement of Fury`), an 8-second `100%` max-HP absorb wall (`Templar's Bulwark`), combat mana sustain (`Shield Specialization`, `Sanctified Judgement`, `Holy Conduit`), passive + active all-school damage reduction (`Improved Righteous Fury` + `Iron Creed`), and **spell blocking** (`Shieldsworn`) — while deliberately capping `Consecration` scaling to the first 4 enemies so Prot Paladins remain competitive without trivializing 20-mob AoE.

In the `2026-12-30` live tank DPS meta, Protection Paladin ranks **#2 among tanks in Hyjal Summit 20m** (`679.0` avg Top-20 median / `814.7` avg `#1`, edging Protection Warrior's `677.5` / `793.2` behind Guardian Druid's `776.5` / `909.8`) and **#3 by median / #2 by ceiling in The Barrow Deeps 10m** (`643.8` avg median / `840.6` avg `#1`, beating Protection Warrior's `794.2` ceiling via massive add/reflect output on fights like Elder Tangleclaw and Council of Thorns).

### 1.1 Forever Custom Abilities, Reworked Talents & Verified Engine Math

All coefficients, ICDs, durations, and edge-case behaviors below are cross-verified directly against `wowsims/forever` (commit `3fd7059`) spell data and unit tests:

| Ability / Talent | Exact Spell IDs | Verified Classic+ Forever Behavior (`sim/paladin/` & DBC) |
| --- | --- | --- |
| **Righteous Fury** | `[sp=25780]` | 30 min buff. Increases **all threat by +80%** (`Misc=127`, all schools) AND **Holy attack threat by an additional +90%** (`Misc=2`). |
| **Improved Righteous Fury** | `[sp=20468]` (3/3) | Reduces **all damage taken (Physical & Magical) by `4% / 8% / 12%`** while Righteous Fury is active. |
| **Seal of Fury** (Rank 7) | Buff `[sp=20423]` · Proc `[sp=20418]` · Judge `[sp=20414]` | 30s, `200` mana. Each landed white or Windfury swing deals `29 + 8.2% SP` Holy damage (independent of weapon speed) and, while wearing a shield, grants an **absorb equal to `100%` of the Holy damage dealt**. Unleashing (`Judgement of Fury`) deals `125` base (`~126–137` at 60) `+ 35.2% SP` Holy damage on the **Ranged** attack table (never dodged/parried/blocked) and casts a separate Magic-hit **3 sec Taunt**. **Quirk:** Neither `20418` nor `20414` benefits from creature-type bonus Spell Power (e.g., `+SP vs Undead/Beasts`). |
| **Seal of Righteousness** (Rank 8) | Buff `[sp=20293]` · Proc `[sp=25713]` · Judge `[sp=20286]` | 30s, `200` mana. 1H proc scales with weapon speed (`base/100 * speed * (0.85 - 0.17 * max(0, 2.0 - speed)) + 10% SP + 10% JoC`). `Judgement of Righteousness` deals `170` base (`~187–203`) `+ 42.9% SP` on the Ranged table. **Crucially:** *Does* benefit from creature-type bonus SP and out-damages Seal of Fury on single target (`#1` Wild King ran `83.7%` SoR uptime). |
| **Holy Strike** (Rank 8) | `[sp=10333]` | Instant, **`20` mana**, `10s` base CD (**`6s` with Shieldsworn**). Deals `50%` normalized weapon damage + `(93 + level scaling, ~97–121) + 42.9% SP` as Holy damage on the Melee Special table. The `50%` weapon factor multiplies both the flat Holy base and your own Spell Power, while `Judgement of the Crusader` applies at full `42.9%`. |
| **Shieldsworn** (Prot 31-pt) | Talent `[sp=1328544]` · Buff `[sp=1328551]` · Strike `[sp=456544]` | Cuts `Holy Strike` CD by **`4s`** (`10s → 6s`). `Holy Strike` strikes with your shield, granting **Spell Block for `6s`** (`[sp=1328551]`) — **even if Holy Strike is missed, dodged, or parried**. While active, enemy spells and non-physical melee swings roll your Block chance, consuming `Holy Shield` charges, dealing `Holy Shield` counter-damage, and proccing `Shield Specialization` mana! Landed `Holy Strike` also fires a free `Holy Shield` hit (`[sp=456544]`, **no charge spent**, `6.5% SP`, **CAN spell-crit at 1.5x**, triggers spell procs at level-30 scalar) AND triggers `Shield Specialization`'s `4%` max mana restore **bypassing its 3s block ICD**. **Hidden Cost:** Shieldsworn `Holy Strike` with a shield **cannot proc Windfury Totem** (though it still procs MH `Crusader`). |
| **Iron Creed** (Prot T6) | Talent `[sp=1311034]` · Buff `[sp=1311033]` | Increases `Holy Strike` threat by **`10% / 20% / 30%`**. While Righteous Fury is active, casting `Holy Strike` grants **`-2% / -4% / -6%` all damage taken for `6s`** — **even if Holy Strike is avoided (missed/dodged/parried)**. Combined multiplicatively with Imp RF (`0.88 × 0.94`), yields **`17.28%` permanent all-school DR** at `100%` uptime. |
| **Holy Shield** (Rank 4) | Cast/Block `[sp=1239570]` (Talent `[sp=20925]`) | `240` mana, `10s` CD, `10s` dur, **4 charges**, **`+30%` Block Chance**. Deals `181 + 6.5% SP` Holy damage per blocked hit (`1.2×` threat multiplier). Normal block hits **cannot crit** (unlike Shieldsworn's `[sp=456544]`). |
| **Shield Specialization** | Talent `[sp=20150]` · Mana `[sp=1310925]` | Increases shield Block Value by `15% / 30%` and gives blocks a `50% / 100%` chance to restore **`4%` of max Mana** (**3s ICD** on blocks; zero ICD when triggered by Shieldsworn `Holy Strike`). Generates zero threat. |
| **Consecration** (Rank 5) | Cast `[sp=20924]` · Tick `[sp=1280349]` · Mark `[sp=1280353]` | `565` mana (`339` with `Holy Conduit 2/2`), `8s` CD, `8s` dur, `8 yd` radius, 8 ticks (1/sec, none on cast). Hits ALL targets for `12` Holy/tick (`96` total, `0%` SP); the **first 4 targets** receive mark `[sp=1280353]` (lingers `0.6s` past last tick) and take an additional `27 + 4.2% SP` per tick (`+216 + 33.6% SP` total = `312 + 33.6% SP` per marked target). Every tick rolls spell hit and **can spell-crit (`1.5×`)**. |
| **Consecrated Ground** (Holy T5) | Talent `[sp=1310905]` | Rides the `[sp=1280353]` mark on the first 4 enemies inside your Consecration, increasing **all Holy damage you deal to them by `+5% / +10%`** (flat multiplier after crit). |
| **Templar's Bulwark** | `[sp=1311015]` | `110` mana, `5 min` base CD (**`4 min` with `Sacred Duty 2/2`**). Grants an all-school **absorb equal to `100%` of maximum HP for `8s`**. Applies `Forbearance` (`60s` base; `50s` with `Sacred Duty 2/2`; `40s` with `Sacred Duty` + T1 Prot 5pc). |
| **Swift Judgement** | `[sp=1310994]` | **Free (`0` mana), OFF-GCD**, `60s` CD (`50s` with `Sentinel's Libram [272434]`). Unleashes your active Seal's Judgement **independently of Judgement's cooldown** without consuming the Seal. |
| **Judgement** | `[sp=20271]` | **OFF-GCD**, `10s` base CD (**`8s` with `Improved Judgement 2/2`**, `7.5s` with T1 Ret 5pc). **Does NOT consume your active Seal** on Forever. Auto-attacks (and Windfury strikes) refresh your own Judgement debuffs on the target; `Sacred Arbiter [sp=1311087]` (`+20%` Holy Strike dmg) also refreshes **all** Judgement debuffs on the target via Holy Strike. |
| **Reckoning** | Talent `[sp=20177]` · Stacks `[sp=1326084]` | `8–40%` on Block (**`1.5s` ICD**) and `20–100%` on non-periodic Crit taken to store up to **4 extra MH attacks**, discharged on your next MH swing. **CRITICAL WINDFURY INTERACTION:** A `Windfury Totem [sp=10610]` extra strike **consumes and deletes all stored Reckoning stacks without swinging them**. |
| **Redoubt** | Talent `[sp=20127]` · Buff `[sp=20128]` | `10%` chance on **any** incoming melee attack (even avoided ones) to grant `+6–30%` Block Chance for `10s` or `5` blocks. |
| **Holy Shock** (Rank 4) | Talent `[sp=1311606]` · Cast `[sp=20930]` | `325` mana, `10s` CD (`9s` with T1 Holy 5pc), `20 yd` instant. Deals `334–362 + 42.9% SP` Holy damage (`+10%` under `Consecrated Ground`) or heals an ally. Paired with `Divine Favor [sp=20216]` (`2 min` CD, guaranteed crit) for massive snap threat. |
| **Exorcism / Hammer of Wrath / Holy Wrath** | `[sp=10314]` / `[sp=24239]` / `[sp=10318]` | `Exorcism`: `345` mana, `15s` CD (`10s` with `Purifying Power 2/2`), `42.9% SP` vs Undead/Demon. `Hammer of Wrath`: `425` mana, `6s` CD, `1.0s` cast, **`1.0s` GCD**, `42.9% SP`, Ranged table (`≤20%` HP). `Holy Wrath`: `805` mana, `60s` CD (`40s` with `Purifying Power`), `2.0s` cast, `19% SP` + 2s stun to Undead/Demon within 20 yd. |

### 1.2 Critical Forever Engine Quirks & Hidden Interactions

- **Double-Dipping Weapon Procs on Seals:** Neither `Seal of Fury [sp=20418]` nor `Seal of Righteousness [sp=25713]` carries `Suppress Weapon Procs`. Every weapon `"Chance on hit"` effect (`Shadow Oil`, `Frost Oil`, `Crusader`, `Fiery Weapon`, `Flurry Axe`, `Hand of Edward the Odd`) rolls on **both** the melee auto-attack AND the Seal proc hit!
- **Conviction Crit Bug (Active in Patch 1.60.1):** `Conviction [sp=20117]` (`+2/4/6%` melee/spell crit) currently **fails to apply to ranged-table Paladin spells** — specifically `Hammer of Wrath [sp=24239]`, `Judgement of Righteousness [sp=20286]`, and `Judgement of Fury [sp=20414]`.
- **Windfury Totem vs. Protection Paladin (Double-Edged Sword):** `Windfury Totem [sp=10610]` triggers `Seal of Fury` / `Seal of Righteousness` procs and refreshes Judgement debuffs, **BUT** (1) cannot proc off `Shieldsworn` `Holy Strike` when wearing a shield, and (2) **wipes out all stored `Reckoning [sp=1326084]` stacks without firing them** whenever Windfury triggers!
- **Racials (Horde vs. Alliance):**
  - **Undead (Horde only):** `Touch of the Grave [sp=1260201 / dmg sp=1260198]` (`30%` proc on attacks/spells, `15s` ICD, drains up to `5%` max HP as Shadow damage + self-heal — contributed `1.1%–3.3%` total DPS / `~20–22 DPS` in **3/3 `#1` Hyjal logs**!), `Will of the Forsaken [sp=7744]`, and `Cannibalize [sp=20577]` (now restores `7%` max HP AND `7%` max Mana every 2s for 10s!).
  - **Dwarf (Alliance):** `Artisan's Precision [sp=1259719]` (`+1%` Melee/Spell Hit), `Big Game Hunter [sp=1259721]` (`+5%` damage vs Beasts — huge on The Wild King, Tracker Stillwind, Chillhowl), `Stoneform [sp=20594]` (`-10%` physical DR for 8s + bleed/poison/disease cleanse).
  - **Human (Alliance):** `Ruthless [sp=20597]` (`+1%` Melee/Spell Crit), `Will to Survive [sp=1259718]` (3m stun break), `The Human Spirit [sp=20598]` (`+10%` Spirit — minor synergy with `Reverence` in `23/28/0`).

### 1.3 Master Discrepancy Audit: Wowhead Guide vs. Wowsims Engine vs. Live Top-20 Meta

> [!IMPORTANT]
> Several Wowhead Forever guide values reflect pre-launch/beta tooltips and outdated assumptions, and the Wowsims default preset diverges from live `#1` raiding meta on imbues, seals, and trinkets. Analysts MUST use the **Engine / Live Meta** column when auditing logs:

| Topic | Wowhead Patch 1.60.1 Guide | Wowsims Forever (`3fd7059`) | Live Top-20 & `#1` Meta (`2026-12-30`) | Verdict for Analysts |
| --- | --- | --- | --- | --- |
| **Improved Righteous Fury `[20468]`** | Claims `9%` DR | **`4% / 8% / 12%` DR** (`generatedCurves`) | `3/3` mandatory in `100%` of Top-20 | True value is **`-12%` all damage taken**. |
| **Righteous Fury `[25780]` Threat** | Claims non-Holy threat only `+33%` | **`+80%` all-school threat + `+90%` extra Holy** | Non-Holy procs (`Thorns`, `Chili`, `Shadow Oil`) still generate `1.8×` threat | Non-Holy damage has strong threat; Holy still dominates. |
| **Shield Specialization `[20150]`** | Claims `6%` max mana per 3s | **`4%` max mana** (`[sp=1310925]`, 3s ICD on block; **0s ICD via Shieldsworn HS**) | Core sustain in `0/35/16` & `10/31/10` | True restore is **`4%` max mana**. |
| **Seal of Fury `[20423]`** | Claims `10% SP`, `50%` absorb, `45% SP` JoF, `4s` Taunt | **`8.2% SP`, `100%` absorb, `35.2% SP` JoF, `3s` Taunt** (no mob-type SP!) | Top-1 ST tanks run **Seal of Righteousness** (`83.7%` uptime on `#1` Wild King) and swap to Fury only for taunt/absorb! | Audit Seal choice by fight: Fury for tankiness/taunt/AoE; **Righteousness** for max ST DPS/Undead/Beast SP scaling! |
| **Holy Shield `[1239570]`** | Claims `+20%` block, `221` base, `8% SP` | **`+30%` block, `181` base, `6.5% SP`**, 4 charges | `88%` uptime on ST (`#1` Wild King); charges shred instantly on AoE (`15.8%` uptime on Council) | True Rank 4 value is **`+30%` block**. |
| **Divine Precision `[1310904]`** | Claims "only take 2/3" | **2-point talent (`4% / 8%` Holy Spell Hit)** | Taken `2/2` in `23/28/0` Shockprot | Cap is `2/2` (`+8%` Holy Hit), total `+11%` with `Precision 3/3`. |
| **Talent Meta (`0/35/16` vs `23/28/0` vs `10/31/10`)** | Recommends `0/35/16`, labels `23/28/0` "situational", lists `0/21/30` Retprot & `23/0/28` OT | `defaults.siml` uses `0/35/16`; `protection_test.go` uses `12/32/7` | **Hyjal:** `0/35/16` `45.0%` (`117/260`), **`23/28/0` `31.9%` (`83/260` — wins 7/13 `#1`s!)**, **`10/31/10` `14.2%` (`37/260`)**. Retprot (`0/21/30`) & OT (`23/0/28`) = **`0/440` (`0.0%`)**! | Expect **dual-spec swapping** between `0/35/16` (long/AoE/magic) and `23/28/0` (short ST/Undead/Demon burns) — plus `10/31/10` hybrid. |
| **Weapon Imbue** | Recommends `Frost Oil / Shadow Oil` over `Wizard Oil` | `defaults.siml` uses **`Wizard Oil`** (`+24 SP`) | **3/3 (`100%`) `#1` deep-dives run `Shadow Oil` (`[sp=350026]`)**! | **`Shadow Oil`** is live `#1` meta (double-procs off Seals; `17–24 DPS`). `Wizard Oil` is viable for pure Consecration/Shockprot. |
| **Top Trinkets (`Lion Horn` vs Biome Trinkets)** | Calls `The Lion Horn of Stormwind [14557]` "Defensive BiS"; **omits `Jewel of the Guard Captain` & `Cleansed Vilebranch Icon`** | `balanced_bis.gear.siml` uses `Lion Horn` + `Adaptive Combat Assistant` | **`Lion Horn` = `5/260` (`1.9%`) in Hyjal** (proc rate halved outside Strongholds/Cities!). **`Adaptive Combat Assistant`** = `#1` (`52.3%` Hyjal / `62.8%` Barrow); **`Jewel [270225]` + `Vilebranch [270276]`** = **`100/260` (`38.5%`) in Hyjal** (Forest/Grassland `+16 SP` bonus!). | Flag `Lion Horn` outside Strongholds; verify biome/mob-type trinket swaps (`Rune of the Dawn`, `Draconic Emblem`, `Chained Essence`, `Defender's Grip`). |

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

Protection Paladins run **three live raiding archetypes** across Classic+ Forever Phase 1, anchored by the massive **`0/35/16` Shieldsworn vs. `23/28/0` Shockprot** split (`117` vs `83` in Hyjal; `90` vs `43` in Barrow Deeps), with `10/31/10` serving as a rising third offensive-Shieldsworn hybrid.

### 2.1 Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype | Hyjal Summit 20m (`n=260`) | Hyjal `#1` Wins (of 13) | Barrow Deeps 10m (`n=180`) | Barrow `#1` Wins (of 9) | Wowhead / Sim Status |
| --- | --- | --- | --- | --- | --- | --- |
| **`0/35/16`** | **Standard Shieldsworn + Sacred Arbiter** | **`117/260` (`45.0%`)** | **4 / 13** (Bandalar, Ala'ro, Council, Wild King) | **`90/180` (`50.0%`)** | **1 / 9** (Elder Tangleclaw) | Wowhead Standard & Sim `defaults.siml` |
| **`23/28/0`** *(+ `24/27/0`: 3 in Barrow)* | **Shockprot (Holy Shock + Consecrated Ground)** | **`83/260` (`31.9%`)** | **7 / 13** (Decay, Sylvestris, Priestess, Stillwind, Gharalis, Kathris, Nythus) | **`43/180` (`23.9%`)** *(46/180 = `25.6%` w/ 24/27/0)* | **5 / 9** (Khalith, Amethrax, Chillhowl, Sayaad, Sonya) | Wowhead "Situational"; **no Sim preset** |
| **`10/31/10`** | **Hybrid Shieldsworn + Improved Seals** | **`37/260` (`14.2%`)** | **1 / 13** (Time-Lost Battalion) | **`14/180` (`7.8%`)** | 0 / 9 | **Unlisted in both Wowhead & Sim!** |
| **`4/31/16`** | **Shieldsworn + 4/5 Divine Strength** | `9/260` (`3.5%`) | 0 / 13 | `9/180` (`5.0%`) | **1 / 9** (Umbrinoth) | Drops 4 pts of Toughness/Anticipation into Holy |
| **`1/34/16` · `0/34/17` · `0/36/15`** | **Minor `0/35/16` Flex Variants** | `9/260` (`3.5%`) | **1 / 13** (Gloomlurker: `1/34/16`) | `10/180` (`5.6%`) | **1 / 9** (Well of Sorrow: `1/34/16`) | Trades 1–2 Prot pts for Vindication/Div Str |
| **`9/31/11` · `12/31/8` · `12/32/7` · `12/34/5`** | **Holy-Splash Shieldsworn** | `4/260` (`1.5%`) | 0 / 13 | `8/180` (`4.4%`) | **1 / 9** (Del'lynar: `9/31/11`) | `12/32/7` is `protection_test.go` test string |
| **`0/21/30` (Retprot) / `23/0/28` (OT)** | Wowhead Guide Alternate Builds | **`0/260` (`0.0%`)** | 0 / 13 | **`0/180` (`0.0%`)** | 0 / 9 | **Dead in live raiding** (skip) |

### 2.2 Decoded Build Blueprints

#### Build A — Standard Shieldsworn (`0/35/16`) — *All-Purpose, AoE, Magic & Endurance King*
- **Sim Talent String:** `-05302102313501531-50233000201` (exact match to Wowhead Standard, Sim `defaults.siml`, and **all 3 `#1` deep dives** on Bandalar, Council, and Wild King!)
- **Protection (35):** `Redoubt 5/5`, `Precision 3/3`, `Sacred Duty 2/2`, `Templar's Bulwark 1/1`, `Shield Specialization 2/2`, `Toughness 3/5`, `Swift Judgement 1/1`, `Improved Righteous Fury 3/3`, `Anticipation 5/5`, `Holy Shield 1/1`, `Reckoning 5/5`, `Iron Creed 3/3`, `Shieldsworn 1/1`.
- **Retribution (16):** `Deflection 5/5`, `Improved Judgement 2/2`, `Conviction 3/3`, `Sanctified Judgement 3/3`, `Pursuit of Justice 2/2`, `Sacred Arbiter 1/1`.
- **Flex Points:** Once gear reaches `440` Defense without all 5 points in `Anticipation`, shift points into `Toughness 5/5` (armor), `Divine Strength 4/5` (`4/31/16`, `#1` Umbrinoth!), or `Vindication` if no Ret/Warrior supplies AP reduction. Drop `Sacred Arbiter` only if another Paladin maintains Judgements and you never swap targets.
- **Why it wins:** Permanent `6s` `Holy Strike` gives `~92%–100%` uptime on both `Iron Creed` (`-6%` DR) and `Shieldsworn` (Spell Block + zero-ICD `4%` mana return + free crittable `Holy Shield` damage), `8s` `Judgement` CD with `60%` Seal mana refund (`Sanctified Judgement`), `+15%` move speed (`Pursuit of Justice`), and effortless survival on `4–8 min` bosses (`Council` `85%`, `Umbrinoth` `80%`, `Ala'ro` `70%`, `Sonya`/`Tangleclaw` `65%`, `Wild King` `60%`).

#### Build B — Shockprot (`23/28/0`) — *Single-Target Burst, Snap Threat & Undead/Demon King*
- **Sim Talent String:** `05025211220021-0530210221310152`
- **Holy (23):** `Divine Strength 5/5`, `Reverence 2/2`, `Improved Seals 5/5` (`+15%` Seal & Judgement dmg), `Purifying Power 2/2` (`-33%` Exorcism/Holy Wrath CD → `10s` Exorcism!), `Divine Favor 1/1`, `Illumination 1/5` (prereq), `Holy Conduit 2/2` (`-40%` mana on Consecration/Exorcism/HoW/Holy Wrath!), `Divine Precision 2/2` (`+8%` Holy Spell Hit → `+11%` total with Precision!), `Consecrated Ground 2/2` (`+10%` Holy dmg on first 4 Consecration targets), `Holy Shock 1/1`.
- **Protection (28):** `Redoubt 5/5`, `Precision 3/3`, `Sacred Duty 2/2`, `Templar's Bulwark 1/1`, `Shield Specialization 2/2`, `Toughness 2/5`, `Swift Judgement 1/1`, `Improved Righteous Fury 3/3`, `Anticipation 1/5`, `Holy Shield 1/1`, `Reckoning 5/5`, `Iron Creed 2/3`.
- **Why it wins `#1` on 12 of 22 bosses:** Unmatched snap threat (`Divine Favor` + `Holy Shock` + `Consecrated Ground` `+10%` Holy amp) + `+15%` Seals/Judgements + `+11%` baseline Holy Hit + `10s` `Exorcism` on Undead/Demons (`Gharalis`, `Kathris`, `Torment of the Sayaad`) + **`Holy Strike` can proc Windfury Totem** because `Shieldsworn` is not talented!
- **Trade-Offs:** Loses `Shieldsworn` (no Spell Block, `10s` Holy Strike CD → only `60%` max `Iron Creed` uptime and no zero-ICD mana proc), loses `5%` Parry (`Deflection`), loses `16` Defense (`Anticipation 1/5`), loses `Pursuit of Justice` (must enchant Boots with Speed if moving), and has `10s` Judgement CD (no `Improved Judgement`/`Sanctified Judgement`). Collapses on `4+ min` endurance checks (`Umbrinoth`: `0/20`; `Council`: `1/20`; `Wild King`: `2/20`; `Sonya`: `2/20`).

#### Build C — Hybrid Improved-Seals Shieldsworn (`10/31/10`) — *Balanced ST DPS + Full Defensives*
- **Decoded Layout:** **Holy (10):** `Divine Strength 5/5`, `Improved Seals 5/5` (`+15%` Seal & Judgement dmg) · **Protection (31):** Core `Shieldsworn` kit (`Redoubt 5/5`, `Precision 3/3`, `Sacred Duty 2/2`, `Templar's Bulwark 1/1`, `Shield Spec 2/2`, `Swift Judgement 1/1`, `Imp RF 3/3`, `Anticipation 1/5` or `Toughness 1/5`, `Holy Shield 1/1`, `Reckoning 5/5`, `Iron Creed 3/3`, `Shieldsworn 1/1`) · **Retribution (10):** `Deflection 5/5`, `Improved Judgement 2/2`, `Conviction 3/3`.
- **Why 14.2% of Hyjal Top-20 run it (`#1` Time-Lost Battalion):** Keeps `Shieldsworn` + `Iron Creed 3/3` + `Deflection 5/5` + `8s` `Judgement` + `Conviction 3/3`, while trading `Anticipation`/`Toughness` + `Sanctified Judgement`/`Pursuit`/`Sacred Arbiter` for **`+15%` Seal & Judgement damage** and `+10%` Strength. Ideal when your gear already covers Defense cap and a co-Paladin covers Judgement refreshes.

### 2.3 When to Swap Builds Per Boss

- **Run `23/28/0` Shockprot** on short (`<2:30`) single-target or Undead/Demon DPS races where magic tank busters aren't lethal: **Ancient of Decay** (`65%`), **Priestess of the Eclipse** (`45%`), **Tracker Stillwind**, **Gharalis**, **Kathris**, **Del'lynar Songwood** (`45%`), **Khalith**, **Chillhowl**, **Torment of the Sayaad**.
- **Run `0/35/16` (or `10/31/10` / `4/31/16`) Shieldsworn** on all multi-add cleave, heavy spell-damage, and long (`>3:00`) endurance bosses: **Council of Thorns** (`85%`), **Umbrinoth** (`80%`), **Ala'ro** (`70%`), **Sonya Darkhallow** (`65%`), **Elder Tangleclaw** (`65%`), **The Wild King** (`60%`), **Bandalar** (`55%`).

---

## 3. Rotation, Cooldowns & Translated Sim APL

Source APLs: [default.apl.siml](../apls/paladin/protection/default.apl.siml) · [defaults.siml](../apls/paladin/protection/defaults.siml) · [holy_shock.apl.siml](../apls/paladin/retribution/holy_shock.apl.siml).

### 3.1 Pre-Pull & Openers

**Universal Pre-Pull (`-20s` to `0s`):**
1. `-20s`: Verify `Righteous Fury [sp=25780]` is active (mandatory for threat AND `-12%` DR + `Iron Creed`).
2. `-18.5s`: Activate assigned Aura — default `Retribution Aura [sp=10301]` (or `Devotion Aura [sp=10293]` / raid-wide Resistance Aura if assigned).
3. `-3s`: Pre-pot `Greater Stoneshield Potion` (progression/heavy physical) or save potion CD for `Major Spellblasting Potion` / `Potion of Beast Slaying` / `Potion of Demon Slaying`.
4. `-1.5s`: Cast your **assigned debuff Seal** (`Seal of the Crusader [sp=20308]` if no Ret Paladin, else `Seal of Wisdom [sp=20357]` or `Seal of Fury [sp=20423]` if all debuffs are covered). Cast `Holy Shield [sp=1239570]` at `-1.0s` (and `Divine Favor [sp=20216]` if `23/28/0`).

**Standard Shieldsworn Opener (`0/35/16` / `10/31/10`):**
1. `0.0s` (Off-GCD): `Judgement [sp=20271]` (applies raid debuff) → **immediately** cast `Seal of Fury [sp=20423]` (or `Seal of Righteousness [sp=20293]` if threat/survival allows) on GCD 1.
2. `0.3s` (Off-GCD): `Swift Judgement [sp=1310994]` (instant burst threat + Taunt if Fury; do NOT delay past GCD 1 unless saving as emergency backup Taunt!).
3. GCD 2: `Holy Strike [sp=10333]` — **immediately activates `Iron Creed` (`-6%` DR) + `Shieldsworn` (Spell Block + free `Holy Shield` proc `[sp=456544]` + `4%` mana restore)** while pre-pull `Holy Shield` is still active!
4. GCD 3: `Consecration [sp=20924]` (or `Exorcism [sp=10314]` first on Undead/Demon ST).

**Shockprot Opener (`23/28/0`):**
1. `0.0s` (Off-GCD): `Judgement` (debuff) → GCD 1: `Seal of Fury` (or `Seal of Righteousness`) + Off-GCD `Swift Judgement`.
2. GCD 2: **`Consecration [sp=20924]` FIRST** — lays the `[sp=1280353]` mark so `Consecrated Ground` buffs every subsequent Holy spell by **`+10%`**!
3. GCD 3: **`Holy Shock [sp=20930]`** (consumes pre-pull `Divine Favor` for guaranteed `1.5×` crit under `+10%` `Consecrated Ground`!).
4. GCD 4: `Exorcism [sp=10314]` (if Undead/Demon) → `Holy Strike [sp=10333]`.

### 3.2 Translated Priority Lists (Sim APL + Live `#1` Tech)

#### Single-Target Priority (Translated from `default.apl.siml`)
1. **Maintain Active Seal** (`Seal of Fury [sp=20423]` for mitigation/taunt, OR **`Seal of Righteousness [sp=20293]`** for pure DPS/threat when safe — note `default.apl.siml` has `seal_of_righteousness` commented right under `seal_of_fury`! Refresh only when remaining time `< time_to_next_MH_swing` and inactive/expiring so you never clip a swing).
2. **Off-GCD:** Cast **`Judgement [sp=20271]`** on cooldown (`8s` in `0/35/16` / `10/31/10`; `10s` in `23/28/0`) — never clips GCD or swing timer.
3. **Off-GCD:** Cast **`Swift Judgement [sp=1310994]`** on cooldown (`60s`) as soon as `Judgement` has just been cast (APL guard: `judgement.time_to_ready <= full_cooldown - input_delay`) — unless holding it specifically for a scheduled tank-swap taunt or bubble-taunt.
4. **Defensive/Shieldsworn Priority:** Cast **`Holy Strike [sp=10333]`** every **`6.0s`** in Shieldsworn builds (`9.4 CPM` on `#1` Wild King = **`91.8%` `Iron Creed` + `Shieldsworn` uptime**!). *Note:* While `default.apl.siml` lists `Consecration → Holy Shield → Holy Strike` for pure DPS, on live raid bosses where Spell Block and `-6%` DR matter, keeping `Holy Strike` on a tight `6s` cadence AND weaving **2× `Holy Strike` inside every `10s` `Holy Shield` window** maximizes free `[sp=456544]` crits and `4%` mana restores.
5. Cast **`Consecration [sp=20924]`** (`8s` CD) whenever mana permits (drop/deprioritize only if OOMing on a boss where you aren't taking blocks; in `23/28/0`, **ALWAYS** maintain Consecration before `Holy Shock` so `Consecrated Ground` `+10%` applies!).
6. Cast **`Holy Shock [sp=20930]`** (if `23/28/0`, ONLY while target has Consecration mark `[sp=1280353]` active; pair with `Divine Favor` on 2m CD).
7. Cast **`Holy Shield [sp=1239570]`** (`10s` CD) on cooldown while actively tanking (`5.3 CPM` / `88.2%` uptime on `#1` Wild King).
8. Cast **`Exorcism [sp=10314]`** on cooldown against Undead/Demons (`15s` CD; `10s` in `23/28/0`).
9. Cast **`Hammer of Wrath [sp=24239]`** at `≤20%` HP (`1.0s` cast, `1.0s` GCD) — **time immediately after a MH melee swing** (`<0.2s` since swing) so its `1.0s` cast finishes before your next swing without resetting swing timers; avoid casting while tanking massive multi-mob pushback.
10. **Filler Utility:** With `~1.5s–2.0s` spare GCDs every cycle, weave `Cleanse [sp=4987]`, `Oil of Immolation [sp=11350]` (right after a swing!), `Dense Dynamite` / `Goblin Sapper Charge`, or situational `Blessing of Freedom`/`Protection`.

#### 2–4 Target Cleave & AoE / Trash Priority
1. **`Consecration [sp=20924]` on strict `8.0s` CD** (`6.8 CPM` / `89.2%` uptime on `#1` Council of Thorns — `33.6%` of total DPS!). Remember: **the first 4 mobs inside take full `312 + 33.6% SP` damage**, while mobs 5+ still take `96` base damage + full `1.8× × 1.9×` Holy threat + `Retribution Aura` + `Thorns` + `Shield Spike`!
2. **`Holy Shield [sp=1239570]` on strict `10.0s` CD** (charges burn in `<1.5s` on Council/Bandalar/Tangleclaw, guaranteeing `4` instant counter-hits + `4%` mana return every `3s`!).
3. **`Holy Strike [sp=10333]` every `6.0s`** (`Iron Creed` DR + `Shieldsworn` Spell Block + zero-ICD `4%` mana restore — note on Council `#1`, `Holy Shield` charges burn so fast that only `4` of `32` Holy Strikes caught an active Holy Shield aura, so press `Holy Strike` immediately after `Holy Shield` if you want the free `[sp=456544]` hit!).
4. **`Judgement` + `Swift Judgement` (Off-GCD)** on priority skull/caster target to lock ST threat while AoE holds the pack.
5. **Reflect / AoE Consumables & Trinkets:** Keep `Retribution Aura [sp=10301]` (`18.2%` DPS on Council `#1`!) + Druid `Thorns [sp=9910]` (`8.7%`–`11.1%` DPS!) + `Dragonbreath Chili [sp=15851]` (`11.5%` DPS on Council `#1`!) + `Thorium Shield Spike` (`4.6%` DPS!) + `Chained Essence of Eranikus [10455]` + `Goblin Sapper Charge` / `Ez-Thro Dynamite` rolling on CD.
6. **`Holy Wrath [sp=10318]`** on Undead/Demon AoE pulls **when off-tanking or during stun/pull setup** (avoid eating 2.0s spell pushback while face-tanking 6 mobs).

### 3.3 Cooldown Alignment & Signature Paladin Tech

- **Bubble-Taunt (`Divine Shield [sp=1020]` + `Judgement of Fury` + `Swift Judgement`):** Normally `Divine Shield` drops you off the aggro table while immune, causing bosses to melee the DPS. In Classic+ Forever, cast `Divine Shield` with `Seal of Fury` active, immediately press `Judgement` (forces boss to hit your immune bubble for `3s`), then press `Swift Judgement` at `2.8s` (forces another `3s`) → **6 seconds of 100% immunity while holding the boss in place**, or `/cancelaura Divine Shield` instantly after clearing a lethal bleed/debuff! *(Applies `Forbearance` — cannot be combined within `50s` of `Templar's Bulwark`!)*
- **`Templar's Bulwark [sp=1311015]` (`4m` CD w/ Sacred Duty):** Because it is a **`100%` max-HP absorb for `8s`** (not a `%` DR), its effective mitigation scales directly with your **max HP pool** (stacking `Flask of the Titans` + `Rumsey Rum` + `Elixir of the Phalanx` makes Bulwark absorb `~8,000–9,500+` damage!). Pop proactively `1–2s` before predictable tank busters (`Wild King`, `Council`, `Umbrinoth`, `Bandalar`).
- **Off-GCD & Swing-Timer Hygiene:** `Judgement`, `Swift Judgement`, `Divine Favor`, `Templar's Bulwark`, and on-use trinkets (`Adaptive Combat Assistant`, `Defender's Grip Stabilizer`, `Blackhand's Breadth`) are off-GCD or non-swing-resetting. By contrast, **`Oil of Immolation [sp=11350]` and `Healing/Mana Potions` carry `InterruptFlags 0x8` and RESET your melee swing timer (`EV-0334`)** — always trigger them right *after* a MH auto-attack!
- **Mana Management Loop:** Active tanking in `0/35/16` generates `4%` max mana every `3s` from `Shield Specialization` blocks + `4%` every `6s` from `Shieldsworn` `Holy Strike` + `120` mana every `8s` from `Sanctified Judgement` (`60%` of `200` mana Seal). When **off-tanking** (not receiving blocks), mana drains rapidly: swap to `Seal of Wisdom [sp=20357]` or pause `Consecration`, and weave `Demonic Rune [item=12662]` / `Sanctified Orb [20512]` / `Major Mana Potion` on long fights (`Umbrinoth`, `Ala'ro`, `Sonya`).

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### 4.1 Forever Rating Conversions & Hard Caps

Classic+ Forever unifies Hit, Crit, and Haste ratings across melee, ranged, and spell schools (`sim/core/base_stats_auto_gen.go`):

| Stat / Cap | Forever Rating Conversion | Boss (Lvl 63) Cap / Target | Paladin Talent Contributions |
| --- | --- | --- | --- |
| **Defense Cap (Crit Immunity)** | **`1` Defense Rating = `1` Defense Skill** (`0.04%` Miss, Dodge, Parry, Block, `-Crit Taken`) | **`440` Defense (`+140` over base `300` = `5.6%` crit reduction)** | `Anticipation 5/5` = `+20` Def (need `+120` from gear/enchants/T1 2pc `+7`). Optional on farm once outgearing content (`#1` Wild King dropped below 440). |
| **Melee & Ranged Hit Cap** | **`10` Hit Rating = `1%` Melee, Ranged & Spell Hit** | **`8.0%`** (`80` rating total; `50` w/ Precision) | `Precision 3/3` = `+3%` all Hit; Dwarf `Artisan's Precision` = `+1%` all Hit. Applies to auto-attacks, `Holy Strike`, `Judgement` (Ranged), and `Hammer of Wrath` (Ranged). |
| **Spell Hit Cap** | Same unified `10` Hit Rating = `1%` Spell Hit | **`17.0%`** (`16%` effective cap in Classic; `17%` listed) | `Precision 3/3` (`+3%`) + `Divine Precision 2/2` (`+8%` Holy Spell Hit in `23/28/0`) = **`11%` Holy Spell Hit from talents**! |
| **Expertise Soft / Hard Cap** | **`10` Expertise Rating = `1%` Expertise** (cuts Dodge & Parry equally) | **Soft: `6.5%`** (boss Dodge) · **Hard: `14.0%`** (boss Parry) | `Adaptive Combat Assistant [272437]` (`+1.1%`), T1 Prot 4pc (`+1.2%`), `Deathbone 5pc` (`+2.0%`), `Blackskull Shield [1169]` (`+1.0%`), `Warden's Signet [275984]` (`+1.0%`). Cuts parry-haste AND increases Seal/mana uptime! |
| **Crit Chance** | **`14` Crit Rating = `1%` Melee, Ranged & Spell Crit** | No cap (`19.76 Agi = 1%` Phys Crit; `59.88 Int = 1%` Spell Crit) | Paladin base: `0.70%` Phys / `3.50%` Spell Crit. `Conviction 3/3` = `+6%` (bugged on HoW/JoR/JoF). |
| **Haste** | **`10` Haste Rating = `1%` Melee/Spell Haste** | Low priority | Low offensive EP (`~7 SP` per `1%`) and slightly increases boss parry-haste risk if under Expertise hard cap. |
| **Block / Dodge / Parry** | **`5` Block / `12` Dodge / `15` Parry = `1%`** | **`102.4%` CTC** (Miss + Dodge + Parry + Block) | `Holy Shield` (`+30%`) + `Redoubt` (`+30%`) + base `5%` Miss + Avoidance approaches `96%–102.4%` CTC while active, though 4 Holy Shield charges cannot guarantee permanent crush immunity on fast/multi-hit bosses. |

### 4.2 Stat Priority & Single-Target Offensive Equivalencies

- **Progression / Defensive:** `Stamina` (`1 Stam = 10 HP`, `×1.10` w/ BoK) `>` `Defense to 440` `>` `Armor` `>` `Spell Power` `>` `Melee Hit to 8%` `>` `Expertise to 6.5%` `>` `Block Chance / Agility` (`1 Agi = 2 Armor`, `20 Agi = 1% Dodge`) `>` `Parry` `>` `Dodge`.
- **Balanced / Farm Speedrun (Live Meta Default):** `Spell Power` `≈` `Stamina (to survive boss bursts)` `>` `Melee Hit (8%)` `>` `Expertise (6.5%)` `>` `Crit` `>` `Defense (to 440 on heavy bosses)` `>` `Spell Hit (17%)` `>` `Strength` (`1 Str = 2 AP`, `20 Str = 1 Block Value`) `>` `Haste` `>` `Intellect`.
- **Offensive Single-Target Equivalencies (Wowhead Forever):** `1% Melee Hit (<8%) ≈ 21 SP` · `1% Expertise (<6.5%) ≈ 15 SP` · `1% Crit ≈ 12 SP` · `1% Spell Hit (8–17%) ≈ 9 SP` · `1% Expertise (6.5–14%) ≈ 7.5 SP` · `1% Haste ≈ 7 SP`.
- **Spell Penetration / Piercing:** **Zero value** — no enemy has Holy resistance.

### 4.3 Phase 1 Raid BiS, Pre-Raid BiS & Key Set Bonuses

- **Tier 1 — Justice Battleplate (Prot, 6pc):** Helm `[280937]`, Shoulders `[280942]`, Chest `[280941]`, Hands `[280938]`, Legs `[280940]`, Feet `[280939]`.
  - **2pc `[sp=1300949]`:** `+7 Defense Skill` (worn on `#1` Council!).
  - **4pc `[sp=1301083]`:** `+1.2% Expertise` (`12` rating) — massive balanced/offensive milestone.
  - **5pc `[sp=1301697]`:** `-10s Forbearance duration` (`40s` Forbearance w/ `Sacred Duty 2/2`!).
- **Tier 1 — Justice Battlegear (Ret, 2pc `[sp=1300951]`):** `+1%` attack & cast speed (`Justice Breastplate [280928]` + `Justice Gauntlets [280925]` for offensive Shieldsworn/Shockprot builds).
- **Tier 0.5 — Soulforge Armor (Reissue, ID `1673`):** `2pc`: `+8 All Res` · `3pc`: `+8 MP5` · **`4pc` `Crusader's Wrath [sp=450625 / buff sp=27499]`:** `1 RPPM` proc for **`+65 SP & Healing` for `10s`** (`24.2%` uptime on `#1` Council!) · `6pc`: `+23 SP & Healing`. Core pre-BiS & Sim `balanced_bis` / `offensive_bis` backbone.
- **Deathbone Guardian (ID `124`):** `2pc`: `+3 Defense` · **`3pc` `Deathbone Surge [sp=1299743 / buff sp=1299746]`:** `15%` when struck (`60s` ICD) for **`+70 SP` for `10s`** (`14.6%` uptime on `#1` Bandalar!) · `4pc`: `+5 All Res` · `5pc`: `+2% Expertise`.
- **Standout Raid & Pre-Raid Slots:**
  - **1H Weapons (Speed + SP + Proc):**
    - `Hand of Edward the Odd [2243]` (`1.6` spd, `+90 SP`, `1 PPM` instant-cast `Focus [sp=18803]` proc — **worn by `#1` Wild King**, `18.6%` Focus uptime!).
    - `Sageblade [22383]` (`1.8` spd, `+94 SP`, `+1%` Hit, `+14` Stam — **worn by `#1` Council**, general AoE/balanced BiS).
    - `Flurry Axe [871]` (`1.5` spd, `1.75 PPM` extra attack — Sim `offensive_bis` ST pick when hit/expertise-capped to spam Seals/Shadow Oil).
    - `Mastersmith's Hammer [18048]` (accessible pre-raid pick — worn by `#1` Bandalar!).
  - **Shields:**
    - `Bulwark of Lost Seasons [278216]` (ilvl 70 Hyjal BiS: `2645` Armor, `48` BV, `+13` Stam, `+8` Def, seasonal AoE damage proc `[sp=1306679]` — **worn by `#1` Wild King**!).
    - `The Immovable Object [19321]` (AV Exalted: `2291` Armor, `66` BV, `+14` Stam — top defensive pre-BiS).
    - `Draconian Deflector [12602]` (UBRS Defense pre-BiS — worn by `#1` Council) · `Crest of Retribution [13375]` (extra reflect proc `[sp=17496]` — **worn by `#1` Bandalar** for 160 reflect hits!) · `Blackskull Shield [1169]` (`+1.0%` Expertise, Sim `offensive_bis`).
  - **Librams:** `Libram of Fervor [23203]` (`+33` JoC Holy dmg if you judge Crusader; only 1 Paladin per raid needs it) · `Libram of Law [272435]` (`+4%` Judgement dmg — worn on `#1` Bandalar & Council) · `Steadfast Libram [279247]` (`+30%` Block Value during Holy Shield — worn on `#1` Wild King!) · `Tenets of the Silver Hand [249397]` (`+1%` dmg vs Undead — swap for Gharalis/Kathris!) · `Libram of the Wild Sky [278278]` (`-1.0s` Holy Strike CD per Judgement vs Beasts — huge on Wild King/Chillhowl/Stillwind!) · `Libram of Infusion [279248]` (`+6%` Holy Shock crit for `23/28/0`) · `Sentinel's Libram [272434]` (`-10s` Swift Judgement CD).
  - **Key Non-Set Armor:** `Helm of the Empty Vessel [278432]` / `Stalwart Helm [250599]` · `Thundercrest Pauldrons [278297]` / `Pauldrons of Zin-Azshari [278526]` · `Dream Prison Shackles [278507]` (uncontested BiS bracer) · `Rootbound Girdle [278240]` / `Girdle of Extracted Answers [276742]` (reflect Shield Spike proc `[sp=1308777]` — **worn by `#1` Bandalar for 160 extra reflect hits!**) · `Legguards of the Last Stand [278267]` / `Sentinel's Lamellar Legguards [22753]` · `Dreadbound Sabatons [278974]` · `Locket of Forbidden Love [279498]` / `Gorget of Remorse [278475]` · `Warden's Signet of Vigilance [275984]` / `Ring of Violet Diamonds [278921]` / `Don Julio's Band [19325]` · `Astral Veil [278539]` / `Cloak of the Verdant Conclave [278446]` / `Arcanoweave Cloak [272411]` · Premier PvP Scaled 3–4pc (`Warlord's Vindication`, worn by `#1` Wild King).

### 4.4 Live Top-20 Trinket Adoption Meta (`2026-12-30`)

> [!WARNING]
> **Biome & Creature-Type Trinket Swapping Defines Classic+ Forever Tanking:** Notice how `The Lion Horn of Stormwind [14557]` (Wowhead's "Defensive BiS" and Sim's `balanced_bis`) sits at just **`1.9%`** in Hyjal because its proc rate is **halved outside Strongholds/Cities**, while Hyjal Forest/Grassland trinkets (`Jewel of the Guard Captain` + `Cleansed Vilebranch Icon`) explode to **`38.5%` combined adoption**!

| Rank | Trinket & Item ID | Verified Stats / Effect (`db.json`) | Hyjal 20m (`n=260`) | Barrow 10m (`n=180`) | Primary Use Case |
| --- | --- | --- | --- | --- | --- |
| **1** | **Adaptive Combat Assistant** `[272437]` | `+1.1%` Expertise (`11` rating) + On-Use `450` all-school absorb (`15s`, `5m` CD, `[sp=1291097]`) | **`136/260` (`52.3%`)** | **`113/180` (`62.8%`)** | **Universal #1 BiS** — Expertise + absorb CD |
| **2** | **Jewel of the Guard Captain** `[270225]` | `+8` SP, `+0.5%` Crit (`7` rating), **`+16` extra SP in Forest/Grassland** (`+24` SP total in Hyjal!) | **`65/260` (`25.0%`)** | `20/180` (`11.1%`) | **Hyjal Biome BiS** (pairs w/ Vilebranch = `38.5%`) |
| **3** | **Heart of Wyrmthalak** `[22321]` | `+13` Fire Res + `1.95 PPM` `Flame Lash [sp=27656]` Fire proc (`3×` dmg vs Orcs) | **`48/260` (`18.5%`)** | **`41/180` (`22.8%`)** | Top ST DPS proc trinket (scales w/ fast weapons/Seals) |
| **4** | **Cleansed Vilebranch Icon** `[270276]` | Identical Forest/Grassland biome stats to Jewel (`+8` SP + `+16` Forest SP = `+24` SP, `+7` Crit rating) | **`35/260` (`13.5%`)** | `<6` | **Hyjal Biome BiS** (Horde/alt counterpart to Jewel) |
| **5** | **Rune of the Dawn** `[19812]` | **`+46` Spell Power vs Undead** | **`33/260` (`12.7%`)** | `<6` | **Mandatory Swap on Gharalis (`70%`) & Kathris (`90%`)!** |
| **6** | **Sanctified Orb** `[20512]` | `+15` SP + On-Use `~340` Mana restore (`5m` CD, `2×` in Wasteland/Haunted, Paladin-only) | `26/260` (`10.0%`) | `24/180` (`13.3%`) | Long-fight / Shockprot mana & SP (`#1` Battalion) |
| **7** | **Defender's Grip Stabilizer** `[272440]` | **`+13` Defense Skill** + On-Use `+8%` Block Chance (`15s`, `6m` CD, `[sp=1291105]`) | `25/260` (`9.6%`) | **`29/180` (`16.1%`)** | **True Defensive BiS** (`Council` `45%`, `Umbrinoth`/`Tangleclaw` `40%`, `Sonya` `30%`) |
| **8** | **Chained Essence of Eranikus** `[10455]` | On-Use 20s Poison AoE cloud (`140` Nature/2s, `2×` vs Trolls, `[sp=1300240]`, `10m` CD) | `22/260` (`8.5%`) | `13/180` (`7.2%`) | **AoE Cleave BiS** (`Bandalar` `50%` `#1`!, `Council` `40%`, `Khalith`/`Umbrinoth` `20%`) |
| **9** | **Blackhand's Breadth** `[13965]` | `+1%` Crit passive + On-Use `+5%` Crit vs target (`20s`, `5m` CD, `[sp=1318944]`, `2×` vs Orcs/Ogres) | `21/260` (`8.1%`) | `12/180` (`6.7%`) | High-parse ST burst (`#1` Wild King, Sylvestris, + 6 Barrow `#1`s!) |
| **10** | **Draconic Infused Emblem** `[22268]` | `+15` Fire Res + `8%` proc `+35` SP (`10s`, Dragonkin bonus) | `19/260` (`7.3%`) | `10/180` (`5.6%`) | **Dragonkin Swap on Nythus (`35%`)** & Umbrinoth (`15%`) |
| **11** | **Weakness Analyzer** `[272438]` | `+18` SP + On-Use `+5%` Crit (`20s`, `6m` CD, `[sp=1291101]`) | `18/260` (`6.9%`) | `8/180` (`4.4%`) | Offensive SP + crit CD |
| **12** | **Seed of Eternity** `[278208]` | `+10` Stamina, **`+10` Defense Skill** + On-Use `+252` Healing (`20s`, `6m` CD, no shared CD) | `<5` | **`15/180` (`8.3%`)** | **Barrow Defensive BiS** (`Umbrinoth` `25%`, `Sonya` `15%`) |
| **13** | **Briarwood Reed** `[12930]` | `+15` Spell Power + equip bonus (`[sp=1301707]`) | `<5` | **`15/180` (`8.3%`)** | Barrow SP fallback (`Del'lynar` `20%` `#1`!) |
| **14** | **Onyxia Blood Talisman** `[18406]` | `+8` Def, `+1%` Parry (`15`), `+25` Fire Res, `12 HP5` | `<5` | `7/180` (`3.9%`) | Barrow heavy mitigation (`#1` Tangleclaw, `Umbrinoth` `15%`) |
| **15** | **Wild God's Blessing** `[291869]` | `+20` Nature Res + **`+53` SP vs Beasts** | Niche | `3/20` Chillhowl | Beast-boss swap (`Chillhowl`, `Wild King`, `Stillwind`) |
| **—** | **The Lion Horn of Stormwind** `[14557]` | `+8` Def + proc `+725` party Armor (`30s`, `60s` ICD — **halved to `5%` outside Strongholds/Cities!**) | **`5/260` (`1.9%`)** | `<6` | **Overrated by Guide/Sim** — biome-nerfed in Hyjal/Barrow! |
| **—** | **Uther's Strength** `[11302]` / **Smokey's Lighter** `[13171]` | `Uther's`: `2%` when struck (`4%` Wasteland/Haunted) `216` absorb (`#1` Council: 26 procs!) · `Smokey's`: `90s` CD AoE Fire cone | `Council` `25%` (Smokey's) | Niche | Council of Thorns & multi-add specialty swaps |

---

## 5. Enchants, Weapon Imbues & Consumables

### 5.1 Slot-by-Slot Enchants (Verified with Enchant IDs from `#1` Logs & Sim DB)

| Slot | Offensive / Threat BiS | Defensive / Survival BiS | Verified Enchant IDs & Notes |
| --- | --- | --- | --- |
| **Head** | `Arcanum of Focus [item=18330]` (`+8 SP`) or `Rapidity` (`+1% Haste`) | `Lesser Arcanum of Constitution [item=11642]` (`+100 HP`, ID `1503`) / `Voracity` (`+8 Stam`, ID `1507`) | `#1` Bandalar & Council ran `1503` (`+100 HP`); `#1` Wild King ran `1507` (`+8 Stam`). |
| **Shoulders** | `Chromatic Mantle of the Dawn [item=18182]` (`+5 All Res`) | Boss-specific Mantle (`Nature` ID `2486` for Council/Hyjal; `Flame` ID `2483` for Wild King/Fire) | `#1` Council ran `2486` (`+5 NR`); `#1` Wild King ran `2483` (`+5 FR`). |
| **Neck** | `Enchant Necklace - Spell Power [sp=1249057]` (`+6 SP`, ID `8218`) | `Enchant Necklace - Deflection [sp=1249060]` (`+5 Defense`, ID `925`) | `#1` Bandalar & Wild King ran `8218` (`+6 SP`); `#1` Council ran `925` (`+5 Def`). |
| **Back** | `Enchant Cloak - Agility [sp=1219587]` | `Enchant Cloak - Superior Defense [sp=20015]` / `Greater Defense` (`+60 Armor`, ID `884`) | `#1` Council ran `884`. |
| **Chest** | `Mystic Rugged Armor Kit [item=252487]` (`+6 SP, +40 Armor`) | `Wild Leather Armor Kit [item=279258]` (**`+4 Defense, +10 Stamina`**, ID `8719`) or `Major Stamina [sp=20026]` (`+10 Stam`, ID `1892`) | **Huge `#1` meta find:** `Wild Leather Armor Kit` (ID `8719`) fits Chest, Legs, Hands, & Feet (`#1` Council stacked it on **all 4 slots = `+16 Defense, +40 Stamina`**!). |
| **Wrists** | `Enchant Bracer - Greater Spellpower [sp=1220624]` (`+16 SP`, ID `7665`) | `Enchant Bracer - Superior Deflection [sp=1248665]` (`+9 Defense`, ID `8214`) | `#1` Wild King ran `7665` (`+16 SP`); `#1` Bandalar & Council ran `8214` (`+9 Def`). |
| **Hands** | `Enchant Gloves - Holy Power [sp=1213622]` (**`+20 Holy SP`**, ID `7646`) | `Wild Leather Armor Kit` (`+4 Def, +10 Stam`, ID `8719`) or `Greater Agility [sp=20012]` | `#1` Wild King ran `7646` (`+20 Holy SP`); `#1` Bandalar ran `Mystic Thick Armor Kit` (`8489`). |
| **Legs** | `Arcanum of Focus [item=18330]` (`+8 SP`) / `Mystic Rugged Armor Kit` | `Wild Leather Armor Kit` (ID `8719`) / `Lesser Arcanum of Constitution` (`1503`) | `#1` Council & Wild King both used `8719` (`+4 Def, +10 Stam`). |
| **Feet** | `Mystic Rugged Armor Kit [item=252487]` (`+6 SP, +40 Armor`) | `Wild Leather Armor Kit` (ID `8719`) or `Greater Stamina [sp=20020]` · **Utility:** `Enchant Boots - Speed [sp=1328948]` (**ONLY in `23/28/0`!** Does NOT stack with `Pursuit of Justice`!) | Flag `Speed` on boots as wasted if `Pursuit of Justice 2/2` is talented! |
| **Weapon** | **`Crusader [sp=20034]`** (ID `1900`, `~50%` uptime on `#1` Council & Wild King!) or `Fiery Weapon [sp=13898]` (ID `803`, `#1` Bandalar) or `Spell Power` (ID `2504`, Shockprot) | `Agility [sp=23800]` or `Recovery [sp=1248760]` (`5%` HP heal on dodge/parry, `10s` ICD) | `Crusader` still procs off `Shieldsworn` `Holy Strike` AND double-dips off Seals! |
| **Shield** | **`Thorium Shield Spike [item=12645]`** (ID `1704`, `20–30` dmg/block — **3/3 `#1` logs!**) | `Greater Stamina [sp=20017]` or `Lesser Block [sp=13689]` (`+2%` Block) | **`100%` of `#1` deep dives ran `Thorium Shield Spike`** (`77.3 DPS` on Council, `25.2 DPS` on Bandalar). |

### 5.2 Weapon Imbue Discrepancy & Stacking Rules

- **Forever Totem Stacking:** Temporary weapon oils (`Shadow Oil`, `Frost Oil`, `Wizard Oil`) **stack with `Windfury Totem [sp=8512]`** on Classic+ Forever! Never leave your main hand bare waiting for Windfury.
- **Live `#1` Meta (`Shadow Oil`) vs. Sim Default (`Wizard Oil`):**
  - **`Shadow Oil [item=3824]` (`sp=350026` Shadow Bolt, `15%` chance, `10s` ICD, scales with SP, can crit):** Equipped by **3/3 (`100%`) of our `#1` Hyjal deep dives** (`Bandalar`, `Council`, `Wild King` — contributing `24.4 DPS` / `3.67%` on Wild King and `17.6 DPS` on Council!). Because Seals double-proc weapon effects, `Shadow Oil` fires reliably every `~10–15s`.
  - **`Wizard Oil [item=20750]` (`+24 SP`):** Used in Sim `defaults.siml`; competitive on pure AoE (`Consecration` scaling) or `23/28/0` Shockprot where spell coefficients outweigh Shadow Bolt procs.
  - **`Frost Oil [item=3829]`:** Alternative to `Shadow Oil` if Shadow resistance/vulnerability favors Frost (or paired with `Elixir of Frost Power [sp=21920]`).

### 5.3 Consumables & Forever Elixir Stacking (Cross-Checked Against `#1` Buffs)

Full global stacking mechanics live in [Consumables & Enchants](../mechanics/consumables-and-enchants.md); Protection Paladin specifics verified from `docs/consumables.md` and `#1` logs:

| Category | Recommended Pick(s) | Exact Buff Spell IDs (`sp=`) | Verified Stacking & `#1` Log Notes |
| --- | --- | --- | --- |
| **Flask (Limit 1)** | **Offensive/Default:** `Flask of Supreme Power [13512]` · **Heavy Survival:** `Flask of the Titans [13510]` | `Supreme Power [sp=17628]` · `Titans [sp=17626]` | `#1` Bandalar & Wild King ran **`Supreme Power [17628]`**; `#1` Council ran **`Titans [17626]`** (+max HP = bigger `Templar's Bulwark`!). Always verify by `sp=`, never name! |
| **Stat Food (Limit 1)** | **Offensive:** `Baked Salmon [13935]` / `Lobster Stew [13933]` (`+28 SP`) · **Defensive:** `Clam Linguine [250081]` / `Savory Turtle Stew [250068]` (Stam) | **SP:** `Well Fed [sp=1249520]` · **Stam:** `Well Fed [sp=1248406]` · **XP:** `[sp=1243969]` | `#1` Bandalar & Wild King ate **`+28 SP` (`[sp=1249520]`)**; `#1` Council ate **Stamina (`[sp=1248406]`)**. Never confuse `[sp=1243969]` (XP Boost) with stat food! |
| **Spell Power Elixirs** | `Greater Arcane Elixir [13454]` (`+35 SP`) **+** `Elixir of Holy Power [21546]` (`+40 Holy`) **+** `Elixir of Greater Firepower` (`+Fire` for Chili/Immolation) | `Greater Arcane [sp=17539]` · `Holy Power [sp=1310077]` · `Fire Power [sp=7844]` | All-school SP and single-school SP (Holy/Fire/Frost) **stack**! `#1` Wild King stacked `Greater Arcane` + `Fire Power` (`Dragonbreath Chili` + `Oil of Immolation`)! |
| **Defensive Elixirs** | **`Elixir of the Phalanx [250329]`** (`+400 HP, +500 Armor`) **+** `Gift of Arthas [9088]` **+** `Major Troll's Blood` | `Phalanx [sp=1250920]` · `Gift of Arthas [sp=11371]` · `Troll's Blood [sp=3223]` | `Phalanx` replaces separate Fortitude + Defense elixirs (`#1` Bandalar & Wild King both ran `1250920`). |
| **Melee / Crit Elixirs (1 Crit Elixir max!)** | **Pick ONE Crit Elixir:** `Elixir of the Mongoose [13452]` (`+25 Agi, +2% Crit`) **OR** `Elixir of the Grizzly [250351]` (`+25 Str, +2% Crit`) + `Juju Power [12451]` / `Greater Strength` + `Winterfall Firewater` / `Juju Might` | `Mongoose [sp=17538]` · `Grizzly [sp=1250986]` · `Greater Str [sp=11405]` · `Firewater [sp=17038]` | **Critical Stacking Rule (`R-0054`):** `Mongoose` and `Grizzly` share the `ElixirCrit` group (only ONE gives `2%` crit!). Pair `Mongoose + Greater Strength/Juju Power` OR `Grizzly + Greater Agility`. `#1` Bandalar & Council ran `Mongoose + Greater Strength`; `#1` Wild King ran `Grizzly + Firewater`. |
| **Special Damage & Stamina** | **`Dragonbreath Chili [12217]`** (`5%` melee proc, `10s` ICD, frontal fire cone — **scales with SP!**) + `Rumsey Rum Black Label [21151]` (`+15 Stam`) | `Chili Dmg [sp=15851]` (Buff `[15852]`) · `Rumsey [sp=25804]` | **Mandatory on ALL bosses!** Dealt **`193.0 DPS` (`11.5%`) on `#1` Council**, `21.4 DPS` (`3.2%`) on `#1` Wild King, `16.8 DPS` on `#1` Bandalar! |
| **Non-Potion AoE Buff** | **`Oil of Immolation [8956]`** (`50` Fire/3s within 5 yd for `15s`) | Buff `[sp=11350]` · Dmg `[sp=11351]` | **Forever Quirk (`EV-0308`):** Uses Category `79` (`3s` CD), **NOT** the `2m` Potion CD! Stacks freely alongside combat potions (`#1` Wild King popped 2× alongside Spellblasting + Beast Slaying), but resets MH swing timer. |
| **Combat Potions (`2m` CD)** | `Greater Stoneshield Potion [13455]` (progression) · `Major Spellblasting Potion [250937]` (`+47 SP`, `30s`) · `Potion of Beast Slaying [250955]` (`+180 AP` vs Beasts, `5m`!) · `Potion of Demon Slaying [9224]` (`+180 AP` vs Demons, `5m`!) · `Major Mana Potion [13444]` | `Stoneshield [sp=17540]` · `Spellblasting [sp=1251932]` · `Beast Slaying [sp=1252559]` | **Pro Tech (`#1` Wild King):** Drink `5m` `Potion of Beast Slaying` (`52%` uptime!) early/pre-pull, then follow with `Major Spellblasting Potion` `2m` later! |
| **Runes & Explosives** | `Demonic Rune [12662]` / `Dark Rune [20520]` (`2m` shared w/ Healthstone) · `Goblin Sapper Charge [10646]` / `Dense Dynamite [18641]` / `Ez-Thro Dynamite II [18588]` (`1m` CD) | `Sapper [sp=13241]` · `Dense Dyn [sp=23063]` · `Ez-Thro [sp=23000]` | Explosives require zero threat penalty and added `31.0 DPS` on `#1` Bandalar and `13.6 DPS` combined on `#1` Wild King. |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

Full encounter timelines live in [Hyjal Summit Bosses](../bosses/hyjal-summit.md) and [Barrow Deeps Bosses](../bosses/barrow-deeps.md). All DPS, kill times, talent distributions, and trinkets below are exact `2026-12-30` Top-20 snapshots (`n=20` per boss).

### 6.1 Hyjal Summit (20-Man — All 13 Bosses)

| Boss (ID) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talent Splits (`n=20`) | Top Trinkets (`n=20`) | Fight-Specific Tips, Cheese & Swaps |
| --- | --- | --- | --- | --- | --- | --- |
| **Bandalar, Summit Guardian** (`3337`) | **`1,095.5`** | `861.0` | `2:05` | **`0/35/16` (`11`)** `[#1]`, `23/28/0` (`6`), `10/31/10` (`1`) | **Chained Essence** (`10`), **Defender's Grip** (`4`), Heart (`4`), ACA (`4`), Jewel (`3`) | **Heavy add cleave!** Equip `Chained Essence [10455]` (`50%` adoption, `56.3 DPS` on `#1`), `Thorns`, `Retribution Aura`, `Thorium Shield Spike`, and reflect gear (`Crest of Retribution`, `Girdle of Extracted Answers`). `Consecration` is `37%` of `#1` DPS (`406.5 DPS`)! |
| **Ancient of Decay** (`3344`) | **`673.6`** | `588.1` | `1:09` | **`23/28/0` (`13`)** `[#1]`, `0/35/16` (`5`), `10/31/10` (`1`) | **ACA** (`10`), **Jewel** (`7`), Heart (`5`), Vilebranch (`4`), Chicken (`2`) | **Shortest Hyjal burn (`69s`)!** Swap to **`23/28/0` Shockprot** (`65%` Top-20!) + `Flask of Supreme Power` + `Major Spellblasting Potion` + `Seal of Righteousness` for max burst. |
| **Time-Lost Battalion** (`3339`) | **`641.1`** | `537.5` | `2:24` | **`0/35/16` (`8`)**, `10/31/10` (`6`) `[#1]`, `23/28/0` (`6`) | **ACA** (`11`), **Jewel** (`7`), Sanctified Orb (`4`), Vilebranch (`3`), Heart (`3`) | Three-way talent split; `#1` (`10/31/10`) leveraged `Improved Seals` + `Sanctified Orb` for multi-wave mana stability without losing `Shieldsworn`. |
| **Sylvestris and Stormwraith** (`3340`) | **`694.9`** | `605.2` | `2:30` | **`23/28/0` (`7`)** `[#1]` / **`0/35/16` (`7`)**, `10/31/10` (`5`) | **ACA** (`13`), **Jewel** (`7`), Heart (`6`), Vilebranch (`4`), Breadth (`2`) | Dual-target/storm magic fight: `0/35/16` (`Shieldsworn` Spell Block) makes Stormwraith magic hits trivial and feeds mana; `23/28/0` wins `#1` via `Consecrated Ground` 2-target cleave + `Holy Shock`. |
| **Priestess of the Eclipse** (`3341`) | **`776.6`** | `568.4` | `1:26` | **`23/28/0` (`9`)** `[#1]`, `10/31/10` (`5`), `0/35/16` (`4`) | **ACA** (`12`), **Jewel** (`6`), Heart (`5`), Sanctified Orb (`4`), Breadth (`3`) | Fast `1:26` burn favoring **`23/28/0` Shockprot** (`45%` Top-20) + `Divine Favor` snap threat. Keep `Cleanse` keybound if raid needs dispel backup. |
| **The Restoration of Ala'ro** (`3342`) | **`619.3`** | `538.9` | `4:14` | **`0/35/16` (`14`)** `[#1]`, `23/28/0` (`3`), `4/31/16` (`1`) | **ACA** (`12`), **Jewel** (`8`), Heart (`5`), Sanctified Orb (`3`), Defender's Grip (`3`) | **`4:14` endurance check!** Shockprot collapses to `15%`. Lock **`0/35/16`** for `Shieldsworn` zero-ICD mana sustain + `Sanctified Judgement`; bring `Demonic Runes` + `Major Mana`. |
| **Tracker Stillwind** (`3343`) | **`759.1`** | `600.2` | `2:10` | **`23/28/0` (`8`)** `[#1]`, `0/35/16` (`7`), `10/31/10` (`4`) | **ACA** (`14`), **Jewel** (`5`), Heart (`4`), Defender's Grip (`3`), Sanctified Orb (`3`) | **Beast synergy!** Use `Potion of Beast Slaying [250955]`, `Libram of the Wild Sky [278278]` (`-1s` Holy Strike CD per Judgement vs Beasts), and `Wild God's Blessing [291869]` if available. |
| **Old Gloomlurker** (`3338`) | **`895.0`** | `800.1` | `1:50` | **`0/35/16` (`9`)**, `23/28/0` (`6`), `10/31/10` (`3`), `1/34/16` `[#1]` | **ACA** (`11`), **Jewel** (`6`), Sanctified Orb (`4`), Vilebranch (`4`), Heart (`4`) | High-DPS cleave fight (`800.1` median!); maintain `Consecration` on strict `8s` CD + `Dragonbreath Chili` + `Retribution Aura`. |
| **Gharalis the Abyssal** (`3345`) | **`717.2`** | `597.3` | `2:24` | **`23/28/0` (`8`)** `[#1]` / **`0/35/16` (`8`)**, `10/31/10` (`2`) | **Rune of the Dawn** (`14` = `70%`!), **ACA** (`10`), Jewel (`4`), Vilebranch (`3`) | **UNDEAD BOSS!** Swap to **`Rune of the Dawn [19812]`** (`+46 SP`) + `Tenets of the Silver Hand [249397]`. Press `Exorcism` on CD (`10s` in `23/28/0`!). **Use `Seal of Righteousness`** whenever safe so Undead SP actually scales your Seal (`EV-0143`)! |
| **Kathris the Haunted** (`3346`) | **`714.0`** | `574.4` | `1:55` | **`23/28/0` (`8`)** `[#1]`, `0/35/16` (`7`), `10/31/10` (`3`) | **Rune of the Dawn** (`18` = `90%`!), **ACA** (`8`), Heart (`3`), Jewel (`2`), Cannonball (`2`) | **UNDEAD BOSS!** Near-universal **`Rune of the Dawn [19812]` (`90%`)** + `Tenets of the Silver Hand` + `Exorcism` spam (`Purifying Power 2/2` in `23/28/0`) + `Seal of Righteousness` for Undead SP scaling. |
| **Council of Thorns** (`3347`) | **`1,683.0`** | `1,457.2` | `4:23` | **`0/35/16` (`17` = `85%`!)** `[#1]`, `23/28/0` (`1`) | **Defender's Grip** (`9`), **Chained Essence** (`8`), **Smokey's Lighter** (`5`), ACA (`4`), Force of Will (`4`) | **THE Prot Paladin AoE Showcase!** Go **`0/35/16` + full survival/reflect gear**: `Flask of the Titans`, `Greater Stoneshield`, `Wild Leather Armor Kits`, `Thorium Shield Spike`, `Uther's Strength` (`#1`), `Retribution Aura` (`306 DPS`!), `Thorns` (`146 DPS`!), `Dragonbreath Chili` (`193 DPS`!), `Consecration` (`565 DPS`!). `Holy Shield` burns all 4 charges immediately — press on strict `10s` CD. |
| **Nythus the Dreambound** (`3348`) | **`656.0`** | `566.0` | `2:50` | **`0/35/16` (`8`)**, `23/28/0` (`6`) `[#1]`, `10/31/10` (`3`) | **ACA** (`12`), **Draconic Infused Emblem** (`7` = `35%`!), Heart (`5`), Jewel (`4`), Breadth (`3`) | **DRAGONKIN BOSS!** Swap in **`Draconic Infused Emblem [22268]`** (`+15` Fire Res + `+35 SP` Dragonkin proc). `Shieldsworn` blocks spell/breath damage cleanly on progression; `23/28/0` wins `#1` on farm. |
| **The Wild King** (`3349`) | **`666.2`** | `532.6` | `3:27` | **`0/35/16` (`12` = `60%`!)** `[#1]`, `10/31/10` (`4`), `4/31/16` (`2`), `23/28/0` (`2`) | **ACA** (`15` = `75%`!), **Jewel** (`6`), **Vilebranch** (`6`), Heart (`3`), Draconic (`2`) | **BEAST END-BOSS (`3:27`)!** Lock **`0/35/16`** for `~92%` `Iron Creed` + `Shieldsworn` uptime + `Templar's Bulwark` + `Divine Shield` bubble-clear/taunt. `#1` (`666.2`) stacked `Potion of Beast Slaying` (`52%` uptime) + `Major Spellblasting` + `Oil of Immolation` + `Chili` + `Hand of Edward the Odd` (`Shadow Oil`) + `Bulwark of Lost Seasons` + **`83.7%` `Seal of Righteousness`**! |

### 6.2 The Barrow Deeps (10-Man — All 9 Bosses)

| Boss (ID) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talent Splits (`n=20`) | Top Trinkets (`n=20`) | Fight-Specific Tips, Cheese & Swaps |
| --- | --- | --- | --- | --- | --- | --- |
| **Well of Sorrow** (`3483`) | **`1,096.9`** | `849.8` | `1:57` | **`0/35/16` (`6`)** / **`23/28/0` (`6`)**, `1/34/16` `[#1]`, `4/31/16` (`2`) | **ACA** (`12`), **Jewel** (`7`), Sanctified Orb (`5`), Heart (`4`), Briarwood (`3`) | Multi-target add cleave (`849.8` median!). Keep `Consecration`, `Retribution Aura`, `Thorns`, and `Dragonbreath Chili` up 100%; weave `Cleanse` as needed. |
| **Khalith the Dreadspinner** (`3489`) | **`814.9`** | `622.4` | `2:01` | **`23/28/0` (`8`)** `[#1]` / **`0/35/16` (`8`)**, `10/31/10` (`2`) | **ACA** (`15`), **Heart** (`5`), **Chained Essence** (`4`), Briarwood (`3`), Sanctified Orb (`2`) | Spiderlings make `Chained Essence [10455]` (`20%`) and `Consecration` shine; `23/28/0` (`#1` `814.9`) bursts boss + cleans adds with `Consecrated Ground`. |
| **Amethrax** (`3484`) | **`638.4`** | `500.4` | `1:48` | **`0/35/16` (`12` = `60%`)**, `23/28/0` (`3`) `[#1]`, `10/31/10` (`2`) | **ACA** (`17` = `85%`!), Heart (`4`), Sanctified Orb (`4`), Jewel (`3`), Breadth (`2`) | Reliable `0/35/16` default (`60%`) for Spell Block + `Iron Creed` smoothness; `23/28/0` (`ACA` + `Blackhand's Breadth`) takes `#1` (`638.4`) on fast `<1:48` kills. |
| **Elder Tangleclaw** (`3486`) | **`1,502.0`** | `1,016.0` | `2:05` | **`0/35/16` (`13` = `65%`)** `[#1]`, `23/28/0` (`3`) | **Defender's Grip** (`8` = `40%`!), ACA (`4`), Heart (`3`), Chained Essence (`3`), Draconic (`3`) | **Barrow's Council-Style AoE Cleave Showcase!** Highest Barrow DPS (`1,502.0` `#1`!). Swap to defensive trinkets (`Defender's Grip` + `Onyxia Blood Talisman` on `#1`) + full reflect (`Ret Aura`, `Thorns`, `Shield Spike`, `Chili`, `Consecration`). |
| **Chillhowl** (`3491`) | **`712.3`** | `569.6` | `1:24` | **`0/35/16` (`9`)**, `23/28/0` (`6`) `[#1]` | **ACA** (`16` = `80%`!), **Heart** (`6`), **Wild God's Blessing** (`3`), Chicken (`2`), Jewel (`2`) | **BEAST BOSS (`1:24`)!** Swap in **`Wild God's Blessing [291869]`** (`+53 SP` vs Beasts) + `Potion of Beast Slaying` + `Libram of the Wild Sky`. Bring `Frost Resistance Aura [sp=19898]` if raid-assigned; `23/28/0` steals `#1` (`712.3`). |
| **Torment of the Sayaad** (`3485`) | **`998.8`** | `767.9` | `1:35` | **`0/35/16` (`8`)**, `23/28/0` (`6`) `[#1]`, `10/31/10` (`2`) | **ACA** (`14`), **Heart** (`7`), Sanctified Orb (`3`), Defender's Grip (`3`), Chained Essence (`2`) | **DEMON ENCOUNTER (`1:35`)!** Pop `Potion of Demon Slaying [9224]`, spam `Exorcism [sp=10314]` (`10s` CD in `23/28/0`!), and weave `Holy Wrath [sp=10318]` for AoE Demon burst + `2s` stun when not eating pushback! |
| **Del'lynar Songwood** (`3487`) | **`490.4`** | `386.0` | `2:17` | **`23/28/0` (`9` = `45%`)**, `0/35/16` (`5`), `10/31/10` (`2`), `9/31/11` `[#1]` | **ACA** (`17` = `85%`!), **Heart** (`7`), **Briarwood Reed** (`4`), **Sanctified Orb** (`4`) | Movement/low-uptime caster fight (`386.0` median). `23/28/0` jumps to #1 split (`45%`) for `20 yd` ranged `Holy Shock` + `Divine Precision` hit cap + `Sanctified Orb` mana sustain. |
| **Sonya Darkhallow** (`3490`) | **`409.9`** | `339.1` | `4:10` | **`0/35/16` (`13` = `65%`)**, `23/28/0` (`2`) `[#1]` | **ACA** (`10`), **Defender's Grip** (`6`), **DMC: Maelstrom** (`4`), **Seed of Eternity** (`3`), Heart (`3`) | Long `4:10` endurance & heavy magic encounter! `0/35/16` dominates `65%` for `Shieldsworn` Spell Block + `Iron Creed`; bring defensive swaps (`Defender's Grip` + `Seed of Eternity [278208]`). |
| **Umbrinoth** (`3488`) | **`902.0`** | `743.1` | `8:00` | **`0/35/16` (`16` = `80%`!)**, `4/31/16` `[#1]` (**`0/20` Shockprot!**) | **ACA** (`8`), **Defender's Grip** (`8`), **Seed of Eternity** (`5` = `25%`!), Chained Essence (`4`), Onyxia Blood (`3`) | **`8:00` MARATHON END-BOSS!** **`0/20` Shockprot** — `Shieldsworn` (`0/35/16` or `4/31/16`) is mandatory for `8 min` mana sustain + survival. Equip `Defender's Grip` / `Seed of Eternity` / `Onyxia Blood Talisman`, track `Templar's Bulwark` (`2×` uses per fight!), and coordinate `Demonic Runes` + `Major Mana`. |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Every raid analyst auditing a Protection Paladin combat log MUST run through these 12 high-signal checks:

1. **Missing or Dropped `Righteous Fury [sp=25780]`:** Instantly costs **`+80%` all threat, `+90%` extra Holy threat, `-12%` passive DR (`Improved Righteous Fury`), AND completely disables `Iron Creed` (`-6%` DR)**! Check `100.0%` uptime on every pull and especially after wipe recoveries or battle-rezzes.
2. **Low `Iron Creed [sp=1311033]` / `Shieldsworn [sp=1328551]` Uptime (`0/35/16` & `10/31/10`):** With a `6.0s` `Holy Strike` CD and `6.0s` buff duration, `#1` Wild King maintained **`91.8%` uptime (`9.4 CPM`)** on both buffs! Anything below **`75%`** on a single-target boss (or `<60%` on Council) means the tank is bleeding free `-6%` DR, Spell Block, `4%` zero-ICD mana returns, and crittable `[sp=456544]` Holy Shield strikes.
3. **Shockprot (`23/28/0`) Casting `Holy Shock [sp=20930]` Without `Consecration` Mark Active:** In `23/28/0`, casting `Holy Shock` (especially with `Divine Favor` in the opener!) before `Consecration [sp=20924]` throws away **`+10%` free Holy damage and threat** from `Consecrated Ground [sp=1310905]`. Also flag `23/28/0` on `4+ min` endurance/magic bosses (`Umbrinoth`, `Council`, `Ala'ro`, `Wild King`) if the tank died or went OOM.
4. **Dead / Bait Talent Specs (`0/21/30`, `23/0/28`, or Missing `Precision 3/3` / `Imp RF 3/3`):** Both Wowhead alternate builds sit at **`0/440` (`0.0%`)** in live Top-20. Also check `Enchant Boots - Speed` on a `0/35/16` Paladin with `Pursuit of Justice 2/2` (does NOT stack — wasted boot enchant!).
5. **Wrong Seal Choice or Seal Drop Gaps:**
   - Check combined Seal uptime (`[sp=20423]` Fury + `[sp=20293]` Righteousness) — should be **`≥95%`** (refreshing right before expiry without clipping swings).
   - **High-Skill Coaching Tip:** On Undead bosses (`Gharalis`, `Kathris`) and farm ST bosses (`Wild King`, `Decay`, `Priestess`), staying `100%` in `Seal of Fury` leaves free DPS on the table because `Seal of Fury` deals less damage AND **ignores `+SP vs Undead/Beasts`** (`EV-0143`) — coach confident tanks to run `Seal of Righteousness` and swap to `Seal of Fury` only for taunt/heavy burst absorb!
6. **Ignored `Swift Judgement [sp=1310994]` & Low `Judgement [sp=20271]` CPM:** `Judgement` and `Swift Judgement` are **OFF-GCD**! In `0/35/16` (`8s` CD), target **`6.5–7.2 CPM` `Judgement`** (`6.9 CPM` on `#1` Wild King) and **`0.8–1.0 CPM` `Swift Judgement`** (`1.1 CPM` on `#1` Wild King). Under `4.5 CPM` Judgement or `0` casts of `Swift Judgement` on a `3+ min` boss = huge lost threat and lost `Sanctified Judgement` mana!
7. **Unused `Templar's Bulwark [sp=1311015]` or Bubble-Death / Forbearance Traps:** Check every tank death in `0.01s` forensics: did the Paladin die with `Templar's Bulwark` (`100%` max HP absorb!) or `Divine Shield` unused? Also flag `Divine Shield` casts without `Judgement of Fury` + `Swift Judgement` (or instant `/cancelaura`) that caused the boss to turn and one-shot melee DPS!
8. **Missing `Shadow Oil [sp=350026]` / Bare Main-Hand Weapon:** `100%` of `#1` deep dives ran **`Shadow Oil`** (`17–24 DPS` via Seal double-procs; `Wizard Oil` is an acceptable alternative). Zero weapon imbue on a Paladin (often mistakenly omitted because of `Windfury Totem`, which **DOES stack** with oils on Forever!) is an instant red flag.
9. **Wrong Trinket Biomes & Missing Boss Swaps:**
   - Wearing `The Lion Horn of Stormwind [14557]` inside Hyjal or Barrow Deeps (proc rate halved outside Strongholds/Cities!).
   - Missing **`Rune of the Dawn [19812]`** on **Gharalis** (`70%` Top-20) or **Kathris** (`90%` Top-20), or missing **`Exorcism [sp=10314]`** casts on Undead/Demon bosses (`Gharalis`, `Kathris`, `Torment of the Sayaad`)!
   - Missing **`Chained Essence of Eranikus [10455]`** or **`Defender's Grip Stabilizer [272440]`** on AoE cleave fights (`Bandalar`, `Council`, `Elder Tangleclaw`).
10. **Missing `Dragonbreath Chili [sp=15851]`, `Thorns [sp=9910]`, or `Thorium Shield Spike [sp=16624]` on Cleave Bosses:** On `Council of Thorns`, `Bandalar`, and `Elder Tangleclaw`, `Retribution Aura + Thorns + Dragonbreath Chili + Thorium Shield Spike` combine for **`~35%–45%` of total tank DPS** (`722 DPS` combined on `#1` Council!). Missing any of these four on multi-add fights is a massive missed-DPS/threat flag.
11. **Consumable Verification by Exact Spell ID (`sp=`):**
    - Verify **Flask**: `Supreme Power [sp=17628]` or `Titans [sp=17626]` (never flag `Supreme Power` as missing just because the buff name omits "Flask of"!).
    - Verify **Stat Food**: `Well Fed [sp=1249520]` (`+28 SP`) or `Well Fed [sp=1248406]` (Stamina) — do NOT confuse `Well Fed XP Boost [sp=1243969]` with actual stat food!
    - Flag **Elixir Crit Overwrites**: drinking BOTH `Elixir of the Mongoose [sp=17538]` AND `Elixir of the Grizzly [sp=1250986]` wastes one elixir's `+2%` Crit (`R-0054`).
    - Flag zero combat potion / `Oil of Immolation [sp=11350]` / `Demonic Rune` / explosive usage on progression or speedrun kills.
12. **Windfury Totem Eating `Reckoning [sp=1326084]` Stacks & Swing-Reset Misplays:** On Horde/Windfury-group tanks, watch for `Reckoning` stacks disappearing without generating extra MH swings (`Windfury Totem` wipes stored Reckoning stacks without firing them!) and verify `Hammer of Wrath [sp=24239]` / `Oil of Immolation [sp=11350]` / potions are cast immediately *after* MH swings rather than mid-swing.
