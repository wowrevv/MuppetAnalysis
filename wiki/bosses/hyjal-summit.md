# Hyjal Summit (Zone 3002 — 20-Man, 13 Bosses) Boss Meta & Speedrun Encyclopedia

> **Wiki Pillar:** Boss Brain (`Zone 3002`, Alliance `<Muppets>`) · **Snapshot Date:** `2026-12-31` (`Patch 1.60.1+`) · **Source Data:** [`2026-12-30-zone3002-hyjal-top20.json`](../raw/weekly-meta/2026-12-30-zone3002-hyjal-top20.json) (28 specs × 13 bosses = `7,280` Top-20 WCL parses) + [Method.gg Hyjal Summit Guides](https://www.method.gg/wow-forever/raids) (`wiki/raw/method/hyjal-summit.md`, all 13 bosses)  
> **Related Pages:** [Wiki Index](../index.md) · [The Barrow Deeps (Zone 3003)](./barrow-deeps.md) · [Weekly Meta Report (2026-12-30)](../meta/2026-12-30-weekly-meta.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Sim APL Directory](../apls/README.md)

---

## 1. Zone Overview, Biome Rules & Speedrun Routing Meta

**Hyjal Summit (`Zone 3002`)** is Classic+ Forever's flagship **20-Man, 13-Boss outdoor raid** (average Top-10 clear item level `62–63`). Unlike the underground, Haunted/Cavernous [`The Barrow Deeps`](./barrow-deeps.md), Hyjal Summit is tagged **Outdoor + Forest/Grassland + Mountainous**, which fundamentally reshapes trinket BiS, Hunter/Druid scaling, and speedrun routing.

### 1A. Zone-Wide Biome, Alliance Utility & Global Mechanics Rules
- **Forest/Grassland Biome Multiplier (`13/13` Bosses):**
  - Casters get tripled Spell Power on **`Cleansed Vilebranch Icon [item=270276]`** (`+24` SP + `+7` Crit Rating).
  - Physical DPS get full outdoor area bonuses on **`Cleansed Vilebranch Medallion [item=270275]`** (`+42` AP + `+7` Hit Rating).
  - **`Golden Banana [item=270226]`** doubles to **`+32` All Stats for `30s`** in Forest/Grassland (`#1` Feral on *Nythus*).
- **Mountainous Biome Multiplier (`13/13` Bosses):**
  - Healer mana trinket **`Second Wind [item=11819]`** doubles its on-use mana return to **`126 MP/s` (`1,260` mana over `10s`)**, dramatically outperforming `Burst of Knowledge [item=11832]` for Resto Shamans, Resto Druids, and Holy Paladins in Hyjal.
- **Outdoor Zone Advantages:** Druids can cast **`Hurricane [sp=17402]`** and travel-form between camps, Hunters keep full pet/range space, and **`Dragonbreath Chili [item=12217]`** (`[sp=15851]`) stacks *on top of* stat `Well Fed` (`[sp=1248406]`–`[sp=1249927]`) for free zero-slot-cost Fire-proc DPS (post-nerf `0%` SP scaling, so always eat it on melee/tanks without chasing pre-nerf SP-scaled proc parses). See [Consumables & Enchants](../mechanics/consumables-and-enchants.md).
- **Raid-Wide `RaidCrit` Rule (`Leader of the Pack [sp=24932]` & `Moonkin Aura [sp=24907]`):** On Classic+ Forever (`buffs_auto_gen.go`), **BOTH `Leader of the Pack [sp=24932]` and `Moonkin Aura [sp=24907]` are `45 yd` RAID-WIDE AND grant the EXACT SAME `+3%` ALL Crit (Melee, Ranged, AND Spell)** in the mutually exclusive `RaidCrit` (`SingleAura`) slot. Dynamic swaps between `Moonkin` and `LotP` lose **ZERO** crit for either melee or casters, no party placement is required, and WCL omits untouched `100%`-uptime passive raid auras when no Druid shifts form mid-fight (always verify Druid form uptime before flagging missing crit!).
- **Alliance Toolkit Advantage (Paladins + Dwarf Shamans + Racials):** On Classic+ Forever, Alliance fields **BOTH Paladins AND Dwarf Shamans** alongside high-impact defensive/rotational racials:
  - **Dwarf:** `Stoneform [sp=20594]` (clears & grants `8s` immunity to Bleeds, Poisons, and Diseases + `-10%` Physical damage taken — clutch on *Decay*, *Sylvestris*, *Ala'ro*, *Tracker Stillwind*, *Gharalis*, *Council*, and *The Wild King*), `Big Game Hunter [sp=1259721]` (`+5%` vs Beasts), and `Artisan's Precision [sp=1259719]` (`+1%` All Hit).
  - **Human:** `Will to Survive [sp=1259718]` (breaks Stuns on `3m` CD — clutch on *Ala'ro* `Cyclone`, *Tracker* `Freezing Arrow`, *Gharalis* `Piercing Wail`, and *Wild King* `Savage Slam`), `Ruthless [sp=20597]` (`+1%` All Crit), and `The Human Spirit [sp=20598]` (`+10%` Spirit).
  - **Gnome:** `Escape Artist [sp=20589]` (breaks Roots/Snares with brief immunity — clutch on *Bandalar* `Entangling Roots`, *Battalion* `Curse of the Mountain`, *Sylvestris* `Storm Leap`, *Gharalis* `Reeking Miasma`, and *Council* `Hurricane`), `Expansive Mind [sp=20591]` (`+5%` Max Mana / `105` Rage / `105` Energy), and `Eureka!` (`-10%` cost + `+10%` direct/channeled dmg for `8s`, `2m` CD).
  - **Night Elf:** `Elune's Light [sp=1259799]` (`+10%` All Crit for `15s`, `3m` CD off-GCD — sync with *Nythus* `Dreamless Waking`, *Gharalis* Kathris burn, and *Wild King* double-3m windows), `Shadowmeld [sp=20580]` (in-combat threat drop, `2m` CD), and `Quickness [sp=20582]` (`+1%` Dodge / `+2%` movement speed).
  - **High Order Skyborne:** `Wind Blessed [sp=1259710]` (`+2%` All Haste), `Elemental Insight [sp=1259707]` (`+5%` vs Elementals), `Read Leyline [sp=1259705]` (`+50%` regen `15s` — never overlap with `Innervate`), and `Walk on Air [sp=1259416]` (fall-damage glide on knock-ups).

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
- **`Underdusk Frenzy` Fish (`Old Gloomlurker` → `Gharalis`):** On normal runs, **stack and AoE the fish in one clean `40–48s` pull** (`#10` killed `390k` HP with `0` deaths) — or use `Mind Soothe [sp=10953]` / `Soothe Animal [sp=9901]` + `Aquatic Form [sp=1066]` to collect the 4 Pearls without pulling fish (`Underdusk Frenzy` packs hit hard enough to shred loose swimmers!).
- **High-Density Chaining & Interrupts:** Chain the `Sylvestris` corridor into **1–2 pulls** (`#10` did 1 pull in `2:58`), never trickle-pull the `Snow Giant` ridge (avoid `Blackthorne Ranger` `Rain of Arrows [sp=1323243]` & `Priestess of the Moon` `Starfall [sp=1300354]` / `Renew [sp=1289450]` free-casting), and assign kicks/interrupts to `Rotting Keeper` (`Wrath [sp=1289530]`), `Druid of the Talon` (`Wrath [sp=1331071]`), and `Priestess of the Moon` (`Starfall`). Focus down `Steelbark Ancient` outside `Steelbark Skin` (`50–63%` mitigation!).

---

### 1C. Composition Meta & Mandatory Raid Debuff Checklist
- **Tank / Healer Ratios:** Across the Top-10 speed leaderboard, **8/10 run `2T / 4H / 14 DPS`** (`#1, #2, #4, #6–#10`) and **2/10 run `2T / 3H / 15 DPS`** (`#3 RATS 49:53`, `#5 BLOCKBUSTER 53:02`). **ZERO Top-25 guilds run `3T / 4H`** — adding a 3rd dedicated tank or swapping a DPS into healing spec on `Council of Thorns` destroys clear speed (`+1:40` boss time + `6:00+` respec idle). Use a [Feral Druid](../classes/druid-feral.md) (`8/33/10` or `9/32/10`) or [Guardian Druid](../classes/druid-guardian.md) (`9/32/10` Cat-weaving) for any brief 3rd-target pickup (e.g. *Wild King* `Dire Laceration [sp=1269603]`) without ever respeccing mid-raid.
- **Class Stack Signature (`#1`, `#3`, `#10`):** **`2–3` Dwarf Shamans** (`Windfury Totem [sp=10610]` + Strength of Earth for BOTH melee parties + `2×` `Tremor Totem [sp=8143]` / `Grounding Totem [sp=8177]` / `Purge`), **`3–5` Warriors** (Fury/Arms cleave + Prot MT), **`1` Mage**, **`1–2` Paladins** (`Blessing of Protection [sp=10278]`, `Blessing of Freedom [sp=1044]`, `Cleanse [sp=4987]`, `Holy Wrath [sp=429146]`), and **`1–2` Priests** (`Resto Druid` + `Holy Priest` anchor HPS).
- **Mandatory Raid Debuffs & Rotations (Forever 2-Bucket Armor Rule!):**
  - **Major Armor Reduction (`-2,250` Armor):** **`Sunder Armor [sp=11597]`** (`95–97%` uptime) or 5CP `Expose Armor`.
  - **Minor Armor Reduction (`-505` Armor — DO NOT STACK!):** **`Faerie Fire [sp=9907]`** **OR** **`Curse of Recklessness [sp=11717]`** (`-505` Armor each; they occupy the **same exclusive Minor Armor bucket** and do **NOT** stack on Classic+ Forever! Let Druids maintain `Faerie Fire [sp=9907]` `96%+` so Warlocks only cast `Curse of Recklessness [sp=11717]` if no Druid covers a target or to stop fleeing trash, freeing Warlocks for `Curse of Agony` / `Curse of the Elements`!).
  - **All-School Magic Debuff:** **`Curse of the Elements [sp=1311680]`** (`97–98%` uptime — covers **ALL 6 magic schools including Shadow** on Classic+ Forever!).
  - **`Blackhand's Breadth [sp=1318944]` (`+5%` Crit Target Debuff, `20s` duration):** Stagger strictly on a **`20s` call rotation** (`0:02` → `0:22` → `0:42` → `1:02` → `1:22`). `#2 Ashes` achieves **`45.60%`** average uptime across all 13 bosses; overlapping casts overwrites the single shared debuff slot and wastes the entire raid-wide crit buff.
  - **Tank & Raid Debuffs:** **`Demoralizing Shout [sp=11556]`** (`#1` holds `72.0%`) + **`Thunder Clap [sp=11581]`** (`56–62%`) + **`Judgement of Wisdom [sp=20355]` / `Judgement of the Crusader [sp=20303]` / `Judgement of Light [sp=20346]`**.
  - **Paladin Auras:** Never camp `Fire Resistance Aura [sp=19900]` on Nature/Arcane/Shadow bosses — lock **`Devotion Aura` + `Concentration Aura [sp=19746]` + `Retribution Aura [sp=10301]`** (which also spikes tank AoE reflect damage on `Bandalar` & `Council of Thorns`, while `Devotion Aura` directly mitigates Physical raid AoE on `Old Gloomlurker` & `Gharalis`!).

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
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets *(Alliance Equivalents)* |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Arcane Mage](../classes/mage-arcane.md) | **`1,527.2`** | **`1,822.0`** | `1,475.3` | `Yurii Mage` | `32/16/3` | `Draconic Infused Emblem [22268]`, `Eye of the Beast [13968]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,509.3` | `1,808.5` | `1,467.9` | `Imlomu Warr` (Progress) | `18/33/0` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,503.2` | `1,611.5` | `1,469.0` | `Maze Maze` (who) | `18/31/2` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Elemental Shaman](../classes/shaman-elemental.md) | `1,395.1` | `1,558.3` | `1,361.5` | `Robbie Dn` (Its Free) | `32/11/8` | `Cleansed Vilebranch Icon [270276]`, `Weakness Analyzer [272438]` |
| **DPS #5** | [Arms Warrior](../classes/warrior-arms.md) | `1,367.5` | `1,710.9` | `1,326.0` | `Ahl Aundoh` (bipolar) | `32/18/1` | `Darkmoon Card: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Protection Warrior](../classes/warrior-protection.md) | `882.3` | `964.9` | — | `Blue Shout` (Guild YJTCF) | `4/15/32` | `Adaptive Combat Assistant`, `Royal Seal` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,313.7`** | `1,563.7` | `1,238.8` | `Littlecat Ofc` (OnlyRats) | `11/0/40` | `Serenity Field`, `Royal Seal` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,162.5` | `1,548.6` | `1,116.4` | `Megsy Megs` (Refined) | `20/31/0` | `Royal Seal [18469]`, `Serenity Field [272439]` |

