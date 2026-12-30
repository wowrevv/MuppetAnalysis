# Hyjal Summit (Zone 3002 — 20-Man, 13 Bosses) Boss Meta & Speedrun Encyclopedia

> **Wiki Pillar:** Boss Brain (`Zone 3002`) · **Snapshot Date:** `2026-12-30` (`Patch 1.60.1+`) · **Source Data:** [`2026-12-30-zone3002-hyjal-top20.json`](../raw/weekly-meta/2026-12-30-zone3002-hyjal-top20.json) (28 specs × 13 bosses = `7,280` Top-20 WCL parses)  
> **Related Pages:** [Wiki Index](../index.md) · [The Barrow Deeps (Zone 3003)](./barrow-deeps.md) · [Weekly Meta Report (2026-12-30)](../meta/2026-12-30-weekly-meta.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Sim APL Directory](../apls/README.md)

---

## 1. Zone Overview, Biome Rules & Speedrun Routing Meta

**Hyjal Summit (`Zone 3002`)** is Classic+ Forever's flagship **20-Man, 13-Boss outdoor raid** (average Top-10 clear item level `62–63`). Unlike the underground, Haunted/Cavernous [`The Barrow Deeps`](./barrow-deeps.md), Hyjal Summit is tagged **Outdoor + Forest/Grassland + Mountainous**, which fundamentally reshapes trinket BiS, Hunter/Druid scaling, and speedrun routing.

### 1A. Zone-Wide Biome & Global Mechanics Rules
- **Forest/Grassland Biome Multiplier (`13/13` Bosses):**
  - Casters get tripled Spell Power on **`Jewel of the Guard Captain [item=270225]`** (Horde) / **`Cleansed Vilebranch Icon [item=270276]`** (Alliance) (`+24` SP + `+7` Crit Rating).
  - Physical DPS get full outdoor area bonuses on **`Rune of the Guard Captain [item=19120]`** / **`Cleansed Vilebranch Medallion [item=270275]`** (`+42` AP + `+7` Hit Rating).
  - **`Golden Banana [item=270226]`** doubles to **`+32` All Stats for `30s`** in Forest/Grassland (`#1` Feral on *Nythus*).
- **Mountainous Biome Multiplier (`13/13` Bosses):**
  - Healer mana trinket **`Second Wind [item=11819]`** doubles its on-use mana return to **`126 MP/s` (`1,260` mana over `10s`)**, dramatically outperforming `Burst of Knowledge [item=11832]` for Resto Shamans, Resto Druids, and Holy Paladins in Hyjal.
- **Outdoor Zone Advantages:** Druids can cast **`Hurricane [sp=17402]`** and travel-form between camps, Hunters keep full pet/range space, and **`Dragonbreath Chili [item=15851]`** stacks *on top of* stat `Well Fed` (`[sp=1248406–1249927]`) for free Fire-proc DPS (amplified further by *Council of Thorns* `Emerald Weakness [sp=1289126]`!). See [Consumables & Enchants](../mechanics/consumables-and-enchants.md).
- **Raid-Wide `RaidCrit` Rule (`Leader of the Pack [sp=24932]` & `Moonkin Aura [sp=24907]`):** On Classic+ Forever (`buffs_auto_gen.go`), **BOTH `Leader of the Pack` and `Moonkin Aura` are `45 yd` RAID-WIDE AND grant the EXACT SAME `+3%` ALL Crit (Melee, Ranged, AND Spell)** in the mutually exclusive `RaidCrit` (`SingleAura`) slot. Dynamic swaps between `Moonkin` and `LotP` lose **ZERO** crit for either melee or casters, no party placement is required, and WCL omits untouched `100%`-uptime passive raid auras when no Druid shifts form mid-fight (always verify Druid form uptime before flagging missing crit!).

---

### 1B. Top-10 Speedrun Routing: Normal Route vs. Pre-Clear Route

Warcraft Logs starts the official Hyjal Summit speedrun timer on **Boss #1 engage**, which splits the leaderboard into two completely distinct routing meta-games:

| Metric | **`#10` Hoagie Haven Heroes - A** *(Normal Cutoff)* | **`#3` RATS** *(Partial Pre-Clear)* | **`#2` Ashes** *(Full Pre-Clear)* | **`#1` not a good look** *(Full Pre-Clear)* |
| :--- | :---: | :---: | :---: | :---: |
| **WCL Report Code** | `c7hHG3XBkMtmDNyW` | `xHaLQ87YZVWPqRBJ` | `xq34jJBF7dfR9tTr` | `ngd74CDyvwWbJZfF` |
| **Route Architecture** | Normal (`Bandalar` start) | Partial Pre-Clear (`Bandalar` start) | Full Pre-Clear (`Old Gloomlurker` start) | Full Pre-Clear (`Old Gloomlurker` start) |
| **Composition (`T / H / M / R`)** | `2 / 4 / 6 / 8` | **`2 / 3 / 8 / 7`** | `2 / 4 / 11 / 3` | `2 / 4 / 9 / 5` |
| **Avg Item Level** | `63` | `62` | `62` | `62` |
| **Total Wall Clock** | **`1:01:46`** (`3,706.25s`) | **`49:53`** (`2,993.34s`) | **`47:04`** (`2,823.89s`) | **`46:24`** (`2,783.71s`) |
| **Boss Combat (`13` Kills)** | `28:24` (`1,703.89s` / `46.0%`) | **`27:25`** (`1,644.78s` / `54.9%`) | `30:22` (`1,821.52s` / `64.5%`) | `29:29` (`1,769.48s` / `63.6%`) |
| **In-Timer Trash Combat** | `17:47` (`1,067.11s` / `28.8%`) | `7:24` (`443.95s` / `14.8%`) | `3:48` (`228.04s` / `8.1%`) | **`3:32`** (`212.35s` / `7.6%`) |
| **In-Timer Trash Pulls (`>=2s`)** | `14` compressed pulls (`24` raw) | `10` pulls | **`1` pull** (`Stone Giant` `227.6s`) | **`2` pulls** (`Stone Giant` `198.2s`, `Huntress` `13.5s`) |
| **Out-of-Combat Idle** | `15:35` (`935.25s` / `25.2%`) | `15:05` (`904.61s` / `30.2%`) | **`12:54`** (`774.32s` / `27.4%`) | `13:22` (`801.87s` / `28.8%`) |
| **Total Enemy HP Cleared** | `33.36m` (`12,037` DTPS) | `26.98m` (`12,915` DTPS) | `24.51m` (`11,958` DTPS) | `25.30m` (`12,764` DTPS) |
| **Deaths / Wipes** | `8` / `0` | `15` / `0` | `10` / `0` | `11` / `0` |

#### Exact Boss Circuits
1. **Normal Route (`#10 Hoagie Haven Heroes - A` — `1:01:46`):**
   - `Bandalar` → `Ancient of Decay` → `Time-Lost Battalion` → `Sylvestris & Stormwraith` → `Priestess of the Eclipse` → `The Restoration of Ala'ro` → `Tracker Stillwind` → `Old Gloomlurker` → `Gharalis the Abyssal` → `Kathris the Haunted` → `Council of Thorns` → `Nythus the Dreambound` → `The Wild King`.
   - **Normal-Route Top-10 Blueprint:** Compress corridor trash into **`14` high-density cleave pulls** (`~17:45` trash) instead of `25+` trickle-pulls, hold **out-of-combat idle under `15:30`** (`20–35s` pull-to-pull cadence, loot-while-moving, **ZERO mid-raid respec pauses!**), and eliminate wipes/resets (`Old Gloomlurker` botched resets cost `1:35+`).
2. **Full Pre-Clear Route (`#1 not a good look 46:24` & `#2 Ashes 47:04` — `-13:00` to `-15:45` Off Official Clock):**
   - Both guilds pre-clear virtually all corridor trash (`Rotting Keepers`, `Steelbark Ancients`, `Frostsabers`, `Snow Giants`, `Druids of the Claw`, `Blackthorne Rangers`) **BEFORE engaging Boss #1** (`#1` starts timer `61.9m` into log; `#2` starts `38.3m` into log), deleting **`8.9m–9.7m`** of trash HP (`~16:00` of trash combat) from the official timer.
   - **World `#1` Circuit (`not a good look`):** **`Old Gloomlurker`** → `Gharalis` → single Undergrove `Stone Giant` pack (`198.2s`) → `Kathris` → `Bandalar` → `Priestess` → `Ala'ro` → `Tracker` → `Ancient of Decay` → `Time-Lost Battalion` → `Huntress` (`13.5s`) → `Sylvestris` → `Council of Thorns` → `Nythus` → `The Wild King`.
   - **World `#2` Circuit (`Ashes`):** **`Old Gloomlurker`** → `Gharalis` → single Undergrove `Stone Giant` pack (`227.6s`) → `Kathris` → `Bandalar` → `Ancient of Decay` → `Time-Lost Battalion` → `Sylvestris` → `Priestess` → `Ala'ro` → `Tracker` → `Council of Thorns` → `Nythus` → `The Wild King`.

#### Critical Trash Skips & High-Value Trash Execution Rules
- **100% Skippable Dark Forest Packs (`~485k` HP saved):** ZERO Top-10 guilds pull **`Sunless Atrocity`** (`127.7k` HP, `Ferocious Rush [sp=1293940]`) or **`Spectral Mauler`** (`209.2k` HP, `4×` AoE fear `Terrifying Howl [sp=8715]`) en route to `Old Gloomlurker` — hug the skip line and avoid excess `Mistborn Ravager` packs (`Mistrot [sp=1293928]`).
- **`Underdusk Frenzy` Fish (`Old Gloomlurker` → `Gharalis`):** On normal runs, **stack and AoE the fish in one clean `40–48s` pull** (`#10` killed `390k` HP with `0` deaths) rather than attempting a sloppy swim skip that feeds melee deaths (`619–1,332` hits/sec) and `2–3` minutes of rez/corpse recovery.
- **High-Density Chaining & Interrupts:** Chain the `Sylvestris` corridor into **1–2 pulls** (`#10` did 1 pull in `2:58`), never trickle-pull the `Snow Giant` ridge (avoid `Blackthorne Ranger` `Rain of Arrows [sp=1323243]` & `Priestess of the Moon` `Starfall [sp=1300354]` / `Renew [sp=1289450]` free-casting), and assign kicks/interrupts to `Rotting Keeper` (`Wrath [sp=1289530]`), `Druid of the Talon` (`Wrath [sp=1331071]`), and `Priestess of the Moon` (`Starfall`). Focus down `Steelbark Ancient` outside `Steelbark Skin` (`50–63%` mitigation!).

---

### 1C. Composition Meta & Mandatory Raid Debuff Checklist
- **Tank / Healer Ratios:** Across the Top-10 speed leaderboard, **8/10 run `2T / 4H / 14 DPS`** (`#1, #2, #4, #6–#10`) and **2/10 run `2T / 3H / 15 DPS`** (`#3 RATS 49:53`, `#5 BLOCKBUSTER 53:02`). **ZERO Top-25 guilds run `3T / 4H`** — adding a 3rd dedicated tank or swapping a DPS into healing spec on `Council of Thorns` destroys clear speed (`+1:40` boss time + `6:00+` respec idle). Use a [Feral Druid](../classes/druid-feral.md) (`8/33/10` or `9/32/10`) or [Guardian Druid](../classes/druid-guardian.md) (`9/32/10` Cat-weaving) for any brief 3rd-target pickup (e.g. *Wild King* `Dire Laceration`) without ever respeccing mid-raid.
- **Class Stack Signature (`#1`, `#3`, `#10`):** **`2–3` Shamans** (Windfury + Strength of Earth for BOTH melee parties + `2×` Tremor/Purge), **`3–5` Warriors** (Fury/Arms cleave + Prot MT), **`1` Mage**, and **`1–2` Priests** (`Resto Druid` + `Holy Priest` anchor HPS).
- **Mandatory Raid Debuffs & Rotations:**
  - **`Curse of Recklessness`** (`-640` armor; `#1` holds `94.91%` across `13/13` bosses) + **`Sunder Armor [sp=11597]`** (`95–97%`) + **`Faerie Fire [sp=9907]`** (`96%`) + **`Curse of the Elements [sp=1311680]`** (`97–98%`).
  - **`Blackhand's Breadth [sp=1318944]` (`+5%` Crit Target Debuff, `20s` duration):** Stagger strictly on a **`20s` call rotation** (`0:02` → `0:22` → `0:42` → `1:02` → `1:22`). `#2 Ashes` achieves **`45.60%`** average uptime across all 13 bosses; overlapping casts wastes the entire raid-wide crit buff.
  - **`Demoralizing Shout [sp=11556]`** (`#1` holds `72.0%`) + **`Thunder Clap [sp=11581]`** (`56–62%`) + **`Judgement of Wisdom [sp=20355]` / `Crusader [sp=20303]` / `Light [sp=20346]`**.
  - **Paladin Auras:** Never camp `Fire Resistance Aura [sp=19900]` on Nature/Arcane/Shadow bosses — lock **`Devotion Aura` + `Concentration Aura [sp=19746]` + `Retribution Aura [sp=10301]`** (which also spikes tank AoE reflect damage on `Bandalar` & `Council of Thorns`!).

