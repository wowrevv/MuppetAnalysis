---
title: Weekly Classic+ Forever Top-20 Meta Report (2026-12-30) — Alliance Edition
pillar: meta
faction: Alliance
snapshot_date: 2026-12-30
last_updated: 2026-12-31
sources:
  - wiki/raw/weekly-meta/2026-12-30-zone3002-hyjal-top20.json
  - wiki/raw/weekly-meta/2026-12-30-zone3003-barrow-top20.json
  - wiki/meta/2026-12-31-top200-outliers-and-live-audit.md
  - wiki/mechanics/consumables-and-enchants.md
---

# Weekly Classic+ Forever Top-20 Meta Report — 2026-12-30

> **Snapshot Date:** `2026-12-30` *(Alliance `<Muppets>` Audit & Live-Log Consumable Sync: `2026-12-31`)* · **Patch:** Classic+ Forever `1.60.1+` (Phase 1)  
> **Dataset Scope:** **12,257 Top-20 parses** (`7,280` across 13 bosses in [Hyjal Summit (Zone 3002, 20-Man)](../bosses/hyjal-summit.md) + `4,977` across 9 bosses in [The Barrow Deeps (Zone 3003, 10-Man)](../bosses/barrow-deeps.md)) + **78 Rank `#1` Deep-Dive Audits** across all **28 specs**  
> **Immutable Raw Sources:** [`2026-12-30-zone3002-hyjal-top20.json`](../raw/weekly-meta/2026-12-30-zone3002-hyjal-top20.json) · [`2026-12-30-zone3003-barrow-top20.json`](../raw/weekly-meta/2026-12-30-zone3003-barrow-top20.json) · [Synced Wowsims Forever APLs](../apls/README.md)  
> **Companion Meta & Global Pillars:** [2026-12-31 Top-200 Outliers & 180-Log Live Audit](./2026-12-31-top200-outliers-and-live-audit.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants Reference](../mechanics/consumables-and-enchants.md)

---

## Executive Summary — Five Defining Headlines This Week

1. **The Physical Big Three Rule Both Raids — With a 20m vs. 10m Crown Swap:** Across all 22 Phase 1 bosses, **[Fury Warrior](../classes/warrior-fury.md)** (`1,230.0` Hyjal med / `1,370.4` `#1` avg), **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,229.5` Hyjal / **`1,192.9` `#1` overall Barrow Deeps**), and **[Enhancement Shaman](../classes/shaman-enhancement.md)** (`1,219.6` Hyjal / `1,123.7` Barrow / **`#1` overall Umbrinoth `1,310.1`**) sit in an `S+` tier of their own — `79–160 DPS` ahead of the rest of the field. **Subtlety Rogue** holds the most overall boss median crowns (`11 / 22`), while **Fury Warrior** owns the highest `#1` ceiling in 20-man (`1,370.4` avg).
2. **20-Man Caster Boom vs. 10-Man Melee Compression:** **[Arcane Mage](../classes/mage-arcane.md)** rockets to **`#4` overall DPS in Hyjal Summit (`1,141.0` med, `#1` Caster)** on short burst and AoE (*Bandalar* `1,527.2`, *Council of Thorns* `2,035.2` / `#1` `2,666.4`), then plunges six spots to **`#10` in Barrow Deeps (`986.8`)**, where **[Affliction Warlock](../classes/warlock-affliction.md)** (`992.2`) overtakes it as `#1` Caster and melee specs lock out the top 7 spots (`Sub`, `Fury`, `Enh`, `Assa`, `Arms`, `Feral`, `Combat`).
3. **The `Umbrinoth` (`3488`) Survivability & Viability Cliff (`497 / 560` Slots Filled Worldwide):** Every single one of the first 21 bosses across Hyjal and Barrow Deeps has 100% Top-20 saturation (`560 / 560`). On Barrow Deeps' 8-minute (`7:31–8:28` median) capstone **Umbrinoth**, **63 Top-20 slots remain empty globally**: **[Destruction Warlock](../classes/warlock-destruction.md)** has **`0 / 20`** logged kills worldwide, **[Discipline Priest](../classes/priest-discipline.md)** only `7 / 20`, **[Combat Rogue](../classes/rogue-combat.md)** `8 / 20`, **[Frost Mage](../classes/mage-frost.md)** `8 / 20`, and **[Demonology Warlock](../classes/warlock-demonology.md)** `14 / 20`.
4. **Zone-Locked Trinket Taxes Separate Top-20 From Everyone Else:** **`Heart of Wyrmthalak [item=22321]`** (`3,695 / 12,257` = `30.1%` of all parses; `69.1%` Physical DPS), **`Weakness Analyzer [item=272438]`** (`66.2%` Caster DPS), **`Adaptive Combat Assistant [item=272437]`** (`62.7%` Tanks), and **`Serenity Field [item=272439]`** (`73.1%` Healers) anchor every role. In Hyjal Summit specifically, **Forest/Grassland bonus trinkets** jump to **`61.5%`** on Casters (`15.9%` in Barrow) and **`24.9%`** on Physical (`5.9%` in Barrow), while **Undead slayers (`Rune/Seal of the Dawn`)** hit **`87.8%` Caster / `76.4%` Physical** on *Gharalis* + *Kathris*.
5. **Live Meta Shifts Outpacing Static Guides:** Post-nerf **`Shadow Oil [item=3824]`** (`10s` ICD) is dead on Enhancement/Melee (`3.6–18.1 DPS`); **`Dragonbreath Chili [item=12217 / sp=15851]`** stacks with `Well Fed` and exploded for **`442.5 DPS` (`18.8%`!)** on `#1` Ret Paladin *Council of Thorns*; **`20/31/0` Soul Warding Holy Priest** swept Discipline `22/22`; **`23/28/0` Shock-Prot Paladin** stole `12/22` `#1` tank parses (yet `0/20` on Umbrinoth); **`0/19/32` Lone Wolf Survival** + `0/20/31` swept `13/13` Hyjal `#1`s; and World `#1` Hyjal speedruns (`46:24`) pre-clear `~9.0m` trash HP before engaging Boss #1 (*Old Gloomlurker*).

---

## 1. Master 28-Spec Tier & Power Ranking Tables

All averages below are computed directly across the **13 bosses of Hyjal Summit (`n=7,280`)** and the **9 bosses of The Barrow Deeps (`n=4,977`)** (`Destruction Warlock` averages `8` Barrow bosses due to `0` Umbrinoth kills). Tiers reflect combined 20-man + 10-man Top-20 Median strength, `#1` ceiling, and endurance reliability.

### 1A. All 20 DPS Specs — Side-by-Side Hyjal Summit (20m) vs. The Barrow Deeps (10m)