#### Buffs / Debuffs & Rotation Impact
- **`Force of Nature [sp=1250316]` / `[sp=1281782]` (`~0:15–0:20`, then every `60s`):** Summons `7×` Treants (`~30k` HP each). **Rotation/CD Hold:** Hold AoE bursts (`Hurricane [sp=17402]`, `Hellfire`, `Fire Nova`, `Whirlwind`, `Chained Essence of Eranikus [item=10455]`, `Goblin Sapper Charge [item=10646]`) for `~2s` until off-tanks pull Treants onto Bandalar, then hard-cleave/AoE Treants down first. **Healer Threat Trap:** Fresh Treants snap straight to healers — Paladins pre-watch **`Blessing of Protection [sp=10278]`** (and Night Elves can drop aggro with `Shadowmeld [sp=20580]`).
- **`Entangling Roots [sp=1250381]` (`~0:45`, every `60s`) → `Heaven's Wrath [sp=1250387]` / `[sp=1250396]` (`~0:48`, `3–5s` later):**
  - `Entangling Roots` is a `9s` **Magic root** cast `3–5s` BEFORE `Heaven's Wrath` marks **3 players** (`5s` detonation warning, **`10 yd`** heavy AoE splash).
  - **Dispel & Movement Rotation:** Priests (`Dispel Magic [sp=988]`) & Paladins (`Cleanse [sp=4987]`) MUST **insta-dispel `Entangling Roots`** (Gnomes snap **`Escape Artist [sp=20589]`**, Paladins **`Blessing of Freedom [sp=1044]`**, Druids powershift) before `Heaven's Wrath` detonates! Ranged/healers pre-spread `>=10 yd` on the lower platform to keep `100%` cast uptime; marked melee have `5s` to step `>10 yd` out and gap-close right back in.
- **`Wild Slash [sp=1250494]` (every `~20s`, Frontal Tank-Buster):** Lethal frontal cone (`5–6k+` danger threshold). Face boss strictly away from raid; tanks pop `Last Stand [sp=12975]` / `Templar's Bulwark [sp=1311015]` / `Shield Block` / Dwarf `Stoneform [sp=20594]` if hovering near `5–6k` HP, and healers pre-cast big heals into the `20s` cadence.
- **`Thorns Aura [sp=1330887]` (Melee Reflect):** Constant melee chip damage on Bandalar — bounce `Prayer of Mending [sp=1240827]` / `Wild Growth` / `Chain Heal` (`48` casts in `2:05` on `#1` Resto Shaman!) across melee; if dipping low near `Heaven's Wrath`, shift swings onto Treants until topped.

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

> **Creature Type:** Elemental · **Fight Type:** Pure Short-Duration Burn (`~70–75s`) + Controlled Spore Dispel  
> **Top-20 Median Duration:** `1:05–1:48` (median `1:14`) · **Speed Benchmarks:** `#10` `70.8s` | `#3` `64.3s` | `#1` `75.0s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets *(Alliance Equivalents)* |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,315.7`** | **`1,404.8`** | `1,300.2` | `Established Vl` (cartel) | `12/8/31` | `Blackhand's Breadth [13965]`, `Cleansed Vilebranch Medallion [270275]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,245.1` | `1,379.3` | `1,222.6` | `Ahlaundoh Skelf` (Progress) | `18/33/0` | `DMC: Maelstrom [19289]`, `Gnomish Battle Chicken [10725]` |
| **DPS #3** | [Affliction Warlock](../classes/warlock-affliction.md) | `1,217.8` | `1,340.5` | `1,168.1` | `Rahoon Hunajas` | `35/11/5` | `Cleansed Vilebranch Icon [270276]`, `Weakness Analyzer [272438]` |
| **DPS #4** | [Arcane Mage](../classes/mage-arcane.md) | `1,215.5` | `1,290.9` | `1,173.7` | `Synatic Citanys` (wiggle) | `32/16/3` | `Draconic Infused Emblem [22268]`, `Eye of the Beast [13968]` |
| **DPS #5** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,202.9` | `1,319.7` | `1,160.5` | `Yogidiesel Sham` (Diamond) | `17/33/1` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `794.9` | `913.5` | — | `Forzed Aggro` (Infamous) | `9/32/10` | `Adaptive Combat Assistant [272437]`, `Heart of Wyrmthalak [22321]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,051.0`** | `1,200.8` | `993.3` | `Megs Megsy` (Refined) | `13/0/38` | `DMC: Blue Dragon [19288]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `924.8` | `1,023.5` | `898.1` | `Mirajane Soulburn` | `17/34/0` | `Burst of Knowledge [11832]`, `Royal Seal [18469]` |

#### Buffs / Debuffs & Rotation Impact
- **`Rotting Breath [sp=1258572]` (Frontal Cone, Tank Swap) + `Putrid Strike [sp=1258277]` (`~3k` instant slam):**
  - `Rotting Breath` reduces **healing taken by `-25%` per stack for `30s`** (stacks if not swapped!). Face boss strictly away from raid and **taunt swap every `1–2` stacks** so no tank eats `Putrid Strike` at `-50%+` healing taken.
- **`Mycosis [sp=1258971]` / `[sp=1258747]` → `Spore-Scarred [sp=1258753]` (CONTROLLED-DISPEL TRAP!):**
  - Applied repeatedly to **2 random players**, ticking moderate Nature damage every `1s` until dispelled.
  - **NEVER INSTANT-DISPEL IN THE STACK!** Dispelling `Mycosis` spawns a permanent **mushroom patch** at the player's location that deals Nature damage, **re-applies `Mycosis`**, and applies **unremovable stacking `Spore-Scarred [sp=1258753]` (`+20%` Nature damage taken per stack!)**.
  - **Execution:** Marked players run to the **pre-assigned drop side** first, then healers dispel (`Cleanse [sp=4987]` / `Abolish Poison [sp=2893]` / `Dispel Magic [sp=988]`; Dwarves can self-clear at the drop edge with `Stoneform [sp=20594]`!). Keep the opposite travel lane 100% clear; drag boss away once the drop side fills up.
- **`Putrefaction [sp=1258974]` (every `30–40s`, `7s` channel):** Boss channels for `7s`, spawning exploding mushrooms underfoot (despawn after exploding). **Rotation impact:** Stack tightly on the ranged/melee group leader and **inch-step as little as possible** into the clean travel lane while weaving instants (`Fire Blast`, `Moonfire`, `Shock`, melee uptime never drops!) — erratic sprinting kills caster GCDs and collides mushrooms across teammates.
- **Short-Kill Cooldown Clip Trap (`64–75s`):** Fire `20–30s` CDs (`Death Wish [sp=12328]`, `Eye of the Beast`, `Rapid Fire`, `Bestial Wrath`, `Elune's Light [sp=1259799]`) early and stagger `Blackhand's Breadth [sp=1318944]` at `0:02` / `0:22` / `0:42` — popping late clips duration, and triple-stacking Breadth inside `13s` wastes the rest of the burn!

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Elemental-Slayer Swaps (`12` uses of `Flamebreak Talisman [item=280071]`):** `+66` Agi for `30s` near Elementals (`#1` Feral `Teo Fang`!) + **`Old Gloomlurker Eye [item=278419]`** (`+15` NR + `+35` SP vs Elementals: `4/20` Shadow Priest, `2/20` Balance Druid) + High Order Skyborne racial **`Elemental Insight [sp=1259707]`** (`+5%` vs Elementals).
- **Short-Burn `Gnomish Battle Chicken [item=10725]` (`22` uses — highest in Hyjal!):** `8/20` Fury Warriors (including `#1` `Ahlaundoh Skelf`) pop `Battle Chicken` on pull because a `65–70s` burn gets near-100% `Battle Squawk` uptime!
- **Tank & Healer Swaps:** [Protection Paladin](../classes/paladin-protection.md) surges to **`65%` (`13/20`) `23/28/0`** single-target Holy-shock/threat hybrid (vs `32%` zone avg!), [Guardian Druid](../classes/druid-guardian.md) hits **`90%` (`18/20`) `Adaptive Combat Assistant [item=272437]`**, and [Restoration Druid](../classes/druid-restoration.md) peaks at **`80%` (`16/20`) `Royal Seal of Eldre'Thalas [item=18470]`** (`+15` Nature Res + Heal!).
- **Zero-Mana-Concern Sprint:** Healers and casters skip conservation/downranking completely — burn max-rank `Holy Light R8` / `Regrowth R9` / `Arcane Blast` and gift `Innervate` to a DPS caster on pull!

---

### 3.3 Time-Lost Battalion (`3339`)

> **Creature Type:** Multi-Boss / Mixed Waves (`Vaelorian`, `Basaltus`, `Astraea`, `Huntress` adds) · **Fight Type:** 2-Cycle Rotating Multi-Boss Gauntlet & Shield Burn  
> **Top-20 Median Duration:** `2:20–3:08` (median `2:37`) · **Speed Benchmarks:** `#10` `162.3s` | `#3` `219.5s` | `#1` `143.8s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets *(Alliance Equivalents)* |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`995.2`** | `1,022.6` | `972.6` | `Ananas Jaffa` (taas se huutaa) | `12/8/31` | `Heart of Wyrmthalak [22321]`, `Cleansed Vilebranch Medallion [270275]` |
| **DPS #2** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `992.7` | `1,059.2` | `966.2` | `Dax Xa` (Vexillum) | `17/33/1` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Fury Warrior](../classes/warrior-fury.md) | `970.2` | **`1,133.9`** | `945.9` | `Sopado One` (ego) | `18/33/0` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Assassination Rogue](../classes/rogue-assassination.md) | `963.6` | `1,035.1` | `935.2` | `Ardra Dax` (Tell my wife I love her) | `31/20/0` | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #5** | [Arms Warrior](../classes/warrior-arms.md) | `944.7` | `1,064.1` | `924.1` | `Zsp Sheeni` (BAZOOKA) | `32/17/2` | `Hand of Justice [11815]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `648.1` | `778.3` | — | `Buffcat Nobear` (Exhausted) | `8/33/10` | `Blackhand's Breadth [13965]`, `Cleansed Vilebranch Medallion [270275]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,038.0`** | `1,219.3` | `1,018.5` | `Nemnem Ceycey` (Hitokiri) | `13/0/38` | `Royal Seal [18470]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `966.7` | `1,327.3` | `917.3` | `Mortivius Magnificus` (DREAM) | `20/31/0` | `Cleansed Vilebranch Icon [270276]`, `Serenity Field [272439]` |

#### Buffs / Debuffs & Rotation Impact
- **2-Cycle Rotation & Target-Swap Rule (`Vaelorian` → `Basaltus` → `Astraea`, ×2):**
  - **Cycle 1 (`100%→40%`):** Next boss activates at **`50%`**, previous boss deactivates at **`40%`**. **Cycle 2 (`40%→0%`):** Next boss activates at **`10%`**, previous boss dies at **`0%`**.
  - **Target Priority:** Cleave add waves onto the active boss once off-tank sets threat; **DO NOT swap to the newly activated boss until the outgoing boss hits `40%` / `0%`** (prevents prolonged 2-boss mechanic overlap!). Put your tankiest MT on `Basaltus` both cycles (requires 1 tank swap on `Astraea` C1 or `Vaelorian` C2); loose `Basaltus` swings hit clothies for `4,843+` and loose `Vaelorian` swings hit melee for `5,792` in `2.2s` (healers press `Fade` on spawns!).
- **`Vaelorian` Mechanics:**
  - **`Chaos Brand [sp=1290793]` → `Fel Fire [sp=1313148]`:** `8s` tank debuff dropping ground fire underfoot — MT continuously kites (or OT taunts so MT dumps fire clear of melee).
  - **`Fel Kindling [sp=1290729]` (4-Target Magic Splash):** AoE Fire ticks onto nearby allies — **insta-dispel** (`Dispel Magic [sp=988]` / `Cleanse [sp=4987]`) and stay `>=10 yd` spread.
  - **`Metamorphosis [sp=1291019]` (`10s` Demon Form) → `Chaotic Attack [sp=1294592]` (`1,406` Chaos in `10 yd`):** Spread `>=10 yd` during the `10s` barrage. **THREAT WIPE ON EXPIRY:** The exact second `Metamorphosis` finishes, **MT MUST insta-Taunt** — burst melee hold heavy threat swings for `1s` (or use `Feint`/`Vanish`/`Shadowmeld [sp=20580]`) to avoid getting 2-shot!
- **`Basaltus` Mechanics:**
  - **`Curse of the Mountain [sp=1313153]` (`10s` Shadow Root Curse) → `Boulder Toss [sp=1291080]` (Lethal Frontal Line):** Roots 1 player immediately before throwing a lethal boulder in Basaltus's facing direction! **Mages & Druids insta-decurse** (`Remove Curse [sp=2782]` / `Remove Lesser Curse`), **Gnomes** hit **`Escape Artist [sp=20589]`**, Paladins hit **`Blessing of Freedom [sp=1044]`**, and everyone sidesteps the boulder line!
  - **`Avalanche Wave [sp=1291107]` (`625` Physical Raid Knock-Up):** Interrupts hardcasts — weave instant spells mid-air (High Order Skyborne `Walk on Air [sp=1259416]` / Mage `Blink`/`Slow Fall` prevents fall damage).
- **`Astraea` Mechanics:**
  - **`Prismatic Aegis [sp=1291152]` / `[sp=1291148]` (SHIELD BURN CD WINDOW!):** Massive absorb shield pulsing **`2,284–2,402` Arcane raid-wide** while spawning avoidable Arcane orbs! **ROTATION RULE:** Hold offensive CDs/trinkets for `Prismatic Aegis` to **shatter the shield ASAP** (every extra second of shield = another `2.3k` raid pulse!) while dodging orbs.
  - **`Phasic Rend [sp=1291146]` (WCL `[sp=1294938]`):** Stacking tank Arcane DoT that **explodes raid-wide when stacks expire** (normally caps at `2` stacks — no taunt swap needed, just pre-top raid on expiry).
  - **`Arcane Bloom [sp=1313330]` (CONTROLLED MAGIC DISPEL!):** Heavy Arcane DoT that **detonates nearby allies AND launches the target into the air on dispel or expiry** — target runs OUT of raid first, THEN gets dispelled (`Dispel Magic` / `Cleanse`)!

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Sustained Proc Trinket Meta:** Because wave transitions dilute short on-use burst windows, passive/PPM proc trinkets dominate: **`Heart of Wyrmthalak [item=22321]`** (`20/20` Combat, `19/20` Arms, `15/20` Sub), **`Darkmoon Card: Maelstrom [item=19289]`** (`10/20` Sub, `10/20` Assa), **`Hand of Justice [item=11815]`** (`15/20` Arms, `7/20` Fury), and **`Second Wind [item=11819]`** (`15/20` Resto Shaman!).
- **Talent Shifts:** [Subtlety Rogue](../classes/rogue-subtlety.md) locks **`12/8/31` (`17/20 = 85%`)** and [Holy Priest](../classes/priest-holy.md) spikes to **`20/31/0` (`16/20 = 80%`)** for instant `Soul Warding PW:S` on loose wave spawns and `Dispel Magic [sp=988]` throughput.
- **Wave-Transition Optimizations:**
  - **Hunters:** [Marksmanship](../classes/hunter-marksmanship.md) & [Beast Mastery](../classes/hunter-beast-mastery.md) multidot `Serpent Sting` on dying adds to chain **`Rapid Killing`** (`+20%` next shot + `100%` casting Spirit regen!) continuously across waves; [Survival](../classes/hunter-survival.md) pre-places `Explosive Trap` on spawn points between waves so the trap CD ticks before engage!
  - **Tanks:** Keep `Taunt`/`Growl`/`Challenging Shout` saved for exact `Basaltus` & `Vaelorian` spawn timestamps (`0:25` / `1:30`); pop `Retaliation [sp=20230]` when tanking multi-mob waves.

---

### 3.4 Sylvestris and Stormwraith (`3340`)

> **Creature Type:** Humanoid (Elf — `Sylvestris`) + Beast (`Stormwraith`) · **Fight Type:** 3-Phase Shared-HP Twin-Boss Cleave & Decurse Check  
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

#### Buffs / Debuffs & Rotation Impact
- **Shared Health Pool & `Elune's Grace [sp=1272794]` (`99%` DR Immunity Phase!):**
  - **Phase 1 (`100%–80%`, `Sylvestris` only) → Phase 2 (`80%–60%`, `Stormwraith` only):** At `80%`, Sylvestris gains **`Elune's Grace [sp=1272794]` (`-99%` damage taken)** until `60%`! **Immediately cut all casts/DoTs on Sylvestris at `80%`** and hard-swap to `Stormwraith`!
  - **Phase 3 (`60%–0%`, BOTH Active — CLEAVE CD WINDOW!):** Stack `Sylvestris` + `Stormwraith` directly on top of each other so **EVERY 2-target cleave/multi-DoT deals double effective boss DPS** into the shared HP pool! Hold `Sweeping Strikes`, `Blade Flurry`, `Death Wish [sp=12328]`, and double-DoT bursts for `60%–0%`.
