# Classic+ Forever — Consumables, Weapon Imbues & Permanent Enchants Encyclopedia

> **Scope & Verification:** Authoritative Patch `1.60.1+` reference for **Classic+ Forever** (`Hyjal Summit` 20-man & `The Barrow Deeps` 10-man, Phase 1). Every item ID (`item=`), spell ID (`sp=`), enchant effect ID (`ench=`), stat value, internal cooldown (`ICD`), cooldown category, and stacking rule below is verified directly against the `wowsims/forever` game-file database (`db.json`, `spells_auto_gen.go`, `consumes.go`) and cross-checked across **45 resolved `#1` Warcraft Logs deep-dives spanning all 28 specs (`2026-12-30`)**.
>
> **Companion Mechanics Page:** See [Forever Global Mechanics](./forever-global-mechanics.md) for combat ratings (`10` Hit/Haste/Expertise = `1%`, `14` Crit = `1%`), buff/debuff caps, boss levels, and WCL logging quirks. See also [Hyjal Summit](../bosses/hyjal-summit.md), [The Barrow Deeps](../bosses/barrow-deeps.md), and the [Weekly Meta Report](../meta/2026-12-30-weekly-meta.md).

---

## 0. Core Forever Stacking & Cooldown Architecture

Classic+ Forever radically departs from 2004 Vanilla and TBC consumable rules. Before auditing any raid log or gearing a character, memorize these **five server-wide engine rules**:

1. **Flasks Stack With Everything (No Battle/Guardian Elixir Split):**
   - Unlike TBC, **Flasks occupy no elixir group** (`sim/common/shared/consumable_stats.go`). A raider runs **1 Flask + unlimited non-conflicting Elixirs + 1 Stat `Well Fed` Food + `Dragonbreath Chili` + 1 Blasted Lands (Zanza) buff + 1 Rum** simultaneously.
   - Example: A Balance Druid or Enhancement Shaman stacks `Flask of Supreme Power [sp=17628]` **+** `Greater Arcane Elixir [sp=17539]` **+** `Elixir of Nature Power [sp=1250972]` **+** `Elixir of Fire Power [sp=7844]` **+** `Elixir of the Mongoose [sp=17538]` **+** `Lobster Stew [sp=1249520]` simultaneously.
2. **Elixir & Scroll Stat-Cap Rule (`R-0054`) — Raid Buffs Overwrite Primary-Stat Elixirs:**
   - Each stat granted by Elixirs, Scrolls, `Juju Power`, `Juju Might`, or `Bogling Root` only counts its **single strongest source**.
   - **Critical Forever Overwrite Rule:** Three standard raid buffs overwrite identical primary stats from elixirs and scrolls:
     - **`Arcane Intellect` (`+31` Int)** overwrites the Intellect portion of `Elixir of the Owl`, `Elixir of Cunning`, `Elixir of Greater Intellect`, `Elixir of the Sages`, and `Scroll of Intellect IV`.
     - **`Prayer of Spirit` (`+40` Spirit)** overwrites the Spirit portion of `Elixir of the Whale`, `Elixir of Sages`, `Elixir of Greater Spirit`, and `Scroll of Spirit IV`.
     - **`Power Word: Fortitude` (`+70` Stamina)** overwrites the Stamina portion of `Elixir of Brute Force` and `Scroll of Stamina IV`.
   - **Secondary Stats Are Preserved:** Drinking a hybrid elixir under raid buffs **keeps its non-overwritten stats** (e.g., `Elixir of the Owl` keeps its **`+2%` All Crit**, `Elixir of Cunning` keeps its `+25` Agility, `Elixir of Brute Force` keeps its `+18` Strength).
   - **Exceptions That Stack Through Raid Buffs:** **Flasks**, **Stat `Well Fed` Foods**, **Blasted Lands / Zanza buffs**, **Rums**, and Mage-only **`Scroll of Cat Familiar [item=277493, sp=1302303]`** (`+12` Int) all stack **on top of** `Arcane Intellect`, `Prayer of Spirit`, `Power Word: Fortitude`, and all elixirs.
3. **Four Independent Active-Consumable Cooldown Categories:**

| Category ID | Shared CD | Consumables Sharing This Cooldown | Independent From |
| :---: | :---: | :--- | :--- |
| **Cat `4`** | **`120s` (2 min)** | All Combat Potions (`Major Frenzy`, `Major Spellblasting`, `Major Mender's`, `Mighty Rage`, `Demon/Beast Slaying`, `Elemental Purging`, `Caustic Smog`, `Dragonfire`, `Major/Restored Mana & Healing`, `Greater Stoneshield`, `Greater Protection Potions`) | Cat `1153` (Runes/Conjured), Cat `24` (Explosives), Cat `103` (Zanza) |
| **Cat `1153`** | **`120s` (2 min)** | All Conjured & Off-GCD Resource Items (`Dark Rune`, `Demonic Rune`, `Mana Ruby`, `Mana Citrine`, `Thistle Tea` [5m own CD], `Major Healthstone`, `Night Dragon's Breath`, `Whipper Root Tuber`) | Cat `4` (Potions), Cat `24` (Explosives), Cat `103` (Zanza) |
| **Cat `24`** | **`60s` (1 min)** | All Explosives (`Goblin Sapper Charge` [5m own CD], `SAF-T Clever Dynamite`, `Dense Dynamite`, `Scroll of Greater Cryoblast`, `Holy Hand Grenade of Alterac`, `Thorium Grenade`, `Dark Iron Bomb`, `Stratholme Holy Water`) | Cat `4` (Potions), Cat `1153` (Runes/Conjured), Cat `103` (Zanza) |
| **Cat `103`** | **`3600s` (1 hr)** | Blasted Lands / Zanza Buffs (`R.O.I.D.S.`, `Ground Scorpok Assay`, `Cerebral Cortex Compound`, `Lung Juice Cocktail`, `Gizzard Gum`) | Cat `4`, Cat `1153`, Cat `24` |

4. **Triple-Stacking Weapon Enhancements (`TempEnchant` + `WeaponImbue` + `Windfury Totem`):**
   - Unlike 2004 Vanilla, Classic+ Forever weapons carry **TWO independent temporary enchant slots** (`sim/core/consumes_imbues.go`), AND **`Windfury Totem [sp=10614]` is a party/raid proc aura rather than a weapon enchant** (`sim/core/buffs/drivers.go`):
     - **Slot A (`Imbue` / Stone or Oil):** `Elemental Sharpening Stone`, `Dense Sharpening Stone`, `Dense Weightstone`, `Wizard Oil`, `Lesser Mana Oil`, `Shadow Oil`, `Frost Oil`.
     - **Slot B (`WeaponImbue` / Class or Scroll Imbue):** Shaman Weapon Imbues (`Windfury Weapon`, `Flametongue Weapon`, `Frostbrand Weapon`, `Rockbiter Weapon`), Rogue Poisons (`Instant Poison VI`, `Deadly Poison V`), Warlock Stones (`Major Firestone`, `Major Spellstone`), and Mage `Scrolls of Imbue` (`Precision`, `Accuracy`, `Greater Flame/Frost`, `Baleflame/Balefrost`, `Spark`, `Manablade`).
     - **Slot C (Raid Aura):** `Windfury Totem` (outbids `Flametongue Totem`, stacks with `Grace of Air Totem`, and stacks with **both** Slot A and Slot B on every class!).
5. **Death Persistence & Shapeshift Rules:**
   - **Persists Through Death:** All **8 Flasks** (`2 hr`) and all **Stat `Well Fed` Foods** (`15 min`) persist through death (`Attr[3] & 0x100000`). Elixirs, Jujus, Rums, Zanzas, and `Dragonbreath Chili` are lost on death and must be re-applied after battle-rez or wipes.
   - **Feral Shapeshift Rule:** Combat potions (`Mighty Rage`, `Major Mana`, `Greater Stoneshield`), `Thistle Tea`, `Demonic/Dark Runes`, and `Goblin Sapper Charge` are **usable inside Cat/Bear Form** without breaking shift. Drinking Elixirs mid-combat **breaks shapeshift** (see [Feral Cat](../classes/druid-feral.md) & [Guardian Bear](../classes/druid-guardian.md)).

---

## 1. All Classic+ Forever Flasks

Classic+ Forever features **8 endgame Flasks**: the 4 classic Flasks plus **4 custom Phase 1 Natural Flasks** that grant **`+30` Stamina everywhere** and a **`+2%` secondary stat zone bonus while inside Mount Hyjal (`zone=616`), Hyjal Summit (`zone=16597`), or The Barrow Deeps (`zone=16871`)** (`sim/common/forever/consumables_natural_flasks.go`). All flasks last **2 hours**, persist through death, and stack with all Elixirs.

> [!CAUTION]
> **Critical WCL Buff-Name Traps (ALWAYS Verify by Exact `sp=` ID!):**
> 1. **`Flask of Supreme Power`** logs in WCL as **`Supreme Power [sp=17628]`** (no `"Flask of"` prefix).
> 2. **`Flask of Distilled Wisdom`** logs in WCL as **`Distilled Wisdom [sp=17627]`**.
> 3. **`Flask of Chromatic Resistance`** logs in WCL as **`Chromatic Resistance [sp=17629]`**.
> 4. **DBC Naming Bug on `Flask of Natural Swiftness [item=274276]`:** Its aura **`[sp=1293743]`** (`+30` Sta + `+2%` Attack & Cast Haste) carries the **erroneous spell name `"Flask of Natural Accuracy"`** in the Forever spell database! Never distinguish Natural Accuracy (`+2%` Hit) from Natural Swiftness (`+2%` Haste) by display name — always inspect **`sp=1293740` (Hit)** vs **`sp=1293743` (Haste)**.

### Complete Forever Flask Table