---

### 1D. Master Creature-Type & Swap-Trinket Matrix (All 13 Bosses)

Live Top-20 trinket adoption across all 28 specs exposes the **exact creature-type & swap-trinket fingerprint** of every encounter in Zone 3002:

| # | Boss (`ID`) | Primary Creature Type(s) | Rogue `Royal Seal` (`18465`, Hum) | `Seal`/`Rune of Dawn` (`13209`/`19812`, Und) | `Draconic Emblem` (`22268`, Drag/AoE) | `Eranikus` (`10455`, AoE) | `Smokey's` (`13171`, Plant 2×) | `Prism` (`278304`, Elf 3×) | `Flamebreak` (`280071`, Elem) | `Wild God's` (`291869`/`278487`, Beast) | `Battle Chicken` (`10725`) |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | [Bandalar](#31-bandalar-summit-guardian-3337) (`3337`) | **Humanoid + Treants (Plant)** | **39/60** | 0 | **46** | **50** | **6** | 7 | 1 | 0 | **21** |
| 2 | [Ancient of Decay](#32-ancient-of-decay-3344) (`3344`) | **Elemental** | 2/60 | 6 | 19 | 0 | 0 | 6 | **12** | 0 | **22** |
| 3 | [Time-Lost Battalion](#33-time-lost-battalion-3339) (`3339`) | **Mixed Waves (Elem/Hum/Beast)** | 6/60 | 6 | 33 | 0 | 0 | 11 | 1 | 0 | 2 |
| 4 | [Sylvestris & Stormwraith](#34-sylvestris-and-stormwraith-3340) (`3340`) | **Elf + Beast** | 4/60 | 1 | 20 | 3 | 1 | **12** | 0 | **33** | 5 |
| 5 | [Priestess of the Eclipse](#35-priestess-of-the-eclipse-3341) (`3341`) | **Humanoid (Elf)** | **39/60** | 6 | 21 | 1 | 0 | **15** | 0 | 0 | **20** |
| 6 | [The Restoration of Ala'ro](#36-the-restoration-of-alaro-3342) (`3342`) | **Humanoid (Elf) Waves** | **42/60** | 5 | 32 | 0 | 0 | **12** | 0 | 0 | 1 |
| 7 | [Tracker Stillwind](#37-tracker-stillwind-3343) (`3343`) | **Humanoid (Elf) + Beast Pet** | **43/60** | 1 | 26 | 0 | 0 | **26** | 0 | 0 | 6 |
| 8 | [Old Gloomlurker](#38-old-gloomlurker-3338) (`3338`) | **Beast / Elemental Adds** | 1/60 | 0 | 25 | 3 | 0 | 3 | **9** | 0 | **12** |
| 9 | [Gharalis the Abyssal](#39-gharalis-the-abyssal-3345) (`3345`) | **UNDEAD** | 0/60 | **379** | 10 | 0 | 0 | 10 | 0 | 0 | 6 |
| 10 | [Kathris the Haunted](#310-kathris-the-haunted-3346) (`3346`) | **UNDEAD** | 0/60 | **403** | 13 | 0 | 1 | 6 | 0 | 0 | 7 |
| 11 | [Council of Thorns](#311-council-of-thorns-3347) (`3347`) | **4× Humanoid (Elf) + Treants (Plant)** | **43/60** | 1 | 30 | **54** | **26** | **17** | 0 | 0 | 5 |
| 12 | [Nythus the Dreambound](#312-nythus-the-dreambound-3348) (`3348`) | **DRAGONKIN** | 7/60 | 0 | **93** | 1 | 1 | 10 | 1 | 0 | **20** |
| 13 | [The Wild King](#313-the-wild-king-3349) (`3349`) | **Humanoid (Elf) + Beast Forms** | **43/60** | 0 | 30 | 0 | 0 | **15** | 0 | 1 | **15** |

*Counts show total appearances in Top-20 trinket slots across all specs (Rogue `18465` shown out of 60 Rogue Top-20 slots; `Dawn` sums `Seal of the Dawn [item=13209]` + `Rune of the Dawn [item=19812]` across all 23 DPS/Tank specs).*

---

## 2. Overall Hyjal Summit 20-Man Spec Dominance (All 28 Specs)

Computed directly from all 13 Hyjal Summit encounters (`2026-12-30` Top-20 snapshot, `260` parses per spec).

### 2A. All 23 DPS & Tank Specs Ranked by Avg Top-20 Median DPS

| Rank | Spec | Role | Avg Top-20 Median | Avg `#1` | `#1` Bosses | Top-3 Bosses | Peak Boss (Median) | Floor Boss (Median) | Core Hyjal Talent (`n/260`) |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :--- | :--- | :--- |
| **1** | [Fury Warrior](../classes/warrior-fury.md) | Melee | **`1,230.0`** | **`1,370.4`** | **3** | **11** | `1,509.3` (Bandalar) | `967.5` (Gharalis) | `18/33/0` (`230/260`) |
| **2** | [Subtlety Rogue](../classes/rogue-subtlety.md) | Melee | **`1,229.5`** | `1,296.4` | **8** | **10** | `1,411.1` (Nythus) | `995.2` (Battalion) | `12/8/31` (`142/260`) |
| **3** | [Enhancement Shaman](../classes/shaman-enhancement.md) | Melee | **`1,219.6`** | `1,347.1` | 0 | **7** | `1,920.2` (Council) | `992.7` (Battalion) | `17/33/1` (`89/260`) |
| **4** | [Arcane Mage](../classes/mage-arcane.md) | Caster | **`1,141.0`** | `1,285.6` | **2** | 2 | **`2,035.2`** (Council) | `898.2` (Battalion) | `32/16/3` (`256/260`) |
| **5** | [Arms Warrior](../classes/warrior-arms.md) | Melee | `1,131.3` | `1,286.3` | 0 | 1 | `1,371.4` (Nythus) | `909.2` (Gharalis) | `32/18/1` (`203/260`) |
| **6** | [Affliction Warlock](../classes/warlock-affliction.md) | Caster | `1,112.3` | `1,217.4` | 0 | 1 | `1,530.5` (Council) | `896.6` (Battalion) | `35/11/5` (`245/260`) |
| **7** | [Retribution Paladin](../classes/paladin-retribution.md) | Melee | `1,104.4` | `1,245.2` | 0 | 1 | `1,594.5` (Council) | `911.2` (Ala'ro) | `12/8/31` (`224/260`) |
| **8** | [Assassination Rogue](../classes/rogue-assassination.md) | Melee | `1,098.0` | `1,192.0` | 0 | 4 | `1,328.6` (Nythus) | `895.2` (Ala'ro) | `31/19/1` (`200/260`) |
| **9** | [Marksmanship Hunter](../classes/hunter-marksmanship.md) | Ranged | `1,086.3` | `1,182.5` | 0 | 0 | `1,388.6` (Council) | `899.7` (Battalion) | `5/41/5` (`192/260`) |
| **10** | [Survival Hunter](../classes/hunter-survival.md) | Hybrid | `1,068.1` | `1,226.0` | 0 | 0 | `1,414.6` (Council) | `852.4` (Gharalis) | `0/20/31` (`113/260`) |
| **11** | [Feral Druid](../classes/druid-feral.md) | Melee | `1,064.5` | `1,145.6` | 0 | 0 | `1,258.8` (Nythus) | `856.6` (Ala'ro) | `9/32/10` (`158/260`) |
| **12** | [Combat Rogue](../classes/rogue-combat.md) | Melee | `1,059.1` | `1,161.4` | 0 | 0 | `1,252.2` (Nythus) | `869.2` (Ala'ro) | `21/30/0` (`210/260`) |
| **13** | [Elemental Shaman](../classes/shaman-elemental.md) | Caster | `1,047.3` | `1,144.6` | 0 | 1 | `1,635.4` (Council) | `822.1` (Gharalis) | `32/11/8` (`177/260`) |
| **14** | [Fire Mage](../classes/mage-fire.md) | Caster | `1,029.6` | `1,153.9` | 0 | 0 | `1,543.3` (Council) | `818.8` (Battalion) | `17/31/3` (`205/260`) |
| **15** | [Beast Mastery Hunter](../classes/hunter-beast-mastery.md) | Ranged | `1,019.6` | `1,152.0` | 0 | 0 | `1,210.7` (Council) | `858.9` (Ala'ro) | `31/20/0` (`258/260`) |
| **16** | [Balance Druid](../classes/druid-balance.md) | Caster | `999.0` | `1,101.8` | 0 | 1 | `1,782.2` (Council) | `821.0` (Battalion) | `36/0/15` (`145/260`) |
| **17** | [Demonology Warlock](../classes/warlock-demonology.md) | Caster | `985.0` | `1,100.4` | 0 | 0 | `1,577.8` (Council) | `756.2` (Battalion) | `2/31/18` (`251/260`) |
| **18** | [Shadow Priest](../classes/priest-shadow.md) | Caster | `957.2` | `1,020.5` | 0 | 0 | `1,152.0` (Council) | `840.1` (Gharalis) | `14/3/34` (`162/260`) |
| **19** | [Destruction Warlock](../classes/warlock-destruction.md) | Caster | `923.5` | `1,052.6` | 0 | 0 | `1,594.4` (Council) | `712.2` (Battalion) | `7/11/33` (`179/260`) |
| **20** | [Frost Mage](../classes/mage-frost.md) | Caster | `840.5` | `1,001.5` | 0 | 0 | `1,689.6` (Council) | `674.9` (Battalion) | `18/0/33` (`180/260`) |
| **21** | [Guardian Druid](../classes/druid-guardian.md) | Tank | **`776.5`** | **`909.8`** | — | — | `910.8` (Nythus) | `606.5` (Ala'ro) | `9/32/10` (`192/260`) |
| **22** | [Protection Paladin](../classes/paladin-protection.md) | Tank | `679.0` | `814.7` | — | — | **`1,457.2`** (Council) | `532.6` (Wild King) | `0/35/16` (`117/260`) |
| **23** | [Protection Warrior](../classes/warrior-protection.md) | Tank | `677.5` | `793.2` | — | — | `882.3` (Bandalar) | `552.3` (Ala'ro) | `3/16/32` (`69/260`) |

### 2B. All 5 Healer Specs Ranked by Avg Top-20 Median HPS

| Rank | Spec | Avg Top-20 Median | Avg `#1` | `#1` Bosses | Top-3 Bosses | Peak Boss (Median) | Floor Boss (Median) | Core Hyjal Talent (`n/260`) |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- | :--- | :--- |
| **1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,175.5`** | **`1,355.4`** | **12** | **13** | **`1,420.8`** (Gloomlurker) | `984.2` (Sylvestris) | `11/0/40` (`98/260`) |
| **2** | [Holy Priest](../classes/priest-holy.md) | **`1,062.8`** | `1,279.7` | **1** | 12 | `1,273.7` (Gloomlurker) | `924.8` (Decay) | `20/31/0` (`145/260`) |
| **3** | [Restoration Shaman](../classes/shaman-restoration.md) | `884.8` | `1,043.2` | 0 | 11 | `1,027.8` (Ala'ro) | `716.0` (Wild King) | `0/10/41` (`205/260`) |
| **4** | [Holy Paladin](../classes/paladin-holy.md) | `820.2` | `954.5` | 0 | 2 | `1,049.1` (Ala'ro) | `657.2` (Wild King) | `31/7/13` (`124/260`) |
| **5** | [Discipline Priest](../classes/priest-discipline.md) | `785.4` | `913.4` | 0 | 1 | `925.3` (Gloomlurker) | `687.3` (Decay) | `31/20/0` (`238/260`) |

### 2C. Key Meta Takeaways
1. **The Big Three Melee Trio (`1,219–1,230` Avg Median):** [Fury Warrior](../classes/warrior-fury.md) (`1,230.0`, `#1` on *Sylvestris*, *Ala'ro*, *Gloomlurker* — `11/13` Top-3s!), [Subtlety Rogue](../classes/rogue-subtlety.md) (`1,229.5`, winning an astonishing **`8/13` `#1` boss crowns** across every ST/burst boss!), and [Enhancement Shaman](../classes/shaman-enhancement.md) (`1,219.6`, `7/13` Top-3s + `1,920.2` Council explosion!) define Hyjal's speedrun damage core.
2. **The AoE Meta Flip (`Bandalar` & `Council of Thorns`):** [Arcane Mage](../classes/mage-arcane.md) is the ONLY non-melee spec to win boss `#1` crowns — sweeping BOTH AoE bosses (`Bandalar 1,527.2`, `Council 2,035.2`). On `Council of Thorns`, [Balance Druid](../classes/druid-balance.md) (`1,782.2`), [Frost Mage](../classes/mage-frost.md) (`1,689.6`), [Elemental Shaman](../classes/shaman-elemental.md) (`1,635.4`), and even [Protection Paladin](../classes/paladin-protection.md) (`1,457.2`!) leapfrog all pure-ST melee specs.
3. **Tank DPS Hierarchy:** [Guardian Druid](../classes/druid-guardian.md) leads overall (`776.5` med) via Cat-weaving on off-tank fights (`Nythus 910.8`, `Wild King 866.1`), [Protection Warrior](../classes/warrior-protection.md) takes `#1` tank on `Bandalar` (`882.3`) & `Old Gloomlurker` (`826.4`) via `Cleave` + `Retaliation`, and [Protection Paladin](../classes/paladin-protection.md) crushes `Council of Thorns` (`1,457.2` med / `1,683.0` `#1`!).
4. **Healer Dominance:** [Restoration Druid](../classes/druid-restoration.md) (`1,175.5` avg med) wins **`12/13` bosses**, losing ONLY `Sylvestris & Stormwraith` to [Holy Priest](../classes/priest-holy.md) (`986.9` vs `984.2`). [Holy Paladin](../classes/paladin-holy.md) spikes to `#2` overall on *Ala'ro* (`1,049.1`) thanks to single-target NPC healing, while [Discipline Priest](../classes/priest-discipline.md) brings raid-wide `Power Infusion` + `PW:S`/`Divine Aegis` mitigation (`#3` on *The Wild King*).

---

## 3. All 13 Hyjal Summit Bosses — Mechanics, Top-20 Meta & Fight-Specific Tips

---

### 3.1 Bandalar, Summit Guardian (`3337`)

> **Creature Type:** Humanoid + Treant Adds (Plant) · **Fight Type:** Boss + Stacked Add-Wave AoE Burst  
> **Top-20 Median Duration:** `1:44–3:26` (median `2:04`) · **Speed Benchmarks:** `#10` `114.3s` | `#3` `104.6s` | `#1` `119.9s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Arcane Mage](../classes/mage-arcane.md) | **`1,527.2`** | **`1,822.0`** | `1,475.3` | `Yurii Mage` (Shoulda Been Horde) | `32/16/3` | `Draconic Infused Emblem [22268]`, `Eye of the Beast [13968]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,509.3` | `1,808.5` | `1,467.9` | `Imlomu Warr` (Progress) | `18/33/0` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,503.2` | `1,611.5` | `1,469.0` | `Maze Maze` (who) | `18/31/2` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Elemental Shaman](../classes/shaman-elemental.md) | `1,395.1` | `1,558.3` | `1,361.5` | `Robbie Dn` (Its Free) | `32/11/8` | `Jewel of the Guard Captain [270225]`, `Weakness Analyzer [272438]` |
| **DPS #5** | [Arms Warrior](../classes/warrior-arms.md) | `1,367.5` | `1,710.9` | `1,326.0` | `Ahl Aundoh` (bipolar) | `32/18/1` | `Darkmoon Card: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Protection Warrior](../classes/warrior-protection.md) | `882.3` | `964.9` | — | `Blue Shout` (Guild YJTCF) | `4/15/32` | `Adaptive Combat Assistant`, `Royal Seal` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,313.7`** | `1,563.7` | `1,238.8` | `Littlecat Ofc` (OnlyRats) | `11/0/40` | `Serenity Field`, `Royal Seal` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,162.5` | `1,548.6` | `1,116.4` | `Megsy Megs` (Refined) | `20/31/0` | `Royal Seal [18469]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **Scripted `Force of Nature [sp=1281765]` Treant Waves:** Wave 1 spawns at `~00:20`, with subsequent waves stacking onto Bandalar if left loose. Uncontrolled Treants shred AoE casters (`Hellfire`/`Hurricane`/`Arcane Explosion`) unless tanks snap-threat with `Consecration`/`Thunder Clap`/`Sapper` and Paladins cover `Blessing of Protection` on top AoE casters.
- **High Raid-Wide AoE + Dispel Pressure:** Requires rapid `Wild Growth`, `PoM` (`5.8 CPM` on `#1` Holy Priest), `Soul Warding PW:S`, and `Chain Heal` (`#1` Resto Shaman `48` Chain Heals in `2:05`!).

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Massive AoE Trinket Swap (`50` uses of `Chained Essence of Eranikus [item=10455]`!):** `13/20` Subtlety Rogues, `10/20` Prot Paladins, `7/20` Assassination, `5/20` Combat, and `#1` Balance Druid (`Flever Archdruid`, `101.0 DPS` from Eranikus alone + `65.5%` from `7× Hurricane`!) swap in `Chained Essence of Eranikus` for Treant waves!
- **Humanoid + AoE Proc Exploits:** Rogues run **`Royal Seal of Eldre'Thalas [item=18465]`** (`39/60` = `65%`, `19/20` Subtlety!) for `+45` AP vs Humanoids; **`Draconic Infused Emblem [item=22268]`** spikes to `17/20` on Arcane Mage (`46` total caster uses) because each multi-target AoE hit rolls the `8%` SP proc!
- **Opener `Gnomish Battle Chicken [item=10725]` (`21` uses, `9/20` Feral!):** As Boss #1 on the Normal route, melee parties pop `Battle Chicken` (`Battle Squawk [sp=23060]` `+5%` party attack speed) on pull before switching trinkets for later bosses.
- **Class AoE Blueprints:**
  - **Tanks (`Retaliation` + `Cleave`):** Classic+ Forever `Retaliation [sp=20230]` does NOT share CD with `Shield Wall`/`Recklessness` — `#1` Prot Warrior `Blue Shout` gained `+55.5 DPS` (`15` hits) from `Retaliation` + `14 Cleaves` + `12 Thunder Claps`!
  - **Casters:** [Frost Mage](../classes/mage-frost.md) `#1` ran `3/5/43` (`41.8%` Blizzard + `22.6%` Cone of Cold + `Draconic Emblem` + `BoP`); [Warlock](../classes/warlock-destruction.md) `#1` ran **`75.2%` Hellfire** (`12×` casts) + `Bane of Havoc`; [Balance Druid](../classes/druid-balance.md) channels `Barkskin [sp=22812]` + `Hurricane [sp=17402]` nonstop on every wave; [Elemental Shaman](../classes/shaman-elemental.md) weaves `Chain Lightning` (`28.3%`) + `Fire Nova` (`24.1%`) + `Magma Totem` (`17.8%`).
  - **Melee:** Fury/Arms replace `Heroic Strike` with `Cleave [sp=20569]` + `Whirlwind` + `Goblin Sapper Charge [item=10646]` (`5,363` dmg on `#1` Fury!); Feral drops `Sapper` IN Cat Form (`4,372` across 6 targets!).

---

### 3.2 Ancient of Decay (`3344`)

> **Creature Type:** Elemental · **Fight Type:** Pure Short-Duration Burn (`~70–75s`) + Spore Adds  
> **Top-20 Median Duration:** `1:05–1:48` (median `1:14`) · **Speed Benchmarks:** `#10` `70.8s` | `#3` `64.3s` | `#1` `75.0s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,315.7`** | **`1,404.8`** | `1,300.2` | `Established Vl` (cartel) | `12/8/31` | `Blackhand's Breadth [13965]`, `Rune of the Guard Captain [19120]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,245.1` | `1,379.3` | `1,222.6` | `Ahlaundoh Skelf` (Progress) | `18/33/0` | `DMC: Maelstrom [19289]`, `Gnomish Battle Chicken [10725]` |
| **DPS #3** | [Affliction Warlock](../classes/warlock-affliction.md) | `1,217.8` | `1,340.5` | `1,168.1` | `Rahoon Hunajas` | `35/11/5` | `Cleansed Vilebranch Icon [270276]`, `Weakness Analyzer [272438]` |
| **DPS #4** | [Arcane Mage](../classes/mage-arcane.md) | `1,215.5` | `1,290.9` | `1,173.7` | `Synatic Citanys` (wiggle) | `32/16/3` | `Draconic Infused Emblem [22268]`, `Eye of the Beast [13968]` |
| **DPS #5** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,202.9` | `1,319.7` | `1,160.5` | `Yogidiesel Sham` (Diamond) | `17/33/1` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `794.9` | `913.5` | — | `Forzed Aggro` (Infamous) | `9/32/10` | `Adaptive Combat Assistant [272437]`, `Heart of Wyrmthalak [22321]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,051.0`** | `1,200.8` | `993.3` | `Megs Megsy` (Refined) | `13/0/38` | `DMC: Blue Dragon [19288]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `924.8` | `1,023.5` | `898.1` | `Mirajane Soulburn` | `17/34/0` | `Burst of Knowledge [11832]`, `Royal Seal [18469]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Spore Explosion` & `Rotting Breath`:** Heavy Nature/Poison/Disease burst windows (`~0:27` Spore positioning, `~0:53` Rotting Breath). Tanks must face `Rotting Breath` cleanly away from melee while healers pre-roll **`Abolish Poison [sp=2893]`**, **`Abolish Disease [sp=552]`**, and **`Cleanse [sp=4987]`**.
- **Short-Kill Cooldown Clip Trap:** At `64–75s` kill times, holding 20s–30s cooldowns (`Death Wish`, `Eye of the Beast`, `Blackhand's Breadth`, `Rapid Fire`, `Bestial Wrath`) past `0:45` clips massive buff duration — and triple-stacking `Blackhand's Breadth` in the first `13s` wastes the rest of the burn!

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Elemental-Slayer Swaps (`12` uses of `Flamebreak Talisman [item=280071]`):** `+66` Agi for `30s` near Elementals (`#1` Feral `Teo Fang`!) + **`Old Gloomlurker Eye [item=278419]`** (`+15` NR + `+35` SP vs Elementals: `4/20` Shadow Priest, `2/20` Balance Druid) + Skyborne racial **`Elemental Insight [sp=1259707]`** (`+5%` vs Elementals).
- **Short-Burn `Gnomish Battle Chicken [item=10725]` (`22` uses — highest in Hyjal!):** `8/20` Fury Warriors (including `#1` `Ahlaundoh Skelf`) pop `Battle Chicken` on pull because a `65–70s` burn gets near-100% `Battle Squawk` uptime!
- **Tank & Healer Swaps:** [Protection Paladin](../classes/paladin-protection.md) surges to **`65%` (`13/20`) `23/28/0`** single-target Holy-shock/threat hybrid (vs `32%` zone avg!), [Guardian Druid](../classes/druid-guardian.md) hits **`90%` (`18/20`) `Adaptive Combat Assistant [item=272437]`**, and [Restoration Druid](../classes/druid-restoration.md) peaks at **`80%` (`16/20`) `Royal Seal of Eldre'Thalas [item=18470]`** (`+15` Nature Res + Heal!).
- **Zero-Mana-Concern Sprint:** Healers and casters skip conservation/downranking completely — burn max-rank `Holy Light R8` / `Regrowth R9` / `Arcane Blast` and gift `Innervate` to a DPS caster on pull!

---

### 3.3 Time-Lost Battalion (`3339`)

> **Creature Type:** Multi-Boss / Mixed Waves (`Astraea`, `Vaelorian`, `Basaltus`, `Huntress` adds) · **Fight Type:** Multi-Wave Gauntlet & Target-Swap Cleave  
> **Top-20 Median Duration:** `2:20–3:08` (median `2:37`) · **Speed Benchmarks:** `#10` `162.3s` | `#3` `219.5s` | `#1` `143.8s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`995.2`** | `1,022.6` | `972.6` | `Ananas Jaffa` (taas se huutaa) | `12/8/31` | `Heart of Wyrmthalak [22321]`, `Rune of the Guard Captain [19120]` |
| **DPS #2** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `992.7` | `1,059.2` | `966.2` | `Dax Xa` (Vexillum) | `17/33/1` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Fury Warrior](../classes/warrior-fury.md) | `970.2` | **`1,133.9`** | `945.9` | `Sopado One` (ego) | `18/33/0` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Assassination Rogue](../classes/rogue-assassination.md) | `963.6` | `1,035.1` | `935.2` | `Ardra Dax` (Tell my wife I love her) | `31/20/0` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #5** | [Arms Warrior](../classes/warrior-arms.md) | `944.7` | `1,064.1` | `924.1` | `Zsp Sheeni` (BAZOOKA) | `32/17/2` | `Hand of Justice [11815]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `648.1` | `778.3` | — | `Buffcat Nobear` (Exhausted) | `8/33/10` | `Blackhand's Breadth [13965]`, `Vilebranch Medallion [270275]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,038.0`** | `1,219.3` | `1,018.5` | `Nemnem Ceycey` (Hitokiri) | `13/0/38` | `Royal Seal [18470]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `966.7` | `1,327.3` | `917.3` | `Mortivius Magnificus` (DREAM) | `20/31/0` | `Cleansed Vilebranch Icon [270276]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **Loose-Add Pickup One-Shots (`Basaltus` & `Vaelorian`):** **`Basaltus`** melee swings hit clothies for **`4,843+` (`5,553` raw)** if loose during wave transitions (`0:25–0:30`!), while **`Vaelorian`** combos **`Phasic Rend [sp=1294938]` (`1,230`)** + back-to-back **`2,700–2,824` melee swings** (`5,792` in `2.2s`), deleting any melee DPS who pulls threat!
- **Heavy Magic Dispel Load (`Fel Kindling [sp=1290729]`):** Rapid Fire/Magic DoT ticks stack across the raid alongside Huntress `Glaive` hits (`~958`). Priests and Paladins must immediately dispel `Fel Kindling` while healers stay behind tanks (and press `Fade` on wave spawns!).

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Sustained Proc Trinket Meta:** Because wave transitions dilute short on-use burst windows, passive/PPM proc trinkets dominate: **`Heart of Wyrmthalak [item=22321]`** (`20/20` Combat, `19/20` Arms, `15/20` Sub), **`Darkmoon Card: Maelstrom [item=19289]`** (`10/20` Sub, `10/20` Assa), **`Hand of Justice [item=11815]`** (`15/20` Arms, `7/20` Fury), and **`Second Wind [item=11819]`** (`15/20` Resto Shaman!).
- **Talent Shifts:** [Subtlety Rogue](../classes/rogue-subtlety.md) locks **`12/8/31` (`17/20 = 85%`)** and [Holy Priest](../classes/priest-holy.md) spikes to **`20/31/0` (`16/20 = 80%`)** for instant `Soul Warding PW:S` on loose wave spawns and `Dispel Magic [sp=988]` throughput.
- **Wave-Transition Optimizations:**
  - **Hunters:** [Marksmanship](../classes/hunter-marksmanship.md) & [Beast Mastery](../classes/hunter-beast-mastery.md) multidot `Serpent Sting` on dying adds to chain **`Rapid Killing`** (`+20%` next shot + `100%` casting Spirit regen!) continuously across waves; [Survival](../classes/hunter-survival.md) pre-places `Explosive Trap` on spawn points between waves so the trap CD ticks before engage!
  - **Tanks:** Keep `Taunt`/`Growl`/`Challenging Shout` saved for exact `Basaltus` & `Vaelorian` spawn timestamps (`0:25` / `1:30`); pop `Retaliation [sp=20230]` when tanking multi-mob waves.

---

### 3.4 Sylvestris and Stormwraith (`3340`)

> **Creature Type:** Humanoid (Elf — `Sylvestris`) + Beast (`Stormwraith`) · **Fight Type:** 2-Target Twin-Boss Cleave & Movement  
> **Top-20 Median Duration:** `2:18–3:13` (median `2:32`) · **Speed Benchmarks:** `#10` `141.7s` | `#3` `150.9s` | `#1` `149.1s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Fury Warrior](../classes/warrior-fury.md) | **`1,259.3`** | **`1,436.6`** | `1,215.5` | `Mn Mn` (problem) | `18/33/0` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #2** | [Subtlety Rogue](../classes/rogue-subtlety.md) | `1,249.0` | `1,282.5` | `1,219.9` | `Threeraqi Exhausted` (Exhausted) | `14/6/31` | `Cleansed Vilebranch Medallion [270275]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Arms Warrior](../classes/warrior-arms.md) | `1,202.3` | `1,400.7` | `1,174.6` | `Ahl Aundoh` (bipolar) | `32/18/1` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,133.3` | `1,190.9` | `1,119.5` | `Tini Tin` (Food Court) | `17/33/1` | `Adaptive Combat Assistant [272437]`, `Heart of Wyrmthalak [22321]` |
| **DPS #5** | [Marksmanship Hunter](../classes/hunter-marksmanship.md) | `1,099.9` | `1,186.7` | `1,069.6` | `Waffl Fries` (Exhausted) | `5/41/5` | `Blackhand's Breadth [13965]`, `Wild God's Favor [278487]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `751.8` | `904.8` | — | `Mo Pawz` (TTK) | `9/32/10` | `Heart of Wyrmthalak [22321]`, `Adaptive Combat Assistant [272437]` |
| **Heal #1** | [Holy Priest](../classes/priest-holy.md) | **`986.9`** | `1,102.4` | `934.8` | `Dark Dawns` (cartel) | `20/31/0` | `DMC: Blue Dragon [19288]`, `Serenity Field [272439]` |
| **Heal #2** | [Restoration Druid](../classes/druid-restoration.md) | `984.2` | `1,195.1` | `936.3` | `Betsujin Druid` (Gibbons) | `11/0/40` | `Royal Seal [18470]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Ruination [sp=1272973]` Dispel & Cast-Cancel Trap:** Heavy magic debuff (`~15` dispels per kill) that interrupts/disrupts casters and healers if not dispelled immediately; avoid popping `Inner Focus` into an incoming `Ruination` tick!
- **Twin-Boss Melee Crits & `Storm Leap` Repositions:** Both bosses hit hard — tanks running low `Shield Block` or low `Demoralizing Shout` eat `14%+` melee crits (`Stormwraith` + `Sylvestris` overlap!). Keep tanks topped during `Storm Leap` movement gaps.

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **ONLY Hyjal Boss Where Beast-Slayer Trinkets Explode (`33` uses!):** Because `Stormwraith` is a **Beast**, **`Wild God's Favor [item=278487]`** (`+90` AP vs Beasts — won `#1` MM Hunter!) and **`Wild God's Blessing [item=291869]`** (`+20` NR + `+53` SP vs Beasts — `4/20` Shadow Priest, `4/20` Arcane Mage, `3/20` Balance Druid!) + Hunter **`4pc Wildstalker`** (`+60` AP vs Beasts) + `Potion of Beast Slaying` become massive swaps! Meanwhile **`Prism of Duality [item=278304]`** (`12` uses) hits `3×` on Elf `Sylvestris`!
- **ONLY Boss Where Holy Priest Beats Resto Druid (`986.9` vs `984.2`):** Spread split-boss movement + `Ruination` dispels favor instant `20/31/0` `Soul Warding PW:S` + `Renew R9` + `PoM`. Resto Druids push `18/0/33` to `30%` for dual-boss `Insect Swarm` + `Regrowth` tank coverage.
- **2-Target Cleave Optimizations:**
  - **Warriors:** `Sweeping Strikes` + `Whirlwind` + `Cleave` push Fury (`1,259.3`) and Arms (`1,202.3`) to `#1` & `#3` overall!
  - **[Guardian Druid](../classes/druid-guardian.md):** Maintain **5-stack `Lacerate` on BOTH bosses** (never `Swipe` on 2 targets!) while queueing `Maul` (`Heart of Wyrmthalak` `12/20`!).
  - **Hunters & Casters:** [Survival](../classes/hunter-survival.md) jumps to `80%` (`16/20`) `0/20/31`; Hunters replace `Aimed Shot` with `Multi-Shot [sp=2643]` on every `6s` CD and double-`Serpent Sting`; Balance Druids hold `~100%` `Moonfire` + `Insect Swarm` on both bosses (`36/0/15` `15/20`).

---

### 3.5 Priestess of the Eclipse (`3341`)

> **Creature Type:** Humanoid (Elf — `Anara Chillwind`) · **Fight Type:** High-Damage Single-Target Burn (`~75–95s`) + Dispel/Dodge Check  
> **Top-20 Median Duration:** `1:11–2:11` (median `1:35`) · **Speed Benchmarks:** `#10` `91.5s` | `#3` `87.2s` | `#1` `90.1s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,325.4`** | `1,416.2` | `1,315.8` | `Cron Ics` (Exhausted) | `14/6/31` | `Cleansed Vilebranch Medallion [270275]`, `Royal Seal [18465]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,256.5` | **`1,458.1`** | `1,193.4` | `Sopado One` (ego) | `18/33/0` | `Gnomish Battle Chicken [10725]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Assassination Rogue](../classes/rogue-assassination.md) | `1,167.3` | `1,277.5` | `1,153.1` | `Flapybara Capybara` | `31/19/1` | `Cleansed Vilebranch Medallion [270275]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Feral Druid](../classes/druid-feral.md) | `1,156.1` | `1,243.2` | `1,132.9` | `Pan Cakes` (cartel) | `9/32/10` | `Blackhand's Breadth [13965]`, `Rune of the Guard Captain [19120]` |
| **DPS #5** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,146.5` | `1,197.5` | `1,117.5` | `Tidepool Tidepooling` (TTK) | `17/31/3` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `796.6` | `890.7` | — | `Grub Tungtungtung` (Darksun) | `9/32/10` | `Blackhand's Breadth [13965]`, `Adaptive Combat Assistant [272437]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,231.5`** | `1,387.9` | `1,188.0` | `Seradelphine Skybunny` (MEGAPANZAS) | `11/0/40` | `Royal Seal [18470]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,011.8` | `1,120.3` | `957.4` | `Mortivius Magnificus` (DREAM) | `20/31/0` | `Cleansed Vilebranch Icon [270276]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Lunar Mark [sp=1271351]` + `Lunar Cascade [sp=1294848]` Lethal Combo:** `Lunar Mark` ticks for **`~700/s`** (3 stacks = fatal!) and overlaps with **`Lunar Cascade` (`1,415–1,504` bursts)**. Leaving `Lunar Mark` un-dispelled for `>7s` deals `>5,600` damage and kills melee outright — assign dedicated melee vs ranged dispel ownership (`Dispel Magic [sp=988]` / `Cleanse [sp=4987]`) before pull!
- **`Lunar Fire` & `Collapsing Star`:** Forces short bursts of positional dodging (`0:08–0:17`, `0:34–0:43`). Melee/tanks must pre-position cleanly (`Dash`/`Feral Charge`/`Intercept`) so dodge movement doesn't cause `9s+` dead-GCD droughts.

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Pure-ST Pet & Elf Swaps:**
  - **Humanoid/Elf:** Rogues lock **`Royal Seal of Eldre'Thalas [item=18465]`** (`39/60` = `65%`, `17/20` Sub, `12/20` Combat); Casters spike **`Prism of Duality [item=278304]`** (`15` uses, `3×` vs Elves!).
  - **Hunters (`16/32/3` MM & `16/10/25` SV Spike!):** Safe pet ST burn causes [Marksmanship](../classes/hunter-marksmanship.md) **`16/32/3` Hawk-Pet** to jump to `6/20` (`30%` vs `10%` zone avg — winning `#1` by `+209 DPS` over median!) and [Survival](../classes/hunter-survival.md) **`16/10/25` DW Melee** to jump to `7/20` (`35%` vs `17%` avg)! Use `Track Humanoids [sp=19883]`.
  - **Burst Chicken (`20` uses):** Fast `75–90s` burn lets Fury (`#1` `Sopado One`), Combat (`#1` `Doordash Eater`), and melee parties run `Gnomish Battle Chicken [item=10725]` on pull.
- **Healer Throughput Sprint:** `19/20` (`95%`) Holy Priests wear **`Serenity Field [item=272439]`**; Resto Druids blanket `Regrowth R9` + `Rejuv R10` onto `Lunar Mark` targets and `Wild Growth` every `Lunar Cascade`.

---

### 3.6 The Restoration of Ala'ro (`3342`)

> **Creature Type:** Humanoid (Elf) Waves (`Huntress Aelandra`, `Huntress Sylandris`, `Druids of the Talon`, `Elder Minderel`) · **Fight Type:** Multi-Phase Escort / Wave Gauntlet + NPC Heal-Check  
> **Top-20 Median Duration:** `2:38–4:37` (median `3:03`) · **Speed Benchmarks:** `#10` `157.3s` | `#3` `133.0s` | `#1` `155.3s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Fury Warrior](../classes/warrior-fury.md) | **`1,028.7`** | `1,102.4` | `999.3` | `Ptw Race` (Gaming Gang) | `18/33/0` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #2** | [Subtlety Rogue](../classes/rogue-subtlety.md) | `1,015.8` | `1,094.1` | `1,001.9` | `Slezi Docheri` (NONSTOP) | `13/7/31` | `DMC: Maelstrom [19289]`, `Royal Seal [18465]` |
| **DPS #3** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,004.0` | `1,061.0` | `986.0` | `Dax Xa` (Vexillum) | `17/33/1` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Arms Warrior](../classes/warrior-arms.md) | `966.5` | `1,030.7` | `924.3` | `Bewzt Ingtons` (Hey I Doubt It) | `32/18/1` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #5** | [Elemental Shaman](../classes/shaman-elemental.md) | `960.3` | **`1,122.2`** | `928.1` | `Dx Xdd` (Ranked Rehab) | `32/11/8` | `Cleansed Vilebranch Icon [270276]`, `Draconic Emblem [22268]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `606.5` | `710.7` | — | `Shorak Catbearman` (u n l u c k y) | `9/32/10` | `Heart of Wyrmthalak [22321]`, `Adaptive Combat Assistant [272437]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,097.8`** | `1,338.2` | `1,056.9` | `Plush Plushington` (eXample) | `19/0/32` | `Royal Seal [18470]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Paladin](../classes/paladin-holy.md) | **`1,049.1`** | `1,122.3` | `997.5` | `Lol Owned` (vc) | `31/7/13` | `Burst of Knowledge [11832]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Lunar Rage [sp=1306794]` / `[sp=1306811]` Melee Shredder (THE #1 Death Trap!):** Both `Huntress Aelandra` (`~0:27`) and `Huntress Sylandris` (`~0:46`, `15s` duration) trigger **`Lunar Rage`**, pulsing **`~2,390–2,454` damage every `1.0s`** (`>7,200` in `2.0s`!) to anyone in melee range. **Melee MUST disengage immediately** or pop `Divine Shield [sp=1020]` / `BoP` / `Evasion` / `Vanish` — losing 2 melee DPS at `1:00` adds **`+67s`** to the fight!
- **`Elder Minderel`'s `Crystallize [sp=1293889]` Phase-Push Trap:** `Elder Minderel` casts `Crystallize` (massive damage-reduction/shield phase — *never* waste DoTs or big CDs into shielded Minderel where `Death Coil` hits for `8`!) at `~2:25` and again at `~3:07`. **`#3 RATS` killed Ala'ro in `133.0s` BEFORE the 1st `Crystallize`**, and `#1`/`#10` kill before the 2nd (`155–157s`)!
- **`Druid of the Talon` `Debilitate [sp=1307882]` & NPC Healing:** Cleanse `Debilitate`/`Wither` and assign steady single-target heals onto NPC **Ala'ro** throughout the waves.

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Healer Meta Shakeup (Holy Paladin `#2` Overall at `1,049.1`!):** Single-target NPC healing on Ala'ro launches [Holy Paladin](../classes/paladin-holy.md) (`1,049.1`) and [Restoration Shaman](../classes/shaman-restoration.md) (`1,027.8`) ahead of [Holy Priest](../classes/priest-holy.md) (`1,003.7`). Meanwhile **`4/20` [Discipline Priests](../classes/priest-discipline.md)** equip **`Dormant Heart of the Mountain [item=249473]`** (`Greater Heal` grants `+40` Heal / `+13` SP for `15s`, `[sp=1249119]`) — winning `#1` Disc (`Sera Zz`, `1,000.0 HPS`)!
- **Humanoid & Endurance Trinkets:** Rogues surge to **`42/60` (`70%`) `Royal Seal of Eldre'Thalas [item=18465]`** (`15/20` Sub, `15/20` Assa, `12/20` Combat); [Protection Paladin](../classes/paladin-protection.md) switches back to **`0/35/16` (`14/20 = 70%`)** for wave AoE threat; [Retribution Paladin](../classes/paladin-retribution.md) spikes `Darkmoon Card: Maelstrom` (`7/20`).
- **Cooldown Timing (`2:35–3:05`):** Pop 2-minute/3-minute CDs (`Bestial Wrath`, `Death Wish`, `Major Spellblasting Potion`) right on pull (`0:00–0:05`) so **CD #2 lands cleanly on `Elder Minderel`** to skip `Crystallize`!

---

### 3.7 Tracker Stillwind (`3343`)

> **Creature Type:** Humanoid (Elf) + Beast Companion · **Fight Type:** Single-Target + Pet Cleave, Traps & Movement  
> **Top-20 Median Duration:** `2:01–3:43` (median `2:13`) · **Speed Benchmarks:** `#10` `121.2s` | `#3` `124.1s` | `#1` `139.1s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,236.1`** | **`1,293.6`** | `1,222.8` | `Apoc Il` (Smooth) | `13/7/31` | `Cleansed Vilebranch Medallion [270275]`, `Royal Seal [18465]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,098.1` | `1,137.5` | `1,072.0` | `Levi Warrior` (Praxis) | `18/33/0` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Assassination Rogue](../classes/rogue-assassination.md) | `1,096.0` | `1,123.0` | `1,075.0` | `Oazley One` (Praxis) | `31/19/1` | `Cleansed Vilebranch Medallion [270275]`, `Royal Seal [18465]` |
| **DPS #4** | [Arms Warrior](../classes/warrior-arms.md) | `1,049.7` | `1,261.2` | `1,004.1` | `Dang Yo` (this is really bad) | `32/18/1` | `Hand of Justice [11815]`, `Heart of Wyrmthalak [22321]` |
| **DPS #5** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,043.4` | `1,096.4` | `1,020.9` | `Tguns Xl` (P H O E N I X) | `17/31/3` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `827.1` | `931.1` | — | `Tahlen Thefirst` (bipolar) | `8/33/10` | `Blackhand's Breadth [13965]`, `Cleansed Vilebranch Medallion` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,190.4`** | `1,322.6` | `1,158.5` | `Angua Swift` (Horizon) | `13/0/38` | `DMC: Blue Dragon [19288]`, `Royal Seal [18470]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,130.6` | `1,255.8` | `1,081.5` | `Megsy Megs` (Refined) | `20/31/0` | `Royal Seal [18469]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Freezing Trap`, `Howling Wind` Knockbacks & Heavy Bleeds:** `Freezing Trap` freezes tanks/melee (causing `5–7s` dead gaps if un-dispelled!) while `Howling Wind` forces melee/tank repositions (`0:55`, `1:32`). Paladins must snap-cast **`Blessing of Freedom [sp=1044]`** and **`Cleanse [sp=4987]`**, and Priests immediately **`Dispel Magic [sp=988]`** trapped tanks/healers!
- **Sustained High HPS Pressure:** Both Resto Druid (`1,190.4`) and Holy Priest (`1,130.6`) face heavy bleed + knockback raid damage — `Enchant Boots - Minor Speed` pays huge dividends on movement casting.

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **`Prism of Duality [item=278304]` #1 Boss in Hyjal (`26` total uses!):** `3×` damage proc vs Elves spikes across Balance (`6/20`), Mages, Shamans, and Warlocks!
- **Peak Humanoid + Tank Swaps:** Rogues hit **`43/60` (`72%`) `Royal Seal [item=18465]`** (`19/20` Sub, `15/20` Assa, `9/20` Combat); [Protection Warrior](../classes/warrior-protection.md) hits `15/20` `Royal Seal [item=18466]` (`+30` Block Value + `+15` NR); [Guardian Druid](../classes/druid-guardian.md) jumps to `45%` (`9/20`) **`8/33/10`** + `14/20` `Blackhand's Breadth` + `7/20` `Behemoth Bones [item=280065]` for heavy Cat-weaving (`827.1` med, beating Prot War/Pal by `165–227` DPS!).
- **Niche Bleed-Clear Tech:** `1/20` Top-20 [Restoration Druids](../classes/druid-restoration.md) equip **`Luffa [item=19141]`** to instant-clear heavy bleeds!
- **Gap-Closer Discipline:** Warriors save `Intercept` and Feral Druids save `Feral Charge (Cat)` for exact `Howling Wind` / `Freezing Trap` recoveries (`0` bleed/Rip downtime!).

---

### 3.8 Old Gloomlurker (`3338`)

> **Creature Type:** Beast / Elemental Mist Adds · **Fight Type:** Heavy Raid-Rot Cleave Burn (`~1:45–2:00`) — **#1 Speedrun Opener (Pre-Clear Route!)**  
> **Top-20 Median Duration:** `1:37–2:23` (median `1:52`) · **Speed Benchmarks:** `#10` `121.0s` | `#3` `110.2s` | `#1` `133.9s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Fury Warrior](../classes/warrior-fury.md) | **`1,478.0`** | **`1,624.7`** | `1,397.2` | `Light User` (고인물) | `18/33/0` | `DMC: Maelstrom [19289]`, `Gnomish Battle Chicken [10725]` |
| **DPS #2** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,344.7` | `1,536.8` | `1,294.9` | `Kasler Jasler` (NeverEnding) | `17/34/0` | `Gnomish Battle Chicken [10725]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Elemental Shaman](../classes/shaman-elemental.md) | `1,287.9` | `1,373.9` | `1,220.5` | `Yopi Stormbeard` (II High) | `32/11/8` | `Cleansed Vilebranch Icon [270276]`, `Weakness Analyzer [272438]` |
| **DPS #4** | [Subtlety Rogue](../classes/rogue-subtlety.md) | `1,260.5` | `1,332.6` | `1,237.3` | `Masa Bosh` (Vexillum) | `12/8/31` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #5** | [Arms Warrior](../classes/warrior-arms.md) | `1,240.3` | `1,474.9` | `1,178.3` | `Ahl Aundoh` (bipolar) | `32/18/1` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Protection Warrior](../classes/warrior-protection.md) | `826.4` | `995.4` | — | `Gillas Vibes` (Aspire) | `1/18/32` | `Adaptive Combat Assistant [272437]`, `Royal Seal [18466]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,420.8`** | `1,545.9` | `1,383.1` | `Nyrdle Wastaken` (BAZOOKA) | `13/0/38` | `Royal Seal [18470]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | **`1,273.7`** | `1,414.3` | `1,234.6` | `Megsy Megs` (Refined) | `20/31/0` | `Royal Seal [18469]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **#1 Highest Median HPS Check in Hyjal Summit (`1,420.8` Resto Druid, `1,273.7` Holy Priest, `1,014.3` Resto Shaman, `925.3` Disc Priest!):** Relentless raid-wide rot + `Beseech the Mists` add waves push every healer spec to its peak median throughput of the entire raid!
- **Botched Pull / Evade Reset Trap:** Pulling before the entire raid has finished transitioning out of the Dark Forest triggers an evade reset (`~8–10s` combat + `86s+` reset idle = `1:35` wasted + burned cooldowns!). Always confirm 20/20 position before tank engage.

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Pre-Clear Speedrun Opener (`#1` & `#2`):** World `#1 not a good look` and `#2 Ashes` start their official speedrun clock RIGHT HERE — making `Gnomish Battle Chicken [item=10725]` (`12` uses; `#1` Fury `Light User` & `#1` Enh `Kasler Jasler`!) a prime pull swap!
- **Elemental + Beast Overlap:** **`Flamebreak Talisman [item=280071]`** (`+66` Agi for `30s` near Elementals) spikes to **`6/20` (`30%`) on Feral Druid** (`9` total uses); **`Old Gloomlurker Eye [item=278419]`** (`+35` SP vs Elementals) & Skyborne `Elemental Insight` (`+5%`) activate alongside Dwarf `Big Game Hunter` / Troll `Beast Slaying` (`+5%` vs Beasts)!
- **Cleave & Talent Swaps:** [Combat Rogue](../classes/rogue-combat.md) spikes **`16/35/0`** (`8/20 = 40%` vs `19%` zone avg) for `Blade Flurry` cleave; [Elemental Shaman](../classes/shaman-elemental.md) rockets to **`#3` overall (`1,287.9`)** via `Chain Lightning` + `Magma`/`Fire Nova` on stacked mist adds; [Protection Warrior](../classes/warrior-protection.md) beats Guardian (`826.4` vs `823.0`) on heavy melee + cleave rage generation!
- **Healer Sprint:** Burn mana aggressively for `~1:50` — `Serenity Field [item=272439]` (`18/20` Resto Druid!) + nonstop `Wild Growth R3` / `Regrowth R9` / `PoM` (`5.5+ CPM`) / `Prayer of Healing R4`.

---

### 3.9 Gharalis the Abyssal (`3345`)

> **Creature Type:** **UNDEAD** · **Fight Type:** Fear + Heavy Frost/Water/Nature Raid AoE + Scripted Stun (`Piercing Wail`)  
> **Top-20 Median Duration:** `1:29–2:51` (median `2:24`) · **Speed Benchmarks:** `#10` `88.9s` | `#3` `83.3s` | `#1` `88.6s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,079.8`** | **`1,159.6`** | `1,056.8` | `Apoc Il` (Smooth) | `13/7/31` | `Heart of Wyrmthalak [22321]`, **`Seal of the Dawn [13209]`** |
| **DPS #2** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `995.9` | `1,026.8` | `978.9` | `Rhoric Twist` (Wide Load) | `17/31/3` | `Blackhand's Breadth [13965]`, **`Seal of the Dawn [13209]`** |
| **DPS #3** | [Assassination Rogue](../classes/rogue-assassination.md) | `987.5` | `1,106.9` | `959.3` | `Poktimus Prime` (Copium Labs) | `31/19/1` | `Heart of Wyrmthalak [22321]`, **`Seal of the Dawn [13209]`** |
| **DPS #4** | [Retribution Paladin](../classes/paladin-retribution.md) | `985.7` | `1,056.7` | `969.7` | `Strowen Wrathbound` (DELETED) | `12/8/31` | `Heart of Wyrmthalak [22321]`, **`Rune of the Dawn [19812]`** |
| **DPS #5** | [Fury Warrior](../classes/warrior-fury.md) | `967.5` | `1,056.9` | `936.4` | `Warkog Forever` (Epiphany) | `18/33/0` | `Heart of Wyrmthalak [22321]`, **`Seal of the Dawn [13209]`** |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `666.4` | `759.0` | — | `Forzed Aggro` (Infamous) | `9/32/10` | **`Seal of the Dawn [13209]`**, `Adaptive Combat Assistant [272437]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,387.1`** | **`1,612.0`** | `1,335.2` | `치킨파괴자 아즈랗` | `11/0/40` | `Royal Seal [18470]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,215.8` | `1,401.4` | `1,150.3` | `Mortivius Magnificus` (DREAM) | `20/31/0` | `Cleansed Vilebranch Icon [270276]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Boiling Scream` (Fear) & Scripted `8s` `Piercing Wail [sp=1287735]` Stun:** `Gharalis` drops periodic AoE Fears (requiring pre-applied **`Fear Ward [sp=6346]`** on MT + healers, **`Tremor Totem [sp=8143]`**, `Berserker Rage [sp=18499]`, and `36 yd` max range for casters!) followed by a scripted **`8s` `Piercing Wail` stun** (~`1:20`) that freezes the raid during heavy water/frost/nature rot.
- **Highest `#1` Peak HPS in Hyjal (`1,612.0` Resto Druid!):** Intense raid-wide splash demands pre-rolled HoTs (`Regrowth R9`, `Rejuv R10`, `Renew R9`) *before* `Piercing Wail` locks out casts!

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **MANDATORY UNDEAD TRINKET SWAP (`379` Top-20 Uses Across All 23 DPS/Tank Specs!):**
  - **Physical DPS & Tanks:** Equip **`Seal of the Dawn [item=13209]`** (`+78` AP vs Undead — **`20/20` Sub, `20/20` Assa, `19/20` Feral, `18/20` Fury, `18/20` Combat, `17/20` MM, `16/20` BM, `16/20` Guardian!**). Copies 100% to Hunter pets & Hawks!
  - **Casters & Ret/Prot Paladins:** Equip **`Rune of the Dawn [item=19812]`** (`+46` SP vs Undead — **`19/20` Affliction, `19/20` Balance, `18/20` Destruction, `18/20` Fire, `16/20` Demo, `16/20` Elemental, `16/20` Shadow!** `#1` Ret Paladin & `#1` Arcane Mage both run `Rune of the Dawn`!).
- **Undead Gear & Class Kit Unlocks:** Swap in **`Abysswalker Greathammer [item=280206]`** (`3×` Holy proc vs Undead), **`Soulrip Staff [item=278229]`** (`3×` proc vs Undead), **`Bands of the Abyss [item=278435]`** (`+39` AP vs Undead), **`Footwraps of the Fallen Watch [item=278254]`**, and **`Totem of The Undergrove [item=278440]`**! Paladins ([Retribution](../classes/paladin-retribution.md) jumps to **`#4` DPS overall at `985.7`!** & [Protection](../classes/paladin-protection.md) beats Prot Warrior!) unlock **`Exorcism [sp=10314]`** on CD (`15s`) + **`Holy Wrath`**!
- **Talent Shifts:** [Survival Hunter](../classes/hunter-survival.md) spikes **`16/10/25`** DW Melee (`9/20 = 45%` vs `17%` zone avg) and [Protection Paladin](../classes/paladin-protection.md) ties `23/28/0` (`8/20`, `#1`) vs `0/35/16` (`8/20`).

---

### 3.10 Kathris the Haunted (`3346`)

> **Creature Type:** **UNDEAD** · **Fight Type:** Single-Target Undead + `Soul Tether`, Interruptible `Shriek` & Fear  
> **Top-20 Median Duration:** `1:41–3:24` (median `2:01`) · **Speed Benchmarks:** `#10` `122.7s` | `#3` `106.9s` | `#1` `125.3s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,244.8`** | **`1,339.6`** | `1,221.9` | `Apoc Il` (Smooth) | `13/7/31` | `Cleansed Vilebranch Medallion [270275]`, **`Seal of the Dawn [13209]`** |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,195.2` | `1,254.3` | `1,157.1` | `Wowthats Alotofdam` (BAZOOKA) | `18/33/0` | `Gnomish Battle Chicken [10725]`, **`Seal of the Dawn [13209]`** |
| **DPS #3** | [Retribution Paladin](../classes/paladin-retribution.md) | **`1,120.2`** | `1,218.5` | `1,089.5` | `픽슈 슈` | `12/8/31` | `Heart of Wyrmthalak [22321]`, **`Rune of the Dawn [19812]`** |
| **DPS #4** | [Arcane Mage](../classes/mage-arcane.md) | `1,073.7` | `1,234.2` | `1,052.2` | `Torrez Mage` (Ookers) | `32/16/3` | `Jewel of the Guard Captain [270225]`, **`Rune of the Dawn [19812]`** |
| **DPS #5** | [Feral Druid](../classes/druid-feral.md) | `1,058.0` | `1,117.5` | `1,026.5` | `Po Ot` (bipolar) | `9/32/10` | `Blackhand's Breadth [13965]`, **`Seal of the Dawn [13209]`** |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `675.1` | `746.6` | — | `Kaju Missiles` | `9/32/10` | **`Seal of the Dawn [13209]`**, `Adaptive Combat Assistant [272437]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,052.5`** | `1,311.8` | `1,019.4` | `Trop Jeune` (Two) | `13/0/38` | `DMC: Blue Dragon [19288]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `980.8` | `1,231.0` | `950.7` | `Sone Sb` (Two) | `20/31/0` | `Burst of Knowledge [11832]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Shriek [sp=1269546]` Interrupt Duty:** Must be kicked immediately (`Pummel`, `Kick`, `Earth Shock`, `Shield Bash`, backup `Feral Charge (Bear)`) — un-interrupted Shrieks silence/disrupt casters and spike raid damage.
- **`Soul Tether [sp=1270498]`, Curses, Fear & Soul Waves:** Forces immediate movement (`~1:10`, `~1:56`) to break `Soul Tether` while dispelling Curses (`Remove Curse [sp=2782]` / `Remove Lesser Curse`) and keeping `Fear Ward [sp=6346]` / `Tremor Totem [sp=8143]` active.

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **HIGHEST UNDEAD TRINKET ADOPTION IN THE GAME (`403` Top-20 Uses!):**
  - **`Seal of the Dawn [item=13209]`:** **`20/20` Combat, `20/20` Assa, `20/20` Sub, `19/20` Survival, `19/20` Fury, `19/20` Feral, `17/20` Arms, `16/20` Guardian!**
  - **`Rune of the Dawn [item=19812]`:** **`19/20` Demo, `19/20` Shadow, `19/20` Affliction, `19/20` Balance, `19/20` Fire, `18/20` Prot Paladin, `18/20` Destruction, `17/20` Elemental!**
- **Paladin Undead Showcase (`#3` Overall DPS!):** [Retribution Paladin](../classes/paladin-retribution.md) hits **`#3` overall (`1,120.2`)** and [Protection Paladin](../classes/paladin-protection.md) again beats Prot Warrior (`574.4` vs `568.8`) via `Exorcism [sp=10314]` on `15s` CD (`8–9` casts per `2:05` kill!) + `Holy Wrath` on BOTH soul waves!
- **Boss-Specific Talent Shifts:**
  - **[Holy Priest](../classes/priest-holy.md):** Peaks at **`85%` (`17/20`) `20/31/0`** (`Soul Warding PW:S` + `Renew R9` + `PoM`) to heal through `Soul Tether` forced movement!
  - **[Feral Druid](../classes/druid-feral.md):** ONLY Hyjal boss where **`8/33/10` (`13/20 = 65%`)** beats `9/32/10`, because swapping off `Vilebranch`/`Guard Captain` onto `Seal of the Dawn` shifts hit onto gear!
  - **[Marksmanship Hunter](../classes/hunter-marksmanship.md):** **`16/32/3` Hawk-Pet** jumps to **`6/20` (`30%`)** on safe ST uptime!
  - **[Restoration Druid](../classes/druid-restoration.md):** Mana drain + movement pushes **`Darkmoon Card: Blue Dragon [item=19288]`** to **`75%` (`15/20`)**.

---

### 3.11 Council of Thorns (`3347`)

> **Creature Type:** 4× Humanoid (Elf) Councilors (`Elder Sendariel`, `Lady Starsong`, `Mave Whisperwind`, `Baelin Ashleaf`) + Stacked `Treant` Waves (Plant) · **Fight Type:** 4-Boss Council + Nonstop Stacked AoE Marathon (**TOTAL META INVERSION!**)  
> **Top-20 Median Duration:** `2:12–4:44` (median `3:55`) · **Speed Benchmarks:** `#10` `151.4s` | `#3` `120.9s` | `#2` `143.4s` | `#1` `169.3s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Arcane Mage](../classes/mage-arcane.md) | **`2,035.2`** | **`2,666.4`** | `1,835.7` | `Texas Holdems` (Peace) | `32/16/3` | **`Prism of Duality [278304]`**, `Weakness Analyzer [272438]` |
| **DPS #2** | [Enhancement Shaman](../classes/shaman-enhancement.md) | **`1,920.2`** | **`2,644.1`** | `1,807.1` | `Crosis Purger` (Crusade) | **`17/34/0`** | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Balance Druid](../classes/druid-balance.md) | **`1,782.2`** | `2,081.4` | `1,649.1` | `Kaka Pollo` (Buen Intento) | **`33/0/18`** | `Jewel of the Guard Captain [270225]`, `Weakness Analyzer [272438]` |
| **DPS #4** | [Frost Mage](../classes/mage-frost.md) | **`1,689.6`** | **`2,530.4`** | `1,541.4` | `Tad Tad` (Strictly Business) | **`18/0/33`** | **`Prism of Duality [278304]`**, **`Smokey's Lighter [13171]`** |
| **DPS #5** | [Elemental Shaman](../classes/shaman-elemental.md) | **`1,635.4`** | `1,820.3` | `1,584.6` | `Psiko Thunderstruk` | **`31/4/16`** | `Jewel of the Guard Captain [270225]`, `Second Wind [11819]` |
| **Tank #1** | [Protection Paladin](../classes/paladin-protection.md) | **`1,457.2`** | **`1,683.0`** | — | `Mypally Sux` (cartel) | **`0/35/16`** | **`Defender's Grip [272440]`**, **`Chained Essence [10455]`** |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,235.2`** | `1,323.9` | `1,206.0` | `Lightwater Xx` (Goblin Status) | **`21/0/30`** | `DMC: Blue Dragon [19288]`, `Royal Seal [18470]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,032.1` | `1,117.3` | `994.6` | `Dark Dawns` (cartel) | `20/31/0` | `DMC: Blue Dragon [19288]`, `Serenity Field [272439]` |

*(Note how completely the meta flips: pure-ST kings [Feral Druid](../classes/druid-feral.md) `1,035.2`, [Assassination](../classes/rogue-assassination.md) `1,037.0`, and [Combat](../classes/rogue-combat.md) `1,091.1` sit at the BOTTOM of Council while [Protection Paladin](../classes/paladin-protection.md) averages `1,457.2` DPS!)*

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Elder Sendariel` — `Barkskin [sp=1289128]` DR Trap & `Force of Nature [sp=1281765]` Treants:** Sendariel refreshes **`Barkskin [sp=1289128]`** roughly every `20.6s` (up `95%+` of a long fight!), mitigating **`20–28%`** of damage taken. **NEVER tunnel single-target DPS into Barkskinned Sendariel** — tunneling Sendariel for 3 minutes costs `165–300` personal DPS! Simultaneously, Sendariel summons endless `Treant` waves (`Force of Nature`); failing to kill the council fast creates an exponential Treant snowball (a `4:12` fight spawns `7` waves / `898k` wasted Treant HP vs `#2 Ashes`'s `143.4s` kill!).
- **`Mave Whisperwind` — `Tranquility [sp=1280634]` (MUST INTERRUPT 100%) & `Rejuvenation [sp=1280564]` (MUST PURGE!):** One un-interrupted `Tranquility` resets the council's HP (`Pummel`/`Kick`/`Earth Shock`/`Shield Bash` rotation must go `100%`!). Equally deadly for clear speed: Mave spams **`Rejuvenation [sp=1280564]`** (`13+` casts, `63%` uptime if ignored!) — assign Shamans (`Purge`) + Priests (`Dispel Magic`) to strip every single `Rejuvenation` immediately!
- **`Baelin Ashleaf` — `Maul [sp=1289144]` Tank-Buster (`8,241` in `0.46s`!):** Bear-form melee swings (`2,815`) + **`Maul` (`4,514`)** + follow-up melee (`3,727`) delete tanks sitting below `80%` HP. Assign a dedicated tank healer, keep `Greater Stoneshield Potion [item=17540]` + `Shield Block` rolling (`0` unmitigated crits/crushes!), and maintain `100%` `Demoralizing Shout` / `Roar`.
- **`Lady Starsong` — Caster Boss (`Arcane` / `Moonfire`) & `Mass Insect Swarm [sp=1289133]`:** Deals `~530 DTPS` of magic damage onto her tank and blankets the raid in `Mass Insect Swarm` (`23+` cleanses/dispel casts needed!).
- **`Emerald Weakness [sp=1289126]` & `Astral Weakness [sp=1289131]` Vulnerability Debuffs:** Council mechanics apply massive magic-damage vulnerability stacks — the engine behind the `2,000–2,666` DPS AoE explosions!
- **The `3T / 4H` Comp Trap:** Adding a 3rd melee tank + 4th healer drops DPS to `13` players and stretches the fight from `2:00–2:30` to `4:12+` (`+100s` loss!). Top-10 clears stick strictly to **`2T / 3–4H`** (or `2T + 1 Warlock Caster-Tank`!).

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Warlock Caster-Tanking `Lady Starsong` Blueprint:**
  - If your raid wants to keep `2` standard tanks on `Baelin`/`Mave`/`Sendariel` without respeccing a Feral Cat to Bear, a [Demonology Warlock](../classes/warlock-demonology.md) (`Soul Link [sp=25228]` + `Demonic Pact` + `Demon Armor` + **Felhunter `Devour Magic [sp=19736]`**) cleanly holds `Lady Starsong` (`~532 DTPS`, `0` deaths!) by opening with pre-cast `Soul Fire` + `Searing Pain` spam and self-dispelling `Moonfire` via a clean `/cast [@player] Devour Magic` macro (never `/stopcasting`!).
  - **Warning:** Warlock-tanking drops that Warlock to `~243` DPS; speedrun clears that stack all 4 councilors with `2` tanks (`Prot Paladin` + `Prot Warrior`/`Guardian`) let ALL Warlocks channel nonstop **`Hellfire`** (`#1` Demo `Slap Slap` `0/31/20` dealt **`92.16%`** from `19× Hellfire` + `BoP` + `Smokey's Lighter`; `#1` Destro `Duotrex Armstrong` dealt **`82.56%`** from `18× Hellfire` + `9.01%` `Bane of Havoc`!).
- **Top-20 AoE Spec & Talent Swaps:**
  - **[Frost Mage](../classes/mage-frost.md) (`18/0/33`, `16/20` + `#1` `2,530.4 DPS`!):** `#1` `Tad Tad` ran `18/0/33` (`Blizzard` `67.2%` across `22` casts + `Cone of Cold` `18.7%` + `Frost Nova` `7×` + `Smokey's Lighter` `3.21%` + `Innervate` + `BoP`!).
  - **[Arcane Mage](../classes/mage-arcane.md) (`32/16/3`, `20/20`, `#1` `2,666.4 DPS`!):** Highest parse in all of Hyjal (`Prism of Duality [item=278304]` `3×` vs Elves + nonstop `Arcane Explosion`/`Flamestrike` spam!).
  - **[Enhancement Shaman](../classes/shaman-enhancement.md) (`17/34/0` jumps to `8/20 = 40%` + `#1` `2,644.1 DPS`!):** `2/2 Improved Stormstrike` gives `96.6%` mana regen uptime to fuel nonstop `Magma Totem` + `Fire Nova` + **`Dragonbreath Chili [item=15851]` (`252 DPS` alone under `Emerald Weakness [sp=1289126]`!)**.
  - **[Elemental Shaman](../classes/shaman-elemental.md) (`31/4/16` jumps to `8/20 = 40%` + `#1` `1,820.3 DPS`!):** `Fire Nova` (`39.6%`, `24×`) + `Magma Totem` (`32.7%`, `8×`) + `Chain Lightning` (`17.6%`, `23×`) + `Second Wind [item=11819]` mana sustain!
  - **[Balance Druid](../classes/druid-balance.md) (`33/0/18` `#1` `2,081.4 DPS`!):** `5/5 Nature's Focus` + `29× Hurricane [sp=17402]` (`88.7%` of total dmg!) + `3× Barkskin [sp=22812]` for pushback immunity!
  - **[Protection Paladin](../classes/paladin-protection.md) (`0/35/16` jumps to `17/20 = 85%`, `1,457.2` med / `1,683.0` `#1`!):** Consecration + Holy Shield + **`Defender's Grip Stabilizer [item=272440]` (`9/20 = 45%`)** + **`Chained Essence [item=10455]` (`8/20`)** + **`Smokey's Lighter [item=13171]` (`5/20`)** + **`Force of Will [item=11810]` (`4/20`)**!
  - **[Guardian Druid](../classes/druid-guardian.md) (`9/32/10`, `#1` `1,241.3 DPS`!):** High-SP **`Thorns [sp=9910]` (`294.4 DPS`)** + **`Retribution Aura` (`267.4 DPS`)** = `561.8` pure reflect DPS + `32.6 CPM Swipe`!
  - **[Retribution Paladin](../classes/paladin-retribution.md) (`#1` `2,355.2 DPS`!):** `Consecration` (`995.8 DPS` / `4,972` ticks!) + `Chained Essence [item=10455]` + `Smokey's Lighter [item=13171]` (`5/20`)!
  - **Hunters ([BM](../classes/hunter-beast-mastery.md) / [MM](../classes/hunter-marksmanship.md) / [SV](../classes/hunter-survival.md)):** Swap to **`Flask of Distilled Wisdom [sp=17627]` (`+2,000` Mana)**! Cast `0` Aimed/Sniper Shots — spam `Volley` (`23.3%` BM, `18.7%` SV) + `Multi-Shot` (`19–28×`) + `Explosive Trap` (`7×`, `25.6%` SV!) + step into melee for `Chained Essence [item=10455]` (`#1` MM `Miescha`, `1,441.1 DPS`!).
  - **[Restoration Druid](../classes/druid-restoration.md) (`21/0/30` `#1` `1,323.9 HPS`!):** Drops `Wild Growth` for **`Nature's Grace [sp=16880]`** (`1.227s` GCD on every crit!) spamming `78× Regrowth R9` + `37× Rejuv R10` + `12× Swiftmend`!
- **Top-20 AoE/Plant Trinket Swaps:** **`Chained Essence of Eranikus [item=10455]` (`54` uses — highest in Hyjal!)**, **`Smokey's Lighter [item=13171]` (`26` uses — `2×` Fire cone vs Plant Treants!)**, **`Prism of Duality [item=278304]` (`17` uses — `3×` vs Elf Councilors!)**, and **`Royal Seal [item=18465]` (`43/60` Rogues!)**.

---

### 3.12 Nythus the Dreambound (`3348`)

> **Creature Type:** **DRAGONKIN** · **Fight Type:** Single-Target + Emergency Add-Swap (`Crushing Bramble`) + `+100%` Damage & `+1000%` Mana Regen Windows  
> **Top-20 Median Duration:** `2:30–4:25` (median `2:58`) · **Speed Benchmarks:** `#10` `161.3s` | `#3` `154.0s` | `#1` `167.8s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,411.1`** | `1,458.6` | `1,395.8` | `Reiju Chwan` (Hysteria) | `12/8/31` | `Heart of Wyrmthalak [22321]`, `Royal Seal [18465]` |
| **DPS #2** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,399.9` | `1,471.7` | `1,360.8` | `Aluska Forever` (Fusion) | `17/33/1` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Fury Warrior](../classes/warrior-fury.md) | `1,387.3` | **`1,615.2`** | `1,346.9` | `Bousif Rage` (bipolar) | `18/33/0` | `Cleansed Vilebranch Medallion [270275]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Arms Warrior](../classes/warrior-arms.md) | `1,371.4` | `1,569.7` | `1,327.1` | `Shoop Shanghai` (Numen) | `32/18/1` | `Hand of Justice [11815]`, `Heart of Wyrmthalak [22321]` |
| **DPS #5** | [Assassination Rogue](../classes/rogue-assassination.md) | `1,328.6` | `1,418.7` | `1,292.3` | `Vynarian Rog` (Fusion) | `31/19/1` | `Cleansed Vilebranch Medallion [270275]`, `Royal Seal [18465]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | **`910.8`** | **`1,084.4`** | — | `안해 줘` (Ensemble) | `9/32/10` | `Blackhand's Breadth [13965]`, `Adaptive Combat Assistant [272437]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,283.2`** | `1,406.5` | `1,260.5` | `Phonics Form` | `11/0/40` | `Royal Seal [18470]`, `Second Wind [11819]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,139.2` | `1,415.9` | `1,109.5` | `Megsy Megs` (Refined) | `20/31/0` | `Royal Seal [18469]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **`Crushing Brambles [sp=1271000]` (THE #1 Raid Killer!):** Roots a player and ticks for **`1,203–1,733` every `1.5s`** (up to `6` ticks / `7,218+` damage over `7.5s` if ignored!). **ALL ranged + nearby melee must hard-swap to kill the `Crushing Bramble` add in `<3s`**, while healers immediately slam instant `PW:S` / `Swiftmend` / `Regrowth R9` / `Flash Heal` (NOT slow HoT-only ticks!) and trapped players use `Divine Shield` / `Ice Block` if low!
- **`Breath of Decay [sp=1315237]` (`6,431` Nature Breath, `3.0s` cast) + `Rootbound Agony [sp=1270260]` (`355/tick`) Tank-Buster:** Overlapping `Crushing Brambles` (`1,733`) + `Breath of Decay` (`6,431`) + `Rootbound Agony` (`355`) creates an **`8,815` damage spike inside `1.52s`**! Tanks MUST stay **topped `>9,500` HP** before every `3.0s` breath cast, maintain `Rumsey Rum Black Label [item=25804]` + `Nature Protection Potion` / `Adaptive Combat Assistant` / `Last Stand` / `Shield Wall` (never burn potion CD on `Greater Stoneshield` right before a **Nature** breath!), and never sit unbuffed at `6.6k` HP post-battle-rez. A dead MT also triggers `6,670` boss melee 1-shots onto top melee DPS!
- **`Emerald Lightning [sp=1296416]` (`~3:15+`):** Late-fight raid burst that punishes slow kills (`>3:00`).

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **MANDATORY DRAGONKIN CASTER SWAP — `Draconic Infused Emblem [item=22268]` (`93` Top-20 Uses — Highest in Hyjal!):** Because `Nythus` is **Dragonkin**, `Draconic Infused Emblem`'s `8%` spell-hit proc doubles to **`+70` Spell Power for `10s`**! Adopted by **`19/20` (`95%`) Arcane**, **`15/20` (`75%`) Fire**, **`11/20` Balance**, **`11/20` Frost**, **`10/20` Elemental**, **`8/20` Demo**, **`7/20` Prot Paladin**, and **`4/20` Affliction**!
- **THE TWO DREAM WINDOWS (`Unstable Dream` & `Dreamless Waking`) — Parse-Defining Execution:**
  1. **`Unstable Dream [sp=1270643]` (`~0:55`, Haste + `+1000%` Mana Regen):** Casters & Healers dump **MAX-RANK** spells nonstop (`Fireball`, `Arcane Blast`, `PoH R4`, `Regrowth R9`, `Renew R9`) — NEVER waste GCDs on `Life Tap`, `Evocation`, or downranked heals during `Unstable Dream`!
  2. **`Dreamless Waking [sp=1270648]` (`~1:25`, `10s` `+100%` Damage Amp!):** **THE single biggest parse multiplier in Hyjal Summit!** Hold/sync `Recklessness`, `Death Wish`, `Bestial Wrath`, `Rapid Fire`, `Blackhand's Breadth`, `Major Frenzy`/`Mighty Rage`/`Spellblasting` potions, `Elune's Light`, and fresh **`Summon Hawk`** casts (Hawks **snapshot** the `+100%` amp!) *inside* the exact `10s` window — popping CDs even `3s` late misses double damage!
- **Boss-Specific Talent & Trinket Shifts:**
  - **[Survival Hunter](../classes/hunter-survival.md):** **`16/9/26` DW Melee** surges to `8/20` (`40%` vs `13%` avg; `14/20` combined DW Melee!) + **`DMC: Maelstrom` (`9/20`)**!
  - **[Destruction Warlock](../classes/warlock-destruction.md):** Locks **`7/11/33` (`19/20 = 95%`)**; **[Holy Priest](../classes/priest-holy.md):** `17/34/0` jumps to `10/20` (`50%`); **[Guardian Druid](../classes/druid-guardian.md):** Hits its **highest Hyjal median (`910.8`, `+300` DPS over Prot War/Pal!)** via Cat-weaving (`15/20` `Blackhand's Breadth`!), and `#1` [Feral Druid](../classes/druid-feral.md) (`Po Ot`, `1,362.2 DPS`) won with **`Golden Banana [item=270226]`** (`+32` All Stats `30s` in Forest!).

---

### 3.13 The Wild King (`3349`)

> **Creature Type:** Humanoid (Elf — `Valdrus Blackthorne`) + Shapeshift Forms (`Spider Form`, `Wild Form [sp=1269150]`) · **Fight Type:** 3-Phase End-Boss Endurance Marathon (`~3:05–3:45`) + Ranged Spread & Tank-Swap Check  
> **Top-20 Median Duration:** `3:04–6:47` (median `3:25`) · **Speed Benchmarks:** `#10` `199.4s` | `#3` `185.9s` | `#2` `213.3s` | `#1` `212.2s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,286.8`** | **`1,362.9`** | `1,271.7` | `Noddle Xd` (Salt) | `13/7/31` | `Gnomish Battle Chicken [10725]`, `Royal Seal [18465]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,174.9` | `1,281.8` | `1,144.6` | `Liora Sch` (Innocence) | `18/33/0` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Assassination Rogue](../classes/rogue-assassination.md) | `1,154.5` | `1,252.9` | `1,129.8` | `Vynarian Rog` (Fusion) | `31/19/1` | `Cleansed Vilebranch Medallion [270275]`, `Royal Seal [18465]` |
| **DPS #4** | [Arms Warrior](../classes/warrior-arms.md) | `1,120.5` | `1,223.6` | `1,090.3` | `Dax Xo` (Vexillum) | `32/18/1` | `Blackhand's Breadth [13965]`, `Rune of the Guard Captain [19120]` |
| **DPS #5** | [Feral Druid](../classes/druid-feral.md) | `1,117.5` | `1,215.4` | `1,094.2` | `Java Pspspspsps` (Turtles) | `8/33/10` | `Blackhand's Breadth [13965]`, `Cleansed Vilebranch Medallion [270275]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | **`866.1`** | **`985.5`** | — | `Mo Pawz` (TTK) | `9/32/10` | `Blackhand's Breadth [13965]`, `Behemoth Bones [280065]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`996.1`** | `1,192.2` | `970.8` | `Voq Voq` (gon with the wind) | `11/0/40` | **`DMC: Blue Dragon [19288]`**, `Royal Seal [18470]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `988.1` | **`1,413.3`** | `939.4` | `Megsy Megs` (Refined) | `20/31/0` | `Royal Seal [18469]`, `Serenity Field [272439]` |

#### Key Deadly Mechanics & Wipe/Death Traps
- **Phase 1 & 2 (`Spider Form` — `Malignancy [sp=1269624]` & `Fixate`):** `Valdrus` shifts into `Spider Form` (`~0:38`, `~1:51`), applying **`Malignancy [sp=1269624]`** (heavy poison/disease cleanse load — `29+` cleanses per kill!) and `Fixate` kiting windows (`7–10s` movement bursts!).
- **Phase 3 (`Wild Form [sp=1269150]` at `~2:14` onward) — `Chain Lightning [sp=1269904]` 1-Shot Trap:** During `Wild Form`, Valdrus fires bounce-scaling **`Chain Lightning [sp=1269904]`**! **Stacked ranged players scale bounces up to `5,814` damage**, instantly 100-to-0 one-shotting full-HP casters (`4,804/4,927` HP!). **ENFORCE A STRICT `10+` YARD RANGED SPREAD** the moment `Wild Form` begins, and drop **`Grounding Totem [sp=8177]`** (`#1` Enh Shaman cast `2×`!) to eat targeted bolts!
- **`Dreamfall [sp=1269185]` & `Assimilation [sp=1269532]`:** Persistent raid-wide rot (`Dreamfall` ticks right alongside `Chain Lightning`!) and mana/heal pressure (`Assimilation`) — healers must stop low-rank proc-fishing (`Rejuv R1`) during active `Dreamfall`/`Malignancy` windows and swap to full `Renew R9` / `Wild Growth R3+R1` / `PoM` / `PW:S`.
- **`Dire Laceration [sp=1269603]` Tank Swap (`Wild Form`):** Applied every `~18s` to the active tank (`02:16`, `02:34`), requiring clean 2-tank (or brief Feral-Bear off-tank) swaps. **CRITICAL:** A [Feral Druid](../classes/druid-feral.md) covering a `10–15s` `Dire Laceration` pickup MUST **stay in `8/33/10` or `9/32/10` Cat talents** — respeccing `0/41/10` Bear while wearing Cat gear strips `Shredding Attacks 3/3` and loses **`-344` to `-418` DPS** (plus `4:37` of respec downtime!).

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Endurance Mana & `3:05+` Double-Cooldown Planning:**
  - **`Darkmoon Card: Blue Dragon [item=19288]` Mandatory for Resto Druids (`19/20 = 95%`!):** Longest fight in Hyjal (`3:04–6:47`) — `#1` [Restoration Druid](../classes/druid-restoration.md) `Voq Voq` (`11/0/40`), `#1` [Discipline Priest](../classes/priest-discipline.md) `Demi Boo` (`#3` healer overall at `757.4` beating Resto Shaman & Holy Paladin!), and long-kill casters rely on `Blue Dragon` + `2×` combat potions + `Demonic/Dark Rune`.
  - **Double 3-Minute Cooldowns:** Because kill times run `3:05–3:40`, fire **`Death Wish [sp=12328]`**, **`Bestial Wrath`**, **`Rage of the Farseer`**, and **`Elune's Light [sp=1259799]`** right at **`0:00–0:05`** so a **2nd full cast lands cleanly inside `3:00–3:15` Execute / `Wild Form`!**
- **Peak Humanoid/Elf + Guardian Cat-Weave Showcase:**
  - **Humanoid/Elf:** Rogues lock **`Royal Seal [item=18465]` (`43/60` = `72%`, `18/20` Sub, `13/20` Combat, `12/20` Assa)**; Casters run **`Prism of Duality [item=278304]` (`15` uses)**; Hunters run **`Track Humanoids [sp=19883]`** (`#1` MM `Tree Ranger` `16/32/3` Hawk-Pet beat median by `+171.5 DPS`!; `#1` BM swapped to `2/5 Efficiency` for mana endurance!).
  - **Guardian Druid Cat-Weaving Masterclass (`19/20` `Blackhand's Breadth`, `9/20` `8/33/10`, `6/20` `Behemoth Bones [item=280065]`!):** `#1` Guardian `Mo Pawz` (`985.5 DPS`) spent **`81.37%` of the fight in Cat Form** (`36 Shreds`, `16 Rakes`, `8 Rips`, `16 Shifting Powers`, `Thistle Tea`), shifting to Bear solely for `Dire Laceration` taunts!
  - **Protection Warrior Final Benchmark (`#1` `Gillas Vibes`, `1/18/32`, `741.3 DPS`):** Ran `Ironfoe [item=11684]` + `Royal Seal [item=18466]` (`13/20`) + `21` Executes (`149.7 DPS` in sub-20%!).
  - **Pre-Summoned `Inferno` & `Matron's Call`:** `#1` [Destruction Warlock](../classes/warlock-destruction.md) (`Schmidt Splatlack`) squeezed `11.6%` total damage from `Inferno` (`1` cast); Healers (`#1` Disc Priest & `#1` Resto Shaman) weave `Matron's Call` / `Fireball` during low-damage openers.
  - **Fear Control:** Keep `Tremor Totem [sp=8143]` and `Fear Ward [sp=6346]` ready for Fear overlaps alongside `Abolish Poison` / `Cleanse` on `Malignancy [sp=1269624]`.

---

## 4. Quick-Reference Hyjal Summit Raid Preparation Checklist

1. **Before Pull (`F1` or `Old Gloomlurker`):** Verify `20/20` Flasks (`Natural Aggression [sp=1293741]` / `Natural Accuracy [sp=1293740]` / `Supreme Power [sp=17628]` / `Distilled Wisdom [sp=17627]` / `Titans [sp=17626]`), stat `Well Fed` (`[sp=1248406–1249927]`) **PLUS stacking `Dragonbreath Chili [item=15851]`**, temp weapon stones/oils (stack with `Windfury Totem`!), and Neck enchants (`Agility +5 [ench=904]` / `Healing +11 / SP +4 [ench=8219]`). See [Consumables & Enchants](../mechanics/consumables-and-enchants.md).
2. **Bagged Mandatory Swap Trinkets (Zero Respecs!):**
   - **All Physical DPS & Tanks:** `Seal of the Dawn [item=13209]` (*Gharalis*, *Kathris*), `Chained Essence of Eranikus [item=10455]` (*Bandalar*, *Council*), `Royal Seal of Eldre'Thalas [item=18465]` (Rogues on 6 Humanoid bosses), `Wild God's Favor [item=278487]` (*Sylvestris & Stormwraith*), `Flamebreak Talisman [item=280071]` (*Decay*, *Gloomlurker*), `Smokey's Lighter [item=13171]` (*Council* Plants), `Gnomish Battle Chicken [item=10725]` (*Bandalar*, *Decay*, *Priestess*, *Gloomlurker*, *Nythus*, *Wild King*).
   - **All Casters:** `Rune of the Dawn [item=19812]` (*Gharalis*, *Kathris*), `Draconic Infused Emblem [item=22268]` (*Nythus* Dragonkin + *Bandalar* AoE), `Jewel of the Guard Captain [item=270225]` / `Cleansed Vilebranch Icon [item=270276]` (Forest baseline), `Prism of Duality [item=278304]` (6 Elf bosses — peaks on *Tracker Stillwind* & *Council*), `Wild God's Blessing [item=291869]` (*Sylvestris*), `Old Gloomlurker Eye [item=278419]` (*Decay*, *Gloomlurker*), `Smokey's Lighter [item=13171]` (*Council*).
   - **All Healers:** `Serenity Field [item=272439]`, `Darkmoon Card: Blue Dragon [item=19288]` (*Kathris*, *Council*, *The Wild King*), `Second Wind [item=11819]` (Mountainous 2×), `Royal Seal of Eldre'Thalas [item=18469/18470/18472]`, `Dormant Heart of the Mountain [item=249473]` (Disc on *Ala'ro*), `Luffa [item=19141]` (*Tracker Stillwind*).
3. **Hard-Locked Raid Assignments:** `Curse of Recklessness` (`13/13`), staggered `20s` `Blackhand's Breadth [sp=1318944]` rotation, `100%` `Tranquility` interrupts + `Rejuvenation` purges (*Council*), `<3s` `Crushing Bramble` swaps + `>9.5k` MT HP before `Breath of Decay` (*Nythus*), `Lunar Rage` melee disengage (*Ala'ro*), `Lunar Mark` melee dispels (*Priestess*), and `10+` yd ranged spread in `Wild Form` (*The Wild King*).

---

*Continue exploring:* [The Barrow Deeps (Zone 3003) Boss Encyclopedia](./barrow-deeps.md) · [2026-12-30 Weekly Meta Report](../meta/2026-12-30-weekly-meta.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Wiki Index](../index.md)