- **`Charged Shot [sp=1272771]` (`4s` cast, every `17–22s`, P1 & P3 — TAUNT DURING CAST!):** Deals `~8,000` unmitigated Physical + knockback + **THREAT WIPE**. MT stands backed against the pillar; **OT MUST taunt DURING the `4s` cast** (not after!) so Sylvestris never snaps onto melee/healers. In P3, tanks simply **swap bosses on every `Charged Shot`**, which simultaneously resets `Rupture`!
- **`Rupture [sp=1272982]` (P2 & P3 Tank Bleed):** Stacking `520–604/s` Physical bleed for `10s`. Taunt swap every `2–3` stacks in P2 (Dwarf tanks can wipe stacks cleanly with **`Stoneform [sp=20594]`**!).
- **`Ruination [sp=1272973]` (P2 & P3 — 8-Target CURSE, `10s` INSTANT-KILL BOMB!):** Curses **8 random players** every `~20s` — deals **`8,000–10,000` Shadow damage after `10s` if not decursed!** **Rotation & Positioning:** Mages, Balance Druids, Resto Druids, and Feral Druids MUST spread across the room from pull so every player is in decurse range (`Remove Lesser Curse` / `Remove Curse [sp=2782]`) — **insta-decurse is #1 priority over DPS** (if missed at `1s`, press `Divine Shield [sp=1020]` / `Ice Block`!).
- **Spread & Movement Mechanics (`11+ yd` Ranged / 2-Flank Max-Melee):**
  - **`Ricochet [sp=1272758]` (P1 & P3):** `~2,000` Physical chain up to `20` bounces — spread ranged `>=11 yd` and split melee into left/right max-melee groups.
  - **`Rain of Arrows [sp=1272606]` (`20s` zone, P1 & P3) & `Storm Leap [sp=1272962]` (`~2.3k` Nature in `10 yd` + `-30%` slow `10s`, P2 & P3):** Never stack while dodging `Rain of Arrows` right into a `Storm Leap`! Clear the `30%` slow instantly with Gnome **`Escape Artist [sp=20589]`**, Paladin **`Blessing of Freedom [sp=1044]`**, or Druid shift.
  - **`Lightning Aura [sp=1307008]` (P3 only):** Continuous pulsing Nature aura within `10 yd` of Stormwraith — keep `Prayer of Mending [sp=1240827]` / `Wild Growth` bouncing on melee.

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **ONLY Hyjal Boss Where Beast-Slayer Trinkets Explode (`33` uses!):** Because `Stormwraith` is a **Beast**, **`Wild God's Favor [item=278487]`** (`+90` AP vs Beasts — won `#1` MM Hunter!), **`Wild God's Blessing [item=291869]`** (`+20` NR + `+53` SP vs Beasts — `4/20` Shadow Priest, `4/20` Arcane Mage, `3/20` Balance Druid!), Dwarf **`Big Game Hunter [sp=1259721]`** (`+5%` vs Beasts!), Hunter **`4pc Wildstalker`** (`+60` AP vs Beasts), and `Potion of Beast Slaying` become massive swaps! Meanwhile **`Prism of Duality [item=278304]`** (`12` uses) hits `3×` on Elf `Sylvestris`!
- **ONLY Boss Where Holy Priest Beats Resto Druid (`986.9` vs `984.2`):** Spread split-boss movement favors instant `20/31/0` `Soul Warding PW:S` + `Renew R9` + `PoM`. Resto Druids push `18/0/33` to `30%` for dual-boss `Insect Swarm` + `Regrowth` tank coverage.
- **2-Target Cleave Optimizations:**
  - **Warriors:** `Sweeping Strikes` + `Whirlwind` + `Cleave [sp=20569]` push Fury (`1,259.3`) and Arms (`1,202.3`) to `#1` & `#3` overall!
  - **[Guardian Druid](../classes/druid-guardian.md):** Maintain **5-stack `Lacerate` on BOTH bosses** (never `Swipe` on 2 targets!) while queueing `Maul` (`Heart of Wyrmthalak` `12/20`!).
  - **Hunters & Casters:** [Survival](../classes/hunter-survival.md) jumps to `80%` (`16/20`) `0/20/31`; Hunters replace `Aimed Shot` with `Multi-Shot [sp=2643]` on every `6s` CD and double-`Serpent Sting`; Balance Druids hold `~100%` `Moonfire` + `Insect Swarm` on both bosses (`36/0/15` `15/20`).

---

### 3.5 Priestess of the Eclipse (`3341`)

> **Creature Type:** Humanoid (Elf — `Anara Chillwind`) · **Fight Type:** 2-Phase Arcane/Shadow Single-Target Burn (`~75–95s`) + Controlled Dispel & `Starfall` Dodge  
> **Top-20 Median Duration:** `1:11–2:11` (median `1:35`) · **Speed Benchmarks:** `#10` `91.5s` | `#3` `87.2s` | `#1` `90.1s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets *(Alliance Equivalents)* |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,325.4`** | `1,416.2` | `1,315.8` | `Cron Ics` (Exhausted) | `14/6/31` | `Cleansed Vilebranch Medallion [270275]`, `Royal Seal [18465]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,256.5` | **`1,458.1`** | `1,193.4` | `Sopado One` (ego) | `18/33/0` | `Gnomish Battle Chicken [10725]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Assassination Rogue](../classes/rogue-assassination.md) | `1,167.3` | `1,277.5` | `1,153.1` | `Flapybara Capybara` | `31/19/1` | `Cleansed Vilebranch Medallion [270275]`, `Heart of Wyrmthalak [22321]` |
| **DPS #4** | [Feral Druid](../classes/druid-feral.md) | `1,156.1` | `1,243.2` | `1,132.9` | `Pan Cakes` (cartel) | `9/32/10` | `Blackhand's Breadth [13965]`, `Cleansed Vilebranch Medallion [270275]` |
| **DPS #5** | [Enhancement Shaman](../classes/shaman-enhancement.md) | `1,146.5` | `1,197.5` | `1,117.5` | `Tidepool Tidepooling` (TTK) | `17/31/3` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `796.6` | `890.7` | — | `Grub Tungtungtung` (Darksun) | `9/32/10` | `Blackhand's Breadth [13965]`, `Adaptive Combat Assistant [272437]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,231.5`** | `1,387.9` | `1,188.0` | `Seradelphine Skybunny` (MEGAPANZAS) | `11/0/40` | `Royal Seal [18470]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,011.8` | `1,120.3` | `957.4` | `Mortivius Magnificus` (DREAM) | `20/31/0` | `Cleansed Vilebranch Icon [270276]`, `Serenity Field [272439]` |

#### Buffs / Debuffs & Rotation Impact
- **Controlled Magic Dispels — `Lunar Mark [sp=1271351]` (P1, 6 players) & `Umbral Mark [sp=1271352]` / `[sp=1294874]` (P2, 6 players) every `15–20s`:**
  - Both tick for **`~700/s`** until dispelled (`>7s` un-dispelled = `>5,600` damage = death!). **NEVER instant-dispel inside the raid stack:** dispelling `Lunar Mark` drops a **`Collapsing Star [sp=1271414]`** ground pool (heavy Arcane damage + `-10%` move speed).
  - **Execution:** Marked players step behind the raid toward the bridge first, THEN assigned melee/ranged dispellers (`Dispel Magic [sp=988]` / `Cleanse [sp=4987]`) cleanse them cleanly.
  - **P2 Arena-Cleanup Tech:** Dispelling **`Umbral Mark [sp=1271352]`** drops a shadowy vortex that **sucks in players AND eats nearby P1 `Collapsing Star [sp=1271414]` pools** — drop P2 marks outside the stack near old P1 stars to clear space!
- **`Starfall [sp=1286114]` (P1 ONLY — 1-Shot `3 yd` Dodge!):** Drops lethal stars `~2s` **AFTER** the cast finishes onto where players stood when the cast ended. **Caster Uptime Rule:** Do NOT cancel casts early — finish your cast, then step clockwise **`~4–5 yd`** as a tight raid stack right as the cast ends and resume immediately (`Starfall` stops completely in P2!).
- **`Lunar Fire [sp=1270650]` (P1) & `Umbral Fire [sp=1270651]` (P2) — TANK SWAP + RUN-OUT DISPEL!**
  - Instant hit + heavy Arcane/Shadow DoT every `4s`; **dispelling explodes for `~3,000` AoE damage to the tank and everyone nearby!** OT immediately taunts boss; debuffed tank sprints to the **opposite side of the inner ring** (clear of melee!) before taking `Dispel Magic` / `Cleanse`.
- **`Lunar Cascade [sp=1288388]` / `[sp=1294848]` (`~50%` HP P1→P2 Transition):** Anara moves to well center and blasts **3 Arcane waves + knockbacks** (`1,415–1,504` each). Speed kills heal straight through (`Concentration Aura [sp=19746]` + instants between knockbacks); progression raids can **LoS completely underneath the bridge**.
- **`Singularity [sp=1293991]` (`~2:30` P2, `15s` channel):** Channels ticking Shadow damage + pulls everyone into center (**touching center = instant kill** — sprint to outer edge with `Blessing of Freedom [sp=1044]` / `Dash` / `Blink`). **Speed-Kill Skip:** Standard Top-20 burns (`71–95s`) kill Anara long before `Singularity` ever triggers!

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Pure-ST Pet & Elf Swaps:**
  - **Humanoid/Elf:** Rogues lock **`Royal Seal of Eldre'Thalas [item=18465]`** (`39/60` = `65%`, `17/20` Sub, `12/20` Combat); Casters spike **`Prism of Duality [item=278304]`** (`15` uses, `3×` vs Elves!).
  - **Hunters (`16/32/3` MM & `16/10/25` SV Spike!):** Safe pet ST burn causes [Marksmanship](../classes/hunter-marksmanship.md) **`16/32/3` Hawk-Pet** to jump to `6/20` (`30%` vs `10%` zone avg — winning `#1` by `+209 DPS` over median!) and [Survival](../classes/hunter-survival.md) **`16/10/25` DW Melee** to jump to `7/20` (`35%` vs `17%` avg)! Use `Track Humanoids [sp=19883]`.
  - **Burst Chicken (`20` uses):** Fast `75–90s` burn lets Fury (`#1` `Sopado One`), Combat (`#1` `Doordash Eater`), and melee parties run `Gnomish Battle Chicken [item=10725]` on pull.