| Flask | Item ID | Buff `sp=` | WCL Display Name | Base Effect (All Zones) | Hyjal / Barrow Zone Bonus | Live `#1` Usage (`n=45`) | When to Pick |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: | :--- |
| **Flask of Supreme Power** | `13512` | **`17628`** | `Supreme Power` | **`+150` Spell Damage** *(NOT Healing!)* | — | **`23 / 45` (`51.1%`)** | **Uncontested BiS for ALL Caster DPS & Hybrid SP DPS/Tanks:** [Arcane](../classes/mage-arcane.md) / [Fire](../classes/mage-fire.md) / [Frost Mage](../classes/mage-frost.md), [Affliction](../classes/warlock-affliction.md) / [Demo](../classes/warlock-demonology.md) / [Destro Warlock](../classes/warlock-destruction.md), [Shadow Priest](../classes/priest-shadow.md), [Balance Druid](../classes/druid-balance.md), [Elemental](../classes/shaman-elemental.md) & [Enhancement Shaman](../classes/shaman-enhancement.md), [Retribution](../classes/paladin-retribution.md) & [Protection Paladin](../classes/paladin-protection.md) (threat). |
| **Flask of Natural Aggression** | `274274` | **`1293741`** | `Flask of Natural Aggression` | `+30` Stamina (`+300` HP) | **`+2%` Physical & Spell Crit** (`+28` Crit Rating equiv.) | **`7 / 45` (`15.6%`)** | **Default BiS for Physical DPS once Hit & Expertise are covered:** [Arms](../classes/warrior-arms.md) / [Fury Warrior](../classes/warrior-fury.md), [Feral Cat](../classes/druid-feral.md), [Marksmanship](../classes/hunter-marksmanship.md) / [BM](../classes/hunter-beast-mastery.md) / [Survival Hunter](../classes/hunter-survival.md), and Expertise-capped [Rogues](../classes/rogue-subtlety.md). |
| **Flask of Distilled Wisdom** | `13511` | **`17627`** | `Distilled Wisdom` | **`+2,000` Max Mana** | — | **`6 / 45` (`13.3%`)** | **Default BiS for Healers & Mana-Starved Marathons:** [Holy](../classes/priest-holy.md) / [Disc Priest](../classes/priest-discipline.md), [Resto Druid](../classes/druid-restoration.md), [Resto Shaman](../classes/shaman-restoration.md), [Holy Paladin](../classes/paladin-holy.md); also used by `#1` [MM Hunter](../classes/hunter-marksmanship.md) on >3m mana-burn fights! |
| **Flask of Natural Precision** | `274275` | **`1293742`** | `Flask of Natural Precision` | `+30` Stamina (`+300` HP) | **`+2%` Expertise** (`+20` Expertise Rating equiv., `-2%` Dodge/Parry) | `0 / 45` *(Sim BiS)* | **Sim BiS for Expertise-Starved Melee & Physical Tanks:** [Combat](../classes/rogue-combat.md) / [Assassination](../classes/rogue-assassination.md) / [Subtlety Rogue](../classes/rogue-subtlety.md), [Protection Warrior](../classes/warrior-protection.md), [Guardian Bear](../classes/druid-guardian.md), and Warriors/Cats below the `6.5%` Dodge cap (`14%` front Parry cap for Tanks). |
| **Flask of Natural Accuracy** | `274273` | **`1293740`** | `Flask of Natural Accuracy` | `+30` Stamina (`+300` HP) | **`+2%` Physical & Spell Hit** (`+20` Hit Rating equiv.) | **`2 / 45` (`4.4%`)** | **Hit-Bridge BiS for Physical DPS & Tanks under Hit Cap:** Used by `#1` [Guardian Bear](../classes/druid-guardian.md) & `#1` [MM Hunter](../classes/hunter-marksmanship.md) to free `20` gear Hit Rating for higher-EP Crit/AP/Agi slots. *(Trap for casters: `2%` Spell Hit ≈ `23` SP max vs `150` SP from Supreme Power!)* |
| **Flask of Natural Swiftness** | `274276` | **`1293743`** | `Flask of Natural Accuracy` *(DBC bug!)* | `+30` Stamina (`+300` HP) | **`+2%` Attack & Cast Haste** (`+20` Haste Rating equiv.) | `0 / 45` | **Haste-Scaling Niche:** Strong for Healers on fast throughput kills where mana is solved (beats `Distilled Wisdom` on `<2m` speed kills!) and Crit-capped melee/Hunters. Remember `sp=1293743`! |
| **Flask of the Titans** | `13510` | **`17626`** | `Flask of the Titans` | **`+1,200` Max Health** | — | **`1 / 45` (`2.2%`)** | **Progression Tank Survivability:** Used on heavy burst/progression tanks ([Prot Paladin](../classes/paladin-protection.md), [Prot Warrior](../classes/warrior-protection.md), [Guardian Bear](../classes/druid-guardian.md)) where `+1,200` raw HP beats `+300` HP + `2%` threat stats (`Natural Precision/Accuracy`) or `+150` SP (`Supreme Power`). |
| **Flask of Chromatic Resistance** | `13513` | **`17629`** | `Chromatic Resistance` | **`+25` All Resistances** *(stacks with all res buffs)* | — | `0 / 45` | **Niche Heavy-Magic Tanking Only:** Situational resistance check (e.g., severe Nature/Shadow/Fire soak encounters); rarely beats `Titans` or `Natural` flasks in Phase 1. |