| Tier | H Rank / B Rank | Spec | Role | Top Talent Split (Combined `n`) | Hyjal Top-20 Med | Hyjal `#1` Avg | Barrow Top-20 Med | Barrow `#1` Avg | Best Boss (Hyjal / Barrow) | Worst Boss (Hyjal / Barrow) |
| :-: | :-: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **S+** | `#1` / `#2` | **[Fury Warrior](../classes/warrior-fury.md)** | Phys | `18/33/0` (`88.0%`, `n=440`) | **`1,230.0`** | **`1,370.4`** | `1,141.1` | `1,279.7` | Bandalar (`1,509.3`) / Well (`1,672.2`) | Gharalis (`967.5`) / Sonya (`742.0`) |
| **S+** | `#2` / `#1` | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | Phys | `12/8/31` (`54.8%`) · `13/7/31` (`37.5%`) | `1,229.5` | `1,296.4` | **`1,192.9`** | **`1,300.6`** | Nythus (`1,411.1`) / Well (`1,713.9`) | Battalion (`995.2`) / Sonya (`858.1`) |
| **S+** | `#3` / `#3` | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | Phys | `17/33/1` (`32.3%`) · `17/32/2` (`31.6%`) | `1,219.6` | `1,347.1` | `1,123.7` | `1,257.3` | Council (`1,920.2`) / Well (`1,472.5`) | Battalion (`992.7`) / Sonya (`759.9`) |
| **S** | `#4` / `#10` | **[Arcane Mage](../classes/mage-arcane.md)** | Caster | `32/16/3` (`98.9%`, `n=440`) | **`1,141.0`** | `1,285.6` | `986.8` | `1,163.9` | Council (`2,035.2`) / Well (`1,323.0`) | Battalion (`898.2`) / Sonya (`683.7`) |
| **S** | `#5` / `#5` | **[Arms Warrior](../classes/warrior-arms.md)** | Phys | `32/18/1` (`80.9%`, `n=440`) | `1,131.3` | `1,286.3` | `1,038.2` | `1,224.6` | Nythus (`1,371.4`) / Well (`1,443.6`) | Gharalis (`909.2`) / Del'lynar (`763.3`) |
| **S** | `#6` / `#8` | **[Affliction Warlock](../classes/warlock-affliction.md)** | Caster | `35/11/5` (`96.4%`, `n=440`) | `1,112.3` | `1,217.4` | **`992.2`** | `1,086.9` | Council (`1,530.5`) / Well (`1,215.0`) | Battalion (`896.6`) / Sonya (`735.3`) |
| **A+** | `#7` / `#11` | **[Retribution Paladin](../classes/paladin-retribution.md)** | Phys | `12/8/31` (`88.2%`, `n=440`) | `1,104.4` | `1,245.2` | `986.7` | `1,102.4` | Council (`1,594.5`) / Well (`1,278.7`) | Ala'ro (`911.2`) / Del'lynar (`714.3`) |
| **A+** | `#8` / `#4` | **[Assassination Rogue](../classes/rogue-assassination.md)** | Phys | `31/19/1` (`79.1%`, `n=440`) | `1,098.0` | `1,192.0` | `1,074.5` | `1,191.8` | Nythus (`1,328.6`) / **Well (`1,926.4`)** | Ala'ro (`895.2`) / Sonya (`797.5`) |
| **A+** | `#9` / `#9` | **[Marksmanship Hunter](../classes/hunter-marksmanship.md)** | Phys | `5/41/5` (`73.4%`, `n=440`) | `1,086.3` | `1,182.5` | `989.8` | `1,132.8` | Council (`1,388.6`) / Well (`1,362.9`) | Battalion (`899.7`) / Sonya (`697.3`) |
| **A+** | `#10` / `#13` | **[Survival Hunter](../classes/hunter-survival.md)** | Phys | `0/20/31` (`41.1%`) · `0/19/32` (`16.8%`) | `1,068.1` | `1,226.0` | `957.3` | `1,145.7` | Council (`1,414.6`) / Well (`1,253.6`) | Gharalis (`852.4`) / Sonya (`670.3`) |
| **A** | `#11` / `#6` | **[Feral Druid](../classes/druid-feral.md)** | Phys | `9/32/10` (`59.1%`) · `8/33/10` (`39.1%`) | `1,064.5` | `1,145.6` | `1,025.0` | `1,172.0` | Nythus (`1,258.8`) / Well (`1,721.8`) | Ala'ro (`856.6`) / Sonya (`728.8`) |
| **A** | `#12` / `#7` | **[Combat Rogue](../classes/rogue-combat.md)** | Phys | `21/30/0` (`80.1%`, `n=428`) | `1,059.1` | `1,161.4` | `1,002.3` | `1,155.1` | Nythus (`1,252.2`) / Well (`1,688.9`) | Ala'ro (`869.2`) / Sonya (`754.0`) |
| **A** | `#13` / `#12` | **[Elemental Shaman](../classes/shaman-elemental.md)** | Caster | `32/11/8` (`70.2%`, `n=440`) | `1,047.3` | `1,144.6` | `959.8` | `1,072.4` | Council (`1,635.4`) / Well (`1,456.7`) | Gharalis (`822.1`) / Sonya (`607.3`) |
| **B+** | `#14` / `#14` | **[Fire Mage](../classes/mage-fire.md)** | Caster | `17/31/3` (`76.4%`, `n=440`) | `1,029.6` | `1,153.9` | `921.8` | `1,044.1` | Council (`1,543.3`) / Well (`1,301.5`) | Battalion (`818.8`) / Sonya (`650.6`) |
| **B+** | `#15` / `#15` | **[Beast Mastery Hunter](../classes/hunter-beast-mastery.md)** | Phys | `31/20/0` (`98.9%`, `n=440`) | `1,019.6` | `1,152.0` | `912.8` | `1,075.0` | Council (`1,210.7`) / Well (`1,285.7`) | Ala'ro (`858.9`) / Sonya (`666.2`) |
| **B** | `#16` / `#18` | **[Balance Druid](../classes/druid-balance.md)** | Caster | `36/0/15` (`56.6%`, `n=440`) | `999.0` | `1,101.8` | `884.7` | `955.8` | Council (`1,782.2`) / Well (`1,334.1`) | Battalion (`821.0`) / Sonya (`617.9`) |
| **B** | `#17` / `#16` | **[Demonology Warlock](../classes/warlock-demonology.md)** | Caster | `2/31/18` (`97.2%`, `n=434`) | `985.0` | `1,100.4` | `902.9` | `1,014.8` | Council (`1,577.8`) / Well (`1,497.3`) | Battalion (`756.2`) / Sonya (`609.1`) |
| **B** | `#18` / `#17` | **[Shadow Priest](../classes/priest-shadow.md)** | Caster | `14/3/34` (`63.4%`, `n=440`) | `957.2` | `1,020.5` | `892.5` | `964.9` | Council (`1,152.0`) / Well (`1,108.0`) | Gharalis (`840.1`) / Sonya (`657.2`) |
| **C** | `#19` / `#19` | **[Destruction Warlock](../classes/warlock-destruction.md)** | Caster | `7/11/33` (`63.3%`, `n=420`*) | `923.5` | `1,052.6` | `846.2`* | `961.8`* | Council (`1,594.4`) / Well (`1,342.8`) | Battalion (`712.2`) / Sonya (`592.5`) |
| **C** | `#20` / `#20` | **[Frost Mage](../classes/mage-frost.md)** | Caster | `18/0/33` (`69.6%`, `n=428`) | `840.5` | `1,001.5` | `705.0` | `884.2` | **Council (`1,689.6`)** / Well (`964.1`) | Battalion (`674.9`) / Sonya (`526.1`) |

*\*Destruction Warlock recorded `0` public kills on Umbrinoth (`n=160` across 8 Barrow Deeps bosses).*

### 1B. All 3 Tank Specs — DPS / Threat Output Rankings

| Tier | H Rank / B Rank | Spec | Top Talent Splits (Combined `n=440` each) | Hyjal Top-20 Med | Hyjal `#1` Avg | Barrow Top-20 Med | Barrow `#1` Avg | Boss Med Wins (H / B) | Best Boss (Hyjal / Barrow) | Worst Boss (Hyjal / Barrow) |
| :-: | :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **S** | `#1` / `#1` | **[Guardian Druid](../classes/druid-guardian.md)** | `9/32/10` (`70.9%`) · `8/33/10` (`25.9%`) | **`776.5`** | **`909.8`** | **`734.8`** | **`871.0`** | **`10/13`** / **`5/9`** | Nythus (`910.8`) / Well (`1,077.3`) | Ala'ro (`606.5`) / Sonya (`538.5`) |
| **A+** | `#2` / `#3` | **[Protection Paladin](../classes/paladin-protection.md)** | `0/35/16` (`47.0%`) · `23/28/0` (`28.6%`) | `679.0` | `814.7` | `643.8` | `840.6` | `1/13` / `2/9` | **Council (`1,457.2`)** / **Tangleclaw (`1,016.0`)** | Wild King (`532.6`) / Sonya (`339.1`) |
| **A** | `#3` / `#2` | **[Protection Warrior](../classes/warrior-protection.md)** | `3/16/32` (`29.5%`) · `4/15/32` (`19.8%`) · `1/18/32` (`18.0%`) | `677.5` | `793.2` | `677.0` | `794.2` | `2/13` / `2/9` | Bandalar (`882.3`) / Well (`961.9`) | Ala'ro (`552.3`) / Sonya (`389.0`) |

> **Tank Role Read:** **Guardian Druid** wins `15 / 22` tank DPS medians overall (`+97.5` to `+99.0` DPS ahead of Paladin/Warrior in Hyjal) via cat-weaving hybrid `9/32/10` builds. **Protection Paladin** is the undisputed AoE/endurance monster — smashing Council (`1,457.2` med / `1,683.0` `#1`, beating Guardian by `+610 DPS`), Elder Tangleclaw (`1,016.0` / `1,502.0`), and **Umbrinoth** (`743.1` / `902.0`, `#1` Tank!). **Protection Warrior** wins Bandalar (`882.3`), Old Gloomlurker (`826.4` / `995.4`), Khalith (`741.7` / `889.4`), and Torment (`845.0` / `1,005.4`) while remaining the premier solo-tank progression anchor.

### 1C. All 5 Healer Specs — Effective HPS Rankings

| Tier | H Rank / B Rank | Spec | Top Talent Splits | Hyjal Top-20 Med | Hyjal `#1` Avg | Barrow Top-20 Med | Barrow `#1` Avg | Boss Med Wins (H / B) | Best Boss (Hyjal / Barrow) | Worst Boss (Hyjal / Barrow) |
| :-: | :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **S+** | `#1` / `#1` | **[Restoration Druid](../classes/druid-restoration.md)** | `11/0/40` (`42.7%`) · `13/0/38` (`31.6%`) | **`1,175.5`** | **`1,355.4`** | **`1,172.0`** | **`1,322.2`** | **`12/13`** / **`9/9`** | Gloomlurker (`1,420.8`) / Well (`1,727.7`) | Sylvestris (`984.2`) / Del'lynar (`917.4`) |
| **S** | `#2` / `#2` | **[Holy Priest](../classes/priest-holy.md)** | **`20/31/0` (`51.8%`)** · `17/34/0` (`29.3%`) | `1,062.8` | `1,279.7` | `1,087.7` | `1,209.1` | `1/13` / `0/9` *(4 `#1`s)* | Gloomlurker (`1,273.7`) / Well (`1,695.5`) | Decay (`924.8`) / Del'lynar (`861.3`) |
| **A** | `#3` / `#4` | **[Restoration Shaman](../classes/shaman-restoration.md)** | `0/10/41` (`78.9%`) · `0/17/34` (`18.0%`) | `884.8` | `1,043.2` | `881.6` | `1,037.5` | `0/13` / `0/9` | Ala'ro (`1,027.8`) / Well (`1,501.0`) | Wild King (`716.0`) / Del'lynar (`680.7`) |
| **A** | `#4` / `#3` | **[Holy Paladin](../classes/paladin-holy.md)** | `31/7/13` (`49.8%`) · `32/7/12` (`13.2%`) | `820.2` | `954.5` | `919.4` | `1,091.4` | `0/13` / `0/9` | Ala'ro (`1,049.1`) / Well (`1,434.0`) | Wild King (`657.2`) / Sonya (`724.4`) |
| **B** | `#5` / `#5` | **[Discipline Priest](../classes/priest-discipline.md)** | `31/20/0` (`90.9%`, `n=427`) | `785.4` | `913.4` | `816.4` | `993.3` | `0/13` / `0/9` | Gloomlurker (`925.3`) / Well (`1,282.2`) | Decay (`687.3`) / **Umbrinoth (`660.7`)** |