- **Healer Throughput Sprint:** `19/20` (`95%`) Holy Priests wear **`Serenity Field [item=272439]`**; Resto Druids blanket `Regrowth R9` + `Rejuv R10` onto `Lunar Mark` targets and `Wild Growth` every `Lunar Cascade`.

---

### 3.6 The Restoration of Ala'ro (`3342`)

> **Creature Type:** Humanoid (Elf) Waves (`Huntress Aelandra`, `Huntress Sylandris`, `Druids of the Claw/Talon`, `Elder Minderel`) · **Fight Type:** 2-Phase Wave Gauntlet, NPC Heal-Check & Tri-Dispel Boss  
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

#### Buffs / Debuffs & Rotation Impact
- **Phase 1 Trigger (`Heal Ala'ro to 100%`):** Healing NPC **Ala'ro** to `100%` HP shatters **`Elder Minderel`'s immunity shield** and starts Phase 2! Keep permanent HoTs (`Regrowth`, `Rejuv`, `Renew`) + Holy Paladin single-target bombs on Ala'ro while covering tanks (`0` dispels needed in P1).
- **Strict Target-Swap Priority (Both Phases):** **`Druid of the Claw`** > **`Druid of the Talon`** (ranged) > **`Huntresses`** (P1) > **`Blackthorne Sentinels`** > **`Elder Minderel`** (at `20%` Minderel HP, hard-CC adds via `Polymorph [sp=12826]` / `Psychic Scream [sp=10890]` and execute-burn boss!).
- **Phase 1 Add & Huntress Mechanics:**
  - **`Strength of the Moon [sp=1307848]` (`+15%` Physical & Arcane Damage Buff):** Keep `Huntress Sylandris` (left) and `Huntress Aelandra` (right) tanked apart! Also step out of `Lucent Beam [sp=1300821]` Arcane ground beams and watch `Glaive [sp=1288471]` bounces.
  - **`Lunar Rage [sp=1306794]` / `[sp=1306811]` (Triggered at `50%` HP on EACH Huntress — #1 MELEE KILLER!):** `~2,600` instant Arcane + **`2,000–2,454/s` Arcane aura for `15s`** (`>7,200` in `2.0s`!) to everyone in melee! **Ping-Pong Swap Rule:** Focus `Sylandris` to `50%` → **ALL melee & tanks IMMEDIATELY disengage** (or emergency `Divine Shield [sp=1020]` / `BoP` / `Evasion`) and swap to `Aelandra` → push `Aelandra` to `50%` (`Lunar Rage`) → swap back to finish `Sylandris` → kill `Aelandra`! (Sylandris tank snaps her back immediately after the `15s` channel ends.)
  - **`Druid of the Claw` — `Berserk [sp=1331089]` (`+200%` Attack Speed & `+500%` Damage!):** Spawns every `~30s` and **1-shots anyone it reaches in melee!** Tank grabs ranged/taunt aggro and **KITES** while the raid chains slows & stuns (`Frost Nova`, `Earthbind`, `Hamstring`, `Hammer of Justice`, `Kidney Shot`, `Concussive Shot`); melee NEVER rip aggro (`Feint`/`Vanish`/`Shadowmeld [sp=20580]`).
  - **`Druid of the Talon` — `Debilitate [sp=1307882]`:** Channels `1,463–1,538` Nature every `3s` onto Ala'ro in P1 (cancelling healer progress — ranged DPS insta-nuke spawns!) and attacks players in P2 (must be picked up by add tank).
- **Phase 2 (`Elder Minderel`) Buffs/Debuffs & Rotation Impact:**
  - **`Faerie Fire [sp=1288561]` (UNDISPELLABLE TANK SWAP!):** Strips **`-4,125` Armor & Resistances for `25s`** — **taunt swap on EVERY cast**!
  - **`Prismatic Affliction [sp=1286043]` (every `~50s` — ALL-HANDS TRI-DISPEL!):** Hits `4–5` players EACH with `3` distinct dispel types simultaneously (`12–15` total debuffs — DPS & Tanks MUST help cleanse!):
    1. **`Enfeeble [sp=1288558]` (Curse):** **`-25%` damage dealt** + **`3,413–3,772` Shadow explosion after `10s`** — **Mages & Druids insta-decurse DPS first** to save both DPS output and lives!
    2. **`Bloom [sp=1288559]` (Poison):** `609–640` Nature every `1s` for `30s` — **Dwarf Shamans drop `Poison Cleansing Totem [sp=8166]`** in every group + Paladins/Druids cleanse!
    3. **`Wither [sp=1288560]` (Disease):** `609–640` Nature every `1s` for `30s` — **Dwarf Shamans drop `Disease Cleansing Totem [sp=8170]`** + Priests/Paladins cleanse! (**Dwarf `Stoneform [sp=20594]`** wipes BOTH Poison & Disease at once!)
  - **`Cyclone [sp=1289916]` → `Cyclonic Winds [sp=1289941]` (`2–4s` cast):** Boomerang tornado traveling forward from Minderel's facing AND **returning back to him** — hit = **`6s` Stun + `-75%` healing taken!** Dodge BOTH outgoing and return paths (Humans break stun with **`Will to Survive [sp=1259718]`**!).
  - **`Moonfire [sp=1331079]` (7 Targets — UNDISPELLABLE!):** `1,814–2,108` instant Arcane + `1,171` every `3s` for `12s`. Never waste dispel GCDs — immediately roll HoTs + direct heals across all 7 targets.
  - **`Crystallize [sp=1293889]` (`10s` Freeze Window — Tooltip vs Live-Log Discrepancy!):** Method.gg notes Ala'ro freezes Minderel & adds for `10s` with **`+25%` Fire damage taken** (great for Fire Mages / `Fire Nova` / `Explosive Trap`), **HOWEVER** live Forever WCL combat logs show heavy non-Fire mitigation during `Crystallize` (e.g., `Death Coil` hitting for `8`!) around `~2:25` and `~3:07` — hold non-Fire burst CDs outside `Crystallize` OR kill Minderel before the 1st cast (`#3 RATS` killed in `133.0s`!).

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Healer Meta Shakeup (Holy Paladin `#2` Overall at `1,049.1`!):** Single-target NPC healing on Ala'ro launches [Holy Paladin](../classes/paladin-holy.md) (`1,049.1`) and [Restoration Shaman](../classes/shaman-restoration.md) (`1,027.8`) ahead of [Holy Priest](../classes/priest-holy.md) (`1,003.7`). Meanwhile **`4/20` [Discipline Priests](../classes/priest-discipline.md)** equip **`Dormant Heart of the Mountain [item=249473]`** (`Greater Heal` grants `+40` Heal / `+13` SP for `15s`, `[sp=1249119]`) — winning `#1` Disc (`Sera Zz`, `1,000.0 HPS`)!
- **Humanoid & Endurance Trinkets:** Rogues surge to **`42/60` (`70%`) `Royal Seal of Eldre'Thalas [item=18465]`** (`15/20` Sub, `15/20` Assa, `12/20` Combat); [Protection Paladin](../classes/paladin-protection.md) switches back to **`0/35/16` (`14/20 = 70%`)** for wave AoE threat; [Retribution Paladin](../classes/paladin-retribution.md) spikes `Darkmoon Card: Maelstrom` (`7/20`).
- **Cooldown Timing (`2:35–3:05`):** Pop 2-minute/3-minute CDs (`Bestial Wrath`, `Death Wish [sp=12328]`, `Major Spellblasting Potion`) right on pull (`0:00–0:05`) so **CD #2 lands cleanly on `Elder Minderel`** to skip `Crystallize`!

---

### 3.7 Tracker Stillwind (`3343`)

> **Creature Type:** Humanoid (Elf) + Beast Companion · **Fight Type:** Alternating `45s` Fire/Frost Weapon-Imbue Phases, Heavy Bleeds & Wind-Anchor Check  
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

#### Buffs / Debuffs & Rotation Impact
- **Constant Fight-Wide Aura & Bleeds (Both Phases):**
  - **`Biting Chill [sp=1289375]`:** `133` Frost damage every `3s` + **`-10%` permanent movement speed** raid-wide (`Enchant Boots - Minor Speed` pays off every second!).
  - **`Serrated Barb [sp=1287976]` (`~0:08–0:15` opener, `4–6` targets incl. tanks):** `2,226–2,460` instant Physical + **`1,066–1,121` Physical Bleed every `3s` for `15s`** (`~7.8k` total!). **Bleed-Clear Tech:** Immune to normal dispels, **EXCEPT** Dwarf **`Stoneform [sp=20594]`**, Paladin **`Blessing of Protection [sp=10278]`** (on casters/healers!), and **`Luffa [item=19141]`** instantly wipe it! Players holding `Serrated Barb` die if clipped by a single `Multi-Shot` tick.
- **Phase 1 (`45s`, Pull Opener) — `Fiery Armaments [sp=1294270]`:**
  - **`Burning Blade [sp=1294269]` (HIDDEN FRONTAL FIRE CLEAVE!):** Boss attacks proc **`3,121–3,450` Fire damage** onto tank **AND cleave anyone in front of the boss**! Melee MUST never cross the tank's front arc while dodging `Multi-Shot`.
  - **`Multi-Shot [sp=1288961]` (every `10s`, `4s` frontal cone channel):** Targets a random player and blasts heavy Physical every `1s` for `4s` toward their initial spot. **Tight-Circle Positioning:** Form a tight circle around centered Stillwind during Fire Phase so dodging `Multi-Shot` takes a `2 yd` sidestep (`<0.5s` downtime!).
- **Phase 2 (`45s`, Alternating) — `Frosted Armaments [sp=1294274]`:**
  - **`Pierce Armor [sp=1288908]` (Tank Swap — `1m` then `30s` sequence):** `1,093` Physical + **`-75%` Armor for `15s`**! **Special Avoidance Rule:** Unlike guaranteed tank swaps, `Pierce Armor` **CAN Miss, Dodge, Parry, or Block** — confirm the debuff landed before burning Taunt!
  - **`Chilling Blade [sp=1294273]`:** Stacking tank Frost DoT (`382` every `2s` + `-5%` move speed per stack) — drops cleanly on `Pierce Armor` swaps.
  - **`Freezing Arrow [sp=1288847]` (2 Frost Traps) + `Howling Wind [sp=1285990]` (`5s` slow push → `2s` LETHAL pushback!):**
    - Triggering a trap deals Frost damage + **Stun** (Human **`Will to Survive [sp=1259718]`** / `Dispel Magic [sp=988]` / `Cleanse [sp=4987]`!) and leaves an **Ice Patch** (`156` Frost every `2s` + **`-35%` movement speed**).
    - **Ice-Anchor Rotation Tech:** Watch Stillwind's **bird at the arena edge** for the `Howling Wind` origin (`5s` push → `2s` violent gust from a second angle — **getting blown out of the arena = instant death!**). Have the **off-tank deliberately trigger `1–2` traps** so players can **stand inside the `-35%` slow Ice Patch to anchor against `Howling Wind`** while running into the gust! *(Hold `Blessing of Freedom [sp=1044]` / `Escape Artist [sp=20589]` until AFTER the gust finishes so you don't un-anchor yourself!)*

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **`Prism of Duality [item=278304]` #1 Boss in Hyjal (`26` total uses!):** `3×` damage proc vs Elves spikes across Balance (`6/20`), Mages, Shamans, and Warlocks!
- **Peak Humanoid + Tank Swaps:** Rogues hit **`43/60` (`72%`) `Royal Seal [item=18465]`** (`19/20` Sub, `15/20` Assa, `9/20` Combat); [Protection Warrior](../classes/warrior-protection.md) hits `15/20` `Royal Seal [item=18466]` (`+30` Block Value + `+15` NR); [Guardian Druid](../classes/druid-guardian.md) jumps to `45%` (`9/20`) **`8/33/10`** + `14/20` `Blackhand's Breadth` + `7/20` `Behemoth Bones [item=280065]` for heavy Cat-weaving (`827.1` med, beating Prot War/Pal by `165–227` DPS!).
- **Niche Bleed-Clear Tech:** Top-20 [Restoration Druids](../classes/druid-restoration.md) and tanks/DPS can swap **`Luffa [item=19141]`** to instant-clear `Serrated Barb [sp=1287976]` (recoverable from Rix Xizzix in Booty Bay if deleted!).
- **Gap-Closer Discipline:** Warriors save `Intercept`, Mages save `Blink`, and Feral Druids save `Feral Charge (Cat)` for exact `Howling Wind` / `Freezing Arrow` recoveries (`0` bleed/Rip downtime!).

---

### 3.8 Old Gloomlurker (`3338`)

> **Creature Type:** Beast / Elemental Mist Adds · **Fight Type:** Vision-Shroud Add Hunt & Peak Physical/Rot HPS Check — **#1 Speedrun Opener (Pre-Clear Route!)**  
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