> [!NOTE]
> **Natural Flask Zone Boundary (`TestNaturalFlaskZoneBonusNeedsItsZones`):** Outside Mount Hyjal, Hyjal Summit, and The Barrow Deeps (for example, in **Onyxia's Lair** or open-world dungeons), all four Natural Flasks grant **only `+30` Stamina** and **zero** Hit/Crit/Expertise/Haste. Always verify zone before evaluating Natural Flask EP.

---

## 2. Stackable Elixirs, Scrolls, Zanzas, Jujus & Rums

### Exclusive-Group & Stacking Rules (`consumable_groups.go` & `R-0054`)

In Classic+ Forever, elixirs are grouped by **aura type + stat/school**, with **Critical Strike** unified into one single exclusive group (`ElixirCritGroup`):
- **Critical Strike Group (`ElixirCritGroup` — PICK ONLY ONE):** `Elixir of the Mongoose [sp=17538]`, `Elixir of the Grizzly [sp=1250986]`, `Elixir of the Owl [sp=1250940]`, `Elixir of the Whale [sp=1250981]`, and `Elixir of Sages [sp=1250941]` **ALL grant `+2%` ALL Crit (Melee, Ranged, AND Spell Crit!)** and **NEVER stack with each other**.
  - **Caster Meta Trick (`41/45` `#1` logs drink `Mongoose`!):** Under `Arcane Intellect` (`+31` Int) and `Prayer of Spirit` (`+40` Spi), the `+25` Int on `Elixir of the Owl` and `+25` Spi on `Elixir of the Whale` are **100% overwritten** (`R-0054`). Drinking **`Elixir of the Mongoose [item=13452, sp=17538]`** instead still gives the exact same **`+2%` Spell Crit** *plus* `+25` Agility (armor + dodge + melee crit for weaves)! Only pick `Owl`/`Whale` if raiding without AI/PoS or if cheaper on your server's AH.
- **Spell Damage Stacking (`All-School` + `Individual School`):** `Greater Arcane Elixir [sp=17539]` (`+35` All Spell Damage, mask `126`) **STACKS** with every single-school elixir (`Elixir of Shadow Power +40`, `Elixir of Nature Power +40`, `Elixir of Holy Power +40`, `Elixir of Frost Power +15`, `Elixir of Fire Power +10`), and multiple different schools stack with each other!
  - **Vanilla ID Rework Alert:** `item=21546` (Vanilla's `Elixir of Greater Firepower`) was **reworked in Forever into `Elixir of Holy Power [item=21546, sp=1310077]` (`+40` Holy Spell Damage)**! The only Fire Spell Power elixir in Forever is `Elixir of Fire Power [item=6373, sp=7844]` (`+10` Fire SP).
- **Strength & AP Group Overrides (`ConsumablesCountWithElixirs`):**
  - `Juju Power [item=12451, sp=16323]` (`+30` Str, 30m) overwrites `Elixir of Greater Strength [sp=11405]` (`+25` Str), `Elixir of the Grizzly`'s Str component (`+25` Str), and `Elixir of Ferocity`'s Str component (`+18` Str).
  - `Juju Might [item=12460, sp=16329]` (`+40` Melee **& Ranged** AP, 10m) overwrites `Winterfall Firewater [item=12820, sp=17038]` and `Distilled Firewater [item=246948, sp=17038]` (`+35` Melee AP only, 30m). *(Hunters MUST use `Juju Might`, not Firewater, because Firewater gives `0` Ranged AP!)*
  - `Elixir of Minor Force [item=247755, sp=1245249]` (`+1` Physical Dmg, 1 hr) and `Bogling Root [item=5206, sp=5665]` (`+1` Physical Dmg, 10m) share the Physical Damage group — use `Elixir of Minor Force` for 1-hour convenience.
- **Health & Armor Group Overlaps:** `Elixir of the Phalanx [item=250329, sp=1250920]` (`+400` Health + `+500` ArmorNoMods) **strictly outclasses AND overwrites** both `Elixir of Greater Fortitude [sp=1250931]` (`+400` Health) and `Elixir of Greater Defense [sp=11348]` (`+450` ArmorNoMods) in a single bottle!

### A. Physical DPS, Melee & Hunter Elixirs

| Consumable | Item ID | Buff `sp=` | Group | Exact Forever Stats | Duration | Usage & Stacking Notes |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- |
| **Elixir of the Mongoose** | `13452` | **`17538`** | Crit | `+25` Agi, **`+2%` All Crit** | `60m` | **Mandatory (`41/45` `#1` logs).** Beats `Grizzly` because `Juju Power` covers Str (`+30 > +25`). |
| **Elixir of the Grizzly** | `250351` | **`1250986`** | Crit | `+25` Str, **`+2%` All Crit** | `60m` | **Budget Str-DPS alt** if skipping `Juju Power` + `Mongoose`; does NOT stack with `Mongoose`. |
| **Elixir of Ferocity** | `250350` | **`1250985`** | Strength | `+18` Str, `+18` Agi | `60m` | Budget hybrid (`Str` beaten by `Juju Power`/`Greater Str`, `Agi` beaten by `Mongoose`). |
| **Juju Power** | `12451` | **`16323`** | Strength* | **`+30` Strength** | `30m` | **BiS Strength slot** (`10/45` `#1` logs); replaces `Elixir of Greater Strength [item=9206, sp=11405]` (`+25` Str, `60m`, `11/45` `#1` logs). |
| **Juju Might** | `12460` | **`16329`** | Attack Power* | **`+40` Melee & Ranged AP** | `10m` | **BiS AP slot** (mandatory for [Hunters](../classes/hunter-marksmanship.md)); replaces `Firewater` (`+35` Melee AP). |
| **Winterfall / Distilled Firewater** | `12820` / `246948` | **`17038`** | Attack Power | `+35` Melee AP (+25% size) | `30m` | Convenient `30m` melee AP alt (`16/45` `#1` logs); **zero Ranged AP**. |
| **Elixir of Minor Force** | `247755` | **`1245249`** | Physical Dmg | **`+1` Physical Damage** | `60m` | Custom Forever 1-hour replacement for `Bogling Root [item=5206, sp=5665]`; stacks with all stats! |
| **R.O.I.D.S.** | `8410` | **`10667`** | Zanza (Cat `103`) | **`+25` Strength** | `60m` | **Stacks with `Juju Power` & all elixirs!** BiS for Warriors, Ret, Enhancement. |
| **Ground Scorpok Assay** | `8412` | **`10669`** | Zanza (Cat `103`) | **`+25` Agility** | `60m` | **Stacks with `Mongoose` & all elixirs!** BiS for Rogues, Hunters, Feral Cats (`Strike of the Scorpok`). |
| **Elixir of Cunning** | `250328` | **`1250918`** | Agility | `+25` Agi, `+25` Int | `60m` | Niche if using `Grizzly`/`Owl` instead of `Mongoose`; Int is overwritten by `Arcane Intellect`. |

> [!WARNING]
> **Avoid the `Juju Flurry [item=12450, sp=16322]` Trap:** In Classic+ Forever, `Juju Flurry` (`+3%` attack speed for `20s`, `1m` CD) applies `A_MOD_ATTACKSPEED` (the same aura mechanic as Seal of the Crusader), which **proportionally reduces per-swing damage** (`sim/common/forever/consumables_juju_flurry.go`). It is DPS-neutral on weapon swings and only marginally affects flat on-hit procs.

### B. Caster DPS & Hybrid Spell Elixirs

| Consumable | Item ID | Buff `sp=` | Group | Exact Forever Stats | Duration | Usage & Stacking Notes |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- |
| **Greater Arcane Elixir** | `13454` | **`17539`** | All Spell Power | **`+35` Spell Damage** | `60m` | **Universal Caster & Hybrid BiS (`25/45` `#1` logs).** Stacks with `Supreme Power` AND all School SP elixirs. |
| **Elixir of Shadow Power** | `9264` | **`11474`** | Shadow SP | **`+40` Shadow Damage** | `60m` | Mandatory for [Shadow Priest](../classes/priest-shadow.md) & [Warlocks](../classes/warlock-affliction.md); stacks with `Greater Arcane Elixir`. |
| **Elixir of Nature Power** | `250343` | **`1250972`** | Nature SP | **`+40` Nature Damage** | `60m` | **Custom Forever BiS** for [Balance Druid](../classes/druid-balance.md), [Elemental](../classes/shaman-elemental.md) & [Enhancement Shaman](../classes/shaman-enhancement.md). |
| **Elixir of Holy Power** | `21546` | **`1310077`** | Holy SP | **`+40` Holy Damage** | `60m` | **Custom Forever rework** (replaces Vanilla Greater Firepower!) — mandatory for [Retribution](../classes/paladin-retribution.md) & [Protection Paladin](../classes/paladin-protection.md). |
| **Elixir of Frost Power** | `17708` | **`21920`** | Frost SP | **`+15` Frost Damage** | `60m` | Mandatory for [Frost Mage](../classes/mage-frost.md) (and Frostfire / `Greater Cryoblast` weaves). |
| **Elixir of Fire Power** | `6373` | **`7844`** | Fire SP | **`+10` Fire Damage** | `60m` | Stacks for [Fire Mage](../classes/mage-fire.md), [Destro Warlock](../classes/warlock-destruction.md), [Enhancement](../classes/shaman-enhancement.md), AND `Dragonbreath Chili` + `Sapper` scalers (`9/45` `#1` logs!). |
| **Elixir of the Owl** | `250337` | **`1250940`** | Crit | `+25` Int*, **`+2%` All Crit** | `60m` | Custom Forever Crit elixir (`Int` overwritten by `Arcane Intellect`, **`+2%` Spell Crit kept**; interchangeable with `Mongoose` / `Whale` under full raid buffs). |
| **Elixir of the Whale / Sages** | `250348` / `250338` | `1250981` / `1250941` | Crit | `+25` Spi*, **`+2%` All Crit** | `60m` | Custom Forever Spirit+Crit elixirs (`Spi` overwritten by `Prayer of Spirit`, **`+2%` Spell Crit kept**). |
| **Cerebral Cortex Compound** | `8423` | **`10692`** | Zanza (Cat `103`) | **`+25` Intellect** | `60m` | **Stacks with `Arcane Intellect` & all elixirs (`Infallible Mind`)!** BiS Zanza for all Casters & Healers. |
| **Scroll of Cat Familiar** | `277493` | **`1302303`** | Familiar *(Mage)* | **`+12` Intellect** | `60m` | **Mage-only custom Forever scroll (`EV-0329`)** — **STACKS** with `Arcane Intellect`, `Cerebral Cortex`, and all elixirs! Replaces Rat/Frog Familiars. |

> [!TIP]
> **Hybrid Double-Dipping (`Enhancement`, `Retribution`, `Protection Paladin`, `Feral Cat`):** Because `Dragonbreath Chili [sp=15851]`, `Goblin Sapper Charge [sp=13241]`, and hybrid spells all scale with Spell Power, `#1` [Enhancement Shamans](../classes/shaman-enhancement.md) and `#1` [Protection Paladins](../classes/paladin-protection.md) stack **BOTH** physical (`Mongoose`, `Juju Power`, `Firewater/Juju Might`) **AND** spell elixirs (`Greater Arcane`, `Nature/Holy Power`, `Fire Power`) simultaneously. Even `#1` [Feral Cats](../classes/druid-feral.md) (`Bandalar`) stack `Greater Arcane Elixir` + `Elixir of Fire Power` solely to supercharge `Dragonbreath Chili` and `Sapper`!

### C. Tank & Healer Elixirs, Defense & Alcohol (Rums)

| Consumable | Item ID | Buff `sp=` | Group | Exact Forever Stats | Duration | Usage & Stacking Notes |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- |
| **Greater Cleric's Elixir** | `250333` | **`1250926`** | Healing | **`+40` Healing Power** | `60m` | **Custom Forever Healer BiS** (`Cleric's [250332]` = +30). Stacks with `Greater Mageblood` & Crit elixirs! |
| **Greater Mageblood Elixir** | `250341` | **`1250948`** | Mana Regen | **`+20` MP5** | `60m` | **Custom Forever Mana BiS** (beats ZG Mageblood's 12 MP5; available in Phase 1!). Mandatory for Healers, Arcane Mages, Balance Druids, Shamans, Ret/Prot Paladins. |
| **Elixir of Wicked Regeneration** | `250336` | **`1250932`** | Health Regen | `+10` MP5, `+9` HP5 | `60m` | **Custom Forever regen elixir**; note its `MP5` is overwritten by `Greater Mageblood` (`+20 > +10`), keeping only `+9` HP5. |
| **Elixir of the Phalanx** | `250329` | **`1250920`** | Health | **`+400` Health, `+500` Armor** *(NoMods)* | `60m` | **Custom Forever Survival BiS (`21/45` `#1` logs across DPS, Healers & Tanks!).** Strictly replaces BOTH `Elixir of Greater Fortitude [item=250335, sp=1250931]` (`+400` HP) and `Elixir of Greater Defense [item=13445, sp=11348]` (`+450` Armor). |
| **Gift of Arthas** | `9088` | **`11371`** | Shadow Res | `+10` Shadow Res + **Proc `[sp=11374]`** | `30m` | **Mandatory on Tanks (`6/45` `#1` logs):** `30%` chance when struck (`3s` ICD) to apply `+8` physical dmg taken debuff on boss (`+90` flat threat per proc!). |
| **Lung Juice Cocktail / Gizzard Gum** | `8411` / `8424` | `10668` / `10693` | Zanza (Cat `103`) | `+25` Stamina / `+25` Spirit | `60m` | Tank survivability (`Lung Juice`) or Spirit-regen healers (`Gizzard Gum`); exclusive with `R.O.I.D.S.` / `Scorpok` / `Cerebral Cortex`. |
| **Rumsey Rum Black Label** | `21151` | **`25804`** | Rum | **`+15` Stamina** | `15m` | **Universal Raid Survival Rum (`17/45` `#1` logs).** Stacks with Food, Flasks, Elixirs, and Fortitude! |
| **Kreeg's Stout Beatdown** | `18284` | **`22790`** | Rum | **`+25` Spirit, `-5` Intellect** | `15m` | **Healer & Arcane Mage Regen Rum (`6/45` `#1` logs):** BiS for Spirit-scaling casters/healers ([Resto Druid](../classes/druid-restoration.md), [Holy Priest](../classes/priest-holy.md), [Arcane Mage](../classes/mage-arcane.md)); exclusive with `Rumsey Rum`. |

---

## 3. Stat `Well Fed` Foods (`1248406–1249927`, `1319310`) & `Dragonbreath Chili`

Classic+ Forever completely overhauled cooking and fish foods. Every tier-6 food (`lvl 45`, plus reworked `lvl 35` fish/teas/smoothies) grants a **15-minute `Well Fed` stat buff that PERSISTS THROUGH DEATH** — **AND simultaneously applies a separate `Well Fed XP Boost [sp=1243969]` aura** (present on **`44/45` `#1` logs**).

> [!CAUTION]
> **WCL Raid-Audit Rule for `Well Fed`:**
> NEVER check only for the string `"Well Fed"` or mistake **`Well Fed XP Boost [sp=1243969]`** for stat food! Every player who eats *any* Forever food gets `sp=1243969` **plus** one of the exact stat `Well Fed` IDs below (`1248406–1249927` or `1319310`). Always verify the exact `sp=` ID in the player's `[BUFFS]` table before flagging missing food!

### Complete Forever Endgame `Well Fed` Lookup Table (`sp=` Verified)

| Stat Granted | Exact WCL `Well Fed` Buff `sp=` | On-Use Cast `sp=` | Best Phase 1 Food Items (`item=`) | Live `#1` Logs (`n=45`) | Best Specs |
| :--- | :---: | :---: | :--- | :---: | :--- |
| **`+28` Spell Damage** | **`1249520`** | `1249516` | **Lobster Stew `[13933]`**, **Baked Salmon `[13935]`** *(T5 `+22` SP: Nightfin Soup `[13931]`, Spotted Yellowtail `[6887]`)* | **`20 / 45`** | **All Caster DPS, [Ret](../classes/paladin-retribution.md) & [Prot Paladin](../classes/paladin-protection.md)** (`#1` meta!) |
| **`+20` Agility** | **`1248420`** | `1248399` | **Swiftstrike Steak `[250072]`**, **Flank au Poivre `[250069]`** *(T5 `+15` Agi: Jungle Stew `[12212]`, Tender Wolf Steak `[18045]`)* | **`8 / 45`** | **[Feral Cat](../classes/druid-feral.md), [Guardian Bear](../classes/druid-guardian.md), [Hunters](../classes/hunter-marksmanship.md), [Rogues](../classes/rogue-subtlety.md)** |
| **`+20` Strength** | **`1248422`** | `1248401` | **Smoked Desert Dumplings `[20452]`**, **Bear Bruscitti `[250070]`**, **Steaming Stag Steak `[250071]`** | **`7 / 45`** | **[Arms](../classes/warrior-arms.md), [Fury](../classes/warrior-fury.md), [Prot Warrior](../classes/warrior-protection.md)**, Str-Bear Tanks |
| **`+44` Healing Power** | **`1249927`** | `1249925` | **Sage's Tea `[249870]`** *(Drink-food! T5 `+33` HP: Sunny Tea `[249869]`)* | **`3 / 45`** | **[Holy Priest](../classes/priest-holy.md), [Resto Shaman](../classes/shaman-restoration.md), [Holy Paladin](../classes/paladin-holy.md)** |
| **`+1%` All Crit** *(Melee/Ranged/Spell)* | **`1249523`** | `1249522` | **Grilled Squid `[13928]`**, **Hot Smoked Bass `[13929]`** *(Reworked from Vanilla +10 Agi!)* | **`2 / 45`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** (`#1` Bandalar & Council!), hybrid crit scalers |
| **`+20` Intellect** | **`1248421`** | `1248400` | **Soaring Pamplona `[250066]`**, **Bat Hachee `[250067]`**, **Prehistoric Pulled Raptor `[250075]`** | **`1 / 45`** | **[Holy Paladin](../classes/paladin-holy.md)** (mana pool), **[Enhancement Shaman](../classes/shaman-enhancement.md)** (`defaults.siml` & `#1` Wild King!) |
| **`+20` Spirit** | **`1249926`** | `1249919` | **Wicked Smoothie `[249876]`** *(Drink-food! T5 `+15` Spi: Spicy Smoothie `[249875]`)* | **`1 / 45`** | **[Resto Druid](../classes/druid-restoration.md)**, Spirit-stacking [Holy/Disc Priests](../classes/priest-discipline.md) |
| **`+20` Stamina** | **`1248406`** | `1248398` | **Savory Turtle Stew `[250068]`**, **Clam Linguine `[250081]`** *(Vanilla `+25` Sta alt: Dirge's Kickin' Chimaerok Chops `[21023]`, buff `sp=25661`)* | **`1 / 45`** | **Progression Tanks** ([Prot Paladin](../classes/paladin-protection.md), [Guardian Bear](../classes/druid-guardian.md), [Prot Warrior](../classes/warrior-protection.md)) |
| **`+40` Melee & Ranged AP** | **`1249519`** | `1249515` | **Mightfish Steak `[13934]`**, **Poached Sunscale Salmon `[13932]`** *(T5 `+30` AP: Cooked Glossy Mightfish `[13927]`)* | `0 / 45` | Budget Physical DPS (strictly beaten by `+20` Str = `40` AP + Kings `44` AP, or `+20` Agi = AP + Crit + Kings!) |
| **`+150` Armor** *(NoMods)* | **`1319310`** | `1319311` | **Plated Armorfish `[286152]`** | `0 / 45` | Niche physical-mitigation tanking |
| **XP Boost Only *(NOT STAT FOOD!)*** | **`1243969`** | *(auto-applied)* | Applied alongside any Forever meal — **grants `0` combat stats!** | `44 / 45` | **Audit Trap:** If `sp=1243969` appears *without* one of the stat IDs above, the player ate non-stat food or lost a non-persisting buff! |

> [!NOTE]
> **Holiday Stackable Foods (Event-Only):** During *Love is in the Air* / *Midsummer Fire Festival*, `Dark Desire [22237, sp=27723]` / `Fire-toasted Bun [23327, sp=29332]` (`+2%` Melee/Ranged Hit, exclusive with each other), `Very Berry Cream [22238]` / `Midsummer Sausage [23326]` (`+23` SP), `Sweet Surprise [22239]` (`+44` HP), and `Buttermilk Delight [22236]` (`+13` Defense Rating) sit outside normal `Well Fed`.

### Mandatory Stackable Proc Food: `Dragonbreath Chili [item=12217]`

- **Spell IDs:** Buff aura **`[sp=15852]`** (`10 min` duration, lost on death) → Proc damage **`[sp=15851]`** (`Dragonbreath Chili`).
- **Exact Forever Mechanics (`consumables_dragonbreath_chili.go` & `spells_auto_gen.go`):**
  - **Stacks with ALL `Well Fed` stat foods** (not a `Well Fed` aura!).
  - **`5%` proc chance on melee hits**, **`10.0s` ICD (`ICDMs: 10000`)**.
  - Fires a **10-yard frontal Fire cone** hitting **every target in front of the player** for **`65` base Fire damage (`61–69`)**, scaling with Spell Power, Fire damage multipliers, and `Curse of Elements` (`+10%`), and able to crit!
- **Live `#1` Impact (`17 / 45` `#1` deep-dives!):** Mandatory for **every melee DPS, melee hybrid, and melee tank** (`Arms`, `Fury`, `Prot Warrior`, `Rogues`, `Feral Cat`, `Guardian Bear`, `Retribution`, `Protection Paladin`, `Enhancement Shaman`, and melee-weaving `Survival Hunters`). On heavy cleave encounters like *Council of Thorns*, `Dragonbreath Chili` dealt **`442.5 DPS` (`18.8%` of total damage)** for `#1` [Retribution Paladin](../classes/paladin-retribution.md) and **`252.1 DPS` (`9.53%` of total damage)** for `#1` [Enhancement Shaman](../classes/shaman-enhancement.md)!

---

## 4. Combat Potions, Off-GCD Runes & Engineering Explosives

### A. Combat Potions — Shared Category `4` (`120s` / `2 min` Cooldown)

> [!TIP]
> **5-Minute Slaying Pre-Pot Tech (`Potion of Demon Slaying`, `Beast Slaying`, `Elemental Purging`):**
> On Classic+ Forever, all three creature-slaying potions share **Category `4` (`2 min` CD)** — NOT an elixir slot — and last **`5 minutes` (`300s`)**! On Demon, Beast, or Elemental bosses (e.g., *Bandalar*, *The Wild King*, *Chillhowl*, *Umbrinoth*, *Torment of the Sayaad*, *Al'ar / Elementals*), **pre-pot `1:30–1:55` before the pull** (or immediately at pull on `>2:15` kills) to get **`+180` AP** or **`+105` SP** for the entire fight AND still unlock a **`Major Frenzy` / `Major Spellblasting` / `Mighty Rage` / `Major Mana`** potion `2:00` later while the 5-minute buff is still active!

| Potion | Item ID | Spell `sp=` | Exact Forever Effect | Duration | Live `#1` Casts (`n=45`) | Best Use Cases |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **Major Spellblasting Potion** | `250937` | **`1251932`** | **`+47` Spell Damage** *(Custom Forever)* | `30s` | **`14 / 45`** | **BiS offensive potion for all Casters, Ret, Enh & Prot Pal** on `<2:30` kills or mana-solved fights. Pop at `0:02–0:05` for a guaranteed 2nd pot at `2:05`! |
| **Major Frenzy Potion** | `250943` | **`1251940`** | **`+80` Melee & Ranged AP** *(Custom Forever)* | `30s` | **`3 / 45`** | **BiS offensive potion for Rogues, Hunters & Non-Rage Melee** (aligned with `Blade Flurry`, `Rapid Fire`, `Bestial Wrath`, `Blackhand's Breadth`). |
| **Major Mender's Potion** | `250949` | **`1251948`** | **`+88` Healing Power** *(Custom Forever)* | `30s` | `0 / 45` | **Burst throughput potion for Healers** on short speed kills where mana is not a constraint (otherwise use `Major Mana Potion`). |
| **Mighty Rage Potion** | `13442` | **`17528`** | **`+45–75` Rage** + **`+60` Strength** (`120` AP + Kings) | `20s` | **`9 / 45`** | **BiS offensive potion for Warriors (`Arms`/`Fury`/`Prot`) & Feral Druids (`Cat`/`Bear`)!** Note: **Feral Cats** pop it for `+60` Str (`+120+` AP with Kings/HotW, immediately buffing dynamic `Rake`/`Rip` ticks!). |
| **Major Mana Potion** | `13444` | **`17531`** | Restores **`1,350–2,250` Mana** *(avg `1,800`; `+20%` w/ `Alchemist's Stone [13503, sp=17619]`)* | Instant | **`16 / 45`** | **Universal Mana Sustain BiS** for Healers, Arcane Mages, Balance Druids, Hunters, and `>2:30` Hybrid fights. |
| **Restored Mana / Healing Potion** | `282013` / `282011` | `1312702` / `1312698` | Restores **`20%` Max Mana** / **`30%` Max Health** *(Custom Forever)* | Instant | `0 / 45` | Scales linearly with giant mana/HP pools (`>9,000` max mana beats `Major Mana Potion`'s `1,800` avg!). |
| **Potion of Elemental Purging** | `250954` | **`1252558`** | **`+105` Spell Damage vs Elementals** *(Custom Forever)* | **`5 min`** | **`1 / 45`** | **Massive BiS on Elemental bosses** (*Bandalar*, *Well of Sorrow*, *Elemental trash*) — beats `Major Spellblasting` (`+47` for `30s`) by **>10× total SP-seconds**! |
| **Potion of Demon Slaying** | `9224` | **`11406`** | **`+180` Melee & Ranged AP vs Demons** *(tuned from Vanilla 265)* | **`5 min`** | `0 / 45` | **Massive BiS on Demon bosses** (*Umbrinoth*, *Torment of the Sayaad*, *Felhounds*). |
| **Potion of Beast Slaying** | `250955` | **`1252559`** | **`+180` Melee & Ranged AP vs Beasts** *(Custom Forever)* | **`5 min`** | `0 / 45` | **Massive BiS on Beast bosses** (*The Wild King*, *Chillhowl*, *Old Gloomlurker*). |
| **Greater Stoneshield Potion** | `13455` | **`17540`** | **`+2,000` Armor** *(NoMods — unaffected by Bear % armor)* | `2 min` | **`2 / 45`** | **Tank Mitigation BiS** on heavy physical bosses (*The Wild King*, *Del'lynar*, *Council*); pre-pot before pull! |
| **Caustic Smog Potion** | `250951` | `1252525` → `1252543` | Ground cloud (`20 yd`, `12s`): **`31–35` Nature/sec** (`~396` AoE/mob, Always Hits) | `12s` | `0 / 45` | Niche AoE trash/multi-mob potion (shares Cat `4` with DPS/Mana potions). |
| **Dragonfire Potion** | `250953` | `1252554` | `12 yd` frontal cone: **`280` Fire + `140` DoT** (`35` / `2s` for `8s`) | `8s` | `0 / 45` | Niche AoE burst potion (shares Cat `4`). |
| **Greater Protection Potions** | `13456–13461` | `17543–17549` | Absorbs `1,950–3,250` school damage (`Fire/Frost/Nature/Shadow/Arcane/Holy`) | `60m` | — | **Always pre-pot `>2 min` before pull** so Cat `4` resets before combat starts! |

### B. Off-GCD Conjured & Runes — Shared Category `1153` (`120s` / `2 min` Cooldown)

Completely **independent** of Potions (Cat `4`) and Explosives (Cat `24`). Pop on cooldown alongside `Major Spellblasting` / `Major Mana`!

| Item | Item ID | Spell `sp=` | Exact Forever Effect | Own CD / Cat CD | Live `#1` Casts (`n=45`) | Notes |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **Dark Rune** | `20520` | **`27869`** | **`+900–1,500` Mana** *(costs `600–1,000` Shadow dmg)* | — / `2m` (`1153`) | **`13 / 45`** | BoE equivalent of Demonic Rune. **Mandatory** for all mana DPS & Healers (use early at `<75%` mana!). |
| **Demonic Rune** | `12662` | **`16666`** | **`+900–1,500` Mana** *(costs `600–1,000` Shadow dmg)* | — / `2m` (`1153`) | **`4 / 45`** | BoP farmable equivalent of Dark Rune; usable inside Feral Cat/Bear Form. |
| **Mana Ruby** | `8008` | **`10058`** | **`+1,000–1,200` Mana** *(zero self-damage, Mage-only)* | — / `2m` (`1153`) | **`6 / 45`** | Mage-only (`Replenish Mana`); shares Cat `1153` with Runes & Healthstones! |
| **Thistle Tea** | `7676` | **`9512`** | **`+100` Energy** *(instant, off-GCD)* | `5m` / `2m` (`1153`) | **`5 / 45`** | **Mandatory for Rogues AND Feral Cat Druids** (usable in Cat Form!). Wait for `<=10–15` Energy so zero Energy caps! |
| **Major Healthstone** | `9421` / `19012` / `19013` | `11732` / `23476` / `23477` | Restores `1,200` / `1,320` / `1,440` Health | — / `2m` (`1153`) | — | Tank/DPS emergency heal; beware sharing `2m` CD with `Dark/Demonic Rune` and `Thistle Tea`! |
| **Night Dragon's Breath** | `11952` | `15701` | Restores `394–456` Health **and** `394–456` Mana | — / `2m` (`1153`) | `0 / 45` | Safe-HP substitute when `Dark Rune` self-damage would risk death. |

### C. Engineering & Non-Engineering Explosives — Shared Category `24` (`60s` / `1 min` Cooldown)

> [!CAUTION]
> **CRITICAL FOREVER BOSS TRAP (`EV-0088`) — STUN EXPLOSIVES DEAL `0` DAMAGE TO RAID BOSSES!**
> In Classic+ Forever (`tools/database/consumable_type_test.go`, `ui/specs/warrior/dps/presets.ts`), **any explosive whose spell carries the Stun mechanic deals ZERO damage to stun-immune targets (all level `63` raid bosses)**!
> - **NEVER throw on Raid Bosses:** `Thorium Grenade [15993 / sp=19769]`, `Dark Iron Bomb [16005 / sp=19784]`, `EZ-Thro Thorium Grenade [260816 / sp=1269330]`, `EZ-Thro Dark Bomb [260817 / sp=1269334]`, `Hi-Explosive Bomb [10562]`, or `The Big One [10586]`! Save stun bombs strictly for **stun-vulnerable trash packs and stunnable boss adds**.
> - **Cast-Time Swing Reset (`SpellFlagDropsQueuedSwing`):** Every `1.0s`-cast dynamite/bomb drops queued melee swings (`Heroic Strike`/`Maul`) and pauses your swing timer. Always throw **immediately after a white melee swing lands** (or while moving out of melee range!).

| Explosive | Item ID | Spell `sp=` | Prof Req | Cast / Range / Radius | Exact Forever Damage | Stun? (Boss Safe?) | Live `#1` Casts (`n=45`) | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :--- |
| **Goblin Sapper Charge** | `10646` | **`13241`** | Eng `205` | **Instant (Off-GCD)** / `10 yd` PBAoE | **`450–750` Fire** *(avg `600`)* + `375–625` self Fire dmg | **No (BOSS SAFE!)** | **`26 / 45` (`57.8%`)** | **#1 Boss & Trash Explosive!** `5m` own CD + `1m` Cat `24` CD. Use **before** Dynamite so Cat `24` doesn't delay Sapper. Usable in Feral Form! |
| **SAF-T Clever Dynamite** | `260814` | **`1269282`** | **NONE!** | `1.0s` / `30 yd` / `5 yd` | **`340–460` Fire** *(avg `400`)* | **No (BOSS SAFE!)** | **`5 / 45`** | **Custom Forever Non-Engineer BiS!** Identical damage to `Dense Dynamite` with **zero Engineering requirement** — EVERY non-engineer should carry stacks! |
| **Dense Dynamite** | `18641` | **`23063`** | Eng `250` | `1.0s` / `30 yd` / `5 yd` | **`340–460` Fire** *(avg `400`)* | **No (BOSS SAFE!)** | **`8 / 45`** | Standard Engineer boss-filler between `5m` Sapper windows (`1m` Cat `24` CD). |
| **Scroll of Greater Cryoblast** | `277499` | **`1302309`** | **Mage Only** *(No Eng!)* | **`0.5s`** / `30 yd` / `5 yd` | **`~432–584` Frost** *(avg `508` at lvl `55+`)* | **No (BOSS SAFE!)** | **`6 / 45`** | **Custom Forever Mage BiS Explosive!** Half the cast time (`0.5s`) and **+27% higher base damage** than `Dense Dynamite`, scales with Frost modifiers! |
| **Holy Hand Grenade of Alterac** | `284868` | **`1317268`** | **NONE!** | `1.0s` / `45 yd` / `3 yd` | **`300–500` Holy** *(avg `400`)* | **No (BOSS SAFE!)** | `0 / 45` | Custom Forever Holy-school boss-safe grenade (scales with Holy modifiers on Paladins; ignores Fire resist/immunity!). |
| **EZ-Thro Grenade** | `260803` | **`1269270`** | **NONE!** | `1.0s` / `45 yd` / `3 yd` | Fire AoE *(non-stun)* | **No (BOSS SAFE!)** | **`1 / 45`** | Budget non-stun grenade (beaten by `SAF-T Clever Dynamite`). |
| **Stratholme Holy Water** | `13180` | `17291` | **NONE!** | Instant / `20 yd` / `10 yd` | `438–562` Holy *(Undead ONLY)* | **No (Undead Boss Safe!)** | `0 / 45` | Off-GCD AoE burst vs Undead bosses/trash (*Gharalis*, *Kathris*). |
| **Thorium Grenade / Dark Iron Bomb** | `15993` / `16005` | `19769` / `19784` | Eng `260` / `285` | `1.0s` / `45 yd` / `3–5 yd` | `300–500` / `225–675` Fire + **`3–4s` Stun** | **YES — `0` DMG ON BOSSES!** | `0 / 45` | **Trash interrupts & stun-vulnerable add packs ONLY!** Never throw on raid bosses. |

---

## 5. Weapon Imbues & Temporary Enchants

### The Forever Triple-Stacking Rule (`sim/core/consumes_imbues.go`)

Every weapon in Classic+ Forever accepts **two independent temporary enchants simultaneously**, and **both stack with `Windfury Totem [sp=10614]`**:

```text
Weapon MH/OH = [Permanent Enchant] + [Slot A: Stone or Oil] + [Slot B: Class Imbue / Poison / Lock Stone / Mage Scroll] + [Raid Aura: Windfury Totem]
```

- **Warriors / Paladins / Feral Druids / Hunters:** Use **Slot A (Stone/Oil)** on MH & OH while receiving **`Windfury Totem`** in full — NEVER leave your MH bare waiting for Windfury!
- **Enhancement Shamans:** Pair **`Windfury Weapon`** (Slot B) **+** **`Elemental Sharpening Stone`** (Slot A) on the **same 2H weapon**!
- **Rogues:** Pair **`Instant Poison VI` / `Deadly Poison V`** (Slot B) **+** **`Elemental Sharpening Stone`** (Slot A) on **BOTH MH and OH** — AND still receive **`Windfury Totem`**!
- **Warlocks:** Pair **`Major Firestone` / `Major Spellstone`** (Slot B) **+** **`Wizard Oil`** (Slot A) on the **same staff/dagger/sword**!
- **Mages:** Pair **`Scroll of Imbue Precision` / `Greater Flame` / `Greater Frost`** (Slot B) **+** **`Wizard Oil`** (Slot A) on the **same staff**!

### A. Slot A — Stones & Oils (`ConsumableTypeImbue`)

| Imbue | Item ID | Cast `sp=` / Equip `sp=` | Temp `ench=` | Weapon Restriction | Exact Forever Stats & Mechanics | Phase 1 Status & Verdict |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Elemental Sharpening Stone** | `18262` | `22756` / **`22755`** | **`2506`** | **ALL Melee Weapons!** *(Axes, Swords, Daggers, Polearms, **Maces, Staves, Fists** — `subMask=42483`!)* | **`+2%` Melee Crit** per stone. **Dual-Hand Rule (`EV-0310`):** Each weapon's copy of `sp=22755` applies to **BOTH MH and OH physical attacks** (`+4%` melee crit when dual-wielding two stones!). Skips magic-defense spells. | **P1 BiS** for [Arms](../classes/warrior-arms.md), [Fury](../classes/warrior-fury.md), [Rogues](../classes/rogue-subtlety.md), [Enhancement](../classes/shaman-enhancement.md), [Retribution](../classes/paladin-retribution.md), [Prot Warrior](../classes/warrior-protection.md). |
| **Dense Sharpening Stone** | `12404` | `16138` | `1643` | Sharp only *(Axe, Sword, Dagger, Polearm)* | **`+8` Flat Weapon Damage** (added directly to weapon min/max). | Slow-MH alternative for high-crit Rogues (`Combat`), melee-weaving [Survival Hunters](../classes/hunter-survival.md), or Feral Polearms. |
| **Dense Weightstone** | `12643` | `16622` | `1703` | Blunt only *(Mace, Staff, Fist)* | **`+8` Flat Weapon Damage** (**scales Feral Cat/Bear paw DPS directly!**). | **BiS for [Feral Cat](../classes/druid-feral.md) & [Guardian Bear](../classes/druid-guardian.md)** wielding Maces/Staves (`3/3` `#1` Feral/Bear staves/maces!), plus blunt Prot Warriors. |
| **Wizard Oil** | `20750` | `25121` | **`2627`** | Any Weapon (`30m`) | **`+24` Spell Damage & `+24` Healing Power** | **Phase 1 Caster BiS (`17/45` `#1` weapons)!** *(ZG `Brilliant Wizard Oil [20749]` is locked in Phase 1!)* |
| **Lesser Mana Oil** | `20747` | `25120` | **`2625`** | Any Weapon (`30m`) | **`+20` Healing Power & `+10` MP5** *(buffed from Vanilla `8` MP5!)* | **Phase 1 Healer BiS (`5/5` `#1` Healers) AND Hunter 2H Stat-Stick BiS (`3/3` `#1` [MM Hunters](../classes/hunter-marksmanship.md))!** *(ZG `Brilliant Mana Oil [20748]` is locked in Phase 1!)* |
| **Shadow Oil *(Post-Nerf)*** | `3824` | `3594` / proc **`350026`** | **`25`** | Any Melee Weapon (`30m`) | `15%` proc on hit, **`10.0s` ICD (`ICDMs: 10000`)**, casts `Shadow Bolt` (`63–72` base at 60, SP-scaling, can crit). | **TRAP for Enhancement & Ret** (`~18` DPS vs `+2%` crit from `Elemental Sharpening Stone`!). **STILL BiS (`3/3` `#1` logs) for [Prot Paladin](../classes/paladin-protection.md)** because Seals double-roll procs + `1.8×` Righteous Fury threat! |
| **Frost Oil** | `3829` | `3595` / proc `350025` | `26` | Any Melee Weapon (`30m`) | `10%` proc on hit, casts `Frostbolt` (`39–43` base + `-40%` slow). | Niche Prot Paladin swap on Shadow-resistant targets. |
| **Brilliant Wizard / Mana Oil** | `20749` / `20748` | `25122` / `25123` | `2628` / `2629` | Any Weapon | `+36` SP + `1%` Spell Crit / `+25` HP + `12` MP5 | **NOT AVAILABLE IN PHASE 1** *(Zul'Gurub / Zandalar Tribe Phase 2+ lock in `ConsumableDenyList` — ignore stale guides recommending them for P1!).* |

### B. Slot B — Stackable Class & Scroll Weapon Imbues (`ConsumableTypeWeaponImbue`)

All items below sit in **Slot B** and stack **alongside** a Slot A Stone or Oil on the **exact same weapon**:

| Class | Imbue Item / Spell | Item ID | Cast `sp=` | Temp `ench=` | Weapon Fit | Exact Forever Effect |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Mage** | **Scroll of Imbue Precision** | `277502` | `1302310` | **`8718`** | **Staff** | **`+14` Crit Rating (`+1.0%` All Crit)** — Wowsims Mage default alongside `Wizard Oil`! |
| **Mage** | **Scroll of Imbue Greater Flame** | `277500` | `1302311` | **`8716`** | **Staff** | **`+20` Fire Spell Damage** — BiS Fire Mage staff imbue alongside `Wizard Oil`! |
| **Mage** | **Scroll of Imbue Greater Frost** | `277501` | `1302312` | **`8717`** | **Staff** | **`+20` Frost Spell Damage** — BiS Frost Mage staff imbue alongside `Wizard Oil`! |
| **Mage** | **Scroll of Imbue Accuracy** | `277494` | `1302306` | `8711` | **Staff** | **`+5` Hit Rating (`+0.5%` Hit)** — Hit-bridge staff imbue. |
| **Mage** | **Scroll of Imbue Baleflame / Balefrost** | `277487` / `277496` | `1302219` / `1302305` | `8706` / `8714` | **Staff** | **`+2` Fire Spell Piercing** / **`+3` Frost Spell Piercing** (single-school only). |
| **Mage** | **Scroll of Imbue Spark / Manablade** | `277489` / `277498` | `1302227` / `1302308` | `8707` / `8715` | **1H Sword** / **Dagger** | `Spark [1307644]`: `10%` when hit (`4s` ICD) refreshes Flame Blast; `Manablade [1308913]`: `20%` on melee hit (`3s` ICD) grants Mana. |
| **Warlock** | **Major Firestone** | `13701` | `17949` | **`1825`** | Any MH Weapon | **`+21` Fire Spell Damage, `+2%` Spell Crit** — **Stacks with `Wizard Oil`!** (`Destro` / `Demo` / `Fire`-heavy BiS). |
| **Warlock** | **Major Spellstone** | `13603` | `1237159` | **`8061`** | Any MH Weapon | **`+21` Shadow Spell Damage, `+2%` Spell Haste** — **Stacks with `Wizard Oil`!** (`Affliction` / `Shadow` BiS). |
| **Rogue** | **Instant Poison VI** | `8928` | `11340` | **`625`** | Any Melee Weapon | Nature proc `[sp=11337]` — **Stacks with `Elemental Sharpening Stone` + `Windfury Totem`!** |
| **Rogue** | **Deadly Poison V** | `20844` | `25351` | **`2630`** | Any Melee Weapon | Stacking Nature DoT `[sp=25349]` — **Stacks with `Elemental Sharpening Stone` + `Windfury Totem`!** |
| **Shaman** | **Windfury / Flametongue / Frostbrand / Rockbiter** | *(Class Spell)* | `16362` / `16342` / `16356` / `16316` | *(Class Slot)* | MH Weapon (`60m`) | **Stacks with `Elemental Sharpening Stone` or `Wizard Oil`!** (`Windfury Weapon` + `Elemental Sharpening Stone` is mandatory for [Enhancement](../classes/shaman-enhancement.md)). |

---

## 6. Slot-by-Slot Classic+ Forever Permanent Enchants Encyclopedia

Classic+ Forever adds **new Enchanting recipes** (notably **Necklace**, **Off-Hand Frill**, **2H `+65` SP**, **Bracer `+16` SP / `+9` Agi / `+9` Def**, **Gloves `+20` Holy/Arcane/Nature SP** in Phase 1, **Weapon `Revelation`/`Insight`/`Recovery`**, **Boots `+8%` Speed**, **SAF-T `+2%` Ranged Crit Scope**), **reworked Vanilla enchants** (`Arcanum of Rapidity` and `Gloves - Minor Haste` now give **`+1%` ALL Haste**, `Gloves Greater Agi/Str` buffed to **`+10`**, `Cloak Agility` buffed to **`+5`**, `Minor Speed` nerfed to **`+4%`**!), and **Leatherworking Armor Kits** (`Mystic Rugged`, `Forceful Rugged`, `Wild Leather`) usable across **Chest, Hands, Legs, and Feet**.

### A. Phase 1 Available Permanent Enchants (Verified Against `db.json` & `#1` Logs)

| Slot | Enchant Name | `ench=` | Cast `sp=` / `item=` | Exact Forever Stats / Effect | Live `#1` Logs (`n=45`) | Best Specs & Critical Forever Notes |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| **Head** | **Arcanum of Rapidity** | **`2543`** | `sp=22841` (`18329`) | **`+1%` Melee, Ranged & Spell Haste!** | `9` | **Reworked in Forever!** Grants **ALL Haste** (cast speed too!) — BiS for [Warriors](../classes/warrior-arms.md), [Ret](../classes/paladin-retribution.md), [Enhancement](../classes/shaman-enhancement.md), [Elemental](../classes/shaman-elemental.md), and Haste-scaling [Balance Druids](../classes/druid-balance.md) (`defaults.siml`). |
| **Head** | **Arcanum of Focus** | **`2544`** | `sp=22843` (`18330`) | **`+8` Spell Damage & `+8` Healing Power** | **`18`** | **Live `#1` Caster & Healer Standard** ([Mages](../classes/mage-fire.md), [Warlocks](../classes/warlock-affliction.md), [Shadow/Holy Priests](../classes/priest-shadow.md), [Balance](../classes/druid-balance.md)). |
| **Head** | **Lesser Arcane Amalgamation (Agi / Str / Spi / Sta / HP)** | `1508` / `1506` / `1510` / `1507` / `1503` | `11647` / `11645` / `11649` / `11646` / `11642` | `+8` Agi / `+8` Str / `+8` Spi / `+8` Sta / `+150` Health | `7` / `3` / `2` / `2` / `1` | `+8` Agi (`1508`) is BiS for [Feral Cat](../classes/druid-feral.md), [Hunters](../classes/hunter-marksmanship.md), [Rogues](../classes/rogue-subtlety.md); `+8` Spi (`1510`) for [Resto Druid](../classes/druid-restoration.md); `+8` Sta / `+150` HP for Tanks; `Arcanum of Protection [2545]` = `+1%` Dodge. |
| **Neck** | **Enchant Necklace - Spell Power** *(Custom)* | **`8218`** | `sp=1249057` | **`+6` Spell Damage & `+6` Healing Power** | **`21`** | **Custom Forever Neck Enchant!** BiS for ALL Caster DPS, [Ret](../classes/paladin-retribution.md) & [Prot Paladin](../classes/paladin-protection.md). |
| **Neck** | **Enchant Necklace - Strength** *(Custom)* | **`856`** | `sp=13372` | **`+5` Strength** | **`8`** | BiS for [Arms](../classes/warrior-arms.md), [Fury](../classes/warrior-fury.md), [Prot Warrior](../classes/warrior-protection.md), [Enhancement](../classes/shaman-enhancement.md), Str-Bears. |
| **Neck** | **Enchant Necklace - Agility** *(Custom)* | **`904`** | `sp=13365` | **`+5` Agility** | **`8`** | BiS for [Rogues](../classes/rogue-subtlety.md), [Hunters](../classes/hunter-marksmanship.md), [Feral Cat](../classes/druid-feral.md), [Guardian Bear](../classes/druid-guardian.md). |
| **Neck** | **Enchant Necklace - Healing Power** *(Custom)* | **`8219`** | `sp=1249058` | **`+11` Healing Power, `+4` Spell Damage** | **`5`** | BiS for ALL Healers ([Priest](../classes/priest-holy.md), [Resto Druid](../classes/druid-restoration.md), [Resto Shaman](../classes/shaman-restoration.md), [Holy Paladin](../classes/paladin-holy.md)). |
| **Neck** | **Enchant Necklace - Deflection** *(Custom)* | **`925`** | `sp=13930` | **`+5` Defense Rating** | `1` | Defensive mitigation swap for progression Tanks. |
| **Shoulder** | **Nature / Fire / Chromatic Mantle of the Dawn** | `2486` / `2483` / `2488` | `18172` / `18169` / `18182` | `+5` Nature Res / `+5` Fire Res / `+5` All Res | `13` / `4` / `2` | **Only Phase 1 Shoulder Enchants!** *(ZG `Zandalar Signets` & Naxx `Scourge` are Phase 2+!)* Prefer `+5` Nature Res (`2486`) for Hyjal/Barrow Deeps or `+5` All Res (`2488`). |
| **Back** | **Enchant Cloak - Agility** *(Buffed)* | **`7667`** | `sp=1219587` | **`+5` Agility** *(buffed from Vanilla `+3`!)* | **`20`** | **Universal Physical & Hybrid DPS BiS** (never settle for old `+3` Agi `[849]`). |
| **Back** | **Enchant Cloak - Greater Resistance** | **`1888`** | `sp=19992` | **`+5` All Resistances** | **`13`** | **Phase 1 Caster & Healer BiS** *(Subtlety `-2%` threat `[2621]` is Phase 2+ AQ40!)*. |
| **Back** | **Enchant Cloak - Superior Defense** | `1889` | `sp=20015` | `+70` Bonus Armor *(affected by Bear armor!)* | `1` | Mitigation Tank BiS ([Guardian Bear](../classes/druid-guardian.md), [Prot Warrior](../classes/warrior-protection.md), [Prot Paladin](../classes/paladin-protection.md)). |
| **Chest** | **Enchant Chest - Greater Stats** | **`1891`** | `sp=19988` | **`+4` All Stats** *(Str/Agi/Sta/Int/Spi)* | **`17`** | **BiS for Physical DPS, Hybrids, Resto Druids & All-Rounders.** |
| **Chest** | **Mystic Rugged Armor Kit** *(Custom LW)* | **`8492`** | `sp=1254770` (`252487`) | **`+6` Spell Power, `+6` Healing, `+40` Bonus Armor** | **`12`** | **Phase 1 Caster & Healer Throughput BiS!** Fits Chest, Hands, Legs, or Feet! |
| **Chest** | **Enchant Chest - Major Intellect** *(Buffed)* | **`1893`** | `sp=19991` | **`+10` Intellect** *(reworked from `+100` Mana!)* | `3` | BiS mana-pool option for [Arcane Mage](../classes/mage-arcane.md) & [Holy Paladin](../classes/paladin-holy.md). |
| **Chest** | **Enchant Chest - Major Stamina** *(Buffed)* | **`1892`** | `sp=20026` | **`+10` Stamina** *(reworked from `+100` HP!)* | `3` | Tank EH option (strictly beaten by `Wild Leather Armor Kit [8719]` = `+10` Sta **+ `+4` Defense**!). |
| **Chest** | **Wild Leather Armor Kit** *(Custom LW)* | **`8719`** | `sp=1306907` (`279258`) | **`+10` Stamina, `+4` Defense Rating** | `1` | **Tank Mitigation BiS Kit** (fits Chest, Hands, Legs, or Feet!). |
| **Chest** | **Forceful Rugged Armor Kit** *(Custom LW)* | `8491` | `sp=1254772` (`252488`) | `+10` Melee/Ranged AP, `+40` Bonus Armor | — | Budget Physical DPS kit (Chest/Hands/Legs/Feet); `Rugged Armor Kit [8490]` = `+5` Sta + `+40` Armor. |
| **Chest** | **Absorption / Retricutioner** *(Custom)* | `8220` / `7223` | `1249072` / `435901` | `25%` on hit (`5s` ICD) `50` absorb / `9` melee reflect dmg | — | Niche tanking enchants (`Retricutioner` scales AoE reflect threat on dungeon/trash pulls). |
| **Wrist** | **Enchant Bracer - Greater Spellpower** *(Custom)* | **`7665`** | `sp=1220624` | **`+16` Spell Damage & `+16` Healing Power** | **`20`** | **Custom Forever BiS for ALL Casters, [Ret](../classes/paladin-retribution.md), [Prot Paladin](../classes/paladin-protection.md) & [Enhancement](../classes/shaman-enhancement.md)!** |
| **Wrist** | **Enchant Bracer - Superior Strength** | **`1885`** | `sp=19984` | **`+9` Strength** | **`9`** | BiS for [Warriors](../classes/warrior-arms.md), Str-Bears, physical-leaning [Enhancement](../classes/shaman-enhancement.md). |
| **Wrist** | **Enchant Bracer - Superior Agility** *(Custom)* | **`7656`** | `sp=1248599` | **`+9` Agility** | **`7`** | **Custom Forever BiS** for [Rogues](../classes/rogue-subtlety.md), [Hunters](../classes/hunter-marksmanship.md), [Feral Cat](../classes/druid-feral.md), [Guardian Bear](../classes/druid-guardian.md). |
| **Wrist** | **Enchant Bracer - Healing Power** | **`2566`** | `sp=23796` | **`+24` Healing Power, `+8` Spell Damage** | **`4`** | BiS for ALL Healers (alt: `Superior Spirit [1884]` `+9` Spi, `Superior Intellect [1901]` `+9` Int, `Mana Regen [2565]` `+4` MP5). |
| **Wrist** | **Enchant Bracer - Superior Deflection** *(Custom)* | **`8214`** | `sp=1248665` | **`+9` Defense Rating** | `2` | **Custom Forever Tank BiS** for Defense-capping (alt: `Superior Stamina [1886]` `+9` Sta). |
| **Hands** | **Mystic Rugged Armor Kit** *(Custom LW)* | **`8492`** | `sp=1254770` (`252487`) | **`+6` Spell Power, `+6` Healing, `+40` Bonus Armor** | **`14`** | **Phase 1 BiS for Fire/Frost/Shadow Casters & Healers** *(AQ40 `+20` Fire/Frost/Shadow/Healing gloves are Phase 2+!)*. |
| **Hands** | **Enchant Gloves - Minor Haste** *(Reworked!)* | **`931`** | `sp=13948` | **`+1%` Melee, Ranged & Spell Haste!** | **`9`** | **Reworked to ALL Haste!** Top Phase 1 pick for [Balance](../classes/druid-balance.md), [Arcane](../classes/mage-arcane.md), [Resto Druid](../classes/druid-restoration.md), [Ret](../classes/paladin-retribution.md), [Enhancement](../classes/shaman-enhancement.md), and Haste casters! |
| **Hands** | **Enchant Gloves - Greater Agility** *(Buffed)* | **`8206`** | `sp=20012` | **`+10` Agility** *(buffed from Vanilla `+7`!)* | **`9`** | **Phase 1 BiS** for [Rogues](../classes/rogue-subtlety.md), [Hunters](../classes/hunter-marksmanship.md), [Feral Cat](../classes/druid-feral.md), [Guardian Bear](../classes/druid-guardian.md) *(AQ40 `+15` Agi `[2564]` is Phase 2+!)*. |
| **Hands** | **Enchant Gloves - Superior / Greater Strength** | `2563` / `8207` | `23793` / `20013` | **`+15` Strength** / **`+10` Strength** | `2` / `2` | **`+15` Str (`2563`) is Phase 1 BiS** for [Warriors](../classes/warrior-fury.md), [Enhancement](../classes/shaman-enhancement.md) (`defaults.siml`), and Str-Ret (`+10` Str `8207` is budget alt). |
| **Hands** | **Holy / Arcane / Natural Power** *(Custom P1!)* | **`7646`** / **`7647`** / **`8213`** | `1213622` / `1213626` / `1248645` | **`+20` Holy / `+20` Arcane / `+20` Nature SP** | `1` / `2` / *(sim)* | **AVAILABLE IN PHASE 1** *(sold by Beneris!)* — **Massive P1 BiS** for [Arcane Mage](../classes/mage-arcane.md), [Balance Druid](../classes/druid-balance.md), [Elemental Shaman](../classes/shaman-elemental.md), [Prot](../classes/paladin-protection.md) & [Ret Paladin](../classes/paladin-retribution.md)! |
| **Hands** | **Wild Leather Armor Kit** *(Custom LW)* | **`8719`** | `sp=1306907` (`279258`) | **`+10` Stamina, `+4` Defense Rating** | `2` | Phase 1 Tank mitigation BiS on Gloves *(AQ40 `Threat [2613]` is Phase 2+!)*. |
| **Legs** | **Arcanum of Focus / Rapidity / Voracity** | `2544` / `2543` / `1508` / `1506` | `18330` / `18329` / `11647` / `11645` | `+8` SP / **`+1%` All Haste** / `+8` Agi / `+8` Str | `12` / `8` / `8` / `2` | Same Libram enchants as Head (`Arcanum of Focus [2544]` or `Rapidity [2543]` for Casters/Melee, `+8` Agi `[1508]` for Agi DPS). |
| **Legs** | **Mystic Rugged / Wild Leather Armor Kit** | `8492` / `8719` | `252487` / `279258` | `+6` SP + `+40` Armor / **`+10` Sta, `+4` Def** | `6` / `2` | **`Wild Leather [8719]` is Phase 1 Tank BiS on Legs**; `Mystic Rugged [8492]` is cheap P1 caster fallback until Libram of Focus/Rapidity! |
| **Feet** | **Enchant Boots - Speed** *(Custom Forever!)* | **`8737`** | **`sp=1328947`** | **`+8%` Movement Speed** *(sold by Beneris!)* | **`17`** | **CRITICAL FOREVER TRAP:** Old `Minor Speed [ench=911, sp=13889]` was **NERFED to `+4%`**! Always enchant **`Speed [ench=8737]`** (`+8%`) for full raid movement speed! |
| **Feet** | **Enchant Boots - Greater Agility** | **`1887`** | `sp=13823` | **`+7` Agility** | **`11`** | Static-boss DPS pick for Agi classes or speed-talented specs ([Feral Cat](../classes/druid-feral.md), [Ret](../classes/paladin-retribution.md) with `Pursuit of Justice`, [Hunters](../classes/hunter-marksmanship.md)). |
| **Feet** | **Mystic Rugged / Wild Leather Armor Kit** | `8492` / `8719` | `252487` / `279258` | **`+6` SP, `+40` Armor** / **`+10` Sta, `+4` Def** | `7` / `3` | Static caster/healer DPS (`8492`, or [Holy Paladin](../classes/paladin-holy.md) with `Pursuit of Justice`) and Tank EH (`8719`). |
| **1H Weapon** | **Enchant Weapon - Crusader** | **`1900`** | `sp=20007` (`Holy Strength`) | `1.0` PPM (`EV-0135`): **`+100` Str** (`15s`) + `75–125` heal | **`18`** | **Universal Melee 1H/2H BiS** for Warriors, Rogues (MH/OH), Ret, Prot Pal, and Enh alternative. |
| **1H Weapon** | **Enchant Weapon - Revelation** *(Custom)* | **`8217`** | trigger `1248806` → class buff* | `~8%` base chance (scales down w/ crit): **Next spell `+100%` Crit** (`1` charge) | **`5`** | **Custom Forever Caster Proc BiS** for [Arcane Mage](../classes/mage-arcane.md), [Elemental Shaman](../classes/shaman-elemental.md), [Balance Druid](../classes/druid-balance.md). *Class buff IDs: Mage `1248808`, Priest `1323377`, Lock `1323392`, Druid `1323400`, Hunter `1323410`, Shaman `1323418`, Pal `1323419`.* |
| **1H Weapon** | **Enchant Weapon - Insight** *(Custom)* | **`8216`** | trigger `1248758` → **`1299796`** | `35%` on spell/heal (`45s` ICD): **`+100%` Spirit for `10s`** | **`4`** | **Custom Forever Healer & Arcane Mage Regen BiS** (`#1` [Resto Druid](../classes/druid-restoration.md), [Holy Priest](../classes/priest-holy.md), [Arcane Mage](../classes/mage-arcane.md))! |
| **1H Weapon** | **Enchant Weapon - Spell Power / Healing Power** | `2504` / `2505` | `22747` / `22748` | `+30` SP / `+55` Healing Power (`+19` SP) | `0` / `1` | Static 1H Caster/Healer BiS when wearing MH + Off-Hand (`+30` SP / `+55` HP). |
| **1H Weapon** | **Enchant Weapon - Agility / Strength** | `2564` / `2563` | `23794` / `23793` | `+15` Agility / `+15` Strength | — | Hunter 1H stat sticks (`+15` Agi ×2 = `+30` Agi!) and Rogue OH stat option. |
| **1H Weapon** | **Fiery Weapon / Recovery / Demonslaying** | `803` / `8721` / `912` | `13897` / `1248761` / `13907` | `6.0` PPM `40` Fire / **On Dodge/Parry (`10s` ICD) `5%` Max HP heal** / `1.2` PPM Demon proc | `1` / — / — | `Fiery` (`#1` Prot Pal threat), **`Recovery [8721]`** (custom Forever defensive Tank self-heal!). |
| **2H Weapon** | **Enchant 2H Weapon - Spellblasting** *(Custom)* | **`7662`** | **`sp=1219580`** | **`+65` Spell Damage & `+65` Healing Power** | **`11`** | **Custom Forever 2H Caster & Enhancement BiS!** Beats 1H `+30` SP + OH by huge margin on staves & 2H `Rotcleaver` (`#1` [Balance](../classes/druid-balance.md), [Fire Mage](../classes/mage-fire.md), [Shadow Priest](../classes/priest-shadow.md), [Affliction](../classes/warlock-affliction.md), [Enhancement](../classes/shaman-enhancement.md)). *(Budget: `Mighty Spell Power [8211]` = `+55` SP).* |
| **2H Weapon** | **Enchant 2H Weapon - Mighty Healing Power** *(Custom)* | **`8212`** | `sp=1248636` | **`+100` Healing Power, `+34` Spell Damage** | — | **Custom Forever 2H Healer Staff Throughput BiS** (competes with `Insight [8216]` on mana-intensive kills). |
| **2H Weapon** | **Enchant 2H Weapon - Agility / Strength** | **`2646`** / **`8215`** | `27836` / `1248668` | **`+25` Agility** / **`+25` Strength** *(Custom)* | **`3`** / — | **`+25` Agi (`2646`)** is BiS for 2H [Hunters](../classes/hunter-marksmanship.md); **`+25` Str (`8215`)** is Forever's custom 2H Strength option. |
| **2H Weapon** | **Enchant 2H Weapon - Superior Impact** | **`1896`** | `sp=20030` | **`+9` Flat Weapon Damage** *(scales Feral paw!)* | **`3`** | **Feral Cat & Guardian Bear 2H BiS (`3/3` `#1` logs)** — directly increases Feral paw min/max damage alongside `Dense Weightstone`! |
| **Shield** | **Thorium Shield Spike** | **`1704`** | `sp=16624` (`12645`) | **`20–30` Physical damage every block** *(also logs `sp=1308777`)* | **`5`** | **100% of `#1` [Prot Warriors](../classes/warrior-protection.md) & [Prot Paladins](../classes/paladin-protection.md)!** Massive AoE/ST threat & damage on block-heavy fights. |
| **Shield** | **Enchant Shield - Excellent Stamina** *(Custom)* | **`7663`** | `sp=1219581` | **`+12` Stamina** *(beats old `+9` Sta `[1886]`!)* | — | Pure EH mitigation Tank BiS (from *Dust to Dust* quest). |
| **Shield** | **Enchant Shield - Critical Strike** *(Custom)* | **`7664`** | `sp=1220596` | **`+1%` All Crit** *(Melee, Ranged & Spell)* | *(sim)* | **Custom Forever Caster/Shaman/Paladin Shield BiS** (`defaults.siml` [Elemental Shaman](../classes/shaman-elemental.md) & [Holy Paladin](../classes/paladin-holy.md)). |
| **Off-Hand (Frill)** | **Enchant Off-Hand - Wisdom** *(Custom)* | **`7661`** | `sp=1219579` | **`+6` Intellect, `+5` Spirit** | **`7`** | **Custom Forever Frill Enchant!** Default `#1` pick for [Balance](../classes/druid-balance.md), [Arcane Mage](../classes/mage-arcane.md), [Holy Priest](../classes/priest-holy.md). |
| **Off-Hand (Frill)** | **Superior Intellect / Excellent Spirit** *(Custom)* | **`7659`** / **`7660`** | `1219577` / `1219578` | **`+9` Intellect** / **`+12` Spirit** | `1` / `1` | Pure Int (`Arcane Mage`, `Holy Paladin`) or pure Spirit (`Resto Druid`, `Holy Priest`) Frill BiS (*Dust to Dust* quest). |
| **Ranged** | **SAF-T Ultra Precision Scope** *(Custom)* | **`8720`** | `sp=1310308` (`279272`) | **`+2%` Ranged Crit** | **`3`** | **Custom Forever Hunter BiS (`3/3` `#1` Hunters)!** *(Note: `Biznicks 247x128 Accurascope [2523]` `+3%` Ranged Hit is Phase 2+!)* |
| **Ranged** | **Sniper Scope** | **`664`** | `sp=12460` (`10548`) | **`+7` Ranged Weapon Damage** | `1` | Pull-weapon damage for Warriors/Rogues (and budget Hunters). |

### B. Phase 2+ Locked Enchants (Do NOT Flag as Missing in Phase 1!)

Verify `phase` in `db.json` before flagging raiders for missing late-Vanilla or future custom enchants:

| Slot | Locked Phase 2+ Enchants (`ench=`) | Stats | Source / Lock Reason |
| :--- | :--- | :--- | :--- |
| **Head / Legs** | ZG Class Idols (`Presence of Might [2583]`, `Death's Embrace [2585]`, `Falcon's Call [2586]`, `Presence of Sight [2588]`, `Hoodoo Hex [2589]`, `Prophetic Aura [2590]`, `Animist's Caress [2591]`, etc.) | Class-specific ZG stats | Zul'Gurub (Phase 2+) |
| **Shoulder** | `Zandalar Signet of Might/Mojo/Serenity [2606/2605/2604]`; Naxx `Scourge` Enchants `[2715–2721]` | `+30` AP / `+18` SP / `+33` HP / Scourge stats | Zul'Gurub / Naxxramas (Phase 2+) |
| **Back** | `Enchant Cloak - Subtlety [2621]`, `Dodge [2622]`, `Greater Fire/Nature Res [2619/2620]` | `-2%` Threat / `+1%` Dodge / `+15` Res | AQ40 (Phase 2+) |
| **Chest** | `Enchant Chest - Living Stats [7645]` | `+4` All Stats, `+15` Nature Res | Future Phase Forever |
| **Hands** | `Shadow Power [2614]`, `Frost Power [2615]`, `Fire Power [2616]`, `Healing Power [2617]`, `Threat [2613]`, `Superior Agility [2564]` (`+15` Agi) | `+20` School SP / `+35` HP / `+2%` Threat / `+15` Agi | AQ40 Drops (Phase 2+) *(only `Holy/Arcane/Natural Power` are P1!)* |
| **Weapon / Shield** | `Grand Crusader [7940]` (`+120` Str proc), `Grand Inquisitor [7943]` (2H `+200` Str proc), `Grand Sorcerer [7942]` (`+70` SP + `400` mana), `Grand Arcanist [7941]` (2H `+140` SP + `400` mana), `Shield - Law of Nature [7603]` (`+55` HP / `+30` SP) | Tier-2+ custom proc enchants | Future Phase Forever |
| **Ranged** | `Biznicks 247x128 Accurascope [2523]` | `+3%` Ranged Hit | Molten Core / Phase 2+ |

---

## 7. Quick-Reference Warcraft Logs Audit Checklist

When reviewing any Classic+ Forever raid report (`forever.warcraftlogs.com`), run these **8 instant ID-verified checks**:

1. **Flask Verification (Exact `sp=`):** Confirm every raider holds `17628` (`Supreme Power`), `17627` (`Distilled Wisdom`), `17626` (`Titans`), `1293740` (`Natural Accuracy`), `1293741` (`Natural Aggression`), `1293742` (`Natural Precision`), or `1293743` (`Natural Swiftness` — misnamed `"Accuracy"` in WCL!). Flag casters wearing Natural Flasks (`-120+` SP loss vs `Supreme Power`).
2. **Stat `Well Fed` Verification (Ignore `1243969`):** Verify presence of an actual stat ID (`1249520` SP, `1248420` Agi, `1248422` Str, `1249927` HP, `1249523` Crit, `1248421` Int, `1249926` Spi, `1248406`/`25661` Sta, `1249519` AP, `1319310` Armor). Having ONLY `Well Fed XP Boost [sp=1243969]` = **missing stat food**!
3. **Melee & Hybrid `Dragonbreath Chili` Check:** Flag any melee DPS, melee tank, Ret Paladin, or Enhancement Shaman lacking `Dragonbreath Chili [sp=15852 / 15851]` on bosses and cleave pulls.
4. **Elixir Stack & Overwrite Check:** Verify Casters stack `Greater Arcane [17539]` **+** School SP (`11474`/`1250972`/`1310077`/`21920`/`7844`) **+** one Crit Elixir (`17538` Mongoose / `1250940` Owl / `1250981` Whale); verify Healers run `Greater Cleric's [1250926]` **+** `Greater Mageblood [1250948]`; verify Physical DPS run `Mongoose [17538]` **+** `Juju Power [16323]` **+** `Juju Might [16329]` (or `Firewater [17038]`) **+** `Elixir of Minor Force [1245249]`.
5. **Potion + Rune + Explosive Triple-Cooldown Discipline:** On any boss `>60s`, flag zero casts across **Cat `4`** (`Major Spellblasting [1251932]`, `Major Frenzy [1251940]`, `Mighty Rage [17528]`, `Major Mana [17531]`, or 5m Slaying/Purging potions), **Cat `1153`** (`Dark/Demonic Rune [27869/16666]`, `Mana Ruby [10058]`, `Thistle Tea [9512]`), and **Cat `24`** (`Goblin Sapper [13241]`, `SAF-T Clever Dynamite [1269282]`, `Dense Dynamite [23063]`, Mage `Greater Cryoblast [1302309]`). Flag `Thorium Grenade [19769]` / `Dark Iron Bomb [19784]` thrown on stun-immune raid bosses!
6. **Weapon Imbue Slot A + Slot B Check:** Flag bare weapons under `Windfury Totem` (`Windfury` stacks with everything!). Flag post-nerf `Shadow Oil [sp=350026]` on Enhancement Shamans and Ret Paladins (tell them to swap to `Elemental Sharpening Stone [ench=2506]`). Verify Rogues stack Poisons + `Elemental Sharpening Stone`, Warlocks stack `Wizard Oil` + `Firestone/Spellstone`, Mages stack `Wizard Oil` + `Scroll of Imbue` (`Precision`/`Greater Flame`/`Greater Frost`), and Healers/Hunters run `Lesser Mana Oil [ench=2625]`.
7. **Forever Custom Enchant Audit:** Flag missing **Neck** enchants (`8218`/`8219`/`856`/`904`/`925`), missing **Off-Hand Frill** enchants (`7661`/`7659`/`7660`), outdated **`Minor Speed [ench=911]` (`+4%`)** instead of **`Speed [ench=8737]` (`+8%`)**, missing Phase 1 **`Gloves Holy/Arcane/Natural Power [7646/7647/8213]`** or **`Mystic Rugged Armor Kit [8492]`** / **`Minor Haste [931]`**, and bare Tank shields lacking **`Thorium Shield Spike [1704]`**!
8. **Zero False Positives on Phase 2+ Items:** Never flag P1 raiders for lacking `Brilliant Wizard/Mana Oil`, ZG Head/Legs/Shoulder enchants, AQ40 Fire/Frost/Shadow/Healing/Threat/Agi+15 glove enchants, or `Biznicks Accurascope`.

---

*Related Wiki Pages:* [Wiki Index](../index.md) · [Forever Global Mechanics](./forever-global-mechanics.md) · [Hyjal Summit](../bosses/hyjal-summit.md) · [The Barrow Deeps](../bosses/barrow-deeps.md) · [Weekly Meta (`2026-12-30`)](../meta/2026-12-30-weekly-meta.md)
