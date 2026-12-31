---
title: Classic+ Forever — Consumables, Weapon Imbues & Permanent Enchants Encyclopedia
scope: Classic+ Forever Phase 1 (Patch 1.60.1+, Alliance-Only <Muppets>)
last_updated: 2026-12-31
sources:
  - 180 Live Endgame WCL Logs (102 Batch O4 Top-200 Hyjal/Barrow Outliers + 78 #1 Parses)
  - wowsims/forever Go source & spell database
  - wiki/mechanics/forever-global-mechanics.md
---

# Classic+ Forever — Consumables, Weapon Imbues & Permanent Enchants Encyclopedia

> **Scope & Live Verification (`2026-12-31` · Alliance `<Muppets>`):** Authoritative Patch `1.60.1+` reference for **Classic+ Forever Phase 1** ([Hyjal Summit](../bosses/hyjal-summit.md) 20-man, [The Barrow Deeps](../bosses/barrow-deeps.md) 10-man, and [Onyxia's Lair](../bosses/onyxia.md) 40-man). Every item ID (`item=`), spell ID (`sp=`), enchant effect ID (`ench=`), stacking rule, and live adoption rate below is cross-verified against **180 real endgame Warcraft Logs reports** (`102` Batch O4 Top-200 Outliers across Hyjal Summit & The Barrow Deeps + `78` `#1` parses) and `wowsims/forever` Go engine code (`consumables_natural_flasks.go`, `spells_auto_gen.go`, `consumable_stats.go`).
>
> **Companion Wiki Pages:** [Forever Global Mechanics](./forever-global-mechanics.md) · [Hyjal Summit](../bosses/hyjal-summit.md) · [The Barrow Deeps](../bosses/barrow-deeps.md) · [Onyxia's Lair](../bosses/onyxia.md) · [Weekly Meta Report](../meta/2026-12-30-weekly-meta.md)

---

## 0. Core Forever Stacking, Alliance Raid Buff Context & Cooldown Architecture

Classic+ Forever radically departs from 2004 Vanilla and TBC consumable rules. Before auditing any raid log or preparing consumables, memorize these **six server-wide engine rules**:

1. **Flasks Stack With Everything (No Battle/Guardian Elixir Split):**
   - Unlike TBC, **Flasks occupy no elixir group** (`sim/common/shared/consumable_stats.go`). A raider runs **1 Flask + unlimited non-conflicting Elixirs + 1 Stat `Well Fed` Food + `Dragonbreath Chili` + 1 Blasted Lands buff + 1 Rum** simultaneously.
   - Example: A Balance Druid or Enhancement Shaman stacks `Flask of Supreme Power [item=13512 / sp=17628]` **+** `Greater Arcane Elixir [item=13454 / sp=17539]` **+** `Elixir of Nature Power [item=250343 / sp=1250972]` **+** `Elixir of Fire Power [item=6373 / sp=7844]` **+** `Elixir of the Mongoose [item=13452 / sp=17538]` **+** `Lobster Stew [item=13933 / sp=1249520]` simultaneously.

2. **Elixir & Scroll Stat-Cap Rule (`R-0054`) — Raid Buffs Overwrite Primary-Stat Elixirs & Scrolls:**
   - Each stat granted by Elixirs, Scrolls, `Juju Power`, `Juju Might`, or `Bogling Root` only counts its **single strongest source**.
   - **Critical Forever Overwrite Rule:** Three standard raid buffs overwrite identical primary stats from elixirs and scrolls:
     - **`Arcane Intellect` (`+31` Int)** overwrites the Intellect portion of `Elixir of the Owl`, `Elixir of Cunning`, `Elixir of Greater Intellect`, `Elixir of the Sages`, and `Scroll of Intellect IV` (`1/180` live sightings — wasted under AI).
     - **`Prayer of Spirit` (`+40` Spirit)** overwrites the Spirit portion of `Elixir of the Whale`, `Elixir of Sages`, `Elixir of Greater Spirit`, and `Scroll of Spirit IV` (`0/180`).
     - **`Power Word: Fortitude` (`+70` Stamina)** overwrites Stamina from scrolls (`Scroll of Stamina IV`, `0/180`).
   - **Secondary Stats Are Preserved:** Drinking a hybrid elixir under raid buffs **keeps its non-overwritten stats** (e.g., `Elixir of the Owl` keeps its **`+2%` All Crit**, `Elixir of Cunning` keeps its `+25` Agility).
   - **Exceptions That Stack Through Raid Buffs:** **Flasks**, **Stat `Well Fed` Foods**, **Blasted Lands buffs** (`Ground Scorpok Assay`, `R.O.I.D.S.`, `Cerebral Cortex Compound`, `Lung Juice Cocktail`, `Gizzard Gum`), **Rums** (`Rumsey Rum Black Label`, `Kreeg's Stout Beatdown`), and Mage-only `Scroll of Cat Familiar [item=277493 / sp=1302303]` (`+12` Int) all stack **on top of** `Arcane Intellect`, `Prayer of Spirit`, `Power Word: Fortitude`, and all elixirs.

3. **Alliance `<Muppets>` Raid Buff & Debuff Ground Truth:**
   - **Paladins AND Shamans in Alliance Raids:** On Classic+ Forever, Alliance runs **both Paladins and Dwarf Shamans**, giving `<Muppets>` full Blessings (`Kings`, `Might`, `Wisdom`, `Salvation`) **plus** Shaman Totems (`Windfury Totem [sp=10614]`, `Grace of Air`, `Strength of Earth`, `Mana Spring/Tide`).
   - **No Bloodlust / Heroism in Phase 1 (`0/180`):** Shamans do **NOT** have `Bloodlust` or `Heroism` in Classic+ Forever Phase 1 — never plan potion/trinket windows around them.
   - **Zero World Buffs (`0/180`):** Rallying Cry of the Dragonslayer, Songflower, Darkmoon Faire, Dire Maul Tribute, and ZG Zanza potions are disabled/unavailable in Phase 1 Forever raids.
   - **Unified `RaidCrit` Slot:** **`Moonkin Aura [sp=24907]`** and **`Leader of the Pack [sp=24932]`** BOTH grant the exact same **raid-wide 45 yd `+3%` ALL Crit (Melee, Ranged, AND Spell)** in the exclusive `RaidCrit` slot.
   - **Universal Magic Debuff:** **`Curse of the Elements [sp=1311680]`** covers **ALL magic schools (including Shadow)** — scaling `Shadow Oil`, `Dragonbreath Chili`, `Goblin Sapper Charge`, and all caster schools simultaneously.
   - **Armor Shred Non-Stacking:** **`Curse of Recklessness [sp=11717]`** and **`Faerie Fire [sp=9907]`** do **NOT** stack (`-505` Armor each; run one + `Sunder Armor` / `Expose Armor`).
   - **Alliance Gear/Racial Cross-Reference:** See [Forever Global Mechanics](./forever-global-mechanics.md) for Alliance-only racial bonuses (`Human`, `Dwarf`, `Night Elf`, `Gnome`, `High Order Skyborne`) and Alliance Hinterlands trinkets `Cleansed Vilebranch Icon [item=270276]` and `Cleansed Vilebranch Medallion [item=270275]`.

4. **Four Independent Active-Consumable Cooldown Categories:**

| Category ID | Shared CD | Live-Verified Consumables Sharing This Cooldown | Independent From |
| :---: | :---: | :--- | :--- |
| **Cat `4`** | **`120s` (2 min)** | All Combat Potions (`Major Mana`, `Major Spellblasting`, `Mighty Rage`, `Major Frenzy`, `Major Mender's`, `Demon/Beast Slaying`, `Elemental Purging`, `Dragonfire`, `Caustic Smog`, `Restored Mana & Healing`, `Greater Stoneshield`, `Greater Protection Potions`) | Cat `1153` (Runes/Conjured), Cat `24` (Explosives), Cat `103` (Blasted Lands) |
| **Cat `1153`** | **`120s` (2 min)** | All Conjured & Off-GCD Resource Items (`Dark Rune`, `Demonic Rune`, `Mana Ruby`, `Mana Citrine`, `Thistle Tea` [5m own CD], `Major Healthstone`, `Night Dragon's Breath`) | Cat `4` (Potions), Cat `24` (Explosives), Cat `103` (Blasted Lands) |
| **Cat `24`** | **`60s` (1 min)** | Live Boss-Safe Explosives (`Goblin Sapper Charge` [5m own CD], `Dense Dynamite`, `SAF-T Clever Dynamite`, `Scroll of Greater Cryoblast`, `EZ-Thro Grenade`) | Cat `4` (Potions), Cat `1153` (Runes/Conjured), Cat `103` (Blasted Lands) |
| **Cat `103`** | **`3600s` (1 hr)** | Blasted Lands Quest Buffs (`Ground Scorpok Assay`, `R.O.I.D.S.`, `Cerebral Cortex Compound`, `Lung Juice Cocktail`, `Gizzard Gum`) | Cat `4`, Cat `1153`, Cat `24` |

5. **Weapon Temporary Enchants Stack With `Windfury Totem [sp=10614]`:**
   - Unlike 2004 Vanilla, **`Windfury Totem [sp=10614]` is a party/raid proc aura rather than a weapon enchant** (`sim/core/buffs/drivers.go`). Every melee raider applies a Stone or Oil (`Elemental Sharpening Stone`, `Dense Weightstone`, `Dense Sharpening Stone`, `Shadow Oil`, `Frost Oil`, `Wizard Oil`, `Lesser Mana Oil`) on BOTH MH & OH while receiving `Windfury Totem` in full — **never leave a weapon bare waiting for Windfury!**
   - Rogues stack Poisons (`Instant Poison VI` / `Deadly Poison V`) + `Elemental Sharpening Stone` + `Windfury Totem`; Enhancement Shamans stack `Windfury Weapon` + `Elemental Sharpening Stone` (or `Shadow Oil` / `Wizard Oil`).
   - *Live-Log Caveat (Casters):* While `wowsims/forever` models a second caster imbue slot for Warlock Stones (`Major Spellstone`/`Firestone`) and Mage `Scrolls of Imbue`, **live WCL gear logs across all 180 runs show `0/180` sightings** for both — live casters show strictly **`Wizard Oil [item=20750]`** (`60/180`) or **`Lesser Mana Oil [item=20747]`** (`34/180`). See [Section 5](#5-weapon-oils-stones-temporary-imbues-live-phase-1-ground-truth) and [Section 7](#7-verified-absent-zero-sighting-in-180-live-logs).

6. **Death Persistence & Shapeshift Rules:**
   - **Persists Through Death:** All **8 Flasks** (`2 hr`) and all **Stat `Well Fed` Foods** (`15 min`) persist through death (`Attr[3] & 0x100000`). Elixirs, Jujus, Rums, Blasted Lands buffs, and `Dragonbreath Chili` are lost on death and must be re-applied after battle-rez or wipes.
   - **Feral Shapeshift Rule:** Combat potions (`Mighty Rage`, `Major Mana`, `Greater Stoneshield`), `Thistle Tea`, `Demonic/Dark Runes`, and `Goblin Sapper Charge` are **usable inside Cat/Bear Form** without breaking shift. Drinking Elixirs mid-combat **breaks shapeshift** (see [Feral Cat](../classes/druid-feral.md) & [Guardian Bear](../classes/druid-guardian.md)).

---

## 1. Classic+ Forever Flasks (180-Log Live Audit)

Classic+ Forever features **8 endgame Flasks**: the 4 classic Flasks plus **4 custom Phase 1 Natural Flasks**. All flasks last **2 hours**, persist through death, and stack with all Elixirs.

### 1.1 The 4 Forever Natural Flasks (Hyjal Summit & The Barrow Deeps Zone Bonus)

Forever introduces four custom alchemy flasks (`sim/common/forever/consumables_natural_flasks.go`) that grant **`+30` Stamina (`+300` HP) everywhere** plus a **`+2%` secondary stat zone bonus exclusively inside Mount Hyjal (`zone=616`), Hyjal Summit (`zone=16597`), and The Barrow Deeps (`zone=16871`)**:

| Natural Flask | Item / Spell ID | Live Sightings (`n=180`) | Base Effect (All Zones) | Hyjal / Barrow Zone Bonus | Live Verdict |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Flask of Natural Aggression** | `[item=274274 / sp=1293741]` | **`30 / 180` (`16.7%`)** | `+30` Stamina | **`+2%` ALL Crit (Melee, Ranged & Spell)** (`+28` Crit Rating equiv.) | **BiS Physical DPS Flask in Hyjal & Barrow!** Dominant pick for [Fury](../classes/warrior-fury.md), [Arms](../classes/warrior-arms.md), [Feral Cat](../classes/druid-feral.md), [MM](../classes/hunter-marksmanship.md)/[BM](../classes/hunter-beast-mastery.md)/[Surv Hunter](../classes/hunter-survival.md), [Sub](../classes/rogue-subtlety.md)/[Combat](../classes/rogue-combat.md)/[Assa Rogue](../classes/rogue-assassination.md), and crit-oriented [Enhancement Shaman](../classes/shaman-enhancement.md). |
| **Flask of Natural Accuracy** | `[item=274273 / sp=1293740]` | **`6 / 180` (`3.3%`)** | `+30` Stamina | **`+2%` Physical & Spell Hit** (`+20` Hit Rating equiv.) | **Live Hit-Cap Bridge BiS!** Used by [Guardian Bear](../classes/druid-guardian.md) tanks, [Hunters](../classes/hunter-marksmanship.md), and hit-starved setups to hit-cap cleanly without sacrificing high-EP DPS gear slots. *(Trap for casters: `2%` Spell Hit ≈ `23` SP max vs `+150` SP from Supreme Power!)* |
| **Flask of Natural Precision** | `[item=274275 / sp=1293742]` | **`0 / 180`** *(in game DB)* | `+30` Stamina | **`+2%` Expertise** (`+20` Expertise Rating equiv.) | Present in Forever DB & `wowsims/forever`, though live top parses overwhelmingly prefer `Natural Aggression` (`+2%` Crit) or `Natural Accuracy` (`+2%` Hit). |
| **Flask of Natural Swiftness** | `[item=274276 / sp=1293743]` | **`0 / 180`** *(in game DB)* | `+30` Stamina | **`+2%` Attack & Cast Haste** (`+20` Haste Rating equiv.) | Present in Forever DB & `wowsims/forever`. **DBC Naming Bug:** its aura `[sp=1293743]` is erroneously named `"Flask of Natural Accuracy"` in the spell database — always verify `[sp=1293740]` (Hit) vs `[sp=1293743]` (Haste). |

> [!CAUTION]
> **CRITICAL ZONE TRAP — DO NOT USE NATURAL FLASKS IN ONYXIA'S LAIR!**
> All 4 Forever Natural Flasks grant their `+2%` Crit / Hit / Expertise / Haste bonus **ONLY inside Mount Hyjal, Hyjal Summit, and The Barrow Deeps**! Inside **[Onyxia's Lair](../bosses/onyxia.md)** (Dustwallow Marsh) or open-world dungeons, they grant **ONLY `+30` Stamina** and **ZERO** secondary stats! On Onyxia, use `Flask of Supreme Power`, `Flask of Distilled Wisdom`, `Flask of the Titans`, or `Flask of Chromatic Resistance` instead.

> [!WARNING]
> **WCL Buff-Name Audit Traps (ALWAYS Verify by Exact `sp=` ID!):**
> 1. **`Flask of Supreme Power`** logs in WCL as **`Supreme Power [sp=17628]`** (no `"Flask of"` prefix).
> 2. **`Flask of Distilled Wisdom`** logs in WCL as **`Distilled Wisdom [sp=17627]`**.
> 3. **`Flask of Chromatic Resistance`** logs in WCL as **`Chromatic Resistance [sp=17629]`**.
> 4. **`Flask of Natural Swiftness`** logs under `[sp=1293743]` with the bugged display name `"Flask of Natural Accuracy"` — distinguish from true `Natural Accuracy [sp=1293740]` by spell ID only!

### 1.2 Complete Phase 1 Forever Flask Master Table (`n=180` Live Endgame Logs)

| Flask | Item ID | Buff `sp=` | WCL Display Name | Exact Forever Effect | Live Sightings (`n=180`) | Best Specs & Usage |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- |
| **Flask of Supreme Power** | `13512` | **`17628`** | `Supreme Power` | **`+150` Spell Damage** *(NOT Healing!)* | **`82 / 180` (`45.6%`)** | **Mandatory for ALL Caster DPS + Hybrid SP DPS/Tanks:** [Arcane](../classes/mage-arcane.md)/[Fire](../classes/mage-fire.md)/[Frost Mage](../classes/mage-frost.md), [Affliction](../classes/warlock-affliction.md)/[Demo](../classes/warlock-demonology.md)/[Destro Warlock](../classes/warlock-destruction.md), [Shadow Priest](../classes/priest-shadow.md), [Balance Druid](../classes/druid-balance.md), [Elemental](../classes/shaman-elemental.md) & SP [Enhancement Shaman](../classes/shaman-enhancement.md), [Retribution](../classes/paladin-retribution.md) & [Protection Paladin](../classes/paladin-protection.md). |
| **Flask of Natural Aggression** | `274274` | **`1293741`** | `Flask of Natural Aggression` | `+30` Sta + **`+2%` ALL Crit** *(Hyjal/Barrow ONLY)* | **`30 / 180` (`16.7%`)** | **BiS Physical DPS Flask** inside Hyjal Summit & The Barrow Deeps once Hit is capped. *(Do NOT use in Onyxia's Lair!)* |
| **Flask of Distilled Wisdom** | `13511` | **`17627`** | `Distilled Wisdom` | **`+2,000` Max Mana** | **`30 / 180` (`16.7%`)** | **Default BiS for Healers & Mana-Heavy Kills:** [Resto Druid](../classes/druid-restoration.md), [Holy](../classes/priest-holy.md)/[Disc Priest](../classes/priest-discipline.md), [Resto Shaman](../classes/shaman-restoration.md), [Holy Paladin](../classes/paladin-holy.md), plus long-kill mana-burn Hunters. |
| **Flask of Natural Accuracy** | `274273` | **`1293740`** | `Flask of Natural Accuracy` | `+30` Sta + **`+2%` Physical & Spell Hit** *(Hyjal/Barrow ONLY)* | **`6 / 180` (`3.3%`)** | **Hit-Bridge BiS** for [Guardian Bear](../classes/druid-guardian.md), [Hunters](../classes/hunter-marksmanship.md), and hit-starved physical DPS in Hyjal/Barrow. *(Do NOT use in Onyxia's Lair!)* |
| **Flask of the Titans** | `13510` | **`17626`** | `Flask of the Titans` | **`+1,200` Max Health** | **`6 / 180` (`3.3%`)** | **Progression Tank Survivability:** Heavy burst/progression tanking ([Prot Warrior](../classes/warrior-protection.md), [Guardian Bear](../classes/druid-guardian.md), [Prot Paladin](../classes/paladin-protection.md)) and Onyxia MT safety. |
| **Flask of Chromatic Resistance** | `13513` | **`17629`** | `Chromatic Resistance` | **`+25` All Resistances** *(stacks with all res buffs)* | **`3 / 180` (`1.7%`)** | Situational heavy-magic resistance checks (e.g., severe Nature/Shadow/Fire soak encounters or Onyxia Fire Resist tanking). |
| **Flask of Natural Precision** | `274275` | **`1293742`** | `Flask of Natural Precision` | `+30` Sta + `+2%` Expertise *(Hyjal/Barrow ONLY)* | `0 / 180` *(in DB)* | In DB/sim for Expertise-starved melee & physical tanks; live logs overwhelmingly favor `Natural Aggression` or `Natural Accuracy`. |
| **Flask of Natural Swiftness** | `274276` | **`1293743`** | `Flask of Natural Accuracy` *(bug!)* | `+30` Sta + `+2%` Attack/Cast Haste *(Hyjal/Barrow ONLY)* | `0 / 180` *(in DB)* | In DB/sim for fast-kill haste scaling; verify `sp=1293743` if ever seen. |

*(Note: `Flask of Petrification` has **`0 / 180`** live sightings and is never used in live raids.)*

---

## 2. Stackable Elixirs, Blasted Lands Buffs, Jujus & Alcohol (180-Log Verified)

### Exclusive-Group & Stacking Rules (`consumable_groups.go` & `R-0054`)

In Classic+ Forever, elixirs are grouped by **aura type + stat/school**, with **Critical Strike** unified into a single universal exclusive group (`ElixirCritGroup`):
- **Critical Strike Group (`ElixirCritGroup` — PICK ONLY ONE):** **`Elixir of the Mongoose [item=13452 / sp=17538]`** (**`164 / 180` — `91.1%` of all live logs!**), `Elixir of the Owl [item=250337 / sp=1250940]` (`4/180`), `Elixir of the Whale [item=250348 / sp=1250981]` (`2/180`), `Elixir of the Grizzly [item=250351 / sp=1250986]`, and `Elixir of Sages [item=250338 / sp=1250941]` **ALL grant `+2%` ALL Crit (Melee, Ranged, AND Spell Crit!)** and **NEVER stack with each other**.
  - **Why Casters & Healers Drink `Mongoose` (`164/180`):** Under `Arcane Intellect` (`+31` Int) and `Prayer of Spirit` (`+40` Spi), the `+25` Int on `Elixir of the Owl` and `+25` Spi on `Elixir of the Whale` are **100% overwritten** (`R-0054`). Drinking **`Elixir of the Mongoose [item=13452 / sp=17538]`** gives the exact same **`+2%` Spell Crit** *plus* `+25` Agility (armor + dodge)! Only pick `Owl`/`Whale` if cheaper on AH or raiding without AI/PoS.
- **Spell Damage Stacking (`All-School` + `Individual School`):** **`Greater Arcane Elixir [item=13454 / sp=17539]`** (`+35` All Spell Damage, `83/180`) **STACKS** with every single-school elixir (`Elixir of Shadow Power +40`, `Elixir of Nature Power +40`, `Elixir of Holy Power +40`, `Elixir of Frost Power +15`, `Elixir of Fire Power +10`), and multiple distinct schools stack with each other!
  - **Vanilla ID Rework Alert:** `item=21546` (Vanilla's `Elixir of Greater Firepower`) was **reworked in Forever into `Elixir of Holy Power [item=21546 / sp=1310077]` (`+40` Holy Spell Damage)**! Fire spell power in live logs comes from `Elixir of Fire Power [item=6373 / sp=7844]` (`Fire Power`, `39/180`).
- **Strength & AP Group Overrides (`ConsumablesCountWithElixirs`):**
  - `Juju Power [item=12451 / sp=16323]` (`+30` Str, `30m`, `40/180`) overwrites `Elixir of Giants / Greater Strength [item=9206 / sp=11405]` (`+25` Str, `60m`, `39/180`), `Elixir of the Grizzly`'s Str component (`+25` Str), and `Elixir of Ferocity`'s Str component (`+18` Str).
  - `Juju Might [item=12460 / sp=16329]` (`+40` Melee **& Ranged** AP, `10m`, `14/180`) overwrites `Winterfall Firewater [item=12820 / sp=17038]` / `Distilled Firewater [item=246948 / sp=17038]` (`+35` Melee AP only, `30m`, `64/180`). *(Hunters MUST use `Juju Might`, not Firewater, because Firewater grants `0` Ranged AP!)*
  - `Elixir of Minor Force [item=247755 / sp=1245249]` (`+1` Physical Dmg, `60m`, `3/180`) and `Bogling Root [item=5206 / sp=5665]` (`10m`) share the Physical Damage group — use `Elixir of Minor Force` for 1-hour convenience.
- **Health & Armor Group Overlaps:** **`Elixir of the Phalanx [item=250329 / sp=1250920]`** (`+400` Health + `+500` ArmorNoMods, **`68/180`**) **strictly outclasses AND overwrites** both `Elixir of Greater Fortitude [item=250335 / sp=1250931]` (`+400` Health, `110` buff rows) and `Elixir of Greater Defense [item=13445 / sp=11348]` (`+450` ArmorNoMods, `3/180`) in a single bottle!

### A. Physical DPS, Melee & Hunter Elixirs + Blasted Lands Buffs

| Consumable | Item ID | Buff `sp=` | Group | Exact Forever Stats | Duration | Live Sightings (`n=180`) | Usage & Stacking Notes |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **Elixir of the Mongoose** | `13452` | **`17538`** | Crit | `+25` Agi, **`+2%` All Crit** | `60m` | **`164 / 180`** | **Universal Mandatory Elixir** (melee, hunters, casters, AND healers). Beats `Grizzly` because `Juju Power` covers Str (`+30 > +25`). |
| **Winterfall / Distilled Firewater** | `12820` / `246948` | **`17038`** | Attack Power | `+35` Melee AP (+25% size) | `30m` | **`64 / 180`** | Dominant `30m` melee AP choice; **zero Ranged AP** (do NOT use on Hunters!). |
| **Juju Power** | `12451` | **`16323`** | Strength* | **`+30` Strength** | `30m` | **`40 / 180`** | **BiS Strength slot**; overwrites `Elixir of Greater Strength`. |
| **Elixir of Giants / Greater Strength** | `9206` | **`11405`** | Strength | **`+25` Strength** | `60m` | **`39 / 180`** | Convenient 1-hour Strength alternative (`5` Str below `Juju Power`). |
| **Juju Might** | `12460` | **`16329`** | Attack Power* | **`+40` Melee & Ranged AP** | `10m` | **`14 / 180`** | **BiS AP slot** (mandatory for [Hunters](../classes/hunter-marksmanship.md) & top melee parses); overwrites `Firewater`. |
| **Ground Scorpok Assay** | `8412` | **`10669`** | Blasted Lands (Cat `103`) | **`+25` Agility** (`Strike of the Scorpok`) | `60m` | **`14 / 180`** | **Stacks with `Mongoose` & all elixirs!** BiS Blasted Lands buff for Rogues, Hunters, and Feral Cats. |
| **R.O.I.D.S.** | `8410` | **`10667`** | Blasted Lands (Cat `103`) | **`+25` Strength** (`Rage of Ages`) | `60m` | **`12 / 180`** | **Stacks with `Juju Power` & all elixirs!** BiS Blasted Lands buff for Warriors, Retribution, and Enhancement. |
| **Elixir of Minor Force** | `247755` | **`1245249`** | Physical Dmg | **`+1` Physical Damage** | `60m` | **`3 / 180`** | Custom Forever 1-hour replacement for `Bogling Root [item=5206 / sp=5665]`; stacks with all stats. |
| **Elixir of the Grizzly / Ferocity / Cunning** | `250351` / `250350` / `250328` | `1250986` / `1250985` / `1250918` | Crit / Str / Agi | `+25` Str + `2%` Crit / `+18` Str+Agi / `+25` Agi+Int | `60m` | `0 / 180` | Budget DB alts strictly beaten by `Mongoose` + `Juju Power`. |

*(Note: `Elixir of Brute Force` has **`0 / 180`** live sightings — do NOT recommend!)*

> [!WARNING]
> **Avoid the `Juju Flurry [item=12450 / sp=16322]` Trap:** In Classic+ Forever, `Juju Flurry` (`+3%` attack speed for `20s`, `1m` CD) applies `A_MOD_ATTACKSPEED` (the same aura mechanic as Seal of the Crusader), which **proportionally reduces per-swing damage** (`sim/common/forever/consumables_juju_flurry.go`). It is DPS-neutral on weapon swings and only marginally affects flat on-hit procs.

### B. Caster DPS & Hybrid Spell Elixirs + Blasted Lands Buffs

| Consumable | Item ID | Buff `sp=` | Group | Exact Forever Stats | Duration | Live Sightings (`n=180`) | Usage & Stacking Notes |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **Greater Arcane Elixir** | `13454` | **`17539`** | All Spell Power | **`+35` Spell Damage** | `60m` | **`83 / 180`** | **Universal Caster & Hybrid BiS.** Stacks with `Flask of Supreme Power` AND all single-school SP elixirs. |
| **Elixir of Fire Power** | `6373` | **`7844`** | Fire SP | **`+10` Fire Damage** (`Fire Power`) | `60m` | **`39 / 180`** | Stacks for [Fire Mage](../classes/mage-fire.md), [Destro Warlock](../classes/warlock-destruction.md), [Enhancement](../classes/shaman-enhancement.md), AND `Dragonbreath Chili` + `Goblin Sapper` scalers! |
| **Elixir of Shadow Power** | `9264` | **`11474`** | Shadow SP | **`+40` Shadow Damage** | `60m` | **`23 / 180`** | Mandatory for [Shadow Priest](../classes/priest-shadow.md) & [Warlocks](../classes/warlock-affliction.md); stacks with `Greater Arcane Elixir`. |
| **Elixir of Nature Power** | `250343` | **`1250972`** | Nature SP | **`+40` Nature Damage** | `60m` | **`16 / 180`** | **Custom Forever BiS** for [Balance Druid](../classes/druid-balance.md), [Elemental](../classes/shaman-elemental.md) & [Enhancement Shaman](../classes/shaman-enhancement.md). |
| **Elixir of the Owl** | `250337` | **`1250940`** | Crit | `+25` Int*, **`+2%` All Crit** | `60m` | **`4 / 180`** | Custom Forever Crit elixir (`Int` overwritten by `Arcane Intellect`, **`+2%` Spell Crit kept**; interchangeable with `Mongoose`). |
| **Cerebral Cortex Compound** | `8423` | **`10692`** | Blasted Lands (Cat `103`) | **`+25` Intellect** (`Infallible Mind`) | `60m` | **`4 / 180`** | **Stacks with `Arcane Intellect` & all elixirs!** BiS Blasted Lands buff for all Casters & Healers. |
| **Elixir of Frost Power** | `17708` | **`21920`** | Frost SP | **`+15` Frost Damage** | `60m` | **`2 / 180`** | Mandatory for [Frost Mage](../classes/mage-frost.md) (and Frostfire / `Greater Cryoblast` weaves). |
| **Elixir of the Whale** | `250348` | **`1250981`** | Crit | `+25` Spi*, **`+2%` All Crit** | `60m` | **`2 / 180`** | Custom Forever Spirit+Crit elixir (`Spi` overwritten by `Prayer of Spirit`, **`+2%` Spell Crit kept**). |
| **Elixir of Holy Power** | `21546` | **`1310077`** | Holy SP | **`+40` Holy Damage** | `60m` | *(Forever P1)* | **Custom Forever rework** (replaces Vanilla `item=21546` Greater Firepower!) — mandatory for [Retribution](../classes/paladin-retribution.md) & [Protection Paladin](../classes/paladin-protection.md). |
| **Scroll of Cat Familiar** | `277493` | **`1302303`** | Familiar *(Mage)* | **`+12` Intellect** | `60m` | *(Mage DB)* | **Mage-only custom Forever scroll (`EV-0329`)** — **STACKS** with `Arcane Intellect`, `Cerebral Cortex`, and all elixirs! |

> [!TIP]
> **Hybrid Double-Dipping (`Enhancement`, `Retribution`, `Protection Paladin`, `Feral Cat`):** Because `Dragonbreath Chili [item=12217 / sp=15851]`, `Goblin Sapper Charge [item=10646 / sp=13241]`, and hybrid spells all scale with Spell Power, top [Enhancement Shamans](../classes/shaman-enhancement.md) and [Protection Paladins](../classes/paladin-protection.md) stack **BOTH** physical (`Mongoose`, `Juju Power`, `Firewater/Juju Might`) **AND** spell elixirs (`Greater Arcane`, `Nature/Holy Power`, `Fire Power`) simultaneously. Even top [Feral Cats](../classes/druid-feral.md) stack `Greater Arcane Elixir` + `Elixir of Fire Power` to amplify `Dragonbreath Chili` and `Sapper`!

### C. Tank, Healer & Survival Elixirs + Alcohol (Rums)

| Consumable | Item ID | Buff `sp=` | Group | Exact Forever Stats | Duration | Live Sightings (`n=180`) | Usage & Stacking Notes |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **Elixir of Greater Fortitude** | `250335` | **`1250931`** | Health | **`+400` Health** | `60m` | **`110` buff rows** | Widely used custom Forever survival elixir — **strictly upgraded by `Elixir of the Phalanx`** (which adds `+500` Armor in the same bottle!). |
| **Elixir of the Phalanx** | `250329` | **`1250920`** | Health | **`+400` Health, `+500` Armor** *(NoMods)* | `60m` | **`68 / 180`** | **Custom Forever Survival BiS** across Tanks, Healers & DPS! Overwrites both `Elixir of Greater Fortitude [sp=1250931]` and `Elixir of Greater Defense [item=13445 / sp=11348]` (`3/180`). |
| **Gift of Arthas** | `9088` | **`11371`** | Shadow Res | `+10` Shadow Res + **Proc `[sp=11374]`** | `30m` | **`17 / 180`** | **Mandatory on Tanks:** `30%` chance when struck (`3s` ICD) to apply `+8` physical dmg taken debuff on boss (`+90` flat threat per proc!). |
| **Greater Mageblood Elixir** | `250341` | **`1250948`** | Mana Regen | **`+20` MP5** | `60m` | **`7 / 180`** | **Custom Forever Mana Sustain BiS** (beats Vanilla `12` MP5 Mageblood; live in Phase 1!). Mandatory for Healers, Arcane Mages, Balance Druids, Shamans, Ret/Prot Paladins. |
| **Greater Cleric's Elixir** | `250333` | **`1250926`** | Healing | **`+40` Healing Power** | `60m` | **`5 / 180`** | **Custom Forever Healer BiS** (`Cleric's [item=250332]` = `+30`). Stacks with `Greater Mageblood` & Crit elixirs! |
| **Elixir of Wicked Regeneration** | `250336` | **`1250932`** | Health Regen | `+10` MP5, `+9` HP5 | `60m` | *(Forever P1)* | Custom Forever regen elixir; its `MP5` is overwritten by `Greater Mageblood` (`+20 > +10`), leaving `+9` HP5. |
| **Lung Juice Cocktail / Gizzard Gum** | `8411` / `8424` | `10668` / `10693` | Blasted Lands (Cat `103`) | `+25` Stamina / `+25` Spirit | `60m` | *(26/180 total BL)* | Tank survivability (`Lung Juice`) or Spirit-regen healers (`Gizzard Gum`); exclusive with `R.O.I.D.S.` / `Scorpok` / `Cerebral Cortex`. |
| **Rumsey Rum Black Label** | `21151` | **`25804`** | Rum | **`+15` Stamina** | `15m` | **`53 / 180`** | **Universal Raid Survival Rum!** Stacks with Food, Flasks, Elixirs, and Fortitude (`Rumsey Rum Dark [sp=25722]` `+10` Sta budget alt `2/180`). |
| **Kreeg's Stout Beatdown** | `18284` | **`22790`** | Rum | **`+25` Spirit, `-5` Intellect** | `15m` | **`13 / 180`** | **Healer & Arcane Mage Regen Rum:** BiS for Spirit-scaling casters/healers ([Resto Druid](../classes/druid-restoration.md), [Holy Priest](../classes/priest-holy.md), [Arcane Mage](../classes/mage-arcane.md)); exclusive with `Rumsey Rum`. |

*(Note: `Full Moonshine` has **`0 / 180`** live sightings — do NOT recommend!)*

---

## 3. Stat `Well Fed` Foods (`135 / 180` Live Logs) & `Dragonbreath Chili` (`51 / 180`)

Classic+ Forever completely overhauled cooking and fish foods. Every tier-6 food (`lvl 45`, plus reworked `lvl 35` fish/teas/smoothies) grants a **15-minute `Well Fed` stat buff that PERSISTS THROUGH DEATH** — **AND simultaneously applies a separate `Well Fed XP Boost [sp=1243969]` aura** (`168+` rows across 180 logs).

> [!CAUTION]
> **WCL Raid-Audit Rule for `Well Fed`:**
> NEVER check only for the string `"Well Fed"` or mistake **`Well Fed XP Boost [sp=1243969]`** for stat food! Every player who eats *any* Forever food gets `sp=1243969` **plus** one of the exact stat `Well Fed` IDs below (`1248406–1249927` or `1319310`). Always verify the exact `sp=` ID in the player's `[BUFFS]` table before flagging missing food!

### Complete Forever Endgame `Well Fed` Lookup Table (`135 / 180` Confirmed Live)

| Stat Granted | Exact WCL `Well Fed` Buff `sp=` | On-Use Cast `sp=` | Best Phase 1 Food Items (`item=`) | Live Sightings (`n=180`) | Best Specs |
| :--- | :---: | :---: | :--- | :---: | :--- |
| **`+28` Spell Damage** | **`1249520`** | `1249516` | **Lobster Stew `[item=13933]`**, **Baked Salmon `[item=13935]`** *(T5 `+22` SP: Nightfin Soup `[item=13931]`, Spotted Yellowtail `[item=6887]`)* | **`69×`** | **All Caster DPS, [Ret](../classes/paladin-retribution.md) & [Prot Paladin](../classes/paladin-protection.md)** |
| **`+20` Agility** | **`1248420`** | `1248399` | **Swiftstrike Steak `[item=250072]`**, **Flank au Poivre `[item=250069]`** *(T5 `+15` Agi: Jungle Stew `[item=12212]`, Tender Wolf Steak `[item=18045]`)* | **`36×`** | **[Feral Cat](../classes/druid-feral.md), [Guardian Bear](../classes/druid-guardian.md), [Hunters](../classes/hunter-marksmanship.md), [Rogues](../classes/rogue-subtlety.md)** |
| **`+20` Strength** | **`1248422`** | `1248401` | **Smoked Desert Dumplings `[item=20452]`**, **Bear Bruscitti `[item=250070]`**, **Steaming Stag Steak `[item=250071]`** | **`27×`** | **[Arms](../classes/warrior-arms.md), [Fury](../classes/warrior-fury.md), [Prot Warrior](../classes/warrior-protection.md)**, Str-Bear Tanks |
| **`+44` Healing Power** | **`1249927`** | `1249925` | **Sage's Tea `[item=249870]`** *(Drink-food! T5 `+33` HP: Sunny Tea `[item=249869]`)* | **`20×`** | **[Holy Priest](../classes/priest-holy.md), [Resto Shaman](../classes/shaman-restoration.md), [Holy Paladin](../classes/paladin-holy.md)** |
| **`+20` Intellect** | **`1248421`** | `1248400` | **Soaring Pamplona `[item=250066]`**, **Bat Hachee `[item=250067]`**, **Prehistoric Pulled Raptor `[item=250075]`** | **`5×`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)**, hybrid/mana-pool **[Holy Paladin](../classes/paladin-holy.md)** |
| **`+20` Stamina** | **`1248406`** | `1248398` | **Savory Turtle Stew `[item=250068]`**, **Clam Linguine `[item=250081]`** *(Vanilla `+25` Sta alt: Dirge's Kickin' Chimaerok Chops `[item=21023]`, buff `sp=25661`)* | **`4×`** | **Progression Tanks** ([Prot Paladin](../classes/paladin-protection.md), [Guardian Bear](../classes/druid-guardian.md), [Prot Warrior](../classes/warrior-protection.md)) |
| **`+20` Spirit** | **`1249926`** | `1249919` | **Wicked Smoothie `[item=249876]`** *(Drink-food! T5 `+15` Spi: Spicy Smoothie `[item=249875]`)* | **`4×`** | **[Resto Druid](../classes/druid-restoration.md)**, Spirit-stacking [Holy/Disc Priests](../classes/priest-discipline.md) |
| **`+1%` All Crit** *(Melee/Ranged/Spell)* | **`1249523`** | `1249522` | **Grilled Squid `[item=13928]`**, **Hot Smoked Bass `[item=13929]`** *(Reworked from Vanilla `+10` Agi!)* | **`3×`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)**, hybrid crit scalers |
| **`+40` Melee & Ranged AP** | **`1249519`** | `1249515` | **Mightfish Steak `[item=13934]`**, **Poached Sunscale Salmon `[item=13932]`** *(T5 `+30` AP: Cooked Glossy Mightfish `[item=13927]`)* | `0×` | Budget Physical DPS (strictly beaten by `+20` Str = `40` AP + Kings `44` AP, or `+20` Agi = AP + Crit + Kings!) |
| **`+150` Armor** *(NoMods)* | **`1319310`** | `1319311` | **Plated Armorfish `[item=286152]`** | `0×` | Niche physical-mitigation tanking |
| **XP Boost Only *(NOT STAT FOOD!)*** | **`1243969`** | *(auto-applied)* | Applied alongside any Forever meal — **grants `0` combat stats!** | `168+` | **Audit Trap:** If `sp=1243969` appears *without* one of the stat IDs above, the player ate non-stat food or lost a non-persisting buff! |

### Mandatory Stackable Proc Food: `Dragonbreath Chili [item=12217]` (`51 / 180` Live Logs!)

- **Spell IDs:** Buff aura **`[sp=15852]`** (`10 min` duration, lost on death) → Proc damage **`[sp=15851]`** (`Dragonbreath Chili`).
- **Exact Forever Mechanics (`consumables_dragonbreath_chili.go` & `spells_auto_gen.go`):**
  - **Stacks cleanly with ALL `Well Fed` stat foods** (not a `Well Fed` aura!).
  - **`5%` proc chance on melee hits**, **`10.0s` ICD (`ICDMs: 10000`)**.
  - Fires a **10-yard frontal Fire cone** hitting **every target in front of the player** for **`65` base Fire damage (`61–69`)**, scaling with Spell Power, Fire damage multipliers, and `Curse of the Elements [sp=1311680]` (`+10%`), and able to crit!
- **Live Impact (`51 / 180` live logs!):** Mandatory for **every melee DPS, melee hybrid, and melee tank** (`Arms`, `Fury`, `Prot Warrior`, `Rogues`, `Feral Cat`, `Guardian Bear`, `Retribution`, `Protection Paladin`, `Enhancement Shaman`, and melee-weaving `Survival Hunters`). On multi-target cleave encounters like *Council of Thorns*, `Dragonbreath Chili` reaches **`9%–19%` of total damage** on top Retribution and Enhancement parses!

---

## 4. Combat Potions, Off-GCD Runes, Explosives & Engineering Utility (180-Log Verified)

### A. Combat Potions — Shared Category `4` (`120s` / `2 min` Cooldown)

> [!TIP]
> **5-Minute Slaying Pre-Pot Tech (`Potion of Demon Slaying`, `Beast Slaying`, `Elemental Purging`):**
> On Classic+ Forever, all three creature-slaying potions share **Category `4` (`2 min` CD)** — NOT an elixir slot — and last **`5 minutes` (`300s`)**! On Demon, Beast, or Elemental bosses (e.g., *Bandalar*, *The Wild King*, *Chillhowl*, *Umbrinoth*, *Torment of the Sayaad*, *Well of Sorrow*), **pre-pot `1:30–1:55` before the pull** (or immediately at pull on `>2:15` kills) to get **`+180` AP** or **`+105` SP** for the entire fight AND still unlock a **`Major Frenzy` / `Major Spellblasting` / `Mighty Rage` / `Major Mana`** potion `2:00` later while the 5-minute buff is still active!

| Potion | Item ID | Spell `sp=` | Exact Forever Effect | Duration | Live Sightings (`n=180`) | Best Use Cases |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **Major Mana Potion** | `13444` | **`17531`** | Restores **`1,350–2,250` Mana** *(avg `1,800`; `+20%` w/ `Alchemist's Stone [item=13503 / sp=17619]`)* | Instant | **`69 / 180`** | **Universal Mana Sustain BiS** for Healers, Arcane Mages, Balance Druids, Hunters, and `>2:30` Hybrid fights. |
| **Major Spellblasting Potion** | `250937` | **`1251932`** | **`+47` Spell Damage** *(Custom Forever)* | `30s` | **`40 / 180`** | **BiS offensive potion for all Casters, Ret, Enh & Prot Pal** on `<2:30` kills or mana-solved fights. Pop at `0:02–0:05` for a guaranteed 2nd pot at `2:05`! |
| **Mighty Rage Potion** | `13442` | **`17528`** | **`+45–75` Rage** + **`+60` Strength** (`120` AP + Kings) | `20s` | **`28 / 180`** | **BiS offensive potion for Warriors (`Arms`/`Fury`/`Prot`) & Feral Druids (`Cat`/`Bear`)!** Feral Cats pop it for `+60` Str (`+120+` AP with Kings/HotW, dynamically buffing `Rake`/`Rip` ticks!). |
| **Major Frenzy Potion** | `250943` | **`1251940`** | **`+80` Melee & Ranged AP** *(Custom Forever)* | `30s` | **`20 / 180`** | **BiS offensive potion for Rogues, Hunters & Non-Rage Melee** (aligned with `Blade Flurry`, `Rapid Fire`, `Bestial Wrath`, `Blackhand's Breadth`). |
| **Potion of Demon Slaying** | `9224` | **`11406`** | **`+180` Melee & Ranged AP vs Demons** *(tuned from Vanilla `265`; also called `Elixir of Demonslaying`)* | **`5 min`** | **`6 / 180`** | **Massive BiS on Demon bosses** (*Umbrinoth*, *Torment of the Sayaad*, *Felhounds*). |
| **Potion of Beast Slaying** | `250955` | **`1252559`** | **`+180` Melee & Ranged AP vs Beasts** *(Custom Forever)* | **`5 min`** | **`3 / 180`** | **Massive BiS on Beast bosses** (*The Wild King*, *Chillhowl*, *Old Gloomlurker*). |
| **Potion of Elemental Purging** | `250954` | **`1252558`** | **`+105` Spell Damage vs Elementals** *(Custom Forever)* | **`5 min`** | **`3 / 180`** | **Massive BiS on Elemental bosses** (*Bandalar*, *Well of Sorrow*, *Elemental trash*) — beats `Major Spellblasting` (`+47` for `30s`) by **>10× total SP-seconds**! |
| **Greater Stoneshield Potion** | `13455` | **`17540`** | **`+2,000` Armor** *(NoMods — unaffected by Bear % armor)* | `2 min` | **`3 / 180`** | **Tank Mitigation BiS** on heavy physical bosses (*The Wild King*, *Del'lynar*, *Council*, *Onyxia*); pre-pot before pull! |
| **Dragonfire Potion** | `250953` | **`1252554`** | `12 yd` frontal cone: **`280` Fire + `140` DoT** (`35` / `2s` for `8s`) | `8s` | **`2 / 180`** | Verified live AoE burst potion (shares Cat `4`). |
| **Caustic Smog Potion** | `250951` | **`1252543`** | Ground cloud (`20 yd`, `12s`, cast `[sp=1252525]`): **`31–35` Nature/sec** (`~396` AoE/mob, Always Hits) | `12s` | **`1 / 180`** | Verified live AoE trash/multi-mob potion (shares Cat `4`). |
| **Major Mender's Potion** | `250949` | **`1251948`** | **`+88` Healing Power** *(Custom Forever)* | `30s` | `0 / 180` | Burst throughput potion for Healers on short speed kills where mana is solved (otherwise use `Major Mana Potion`). |
| **Restored Mana / Healing Potion** | `282013` / `282011` | `1312702` / `1312698` | Restores **`20%` Max Mana** / **`30%` Max Health** *(Custom Forever)* | Instant | `0 / 180` | Scales linearly with giant mana/HP pools (`>9,000` max mana beats `Major Mana Potion`'s `1,800` avg). |
| **Greater Protection Potions** | `13456–13461` | `17543–17549` | Absorbs `1,950–3,250` school damage (`Fire/Frost/Nature/Shadow/Arcane/Holy`) | `60m` | *(Pre-pot)* | **Always pre-pot `>2 min` before pull** so Cat `4` resets before combat starts (mandatory Fire Prot prep on [Onyxia's Lair](../bosses/onyxia.md)!). |

### B. Off-GCD Conjured & Runes — Shared Category `1153` (`120s` / `2 min` Cooldown)

Completely **independent** of Potions (Cat `4`) and Explosives (Cat `24`). Pop on cooldown alongside `Major Spellblasting` / `Major Mana`!

| Item | Item ID | Spell `sp=` | Exact Forever Effect | Own CD / Cat CD | Live Sightings (`n=180`) | Notes |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **Dark Rune** | `20520` | **`27869`** | **`+900–1,500` Mana** *(costs `600–1,000` Shadow dmg)* | — / `2m` (`1153`) | **`42 / 180`** | BoE equivalent of Demonic Rune. **Mandatory** for all mana DPS & Healers (use early at `<75%` mana!). |
| **Demonic Rune** | `12662` | **`16666`** | **`+900–1,500` Mana** *(costs `600–1,000` Shadow dmg)* | — / `2m` (`1153`) | **`25 / 180`** | BoP farmable equivalent of Dark Rune; usable inside Feral Cat/Bear Form. |
| **Mana Ruby** | `8008` | **`10058`** | **`+1,000–1,200` Mana** *(zero self-damage, Mage-only)* | — / `2m` (`1153`) | **`17` casts** | Mage-only (`Replenish Mana`); shares Cat `1153` with Runes & Healthstones! |
| **Thistle Tea** | `7676` | **`9512`** | **`+100` Energy** *(instant, off-GCD)* | `5m` / `2m` (`1153`) | *(Rogue/Cat BiS)* | **Mandatory for Rogues AND Feral Cat Druids** (usable in Cat Form!). Wait for `<=10–15` Energy so zero Energy caps! |
| **Major Healthstone** | `9421` / `19012` / `19013` | `11732` / `23476` / `23477` | Restores `1,200` / `1,320` / `1,440` Health | — / `2m` (`1153`) | *(Emergency)* | Tank/DPS emergency heal; beware sharing `2m` CD with `Dark/Demonic Rune` and `Thistle Tea`! |
| **Night Dragon's Breath** | `11952` | `15701` | Restores `394–456` Health **and** `394–456` Mana | — / `2m` (`1153`) | `0 / 180` | Safe-HP substitute when `Dark Rune` self-damage would risk death. |

### C. Live Boss-Safe Explosives (`Cat 24`, `60s` CD) & Engineering Utility

> [!CAUTION]
> **CRITICAL FOREVER BOSS TRAP (`EV-0088`) — STUN EXPLOSIVES DEAL `0` DAMAGE TO RAID BOSSES!**
> In Classic+ Forever, **any explosive carrying a Stun mechanic deals ZERO damage to stun-immune targets (all level `63` raid bosses)**! Stun bombs have **`0 / 180`** live boss sightings — save stun bombs strictly for stun-vulnerable trash packs and stunnable adds.
> - **Cast-Time Swing Reset (`SpellFlagDropsQueuedSwing`):** Every `1.0s`-cast dynamite drops queued melee swings (`Heroic Strike`/`Maul`) and pauses your swing timer. Throw **immediately after a white melee swing lands** (or while moving out of melee range!).

| Explosive / Engineering Utility | Item ID | Spell `sp=` | Prof Req | Cast / Range / Radius | Exact Forever Effect | Live Sightings (`n=180`) | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: | :--- |
| **Goblin Sapper Charge** | `10646` | **`13241`** | Eng `205` | **Instant (Off-GCD)** / `10 yd` PBAoE | **`450–750` Fire** *(avg `600`)* + `375–625` self Fire dmg | **`74 / 180` (`41.1%`)** | **#1 Boss & Trash Explosive!** `5m` own CD + `1m` Cat `24` CD. Use **before** Dynamite so Cat `24` doesn't delay Sapper. Usable in Feral Form! |
| **Dense Dynamite** | `18641` | **`23063`** | Eng `250` | `1.0s` / `30 yd` / `5 yd` | **`340–460` Fire** *(avg `400`)* | **`31 / 180`** | Standard Engineer boss-filler between `5m` Sapper windows (`1m` Cat `24` CD). |
| **Oil of Immolation** | `8956` | **`11350`** | **NONE!** | Instant / `5 yd` aura (`15s`) | Pulses **`50` Fire dmg every `3s`** (`Fire Shield`, `250` AoE/target) | **`16 / 180`** | **Independent of Cat `24`!** High-value melee/cleave/threat consumable on Prot Paladins, Feral/Balance Druids, Survival Hunters & Demo Warlocks. |
| **Gnomish Battle Chicken** | `10725` | **`23060`** | Eng `230` *(Trinket)* | On-use (`30m` CD) | Summons Battle Chicken → **`Battle Squawk [sp=23060]`** grants **`+5%` party melee attack speed (`4m`)** | **`12 / 180`** | **Massive Physical-Group Speedrun Multiplier!** Coordinate melee-group chicken activations on high-DPS bosses and speedrun pulls! |
| **SAF-T Clever Dynamite** | `260814` | **`1269282`** | **NONE!** | `1.0s` / `30 yd` / `5 yd` | **`340–460` Fire** *(avg `400`)* | **`11 / 180`** | **Custom Forever Non-Engineer BiS!** Identical boss-safe damage to `Dense Dynamite` with **zero Engineering requirement** — EVERY non-engineer should carry stacks! |
| **Scroll of Greater Cryoblast** | `277499` | **`1302309`** | **Mage Only** *(No Eng!)* | **`0.5s`** / `30 yd` / `5 yd` | **`~432–584` Frost** *(avg `508` at lvl `55+`)* | *(Mage P1)* | Custom Forever Mage explosive: half the cast time (`0.5s`) and `+27%` higher base damage than `Dense Dynamite`, scales with Frost modifiers! |
| **EZ-Thro Grenade** | `260803` | **`1269270`** | **NONE!** | `1.0s` / `45 yd` / `3 yd` | Fire AoE *(non-stun, boss-safe)* | `2` casts | Budget non-stun grenade (beaten by `SAF-T Clever Dynamite`). |

*(Zero-Sighting Explosives Removed from Active Recommendations: `Holy Hand Grenade of Alterac` [`0/180`], `Thorium Grenade` [`0/180`], and `Stratholme Holy Water` [`0/180`] — see [Section 7](#7-verified-absent-zero-sighting-in-180-live-logs).)*

---

## 5. Weapon Oils, Stones & Temporary Imbues — Live Phase 1 Ground Truth

### A. Live Phase 1 Verified Weapon Oils & Stones (`n=180` Live Endgame Logs)

Every active Phase 1 weapon oil/stone below **stacks with `Windfury Totem [sp=10614]`** (as well as Rogue Poisons and Shaman Weapon Imbues):

| Weapon Oil / Stone | Item ID | Cast / Proc `sp=` | Temp `ench=` | Weapon Fit | Exact Forever Stats & Mechanics | Live Sightings (`n=180`) | Verified Phase 1 Usage |
| :--- | :---: | :---: | :---: | :--- | :--- | :---: | :--- |
| **Wizard Oil** | `20750` | `25121` | **`2627`** | Any Weapon (`30m`) | **`+24` Spell Damage & `+24` Healing Power** | **`60 / 180`** | **100% of live Phase 1 Casters!** (`Balance`, `Arcane`/`Fire`/`Frost Mage`, `Shadow Priest`, `Aff`/`Demo`/`Destro Warlock`, `Elem Shaman`). |
| **Elemental Sharpening Stone** | `18262` | `22756` / **`22755`** | **`2506`** | **ALL Melee Weapons!** *(Axes, Swords, Daggers, Polearms, **Maces, Staves, Fists**)* | **`+2%` Melee Crit** per stone. **Dual-Hand Rule (`EV-0310`):** Dual-wielding two stones grants **`+4%` Melee Crit** across both MH & OH attacks! | **`38 / 180`** | **Dominant Melee DPS Stone:** [Sub/Combat/Assa Rogue](../classes/rogue-subtlety.md), [Fury](../classes/warrior-fury.md), [Arms](../classes/warrior-arms.md), [Prot Warrior](../classes/warrior-protection.md), and physical-leaning [Ret](../classes/paladin-retribution.md) / [Enhancement](../classes/shaman-enhancement.md). |
| **Lesser Mana Oil** | `20747` | `25120` | **`2625`** | Any Weapon (`30m`) | **`+10` MP5 & `+20` Healing Power** *(buffed from Vanilla `8` MP5!)* | **`34 / 180`** | **Dominant Healer & Hunter Stat-Stick Oil!** Seen on `6/6` [MM Hunters](../classes/hunter-marksmanship.md), `5/6` [Resto Druids](../classes/druid-restoration.md), `5/6` [Holy Priests](../classes/priest-holy.md), plus [Holy Paladin](../classes/paladin-holy.md), [Disc Priest](../classes/priest-discipline.md) & [Resto Shaman](../classes/shaman-restoration.md). |
| **Shadow Oil** | `3824` | `3594` / proc **`350026`** | **`25`** | Any Melee Weapon (`30m`) | `15%` proc on hit (`10.0s` ICD): casts `Shadow Bolt` (`63–72` base at 60, SP-scaling, can crit) | **`13 / 180`** | Still seen live on [Ret Paladin](../classes/paladin-retribution.md) (`4/6`), [Enh Shaman](../classes/shaman-enhancement.md) (`4/6`), and [Prot Paladin](../classes/paladin-protection.md) (`2/6`). Note: post-nerf damage is modest vs `Elemental Sharpening Stone` (`+2%` Crit) on physical-heavy Ret/Enh setups, while remaining strong for Prot Paladin `Righteous Fury` threat. |
| **Dense Weightstone** | `12643` | `16622` | **`1703`** | Blunt only *(Mace, Staff, Fist)* | **`+8` Flat Weapon Damage** *(scales Feral Cat/Bear `1.0s` paw DPS directly!)* | **`12 / 180`** | **BiS for [Feral Cat](../classes/druid-feral.md) & [Guardian Bear](../classes/druid-guardian.md) maces/staves** and Mace Warriors. |
| **Dense Sharpening Stone** | `12404` | `16138` | **`1643`** | Sharp only *(Axe, Sword, Dagger, Polearm)* | **`+8` Flat Weapon Damage** | **`10 / 180`** | **BiS on Feral Polearms** and flat-damage melee setups (`Arms`, `Prot Warrior`, slow-MH `Combat Rogue`, melee-weaving `Survival Hunter`). |
| **Frost Oil** | `3829` | `3595` / proc `350025` | **`26`** | Any Melee Weapon (`30m`) | `10%` proc on hit: casts `Frostbolt` (`39–43` base + `-40%` slow) | **`3 / 180`** | Niche [Prot](../classes/paladin-protection.md) / [Ret Paladin](../classes/paladin-retribution.md) fast-weapon proc (`Flurry Axe`, `Sageblade`, `Manual Crowd Pummeler`). |

> [!CAUTION]
> **PHASE 1 ZERO-SIGHTING IMBUE ALERTS (`0 / 180` LIVE LOGS):**
> 1. **`Brilliant Wizard Oil [item=20749]` (`0/180`) & `Brilliant Mana Oil [item=20748]` (`0/180`)** are **NOT available in live Phase 1 Forever** (Zul'Gurub Phase 2+ lock). Always use **`Wizard Oil [item=20750]`** (`60/180`) and **`Lesser Mana Oil [item=20747]`** (`34/180`)!
> 2. **`Scroll of Imbue Greater Flame` (`0/180`)** has **ZERO live sightings in 180 endgame logs** and is NOT used in live Phase 1 — **do NOT recommend it!**
> 3. **Log-Forensics Trap (`Flame Lash [sp=27655]`):** `Flame Lash [sp=27655]` (seen in `46` live logs) is the **`Heart of Wyrmthalak [item=22321]`** trinket proc — **NOT** `Scroll of Imbue Greater Flame`!

### B. Class Weapon Imbues (Slot B) & Warlock Stone Live-Log Caveat

| Class | Imbue | Item / Cast ID | Temp `ench=` | Live-Log Status & Stacking Rules |
| :--- | :--- | :---: | :---: | :--- |
| **Rogue** | **Instant Poison VI** / **Deadly Poison V** | `[item=8928 / sp=11340]` / `[item=20844 / sp=25351]` | `625` / `2630` | **Verified Live:** Stacks alongside **`Elemental Sharpening Stone [item=18262]`** on BOTH MH & OH AND **`Windfury Totem [sp=10614]`**! |
| **Shaman** | **Windfury / Flametongue / Frostbrand / Rockbiter** | `sp=16362` / `16342` / `16356` / `16316` | *(Class Slot)* | **Verified Live:** Stacks alongside **`Elemental Sharpening Stone [item=18262]`**, **`Shadow Oil [item=3824]`**, or **`Wizard Oil [item=20750]`** on the same 2H/1H weapon! |
| **Warlock** | **Major Spellstone** / **Major Firestone** | `[item=13603 / sp=1237159]` / `[item=13701 / sp=17949]` | `8061` / `1825` | **UNVERIFIED IN LIVE WCL GEAR LOGS (`0 / 180` in `tempEnchName`):** Although `wowsims/forever` models dual-stacking a Warlock Stone (`+21` Shadow SP + `2%` Haste / `+21` Fire SP + `2%` Crit) in a second imbue slot alongside `Wizard Oil`, **`11/12` top Warlocks in live WCL gear logs show ONLY `Wizard Oil [item=20750]`**. Do **NOT** treat Spellstone/Firestone dual-stacking as live-log-proven or flag Warlocks as missing it! |

---

## 6. Slot-by-Slot Permanent Enchants Encyclopedia (102 Batch O4 Live Logs)

Classic+ Forever adds **new Enchanting recipes** (notably **Necklace**, **Off-Hand Frill**, **2H `+65` SP**, **Bracer `+16` SP / `+9` Agi / `+9` Def**, **Gloves `+20` Holy/Arcane/Nature SP** & **`+15` Strength** live in Phase 1, **Weapon `Insight` / `Revelation` / `Recovery`**, **Boots `+8%` Speed**, **SAF-T `+2%` Ranged Crit Scope**), **reworked Vanilla enchants** (`Arcanum of Rapidity` and `Gloves - Minor Haste` now give **`+1%` ALL Haste**, `Gloves Greater Agi/Str` buffed to **`+10`**, `Cloak Agility` buffed to **`+5`**, `Minor Speed` nerfed to **`+4%`**!), and **Leatherworking Armor Kits** (`Mystic Rugged`, `Mystic Thick`, `Wild Leather`, `Forceful Rugged`) usable across **Chest, Hands, Legs, and Feet**.

### A. Cross-Slot Armor Kits (`Chest / Legs / Feet / Hands`) — Live Counts (`n=102` O4)

| Armor Kit | `ench=` | Item / Spell ID | Exact Forever Stats | Live Sightings (`n=102` O4) | Slot Distribution & Best Use |
| :--- | :---: | :---: | :--- | :---: | :--- |
| **Mystic Rugged Armor Kit** *(Custom LW)* | **`8492`** | `[item=252487 / sp=1254770]` | **`+6` Spell Power, `+6` Healing, `+40` Bonus Armor** | **`81×`** *(77 EN + 4 loc.)* | Chest (`22`), Hands (`22`), Feet (`20`), Legs (`17`). **Phase 1 Caster & Healer Throughput BiS** across Chest/Hands/Feet (and budget Legs before Focus/Rapidity)! |
| **Wild Leather Armor Kit** *(Custom LW)* | **`8719`** | `[item=279258 / sp=1306907]` | **`+4` Defense Rating & `+10` Stamina** | **`32×`** | Chest (`10`), Legs (`10`), Feet (`6`), Hands (`6`). **Phase 1 Tank Mitigation BiS** across all 4 armor-kit slots! |
| **Mystic Thick Armor Kit** *(Custom LW)* | **`8489`** | `[item=252462]` | **`+5` Spell Power, `+5` Healing, `+32` Bonus Armor** | **`18×`** *(21× w/ loc.)* | Budget caster/healer armor kit (`-1` SP vs `Mystic Rugged`). |
| **Forceful Rugged Armor Kit** *(Custom LW)* | **`8491`** | `[item=252488 / sp=1254772]` | **`+10` Melee/Ranged AP & `+40` Bonus Armor** | **`7×`** | Legs (`4`), Chest (`2`), Hands (`1`). Physical DPS armor kit option (`Rugged Armor Kit [ench=8490]` `+5` Sta / `+40` Armor = `3×`). |

### B. Phase 1 Available Permanent Enchants by Slot (Verified Against `n=102` O4 Live Logs)

| Slot | Enchant Name | `ench=` | Cast `sp=` / `item=` | Exact Forever Stats / Effect | Live Sightings (`n=102` O4) | Best Specs & Critical Forever Notes |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| **Head / Legs** | **Arcanum of Focus** | **`2544`** | `[item=18330 / sp=22843]` | **`+8` Spell Damage & `+8` Healing Power** | **`46×`** (`29` Head / `17` Legs) | **Live Caster & Healer Standard** ([Mages](../classes/mage-fire.md), [Warlocks](../classes/warlock-affliction.md), [Shadow/Holy Priests](../classes/priest-shadow.md), [Balance](../classes/druid-balance.md)). |
| **Head / Legs** | **Arcanum of Rapidity** *(Reworked!)* | **`2543`** | `[item=18329 / sp=22841]` | **`+1%` Melee, Ranged & Spell Haste!** | **`35×`** (`18` Head / `17` Legs) | **Reworked to ALL Haste (cast speed too!)** — BiS for [Warriors](../classes/warrior-arms.md), [Ret](../classes/paladin-retribution.md), [Enhancement](../classes/shaman-enhancement.md), [Elemental](../classes/shaman-elemental.md), and Haste-scaling casters. |
| **Head / Legs** | **Lesser Arcanum of Voracity (Agi / Str / Spi)** | `1508` / `1506` / `1510` | `sp=11647` / `11645` / `11649` | **`+8` Agi** / **`+8` Str** / **`+8` Spi** | **`28×`** / **`8×`** / **`5×`** | `+8` Agi (`1508`: `15` Head / `13` Legs) is BiS for [Feral Cat](../classes/druid-feral.md), [Hunters](../classes/hunter-marksmanship.md), [Rogues](../classes/rogue-subtlety.md); `+8` Str (`1506`) for Str melee; `+8` Spi (`1510`) for [Resto Druid](../classes/druid-restoration.md). |
| **Head / Legs** | **Lesser Arcanum of Constitution** | `1503` | `[item=11642]` | **`+100` Health** | **`5×`** (`4` Head / `1` Legs) | Tank EH option (alongside `Wild Leather Armor Kit` `+10` Sta / `+4` Def on Legs, or `Arcanum of Protection [ench=2545]` `+1%` Dodge). |
| **Neck** | **Enchant Necklace - Spell Power** *(Custom)* | **`8218`** | `sp=1249057` | **`+6` Spell Damage & `+6` Healing Power** | **`37×`** | **Custom Forever Neck Enchant!** BiS for ALL Caster DPS, [Ret](../classes/paladin-retribution.md) & [Prot Paladin](../classes/paladin-protection.md). |
| **Neck** | **Enchant Necklace - Agility** *(Custom)* | **`904`** | `sp=13365` | **`+5` Agility** | **`22×`** (`20` Neck / `2` Feet) | BiS for [Rogues](../classes/rogue-subtlety.md), [Hunters](../classes/hunter-marksmanship.md), [Feral Cat](../classes/druid-feral.md), [Guardian Bear](../classes/druid-guardian.md). |
| **Neck** | **Enchant Necklace - Strength** *(Custom)* | **`856`** | `sp=13372` | **`+5` Strength** | **`20×`** | BiS for [Arms](../classes/warrior-arms.md), [Fury](../classes/warrior-fury.md), [Prot Warrior](../classes/warrior-protection.md), [Enhancement](../classes/shaman-enhancement.md). |
| **Neck** | **Enchant Necklace - Healing Power** *(Custom)* | **`8219`** | `sp=1249058` | **`+11` Healing Power, `+4` Spell Damage** | **`8×`** | BiS for ALL Healers ([Priest](../classes/priest-holy.md), [Resto Druid](../classes/druid-restoration.md), [Resto Shaman](../classes/shaman-restoration.md), [Holy Paladin](../classes/paladin-holy.md)). |
| **Neck** | **Enchant Necklace - Deflection** *(Custom)* | **`925`** | `sp=13930` | **`+5` Defense Rating** | **`2×`** | Defensive mitigation swap for progression Tanks. |
| **Shoulder** | **Nature / Chromatic / Fire / Shadow Mantle of the Dawn** | `2486` / `2488` / `2483` / `2487` | `sp=18172` / `18182` / `18169` / `[item=18173]` | **`+5` Nature Res** / **`+5` All Res** / **`+5` Fire Res** / **`+5` Shadow Res** | **`15×`** / **`7×`** / **`5×`** / **`5×`** | **Only Phase 1 Shoulder Enchants!** *(ZG `Zandalar Signets` & Naxx `Scourge` are Phase 2+!)* Prefer `+5` Nature Res (`2486`) for Hyjal/Barrow or `+5` Fire/All Res for [Onyxia's Lair](../bosses/onyxia.md). |
| **Back** | **Enchant Cloak - Agility** *(Buffed)* | **`7667`** | `sp=1219587` | **`+5` Agility** *(buffed from Vanilla `+3`!)* | **`51×`** | **Universal Physical & Hybrid DPS BiS** (never settle for old `+3` Agi). |
| **Back** | **Enchant Cloak - Greater Resistance** | **`1888`** | `sp=19992` | **`+5` All Resistances** | **`15×`** | **Phase 1 Caster & Healer BiS** *(AQ40 `Subtlety` `-2%` threat is Phase 2+!)*. |
| **Back** | **Enchant Cloak - Greater Fire Resistance** | **`2463`** | *(Cloak FR)* | **`+12` Fire Resistance** | **`3×`** | Live Fire-soak & [Onyxia's Lair](../bosses/onyxia.md) tank/progression cloak enchant! |
| **Back** | **Enchant Cloak - Superior Defense** | **`1889`** | `sp=20015` | **`+70` Bonus Armor** *(scales Bear armor!)* | **`1×`** | Physical mitigation Tank BiS ([Guardian Bear](../classes/druid-guardian.md), [Prot Warrior](../classes/warrior-protection.md), [Prot Paladin](../classes/paladin-protection.md)). |
| **Chest** | **Enchant Chest - Greater Stats / Stats** | **`1891`** / `928` | `sp=19988` | **`+4` All Stats** / **`+3` All Stats** | **`28×`** / **`17×`** | **BiS for Physical DPS, Hybrids & Resto Druids** (also see `Mystic Rugged [ench=8492]` `21` Chest & `Wild Leather [ench=8719]` `10` Chest above!). |
| **Chest** | **Enchant Chest - Major Intellect / Stamina** *(Buffed)* | **`1893`** / `1892` | `sp=19991` / `sp=20026` | **`+10` Intellect** / **`+10` Stamina** *(reworked from `+100` Mana/HP!)* | **`5×`** / **`1×`** | `+10` Int for [Arcane Mage](../classes/mage-arcane.md) & [Holy Paladin](../classes/paladin-holy.md); `+10` Sta strictly beaten by `Wild Leather Armor Kit` (`+10` Sta **+ `+4` Def**)! |
| **Wrist** | **Enchant Bracer - Greater Spellpower** *(Custom)* | **`7665`** | `sp=1220624` | **`+16` Spell Damage & `+16` Healing Power** | **`40×`** | **Custom Forever BiS for ALL Casters, [Ret](../classes/paladin-retribution.md), [Prot Paladin](../classes/paladin-protection.md) & [Enhancement](../classes/shaman-enhancement.md)!** |
| **Wrist** | **Enchant Bracer - Superior Agility** *(Custom)* | **`7656`** | `sp=1248599` | **`+9` Agility** | **`19×`** | **Custom Forever BiS** for [Rogues](../classes/rogue-subtlety.md), [Hunters](../classes/hunter-marksmanship.md), [Feral Cat](../classes/druid-feral.md), [Guardian Bear](../classes/druid-guardian.md). |
| **Wrist** | **Enchant Bracer - Superior Strength** | **`1885`** | `sp=19984` | **`+9` Strength** | **`14×`** | BiS for [Warriors](../classes/warrior-arms.md), Str-Bears, physical [Enhancement](../classes/shaman-enhancement.md). |
| **Wrist** | **Enchant Bracer - Healing Power** | **`2566`** | `sp=23796` | **`+24` Healing Power, `+8` Spell Damage** | **`5×`** | BiS for ALL Healers. |
| **Wrist** | **Enchant Bracer - Superior Stamina / Deflection** | `1886` / **`8214`** | `sp=1248665` | **`+9` Stamina** / **`+9` Defense Rating** *(Custom)* | **`4×`** / **`2×`** | Tank EH (`+9` Sta: `2` Wrist / `2` Shield) and Defense-cap BiS (`+9` Def `8214`). |
| **Hands** | **Enchant Gloves - Greater Agility** *(Buffed)* | **`8206`** | `sp=20012` | **`+10` Agility** *(buffed from Vanilla `+7`!)* | **`20×`** | **Phase 1 BiS** for [Rogues](../classes/rogue-subtlety.md), [Hunters](../classes/hunter-marksmanship.md), [Feral Cat](../classes/druid-feral.md), [Guardian Bear](../classes/druid-guardian.md) *(AQ40 `+15` Agi is Phase 2+!)*. |
| **Hands** | **Enchant Gloves - Greater / Superior Strength** | **`8207`** / **`2563`** | `sp=20013` / **`sp=23793`** | **`+10` Strength** / **`+15` Strength** *(Live P1!)* | **`13×`** / **`1×`** | **`+15` Strength (`2563`) is CONFIRMED LIVE in Phase 1** for [Warriors](../classes/warrior-fury.md), [Enhancement](../classes/shaman-enhancement.md), and Str-Ret (`+10` Str `8207` is common budget alt). |
| **Hands** | **Enchant Gloves - Minor Haste** *(Reworked!)* | **`931`** | `sp=13948` | **`+1%` Melee, Ranged & Spell Haste!** | **`12×`** | **Reworked to ALL Haste!** Top P1 pick for [Balance](../classes/druid-balance.md), [Arcane](../classes/mage-arcane.md), [Resto Druid](../classes/druid-restoration.md), [Ret](../classes/paladin-retribution.md), [Enhancement](../classes/shaman-enhancement.md), and Haste casters! |
| **Hands** | **Holy / Arcane / Natural Power** *(Custom P1!)* | **`7646`** / **`7647`** / **`8213`** | `sp=1213622` / `1213626` / `1248645` | **`+20` Holy** / **`+20` Arcane** / **`+20` Nature SP** | **`5×`** / **`3×`** / *(DB P1)* | **LIVE IN PHASE 1** *(sold by Beneris!)* — **Massive P1 BiS** for [Prot](../classes/paladin-protection.md)/[Ret Paladin](../classes/paladin-retribution.md) (`+20` Holy `5×`), [Arcane Mage](../classes/mage-arcane.md)/[Balance](../classes/druid-balance.md) (`+20` Arcane `3×`), and Nature specs (`+20` Nature). *(Also see `Mystic Rugged [ench=8492]` `21` Hands & `Wild Leather [ench=8719]` `6` Hands above!)* |
| **Feet** | **Enchant Boots - Speed** *(Custom Forever!)* | **`8737`** | **`sp=1328947`** | **`+8%` Movement Speed** *(sold by Beneris!)* | **`38×`** | **CRITICAL FOREVER TRAP:** Old `Minor Speed [ench=911 / sp=13889]` (seen `2×`) was **NERFED to `+4%`**! Always enchant **`Speed [ench=8737]`** (`+8%`) for full raid movement speed! |
| **Feet** | **Enchant Boots - Greater Agility** | **`1887`** | `sp=13823` | **`+7` Agility** | **`18×`** | Static-boss DPS pick for Agi classes or speed-talented specs ([Feral Cat](../classes/druid-feral.md), [Ret](../classes/paladin-retribution.md) with `Pursuit of Justice`, [Hunters](../classes/hunter-marksmanship.md)). *(Also see `Mystic Rugged [ench=8492]` `19` Feet & `Wild Leather [ench=8719]` `6` Feet!)* |
| **Weapon (1H/2H)** | **Enchant Weapon - Crusader** | **`1900`** | `sp=20007` | `1.0` PPM (`EV-0135`): **`+100` Str** (`15s`) + `75–125` heal | **`45×`** (`35` MH/2H / `10` OH) | **Universal Melee 1H/2H BiS** for Warriors, Rogues (MH/OH), Ret, Prot Pal, and Enh alternative. |
| **2H Weapon** | **Enchant 2H Weapon - Spellblasting** *(Custom)* | **`7662`** | **`sp=1219580`** | **`+65` Spell Damage & `+65` Healing Power** | **`24×`** | **Custom Forever 2H Caster & Enhancement BiS!** Dominant on staves & 2H `Rotcleaver` ([Balance](../classes/druid-balance.md), [Fire Mage](../classes/mage-fire.md), [Shadow Priest](../classes/priest-shadow.md), [Warlocks](../classes/warlock-affliction.md), [Enhancement](../classes/shaman-enhancement.md)). |
| **Weapon (1H/2H)** | **Enchant Weapon - Insight** *(Custom)* | **`8216`** | `sp=1248757` → **`sp=1299796`** | `35%` on spell/heal (`45s` ICD): **`+100%` Spirit for `10s`** | **`11×`** *(12× w/ loc.)* | **Custom Forever Healer & Arcane Mage Regen BiS** ([Resto Druid](../classes/druid-restoration.md), [Holy Priest](../classes/priest-holy.md), [Arcane Mage](../classes/mage-arcane.md))! |
| **Weapon (1H/2H)** | **Enchant Weapon - Revelation** *(Custom)* | **`8217`** | `sp=1248805` → `sp=1248806` | `~8%` base chance: **Next spell `+100%` Crit** (`1` charge) | **`8×`** | **Custom Forever Caster Proc BiS** for [Arcane Mage](../classes/mage-arcane.md), [Elemental Shaman](../classes/shaman-elemental.md), [Balance Druid](../classes/druid-balance.md). *(Class buff IDs: Mage `1248808`, Priest `1323377`, Lock `1323392`, Druid `1323400`, Hunter `1323410`, Shaman `1323418`, Pal `1323419`.)* |
| **2H Weapon** | **Enchant 2H Weapon - Superior Impact** | **`1896`** | `sp=20030` | **`+9` Flat Weapon Damage** *(scales Feral paw!)* | **`7×`** | **Feral Cat & Guardian Bear 2H BiS** — directly increases Feral paw min/max damage alongside `Dense Weightstone`! |
| **2H Weapon** | **Enchant 2H Weapon - Agility** | **`2646`** | `sp=27836` | **`+25` Agility** *(custom `+25` Str `[ench=8215 / sp=1248668]` also in DB)* | **`6×`** | **BiS for 2H [Hunters](../classes/hunter-marksmanship.md)** (`+25` Agi). |
| **1H Weapon** | **Enchant Weapon - Agility** | **`2564`** | `sp=23794` | **`+15` Agility** | **`3×`** (`1` MH / `2` OH) | Dual-wield Hunter 1H stat sticks (`+15` Agi ×2 = `+30` Agi!) and Rogue OH stat option. |
| **Weapon (1H/2H)** | **Spell Power `+30` / Mighty Healing `+100` / Recovery** | `2504` / `8212` / `8721` | `sp=22747` / `1248636` / `1248760` | `+30` SP (1H) / `+100` Heal + `+34` SP (2H) / **On Dodge/Parry (`10s` ICD) `5%` Max HP heal** | **`1×`** / **`1×`** / **`1×`** | Static 1H SP (`2504`, `2×` w/ loc.), 2H healer throughput (`8212`), and custom Forever defensive Tank heal (`Recovery [ench=8721]`)! |
| **Off-Hand (Frill)** | **Enchant Off-Hand - Wisdom** *(Custom)* | **`7661`** | `sp=1219579` | **`+6` Intellect, `+5` Spirit** | **`10×`** *(12× w/ loc.)* | **Custom Forever Frill Enchant!** Default live pick for [Balance](../classes/druid-balance.md), [Arcane Mage](../classes/mage-arcane.md), [Holy Priest](../classes/priest-holy.md). *(Pure Int `+9` `[ench=7659 / sp=1219577]` & pure Spirit `+12` `[ench=7660 / sp=1219578]` `1×` also live!)* |
| **Shield** | **Thorium Shield Spike** | **`1704`** | `[item=12645 / sp=16624]` | **`20–30` Physical damage every block** *(also logs `sp=1308777`)* | **`8×`** | **Dominant [Prot Warrior](../classes/warrior-protection.md) & [Prot Paladin](../classes/paladin-protection.md) Shield BiS!** *(Custom alternatives: `Excellent Stamina +12 [ench=7663 / sp=1219581]`, `Critical Strike +1% [ench=7664 / sp=1220596]`.)* |
| **Ranged** | **SAF-T Ultra Precision Scope** *(Custom)* | **`8720`** | `[item=279272 / sp=1310308]` | **`+2%` Ranged Crit** | **`5×`** | **Custom Forever Hunter BiS!** *(Note: `Biznicks 247x128 Accurascope` `+3%` Ranged Hit is Phase 2+!)* |

### C. Phase 2+ Locked Enchants (Do NOT Flag as Missing in Phase 1!)

| Slot | Locked Phase 2+ Enchants | Stats | Source / Lock Reason |
| :--- | :--- | :--- | :--- |
| **Head / Legs** | ZG Class Idols (`Presence of Might`, `Death's Embrace`, `Falcon's Call`, `Presence of Sight`, `Hoodoo Hex`, `Prophetic Aura`, `Animist's Caress`, etc.) | Class-specific ZG stats | Zul'Gurub (Phase 2+) |
| **Shoulder** | `Zandalar Signet of Might/Mojo/Serenity`; Naxx `Scourge` Enchants | `+30` AP / `+18` SP / `+33` HP / Scourge stats | Zul'Gurub / Naxxramas (Phase 2+) |
| **Back** | `Enchant Cloak - Subtlety`, `Dodge`, `Greater Nature Res` | `-2%` Threat / `+1%` Dodge / `+15` Res | AQ40 (Phase 2+) |
| **Chest** | `Enchant Chest - Living Stats` | `+4` All Stats, `+15` Nature Res | Future Phase Forever |
| **Hands** | `Shadow Power`, `Frost Power`, `Fire Power`, `Healing Power`, `Threat`, `Superior Agility` (`+15` Agi) | `+20` School SP / `+35` HP / `+2%` Threat / `+15` Agi | AQ40 Drops (Phase 2+) *(only `Holy/Arcane/Natural Power` & `+15` Str are P1!)* |
| **Weapon / Shield** | `Grand Crusader`, `Grand Inquisitor`, `Grand Sorcerer`, `Grand Arcanist`, `Shield - Law of Nature` | Tier-2+ custom proc enchants | Future Phase Forever |
| **Ranged** | `Biznicks 247x128 Accurascope` | `+3%` Ranged Hit | Molten Core / Phase 2+ |

---

## 7. Verified Absent / Zero-Sighting in 180 Live Logs

Never recommend, assume, or audit for any item or buff below in Phase 1 Classic+ Forever — **every single entry has `0 / 180` live endgame log sightings** (except `Scroll of Intellect IV` at `1/180`, overwritten by `Arcane Intellect`):

| Absent / Unverified Item or Mechanic | Live Sightings (`n=180`) | Exact Forever Phase 1 Reality & Alliance Replacement |
| :--- | :---: | :--- |
| **Brilliant Wizard Oil** `[item=20749]` | **`0 / 180`** | **Phase 2+ ZG lock — NOT available in Phase 1.** Use **`Wizard Oil [item=20750]`** (`60/180`). |
| **Brilliant Mana Oil** `[item=20748]` | **`0 / 180`** | **Phase 2+ ZG lock — NOT available in Phase 1.** Use **`Lesser Mana Oil [item=20747]`** (`34/180`). |
| **Scroll of Imbue Greater Flame** | **`0 / 180`** | **Zero live sightings — do NOT recommend!** *(Log trap: `Flame Lash [sp=27655]` seen in 46 logs is the **`Heart of Wyrmthalak [item=22321]`** trinket proc, NOT an imbue scroll!)* |
| **Warlock Major Spellstone / Firestone** | **`0 / 180`** *(WCL `tempEnchName`)* | `11/12` top Warlocks show ONLY **`Wizard Oil [item=20750]`** in live WCL gear logs (`wowsims/forever` models a second imbue slot, but it is **unverified in WCL gear logs** — never flag Warlocks as missing it!). |
| **Holy Hand Grenade of Alterac** | **`0 / 180`** | Zero live sightings. Use `Goblin Sapper Charge` (`74/180`), `Dense Dynamite` (`31/180`), or `SAF-T Clever Dynamite` (`11/180`). |
| **Thorium Grenade** *(on raid bosses)* | **`0 / 180`** | Stun explosives deal **`0` damage to stun-immune raid bosses** in Forever (`EV-0088`). Use non-stun explosives on bosses! |
| **Stratholme Holy Water** | **`0 / 180`** | Zero live sightings in Phase 1 endgame raid logs (even on Undead bosses like *Kathris*, *Sonya*, and *Umbrinoth*). |
| **Full Moonshine** | **`0 / 180`** | Zero live sightings. Use **`Rumsey Rum Black Label [sp=25804]`** (`53/180`) or **`Kreeg's Stout Beatdown [sp=22790]`** (`13/180`). |
| **Elixir of Brute Force** | **`0 / 180`** | Zero live sightings (Stamina overwritten by Fortitude; beaten by `Juju Power` + `Elixir of the Phalanx`). |
| **World Buffs** *(Rallying Cry, Songflower, DMF, DMT, ZG Zanza)* | **`0 / 180`** | **Disabled / unavailable in Forever raids!** Only Blasted Lands consumables (`Ground Scorpok`, `R.O.I.D.S.`, `Cerebral Cortex`, `Lung Juice`, `Gizzard Gum`) are active (`26/180`). |
| **Bloodlust / Heroism** | **`0 / 180`** | **Shamans do NOT have Bloodlust or Heroism in Classic+ Forever Phase 1!** |
| **Scroll of Agility / Strength / Spirit IV** *(and Intellect IV `1/180`)* | **`0 / 180`** | Overwritten by `Arcane Intellect`, `Prayer of Spirit`, `Power Word: Fortitude`, or beaten by `Mongoose` / `Juju Power`. |
| **Flask of Petrification** | **`0 / 180`** | Never used in live raid logs. |

---

## 8. Quick-Reference Alliance Warcraft Logs Audit Checklist

When reviewing any `<Muppets>` Classic+ Forever raid report (`forever.warcraftlogs.com`), run these **8 instant ID-verified checks**:

1. **Flask Verification (Exact `sp=` + Zone Check):** Confirm every raider holds `17628` (`Supreme Power`), `17627` (`Distilled Wisdom`), `17626` (`Titans`), `17629` (`Chromatic Resistance`), `1293741` (`Natural Aggression` — `30/180`), or `1293740` (`Natural Accuracy` — `6/180`). Flag casters wearing Natural Flasks (`-120+` SP vs `Supreme Power`), and **flag ANY raider popping a Natural Flask inside [Onyxia's Lair](../bosses/onyxia.md)** (where Natural Flasks give ONLY `+30` Stamina!).
2. **Stat `Well Fed` Verification (Ignore `1243969`):** Verify an actual stat ID (`1249520` SP, `1248420` Agi, `1248422` Str, `1249927` HP, `1248421` Int, `1248406`/`25661` Sta, `1249926` Spi, `1249523` Crit). Having ONLY `Well Fed XP Boost [sp=1243969]` = **missing stat food**!
3. **Melee & Hybrid `Dragonbreath Chili` Check (`51/180`):** Flag any melee DPS, melee tank, Ret Paladin, or Enhancement Shaman lacking `Dragonbreath Chili [item=12217 / sp=15852 / sp=15851]` on bosses and cleave pulls.
4. **Elixir, Blasted Lands & Rum Stack Audit:** Verify Casters stack `Greater Arcane [sp=17539]` **+** School SP (`11474`/`1250972`/`1310077`/`21920`/`7844`) **+** one Crit Elixir (`17538` Mongoose `164/180`, `1250940` Owl, or `1250981` Whale); verify Healers run `Greater Cleric's [sp=1250926]` **+** `Greater Mageblood [sp=1250948]` **+** `Kreeg's Stout Beatdown [sp=22790]`; verify Physical DPS run `Mongoose [sp=17538]` **+** `Juju Power [sp=16323]` (or `Greater Strength [sp=11405]`) **+** `Juju Might [sp=16329]` (or `Firewater [sp=17038]` for melee only); verify survival `Elixir of the Phalanx [sp=1250920]` (`68/180`) + `Rumsey Rum Black Label [sp=25804]` (`53/180`).
5. **Triple-Cooldown Discipline + Engineering Utility:** On any boss `>60s`, check casts across **Cat `4`** (`Major Mana [sp=17531]`, `Major Spellblasting [sp=1251932]`, `Mighty Rage [sp=17528]`, `Major Frenzy [sp=1251940]`, or 5m Slaying/Purging potions `11406`/`1252559`/`1252558`), **Cat `1153`** (`Dark/Demonic Rune [sp=27869 / sp=16666]`, `Mana Ruby [sp=10058]`, `Thistle Tea [sp=9512]`), and **Cat `24`** (`Goblin Sapper Charge [sp=13241]`, `Dense Dynamite [sp=23063]`, `SAF-T Clever Dynamite [sp=1269282]`, Mage `Greater Cryoblast [sp=1302309]`). Also check **`Oil of Immolation [sp=11350]`** (`16/180`) and melee-group **`Gnomish Battle Chicken`** (`Battle Squawk [sp=23060]`, `12/180`)!
6. **Live Phase 1 Weapon Oils & Stones Check:** Flag bare melee weapons under `Windfury Totem [sp=10614]` (`Windfury` stacks with everything!). Verify live P1 imbues: **`Wizard Oil [item=20750]`** (`60/180`) for Casters, **`Elemental Sharpening Stone [item=18262]`** (`38/180`) for Melee, **`Lesser Mana Oil [item=20747]`** (`34/180`) for Healers & Hunters, **`Dense Weightstone [item=12643]`** (`12/180`) / **`Dense Sharpening Stone [item=12404]`** (`10/180`) for Feral/Guardian Druids & flat-damage melee, and **`Shadow Oil [item=3824]`** (`13/180`) / **`Frost Oil [item=3829]`** (`3/180`) on Prot/Ret/Enh. Do **NOT** flag Warlocks for missing Spellstone/Firestone (`0/180` in WCL gear logs) or Mages for missing imbue scrolls (`0/180`)!
7. **Forever Custom Permanent Enchant Audit:** Flag missing **Neck** enchants (`+6` SP, `+5` Agi/Str, `+11` Heal), missing **Off-Hand Frill** enchants (`+6` Int / `+5` Spi), nerfed **`Minor Speed [ench=911]` (`+4%`)** instead of **`Speed [ench=8737]` (`+8%`)**, missing Phase 1 **`Gloves Holy/Arcane Power`** (`+20`) / **`+15` Str Gloves** / **`Mystic Rugged Armor Kit`** (`+6` SP / `+40` Armor) / **`Wild Leather Armor Kit`** (`+4` Def / `+10` Stam), missing **`+2%` Ranged Crit Scope** on Hunters, missing **`Insight`/`Revelation`** on Healers/Casters, and bare Tank shields lacking **`Thorium Shield Spike`**!
8. **Zero False Positives on `0 / 180` & Phase 2+ Items:** Never flag Phase 1 raiders for lacking `Brilliant Wizard/Mana Oil`, `Scroll of Imbue Greater Flame`, `Holy Hand Grenade of Alterac`, `Thorium Grenade`, `Stratholme Holy Water`, `Full Moonshine`, `Elixir of Brute Force`, `World Buffs`, `Bloodlust`/`Heroism`, `Scroll of Agi/Str/Spi IV`, ZG Head/Legs/Shoulder enchants, AQ40 Fire/Frost/Shadow/Healing/Threat/Agi+15 glove enchants, or `Biznicks Accurascope`.

---

*Related Wiki Pages:* [Wiki Index](../index.md) · [Forever Global Mechanics](./forever-global-mechanics.md) · [Hyjal Summit](../bosses/hyjal-summit.md) · [The Barrow Deeps](../bosses/barrow-deeps.md) · [Onyxia's Lair](../bosses/onyxia.md) · [Weekly Meta (`2026-12-30`)](../meta/2026-12-30-weekly-meta.md)