#### Buffs / Debuffs & Rotation Impact
- **`Unnerving Mist [sp=1271816]` (Permanent `23 yd` Vision Shroud):** Hides ALL allies and enemies **`>=23 yd`** away until boss death! Pre-place world markers around the perimeter and anchor Old Gloomlurker dead-center so scouts can call add quadrants and healers never lose sightlines on tanks.
- **`Beseech the Mists [sp=1315307]` (`~0:30`, then every `45s`) → `Mist-Forgotten Horror` (HARD-SWAP PRIORITY!):**
  - Spawns an untankable add within `50 yd` that simultaneously channels:
    1. **`Renewing Fog [sp=1289927]`:** Continuously **heals the Horror while Old Gloomlurker is nearby** — MT immediately drags Old Gloomlurker AWAY from the called marker!
    2. **`Writhing Agony [sp=1271867]`:** Pulses heavy **raid-wide rot every `2s`** until the Horror dies!
  - **Split Assignment:** Send `2` healers + DPS immediately to find & delete the Horror while `2` healers remain anchored on the tanks at Old Gloomlurker (drives the **#1 highest median HPS check in Hyjal**: `1,420.8` Resto Druid, `1,273.7` Holy Priest, `1,014.3` Resto Shaman, `925.3` Disc Priest!).
- **`Mournful Blow [sp=1306438]` (Tank Knockback + THREAT WIPE!):** Knocks MT back and **wipes their threat** — OT MUST insta-taunt on cast while MT gap-closes back (`Intercept`/`Feral Charge`); top melee DPS watch threat meter during the `1s` swap!
- **`Gruesome Wail [sp=1271848]` (`~0:12`, then every `15–20s`, `30 yd` PHYSICAL AoE!):** Deals `~1,700` **Physical** AoE within `30 yd`! **Rotation & Mitigation:** Because it is **Physical**, **Armor mitigates it heavily** — keep Paladin **`Devotion Aura`**, Priest `Inner Fire` / `Inspiration`, Shaman `Ancestral Healing`, and `PW:S` rolling; ranged casters/healers standing `>30 yd` can outrange it completely!
- **Botched Pull / Evade Reset Trap:** Pulling before `20/20` raiders clear the Dark Forest transition triggers an evade reset (`~1:35` wasted + burned CDs) — confirm full raid readiness before pull.

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Pre-Clear Speedrun Opener (`#1` & `#2`):** World `#1 not a good look` and `#2 Ashes` start their official speedrun clock RIGHT HERE — making `Gnomish Battle Chicken [item=10725]` (`12` uses; `#1` Fury `Light User` & `#1` Enh `Kasler Jasler`!) a prime pull swap!
- **Elemental + Beast Overlap:** **`Flamebreak Talisman [item=280071]`** (`+66` Agi for `30s` near Elementals) spikes to **`6/20` (`30%`) on Feral Druid** (`9` total uses); **`Old Gloomlurker Eye [item=278419]`** (`+35` SP vs Elementals) & High Order Skyborne **`Elemental Insight [sp=1259707]`** (`+5%` vs Elementals) activate alongside Dwarf **`Big Game Hunter [sp=1259721]`** (`+5%` vs Beasts)!
- **Cleave & Talent Swaps:** [Combat Rogue](../classes/rogue-combat.md) spikes **`16/35/0`** (`8/20 = 40%` vs `19%` zone avg) for `Blade Flurry` cleave; [Elemental Shaman](../classes/shaman-elemental.md) rockets to **`#3` overall (`1,287.9`)** via `Chain Lightning` + `Magma`/`Fire Nova` on stacked mist adds; [Protection Warrior](../classes/warrior-protection.md) beats Guardian (`826.4` vs `823.0`) on heavy melee + cleave rage generation!
- **Healer Sprint:** Burn mana aggressively for `~1:50` — `Serenity Field [item=272439]` (`18/20` Resto Druid!) + nonstop `Wild Growth R3` / `Regrowth R9` / `PoM` (`5.5+ CPM`) / `Prayer of Healing R4`.

---

### 3.9 Gharalis the Abyssal (`3345`)

> **Creature Type:** **UNDEAD** · **Fight Type:** Alternating `Gharalis` ↔ `30s` `Kathris` Burn Window (`40%` Kathris Win) + Bleed Swap & Water Cleanse  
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

#### Buffs / Debuffs & Rotation Impact
- **Pre-Pull `4× Pearl of Elune` Activation:** Buff collectors with Warlock `Unending Breath [sp=5697]` / Dwarf Shaman `Water Breathing [sp=131]` and send Druids in **`Aquatic Form [sp=1066]`** (paired with Priest `Mind Soothe [sp=10953]` / Druid `Soothe Animal [sp=9901]` to bypass `Underdusk Frenzy` packs!).
- **Alternating Cycle & `30s` `Kathris` CD-HOLD WINDOW (`40%` Win!):**
  - Killing `Gharalis` (`0%`) spawns **`Kathris the Haunted` for EXACTLY `30 seconds`** (ZERO boss abilities — auto-attacks only!). **HOLD major burst CDs (`Death Wish [sp=12328]`, `Recklessness`, `Arcane Power`, `Rapid Fire`, `Bestial Wrath`, `Elune's Light [sp=1259799]`, Gnome `Eureka!`, `Exorcism [sp=10314]`, pots)** to nuke Kathris straight from `100% → 40%` in **1 single cycle (`83–89s` speed kill)**!
  - **`Unstable Possession [sp=1287664]` (Cycle 2+ Buff):** If Kathris isn't pushed to `40%` within `30s`, she re-enters Gharalis, resetting him to `100%` HP with **`+5%` damage dealt AND `+20%` damage taken** (keep Kathris tanked right beside Gharalis's corpse for instant re-pickup!).
- **Gharalis Debuffs & Mechanics:**
  - **`Vicious Bite [sp=1263129]` (every `~20s`, TANK SWAP!):** `~10,000` unmitigated Physical hit + **`1,250/s` Physical Bleed for `20s`** (`25k` total bleed!). **Taunt swap on EVERY cast**; healers hard-spot the off-tank (**Dwarf tank `Stoneform [sp=20594]` completely wipes the `20s` bleed + `-10%` Phys DR!**).
  - **`Boiling Scream [sp=1263086]` (`60 yd` Un-dispellable Physical Rot):** `1,012–1,237` instant Physical + `225–275` Physical every `2s` for `30s` (near-`100%` uptime). Mitigated by **Armor** (`Devotion Aura`, `Inner Fire`, `Inspiration`) — drives the **highest `#1` peak HPS in Hyjal (`1,612.0` Resto Druid!)**. *(Live logs also show Fear & scripted `8s` `Piercing Wail [sp=1287735]` stun windows around `~1:20` — pre-roll HoTs before stun, keep `Fear Ward [sp=6346]` / `Tremor Totem [sp=8143]` active, and Humans break stun with **`Will to Survive [sp=1259718]`**!)*
  - **`Reeking Miasma [sp=1298627]` (3 Targets — CAN HIT MT!):** `326–361` Nature AoE splash every `1.5s` to self + nearby allies AND **`-30%` movement speed**. **ONLY REMOVED BY ENTERING THE WATER!** Tank Gharalis near the shore; **taunt swap immediately if MT gets it**; marked players sprint into water (`Blessing of Freedom [sp=1044]` / Gnome `Escape Artist [sp=20589]` / `Blink` / `Dash` wipes the `-30%` slow to minimize DPS loss!).
  - **`Rotting Spit [sp=1263726]` / `[sp=1263738]` (3 Slow Acid Globs):** `1,562` Shadow impact + `843–1,031/s` Nature ground pool. 100% dodgeable — stay spread and **NEVER drop acid pools blocking the water shore path**!

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **MANDATORY UNDEAD TRINKET SWAP (`379` Top-20 Uses Across All 23 DPS/Tank Specs!):**
  - **Physical DPS & Tanks:** Equip **`Seal of the Dawn [item=13209]`** (`+78` AP vs Undead — **`20/20` Sub, `20/20` Assa, `19/20` Feral, `18/20` Fury, `18/20` Combat, `17/20` MM, `16/20` BM, `16/20` Guardian!**). Copies 100% to Hunter pets & Hawks!
  - **Casters & Ret/Prot Paladins:** Equip **`Rune of the Dawn [item=19812]`** (`+46` SP vs Undead — **`19/20` Affliction, `19/20` Balance, `18/20` Destruction, `18/20` Fire, `16/20` Demo, `16/20` Elemental, `16/20` Shadow!** `#1` Ret Paladin & `#1` Arcane Mage both run `Rune of the Dawn`!).
- **Undead Gear & Class Kit Unlocks:** Swap in **`Abysswalker Greathammer [item=280206]`** (`3×` Holy proc vs Undead), **`Soulrip Staff [item=278229]`** (`3×` proc vs Undead), **`Bands of the Abyss [item=278435]`** (`+39` AP vs Undead), **`Footwraps of the Fallen Watch [item=278254]`**, and **`Totem of The Undergrove [item=278440]`**! Paladins ([Retribution](../classes/paladin-retribution.md) jumps to **`#4` DPS overall at `985.7`!** & [Protection](../classes/paladin-protection.md) beats Prot Warrior!) unlock **`Exorcism [sp=10314]`** on CD (`15s`) + **`Holy Wrath [sp=429146]`**!
- **Talent Shifts:** [Survival Hunter](../classes/hunter-survival.md) spikes **`16/10/25`** DW Melee (`9/20 = 45%` vs `17%` zone avg) and [Protection Paladin](../classes/paladin-protection.md) ties `23/28/0` (`8/20`, `#1`) vs `0/35/16` (`8/20`).

---

### 3.10 Kathris the Haunted (`3346`)

> **Creature Type:** **UNDEAD** · **Fight Type:** Single-Target Undead Interrupt/Decurse Check + `30%`/`20%`/`10%` Ghost Intermissions  
> **Top-20 Median Duration:** `1:41–3:24` (median `2:01`) · **Speed Benchmarks:** `#10` `122.7s` | `#3` `106.9s` | `#1` `125.3s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets *(Alliance Equivalents)* |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,244.8`** | **`1,339.6`** | `1,221.9` | `Apoc Il` (Smooth) | `13/7/31` | `Cleansed Vilebranch Medallion [270275]`, **`Seal of the Dawn [13209]`** |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,195.2` | `1,254.3` | `1,157.1` | `Wowthats Alotofdam` (BAZOOKA) | `18/33/0` | `Gnomish Battle Chicken [10725]`, **`Seal of the Dawn [13209]`** |
| **DPS #3** | [Retribution Paladin](../classes/paladin-retribution.md) | **`1,120.2`** | `1,218.5` | `1,089.5` | `픽슈 슈` | `12/8/31` | `Heart of Wyrmthalak [22321]`, **`Rune of the Dawn [19812]`** |
| **DPS #4** | [Arcane Mage](../classes/mage-arcane.md) | `1,073.7` | `1,234.2` | `1,052.2` | `Torrez Mage` (Ookers) | `32/16/3` | `Cleansed Vilebranch Icon [270276]`, **`Rune of the Dawn [19812]`** |
| **DPS #5** | [Feral Druid](../classes/druid-feral.md) | `1,058.0` | `1,117.5` | `1,026.5` | `Po Ot` (bipolar) | `9/32/10` | `Blackhand's Breadth [13965]`, **`Seal of the Dawn [13209]`** |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | `675.1` | `746.6` | — | `Kaju Missiles` | `9/32/10` | **`Seal of the Dawn [13209]`**, `Adaptive Combat Assistant [272437]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,052.5`** | `1,311.8` | `1,019.4` | `Trop Jeune` (Two) | `13/0/38` | `DMC: Blue Dragon [19288]`, `Serenity Field [272439]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `980.8` | `1,231.0` | `950.7` | `Sone Sb` (Two) | `20/31/0` | `Burst of Knowledge [11832]`, `Serenity Field [272439]` |

#### Buffs / Debuffs & Rotation Impact
- **Main Phase Mechanics (`100%→30%`, `30%→20%`, `20%→10%`):**
  - **`Shriek [sp=1269546]` (`2.0s` cast — 100% MANDATORY KICK!):** Un-interrupted `Shriek` deals heavy raid-wide Shadow damage AND **silences ALL players for `6 seconds`**! Lock a hard melee/tank kick rotation (`Pummel`, `Kick`, `Earth Shock`, `Shield Bash`, backup `Feral Charge`).
  - **`Tortured Mind [sp=1289435]` (7-Target CURSE — `12s` MIND CONTROL BOMB!):** Curses **7 players** — any player still cursed at `12s` is **Mind Controlled**! **Mages & Druids** MUST snap-decurse (`Remove Curse [sp=2782]` / `Remove Lesser Curse`) as #1 priority!
  - **`Shrouding Bolt [sp=1269404]` (Tank Swap):** Heavy Shadow tank nuke + **`+100%` additional `Shrouding Bolt` damage taken for `25s`** — **taunt swap after EVERY cast**!
  - **`Haunt [sp=1269554]`:** Pulsing raid-wide Shadow channel — heal through (keep `Prayer of Shadow Protection` active).
  - **`Soul Vigor [sp=1270187]` (Permanent Stacking Boss Buff!):** Kathris permanently gains **`+2%` Shadow damage per Ghost spawned** (`+10%` after `30%`, `+26%` after `20%`, `+46%` after `10%`!) — late-fight `Shrouding Bolt` & `Haunt` hit much harder!