> **Healer Role Read:** **Restoration Druid** sweeps **`21 / 22`** boss HPS medians (`Sylvestris` is the sole exception, where Holy Priest edges it `986.9` vs. `984.2`), while **Holy Priest** claims `4 / 22` `#1` Max ceilings (*Battalion* `1,327.3`, *Nythus* `1,415.9`, *Wild King* `1,413.3`, *Del'lynar* `1,031.7`). Notice **Holy Paladin** gains `+99.2` HPS moving from 20-man to 10-man (`820.2` → `919.4`), overtaking Restoration Shaman (`881.6`) in 10-man tank-triage density.

### 1D. Boss-by-Boss Overall `#1` DPS Spec Crown Map (All 22 Bosses)

| Zone | Boss | `#1` Top-20 Median Spec (DPS) | `#2` Median Spec (DPS) | Overall `#1` World Parse Record (Player / Spec) |
| :--- | :--- | :--- | :--- | :--- |
| Hyjal | **Bandalar, Summit Guardian** (`3337`) | **[Arcane Mage](../classes/mage-arcane.md)** (`1,527.2`) | Fury (`1,509.3`) | **`1,822.0`** — *Yurii Mage* (Arcane) · *#2 Imlomu Warr* Fury `1,808.5` |
| Hyjal | **Ancient of Decay** (`3344`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,315.7`) | Fury (`1,245.1`) | **`1,404.8`** — *Established Vl* (Sub) · *#2 Ahlaundoh Skelf* Fury `1,379.3` |
| Hyjal | **Time-Lost Battalion** (`3339`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`995.2`) | Enh (`992.7`) | **`1,133.9`** — *Sopado One* (Fury) · *#2 Zsp Sheeni* Arms `1,064.1` |
| Hyjal | **Sylvestris and Stormwraith** (`3340`) | **[Fury Warrior](../classes/warrior-fury.md)** (`1,259.3`) | Sub (`1,249.0`) | **`1,436.6`** — *Mn Mn* (Fury) · *#2 Ahl Aundoh* Arms `1,400.7` |
| Hyjal | **Priestess of the Eclipse** (`3341`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,325.4`) | Fury (`1,256.5`) | **`1,458.1`** — *Sopado One* (Fury) · *#2 Cron Ics* Sub `1,416.2` |
| Hyjal | **The Restoration of Ala'ro** (`3342`) | **[Fury Warrior](../classes/warrior-fury.md)** (`1,028.7`) | Sub (`1,015.8`) | **`1,238.9`** — *Walter Burn* (**Survival `0/19/32`**!) · *#2 Dx Xdd* Ele `1,122.2` |
| Hyjal | **Tracker Stillwind** (`3343`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,236.1`) | Fury (`1,098.1`) | **`1,293.6`** — *Apoc Il* (Sub) · *#2 Dang Yo* Arms `1,261.2` |
| Hyjal | **Old Gloomlurker** (`3338`) | **[Fury Warrior](../classes/warrior-fury.md)** (`1,478.0`) | Enh (`1,344.7`) | **`1,624.7`** — *Light User* (Fury) · *#2 Kasler Jasler* Enh `1,536.8` |
| Hyjal | **Gharalis the Abyssal** (`3345`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,079.8`) | Enh (`995.9`) | **`1,159.6`** — *Apoc Il* (Sub) · *#2 Poktimus Prime* Assa `1,106.9` |
| Hyjal | **Kathris the Haunted** (`3346`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,244.8`) | Fury (`1,195.2`) | **`1,339.6`** — *Apoc Il* (Sub) · *#2 Wowthats Alotofdam* Fury `1,254.3` |
| Hyjal | **Council of Thorns** (`3347`) | **[Arcane Mage](../classes/mage-arcane.md)** (`2,035.2`) | Enh (`1,920.2`) | **`2,666.4`** — *Texas Holdems* (Arcane) · *#2 Crosis Purger* Enh `2,644.1` |
| Hyjal | **Nythus the Dreambound** (`3348`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,411.1`) | Enh (`1,399.9`) | **`1,615.2`** — *Bousif Rage* (Fury) · *#2 Shoop Shanghai* Arms `1,569.7` |
| Hyjal | **The Wild King** (`3349`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,286.8`) | Fury (`1,174.9`) | **`1,362.9`** — *Noddle Xd* (Sub) · *#2 Liora Sch* Fury `1,281.8` |
| Barrow | **Well of Sorrow** (`3483`) | **[Assassination Rogue](../classes/rogue-assassination.md)** (`1,926.4`) | Feral (`1,721.8`) | **`2,142.9`** — *Krølbøl Jr* (Assa) · *#2 Teo Fang* Feral `2,000.5` |
| Barrow | **Khalith the Dreadspinner** (`3489`) | **[Fury Warrior](../classes/warrior-fury.md)** (`1,202.9`) | Sub (`1,180.5`) | **`1,402.5`** — *Maerka Madhara* (Fury) · *#2 Throne Sandeepsalot* Sub `1,314.0` |
| Barrow | **Amethrax** (`3484`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,166.0`) | Fury (`1,055.7`) | **`1,278.8`** — *Mighty One* (Sub) · *#2 Un Likely* Arms `1,162.6` |
| Barrow | **Elder Tangleclaw** (`3486`) | **[Enhancement Shaman](../classes/shaman-enhancement.md)** (`1,434.2`) | Fury (`1,243.1`) | **`1,744.5`** — *Peew Peew* (Arcane) · *#2 Kluri Fix* Enh `1,699.9` |
| Barrow | **Chillhowl** (`3491`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,280.1`) | Fury (`1,169.5`) | **`1,402.2`** — *Sqwurrell Femboy* (Sub) · *#2 Kharu Worldbreaker* Fury `1,317.0` |
| Barrow | **Torment of the Sayaad** (`3485`) | **[Fury Warrior](../classes/warrior-fury.md)** (`1,242.2`) | Sub (`1,193.8`) | **`1,405.4`** — *Jelõrd Wrath* (**Arms**!) · *#2 Tarcin Protfury* Fury `1,325.9` |
| Barrow | **Del'lynar Songwood** (`3487`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`959.3`) | Assa (`834.8`) | **`1,001.8`** — *Stynkfist Prime* (Sub) · *#2 Po Ot* Feral `943.3` |
| Barrow | **Sonya Darkhallow** (`3490`) | **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`858.1`) | Assa (`797.5`) | **`897.2`** — *Nameless One* (Sub) · *#2 Taykee Fdnu* Assa `861.1` |
| Barrow | **Umbrinoth** (`3488`) | **[Enhancement Shaman](../classes/shaman-enhancement.md)** (`1,310.1`) | Sub (`1,171.1`) | **`1,523.1`** — *Bositer Lootweaver* (Enh) · *#2 Demolish Mage* Arcane `1,334.5` |

---

## 2. Within-Class Spec Winners (Head-to-Head Across All 22 Bosses)

### Warrior DPS: [Fury](../classes/warrior-fury.md) vs. [Arms](../classes/warrior-arms.md)
- **Clear Overall Winner: Fury (`18/33/0` DW, `387/440 = 88.0%`).** Fury sweeps **`13 / 13`** Hyjal medians (`1,230.0` vs. `1,131.3`, **`+98.7 DPS`**) and **`8 / 9`** Barrow Deeps medians (`1,141.1` vs. `1,038.2`, **`+102.9 DPS`**). Dual-wielding is functionally mandatory (`99.5%` DW; only `2/440` `20/31/0` 2H Fury exist in Top-20).
- **Where Arms (`32/18/1`, `356/440 = 80.9%`) Fights Back:** Despite trailing by `~100 DPS` in median, Arms captures **`5 / 22` `#1` Max crowns** — *Tracker Stillwind* (`1,261.2`), *Amethrax* (`1,162.6`), *Torment of the Sayaad* (`1,405.4` — **#1 overall DPS spec on Torment** via `Sweeping Strikes`!), *Sonya Darkhallow* (`809.9`, also beating Fury's median `765.9` vs. `742.0` due to downtime/bleed scaling!), and *Umbrinoth* (`1,199.1`). If locked to a 2H weapon or bringing a second Warrior for `Blood Frenzy` / `Sweeping Strikes` cleave, play Arms (`../apls/warrior/dps/arms.apl.json`); otherwise play DW `18/33/0` Fury (`../apls/warrior/dps/fury.apl.json`).

### Rogue: [Subtlety](../classes/rogue-subtlety.md) vs. [Assassination](../classes/rogue-assassination.md) vs. [Combat](../classes/rogue-combat.md)
- **Clear Overall Winner: Subtlety (`12/8/31` `54.8%` / `13/7/31` `37.5%`).** Subtlety sweeps **`13 / 13`** Hyjal medians (`1,229.5` vs. Assa `1,098.0` **`+131.5`** vs. Combat `1,059.1` **`+170.4`**) and **`8 / 9`** Barrow medians (`1,192.9`, `#1` DPS spec in 10-man!) while feeding `Hemorrhage` charges raid-wide. Classic+ Forever's `Death Mark` + `Boot Knife` + in-combat critting `Garrote`/`Rupture` loop renders `Hemo Seal Fate` (`28/2/21`) completely extinct (`0 / 440` Top-20 parses!).
- **Runner-Up & Collapse:** **Assassination** (`31/19/1`, `79.1%`) is the clear `#2` Rogue spec (`+38.9` Hyjal / `+72.2` Barrow ahead of Combat), detonating **Well of Sorrow** (`1,926.4` med / **`2,142.9` `#1` — highest Barrow parse of any spec!**) and sniping `#1` on *Time-Lost Battalion* (`1,035.1`). **Combat** (`21/30/0`, `80.1%`) is strictly `#3` (`0 / 22` boss wins) and drops to `8 / 20` on Umbrinoth (`843.6` vs. Sub `1,171.1`).

### Mage: [Arcane](../classes/mage-arcane.md) vs. [Fire](../classes/mage-fire.md) vs. [Frost](../classes/mage-frost.md)
- **Clear Overall Winner: Arcane (`32/16/3`, `435/440 = 98.9%`).** Arcane posts an immaculate **`22 / 22` (`100%`)** Top-20 median sweep over both Fire and Frost (`+111.4` over Fire / `+300.5` over Frost in Hyjal; `+65.0` / `+281.8` in Barrow), ranking `#1` overall DPS on *Bandalar* (`1,527.2`/`1,822.0`) and *Council of Thorns* (`2,035.2`/`2,666.4`). Its `32/16/3` build (`../apls/mage/dps/arcane.apl.json`) is tied with BM Hunter for the most solved talent tree on the server.
- **Fire's Single-Target Burn Snipes & Frost's Lone Niche:** **Fire** (`17/31/3` `76.4%`, `16/32/3` `15.7%`, plus rising `15/33/3` `Accelerant` Fireball + `Arcane Blast`/`Missile Barrage` hybrids) wins **`3 / 22` `#1` Max ceilings** on long ST burns where Arcane's mana ceiling pinches (*The Wild King* `1,036.8`, *Chillhowl* `1,169.0`, *Sonya* `724.3`). **Frost** (`18/0/33`, `69.6%`) finishes `#20 / 20` overall (`8/20` on Umbrinoth), with one glorious exception: **Council of Thorns** (`1,689.6` med beating Fire's `1,543.3`; `#1` `2,530.4` — see Section 4.4).

### Warlock: [Affliction](../classes/warlock-affliction.md) vs. [Demonology](../classes/warlock-demonology.md) vs. [Destruction](../classes/warlock-destruction.md)
- **Clear Overall Winner: Affliction (`35/11/5`, `424/440 = 96.4%`).** Affliction dominates **`20 / 22`** boss medians and **`20 / 22`** `#1` Max crowns (`1,112.3` Hyjal = `#2` Caster; `992.2` Barrow = **`#1` Caster in 10-man!**), running `+127.3` ahead of Demo and `+188.8` ahead of Destro in Hyjal via `Pandemic` critting DoTs + full 6-tick `Wrack [sp=1316697]` (`../apls/warlock/dps/aff_wrack.apl.json`) + `Demonic Sacrifice` (Succubus `+15%` Shadow).
- **The Two Exceptions & The Destro Cliff:** **Destruction** (`7/11/33`, `63.3%`) edges Affliction on *Council of Thorns* (`1,594.4` med / `1,818.9` `#1` vs. Aff `1,530.5` / `1,814.0`), then records **`0 / 20` kills on Umbrinoth**. **Demonology** (`2/31/18`, `97.2%`) dominates *Well of Sorrow* (`1,497.3` med / `1,617.9` `#1` vs. Aff `1,215.0`) before slipping to `14 / 20` on Umbrinoth (`854.3`).

### Hunter: [Marksmanship](../classes/hunter-marksmanship.md) vs. [Survival](../classes/hunter-survival.md) vs. [Beast Mastery](../classes/hunter-beast-mastery.md)
- **Tightest Three-Way Split in Classic+ Forever:**
  - **Median Winner — [Marksmanship](../classes/hunter-marksmanship.md) (`5/41/5` Lone Wolf `73.4%`, `7/39/5` `13.2%`, `16/32/3` Pet+Hawk `10.0%`):** Wins **`16 / 22`** Hunter medians (`9/13` Hyjal `1,086.3`; `7/9` Barrow `989.8`), bringing unmatched single-target consistency and effortless `Trueshot Aura [sp=20906]` uptime (`../apls/hunter/dps/build_mm.siml`).
  - **Peak-Ceiling Winner — [Survival](../classes/hunter-survival.md) (`0/20/31` `41.1%` + `0/19/32` `16.8%` Lone Wolf 2H Weaving vs. `16/x/x` DW Pet):** Wins **`10 / 22` `#1` Max Hunter crowns** (`1,226.0` Hyjal `#1` avg beats MM's `1,182.5` by **`+43.5 DPS`**!) and `6 / 22` medians (*Bandalar* `1,284.9`, *Gloomlurker* `1,133.9`, *Council* `1,414.6` / `#1` `1,602.4`, *Nythus* `1,217.1`, *Tangleclaw* `1,086.1`, *Umbrinoth* `964.5`), including **`#1` overall DPS of ALL 28 specs on Ala'ro (`1,238.9` by `Walter Burn`, `0/19/32`)**!
  - **Movement Sniper — [Beast Mastery](../classes/hunter-beast-mastery.md) (`31/20/0`, `435/440 = 98.9%`):** Trails in overall median (`1,019.6` / `912.8`), yet steals **`4 / 22` `#1` Max crowns** on split-target/movement bosses (*Battalion* `973.1`, *Kathris* `1,189.6`, *Chillhowl* `1,196.6`, *Del'lynar* `908.2`).

### Paladin: [Protection `0/35/16` vs. `23/28/0`](../classes/paladin-protection.md) · [Retribution](../classes/paladin-retribution.md) · [Holy](../classes/paladin-holy.md)
- **The Prot Paladin Civil War (`0/35/16` Shieldsworn vs. `23/28/0` Shock-Prot):**
  - **`0/35/16` (`207 / 440 = 47.0%`; `117` Hyjal / `90` Barrow)** is the durability, AoE, and marathon standard — owning `17/20` on *Council* (`1,457.2` med / `1,683.0` `#1` — `#1` Tank by `+610 DPS`), `16/20` on *Umbrinoth* (`743.1` med / `902.0` `#1` — `#1` Tank!), `14/20` on *Ala'ro*, `13/20` on *Tangleclaw* (`1,016.0` / `1,502.0`) & *Sonya*, and `12/20` on *Wild King*.
  - **`23/28/0` Shock-Prot (`126 / 440 = 28.6%`; `83` Hyjal / `43` Barrow)** is the single-target threat/parse rocket — winning **`12 / 22` (`54.5%`) of all Rank `#1` Prot Paladin parses** (`7/13` Hyjal: *Decay*, *Sylvestris*, *Priestess* `776.6`, *Stillwind* `759.1`, *Gharalis*, *Kathris*, *Nythus*; `5/9` Barrow: *Khalith* `814.9`, *Amethrax*, *Chillhowl*, *Torment* `998.8`, *Sonya* `409.9`) via `20-yd Holy Shock [sp=20930]` + `Divine Favor` + `Consecrated Ground (+10%)`. **Hard ceiling:** **`0 / 20` on Umbrinoth** and `1 / 20` on Council — swap back to `0/35/16` (`Shieldsworn` Spell Block + mana sustain) on 4–8 min magic/AoE fights!
- **Retribution & Holy:** **Retribution** is overwhelmingly `12/8/31` Unsealed Wrath (`388/440 = 88.2%`, `96%` including `14/6/31` & `13/7/31` variants; `23/0/28` Shockadin is only `3.6%`, though it sniped `#1` Tangleclaw `1,428.1`). **Holy** centers on `31/7/13` (`49.8%`) and shines brightest in 10-man Barrow Deeps (`919.4` HPS, `#3` Healer).

### Priest: [Holy](../classes/priest-holy.md) vs. [Discipline](../classes/priest-discipline.md) (and [Shadow](../classes/priest-shadow.md))
- **Unanimous Throughput Winner: Holy Priest (`20/31/0` `51.8%` / `17/34/0` `29.3%`).** Holy beats Discipline on **`22 / 22` (`100%`)** bosses in BOTH Top-20 Median and `#1` Max: **`+277.4 HPS`** in Hyjal (`1,062.8` vs. `785.4`) and **`+271.3 HPS`** in Barrow Deeps (`1,087.7` vs. `816.4`). The catalyst is **`20/31/0` Soul Warding Holy** (`18 / 22` `#1` Holy parses!), capturing Disc's `0s`-CD `Power Word: Shield [sp=10901]` while retaining `Prayer of Mending [sp=1313381]`, `Spiritual Guidance`, and critting `Renew`.
- **Discipline's True Role (`31/20/0`, `90.9%`):** Discipline (`../apls/priest/healer/disc_testing.apl.json`) drops to `7 / 20` on Umbrinoth (`660.7` HPS) because raw throughput lags Holy/Resto Druid. Bring at most **one** Discipline Priest in 20-man specifically for dual-target `Power Infusion [sp=10060]` (`+20%` Spell Damage & Healing to BOTH target and Priest) + `5–6s` tank re-shielding (`Renewed Hope [sp=425280]` shortens `Weakened Soul` by `-5s` on every heal cast, not just crits!). **Shadow** (`14/3/34`, `63.4%`) sits `#18` Hyjal / `#17` Barrow (`957.2` / `892.5`) as a high-value mana/healing utility slot.

### Shaman & Druid Multi-Spec Checks
- **Shaman DPS ([Enhancement](../classes/shaman-enhancement.md) vs. [Elemental](../classes/shaman-elemental.md)):** Enhancement sweeps **`22 / 22`** medians (`+172.3` Hyjal: `1,219.6` vs. `1,047.3`; `+163.9` Barrow: `1,123.7` vs. `959.8`) and owns Umbrinoth (`1,310.1` / `1,523.1`). Elemental (`32/11/8`, `70.2%`) still steals `2 / 22` `#1` Max wins (*Ala'ro* `1,122.2` and *Well of Sorrow* `1,608.2`) and ranks `#3` Caster in Hyjal (`#2` on *Council* `1,635.4` / `1,820.3`).
- **Druid DPS ([Feral](../classes/druid-feral.md) vs. [Balance](../classes/druid-balance.md)):** Feral (`9/32/10` `59.1%` / `8/33/10` `39.1%`) wins **`20 / 22`** medians (`+65.5` Hyjal; `+140.3` Barrow, jumping to `#6` overall DPS in 10-man!). Balance (`36/0/15`, `56.6%`) dominates the two heavy-AoE Hyjal fights via `Hurricane` — *Bandalar* (`1,246.3` / `1,461.0`) and *Council of Thorns* (`1,782.2` / `2,081.4` — `#3` overall DPS spec on Council!).

---

## 3. Cross-Class Top-20 Trinket & Gear Meta Leaders (All 12,257 Parses)

### 3A. Server-Wide Top Alliance-Usable Trinkets (All 28 Specs, `n = 12,257`)

| Rank | Trinket | Item ID | Total Equips | % of All 12,257 Parses | Primary Role(s) |
| :-: | :--- | :---: | :---: | :---: | :--- |
| **1** | **Heart of Wyrmthalak** | `[item=22321]` | **`3,695`** | **`30.1%`** | Physical DPS (`69.1%`) · Tanks (`27.3%`) |
| **2** | **Weakness Analyzer** | `[item=272438]` | **`2,624`** | **`21.4%`** | Caster DPS (`66.2%`) |
| **3** | **Blackhand's Breadth** | `[item=13965]` | **`2,510`** | **`20.5%`** | Physical DPS (`47.0%`) · Tanks (`18.2%`) |
| **4** | **Serenity Field** | `[item=272439]` | **`1,598`** | **`13.0%`** | Healers (`73.1%` — highest role lock in game!) |
| **5** | **Eye of the Beast** | `[item=13968]` | **`1,017`** | **`8.3%`** | Caster DPS (`24.7%`, `32.7%` Barrow) |
| **6** | **Adaptive Combat Assistant** | `[item=272437]` | **`972`** | **`7.9%`** | Tanks (`62.7%`) · Physical DPS (`3.0%`) |
| **7** | **Darkmoon Card: Maelstrom** | `[item=19289]` | **`926`** | **`7.6%`** | Physical DPS (`18.3%`, fast DW/Enh/Sub) |
| **8** | **Cleansed Vilebranch Icon** *(Alliance Hinterlands)* | `[item=270276]` | **`889`** | **`7.3%`** *(slot `16.4%`)* | Caster DPS (`61.5%` Hyjal Forest-slot share) · Prot Pal · Healers |
| **9** | **Draconic Infused Emblem** | `[item=22268]` | **`735`** | **`6.0%`** | Caster DPS (`18.1%`, Arcane/Frost burst king) |

### 3B. Role-by-Role Top-20 Trinket Leaders (Hyjal 20m vs. Barrow Deeps 10m)

#### Physical DPS (`n = 4,828` parses: `2,860` Hyjal · `1,968` Barrow · `242` `#1` slots)

| Rank | Trinket (`[item=ID]`) | Combined (`%`) | Hyjal (`%`) | Barrow (`%`) | `#1` Parses | Meta Read |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | **Heart of Wyrmthalak** `[item=22321]` | **`3,335` (`69.1%`)** | `1,849` (`64.7%`) | **`1,486` (`75.5%`)** | **`157 / 242`** | Universal physical BiS despite post-nerf `SPCoef=0` (`1.95 PPM`, `12–34 DPS` passive). |
| **2** | **Blackhand's Breadth** `[item=13965]` | **`2,268` (`47.0%`)** | `1,288` (`45.0%`) | `980` (`49.8%`) | **`116 / 242`** | `2%` Crit + shared 20s enemy debuff `[sp=1318944]` — **must stagger in 20-man**! |
| **3** | **Darkmoon Card: Maelstrom** `[item=19289]` | `883` (`18.3%`) | `451` (`15.8%`) | `432` (`22.0%`) | `47 / 242` | Strongest on fast DW/Windfury procs (Fury, Rogue, DW SV, Enh AoE). |
| **4** | **Hand of Justice** `[item=11815]` | `487` (`10.1%`) | `250` (`8.7%`) | `237` (`12.0%`) | `16 / 242` | Budget/ST fallback when Forest & Undead bonuses are inactive. |
| **5** | **Cleansed Vilebranch Medallion** `[item=270275]` | `411` (`8.5%`) | **`358` (`12.5%`)** | `53` (`2.7%`) | `28 / 242` | **Alliance Forest/Grassland 3× bonus in Hyjal** (server-wide Forest-slot share = **`24.9%` Hyjal vs. `5.9%` Barrow**); massive `#1` share in Hyjal! |
| **6** | **Royal Seal of Eldre'Thalas** `[item=18465]` | `397` (`8.2%`) | `269` (`9.4%`) | `128` (`6.5%`) | `27 / 242` | Rogue class trinket (+Demon/endurance swaps on *Sonya* / *Umbrinoth*). |
| **7** | **Seal of the Dawn** `[item=13209]` | `347` (`7.2%`) | **`342` (`12.0%`)** | `5` (`0.3%`) | `19 / 242` | **Mandatory Hyjal Undead swap:** **`336 / 440` (`76.4%`!)** on *Gharalis* + *Kathris*! |
| **8** | **Gnomish Battle Chicken** `[item=10725]` | `195` (`4.0%`) | `130` (`4.5%`) | `65` (`3.3%`) | `15 / 242` | Speedrun / parse-party `+5%` melee haste squawk steroid (`Fury`/`Rogue`). |
| **9** | **Chained Essence of Eranikus** `[item=10455]` | `118` (`2.4%`) | `69` (`2.4%`) | `49` (`2.5%`) | `10 / 242` | High-leverage AoE swap (*Bandalar*, *Council*, *Tangleclaw*, *Umbrinoth*!). |

#### Caster DPS (`n = 3,922` parses: `2,340` Hyjal · `1,582` Barrow · `197` `#1` slots)

| Rank | Trinket (`[item=ID]`) | Combined (`%`) | Hyjal (`%`) | Barrow (`%`) | `#1` Parses | Meta Read |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | **Weakness Analyzer** `[item=272438]` | **`2,597` (`66.2%`)** | `1,420` (`60.7%`) | **`1,177` (`74.4%`)** | **`132 / 197`** | `#1` Caster trinket (`+5%` crit to periodic DoTs/channels until next direct crit — **don't kill it early with instant Shadow Bolt/Wrath!**). |
| **2** | **Eye of the Beast** `[item=13968]` | `968` (`24.7%`) | `450` (`19.2%`) | **`518` (`32.7%`)** | `41 / 197` | On-use `+7%` Hit + crit staple, dominant in non-Forest Barrow Deeps. |
| **3** | **Cleansed Vilebranch Icon** `[item=270276]` | `762` (`19.4%`) | **`648` (`27.7%`)** | `114` (`7.2%`) | `35 / 197` | **Alliance Forest/Grassland BiS:** `+8 SP / 0.5% Crit` **tripled to `+24 SP` in Hyjal** (server-wide Forest-slot share = **`61.5%` Hyjal vs. `15.9%` Barrow**); unequip on non-Forest Barrow bosses! |
| **4** | **Draconic Infused Emblem** `[item=22268]` | `710` (`18.1%`) | `383` (`16.4%`) | `327` (`20.7%`) | `32 / 197` | `#1` trinket for Arcane Mage (`266/440`) & burst-window casters. |
| **5** | **Royal Seal of Eldre'Thalas** `[item=18467]` | `554` (`14.1%`) | `210` (`9.0%`) | `344` (`21.7%`) | `22 / 197` | Warlock class trinket (`+SP` & Demon/Barrow workhorse). |
| **6** | **Rune of the Dawn** `[item=19812]` | `335` (`8.5%`) | **`332` (`14.2%`)** | `3` (`0.2%`) | `18 / 197` | **Mandatory Hyjal Undead swap:** **`316 / 360` (`87.8%`!)** on *Gharalis* + *Kathris*! |
| **7** | **Prism of Duality** `[item=278304]` | `263` (`6.7%`) | `145` (`6.2%`) | `118` (`7.5%`) | `12 / 197` | Procs deal **3× damage vs. Elves** (*Priestess*, *Ala'ro*, *Council*, *Del'lynar*). |

#### Tanks (`n = 1,320` parses: `780` Hyjal · `540` Barrow · `65` `#1` slots) & Healers (`n = 2,187`: `1,300` Hyjal · `887` Barrow · `108` `#1` slots)

| Role | Rank | Trinket (`[item=ID]`) | Combined (`%`) | Hyjal (`%`) | Barrow (`%`) | `#1` Parses | Role Note |
| :--- | :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| **Tank** | **1** | **Adaptive Combat Assistant** `[item=272437]` | **`828` (`62.7%`)** | `475` (`60.9%`) | `353` (`65.4%`) | **`41 / 65`** | Universal tank BiS (`Damage Sigmoid` burst + instant self-heal). |
| **Tank** | **2** | **Heart of Wyrmthalak** `[item=22321]` | `360` (`27.3%`) | `216` (`27.7%`) | `144` (`26.7%`) | `22 / 65` | `#1` threat/DPS off-slot for Guardian, Prot Warrior, & Prot Pal. |
| **Tank** | **3** | **Blackhand's Breadth** `[item=13965]` | `240` (`18.2%`) | `134` (`17.2%`) | `106` (`19.6%`) | `18 / 65` | Crit/threat pairing for Guardian & Prot Warrior speed kills. |
| **Tank** | **4** | **Royal Seal of Eldre'Thalas** `[item=18466]` | `207` (`15.7%`) | `115` (`14.7%`) | `92` (`17.0%`) | `8 / 65` | Warrior class defensive/threat trinket (`Defender's Grip [272440]` surges to `40%` on Umbrinoth!). |
| **Healer** | **1** | **Serenity Field** `[item=272439]` | **`1,598` (`73.1%`)** | `947` (`72.8%`) | `651` (`73.4%`) | **`83 / 108`** | Single highest role-adoption trinket in Classic+ Forever! |
| **Healer** | **2** | **Darkmoon Card: Blue Dragon** `[item=19288]` | `539` (`24.6%`) | `319` (`24.5%`) | `220` (`24.8%`) | `24 / 108` | Premier mana-sustain trinket for Holy Priest & Resto Druid (`Meditation`/Spirit). |
| **Healer** | **3** | **Second Wind** `[item=11819]` | `513` (`23.5%`) | `322` (`24.8%`) | `191` (`21.5%`) | `22 / 108` | On-use mana recovery staple across all 5 healer specs. |
| **Healer** | **4** | **Royal Seal of Eldre'Thalas** `[item=18469]` *(Pri)* | `428` (`19.6%`) | `217` (`16.7%`) | `211` (`23.8%`) | `22 / 108` | Priest class BiS; Paladin `[18470]` (`8.4%`) & Druid `[18472]` (`5.9%`) trail closely. |
| **Healer** | **5** | **Burst of Knowledge** `[item=11832]` | `360` (`16.5%`) | `215` (`16.5%`) | `145` (`16.3%`) | `18 / 108` | High-CPM throughput burst (especially Holy Priest & Resto Shaman). |

### 3C. Cross-Class Non-Trinket Gear & Enchant Leaders (Across 78 `#1` Deep Dives)

- **Top Rings:** `Don Julio's Band [item=19325]` (`27 / 78` `#1`s — universal melee/tank king), `Channeler's Ring [item=272406]` (`24 / 78` — universal caster/hybrid SP king), `Cutthroat's Signet [item=272408]` (`19 / 78`), `Don Mauricio's Band of Domination [item=22433]` (`11 / 78`), `Fordring's Seal [item=16058]` (`10 / 78`), `Rune Band of Wizardry [item=22339]` (`9 / 78`).
- **Top Necks & Helms:** `Nacreous Shell Necklace [item=22403]` (`24 / 78` — dominant caster/healer/hybrid neck!), `Mark of Fordring [item=15411]` (`12 / 78`), `Animated Chain Necklace [item=18723]` (`10 / 78`), `Onyxia Tooth Pendant [item=18404]` (`9 / 78`); `Spellweaver's Turban [item=22267]` (`11 / 78`), `Sorcerer's Crown [item=226935]` (`6 / 78`), `Lionheart Helm [item=12640]` (`6 / 78`).
- **Weapon Enchant, Imbue & Flask Laws (Live-Log Verified across 180 Logs):** Casters run Forever's 2H **`+65 Spell Power [ench=7662]`** (or `Revelation`) + **`Wizard Oil [item=20750]`** (`+24` SP; `60/180` — `100%` of live Mage/Warlock/Shadow/Balance parses; `Brilliant Wizard Oil` and `Brilliant Mana Oil` are locked out of Phase 1 at `0/180` live sightings, and Warlock `Major Spellstone [item=13603]` / `Major Firestone [item=13701]` also show `0/180` in WCL `tempEnchName` even though `wowsims/forever` models a second imbue slot); Healers & MM Hunters run **`Insight` / `+25 Agi` + `Lesser Mana Oil [item=20747]`** (`34/180`); Physical melee run **`Crusader` + `Elemental Sharpening Stone [item=18262]` (`+2%` Crit)** (which **stacks with `Windfury Totem` AND Poisons** on Forever!) plus **`Flask of Natural Aggression [item=274274 / sp=1293741]`** (`+30` Stam + `+2%` ALL Crit in Hyjal/Barrow — `30/180` live logs!) or **`Flask of Natural Accuracy [item=274273 / sp=1293740]`** (`+30` Stam + `+2%` Hit/Spell Hit in Hyjal/Barrow — `6/180` live logs!); 2H Weaving Hunters pair `+25 Agility` with mandatory **`+8% Run Speed [ench=8737]`** boots! See [2026-12-31 Live Consumable Audit](./2026-12-31-top200-outliers-and-live-audit.md) for the full 180-log verification matrix.

---

## 4. Top 10 Non-Obvious Tips, Tricks & Live Patch Shifts Discovered This Week

### 1. Post-Nerf `Shadow Oil` (`10s` ICD) & `Flame Lash` (`SPCoef = 0`) — Know Which Proc Survived
- **`Shadow Oil [item=3824]` (`Shadow Bolt [sp=350026]`) is DEAD for Enhancement & Physical Melee:** Verified at a **10-second ICD** (`spell_overrides.go`), post-nerf `Shadow Oil` procced only `13` times in a `267.7s` `#1` *Council* Enhancement parse (`18.1 DPS`, `0.69%`) and just `8` times (`3.6 DPS`, `71.4` avg) on `#1` Prot Paladin *Bandalar*. Dropping **`Elemental Sharpening Stone [item=18262]` (`+2%` Crit)** for `Shadow Oil` on Enhancement crashes `Flurry` uptime (`-15%`) and physical DPS (`-160 DPS` on single target!). **Sole remaining niche:** **Protection Paladins** (`100%` of `#1` deep dives) still use `Shadow Oil` (`17.6–24.4 DPS` via `Seal of Fury`/`SoR` double-procs on `1H` weapons where `+2% Crit` yields less threat than SP-scaled procs).
- **`Heart of Wyrmthalak [item=22321]` (`Flame Lash [sp=27655]`) STILL Reigns `#1` Post-Nerf:** Even with `SPCoef = 0` (`140` base Fire damage, `1.95 PPM`), `Flame Lash` (`46/180` live logs — strictly the `Heart of Wyrmthalak` trinket proc, **not** an imbue scroll!) averaged `154.6–225.1` per hit (`11.8–34.3 DPS` across 20 `#1` deep dives, peaking at `34.3 DPS` on `#1` Fury *Bandalar* and `26.8 DPS` on `#1` Sub *Bandalar*). That keeps it `#1` overall (`69.1%` Physical DPS), **but** it is no longer untouchable: swap it out for `Seal of the Dawn [item=13209]` on Undead (`76.4%`) or `Cleansed Vilebranch Medallion [item=270275]`/`Chained Essence of Eranikus [item=10455]` on niche Hyjal fights!

### 2. `Dragonbreath Chili [item=12217 / sp=15851]` Stacks With `Well Fed` & Explodes on `Council of Thorns` (`442.5 DPS`!)
- On Classic+ Forever, **`Dragonbreath Chili` (aura `[sp=15852]` / damage `[sp=15851]`) stacks simultaneously with stat `Well Fed`** (`25 / 26` Chili-using `#1` deep dives also ran stat `Well Fed`!) — see [Consumables & Enchants](../mechanics/consumables-and-enchants.md).
- Because it fires a **10-yard frontal Fire cone** (`10s` ICD) amplified by **`Emerald Weakness [sp=1289126]`** on *Council of Thorns* Treant waves, **facing the stacked pack turns a 10-silver food into a top-3 raid ability**:
  - **`#1` Retribution Paladin (`Hamburglar Eatnwalrus`, `2,355.2 DPS`):** `Dragonbreath Chili` = **`442.5 DPS` (`231` hits, `538.6` avg — `18.8%` of his entire parse, `#2` damage source!)**.
  - **`#1` Enhancement Shaman (`Crosis Purger`, `2,644.1 DPS`):** `Dragonbreath Chili` = **`252.1 DPS` (`135` hits, `499.8` avg — `9.5%`, `#3` source!)**.
  - **`#1` Protection Paladin (`Mypally Sux`, `1,683.0 DPS`):** `Dragonbreath Chili` = **`193.0 DPS` (`176` hits, `307.7` avg — `#3` source!)**.
  - **`#1` Guardian Druid (`Council`):** `Dragonbreath Chili` = **`54.8 DPS` (`149` hits)**. Every single melee DPS and tank should maintain 100% Chili uptime in both raids!

### 3. The Hyjal Summit Pre-Boss-1 Trash Pre-Clear Route (`46:24` World `#1` vs. `1:01:46` `#10` Normal Route)
- Auditing top [Hyjal Summit](../bosses/hyjal-summit.md) speedrun clocks exposes a sharp structural split:
  - **`#1` *not a good look* (`46:24`, `ngd74CDyvwWbJZfF`):** Started their WCL speedrun timer **`61.9` minutes into the log**, pre-clearing `~8.9m` of trash HP before pulling **Old Gloomlurker** first — leaving only **2 trash pulls (`3:32` trash combat)** inside the official timer (`29:29` boss / `13:22` idle).
  - **`#2` *Ashes* (`47:04`, `xq34jJBF7dfR9tTr`):** Identical Gloomlurker-first pre-clear (`38.3` minutes pre-clear), leaving **1 trash pull (`3:48` trash combat)** (`30:22` boss / `12:54` idle).
  - **`#3` *RATS* (`49:53`):** Hybrid half-pre-clear starting on Bandalar (`10` pulls, `7:24` trash combat).
  - **`#10` *Hoagie Haven Heroes - A* (`1:01:46`, `c7hHG3XBkMtmDNyW`):** **Standard Bandalar-first normal route** (`14` chained trash pulls, `17:47` trash, `28:24` boss, **`15:35` idle**) — proving guilds do **not** need a 45-minute pre-clear to crack Top-10 if they keep out-of-combat idle under `16` minutes and skip optional dark-forest packs (*Sunless Atrocity* / *Spectral Mauler*).

### 4. `18/0/33` Frost Mage `Council of Thorns` Shatter-Blizzard Cheese (`2,530.4 DPS`!)
- Across 21 of 22 Phase 1 bosses, **[Frost Mage](../classes/mage-frost.md)** sits dead last (`#20 / 20`, `840.5` Hyjal / `705.0` Barrow).
- On **Council of Thorns (`3347`)**, however, **`18/0/33`** Frost leaps past Fire Mage in Top-20 Median (**`1,689.6`** vs. Fire `1,543.3`, `+146.3 DPS`!) and `#1` **`Tad Tad`** (`gDCG4fYdcaXHQPq3`, `239.4s`) hits **`2,530.4 DPS`** — beating `#1` Fire (`2,054.8` by `+475.6 DPS`), `#1` Balance (`2,081.4`), `#1` Ret (`2,355.2`), and nearly matching `#1` Arcane (`2,666.4`)!
- **How it works:** Only **`5` Frostbolts (`33.2 DPS`, `1.31%`)** all fight! Instead, `22× Blizzard [sp=1279949/1279976]` (`1,688` + `544` hits = **`1,700.1 DPS`, `67.2%`!**) + `10× Cone of Cold [sp=10161]` (**`473.6 DPS`, `18.7%`**) + `3× Greater Cryoblast [sp=1302309]` (`105.9 DPS`) + `3× Smokey's Lighter [sp=17283]` (`81.2 DPS`) + `7× Frost Nova [sp=122]` shatter every Treant wave!

### 5. `0/19/32` & `0/20/31` Lone Wolf Survival Hunter In-Combat Trap + Volley Dominance
- While older guides framed [Survival Hunter](../classes/hunter-survival.md) as DW Melee (`16/10/25`), **Lone Wolf 2H Weaving (`0/20/31` TSA + `0/19/32` 2/2 Trap CD)** seized **`61.9%` of Hyjal Top-20** and swept **`13 / 13` (`100%`) Hyjal `#1` parses** (`8` by `0/19/32`, `5` by `0/20/31`; `18 / 22` combined!).
- Dropping `Trueshot Aura` for **`2/2 Survivalist's Discipline`** (`0/19/32`) cuts `Explosive Trap [sp=14317]` to **`18s` CD (`15s` w/ T1 3pc)** — and on Forever, traps drop directly **in combat** without Feign Death! On `#1` *Council of Thorns* (`1,602.4 DPS`, `Fear Vw`, `0/19/32`), **`7× Explosive Trap [sp=14315/1334709]` dealt `410.9 DPS` (`25.64%`)**, **`4× Volley [sp=1279715]` dealt `300.0 DPS` (`18.72%`)**, and `19× Multi-Shot [sp=2643]` dealt `238.5 DPS` — crushing `#1` MM (`1,441.1`) by **`+161.3 DPS`**. And on *Ala'ro*, `Walter Burn` (`0/19/32`) beat **all 28 specs** worldwide at `1,238.9 DPS`!

### 6. `23/28/0` Shock-Prot Paladin Single-Target Surge vs. `0/35/16` Endurance Wall
- **[Protection Paladin](../classes/paladin-protection.md)** is now a true dual-spec tank class: **`23/28/0` Shock-Prot** (`28.6%` Top-20 adoption) takes **`12 / 22` (`54.5%`) Rank `#1` parses** (`7/13` Hyjal, `5/9` Barrow) by combining `20-yd` ranged `Holy Shock [sp=20930]` + `Divine Favor` + `Consecrated Ground [sp=1310905]` (`+10%` Holy damage — **always drop `Consecration` BEFORE `Holy Shock`!**).
- **The Trap:** Shock-Prot forfeits `Shieldsworn` Spell Block and deep Prot mana sustain, posting **`0 / 20` parses on Umbrinoth** (`16/20` `0/35/16`) and **`1 / 20` on Council** (`17/20` `0/35/16`). Run `23/28/0` on short ST/movement threat checks (*Priestess*, *Stillwind*, *Del'lynar*, *Khalith*, *Torment*); swap strictly to **`0/35/16`** for *Council*, *Ala'ro*, *Wild King*, *Tangleclaw*, and *Umbrinoth*.

### 7. `20/31/0` Soul Warding Holy Priest Takeover & The `22 / 22` Discipline Eclipse
- Baseline `Power Word: Shield R10 [sp=10901]` carries a `4.0s` CD and `500` mana cost on Forever — until **`Soul Warding [sp=402000]`** (Disc Tier 4) drops it to **`0s` CD** and **`150–180` mana** (`-60%` × `-10%` `Mental Agility`).
- **`20/31/0` Holy Priests** reach `Soul Warding` while keeping **`Prayer of Mending [sp=1313381]`**, `Spiritual Guidance`, and critting `Renew` — seizing **`51.8%` (`228/440`)** of Top-20 Holy slots and **`18 / 22` (`81.8%`) `#1` Holy parses** (`11/13` Hyjal, `7/9` Barrow)! On `#1` *Bandalar* (`Megsy Megs`, `20/31/0`), `Renew` (`562.3 HPS`) + `PoM` (`385.5 HPS`) + `0s-CD PW:S` (`245.5 HPS`) + `PoH` (`216.8 HPS`) buried Discipline's ceiling (`+277.4` avg median HPS in Hyjal!).
- **Patch Curve Verification:** `Litany of Light [sp=1317006]` refunds **`5% / 10%`** base mana (NOT `20%` as outdated guides state), explaining why `#1` `20/31/0` Holy Priests stop at `1/2` to fund `Soul Warding`.

### 8. `13/7/31` vs. `12/8/31` Subtlety Rogue — `2/2 Lethality` Owns the `#1` Ceiling (`50%`)
- While `12/8/31` (`3/3 Precision`, `1/2 Lethality`) remains the most common Top-20 [Subtlety Rogue](../classes/rogue-subtlety.md) split (`241/440 = 54.8%`), **`13/7/31` (`2/3 Precision`, `2/2 Lethality [sp=14128]` `+20%` crit damage + `2/2 Elusiveness [sp=13981]` `3.5m` Vanish)** captures **`11 / 22` (`50.0%`) of all Rank `#1` parses** (`6/13` Hyjal, `5/9` Barrow — beating `12/8/31`'s `9/22`, with `14/6/31` taking `2/22`)!
- Once past `8%` yellow hit on gear, move the spare `Precision` point into `2/2 Lethality` (`+10%` crit damage on every `Hemorrhage` & `Ghostly Strike`), pair with **dual `Elemental Sharpening Stones (+4% Crit)`** (stacking with poisons!), and cast **`0` `Slice and Dice`** on boss single-target (`100%` CP into `Garrote`/`Rupture` + `Death Mark`).

### 9. `31/20/0` Beast Mastery Unanimity (`98.9%`) & High-Movement `#1` Sniping
- **`435 / 440` (`98.9%`)** of all Top-20 [Beast Mastery Hunter](../classes/hunter-beast-mastery.md) parses across both raids run the identical **`31/20/0`** split (`../apls/hunter/dps/build_bm.siml`) — tied with `32/16/3` Arcane Mage (`435/440 = 98.9%`) for the highest build unanimity in Classic+ Forever.
- Even while sitting `#15` overall (`1,019.6` Hyjal / `912.8` Barrow), `31/20/0` BM's 100%-uptime Cat (`Dash` on wave swaps) + `Summon Hawk [sp=1293527]` + `2m Bestial Wrath` still claims **`4 / 22` Hunter `#1` Max wins** (*Time-Lost Battalion*, *Kathris*, *Chillhowl*, *Del'lynar*) — making it the premier floor-proof progression Hunter spec on heavy-movement or mechanic-dense encounters.

### 10. The `Umbrinoth` (`3488`) Spec Survivability Cliff (`497 / 560` Top-20 Slots Filled Worldwide)
- [The Barrow Deeps'](../bosses/barrow-deeps.md) 8-minute (`7:31–8:28`) end-boss **Umbrinoth** ruthlessly separates durable Phase 1 raid specs from glass-cannon / OOM / niche builds:

| Spec | Umbrinoth Top-20 `n` | Umbrinoth Median (`#1`) | Median Dur | vs. Top Spec in Role (`Δ`) | Diagnosis |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **[Destruction Warlock](../classes/warlock-destruction.md)** | **`0 / 20`** | *No logged kills* | — | — | **Extinct on Umbrinoth** — 100% of raiding Warlocks swap Affliction (`20/20`, `987.7`). |
| **[Discipline Priest](../classes/priest-discipline.md)** | **`7 / 20`** | `660.7` (`757.6`) | `8:28` | `-443.5` vs. Resto Druid / `-287.6` vs. Holy | Throughput deficit in 2-healer 10-man forces swap to `20/31/0` Holy (`20/20`, `948.3`). |
| **[Combat Rogue](../classes/rogue-combat.md)** | **`8 / 20`** | `843.6` (`1,138.6`) | `8:26` | `-327.5` vs. Subtlety (`1,171.1`) | Outscaled & out-utilitied by `13/7/31` Subtlety (`20/20`) across 8m movement/cleave. |
| **[Frost Mage](../classes/mage-frost.md)** | **`8 / 20`** | `721.1` (`774.9`) | `8:25` | `-302.0` vs. Arcane (`1,023.1`) | Bottom-tier ST output extends fight by `+30–45s`; Mages swap Arcane/Fire (`20/20`). |
| **[Demonology Warlock](../classes/warlock-demonology.md)** | **`14 / 20`** | `854.3` (`976.2`) | `8:18` | `-133.4` vs. Affliction (`987.7`) | Pet survival + lower sustained DPS pushes progression Warlocks to `35/11/5` Affliction. |
| *Umbrinoth Kings (`20/20`)* | **`20 / 20`** | **Enh `1,310.1` · Sub `1,171.1` · Ret `1,128.0` · Prot Pal `743.1` · RDruid `1,104.2`** | `7:31–8:01` | `#1` DPS / `#1` Tank / `#1` Healer | Sustained self-sustain + cleave + defensive toolkits dominate 8-minute endurance! |

---

## 5. Actionable Next-Reset Takeaways for Muppets Roster

Synthesizing this week's 12,257-parse global meta directly against Muppets' **2026-12-30 Hyjal Summit 13/13 (`1:33:34`, `zaw8bdDGL9qJThPH`)** and **2026-12-29 Barrow Deeps 8/9 (`1:12:13`, `GDajkbXBRAv4wfgd`)** clears:

### 5A. Raid-Wide Speedrun & Composition Upgrades (Hyjal Sub-`1:01` Top-10 & Barrow `9/9` Umbrinoth)

1. **Lock Static Compositions — Kill the `16:00` of Mid-Raid Respec Pauses:** `80.0%` (`+25:27`) of our Hyjal Top-10 gap was pure out-of-combat idle (`41:02` vs. `#10`'s `15:35`), led by **four respec pauses (`16:00`)** and an accidental `3T / 4H` *Council of Thorns* slog (`4:12` vs. `#10`'s `2:31`!). Lock **Hyjal at `2T / 3H / 15 DPS`** permanently (`Dingyy Il` + `Eg Bert`; `Jet Lagg` + `Arabella Ivanovic` + `Orianna Heals` locked full-time Holy — zero Shadow/Guardian mid-raid respecs!). Lock **Barrow Deeps at `1T / 2H / 7 DPS`** (`Dingyy Il` solo-tank `8/9`, flexing `Eg Bert` to Retribution or `0/35/16` Prot specifically for **Umbrinoth**, where `0/35/16` Prot Paladin is the **`#1` Tank in the game (`743.1` / `902.0`)**!).
2. **Enforce Mandatory Zone Trinket & Consumable Checks Before Pull 1:**
   - **Hyjal Undead Swap (*Gharalis* + *Kathris*):** Every Physical DPS equips **`Seal of the Dawn [item=13209]`** (`76.4%` Top-20) and every Caster equips **`Rune of the Dawn [item=19812]`** (`87.8%` Top-20).
   - **Hyjal Forest Bonus (All 13 Bosses — Alliance Hinterlands Pair):** Casters equip **`Cleansed Vilebranch Icon [item=270276]`** (`61.5%` Top-20 Forest-slot share in Hyjal); Physical DPS evaluate **`Cleansed Vilebranch Medallion [item=270275]`** (`24.9%` Top-20 Forest-slot share in Hyjal); **unequip inside Barrow Deeps!**
   - **Mandatory `Dragonbreath Chili [item=12217]` & Hyjal/Barrow Natural Flasks:** Every melee DPS and tank pops Chili alongside stat `Well Fed` — especially on *Bandalar* and *Council of Thorns* (`+190–440 DPS` ceiling on Ret/Enh/Prot Pal!) — and physical DPS run **`Flask of Natural Aggression [item=274274 / sp=1293741]`** (`+2%` ALL Crit) or **`Flask of Natural Accuracy [item=274273 / sp=1293740]`** (`+2%` Hit when hit-starved).
   - **Fix Raid Debuff/CD Coordination:** Keep `100%` **`Curse of the Elements [sp=1311680]`** (covers ALL magic schools including Shadow on Forever!) and `100%` armor-debuff coverage via **`Faerie Fire [sp=9907]`** OR **`Curse of Recklessness [sp=11717]`** (remember: CoR and Faerie Fire do **NOT** stack on Forever — `-505` Armor each — so assign a Warlock CoR backup whenever a Druid misses FF!). Assign a **staggered `Blackhand's Breadth [sp=1318944]` rotation** (`0:00` → `0:20` → `0:40`) so melee/hunters stop deleting each other's 20s debuff (`47.5s` wasted on *Decay* alone!).
3. **Hyjal Route Choice Next Reset:** Skip optional `F28` dark-forest pulls (*Sunless Atrocity* `127.7k` + *Spectral Mauler* `209.2k` — skipped by 100% of Top-10), cleanly AoE *Underdusk Frenzy* (`48s`, `0` deaths instead of `3:01` swim-death recovery), and cut pre-boss stalls to `25–35s` → immediate **`~58:00–1:01:00` Top-10 Normal Clear**. If the guild votes for a **Top-3 (`<50:00`)** push later in Phase 1, adopt the World `#1/#2` **Gloomlurker-first trash pre-clear circuit**.

### 5B. High-ROI Roster Spec, Talent & Gear Action Table

| Raider(s) | Current Spec / Build | Meta-Backed Upgrade for Next Reset | Expected Impact |
| :--- | :--- | :--- | :--- |
| **Pikz Xo · Mega Pìnt** | [Subtlety Rogue](../classes/rogue-subtlety.md) `12/8/31` | Respec **`13/7/31`** (`2/2 Lethality`, `2/2 Elusiveness`), swap weapon stones to **dual `Elemental Sharpening Stone [item=18262]` (`+4%` Crit)**, enforce **`Flask of Natural Aggression [item=274274 / sp=1293741]`** (Pikz was `0/13` unflasked; Mega ran redundant `Flask of Natural Accuracy [item=274273 / sp=1293740]`!), and add `Dragonbreath Chili [item=12217]` + trash cleave (`Blade Flurry` swap). | `+100–180 Boss DPS` · `+200 Trash DPS` |
| **Arabella Ivanovic · Maes Tro · Orianna Heals** | [Holy Priest](../classes/priest-holy.md) `17/34/0` & flex | Respec Arabella & Maes Tro **`17/34/0` → `20/31/0` Soul Warding** (`18/22` `#1` Holy parses; unlocks `0s`-CD `150`-mana `PW:S`!) and lock Orianna permanently on **`20/31/0` Holy** (already hit `99`/`96` parses!). | `+120–250 HPS` · Eliminates respec pauses |
| **Mass Totems** | [Enhancement Shaman](../classes/shaman-enhancement.md) `17/32/2` | **Drop post-nerf `Shadow Oil` immediately** → return to **`Elemental Sharpening Stone (+2% Crit)` + `Crusader`** (ST) / `+65 SP` (AoE), maintain `Dragonbreath Chili` on all 13 bosses (`252 DPS` Council ceiling!), and stop holding 5-stack `Maelstrom Ready! [sp=408501]` (`2.11s` avg hold). | `+100–160 ST DPS` · `#1` Umbrinoth carry |
| **Syntak Arrow** | [MM Hunter](../classes/hunter-marksmanship.md) `5/41/5` | Keep `5/41/5` for ST consistency (already `95.5` avg!), add **in-combat `Explosive Trap` every 35s Treant wave on Council** (`+200 DPS`), swap off `Barkskin`, replace Mana Pots with `Major Frenzy + Dark Rune`, and test a **`0/19/32` Lone Wolf Survival** off-spec (`#1` on Council `1,602` & Ala'ro `1,239`!). | `95.5` → `98–99+` avg · `+250` Council DPS |
| **Barn Pew · Doubt Cleanfuse** | [Fire](../classes/mage-fire.md) `17/31/3` · [Arcane](../classes/mage-arcane.md) `32/16/3` | **Barn Pew:** Put **Rank 5 `Blast Wave [sp=13021]`** on bars (`2.4×` dmg over R1!), enchant `Soulrip Staff` with **`+65 SP [ench=7662]`**, adopt `Arcane Blast`/`Missile Barrage` hybrid (`17/31/3` or `15/33/3`), or dual-spec **`32/16/3` Arcane** (`+111.4` Hyjal median!). **Doubt Cleanfuse:** Fix `Rank 2` Fireball bar bug, keep `Mage Armor` `100%`, enchant 6 bare slots, and stop AFKing trash (`347` DPS!). | `+150–250 Boss DPS` each · `+300` Trash DPS |
| **Vro Vro · Gondor Gondor** | [Fury](../classes/warrior-fury.md) `17/34/0` · [Arms](../classes/warrior-arms.md) `32/18/1` | **Vro Vro:** Respec **`17/34/0` → `18/33/0`** (`88.0%` Top-20; adds `Spearing Strike` + critting `Rend`), swap `Flask of Natural Accuracy [item=274273]` → **`Flask of Natural Aggression [item=274274 / sp=1293741]`**, farm **`Heart of Wyrmthalak [item=22321]`**, pop `Death Wish` at `0:05`. **Gondor:** Lock `100%` `Battle Shout`, stop Sunder-taxing on Council, and consider `18/33/0` DW Fury (`+99 DPS` Hyjal median!) once 1Hs drop. | `+120–180 Boss DPS` each |
| **Lockbron James · Dis Enchanting** | [Affliction Warlock](../classes/warlock-affliction.md) `35/11/5` | **Both:** Stop clipping 6-tick `Wrack [sp=1316697]` (`113` / `118` clipped channels!), stop deleting `Weakness Analyzer [item=272438]` with early `Shadow Bolt` crits, and keep `100%` **`Curse of the Elements [sp=1311680]`** (covers Shadow too!) + backup `Curse of Recklessness [sp=11717]` whenever `Faerie Fire [sp=9907]` drops. **Dis Enchanting:** Enchant all 10 bare slots (`+65 SP [ench=7662]` staff + **`Wizard Oil [item=20750]`** = `+140+ SP` in town!) and sacrifice Succubus (`+15%` Shadow) on non-purge bosses. | Lockbron `97+` avg · Dis `468` → `850+ DPS` |
| **Claude Pal · Shakin Bacøn** | [Retribution Paladin](../classes/paladin-retribution.md) `12/8/31` | Tight **1-GCD (`1.5–2.3s`) `SoC → SoR` twist** (never camp SoR `4–15s`!), **100% `Dragonbreath Chili` facing Council packs** (`442.5 DPS` `#1` ceiling!), add `Major Spellblasting` + Fire/Arcane elixirs, and enchant bare slots. | `+120–250` Boss/Council DPS |
| **Archdruid Bam · Miz Xx · Jet Lagg** | [Feral](../classes/druid-feral.md) · [Balance](../classes/druid-balance.md) · [Resto](../classes/druid-restoration.md) | **Bam:** Stay permanently **`9/32/10` / `8/33/10` Feral** (zero `0/41/10` mid-raid respecs — Bear-weave when needed!). **Miz Xx:** Respec to **`5/5 Heart of the Wild [sp=17003]`** (`+62 Int` matching `3/3` `#1`s) and fire `Weakness Analyzer` strictly before DoTs/`Hurricane`. **Jet Lagg:** Maintain `Swiftmend` cadence + re-apply `GotW` immediately after deaths (`93.8` avg → `98+`!). | Eliminates `~10m` raid idle + `+100` DPS/HPS |
| **Dingyy Il · Eg Bert** | [Prot Warrior](../classes/warrior-protection.md) · [Prot Paladin](../classes/paladin-protection.md) | **Dingyy Il:** Halve `Sunder Armor` spam (`252` Hyjal / `578` Barrow) to triple **`Shield Block`** uptime (`33% → 70%+`) & solo-tank `8/9` Barrow. **Eg Bert:** Keep **`0/35/16`** for *Council* (`#1` Tank `1,457` med!) + **Umbrinoth (`#1` Tank `743` med, `16/20` `0/35/16`)**, replace slow `2.20` sword w/ fast SP/proc 1H + **`Shadow Oil` + `Dragonbreath Chili`**, and test **`23/28/0` Shock-Prot** on pure ST bosses or Ret off-spec in Barrow! | Zero preventable tank deaths · `+150–250` Tank DPS |
| **Shadowform Oz · Sammish Goodtouch** | [Shadow Priest](../classes/priest-shadow.md) `14/3/34` | Stop clipping 3-tick `Mind Flay` (`35` / `93` clipped channels!), enchant bare slots, pop `Inner Focus` + `Major Spellblasting` on CD, and run **1 Shadow Priest** on pure speed kills once healing stabilizes at `3H`. | `+120–220 DPS` each |

---

## Cross-Link Navigation

- **Meta Intelligence Reports:** [2026-12-31 Top-200 Outliers & 180-Log Live Consumable Audit](./2026-12-31-top200-outliers-and-live-audit.md)
- **Zone Boss Brains:** [Hyjal Summit (Zone 3002, 20-Man)](../bosses/hyjal-summit.md) · [The Barrow Deeps (Zone 3003, 10-Man)](../bosses/barrow-deeps.md) · [Onyxia's Lair (40-Man)](../bosses/onyxia.md)
- **Global Mechanics:** [Classic+ Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables, Enchants & Trinket IDs](../mechanics/consumables-and-enchants.md) · [Wowsims Forever APL Index](../apls/README.md)
- **All 28 Compiled Spec Brains:**
  - **Druid:** [Balance](../classes/druid-balance.md) · [Feral](../classes/druid-feral.md) · [Guardian](../classes/druid-guardian.md) · [Restoration](../classes/druid-restoration.md)
  - **Hunter:** [Beast Mastery](../classes/hunter-beast-mastery.md) · [Marksmanship](../classes/hunter-marksmanship.md) · [Survival](../classes/hunter-survival.md)
  - **Mage:** [Arcane](../classes/mage-arcane.md) · [Fire](../classes/mage-fire.md) · [Frost](../classes/mage-frost.md)
  - **Paladin:** [Holy](../classes/paladin-holy.md) · [Protection](../classes/paladin-protection.md) · [Retribution](../classes/paladin-retribution.md)
  - **Priest:** [Discipline](../classes/priest-discipline.md) · [Holy](../classes/priest-holy.md) · [Shadow](../classes/priest-shadow.md)
  - **Rogue:** [Assassination](../classes/rogue-assassination.md) · [Combat](../classes/rogue-combat.md) · [Subtlety](../classes/rogue-subtlety.md)
  - **Shaman:** [Elemental](../classes/shaman-elemental.md) · [Enhancement](../classes/shaman-enhancement.md) · [Restoration](../classes/shaman-restoration.md)
  - **Warlock:** [Affliction](../classes/warlock-affliction.md) · [Demonology](../classes/warlock-demonology.md) · [Destruction](../classes/warlock-destruction.md)
  - **Warrior:** [Arms](../classes/warrior-arms.md) · [Fury](../classes/warrior-fury.md) · [Protection](../classes/warrior-protection.md)