- **3 HP-Threshold Intermissions (`30%`, `20%`, `10%`) — `Soul Tether [sp=1270498]` → `Soul Rip [sp=1269555]`:**
  - Kathris teleports to center and casts **`Soul Tether [sp=1270498]`** — **NEVER stand directly on Kathris** (standing on her **Fears** melee/tanks! Keep `Tremor Totem [sp=8143]` & `Fear Ward [sp=6346]` ready).
  - Applies **`Soul Rip [sp=1269555]`** (`5s` pulsing Shadow AoE debuff) to **5 players (`30%`) → 8 players (`20%`) → 10 players (`10%`)**. Marked players sprint **FAR away from Kathris** in a loose clump (spread slightly so AoE doesn't kill allies, grouped closely enough to cleave spawns!). At `5s`, each drops a dark void pool + spawns a **Ghost** marching toward Kathris (any Ghost touching Kathris = massive stacking raid explosion!).
  - **Ghost CC & Alliance `Holy Wrath [sp=429146]` Masterclass:** Ghosts are **IMMUNE to slows, VULNERABLE to STUNS**! Chain Paladin **`Holy Wrath [sp=429146]` (AoE Undead Stun!)**, `Hammer of Justice`, `Kidney Shot`, `Bash`, `Concussion Blow`, and Iron Grenades while off-tank + DPS blow up the ghosts!
  - **`10%` Intermission Speed-Kill Burn Call:** At `10%` (`10` ghosts), drop ghosts at max edge, chain **`Holy Wrath [sp=429146]`** + grenades to stall them, and **execute-burn Kathris straight to `0%`**!

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **HIGHEST UNDEAD TRINKET ADOPTION IN THE GAME (`403` Top-20 Uses!):**
  - **`Seal of the Dawn [item=13209]`:** **`20/20` Combat, `20/20` Assa, `20/20` Sub, `19/20` Survival, `19/20` Fury, `19/20` Feral, `17/20` Arms, `16/20` Guardian!**
  - **`Rune of the Dawn [item=19812]`:** **`19/20` Demo, `19/20` Shadow, `19/20` Affliction, `19/20` Balance, `19/20` Fire, `18/20` Prot Paladin, `18/20` Destruction, `17/20` Elemental!**
- **Paladin Undead Showcase (`#3` Overall DPS!):** [Retribution Paladin](../classes/paladin-retribution.md) hits **`#3` overall (`1,120.2`)** and [Protection Paladin](../classes/paladin-protection.md) again beats Prot Warrior (`574.4` vs `568.8`) via `Exorcism [sp=10314]` on `15s` CD (`8–9` casts per `2:05` kill!) + `Holy Wrath [sp=429146]` on BOTH soul waves!
- **Boss-Specific Talent Shifts:**
  - **[Holy Priest](../classes/priest-holy.md):** Peaks at **`85%` (`17/20`) `20/31/0`** (`Soul Warding PW:S` + `Renew R9` + `PoM`) to heal through `Soul Tether` forced movement!
  - **[Feral Druid](../classes/druid-feral.md):** ONLY Hyjal boss where **`8/33/10` (`13/20 = 65%`)** beats `9/32/10`, because swapping off `Cleansed Vilebranch Medallion [item=270275]` onto `Seal of the Dawn [item=13209]` shifts hit onto gear!
  - **[Marksmanship Hunter](../classes/hunter-marksmanship.md):** **`16/32/3` Hawk-Pet** jumps to **`6/20` (`30%`)** on safe ST uptime!
  - **[Restoration Druid](../classes/druid-restoration.md):** Mana drain + movement pushes **`Darkmoon Card: Blue Dragon [item=19288]`** to **`75%` (`15/20`)**.

---

### 3.11 Council of Thorns (`3347`)

> **Creature Type:** 4× Humanoid (Elf) Councilors (`Elder Sendariel`, `Lady Starsong`, `Mave Whisperwind`, `Baelin Ashleaf`) + Stacked `Treant` Waves (Plant) · **Fight Type:** 4-Boss Shared-HP Council + Nonstop Stacked AoE Marathon (**TOTAL META INVERSION!**)  
> **Top-20 Median Duration:** `2:12–4:44` (median `3:55`) · **Speed Benchmarks:** `#10` `151.4s` | `#3` `120.9s` | `#2` `143.4s` | `#1` `169.3s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets *(Alliance Equivalents)* |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Arcane Mage](../classes/mage-arcane.md) | **`2,035.2`** | **`2,666.4`** | `1,835.7` | `Texas Holdems` (Peace) | `32/16/3` | **`Prism of Duality [278304]`**, `Weakness Analyzer [272438]` |
| **DPS #2** | [Enhancement Shaman](../classes/shaman-enhancement.md) | **`1,920.2`** | **`2,644.1`** | `1,807.1` | `Crosis Purger` (Crusade) | **`17/34/0`** | `DMC: Maelstrom [19289]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Balance Druid](../classes/druid-balance.md) | **`1,782.2`** | `2,081.4` | `1,649.1` | `Kaka Pollo` (Buen Intento) | **`33/0/18`** | `Cleansed Vilebranch Icon [270276]`, `Weakness Analyzer [272438]` |
| **DPS #4** | [Frost Mage](../classes/mage-frost.md) | **`1,689.6`** | **`2,530.4`** | `1,541.4` | `Tad Tad` (Strictly Business) | **`18/0/33`** | **`Prism of Duality [278304]`**, **`Smokey's Lighter [13171]`** |
| **DPS #5** | [Elemental Shaman](../classes/shaman-elemental.md) | **`1,635.4`** | `1,820.3` | `1,584.6` | `Psiko Thunderstruk` | **`31/4/16`** | `Cleansed Vilebranch Icon [270276]`, `Second Wind [11819]` |
| **Tank #1** | [Protection Paladin](../classes/paladin-protection.md) | **`1,457.2`** | **`1,683.0`** | — | `Mypally Sux` (cartel) | **`0/35/16`** | **`Defender's Grip [272440]`**, **`Chained Essence [10455]`** |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`1,235.2`** | `1,323.9` | `1,206.0` | `Lightwater Xx` (Goblin Status) | **`21/0/30`** | `DMC: Blue Dragon [19288]`, `Royal Seal [18470]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `1,032.1` | `1,117.3` | `994.6` | `Dark Dawns` (cartel) | `20/31/0` | `DMC: Blue Dragon [19288]`, `Serenity Field [272439]` |

*(Note how completely the meta flips: pure-ST kings [Feral Druid](../classes/druid-feral.md) `1,035.2`, [Assassination](../classes/rogue-assassination.md) `1,037.0`, and [Combat](../classes/rogue-combat.md) `1,091.1` sit at the BOTTOM of Council while [Protection Paladin](../classes/paladin-protection.md) averages `1,457.2` DPS!)*

#### Buffs / Debuffs & Rotation Impact
- **4× `20-Yard` Proximity Auras (Shared Health Pool — Split Progression vs. Stacked Speedrun!):**
  - **`Mave Whisperwind` — `Lunar Guidance [sp=1289135]`:** Buffs other councilors within `20 yd` by **`+15%` damage done**.
  - **`Baelin Ashleaf` — `Savage Guidance [sp=1289139]` / `[sp=1289138]`:** Grants councilors within `20 yd` **`-5%` damage taken**.
  - **`Lady Starsong` — `Astral Weakness [sp=1289131]`:** Reduces nearby players' Arcane Resistance by **`-75%`** AND increases players' **Arcane & Nature damage taken by `+25%`**.
  - **`Elder Sendariel` — `Emerald Influence [sp=1289126]`:** Reduces nearby players' **healing received by `-15%`** (healers must oversize heals onto melee stacked on Sendariel!).
- **Per-Councilor Rotation Triggers, Interrupts, Purges & CD Windows:**
  - **`Mave Whisperwind`:**
    - **`Tranquility [sp=1280634]` (`1.5s` cast, `~0:10`, then every `~20s` — 100% MANDATORY KICK!):** Heals all allies for **`18,221` every `2s` for `10s`** (`91k+` heal!). Prot Warrior tank (`Shield Bash`/`Pummel`) or assigned melee/Dwarf Shaman (`Kick`/`Earth Shock`) MUST kick `100%` of casts!
    - **`Rejuvenation [sp=1280564]` (PURGE/DISPEL!):** HoT on councilors (`63%` uptime if ignored!) — Dwarf Shamans (`Purge`) & Priests (`Dispel Magic [sp=988]`) strip immediately. Also casts `Sunfire [sp=1280669]` (`761–801` Fire).
  - **`Baelin Ashleaf` (`Dire Cat Form` ↔ `Dire Bear Form`):**
    - **`Tiger's Fury [sp=1289238]` (`~0:16`, every `~70s` — MANDATORY `Tranquilizing Shot [sp=19801]`!):** **`+30%` Physical damage for `30s`** in Cat Form — assign a Hunter to strip every cast immediately! Cat Form also applies **`Rake [sp=1289140]`** (`2,814`/6s) & **`Rip [sp=1289141]`** (`624–656`/3s for `21s` + `-15%` slow; Dwarf tank clears bleeds via **`Stoneform [sp=20594]`**).
    - **`Empowering Roar [sp=1289145]` (every `~60s`, STACKS!):** Buffs ALL council allies within `100 yd` by **`+10%` damage per stack**! **Pillar-LoS Tech:** Tank Baelin behind a pillar on progression to break Line of Sight to the other councilors so `Empowering Roar` never buffs them!
    - **`Maul [sp=1289144]` (every `~6s` in Bear Form — `8,241` in `0.46s` TANK-BUSTER!):** `+10,153` unmitigated strike (`4,514` post-armor + `3,727` melee swing). Dedicated tank healer holds Baelin tank near `100%` HP before every `6s` Maul + `Greater Stoneshield Potion [item=17540]` + `Shield Block` + `Demoralizing Shout [sp=11556]`.
    - **`Stun [sp=1289143]` (EXIT-BEAR `+25%` DAMAGE TAKEN WINDOW!):** Whenever Baelin exits Dire Bear Form, he is **stunned for `10 seconds` and takes `+25%` increased damage!** Single-target & burst DPS immediately swap onto stunned Baelin for `+25%` shared-HP burn!
  - **`Elder Sendariel`:**
    - **`Barkskin [sp=1289128]` (every `~20–30s` — `-75%` DAMAGE TAKEN FOR `30s`!):** Cast on himself, another councilor, OR a Treant! **ABSOLUTE ROTATION RULE:** NEVER tunnel ST damage into a `Barkskin [sp=1289128]` target (`-75%` damage!) — immediately swap to an un-buffed councilor, stunned Baelin, or Treants!
    - **`Force of Nature [sp=1281765]` (`~0:15`, every `30–35s`):** Summons Treants (Prot Paladin `Consecration [sp=20924]` snaps them cleanly). Kill quickly on progression or stack `12–20` for massive AoE explosions (`#2 Ashes` kills the whole council in `143.4s` before waves snowball!).
    - **`Hurricane [sp=1289130]` (every `~30s`, `30s` ground zone):** `~1,400` Nature every `2s` + **`-50%` movement speed** — exit immediately (`Blessing of Freedom [sp=1044]` / Gnome `Escape Artist [sp=20589]` / `Blink`).
  - **`Lady Starsong`:**
    - **`Mass Insect Swarm [sp=1289133]` (every `~45s`, 10 targets — `-25%` HIT CHANCE POISON!):** Inflicts **`-25%` Hit Chance** + `1,200` Nature every `3s` for `21s`! **ROTATION KILLER:** `-25%` Hit cripples every tank & DPS immediately — ALL **Dwarf Shamans (`Poison Cleansing Totem [sp=8166]`)**, **Druids (`Abolish Poison [sp=2893]`)**, and **Paladins (`Cleanse [sp=4987]`)** insta-cleanse (`Dwarf Stoneform [sp=20594]` self-clears instantly!).
    - **`Moonfire [sp=1280468]` (`~0:06`, every `~16s` — TANK DISPEL + MOVE!):** Heavy Magic DoT on Starsong's tank; **dispelling leaves an `Arcane Weakness [sp=1335345]` pool** underfoot — insta-dispel and step straight out of the pool!
    - **`Starsurge [sp=1280472]` (`~0:16`, every `~22s`, `3s` cast):** `~3,900` Arcane tank nuke (amplified `+25%` by `Astral Weakness`!) + `Arcane Wrath [sp=1280471]` (`~800` Arcane) — assign dedicated tank healer (Dwarf Shaman `Grounding Totem [sp=8177]` in tank party eats casts!).
- **The `3T–4T` vs. `2T` Comp Trade-off:** Splitting all 4 councilors with `4` tanks is safe for progression (or stacking `Mave` + `Sendariel` on `1` geared tank), whereas running `3T / 4H` stretches fights to `4:12+` (`7` Treant waves / `898k` extra HP). Top-10 speedruns run **`2T / 3–4H`** (stacking councilors for `2,000+` DPS cleave + killing in `120–169s`, or using a Demo Warlock off-tank on `Lady Starsong`).

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Warlock Caster-Tanking `Lady Starsong` Blueprint:**
  - To keep `2` standard tanks on `Baelin`/`Mave`/`Sendariel` without respeccing a Feral Cat to Bear, a [Demonology Warlock](../classes/warlock-demonology.md) (`Soul Link [sp=25228]` + `Demonic Pact` + `Demon Armor` + **Felhunter `Devour Magic [sp=19736]`**) cleanly holds `Lady Starsong` (`~532 DTPS`, `0` deaths!) by opening with pre-cast `Soul Fire` + `Searing Pain` spam and self-dispelling `Moonfire [sp=1280468]` via `/cast [@player] Devour Magic` (never `/stopcasting`!) while sidestepping the `Arcane Weakness [sp=1335345]` pool.
  - **Warning:** Warlock-tanking drops that Warlock to `~243` DPS; speedrun clears that stack councilors with `2` tanks (`Prot Paladin` + `Prot Warrior`/`Guardian`) let ALL Warlocks channel nonstop **`Hellfire`** (`#1` Demo `Slap Slap` `0/31/20` dealt **`92.16%`** from `19× Hellfire` + `BoP` + `Smokey's Lighter`; `#1` Destro `Duotrex Armstrong` dealt **`82.56%`** from `18× Hellfire` + `9.01%` `Bane of Havoc`!).
- **Top-20 AoE Spec & Talent Swaps:**
  - **[Frost Mage](../classes/mage-frost.md) (`18/0/33`, `16/20` + `#1` `2,530.4 DPS`!):** `#1` `Tad Tad` ran `18/0/33` (`Blizzard` `67.2%` across `22` casts + `Cone of Cold` `18.7%` + `Frost Nova` `7×` + `Smokey's Lighter` `3.21%` + `Innervate` + `BoP`!).
  - **[Arcane Mage](../classes/mage-arcane.md) (`32/16/3`, `20/20`, `#1` `2,666.4 DPS`!):** Highest parse in all of Hyjal (`Prism of Duality [item=278304]` `3×` vs Elves + nonstop `Arcane Explosion`/`Flamestrike` spam!).
  - **[Enhancement Shaman](../classes/shaman-enhancement.md) (`17/34/0` jumps to `8/20 = 40%` + `#1` `2,644.1 DPS`!):** `2/2 Improved Stormstrike` gives `96.6%` mana regen uptime to fuel nonstop `Magma Totem` + `Fire Nova` + multi-target cleave! *(Note: pre-nerf `#1` parses also included pre-nerf SP-scaled `Dragonbreath Chili`; post-nerf Chili still adds free zero-slot AoE procs without SP scaling.)*
  - **[Elemental Shaman](../classes/shaman-elemental.md) (`31/4/16` jumps to `8/20 = 40%` + `#1` `1,820.3 DPS`!):** `Fire Nova` (`39.6%`, `24×`) + `Magma Totem` (`32.7%`, `8×`) + `Chain Lightning` (`17.6%`, `23×`) + `Second Wind [item=11819]` mana sustain!
  - **[Balance Druid](../classes/druid-balance.md) (`33/0/18` `#1` `2,081.4 DPS`!):** `5/5 Nature's Focus` + `29× Hurricane [sp=17402]` (`88.7%` of total dmg!) + `3× Barkskin [sp=22812]` for pushback immunity!
  - **[Protection Paladin](../classes/paladin-protection.md) (`0/35/16` jumps to `17/20 = 85%`, `1,457.2` med / `1,683.0` `#1`!):** `Consecration [sp=20924]` + Holy Shield + **`Defender's Grip Stabilizer [item=272440]` (`9/20 = 45%`)** + **`Chained Essence [item=10455]` (`8/20`)** + **`Smokey's Lighter [item=13171]` (`5/20`)** + **`Force of Will [item=11810]` (`4/20`)**!
  - **[Guardian Druid](../classes/druid-guardian.md) (`9/32/10`, `#1` `1,241.3 DPS`!):** High-SP **`Thorns [sp=9910]` (`294.4 DPS`)** + **`Retribution Aura [sp=10301]` (`267.4 DPS`)** = `561.8` pure reflect DPS + `32.6 CPM Swipe`!
  - **[Retribution Paladin](../classes/paladin-retribution.md) (`#1` `2,355.2 DPS`!):** `Consecration [sp=20924]` (`995.8 DPS` / `4,972` ticks!) + `Chained Essence [item=10455]` + `Smokey's Lighter [item=13171]` (`5/20`)!
  - **Hunters ([BM](../classes/hunter-beast-mastery.md) / [MM](../classes/hunter-marksmanship.md) / [SV](../classes/hunter-survival.md)):** Swap to **`Flask of Distilled Wisdom [sp=17627]` (`+2,000` Mana)**! Cast `0` Aimed/Sniper Shots — spam `Volley` (`23.3%` BM, `18.7%` SV) + `Multi-Shot [sp=2643]` (`19–28×`) + `Explosive Trap` (`7×`, `25.6%` SV!) + step into melee for `Chained Essence [item=10455]` (`#1` MM `Miescha`, `1,441.1 DPS`!).
  - **[Restoration Druid](../classes/druid-restoration.md) (`21/0/30` `#1` `1,323.9 HPS`!):** Drops `Wild Growth` for **`Nature's Grace [sp=16880]`** (`1.227s` GCD on every crit!) spamming `78× Regrowth R9` + `37× Rejuv R10` + `12× Swiftmend`!
- **Top-20 AoE/Plant Trinket Swaps:** **`Chained Essence of Eranikus [item=10455]` (`54` uses — highest in Hyjal!)**, **`Smokey's Lighter [item=13171]` (`26` uses — `2×` Fire cone vs Plant Treants!)**, **`Prism of Duality [item=278304]` (`17` uses — `3×` vs Elf Councilors!)**, and **`Royal Seal [item=18465]` (`43/60` Rogues!)**.

---

### 3.12 Nythus the Dreambound (`3348`)

> **Creature Type:** **DRAGONKIN** · **Fight Type:** Single-Target (`10%` Win!) + Lethal Root Add (`Crushing Brambles`) + `+1000%` Mana & `+100%` Damage Windows  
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

#### Buffs / Debuffs & Rotation Impact
- **Encounter Ends at `10%` HP!** Nythus turns friendly at `10%` — Warriors get only a `10%` Execute band (`20%→10%`) instead of `20%`, so never hold late-fight CDs expecting a full `20%→0%` Execute!
- **`Unstable Dream [sp=1270643]` / `[sp=1270810]` (`~0:55`, `30s` Raid Buff at `100%` Boss Mana):** Grants the entire raid **`+1,000%` Mana Regeneration AND `+15%` Haste for `30 seconds`** (currently triggers once per fight). **Rotation Rule:** Casters & Healers slam **MAX-RANK** spells nonstop (`Arcane Blast`, `Fireball`, `PoH R4`, `Regrowth R9`, `Renew R9`) — **ZERO `Life Tap`, ZERO `Evocation`, ZERO downranking** during `Unstable Dream`!
- **`Dreamless Waking [sp=1270648]` (`~1:25`, `10s` Stun + `+100%` DAMAGE TAKEN!):** Triggers the instant `Unstable Dream` ends — **THE single biggest parse multiplier in Hyjal Summit!**
  - **SYNC EVERY BURST CD INTO THIS EXACT `10s` WINDOW:** `Recklessness`, `Death Wish [sp=12328]`, `Arcane Power`, `Bestial Wrath`, `Rapid Fire`, `Blackhand's Breadth [sp=1318944]`, Night Elf **`Elune's Light [sp=1259799]`**, Gnome **`Eureka!`**, `Major Spellblasting`/`Mighty Rage`/`Frenzy` potions, and fresh **`Summon Hawk`** casts (Hawks **snapshot** the `+100%` amp!). Popping even `3s` late loses double damage!
  - **Pre-Waking Brambles Overlap:** One `Crushing Brambles` lands right before `Dreamless Waking` — either cleave them instantly before the `10s` stun opens, OR have healers hard-pump the 5 rooted players (and stun the brambles!) so DPS lose zero double-damage uptime!
- **`Crushing Brambles [sp=1271000]` (`~0:30` & repeated — LETHAL ROOT + STUN-RESET TECH!):**
  - Roots **5 random players** (can hit MT!), ticking **`1,203–1,733` Nature every `1.5s`** — **INSTANT DEATH** if still rooted when the cast finishes! Rooted players **CAN attack their own brambles**!
  - **Execution & Stun-Reset Trick:** Stack raid tightly on the far-right flank so melee/casters AoE-cleave all 5 brambles in `<3s`. **If a bramble timer is about to expire, STUN the bramble (`Hammer of Justice`, `Kidney Shot`, `Bash`, `Concussion Blow`, Iron Grenade) to RESET its cast timer!** Healers immediately hit rooted targets with instant `PW:S` / `Swiftmend` / `Regrowth R9` / `Flash Heal` (trapped Paladins/Mages can `Divine Shield [sp=1020]` / `Ice Block` if critical).
- **`Breath of Decay [sp=1315237]` (every `18–20s`, `40 yd` Frontal Cone — TANK SWAP!):** Deals `3,749` base Nature (`6,431` at 1+ stack!) + **stacking `+60%` Nature damage taken**! MT faces Nythus far-left while raid + OT stack far-right; **taunt swap every `1–2` stacks**. Overlap with `Crushing Brambles` (`1,733`) + `Rootbound Agony [sp=1270260]` (`244–355/2s`) can hit **`8,815` inside `1.52s`** — keep MT **`>9,500` HP** before every `3.0s` breath cast with `Rumsey Rum Black Label [item=25804]` + `Nature Protection Potion` / `Last Stand [sp=12975]` / `Shield Wall` (never waste potion CD on `Greater Stoneshield` right before a **Nature** breath!).
- **`Emerald Lightning [sp=1270262]` (WCL `[sp=1296416]` — FARTHEST-PLAYER BAIT!):** Always targets the **player FURTHEST from Nythus**, chaining to anyone within **`12 yd`** (up to 20 targets). Assign **`2` ranged baiters** in the center-back alternating max distance so bolts never jump into the right-side stack! (If one baiter gets `Crushing Brambles`, the second baiter steps further back while ranged free them.)

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **MANDATORY DRAGONKIN CASTER SWAP — `Draconic Infused Emblem [item=22268]` (`93` Top-20 Uses — Highest in Hyjal!):** Because `Nythus` is **Dragonkin**, `Draconic Infused Emblem`'s `8%` spell-hit proc doubles to **`+70` Spell Power for `10s`**! Adopted by **`19/20` (`95%`) Arcane**, **`15/20` (`75%`) Fire**, **`11/20` Balance**, **`11/20` Frost**, **`10/20` Elemental**, **`8/20` Demo**, **`7/20` Prot Paladin**, and **`4/20` Affliction**!
- **Boss-Specific Talent & Trinket Shifts:**
  - **[Survival Hunter](../classes/hunter-survival.md):** **`16/9/26` DW Melee** surges to `8/20` (`40%` vs `13%` avg; `14/20` combined DW Melee!) + **`DMC: Maelstrom` (`9/20`)**!
  - **[Destruction Warlock](../classes/warlock-destruction.md):** Locks **`7/11/33` (`19/20 = 95%`)**; **[Holy Priest](../classes/priest-holy.md):** `17/34/0` jumps to `10/20` (`50%`); **[Guardian Druid](../classes/druid-guardian.md):** Hits its **highest Hyjal median (`910.8`, `+300` DPS over Prot War/Pal!)** via Cat-weaving (`15/20` `Blackhand's Breadth`!), and `#1` [Feral Druid](../classes/druid-feral.md) (`Po Ot`, `1,362.2 DPS`) won with **`Golden Banana [item=270226]`** (`+32` All Stats `30s` in Forest!).

---

### 3.13 The Wild King (`3349`)

> **Creature Type:** Humanoid (Elf — `Valdrus Blackthorne`) + Shapeshift Forms (`Dread Raven`, `Thunder Lizard`, `Spider`, `Wild Form [sp=1269150]`) · **Fight Type:** 2-Phase End-Boss Endurance Marathon (`~3:05–3:45`) + Form-Swap Positioning & Tank-Swap Check  
> **Top-20 Median Duration:** `3:04–6:47` (median `3:25`) · **Speed Benchmarks:** `#10` `199.4s` | `#3` `185.9s` | `#2` `213.3s` | `#1` `212.2s`

#### Top-5 DPS, Top Tank & Top-2 Healers
| Role / Rank | Spec | Top-20 Med | `#1` Parse | Top-20 Floor | `#1` Player (Guild) | `#1` Talent | `#1` Trinkets *(Alliance Equivalents)* |
| :-: | :--- | :-: | :-: | :-: | :--- | :-: | :--- |
| **DPS #1** | [Subtlety Rogue](../classes/rogue-subtlety.md) | **`1,286.8`** | **`1,362.9`** | `1,271.7` | `Noddle Xd` (Salt) | `13/7/31` | `Gnomish Battle Chicken [10725]`, `Royal Seal [18465]` |
| **DPS #2** | [Fury Warrior](../classes/warrior-fury.md) | `1,174.9` | `1,281.8` | `1,144.6` | `Liora Sch` (Innocence) | `18/33/0` | `Blackhand's Breadth [13965]`, `Heart of Wyrmthalak [22321]` |
| **DPS #3** | [Assassination Rogue](../classes/rogue-assassination.md) | `1,154.5` | `1,252.9` | `1,129.8` | `Vynarian Rog` (Fusion) | `31/19/1` | `Cleansed Vilebranch Medallion [270275]`, `Royal Seal [18465]` |
| **DPS #4** | [Arms Warrior](../classes/warrior-arms.md) | `1,120.5` | `1,223.6` | `1,090.3` | `Dax Xo` (Vexillum) | `32/18/1` | `Blackhand's Breadth [13965]`, `Cleansed Vilebranch Medallion [270275]` |
| **DPS #5** | [Feral Druid](../classes/druid-feral.md) | `1,117.5` | `1,215.4` | `1,094.2` | `Java Pspspspsps` (Turtles) | `8/33/10` | `Blackhand's Breadth [13965]`, `Cleansed Vilebranch Medallion [270275]` |
| **Tank #1** | [Guardian Druid](../classes/druid-guardian.md) | **`866.1`** | **`985.5`** | — | `Mo Pawz` (TTK) | `9/32/10` | `Blackhand's Breadth [13965]`, `Behemoth Bones [280065]` |
| **Heal #1** | [Restoration Druid](../classes/druid-restoration.md) | **`996.1`** | `1,192.2` | `970.8` | `Voq Voq` (gon with the wind) | `11/0/40` | **`DMC: Blue Dragon [19288]`**, `Royal Seal [18470]` |
| **Heal #2** | [Holy Priest](../classes/priest-holy.md) | `988.1` | **`1,413.3`** | `939.4` | `Megsy Megs` (Refined) | `20/31/0` | `Royal Seal [18469]`, `Serenity Field [272439]` |

#### Buffs / Debuffs & Rotation Impact
- **Human Form Transitions (`0:00` & briefly between every `30s` form):** Casts **uninterruptible** **`Cosmic Wrath [sp=1270178]`** (`2s` cast, `3,700–4,200` Nature damage on MT) — keep MT topped through every form shift!
- **Phase 1 (`100%–45%`) — Random `30s` Shapeshift Forms (Never Repeats Consecutively):**
  1. **`Dread Raven Form [sp=1268774]` (`30s` — Loosely Stack Behind Boss):**
     - **`Dire Laceration [sp=1269603]` (TANK SWAP):** `1,250` Physical Bleed every `2s` + **`-50%` healing received** — **taunt swap on EVERY cast** (**Dwarf tank `Stoneform [sp=20594]`** wipes the bleed + `-10%` Phys DR!). *(A Feral Cat covering a brief OT swap MUST stay in `8/33/10` or `9/32/10` — never respec `0/41/10` Bear!)*
     - **`Dreadful Screech [sp=1269585]` (5-Target Magic Fear, `10s`):** **Dwarf Shamans drop `Tremor Totem [sp=8143]`**; Priests (`Dispel Magic [sp=988]` + `Fear Ward [sp=6346]` on MT/healers) & Paladins (`Cleanse [sp=4987]`) insta-dispel Feared allies!
  2. **`Spider Form [sp=1268815]` (`30s` — Loosely Stack Near Boss):**
     - **`Malignancy [sp=1269624]` (5-Target Poison):** `1,250` Nature every `3s` for `30s` (`29+` cleanses/kill!) — **ALL Paladins (`Cleanse`), Druids (`Abolish Poison [sp=2893]`), and Dwarf Shamans (`Poison Cleansing Totem [sp=8166]`)** insta-cleanse (`Dwarf Stoneform [sp=20594]` self-clears!).
     - **`Silken Tomb [sp=1269767]` (5 Web Cocoons):** Destroy cocoons immediately via tight stacked cleave *(does NOT occur in Phase 2!)*.
  3. **`Thunder Lizard Form [sp=1268826]` (`30s` — STRICT SPREAD!):**
     - **`Chain Lightning [sp=1269904]` (Tank-Targeted, up to `15` Bounces, `3,300–4,400+` scaling to `5,814` 1-Shots!):** MT stands at **max melee range in front**, melee stand at **max melee range directly behind** (opposite side of hitbox!), and **ranged/healers spread `10+ yd` far away from MT**! A **Dwarf Shaman `Grounding Totem [sp=8177]`** in the tank's party eats `Chain Lightning` completely (`#1` Enh cast `2×`!).
     - **`Savage Slam [sp=1269868]` (`2.7s` cast after Charge):** Charges a target and **stuns nearby players `4s`** — scatter immediately on charge (Human **`Will to Survive [sp=1259718]`** breaks stun!), then instantly re-establish the max-melee tank/melee split! *(Does NOT occur in Phase 2!)*
- **HP-Threshold Permanent Mechanics (Persist Through Phase 2!):**
  - **`85%` HP — `Dreamfall [sp=1269045]` / `[sp=1269185]` / `[sp=1327341]`:** Permanent **`301` Nature damage raid-wide every `2s`** until boss dies! Healers stop low-rank proc-fishing (`Rejuv R1`) and roll full `Renew R9` / `Wild Growth R3+R1` / `PoM` / `PW:S`.
  - **`65%` HP — `Convoke the Spirits [sp=1269047]`:** Spawns a **`Wild Spirit` every `8s`** from floor runes that **Fixates** a player and detonates massively on contact! **Kite & Cleave Rule:** Ranged DPS prioritize Spirits; fixated players **kite their Spirit cleanly across the boss** (never bridging `Chain Lightning` to the tank!) so melee cleave it down without losing boss uptime!
- **Phase 2 (`45%` HP) — `Wild Form [sp=1269150]` (`15s` Transformation Cast → Free Burn Window!):**
  - Combines **`Dire Laceration` + `Malignancy` + `Chain Lightning` + `Dreamfall` + `Convoke the Spirits`** + **ONE opening `Dreadful Screech`** at Phase 2 start (NO `Silken Tomb`, NO `Savage Slam`)!
  - **`Assimilation [sp=1269048]` / `[sp=1269532]` (Green Leech Pools):** Standing inside deals **`1,718` Nature every `2s` AND HEALS THE WILD KING for `1,718` every `2s`!** Anchor boss dead-center away from green pools and never step in green while kiting Spirits!
  - **DEADLY P2 OVERLAP — `Dire Laceration` + `Chain Lightning` Taunt-Delay Rule:** Off-tank stacks behind with melee, and **MUST DELAY TAUNT if `Chain Lightning [sp=1269904]` is casting** (running through melee to front chains `Chain Lightning` across the entire melee group!). Wait for `Chain Lightning` to land — OR drop a **Dwarf Shaman `Grounding Totem [sp=8177]`** in the tank's party!

#### Top-20 Talent/Trinket Swaps & Fight-Specific Tips & Tricks
- **Endurance Mana & `3:05+` Double-Cooldown Planning:**
  - **`Darkmoon Card: Blue Dragon [item=19288]` Mandatory for Resto Druids (`19/20 = 95%`!):** Longest fight in Hyjal (`3:04–6:47`) — `#1` [Restoration Druid](../classes/druid-restoration.md) `Voq Voq` (`11/0/40`), `#1` [Discipline Priest](../classes/priest-discipline.md) `Demi Boo` (`#3` healer overall at `757.4` beating Resto Shaman & Holy Paladin!), and long-kill casters rely on `Blue Dragon` + `2×` combat potions + `Demonic/Dark Rune`.
  - **Double 3-Minute Cooldowns:** Because kill times run `3:05–3:40`, fire **`Death Wish [sp=12328]`**, **`Bestial Wrath`**, **`Rage of the Farseer`**, and Night Elf **`Elune's Light [sp=1259799]`** right at **`0:00–0:05`** so a **2nd full cast lands cleanly inside `3:00–3:15` Execute / `Wild Form`!**
- **Peak Humanoid/Elf + Guardian Cat-Weave Showcase:**
  - **Humanoid/Elf:** Rogues lock **`Royal Seal [item=18465]` (`43/60` = `72%`, `18/20` Sub, `13/20` Combat, `12/20` Assa)**; Casters run **`Prism of Duality [item=278304]` (`15` uses)**; Hunters run **`Track Humanoids [sp=19883]`** (`#1` MM `Tree Ranger` `16/32/3` Hawk-Pet beat median by `+171.5 DPS`!; `#1` BM swapped to `2/5 Efficiency` for mana endurance!).
  - **Guardian Druid Cat-Weaving Masterclass (`19/20` `Blackhand's Breadth`, `9/20` `8/33/10`, `6/20` `Behemoth Bones [item=280065]`!):** `#1` Guardian `Mo Pawz` (`985.5 DPS`) spent **`81.37%` of the fight in Cat Form** (`36 Shreds`, `16 Rakes`, `8 Rips`, `16 Shifting Powers`, `Thistle Tea`), shifting to Bear solely for `Dire Laceration [sp=1269603]` taunts!
  - **Protection Warrior Final Benchmark (`#1` `Gillas Vibes`, `1/18/32`, `741.3 DPS`):** Ran `Ironfoe [item=11684]` + `Royal Seal [item=18466]` (`13/20`) + `21` Executes (`149.7 DPS` in sub-20%!).
  - **Pre-Summoned `Inferno` & `Matron's Call`:** `#1` [Destruction Warlock](../classes/warlock-destruction.md) (`Schmidt Splatlack`) squeezed `11.6%` total damage from `Inferno` (`1` cast); Healers (`#1` Disc Priest & `#1` Resto Shaman) weave `Matron's Call` / `Fireball` during low-damage openers.

---

## 4. Quick-Reference Hyjal Summit Raid Preparation Checklist (`<Muppets>` Alliance)

1. **Before Pull (`F1` or `Old Gloomlurker`):** Verify `20/20` Flasks (`Natural Aggression [sp=1293741]` / `Natural Accuracy [sp=1293740]` / `Supreme Power [sp=17628]` / `Distilled Wisdom [sp=17627]` / `Titans [sp=17626]`), stat `Well Fed` (`[sp=1248406]`–`[sp=1249927]`) **PLUS stacking `Dragonbreath Chili [item=12217]`**, temp weapon stones/oils (stack with `Windfury Totem [sp=10610]`!), and Neck enchants (`Agility +5 [ench=904]` / `Healing +11 / SP +4 [ench=8219]`). See [Consumables & Enchants](../mechanics/consumables-and-enchants.md).
2. **Bagged Mandatory Swap Trinkets (Zero Respecs!):**
   - **All Physical DPS & Tanks:** `Cleansed Vilebranch Medallion [item=270275]` (Forest baseline), `Seal of the Dawn [item=13209]` (*Gharalis*, *Kathris*), `Chained Essence of Eranikus [item=10455]` (*Bandalar*, *Council*), `Royal Seal of Eldre'Thalas [item=18465]` (Rogues on 6 Humanoid bosses), `Wild God's Favor [item=278487]` (*Sylvestris & Stormwraith*), `Flamebreak Talisman [item=280071]` (*Decay*, *Gloomlurker*), `Smokey's Lighter [item=13171]` (*Council* Plants), `Gnomish Battle Chicken [item=10725]` (*Bandalar*, *Decay*, *Priestess*, *Gloomlurker*, *Nythus*, *Wild King*).
   - **All Casters:** `Cleansed Vilebranch Icon [item=270276]` (Forest baseline), `Rune of the Dawn [item=19812]` (*Gharalis*, *Kathris*), `Draconic Infused Emblem [item=22268]` (*Nythus* Dragonkin + *Bandalar* AoE), `Prism of Duality [item=278304]` (6 Elf bosses — peaks on *Tracker Stillwind* & *Council*), `Wild God's Blessing [item=291869]` (*Sylvestris*), `Old Gloomlurker Eye [item=278419]` (*Decay*, *Gloomlurker*), `Smokey's Lighter [item=13171]` (*Council*).
   - **All Healers:** `Serenity Field [item=272439]`, `Darkmoon Card: Blue Dragon [item=19288]` (*Kathris*, *Council*, *The Wild King*), `Second Wind [item=11819]` (Mountainous 2×), `Royal Seal of Eldre'Thalas [item=18469/18470/18472]`, `Dormant Heart of the Mountain [item=249473]` (Disc on *Ala'ro*), `Luffa [item=19141]` (*Tracker Stillwind* `Serrated Barb`).
3. **Hard-Locked Raid Assignments:**
   - **Debuffs:** `Sunder Armor [sp=11597]` + `Faerie Fire [sp=9907]` (or `Curse of Recklessness [sp=11717]` backup — non-stacking Minor `-505` Armor!) + `Curse of the Elements [sp=1311680]` (all magic schools) + staggered `20s` `Blackhand's Breadth [sp=1318944]` rotation.
   - **Make-or-Break Mechanics:** Controlled edge dispels (`Mycosis` *Decay*, `Lunar`/`Umbral Mark` *Priestess*, `Arcane Bloom` *Battalion*); insta-decurses (`Curse of the Mountain` *Battalion*, `Ruination` *Sylvestris*, `Enfeeble` *Ala'ro*, `Tortured Mind` *Kathris*); `100%` kicks (`Shriek` *Kathris*, `Tranquility` *Council*); `Tranquilizing Shot [sp=19801]` (`Tiger's Fury` *Council*) + `Purge` (`Rejuvenation` *Council*); `Poison/Disease Cleansing Totems` (*Ala'ro* `Prismatic Affliction`, *Council* `Mass Insect Swarm`, *Wild King* `Malignancy`); `Holy Wrath [sp=429146]` AoE stuns (*Kathris* ghosts); `<3s` `Crushing Bramble` swaps + stun-resets + `Dreamless Waking` CD sync (*Nythus*); `Lunar Rage` melee disengage (*Ala'ro*); and `10+ yd` spread + tank-party `Grounding Totem [sp=8177]` (*The Wild King*).

---

*Continue exploring:* [The Barrow Deeps (Zone 3003) Boss Encyclopedia](./barrow-deeps.md) · [2026-12-30 Weekly Meta Report](../meta/2026-12-30-weekly-meta.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Wiki Index](../index.md)
