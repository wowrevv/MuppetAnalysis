# Subtlety Rogue — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 Meta:** `2026-12-30` (Hyjal Summit 20m & The Barrow Deeps 10m)
> **APLs:** [default.apl.json](../apls/rogue/dps/default.apl.json)
> **Cross-Links:** [Combat Rogue](./rogue-combat.md) · [Assassination Rogue](./rogue-assassination.md) · [Global Mechanics & Racials](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit (3002)](../bosses/hyjal-summit.md) · [The Barrow Deeps (3003)](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Subtlety Rogue (`Death Mark` / `Boot Knife` bleed-funnel) is the **uncontested #1 Rogue specialization** and one of the two strongest DPS specs in Classic+ Forever Phase 1:

- **#1 Overall DPS in The Barrow Deeps (10m):** `1,192.9` avg Top-20 median (`1,300.6` avg `#1`), beating #2 Fury Warrior (`1,141.1`) by **`+51.8 DPS`**, [Assassination Rogue](./rogue-assassination.md) (`1,074.5`) by **`+118.4 DPS`**, and [Combat Rogue](./rogue-combat.md) (`1,002.3`) by **`+190.6 DPS`**.
- **#2 Overall DPS in Hyjal Summit (20m):** `1,229.5` avg Top-20 median (`1,296.4` avg `#1`) — trailing #1 Fury Warrior (`1,230.0`) by just **`0.5 DPS`**, while crushing Assassination (`1,098.0`, **`+131.5 DPS`**) and Combat (`1,059.1`, **`+170.4 DPS`**).
- **#1 Overall Across ALL 23 DPS Specs on 12 of 22 Phase 1 Bosses** (`8/13` Hyjal Summit bosses + `4/9` Barrow Deeps bosses), outperforming Combat on **`22 / 22` bosses (100%)** and Assassination on **`21 / 22` bosses (95.5%)** — trailing Assassination only on `Well of Sorrow` (`1,713.9` vs. `1,926.4` median).

**Why Subtlety Is #1 Among Rogues:**
1. **`Death Mark [sp=1325758]` Double-Dips Armor-Ignoring Bleeds:** Because `Hemorrhage [sp=16511]` (`+40%` Garrote/Rupture), `Serrated Blades [sp=14171]` (`+30%` Rupture + `9%` Armor Ignore), `Opportunity [sp=14057]` (`+20%` Garrote), and `Blood Splatter [sp=1329256]` (`+6s` Rupture, `+9s` Garrote) supercharge bleed ticks that **ignore armor AND can critically strike**, feeding those ticks into `Death Mark` at **`2×` storage rate (`144%` at 5 CP with 3/3 `Coup de Grace`)** turns `Death Mark` alone into **`25.2%–26.5%` of total DPS (`344–377 DPS`)** on a `10s` cooldown.
2. **Hyper-Efficient Energy & Combo-Point Economy:** Smooth `10 Energy/sec` regen + `Shank [sp=1329549]` (`+20` net Energy + `2` CP + `-10` finisher cost every `10s` via `5/5 Boot Knife [sp=1329286]`) + `30`-Energy `Hemorrhage` (`2/2 Efficient Strikes`) + `30`-Energy `2`-CP `Garrote` (`2/2 Dirty Deeds` + `3/3 Initiative`) + **zero `Slice and Dice` casts** lets Subtlety spend every single GCD and Combo Point on damage finishers (`Death Mark` + `Rupture`).
3. **Resilience to Boss Armor & Downtime:** With world buffs removed and `Faerie Fire` / `Curse of Recklessness` no longer stacking armor shred, bosses retain high armor — punishing pure physical white/builder specs while Subtlety's armor-ignoring Bleeds + `Death Mark` payout (which ignores armor on detonation) + AP-scaling Poisons maintain massive throughput even through movement/downtime (e.g., `#1` overall on `Sonya Darkhallow`, `Del'lynar Songwood`, `Time-Lost Battalion`, and `Tracker Stillwind`).

### Major Classic+ Forever Discrepancies (Guide vs. Sim vs. Live Top-20)

| Topic | Wowhead Forever Guide (`1.60.1`) | Wowsims Forever (`3fd7059`) | Live Top-20 Meta (`2026-12-30`) | Analyst Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **`Hemo Seal Fate` (`28/2/21`) Viability** | Pitches `Deep Sub (12/8/31)` and `Hemo Seal Fate (28/2/21)` as *"2 predominant talent builds"*, recommending Hemo SF for target swaps/trash. | Includes `PRESET_BUILD_HEMO_SF` (`28/2/21`) alongside `PRESET_BUILD_SUB_HEMO`. | **`0 / 440 (0.0%)`** Top-20 parses run `Hemo Seal Fate`! **`100%`** run `31+` Subtlety (`Death Mark + Boot Knife`). | **Flag `Hemo Seal Fate` as obsolete** for raid bosses — even on cleave/swap fights (`Bandalar`, `Council`, `Ala'ro`, `Sayaad`), `Death Mark` dominates. |
| **`Slice and Dice [sp=6774]` Usage** | **Internally contradictory:** `overview` & `abilities` tabs instruct *"juggling 3 finishers ... maintain ~100% SnD uptime"*, while `rotation` tab says *"completely disregard Slice and Dice"*. | `PRESET_BUILD_SUB_HEMO_BIS` & `default.apl.json` both set **`Use Slice and Dice = false`** (`TALENTS_SUB_NO_SLICE`). | **BOTH `#1` deep dives (`Bandalar` `1,419.3` & `Wild King` `1,362.9`) cast `0` Slice and Dice!** (`Wild King` `#1` only took `2/3 Imp SnD` as Tier 2 Assassination filler to reach Tier 3.) | **NEVER cast `Slice and Dice` in Deep Sub.** Every CP/Energy spent on SnD steals `Death Mark` / `Rupture` value; flag SnD casts in Deep Sub logs! |
| **Talent Split (`12/8/31` vs `13/7/31` vs `14/6/31`)** | Only shows `12/8/31` (`1/2 Lethality`, `3/3 Precision`). | `SUB_NO_SLICE` preset is **`13/7/31`** (`2/2 Lethality`, `2/3 Precision`); `SUB_WITH_SLICE` is `14/6/31`; `TestRogue` default is `12/8/31`. | **`12/8/31`: `241/440 (54.8%)`** (`9/22` `#1`s) · **`13/7/31`: `165/440 (37.5%)`** (**`11/22` `#1`s**, incl. both deep dives!) · `14/6/31`: `28/440 (6.4%)` (`2/22` `#1`s). | **Both `12/8/31` and `13/7/31` are S-tier.** Take `12/8/31` (`3/3 Precision`) until comfortably past 8% ability hit + strong poison hit; shift to `13/7/31` (`2/2 Lethality`) as gear hit rises. |
| **Weapon Enchants** | Raid BiS tab recommends `Crusader [20034]` MH + `+15 Agility [23800]` OH (Pre-Raid BiS uses dual Crusader). | `hemo.gear.json` uses `Crusader [1900]` MH + `+15 Agility [2564]` OH. | **BOTH `#1` Bandalar AND `#1` Wild King run Dual `Crusader [ench=1900]`** (`Holy Strength [sp=20007]` `59.5%` and `55.8%` uptime!). | **Dual `Crusader [ench=1900]` wins in live raids.** `+100 Str` (`110 AP` w/ Kings, double-proccable off fast OH + `Shank`) scales Garrote, Rupture, Hemo, AND Death Mark's cap & payout. |
| **Poison Hand Assignment** | **Internally contradictory:** `rotation` tab says *"Instant Poison MH, Deadly Poison OH"*; `enchants-consumables` tab says *"MH Deadly Poison IV, OH Instant Poison VI"*. | `PRESET_BUILD_SUB_HEMO_BIS` sets **`Deadly Poison IV` MH + `Instant Poison VI` OH** (`DP_MH_Settings`). | `#1` Bandalar ran **both `Deadly Poison IV [11354]` + `Instant Poison VI [11337]`** (`81.6%` DP uptime, 24 IP hits); `#1` Wild King ran **Dual `Deadly Poison IV`** (`98.0%` DP uptime, 0 IP hits). | **Standard:** `Deadly Poison IV` MH (slow `2.6–2.9s` + Hemo/GS/WF procs) + `Instant Poison VI` OH (fast `1.5s` + Shank). Swap hands only if DP stacks drop; never omit OH poison. |
| **Natural Raid Flask** | Lists `Flask of Natural Precision` (`+2%` Exp) first, then `Aggression` (`+2%` Crit), `Accuracy` (`+2%` Hit), `Swiftness` (`+2%` Haste). | UI `DefaultConsumables` defaults to `Natural Precision [274275]`; `rogue_test.go` uses **`Natural Aggression [274274]`**. | `#1` Bandalar ran **`Flask of Natural Aggression [sp=1293741]` (`+2%` Crit)**! | **Audit for `Natural Aggression [sp=1293741]` OR `Natural Precision [sp=1293742]`** (below 6.5% Exp cap). `+2%` Crit uniquely inflates **Death Mark's cap (`$mcrit`)** + bleed crits! |
| **Trinket Meta** | Lists `Wyrmthalak + Maelstrom` as BiS and marks `Royal Seal`, `Vilebranch`, `Guard Captain`, `Eranikus`, `BHB`, `Wild God's Favor`, `Seal of the Dawn` as *"Optional"*; **omits `Battle Chicken [10725]`**. | `hemo.gear.json` wears `Wyrmthalak [22321]` + `Rune of the Guard Captain [19120]`. | Hyjal Top-20 (`n=260`): `Wyrmthalak` `45.4%`, **`Royal Seal [18465]` `43.5%`**, **`Vilebranch [270275]` + `Guard Captain [19120]` `50.8%` combined**, **`Seal of the Dawn [13209]` `40/40 (100%)`** on Undead, **`Eranikus [10455]` `13/20 (65%)`** on Bandalar, **`Battle Chicken [10725]`** won `#1` Wild King! | **Trinket swapping by boss creature type / zone tag is mandatory.** Never grade a Hyjal Rogue solely against `Wyrmthalak + Maelstrom`! |
| **Opener Stealth** | Gives both Stealth and No-Stealth openers. | `default.apl.json` sets `Start In Stealth = false` (sim baseline). | **BOTH `#1` Bandalar (`3` Stealth uses) AND `#1` Wild King (`2` Stealth uses) open from `Stealth [sp=1787]` + `Premeditation` → `Garrote`!** | **Always open from Stealth** on every boss where you can reach melee range on pull without delaying auto-attacks, saving `Ghostly Strike` for your 2nd Garrote! |

---

### Core Engine Mechanics & Forever Changes (Verified from `wowsims/forever` Go Code & `EV-*` Logs)

1. **Smooth Energy Regeneration (`sim/core/energy.go`) & Combo Point Retention:**
   - Vanilla's 2-second `+20` Energy pulse is **replaced with WotLK-style smooth regen**: `EnergyTickDuration = 100ms`, `EnergyPerTick = 1` (**`10.0 Energy/sec`**). Haste does **not** increase Energy regeneration.
   - **Combo Points persist on your previous target** when switching targets (e.g., tabbing to `Kick [sp=1766]` a caster), **until** you generate a Combo Point on a new target.
   - **Weapons & Weapon Imbue Triple-Stacking:** Rogues can wield **Axes** (`Deathbringer [item=17068]` is Phase 1 BiS MH!). **Poisons, Sharpening Stones/Weightstones, AND `Windfury Totem [sp=10614]` ALL STACK SIMULTANEOUSLY** (`poisons.go`).
   - **Poisons Scale with AP & Crit:** Both `Instant Poison VI [sp=11337]` (`20%` proc, `EV-0087`) and `Deadly Poison IV [sp=11354]` (`30%` proc, stacks to 5, `12s` dur) scale with Melee AP (`EV-0086`) and can critically strike at the `150%` spell crit multiplier (scaling off secondary Crit + `Malice [sp=14138]`, **not** Agility!).
   - **Bleed Ticks Can Critically Strike:** Both `Garrote [sp=11290]` and `Rupture [sp=11275]` roll `TickOutcome(dot)` melee crit on every periodic tick (verified in `#1` Bandalar: `36.1%` Garrote crit / `29.4%` Rupture crit; `#1` Wild King: `43.1%` Garrote crit / `37.0%` Rupture crit!).
   - **`Elemental Sharpening Stone [item=18262 / ench=2506]` Dual-Hand Bug/Feature (`EV-0310`):** Each `Elemental Sharpening Stone` adds **`+2%` Melee Crit to your character sheet (`$mcrit`) regardless of which hand carries it** — equipping stones on **both MH and OH grants `+4%` sheet Melee Crit**, which directly raises `Death Mark`'s damage cap! (Does not affect spell/poison crit.)

2. **Exact `Death Mark` Storage & Cap Formula (`sim/rogue/death_mark.go`, `EV-0192`):**
   - **Spell:** `Death Mark` (Talent `[sp=1316709]`, Rank 4 `[sp=1325758]`), `25` Energy (`20` w/ 5pc Grimstitch, `15` w/ Boot Knife, **`10` w/ 5pc Grimstitch + Boot Knife**), `10s` CD, `20`-yd range, `1.0s` GCD.
   - **Duration & Detonation:** Detonates **exactly `6.0s` (`5.98–6.02s`)** after landing as a single periodic tick. **If the target dies before `6.0s`, ALL stored damage is lost!** The payout **never crits** (`0%`), **ignores armor and damage modifiers** (`SpellFlagIgnoreModifiers | SpellFlagIgnoreResists`, because stored hits are already post-armor/post-modifier), and **cannot be refreshed early**.
   - **What Feeds `Death Mark` (`EV-0192`):**
     ```text
     Storage Rate (Normal Physical) = 12% × ComboPoints × CoupDeGraceMult
     Storage Rate (Garrote/Rupture) = 24% × ComboPoints × CoupDeGraceMult
       -> At 5 CP + 3/3 Coup de Grace (1.20×): 72% of Physical hits, 144% of Garrote & Rupture ticks!
       -> At 4 CP + 3/3 Coup de Grace (1.20×): 57.6% of Physical hits, 115.2% of Garrote & Rupture ticks!
     ```
     - **STORED:** White MH/OH swings, `Hemorrhage`, `Ghostly Strike`, `Shank`, `Eviscerate` (`1×`), and **`Garrote` + `Rupture` ticks (`2×`!)**.
     - **NOT STORED:** `Instant Poison`, `Deadly Poison`, `Flame Lash` (`Heart of Wyrmthalak`), `Lightning Strike` (`Maelstrom`), `Dragonbreath Chili`, `Touch of the Grave`, `SAF-T Dynamite` / `Sapper`, and **`Windfury Totem [sp=10610]` extra swings** (`buffs.IsWindfuryTotemStrike(spell)` excluded!).
   - **Damage Cap Formula (`death_mark.go`):**
     ```text
     Cap = ((156 + 245 × CP + 0.04 × CP × AP) × (1 + SheetMeleeCrit / 100)) × CoupDeGraceMult × 1.5
     ```
     - At `5` CP, `3/3 Coup de Grace` (`1.20×`), `1,400 AP`, and `45%` sheet melee crit (including dual `Elemental Sharpening Stone`!):
       `((156 + 1,225 + 280) × 1.45) × 1.20 × 1.5 = 4,335` max detonation!
     - Because `SheetMeleeCrit` directly multiplies the cap, **Agility, Crit rating, `Flask of Natural Aggression (+2% Crit)`, dual `Elemental Sharpening Stone (+4% Crit)`, `Elune's Light (+10% Crit)`, and `3pc Eskhandar (+2% Crit at night)`** all raise `Death Mark`'s ceiling!

3. **Key Custom & Reworked Forever Abilities & Talents (Verified from `sim/rogue/` & `spells_auto_gen.go`):**

| Ability / Talent | Spell ID(s) | Exact Forever Mechanics & Scaling (`wowsims/forever`) |
| :--- | :---: | :--- |
| **`Death Mark` (R4)** *(New Sub Tier 7)* | `[sp=1316709]` (tal) / `[sp=1325758]` (R4) | `25` Energy (`-5` w/ 5pc T1, `-10` w/ Boot Knife), `10s` CD, `6s` detonation. Stores `12%/CP` Physical (`24%/CP` Garrote/Rupture) × `Coup de Grace`. Ignored armor on pop; lost if target dies `<6s`. |
| **`Shank` (R2)** *(New Baseline)* | `[sp=1329283]` (R1) / `[sp=1329549]` (R2) | `5` Energy, `10s` CD, `1.0s` GCD. Instant **OH strike** for `50%` OH weapon damage (**cannot miss/dodge/parry** — `OutcomeMeleeSpecialCritOnly`), **returns `25` Energy (`+20` net Energy)**. **Procs `Windfury Totem` using your MAIN-HAND weapon (`EV-0230`)!** Reset by `Preparation` (`EV-0269`)! |
| **`Boot Knife`** *(New Sub Tier 6)* | `[sp=1329286]` (tal) / `[sp=1329285]` (buff) | 5/5 gives `Shank` a **`100%` chance** (`20/40/60/80/100%`) to add **`+2` Combo Points** AND apply a `10s` buff reducing your next finisher's Energy cost by **`-10` Energy**. Charge is consumed on cast completion even if the finisher is avoided (`EV-0263`). |
| **`Poised`** *(New Baseline)* | `[sp=1328825]` (pas) / `[sp=1328826]` (buff) | While out of combat at maximum Energy, reduces the Energy cost of your next ability by **`-10` Energy** (1 charge; consumed on cast completion). Always active on pull! |
| **`Hemorrhage`** *(Reworked Sub Tier 5)* | `[sp=16511]` | `35` Energy (**`30` Energy** with `2/2 Efficient Strikes`), `1` CP. Deals **`145%` normalized MH weapon dmg** (`210%` w/ Dagger). Applies `15s` personal debuff increasing **your `Garrote` and `Rupture` damage by `+40%`** (Vanilla ally flat-charge debuff removed). |
| **`Ghostly Strike`** *(Reworked Sub Tier 4)* | `[sp=14278]` (hit) / `[sp=1329326]` (buff) | `40` Energy, `20s` CD, `1` CP. Deals **`125%` normalized MH weapon dmg** (`180%` w/ Dagger), grants `+15%` Dodge for `7s`, AND triggers **`[sp=1329326]` (`7s` buff)** allowing your next **`Garrote` or `Ambush` to be cast out of Stealth!** Grants no buff if avoided (`talents_subtlety.go`). |
| **`Garrote` (R6)** *(Buffed AP + Crits)* | `[sp=703]` / `[sp=11290]` (R6) | Base `50` Energy (**`30` Energy** w/ `2/2 Dirty Deeds`), `18s` base (**`27s` = `9` ticks × `3s` w/ `Blood Splatter`**!), **`2` CP** (`1` base + `1` from `3/3 Initiative`). `109` base + **`0.0345 × AP` per tick** (`0.0291 × 1.185`, `EV-0086`). **Ticks can crit!** No behind-target requirement w/ `Dirty Deeds`. |
| **`Rupture` (R6)** *(Buffed AP + Crits)* | `[sp=1943]` / `[sp=11275]` (R6) | `25` Energy (`15` w/ Boot Knife). Base `6s + 2s/CP` (**`20s` at 4 CP, `22s` at 5 CP w/ `Blood Splatter`** — `2s` tick period). At 3–5 CP, scales at **`0.03525 × AP` per tick** (`0.03 × 1.175`, `EV-0086`), boosted `+30%` by `Serrated Blades` & `+40%` by `Hemorrhage`. **Ticks can crit!** |
| **`Blood Splatter`** *(New Assa Tier 3)* | `[sp=1329256]` | 1/1 adds **`+6s` (`+3` ticks) to `Rupture`** AND **`+9s` (`+3` ticks) to `Garrote`** (`spells_auto_gen.go`, verified in `#1` Bandalar: `9` ticks/cast = `27s` Garrote!). Mandatory 1-point talent. |
| **`Coup de Grace`** *(Reworked Combat Tier 1)* | `[sp=14162]` | 3/3 adds **`+7% / +13% / +20%`** to `Eviscerate` damage AND **`+7% / +13% / +20%` to BOTH `Death Mark`'s storage rate AND damage cap!** Mandatory 3/3. |
| **`Efficient Strikes`** *(Reworked Combat Tier 1)* | `[sp=13732]` | 2/2 reduces Energy cost of `Sinister Strike` **and `Hemorrhage`** by **`-3 / -5` Energy** (`35 → 30`). Mandatory 2/2. |
| **`Precision`** *(Buffed Combat Tier 2)* | `[sp=13705]` | 3/3 adds **`+1% / +2% / +3%` Melee Hit AND `+1% / +2% / +3%` Spell (Poison) Hit**. |
| **`Lethality`** *(Compressed Assa Tier 3)* | `[sp=14128]` | Compressed to 2 points: **`+10% / +20%` crit damage bonus** (`200% → 220%`) on `Hemorrhage`, `Ghostly Strike`, `Sinister Strike`, `Backstab`, `Mutilate`, `Gouge`. |
| **`Serrated Blades`** *(Reworked Sub Tier 3)* | `[sp=14171]` | 3/3 grants flat **`3% / 6% / 9%` Armor Ignore** AND **`+10% / +20% / +30%` `Rupture` damage**. |
| **`Initiative`** *(Buffed Sub Tier 3)* | `[sp=13976]` | 3/3 gives **`100%` chance** (`33/66/100%`, up from 75% in Vanilla!) to grant `+1` extra CP on `Garrote`, `Ambush`, or `Cheap Shot`. |
| **`Premeditation`** *(Reworked Sub Tier 3)* | `[sp=14183]` | **No longer requires Stealth**, `2m` CD, **off-GCD**, adds **`2` CP** to target with a `20s` window (up from `10s`). Reset by `Preparation`. |
| **`Preparation`** *(Buffed Sub Tier 5)* | `[sp=14185]` | `10m` CD, `1.0s` GCD. Resets cooldowns of **`Shank` (`EV-0269`)**, `Premeditation`, `Vanish`, `Ghostly Strike`, `Sprint`, `Evasion`. |
| **`Dirty Deeds`** *(Buffed Sub Tier 2)* | `[sp=14082]` | 2/2 cuts `Garrote` & `Cheap Shot` cost by **`-10 / -20` Energy** AND **removes the positional (behind-target) requirement from `Garrote`**. |
| **`Elusiveness`** *(Sub Tier 4)* | `[sp=13981]` | 2/2 cuts `Vanish` (and `Blind`/`Evasion`) CD by `-45s / -90s` (`5m → 3.5m` Vanish). |
| **`Poisons`** *(AP Scaling + Crit)* | `DP IV [sp=11354]` / `IP VI [sp=11337]` | `DP IV`: `24 + 0.01187 × AP` per tick per stack (`EV-0086`, 5 stacks = `~229–235` avg tick). `IP VI`: `106 + 0.01205 × AP` per hit (`~160` avg hit). Both crit at `150%`. |

### Best Races for Subtlety Rogue ([Full Racial Breakdown](../mechanics/forever-global-mechanics.md))

Weapon-skill racials (`Human` Sword/Mace, `Orc` Axe) were **removed** in Classic+ Forever, making races closely balanced (`~1–2%` spread):
- **Alliance #1 — Night Elf:** `Elune's Light [sp=1259799]` (`+10%` Crit for `15s`, `3m` CD, **off-GCD**, usable in Stealth!) is uniquely explosive for Subtlety because **`+10%` sheet Crit directly inflates `Death Mark`'s cap** AND crits `Garrote`/`Rupture`/`Hemorrhage` inside the window! Plus `Quickness [sp=20582]` (`+2%` movespeed, `+1` Stealth level) and `Shadowmeld [sp=20580]` (in-combat threat drop, does **not** enable Garrote).
- **Alliance #2 — Gnome:** `Eureka! [sp=1259812]` (`-10%` Energy cost & `+10%` non-periodic ability damage for `8s` — pool to `90` Energy before popping!) + `Expansive Mind [sp=1259803]` (`+5%` max Energy = `105`, reducing `Thistle Tea` overflow).
- **Horde #1 — Undead:** `Touch of the Grave [sp=1260201]` (`30%` proc, `15s` ICD, drains up to `5%` max HP — `2,541` dmg / `14.4 DPS` on `#1` Wild King `Noddle Xd`!) + `Will of the Forsaken [sp=7744]`. (Note: does not feed Death Mark.)
- **Both Factions — Skyborne:** `Wind Blessed [sp=1259710]` (`+2%` passive Haste = more white swings, Poison procs, `Crusader`/`Wyrmthalak`/`Maelstrom` procs, and WF hits) + `Elemental Insight [sp=1259707]` (`+5%` dmg vs. Elementals — huge on `Bandalar`, `Well of Sorrow`, `Amethrax`!).
- **Solid Alternatives:** **Orc** (`Blood Fury [sp=20572]` `+10%` AP for `15s`, `2m` CD — directly scales Bleeds + Death Mark cap/storage!), **Human** (`Ruthless [sp=20597]` `+1%` Crit), **Dwarf** (`Artisan's Precision [sp=1259719]` `+1%` Hit + `Big Game Hunter [sp=1259721]` `+5%` vs. Beasts + `Stoneform`), **Troll** (`Berserking [sp=20554]` `+10%` attack speed for `15s` + `Beast Slaying [sp=20557]` `+5%` vs. Beasts).

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype / Key Difference | Hyjal Summit (`n=260`) | Barrow Deeps (`n=180`) | Combined (`n=440`) | `#1` Parses (`n=22`) | Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`12/8/31`** | **Deep Sub (`3/3 Precision`, `1/2 Lethality`)** | **`142 / 260` (`54.6%`)** | **`99 / 180` (`55.0%`)** | **`241 / 440` (`54.8%`)** | `9 / 22` (`40.9%`) | Most popular Top-20 build & Wowhead Deep Sub default. Maximizes melee + poison Hit (`+3%`). |
| **`13/7/31`** | **Deep Sub (`2/3 Precision`, `2/2 Lethality`)** | `100 / 260` (`38.5%`) | `65 / 180` (`36.1%`) | `165 / 440` (`37.5%`) | **`11 / 22` (`50.0%`)** | **Wins half of all `#1` parses** (incl. BOTH Bandalar & Wild King deep dives!) & matches Wowsims `SUB_NO_SLICE` preset! |
| **`14/6/31`** | **Deep Sub (`1/3 Precision`, `2/2 Lethality`, `3/3 Imp SnD` or extra Assa pt)** | `16 / 260` (`6.2%`) | `12 / 180` (`6.7%`) | `28 / 440` (`6.4%`) | `2 / 22` (`9.1%`) | Over-hit-capped BiS gear variant (or SnD hybrid); won `#1` Sylvestris & `#1` Eclipse. |
| **`12/7/32` / `11/8/32`** | Deep Sub w/ 1 extra Sub utility point | `1 / 260` (`0.4%`) | `4 / 180` (`2.2%`) | `5 / 440` (`1.1%`) | `0 / 22` | Minor utility point swap (1 pt out of Lethality/Precision into Sub). |
| **`28/2/21`** | *Hemo Seal Fate (Wowhead/Wowsims Alt)* | **`0 / 260` (`0.0%`)** | **`0 / 180` (`0.0%`)** | **`0 / 440` (`0.0%`)** | `0 / 22` | **Dead in Phase 1 raids.** Never recommend over `31`-pt `Death Mark`. |

### Exact Talent Breakdown: `13/7/31` vs. `12/8/31` vs. `14/6/31`

All three meta builds share an **identical `46`-point mandatory core**:
- **Subtlety Core (`25` mandatory + `6` filler = `31` pts):**
  - `5/5 Opportunity [14057]` (`+20%` Garrote damage)
  - `2/2 Dirty Deeds [14082]` (`-20` Energy Garrote, removes behind-target requirement)
  - `3/3 Initiative [13976]` (`100%` +1 CP on Garrote → `2` CP/cast)
  - `1/1 Premeditation [14183]` (`+2` CP, 2m CD, off-GCD, no Stealth needed)
  - `3/3 Serrated Blades [14171]` (`9%` Armor Ignore + `+30%` Rupture damage)
  - `2/2 Elusiveness [13981]` (`-90s` Vanish CD → `3.5m`)
  - `1/1 Ghostly Strike [14278]` (`20s` CD, enables out-of-Stealth Garrote for `7s`)
  - `1/1 Preparation [14185]` (`10m` CD, resets `Shank`, `Premeditation`, `Vanish`, `Ghostly Strike`)
  - `1/1 Hemorrhage [16511]` (primary builder + `+40%` Garrote/Rupture debuff)
  - `5/5 Boot Knife [1329286]` (`100%` +2 CP & `-10` finisher Energy on `Shank`)
  - `1/1 Death Mark [1316709]` (capstone 6s burst finisher)
  - **`6` Sub Filler Points (required to reach Tier 6/7):** Split across `Master of Deception [13958]` (`2–3/3`, safer Stealth openers), `Camouflage [13975]` (`1–3/3`, faster Stealth movement/shorter CD), `Dirty Tricks [1224782]` (`0–2/2`), and `Quick Getaway [1310728]` (`0–1/2`). *(Note: `Setup [13983]` is only worth taking if soloing or dodging melee hits, not on standard raid bosses.)*
- **Assassination Core (`9` mandatory + `2` Tier-2 bridge = `11` base pts):**
  - `5/5 Malice [14138]` (`+5%` Melee & Poison Crit)
  - `3/3 Ruthlessness [14156]` (`60%` +1 CP after every finisher)
  - `1/1 Blood Splatter [1329256]` (`+6s` Rupture, `+9s` Garrote — **mandatory!**)
  - **Tier-2 Bridge (`2` pts to unlock Tier 3):** Take **`2/2 Improved Expose Armor [14168]`** (`-10` Energy & `2` CP refund at 5 CP — gives you raid-ready EA flexibility if a tank dies or Warrior Sunders lag, used by `#1` Bandalar & Wowsims `SUB_NO_SLICE`) **OR** `2/3 Improved Slice and Dice [14165]` (used as pure bridge by `#1` Wild King, who still cast `0` SnD).
- **Combat Core (`5` mandatory pts):**
  - `3/3 Coup de Grace [14162]` (`+20%` Death Mark storage rate & cap, `+20%` Eviscerate)
  - `2/2 Efficient Strikes [13732]` (`-5` Energy on Hemorrhage → `30` Energy)

#### The `4` Flex Points (`Precision` vs. `Lethality` vs. `Imp SnD`)
1. **`13/7/31` — Highest Ceiling / `#1` Meta (`50%` of `#1` parses, Wowsims `SUB_NO_SLICE`):**
   - **String:** `005320012-320002-025210231321101151`
   - Puts **`2/2 Lethality [14128]`** (`+20%` Hemo/GS crit damage) + **`2/3 Precision [13705]`** (`+2%` Melee & Poison Hit).
   - **When to run:** Default once you hit `≥8%` ability hit comfortably with `2/3 Precision` (`6%+` Hit from gear/2pc Grimstitch/rings/neck). Because `Hemorrhage` (`16%–17%` of total damage at `39%–49%` crit rate) directly feeds `Death Mark` at `72%`, maxing `2/2 Lethality` scales both Hemo AND Death Mark!
2. **`12/8/31` — Most Popular Top-20 Build (`54.8%` of Top-20, Wowhead Deep Sub):**
   - **String:** `005320011-320003-035230031321001151`
   - Puts **`1/2 Lethality [14128]`** (`+10%` Hemo/GS crit damage) + **`3/3 Precision [13705]`** (`+3%` Melee & Poison Hit).
   - **When to run:** Pre-BiS / lower-hit gear setups (`<6%` gear hit) or longer fights where pushing poison & white-hit accuracy (`+1%` to both melee & spells) beats `+10%` Hemo crit damage.
3. **`14/6/31` — High-Hit Gear / SnD Flex (`6.4%` of Top-20, Wowsims `SUB_WITH_SLICE`):**
   - **String:** `005303012-320001-025210231321101151`
   - Drops `Precision` to `1/3` (`+1%` Hit) to grab `3/3 Imp SnD` + `2/2 Lethality` (or `2/2 Imp Expose` + `1/3 Imp SnD` + `2/2 Lethality`). Only justified when heavily stacked with Hit on gear.

**Boss-Swap Note:** Subtlety does **not** respec between bosses within the Subtlety tree (same `12/8/31` or `13/7/31` across all 22 bosses). If your raid wants maximum output on **`Well of Sorrow` (`3483`)**, dual-speccing to [Assassination (`31/19/1`)](./rogue-assassination.md) gains **`+212.5` median DPS** (`1,926.4` vs. `1,713.9`) on that single encounter.

---

## 3. Rotation, Cooldowns & Translated Sim APL

> **Synced Wowsims Forever APL:** [`wiki/apls/rogue/dps/default.apl.json`](../apls/rogue/dps/default.apl.json) (`PRESET_BUILD_SUB_HEMO_BIS` sets `Use Slice and Dice = false`, `Use Vanish for Damage = true`, `Use Backstab = false`, `Use Expose Armor = false`).

### Pre-Pull & Opener

Remember: **`Poised [sp=1328826]`** is active out of combat at max Energy (`-10` Energy on your first ability). Never waste `Poised` on a `5`-Energy `Shank`!

#### A. Stealth Opener (Preferred Live Raid Standard — Used by `#1` Bandalar & `#1` Wild King)
1. **`-3s` to `-2s`:** Enter **`Stealth [sp=1787]`** and position on boss hitbox.
2. **`-2s`:** Cast **`Premeditation [sp=14183]`** (`+2` CP, off-GCD, `20s` window, does not break Stealth).
3. **`-1s` / Pull (`0.0s`):** Pop **`Major Frenzy Potion [item=250943]`** (`+80` AP, `30s`) + **`Gnomish Battle Chicken`** (if worn) + racial CD (`Elune's Light` / `Blood Fury` / `Berserking` — note Gnome `Eureka!` waits for `90` Energy).
4. **`0.0s`:** **`Garrote [sp=11290]`** (`20` Energy with `Poised` + `Dirty Deeds` → `+2` CP via `Initiative` → **`4` CP** total! Bleed ticks immediately start rolling for `27s`).
5. **`1.0s`:** **`Hemorrhage [sp=16511]`** (`30` Energy → **`5` CP**, applies `+40%` Bleed debuff BEFORE Death Mark!).
6. **`2.0s`:** **`Death Mark [sp=1325758]`** at `5` CP (`25` Energy, or `20` w/ 5pc T1).
7. **`3.0s`:** **`Shank [sp=1329549]`** (`5` Energy → returns `25` Energy, `+2` CP via `Boot Knife`, `-10` Energy discount on next finisher!).
8. **`4.0s`–`5.0s`:** **`Hemorrhage`** (`1–2×` to reach **`4–5` CP** depending on `Ruthlessness` proc) → **`Rupture [sp=11275]`** (`15` Energy with `Boot Knife` discount!) **inside your first `Death Mark` window** so both `Garrote` and `Rupture` pump `144%` stored damage into the `6s` detonation!

#### B. No-Stealth Opener (Wowsims Default / Bosses That Force Combat or Prevent Melee Stealth)
1. **`-2s`:** **`Premeditation [sp=14183]`** (`+2` CP).
2. **`0.0s`:** **`Ghostly Strike [sp=14278]`** (`30` Energy w/ `Poised` → `+1` CP = `3` CP, triggers `[sp=1329326]` out-of-Stealth Garrote buff) → **`Garrote [sp=11290]`** (`30` Energy → `+2` CP = **`5` CP**!).
3. **`2.0s`:** **`Death Mark [sp=1325758]`** (`5` CP) → **`Shank [sp=1329549]`** (`+2` CP, `+20` net Energy, `-10` finisher cost) → **`Hemorrhage [sp=16511]`** (applies `+40%` bleed debuff, reaches `4–5` CP) → **`Rupture [sp=11275]`** (`15` Energy).

### Single-Target Priority (Translated Directly from `default.apl.json`)

| Priority | Action | Exact Trigger Condition (`default.apl.json`) | Why It Matters |
| :-: | :--- | :--- | :--- |
| **0** | **`Expose Armor [11198]`** *(Only if assigned)* | `5` CP AND (`EA` missing OR `≤16s` left). Holds other finishers when `≤16s`. | Only when your raid lacks a Warrior maintaining 5 Sunders. `2/2 Imp EA` refunds `2` CP at 5 CP. |
| **1** | **`Garrote [11290]`** | Stealthed OR `Ghostly Strike` buff `[1329326]` active, **`<5` CP**, AND `Garrote` **not active** (never clip!). | `2` CP for `30` Energy + `27s` armor-ignoring critting bleed (`8.2%–8.5%` direct DPS + **2× Death Mark feed**). |
| **2** | **`Vanish [1857]`** *(Offensive)* | `Garrote` **not active**, `≥30` Energy, `<5` CP, `t ≥ 1s`, AND (`Ghostly Strike` is on CD OR missed — no `[1329326]` buff). Immediately follow with **`Garrote`**. | Guarantees `90%–97%` Garrote uptime across a fight (especially if `Ghostly Strike` misses/dodges, since an avoided GS grants no buff!). |
| **3** | **`Preparation [14185]`** | `Ghostly Strike`, `Premeditation`, AND **`Shank`** are ALL on CD, `Energy ≤ 75`, AND `Rupture` is active. | Resets **`Shank` (`EV-0269`)**, `Premeditation`, `Vanish`, AND `Ghostly Strike`! Never hit Prep while `Shank` or `Premed` is off CD! |
| **4** | **Racial / Offensive Potion / Trinkets** | Pop `Major Frenzy Potion [250943]` & on-use trinkets once `Death Mark` is rolling; Gnome `Eureka! [1259812]` pools to **`≥90` Energy** first. | Maximizes AP/Crit during active `Death Mark` + dual-bleed windows. |
| **5** | **`Shank [1329549]`** | **`≤3` Combo Points** AND **`≤80` Energy** (on `10s` CD). | **NEVER cast `Shank` at `4–5` CP** (wastes `Boot Knife`'s `+2` CP!) and never cast at `>80` Energy (caps Energy!). Aim for **`5.8–6.0 CPM`**! |
| **6** | **`Thistle Tea [item=7676]`** | `Energy ≤ 25` AND (`Garrote ≤5s` AND `Rupture ≤5s` left — OR fight `≤20s` remaining — OR inside `Death Mark` window to ensure full cap). | `+100` instant Energy (`Restore Energy [sp=9512]`); never press above `25` Energy (`0` overflow waste, Gnome `105` max Energy gives extra margin). |
| **7** | **`Premeditation [14183]`** | **`≤3` Combo Points**, on `2m` CD (off-GCD). | Free `+2` CP; never press at `4–5` CP! |
| **8** | **`Death Mark [1325758]`** | **`≥4` Combo Points** AND **`>6s` remaining on boss/target!** | **#1 Finisher Priority (beats Rupture!)** — cast virtually on its `10s` CD (`5.1–5.9 CPM`). **NEVER cast with `<6s` left on the target** (zero detonation!). |
| **9** | **`Rupture [11275]`** | **`≥4` Combo Points**, `Rupture` **not active** (never clip!), AND `>6s` remaining on target. | `20s–22s` armor-ignoring critting bleed (`9.0%` direct DPS + **2× Death Mark feed**). Target `85%–94%` uptime. |
| **10** | **`Eviscerate [11300]`** *(or Book R9 `[31016]`)* | **ONLY** when **`≤6s` remaining on target** (`≥3` CP) — execute dump when Death Mark/Rupture won't finish ticking! | Outside the final `6s` of a boss/add, Deep Sub casts **ZERO** Eviscerates (`0` casts on `#1` Bandalar; `2` end-of-fight dumps on `#1` Wild King!). |
| **11** | **`Ghostly Strike [14278]`** | `<5` CP AND **`Garrote ≤4s` remaining** (`20s` CD). | **Do NOT spam GS on its 20s CD!** Garrote lasts `27s` (`Blood Splatter`); holding GS until `≤4s` left on Garrote guarantees `[1329326]` (`7s` buff) is ready the instant Garrote expires (`97%` uptime!). |
| **12** | **`Hemorrhage [16511]`** | `<5` CP (or `≥75` Energy cap prevention), provided **`Garrote ≥6s` remaining** (so you pool enough Energy for `Ghostly Strike (40) + Garrote (30) = 70` Energy when Garrote drops!). | Primary filler (`17–19 CPM`) & maintains `96%–98%` uptime on the `+40%` Bleed debuff (`15s` duration). |

> [!TIP]
> **Critical Pooling Rule (`Hemo+Ghostly` Timer Gate):** When `Garrote` drops below `6s` remaining, **stop spamming `Hemorrhage`** unless you are at `≥75` Energy! You need `40` Energy for `Ghostly Strike` (`≤4s` left on Garrote) + `30` Energy for `Garrote` (`0s` left) so Garrote re-applies seamlessly with zero gap and zero clip!

### Multi-Target Cleave (2–3 Targets) & Trash / AoE Rules

Subtlety has **no `Blade Flurry`**, so multi-target discipline separates 99-parses from grey-parses:
- **2–3 Long-Lived Bosses (`Sylvestris + Stormwraith`, `Khalith + Arrax`, `Darlissa + Ravus`, `Council of Thorns`):**
  - **NEVER mindlessly swap your `Death Mark` target!** Keep your full suite (`Hemorrhage` debuff + `Garrote` + `Rupture` + `Death Mark` on CD) anchored to your primary kill target so every `Death Mark` hits its cap.
  - Because **Combo Points persist on a target until you build on another**, you can tab-`Kick [sp=1766]` a secondary caster without losing your primary target's Combo Points!
  - On `Council of Thorns` or `Bandalar` stacked adds, use **Engineering explosives (`SAF-T Clever Dynamite [item=260814]` + `Goblin Sapper Charge [item=10646]`)** and swap in **`Chained Essence of Eranikus [item=10455]`** (`13/20` on Bandalar, `8/20` on Council!) rather than breaking your single-target bleed engine.
- **Short-Lived Priority Adds (`Crushing Bramble` on Nythus, `Coiled Gallows` on Khalith) & Trash Packs:**
  - If an add will die in **`<6 seconds`**, **DO NOT cast `Death Mark` or `Rupture`** on it — dump `3–5` CP into **`Eviscerate [sp=11300 / 31016]`**!
  - On trash packs (`3+` stacked mobs), weave `SAF-T Clever Dynamite` / `Dense Dynamite` / `Goblin Sapper Charge` + `Dragonfire Potion [item=250953]` (or `Caustic Smog Potion [item=250951]`) on big pulls; tunnel high-HP elites with `Garrote → Hemo → Death Mark` so Death Mark detonates before the pack dies.

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Exact Caps & Wowsims Forever EP Weights (`ui/specs/rogue/dps/presets.ts`)

| Stat | Exact Cap / Breakpoint | Wowsims Sub EP (`AP = 1.00`) | Notes for Subtlety |
| :--- | :---: | :---: | :--- |
| **Main-Hand DPS** | Slowest/Highest-Damage MH (`2.6–2.9s`) | **`10.47`** | #1 gear upgrade by a mile! Drives `Hemorrhage` (`145%`), `Ghostly Strike` (`125%`), white MH, and `Windfury Totem` hits (incl. WF procced by `Shank`!). |
| **Physical Damage (`+Dmg`)** | No cap | **`6.83`** | Flat weapon damage (e.g., `Dense Sharpening Stone` `+8`, `Elixir of Minor Force` `+1`). |
| **Expertise** | **`6.5%`** *(Dodge cap from behind)* | **`2.42`** | Eliminates boss dodges (`6.5%` on level 63 bosses). Dodged `Ghostly Strike` grants NO Garrote buff! |
| **Off-Hand DPS** | Fast OH (`1.5s`) preferred for procs | **`2.27`** | Drives `Shank` (`50%` OH dmg), OH whites, `Crusader`/`Wyrmthalak`/`Maelstrom`/Poison procs. |
| **Hit Chance** | **`8%`** Ability · **`17%`** Poison · **`27%`** DW White | **`2.12`** | Never dip below `8%` total Hit (including `Precision` `2–3%` + `2pc Grimstitch` `1%`). Hit remains strong up to `17%` Poison cap. |
| **Agility** | `1 Agi = 1 AP`, `29 Agi = 1% Melee Crit` | **`1.93`** | Scales with `Blessing of Kings` (`+10%`). Does **not** grant Poison crit (only Melee/Ability/Bleed crit + `Death Mark` cap!). |
| **Critical Strike** | Soft-capped only by crit suppression | **`1.63`** | **Uniquely valuable for Sub:** scales `Death Mark`'s cap (`$mcrit`), crits `Garrote`/`Rupture` ticks, crits Poisons (from gear Crit), and triggers `Lethality`. |
| **Haste** | No cap (does NOT scale Energy regen) | **`1.43`** | Increases white swings, `Windfury`, `Crusader`, `Wyrmthalak`/`Maelstrom`, and Poison procs. |
| **Strength** | `1 Str = 1 AP` (`1.1 AP` w/ Kings) | **`1.10`** | Scales with `Blessing of Kings`; slightly better than flat `1.00` AP. |
| **Attack Power** | No cap | **`1.00`** | Scales `Garrote`, `Rupture`, `Hemorrhage`, `Poisons`, and `Death Mark`'s cap (`+0.04/CP`). |
| **Weapon Skill** | **`308`** *(reduces glancing penalty `35% → 5%`)* | — | Very scarce in Forever (weapon-skill racials removed); glancing drops `4%/pt` from `300→307`, `2%` at `308`. |
| **Armor Penetration / Spell Piercing** | — | `0.33` / `0.16` | Lower value for Sub than Combat because Bleeds & Death Mark detonation already ignore armor (`Serrated Blades` gives `9%` ArP). |

### Key Phase 1 Set Bonuses (Verified from `sim/common/forever/item_sets_auto_gen.go`)

- **Grimstitch Armor (Tier 1, `item-set=2099` — 6-piece pool: Head, Shoulder, Chest, Hands, Legs, Feet):**
  - **2-Piece (`[sp=1300956]`):** **`+1.0%` Hit Chance.**
  - **3-Piece (`[sp=1301047]`):** `-3s` `Kidney Shot` cooldown.
  - **4-Piece (`[sp=1301088]` + `[sp=1335843]`):** **`+24` Attack Power + `+36` AP vs. Humanoids** (`+60` AP on Humanoid bosses!).
  - **5-Piece (`[sp=1301708]`):** **Reduces the Energy cost of `Eviscerate` and `Death Mark` by `-5` Energy!** (**HUGE BiS chase bonus:** cuts `Death Mark` from `25 → 20` Energy, and down to **`10` Energy** with `Boot Knife`! Wear 5pc Grimstitch + off-piece `Thaloruun, Crown of the Wild King [item=278488]`, OR wear Grimstitch Mask + `Dawn Armor` / `Scarletfang Vest` chest until `Thaloruun` drops — `#1` Bandalar wore `Grimstitch Mask + 4 other T1 + Dawn Armor` for 5pc!).
- **Spirit of Eskhandar (`item-set=261` — Neck, Back, MH, OH):**
  - **2-Piece (`[sp=1298478]`):** `+30` AP vs. Humanoids.
  - **3-Piece (`[sp=1314828]`):** **`+1.0%` Critical Strike Chance (DOUBLED to `+2.0%` Crit at Night!)** — unlocked via `Eskhandar's Collar [18205]` + `Eskhandar's Pelt [18204]` + `Eskhandar's Left Claw [18202]`. Since most guilds raid at night, `+2%` Crit directly boosts `Death Mark`'s cap!
- **Darkmantle Armor (Dungeon T0.5, `item-set=1676`):**
  - **4-Piece (`[sp=27788]` `Rogue Armor Energize`):** **`0.8 PPM` on landed white swings to restore `20` Energy.** Remains remarkably competitive pre-5pc T1 (`#1` Wild King `Noddle Xd` beat the world at ilvl 62 wearing `6pc Darkmantle` + `Thaloruun`!).
- **Devilsaur Armor (`item-set=143` — Hands + Legs):** 2-Piece (`[sp=460230]`): `+2.0%` Hit Chance (strong pre-raid bridge).

### Phase 1 Raid BiS vs. Pre-Raid BiS (`hemo.gear.json` & Wowhead `1.60.1`)

| Slot | Phase 1 Raid BiS (`Wowsims / Wowhead`) | Top Alternatives / Conditional Swaps | Pre-Raid BiS (`hemo_preraid.gear.json`) |
| :--- | :--- | :--- | :--- |
| **Head** | **`Thaloruun, Crown of the Wild King [item=278488]`** *(Wild King)* | `Grimstitch Mask [280877]` *(Onyxia — use for 5pc T1 w/ Dawn/Scarletfang Chest!)* · `Mask of Festering Madness [278237]` | `Darkmantle Cap [item=226829]` |
| **Neck** | **`Eskhandar's Collar [item=18205]`** *(Onyxia — for 3pc Eskhandar!)* | `Locket of Forbidden Love [279498]` *(Darlissa — #1 standalone)* · `Seed of Unreason [278271]` · `Onyxia Tooth Pendant [18404]` | `Mark of Fordring [item=15411]` |
| **Shoulder** | **`Grimstitch Spaulders [item=280876]`** *(Kathris — T1)* | `Theramore [271955]` / `Darkspear Pauldrons [272105]` · `Spaulders of Lost Paths [278421]` *(Elementals)* | `Darkmantle Spaulders [item=226826]` |
| **Back** | **`Eskhandar's Pelt [item=18204]`** *(Chillhowl — for 3pc Eskhandar!)* | `Phantom Commander Cloak [278259]` *(Vaelorian — #1 standalone)* · `Omenfur Pelt [278962]` · `Cape of the Black Baron [13340]` | `Howler's Furs [item=272414]` |
| **Chest** | **`Grimstitch Chestpiece [item=280879]`** *(Wild King — T1)* | `Scarletfang Vest [278935]` *(Khalith)* · `Vest of the Lightless Sky [278509]` · `Dawn Armor [252483]` *(LW)* · `Tunic of the Restless [278449]` *(Undead)* | `Dawn Armor [item=252483]` |
| **Wrist** | **`Nightwarden Bindings [item=278977]`** *(Sonya)* | `Destructive Bindings [278948]` *(Barrow)* · `Bands of the Abyss [278435]` *(Undead)* · `Bracers of the Eclipse [18375]` | `Darkmantle Bracers [item=226830]` |
| **Hands** | **`Grimstitch Gloves [item=280875]`** *(Ravus — T1)* | `Gloves of Stolen Divinity [280209]` · `Godhunter Grips [278390]` *(Beasts)* · `Vaelorian's Clutches [278264]` *(Demons)* | `Devilsaur Gauntlets [item=15063]` |
| **Waist** | **`Moonsplitter Cord [item=278308]`** *(Anara)* | `Lover's Guile [278965]` *(Darlissa)* · `Assassin's Waistguard [272395]` *(Vendor — very close!)* | `Assassin's Waistguard [item=272395]` |
| **Legs** | **`Grimstitch Pants [item=280872]`** *(Sonya — T1)* | `Dusksong Dungarees [278294]` *(Sylvestris — #1 standalone)* | `Devilsaur Leggings [item=15062]` |
| **Feet** | **`Grimstitch Boots [item=280878]`** *(Stillwind — T1)* | `Stillwater Striders [278930]` *(Well of Sorrow — water bonus!)* · `Grovewalker Treads [278211]` | `Darkmantle Footpads [item=226831]` |
| **Ring 1** | **`Band of Fallen Ambition [item=280212]`** *(Wild King)* | `Loop of Lingering Echoes [278433]` *(Gharalis — bonus in Haunted areas!)* · `Don Julio's Band [19325]` | `Don Julio's Band [item=19325]` |
| **Ring 2** | **`The Uncertain Circle [item=278945]`** *(Barrow)* | `Warden's Signet of Ferocity [275981]` · `Cutthroat's Signet [272408]` | `Cutthroat's Signet [item=272408]` |
| **Main Hand** | **`Deathbringer [item=17068]`** *(`2.9s` Axe, Onyxia — #1 overall!)* | **`Deepscar Knucklebreaker [278555]`** *(`2.7s`, `#1` Bandalar — BiS vs Humanoids!)* · **`Yjn'raathma [278224]`** *(`2.6s`, `#1` Wild King — BiS in Snow!)* · `Rumination [278218]` *(`2.5s`, extra strike on white miss, `EV-0307`)* · `Vis'kag [17075]` · `Dreadmire Hatchet [278227]` *(BiS vs Elementals!)* | `Persuader [item=22384]` *(BS Mace)* |
| **Off Hand** | **`Eskhandar's Left Claw [item=18202]`** *(`1.5s` Fist, Bandalar — 3pc!)* | **`Rumination [278218]`** *(`2.5s`, `#1` Wild King OH — extra hit on OH white misses!)* · `Stormwraith's Talon [278220]` · `Amalgamation Splitter [280207]` · **`Flurry Axe [871]`** *(`1.5s`, `#1` Bandalar OH!)* | `Flurry Axe [item=871]` |
| **Ranged** | **`Wraithfang Knives [item=278260]`** *(Vaelorian — bonus vs Undead)* | **`Crystalstring Hornbow [278666]`** *(Chillhowl — `#1` Wild King)* · `Precisely Calibrated Boomstick [2100]` · `Dragonslayer's Javelin [228165]` *(Dragonkin)* | `Satyr's Bow [item=18323]` |

### Live Top-20 Trinket Adoption Meta (`2026-12-30` — Hyjal `n=260` & Barrow `n=180`)

Trinket swapping by **boss creature type** and **zone tag** (Hyjal Summit = outdoor Forest/Grasslands!) is the single easiest gear-driven DPS gain for Subtlety Rogues:

| Trinket | Item ID | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Combined (`n=440`) | `#1` Wins | When to Equip (Swap Rule) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`Heart of Wyrmthalak`** | `[item=22321]` | **`118` (`45.4%`)** | **`145` (`80.6%`)** | **`263` (`59.8%`)** | **`11 / 22`** | **Universal Baseline BiS** (`Flame Lash [sp=27655]` proc + Fire Res on Umbrinoth). BiS whenever no stronger creature/zone slayer pair takes both slots. |
| **`Royal Seal of Eldre'Thalas`** | `[item=18465]` | **`113` (`43.5%`)** | **`59` (`32.8%`)** | **`172` (`39.1%`)** | **`10 / 22`** | **MANDATORY vs. ALL Humanoids!** `95%` adoption on Bandalar, Stillwind, Del'lynar, Sonya; `90%` on Wild King & Council; `85%` on Eclipse; `75%` on Ala'ro; `70%` on Tangleclaw. |
| **`Darkmoon Card: Maelstrom`** | `[item=19289]` | `61` (`23.5%`) | **`78` (`43.3%`)** | `139` (`31.6%`) | `6 / 22` | **#2 Non-Conditional Proc Trinket** (`Lightning Strike [sp=23686]`). Huge in indoor Barrow Deeps where Forest trinkets are inactive (`75%` on Amethrax, `70%` on Well of Sorrow). |
| **`Cleansed Vilebranch Medallion`** | `[item=270275]` | **`73` (`28.1%`)** | `9` (`5.0%`) | `82` (`18.6%`) | `4 / 22` | **Hyjal Outdoor Forest/Grasslands BiS (`+42 AP` in Forest)!** Pair with `Royal Seal` on Humanoids (`Stillwind`, `Eclipse`, `Wild King`) or `Wyrmthalak` on non-Humanoids (`Sylvestris`). |
| **`Rune of the Guard Captain`** | `[item=19120]` | **`59` (`22.7%`)** | `4` (`2.2%`) | `63` (`14.3%`) | `2 / 22` | **Hyjal Outdoor Forest/Grasslands + Hit!** Together with `Vilebranch`, outdoor trinkets fill **`132/260 (50.8%)`** of Hyjal Top-20 parses! |
| **`Seal of the Dawn`** | `[item=13209]` | **`41` (`15.8%`)** | `0` (`0.0%`) | `41` (`9.3%`) | `2 / 22` | **100% MANDATORY (`40/40`) on Undead Bosses:** `Gharalis the Abyssal` (`20/20`) & `Kathris the Haunted` (`20/20`). (`+78 AP vs Undead`!). |
| **`Blackhand's Breadth`** | `[item=13965]` | `12` (`4.6%`) | `19` (`10.6%`) | `31` (`7.0%`) | **`4 / 22`** | **Short-Fight Burst King!** On-use `20s` burst (`5m` CD); won `#1` on `Ancient of Decay` (`1:05`), `Chillhowl` (`1:19`), `Sayaad` (`1:36`), and `Tangleclaw` (`1:41`)! |
| **`Chained Essence of Eranikus`** | `[item=10455]` | `22` (`8.5%`) | `3` (`1.7%`) | `25` (`5.7%`) | `1 / 22` | **Stacked AoE/Cleave Bosses ONLY:** **`13/20 (65%)`** on `Bandalar` (Saplings), **`8/20 (40%, #1!)`** on `Council of Thorns`, and `3/20` on `Umbrinoth` (Imp waves). |
| **`Gnomish Battle Chicken`** | `[item=10725]` | `14` (`5.4%`) | `9` (`5.0%`) | `23` (`5.2%`) | `1 / 22` | **Engineering `Battle Squawk [sp=23060]` (`+5%` party melee haste!) + Chicken melee (`14 DPS`)!** Won `#1` Wild King (`94.5%` Squawk uptime!). Great for speedruns/short burns. |
| **`Wild God's Favor`** | `[item=278487]` | `2` (`0.8%`) | `14` (`7.8%`) | `16` (`3.6%`) | `1 / 22` | **Beast Slayer (`+90 AP vs Beasts`):** **`8/20 (40%, #1!)`** on `Khalith`, **`6/20 (30%)`** on `Chillhowl`, `2/20` on `Sylvestris & Stormwraith`. |
| **`Hand of Justice`** | `[item=11815]` | `1` (`0.4%`) | `11` (`6.1%`) | `12` (`2.7%`) | `1 / 22` | `3%` extra swing (`2s` ICD); won `#1` on `Well of Sorrow` (`3483`), solid fallback in Barrow Deeps (`Amethrax`, `Well of Sorrow`). |
| **`Thaelemaches' Talisman`** | `[item=276337]` | `0` | `3` (`1.7%`) | `3` (`0.7%`) | `0` | Niche `Umbrinoth` (`3/20`) endurance pick. |

---

## 5. Enchants, Weapon Imbues & Consumables

Cross-checked across Wowhead `1.60.1`, `hemo.gear.json`, `presets.ts`, and BOTH live `#1` deep dives (`Bandalar` & `Wild King`). See [Consumables & Enchants Reference](../mechanics/consumables-and-enchants.md).

### Best Enchants (With Verified Enchant & Spell IDs)

| Slot | BiS Enchant | Enchant ID / Spell ID | Live `#1` Proof & Notes |
| :--- | :--- | :---: | :--- |
| **Head** | **`Lesser Arcanum of Voracity`** (`+8 Agility`) | `[ench=1508]` / `[item=11647]` | Both `#1` Bandalar & `#1` Wild King. (`Arcanum of Rapidity [ench=2543]` `+1%` Haste is close alt.) |
| **Neck** | **`Enchant Necklace - Agility`** (`+5 Agility`) | `[ench=904]` / `[sp=1249059]` | Forever-custom Neck enchant! Both `#1`s and Wowsims BiS. |
| **Shoulders** | *(Optional Res Mantle, e.g., `+5 Nature Res`)* | `[ench=2486]` *(Bandalar `#1`)* | No DPS shoulder enchant in Phase 1; `#1` Bandalar ran `Nature Mantle of the Dawn [ench=2486]`. |
| **Back** | **`Enchant Cloak - Agility`** (`+5 Agility`) | `[ench=7667]` / `[sp=1219587]` | Both `#1`s and Wowsims BiS. |
| **Chest** | **`Enchant Chest - Greater Stats`** (`+4 All Stats`) | `[ench=1891]` / `[sp=20025]` | Both `#1`s and Wowsims BiS (`Forceful Rugged Armor Kit [sp=1254965]` budget alt). |
| **Wrist** | **`Enchant Bracer - Superior Agility`** (`+9 Agility`) | `[ench=7656]` / `[sp=1248599]` | Forever-custom `+9 Agi` Bracer enchant! Both `#1`s and Wowsims BiS. |
| **Hands** | **`Enchant Gloves - Greater Agility`** (`+10 Agility`) | `[ench=8206]` / `[sp=20012]` | Buffed to `+10 Agi` in Forever! Both `#1`s and Wowsims BiS. |
| **Legs** | **`Lesser Arcanum of Voracity`** (`+8 Agility`) | `[ench=1508]` / `[item=11647]` | Both `#1`s and Wowsims BiS. |
| **Feet** | **`Enchant Boots - Speed`** *(Raid BiS)* OR `+7 Agility` | `[ench=8737]` / `[sp=1328948]` · `[ench=1887]` | `#1` Wild King & Wowsims run **`Speed [ench=8737]`** (movement uptime > 7 Agi on real bosses); `#1` Bandalar ran `+7 Agi [ench=1887]` for pure stationary parse. |
| **Main Hand** | **`Enchant Weapon - Crusader`** (`+100 Str` proc) | `[ench=1900]` / `[sp=20034]` | **Mandatory MH.** `Holy Strength [sp=20007]` scales Bleeds, Hemo, AND Death Mark cap/payout. |
| **Off Hand** | **`Enchant Weapon - Crusader`** *(Live `#1` Meta)* vs. `+15 Agi` | `[ench=1900]` vs. `[ench=2564]` / `[sp=23800]` | **BOTH `#1` Bandalar & `#1` Wild King run Dual `Crusader [ench=1900]`** (`55.8%–59.5%` uptime!). `+15 Agi [ench=2564]` (Wowsims BiS) is a close second. |

### Weapon Imbue Triple-Stacking Rules (Classic+ Forever)

In Classic+ Forever, Rogues stack **ALL THREE** simultaneously on both weapons:
1. **Sharpening Stones (`[item=18262]` `Elemental Sharpening Stone` on BOTH MH & OH):**
   - **Per `EV-0310`**, **EACH `Elemental Sharpening Stone [ench=2506]` adds `+2%` Melee Crit to your character sheet (`+4%` dual-wield!)**, scaling MH attacks, Bleed tick crits, AND **`Death Mark`'s damage cap**! Both `#1` Bandalar and `#1` Wild King ran dual `Elemental Sharpening Stone` (`"Critical +2%"` on MH & OH).
   - *(Note: If wielding a blunt Mace like `Persuader [item=22384]`, use `Dense Weightstone [item=12643]` `+8` weapon dmg on the Mace and `Elemental Sharpening Stone` on the bladed weapon.)*
2. **Poisons (`Deadly Poison IV [item=8985 / sp=11354]` + `Instant Poison VI [item=8928 / sp=11337]`):**
   - **Recommended:** **`Deadly Poison IV` on MH** + **`Instant Poison VI` on OH** (matches Wowsims `PRESET_BUILD_SUB_HEMO_BIS` & Wowhead Enchants tab). If `Deadly Poison IV` stacks ever drop (`<90%` uptime on ST), swap `Deadly` to your fast `1.5s` OH (`Instant` MH) or run dual `Deadly` on heavy downtime fights.
   - *(Note: `Deadly Poison V [item=20844 / sp=25349]` exists in game files if acquired via book/later drops; in Phase 1 live logs, `#1`s use `Deadly Poison IV [sp=11354]` + `Instant Poison VI [sp=11337]`.)*
3. **Shaman `Windfury Totem [sp=10614]` (`[sp=10610]` hit):**
   - Raid/party aura — **does NOT overwrite Poisons or Sharpening Stones**! Contributed `123.1 DPS` (`8.67%`) on `#1` Bandalar and `111.2 DPS` (`8.16%`) on `#1` Wild King. Remember: `Shank` triggers MH Windfury (`EV-0230`), and Windfury hits do NOT feed `Death Mark` (`EV-0192`).

### Consumables Checklist (Verified Against `#1` Bandalar & `#1` Wild King Buffs)

| Category | BiS Consumable (Item / Buff Spell ID) | Live `#1` Verification & Audit Notes |
| :--- | :--- | :--- |
| **Raid Flask** *(Hyjal / Barrow ONLY)* | **`Flask of Natural Aggression [item=274274 / sp=1293741]`** (`+30` Stam, **`+2%` Crit**) OR **`Flask of Natural Precision [item=274275 / sp=1293742]`** (`+30` Stam, **`+2%` Expertise**) | `#1` Bandalar ran **`Natural Aggression [sp=1293741]`** (`+2%` Crit boosts Death Mark cap + bleed crits!). Use `Natural Precision` if well below `6.5%` Expertise cap, or `Natural Accuracy [sp=1293740]` (`+2%` Hit) only if sub-`8%` Hit. *(Natural Flasks do NOT work in Onyxia's Lair!)* |
| **Agility Elixir** | **`Elixir of the Mongoose [item=13452 / sp=17538]`** (`+25` Agi, `+2%` Crit) | **100% Mandatory.** Present on both `#1` Bandalar and `#1` Wild King. |
| **Strength Elixir** | **`Juju Power [item=12451 / sp=16323]`** (`+30` Str, `30m`) OR `Elixir of Greater Strength [item=9206 / sp=11405]` (`+25` Str, `1h`) | `#1` Wild King ran `Juju Power [sp=16323]`; `#1` Bandalar ran `Greater Strength [sp=11405]`. (`Juju Power` gives `+5` more Str.) |
| **Attack Power Buff** | **`Juju Might [item=12460 / sp=16329]`** (`+40` AP, `10m`) OR **`Winterfall Firewater [item=12820 / sp=17038]`** / `Distilled Firewater [246948]` (`+35` AP, `30m`) | `#1` Bandalar ran `Juju Might [sp=16329]`; `#1` Wild King ran `Winterfall Firewater [sp=17038]`. Both are top-tier (`-5 AP` for 3× duration on Firewater). |
| **Stat Food (`Well Fed`)** | **`Swiftstrike Steak [item=250072]`** OR **`Flank au Poivre [item=250069]`** → **`Well Fed [sp=1248420]` (`+20` Agility, `15m`)** | **BOTH `#1` Bandalar & `#1` Wild King ran `[sp=1248420]` (`+20` Agi)!** Beats `+40 AP` (`Mightfish Steak [13934]` / `Poached Sunscale Salmon [13932]` → `[sp=1249519]`). **NEVER confuse with `Well Fed XP Boost [sp=1243969]`!** |
| **Bonus Food / Minor Buffs** | **`Dragonbreath Chili [item=12217 / sp=15851]`** + `Ground Scorpok Assay [item=8412]` (`+25` Agi) + `Elixir of Minor Force [item=247755 / sp=1245249]` (`+1` Phys Dmg) | Both `#1`s ran **`Dragonbreath Chili [sp=15851]`** (`2–3 DPS` free!). `Scorpok` (+25 Agi) or `R.O.I.D.S.` (+25 Str) are optional Blasted Lands tryhard buffs. |
| **Health / Survival Elixir** | **`Elixir of the Phalanx [item=250329 / sp=1250920]`** (`+400` HP, `+500` Armor) OR `Elixir of Greater Fortitude [item=250335 / sp=1250931]` (`+400` HP) | `#1` Wild King ran `Elixir of the Phalanx [sp=1250920]`. Stacks with Mongoose & Natural Flask! |
| **Combat Potion** *(2m CD)* | **`Major Frenzy Potion [item=250943 / sp=1251940]`** (`+80` AP for `30s`) | **100% Mandatory (`1×` on `<2m` bosses, `2×` on `2:15+` bosses, `3–4×` on Umbrinoth)!** Use `Dragonfire Potion [250953]` on big trash AoE; `Potion of Demon Slaying [9224]` / `Beast Slaying [250955]` where applicable. |
| **Energy Restore** *(5m CD)* | **`Thistle Tea [item=7676]`** (`Restore Energy [sp=9512]`, `+100` Energy) | **100% Mandatory!** Used by BOTH `#1` Bandalar (`1×`) and `#1` Wild King (`1×`). Pop at `≤25` Energy inside `Death Mark`! |
| **Explosives (Engi)** | **`SAF-T Clever Dynamite [item=260814 / sp=1269282]`** + **`Goblin Sapper Charge [item=10646 / sp=13241]`** + `Dense Dynamite [18641 / sp=23063]` | `#1` Bandalar cast `2× SAF-T Clever Dynamite` (`21.9 DPS`!); `#1` Wild King cast `1× Sapper` + `1× Dense Dynamite` (`10.8 DPS`). |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (Zone `3002`, 20-Man — All 13 Bosses, `2026-12-30`)

> **Subtlety Zone Rank:** **#2 Overall DPS** (`1,229.5` avg Top-20 median — just `0.5` behind #1 Fury at `1,230.0`! `1,296.4` avg `#1`). **#1 overall DPS spec on `8 / 13` Hyjal bosses**, beating [Combat](./rogue-combat.md) and [Assassination](./rogue-assassination.md) on **`13 / 13` bosses**! See [Hyjal Summit Guide](../bosses/hyjal-summit.md).

| # | Boss (Encounter ID) | Sub Rank | `#1` DPS (`Player` / `Guild`) | Top-20 Med | Med Dur | Dominant Talents | Top Trinkets (`n/20`) | Subtlety-Specific Tips, Cheese & Swap Rules |
| :-: | :--- | :-: | :--- | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | **#6** *(Arc/Fury cleave)* | **`1,419.3`** (`Murray Bladethorn` / `Phoenix`) | `1,356.3` | `1:51` | `12/8/31` (10), **`13/7/31` (8 — `#1`)**, `14/6/31` (2) | **`Royal Seal` (19)**, **`Eranikus` (13)**, `Wyrmthalak` (4 — `#1`), `Vilebranch` (2) | **Humanoid Boss + Stacked Saplings!** Equip **`Royal Seal [18465]` (`95%`)** + **`Eranikus [10455]` (`65%`)** (or `Wyrmthalak` + `Deepscar Knucklebreaker [278555]` like `#1`!). Tunnel boss with `11` Death Marks (`5.9 CPM`, `97%` Garrote, `93%` Rupture) and cleave Saplings with `2× SAF-T Clever Dynamite [1269282]` (`+22 DPS`) + `Sapper`. |
| 2 | **Ancient of Decay** (`3344`) | **#1 OVERALL** | **`1,404.8`** (`Established Vl` / `cartel`) | `1,315.7` | `1:05` | **`12/8/31` (11 — `#1`)**, `13/7/31` (7), `14/6/31` (2) | `Wyrmthalak` (15), `Maelstrom` (7), `Vilebranch` (6), **`Guard Captain` (4 — `#1`)**, `Chicken` (3), **`BHB` (2 — `#1`)** | **Pure `1:05` Sprint Burn — Sub #1 Overall!** `#1` ran `Blackhand's Breadth + Rune of the Guard Captain` for maximum 65s burst! Open from Stealth + `Premed` + `Major Frenzy` + `BHB` + `Thistle Tea`, pop `Prep` at `~0:25` for instant 2nd `Shank` + `Premed` + `Vanish → Garrote`, and land `6` full Death Marks (don't cast a 7th at `<6s`!). |
| 3 | **Time-Lost Battalion** (`3339`) | **#1 OVERALL** | **`1,022.6`** (`Ananas Jaffa` / `taas se huutaa`) | `995.2` | `2:39` | **`12/8/31` (17 — `#1`)**, `13/7/31` (3) | `Wyrmthalak` (15 — `#1`), `Maelstrom` (10), `Vilebranch` (8), **`Guard Captain` (4 — `#1`)** | **Multi-Wave Endurance — Sub #1 Overall!** Sub's bleeds & `Death Mark` crush downtime between waves. **Watch target HP!** Never cast `Death Mark` on a dying wave mob (`<6s` TTL) — dump `Eviscerate` to finish dying adds and immediately `Premed` / `Vanish → Garrote` the next high-HP wave leader. `2× Major Frenzy` (`0:00` + `2:05`). |
| 4 | **Sylvestris and Stormwraith** (`3340`) | **#2** *(behind Fury)* | **`1,282.5`** (`Threeraqi Exhausted` / `Exhausted`) | `1,249.0` | `2:27` | `13/7/31` (9), `12/8/31` (9), **`14/6/31` (2 — `#1`)** | `Wyrmthalak` (12 — `#1`), **`Vilebranch` (10 — `#1`)**, `Maelstrom` (10), `Guard Captain` (6), `Wild God's Favor` (2) | **2-Target Boss Fight (Beast + Non-Humanoid).** Stay glued to your primary target for uninterrupted `Garrote + Rupture + Death Mark` cycling (`2× Major Frenzy` at `0:00` & `2:05`); drop `SAF-T Dynamite` / `Sapper` across both bosses. `Wild God's Favor [278487]` works if tunneling Stormwraith (Beast). |
| 5 | **Priestess of the Eclipse** (`3341`) | **#1 OVERALL** | **`1,416.2`** (`Cron Ics` / `Exhausted`) | `1,325.4` | `1:15` | `13/7/31` (10), `12/8/31` (7), **`14/6/31` (3 — `#1`)** | **`Royal Seal` (17 — `#1`)**, `Guard Captain` (7), **`Vilebranch` (6 — `#1`)**, `BHB` (3), `Chicken` (2) | **Humanoid + Outdoor `1:15` Burn — Sub #1 Overall (`+69` over #2 Fury)!** Pair **`Royal Seal [18465]` (`85%`)** + **`Vilebranch [270275]`** or **`Guard Captain [19120]`**! Pop `Premed + Major Frenzy + Thistle Tea` early, `Prep` mid-fight for double `Shank`/`Premed`, and watch `Lunar Mark` raid damage (`Phalanx` / `Feint` / healthstone). |
| 6 | **The Restoration of Ala'ro** (`3342`) | **#2** *(behind Fury)* | **`1,094.1`** (`Slezi Docheri` / `NONSTOP`) | `1,015.8` | `2:38` | `12/8/31` (12), **`13/7/31` (7 — `#1`)**, `14/6/31` (1) | **`Royal Seal` (15 — `#1`)**, `Guard Captain` (9), `Wyrmthalak` (7), `Vilebranch` (5), `Maelstrom` (3 — `#1`) | **Humanoid Waves + `Elder Minderel` Burn!** Equip **`Royal Seal [18465]` (`75%`)**. **CRITICAL SURVIVAL & UTILITY:** `Kick [1766]` Druid `Debilitate [1307882]` casts (remember: tab-Kicking does NOT drop your primary target's CPs!), dodge `Huntress Sylandris`'s `Lunar Rage [1306794]` (pop `Evasion [5277]` or step out!), and save `2nd Major Frenzy` + `Prep` for `Elder Minderel` before `Crystallize [1293889]`. |
| 7 | **Tracker Stillwind** (`3343`) | **#1 OVERALL** | **`1,293.6`** (`Apoc Il` / `Smooth`) | `1,236.1` | `2:02` | `12/8/31` (12), **`13/7/31` (7 — `#1`)**, `14/6/31` (1) | **`Royal Seal` (19 — `#1`)**, **`Vilebranch` (8 — `#1`)**, `Guard Captain` (8), `Wyrmthalak` (4) | **Humanoid + Outdoor Movement Fight — Sub #1 Overall (`+138` over #2 Fury)!** **`Royal Seal` (`95%`) + `Vilebranch`/`Guard Captain` (`80%` combined!)** crush here. Bleeds keep ticking during movement/disengages; use `Sprint [11305]` (resettable via `Prep`!) + `Enchant Boots - Speed [8737]` to maintain `95%+` melee uptime. |
| 8 | **Old Gloomlurker** (`3338`) | **#4** *(Fury/Enh/Arc cleave)* | **`1,332.6`** (`Masa Bosh` / `Vexillum`) | `1,260.5` | `1:44` | **`12/8/31` (13 — `#1`)**, `13/7/31` (4), `14/6/31` (2), `11/8/32` (1) | **`Wyrmthalak` (17 — `#1`)**, **`Maelstrom` (8 — `#1`)**, `Vilebranch` (6), `Guard Captain` (5) | **Non-Humanoid Boss + Cleave Adds.** Equip `Wyrmthalak + Maelstrom` (or `Vilebranch`). Stay strictly on boss for `Death Mark` + dual Bleeds and weave `SAF-T Dynamite` + `Sapper` whenever adds stack under Gloomlurker. Never start combat late! |
| 9 | **Gharalis the Abyssal** (`3345`) | **#1 OVERALL** | **`1,159.6`** (`Apoc Il` / `Smooth`) | `1,079.8` | `2:13` | **`13/7/31` (10 — `#1`)**, `12/8/31` (8), `14/6/31` (1), `?` (1) | **`Seal of the Dawn` (20/20! — `#1`)**, `Wyrmthalak` (8 — `#1`), `Maelstrom` (7), `Vilebranch` (3) | **UNDEAD BOSS — `100%` (`20/20`) `Seal of the Dawn [13209]` ADOPTION — Sub #1 Overall!** Also swap in Undead gear (`Bands of the Abyss [278435]`, `Tunic of the Restless [278449]`, `Wraithfang Knives [278260]`). Pure ST execution check: `2× Major Frenzy` (`0:00` & `2:00`), zero clipped Garrotes/Ruptures. |
| 10 | **Kathris the Haunted** (`3346`) | **#1 OVERALL** | **`1,339.6`** (`Apoc Il` / `Smooth`) | `1,244.8` | `1:41` | `12/8/31` (13), **`13/7/31` (7 — `#1`)** | **`Seal of the Dawn` (20/20! — `#1`)**, `Wyrmthalak` (13), `Maelstrom` (3), **`Vilebranch` (2 — `#1`)** | **UNDEAD + HAUNTED BOSS — `100%` (`20/20`) `Seal of the Dawn [13209]` — Sub #1 Overall!** Equip `Seal of the Dawn` + `Wyrmthalak` (or `Vilebranch` like `#1`!) + `Loop of Lingering Echoes [278433]` (Haunted bonus!). Crushes Combat by `+275.8` median DPS here! |
| 11 | **Council of Thorns** (`3347`) | **#17** *(4-target AoE pad)* | **`1,267.0`** (`Nameless One` / `Confrontation`) | `1,207.0` | `2:31` | **`12/8/31` (11 — `#1`)**, `13/7/31` (9) | **`Royal Seal` (18 — `#1`)**, **`Eranikus` (8 — `#1`)**, `Wyrmthalak` (4), `Guard Captain` (4), `Vilebranch` (4) | **4-Boss Humanoid Council + Treants!** Equip **`Royal Seal [18465]` (`90%`)** + **`Eranikus [10455]` (`40%`, `#1`!)** and pop `Eranikus` + `Sapper` + `SAF-T Dynamite` on stacked bosses/Treants! **CRITICAL:** Assign `Kick [1766]` rotation on `Tranquility [1280634]` (tab-Kick keeps primary CPs!), stay strictly behind your priority kill boss, and keep `Death Mark` rolling on CD (`1207` med still beats Combat by `+116` & Assa by `+170`!). |
| 12 | **Nythus the Dreambound** (`3348`) | **#1 OVERALL** | **`1,458.6`** (`Reiju Chwan` / `Hysteria`) | `1,411.1` | `2:30` | **`12/8/31` (10 — `#1`)**, `13/7/31` (9), `14/6/31` (1) | **`Wyrmthalak` (14 — `#1`)**, `Maelstrom` (8), `Vilebranch` (6), **`Royal Seal` (4 — `#1`)**, `Chicken` (4) | **`+100%` Damage `Dreamless Waking` Burn — Sub #1 Overall (`1,411` med)!** **SAVE `Major Frenzy Potion #2`, `Thistle Tea`, `Preparation`, `Premeditation`, `Vanish → Garrote`, and racial CD for `Dreamless Waking` (`+100%` dmg!)** — because stored Bleeds & Hemo are doubled during `Dreamless Waking`, `Death Mark` skyrockets straight to cap! **SURVIVAL:** Instantly hard-swap to `Crushing Bramble` (dump `Eviscerate`, never `Death Mark` if Bramble dies `<6s`!). |
| 13 | **The Wild King** (`3349`) | **#1 OVERALL** | **`1,362.9`** (`Noddle Xd` / `Salt`) | `1,286.8` | `3:09` | **`13/7/31` (10 — `#1`)**, `12/8/31` (9), `14/6/31` (1) | **`Royal Seal` (18 — `#1`)**, `Guard Captain` (8), `Vilebranch` (7), `Wyrmthalak` (3), **`Chicken` (2 — `#1`)** | **3:09 Humanoid Endurance Check — Sub #1 Overall (`+112` over #2 Fury)!** Equip **`Royal Seal [18465]` (`90%`)** + `Guard Captain`/`Vilebranch` (or **`Battle Chicken`** like `#1` `Noddle Xd`: `94.5%` Battle Squawk uptime, `15` Death Marks, `17` Shanks, `50` Hemos, `2× Major Frenzy` at `0:05` & `2:10`, `2× Premed`, `1× Thistle Tea`, `2× Eviscerate` only at kill end!). Zero SnD casts! |

### The Barrow Deeps (Zone `3003`, 10-Man — All 9 Bosses, `2026-12-30`)

> **Subtlety Zone Rank:** **#1 Overall DPS** (`1,192.9` avg Top-20 median, `1,300.6` avg `#1` — beats #2 Fury by `+51.8` DPS!). **#1 overall on `4 / 9` bosses**, **#2 on `3 / 9`**, **#3 on `2 / 9`**. Beats Combat on **`9 / 9`** bosses and Assassination on **`8 / 9`** (trailing Assa only on `Well of Sorrow`). See [The Barrow Deeps Guide](../bosses/barrow-deeps.md).

| # | Boss (Encounter ID) | Sub Rank | `#1` DPS (`Player` / `Guild`) | Top-20 Med | Med Dur | Dominant Talents | Top Trinkets (`n/20`) | Subtlety-Specific Tips, Cheese & Swap Rules |
| :-: | :--- | :-: | :--- | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **#3** *(Assa #1 at `1,926.4`!)* | **`1,819.2`** (`Lenaq Xd`) | `1,713.9` | `1:55` | **`12/8/31` (16 — `#1`)**, `13/7/31` (2), `12/7/32` (1), `14/6/31` (1) | **`Wyrmthalak` (18 — `#1`)**, `Maelstrom` (14), `Vilebranch` (4), **`HoJ` (3 — `#1`)** | **ONLY Phase 1 Boss Where Assassination Beats Subtlety (`1,926.4` vs. `1,713.9` med)!** Elemental / high-amp water fight where Poison + `Mutilate` double-dipping wins — consider swapping to [Assassination](./rogue-assassination.md) if dual-specced! If staying Sub: equip `Wyrmthalak + Maelstrom` (or `HoJ`), `Dreadmire Hatchet [278227]` (+vs Elementals), `Stillwater Striders [278930]` (water bonus!), and tunnel `Death Mark` on CD. |
| 2 | **Khalith the Dreadspinner** (`3489`) | **#2** *(behind Fury cleave)* | **`1,314.0`** (`Throne Sandeepsalot`) | `1,180.5` | `1:59` | `12/8/31` (11), **`13/7/31` (8 — `#1`)**, `12/7/32` (1) | `Wyrmthalak` (16), **`Maelstrom` (10 — `#1`)**, **`Wild God's Favor` (8 — `#1`)**, `BHB` (2) | **2-Target Beast Fight (`Khalith` + `Broodweaver Arrax`)!** Equip **`Wild God's Favor [278487]`** (`+90 AP vs Beasts`, `40%` adoption, `#1`!) + `Godhunter Grips [278390]` (`+AP vs Beasts`). **CRITICAL:** If targeted by `Fixate [1308207]`, kite cleanly (`Sprint` / `Vanish`); if anyone is trapped in `Coiled Gallows [1308194]`, swap immediately (use `Hemo + Eviscerate`, never `Death Mark`, so Gallows breaks in `<4s`!). |
| 3 | **Amethrax** (`3484`) | **#1 OVERALL** | **`1,278.8`** (`Mighty One` / `Element`) | `1,166.0` | `1:44` | `12/8/31` (13), **`13/7/31` (7 — `#1`)** | **`Wyrmthalak` (17 — `#1`)**, **`Maelstrom` (15 — `#1`)**, `BHB` (3), `HoJ` (3) | **Pure `1:44` Single-Target Elemental Check — Sub #1 Overall (`+110` over #2 Fury)!** Indoor fight (Forest trinkets inactive) → `Wyrmthalak + Maelstrom` (`85%` / `75%` adoption) + Skyborne `+5%` vs. Elementals + `Dreadmire Hatchet [278227]`! Strict textbook ST rotation: `10` Death Marks (`~5.8 CPM`), `1× Major Frenzy` + `Thistle Tea` + `Prep`. |
| 4 | **Elder Tangleclaw** (`3486`) | **#3** *(Enh / Fury cleave)* | **`1,410.5`** (`Stynkfist Prime` / `TTK`) | `1,213.2` | `1:41` | `13/7/31` (10), **`12/8/31` (9 — `#1`)**, `12/7/32` (1) | **`Royal Seal` (14 — `#1`)**, `Wyrmthalak` (13), **`BHB` (4 — `#1`)**, `Maelstrom` (4) | **Humanoid Boss + Add Waves!** Equip **`Royal Seal [18465]` (`70%`)** + `Wyrmthalak` (or `Blackhand's Breadth` for `1:41` burst like `#1`!). Anchor `Garrote + Rupture + Death Mark` on Tangleclaw and drop `SAF-T Dynamite` + `Sapper` on stacked adds. |
| 5 | **Chillhowl** (`3491`) | **#1 OVERALL** | **`1,402.2`** (`Sqwurrell Femboy` / `uh oh Forever`) | `1,280.1` | `1:19` | **`13/7/31` (10 — `#1`)**, `12/8/31` (5), `14/6/31` (4), `12/7/32` (1) | **`Wyrmthalak` (15 — `#1`)**, `Maelstrom` (7), `Wild God's Favor` (6), **`BHB` (5 — `#1`)** | **Short `1:19` Beast Sprint — Sub #1 Overall (`+111` over #2 Fury)!** Equip `Wyrmthalak` + **`Blackhand's Breadth`** (`#1`!) OR **`Wild God's Favor [278487]`** (`30%`, `+90 AP vs Beasts`) + `Godhunter Grips`. **PULL RULE:** Clear `Deepscar Seer` trash BEFORE pulling Chillhowl (WCL excludes Seer damage). Full opener burst (`Premed + Frenzy + BHB + Thistle Tea + early Prep`) to squeeze `7–8` full Death Marks into `79s`! |
| 6 | **Torment of the Sayaad** (`3485`) | **#2** *(behind Fury cleave)* | **`1,306.1`** (`Sqwurrell Femboy` / `uh oh Forever`) | `1,193.8` | `1:36` | `12/8/31` (11), **`13/7/31` (7 — `#1`)**, `14/6/31` (2) | **`Wyrmthalak` (17 — `#1`)**, `Maelstrom` (7), `Royal Seal` (6), **`BHB` (4 — `#1`)**, `Chicken` (3) | **Dual Demon Bosses (`Darlissa` + `Ravus`)!** Equip `Wyrmthalak` + `BHB` (`#1`!) or `Maelstrom` + Demon gear (`Vaelorian's Clutches [278264]`, `Quel'Shalla [276786]` + `Potion of Demon Slaying [9224]`). **TRAP:** Watch Mind Controls — NEVER accidentally `Death Mark` or `Sapper` an MC'd teammate! (`Blind`/`Gouge` MC'd healers if assigned.) |
| 7 | **Del'lynar Songwood** (`3487`) | **#1 OVERALL** | **`1,001.8`** (`Stynkfist Prime` / `TTK`) | `959.3` | `1:52` | **`12/8/31` (11 — `#1`)**, `13/7/31` (6), `14/6/31` (3) | **`Royal Seal` (19 — `#1`)**, `Wyrmthalak` (11), **`Maelstrom` (8 — `#1`)**, `Chicken` (2) | **Strict `1:47` 1-Cycle Humanoid DPS Race — Sub #1 Overall (`+125` over #2 Assa)!** Equip **`Royal Seal [18465]` (`95%`)** + `Wyrmthalak` / `Maelstrom`. Subtlety's bleeds tick right through `Arcane Orbs` / `Runic Tempest` movement! Use `Sprint` + `Enchant Boots - Speed` to stick to boss and push `Time Stop` before `1:43` (skips entire 2nd `Inexorable Advance`!). |
| 8 | **Sonya Darkhallow** (`3490`) | **#1 OVERALL** | **`897.2`** (`Nameless One` / `Confrontation`) | `858.1` | `4:19` | **`12/8/31` (11 — `#1`)**, `13/7/31` (8), `14/6/31` (1) | **`Wyrmthalak` (19 — `#1`)**, **`Royal Seal` (19 — `#1`)**, `Maelstrom` (2) | **4:19 Multi-Phase Humanoid Endurance — Sub #1 Overall (`+61` over #2 Assa, `+116` over Fury)!** **`95%` (`19/20`) lock on `Wyrmthalak + Royal Seal`!** Subtlety's `27s` Garrote + `22s` Rupture shine during `Enveloping Shadows` downtime phases! Refresh fresh bleeds just before phase breaks, use **`2× Major Frenzy`**, **`2–3× Premeditation`**, **`2× Vanish → Garrote`**, and never cast `Death Mark` within `6s` of an immunity/vanish phase! |
| 9 | **Umbrinoth** (`3488`) | **#2** *(behind Enh cleave)* | **`1,275.7`** (`Mighty One` / `Element`) | `1,171.1` | `7:31` | `12/8/31` (12), **`13/7/31` (7 — `#1`)**, `14/6/31` (1) | **`Wyrmthalak` (19 — `#1`)**, **`Maelstrom` (11 — `#1`)**, `Eranikus` (3), `Thaelemaches` (3) | **7:31 Demon Endurance + Add Waves (`Fel Imps`, `Felhunters`, `Felguards`)!** **`95%` `Wyrmthalak`** (gives Fire Res + huge 7.5-min proc value!) + `Maelstrom` (`55%`, `#1`!) + Demon gear (`Vaelorian's Clutches`, `Potion of Demon Slaying`). **3–4× `Major Frenzy`**, **`2× Thistle Tea`** (`5m` CD!), **`4× Premeditation`**, **`2–3× Vanish`**, **`1× Prep`**. Use `SAF-T Dynamite` + `Sapper` (or `Eranikus`) on stacked `Fel Imp` waves (`1:31` & `6:23`); never cast `Death Mark` on low-HP adds that die `<6s`! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

When auditing a Subtlety Rogue combat log, check these **12 high-signal failure modes** first (benchmarked directly against `#1` Bandalar `1,419.3 DPS` and `#1` Wild King `1,362.9 DPS`):

1. **Wasted `Slice and Dice [sp=6774]` Casts in Deep Sub (`31+` Sub):**
   - **Check:** Casts of `Slice and Dice [sp=6774 / 5171]` must be **`0`**.
   - **Impact:** Every `25`-Energy `Slice and Dice` steals Combo Points and Energy directly from `Death Mark` and `Rupture`. Both `#1` deep dives had **`0` SnD casts**.
2. **Low `Death Mark [sp=1325758]` CPM or Wasted `<6s` Detonations:**
   - **Check:** `Death Mark` has a `10s` CD (`6.0 CPM` ceiling). Top parses hit **`5.1–5.9 CPM`** (`51%–59%` debuff uptime, **`25%–27%` of total DPS**!). Also verify **`Hits == Casts`** (if `Hits < Casts`, the Rogue cast `Death Mark` within `6s` of boss/add death or immunity and lost `3,500–4,200` stored damage per whiff!).
   - **Red Flag:** `<4.5 CPM` on stationary ST bosses, `<20%` total damage share from `Death Mark`, or any `Death Mark` cast inside the final `6.0s` of a kill/add.
3. **Missed `Shank [sp=1329549]` Cooldowns or Casting `Shank` at `4–5` CP:**
   - **Check:** `Shank` is a `10s` CD (`6.0 CPM` ceiling); `#1` Bandalar hit **`5.9 CPM`** (`11` casts in `111s`) and `#1` Wild King hit **`5.8 CPM`** (`17` casts in `176s`).
   - **Red Flag:** `<5.0 CPM` on `Shank` (hemorrhages `+20` free Energy + `2` CP + `-10` finisher discount + MH Windfury procs every `10s`!), OR `Boot Knife [sp=1329285]` procs not matching `Shank` casts (missing `5/5 Boot Knife`), OR casting `Shank` at `4–5` CP (overcapping Combo Points!).
4. **Low `Garrote [sp=11290]` / `Rupture [sp=11275]` / `Hemorrhage [sp=16511]` Uptime (or Missing `Blood Splatter`):**
   - **Check:** `#1` Bandalar achieved **`97.0%` Garrote**, **`93.4%` Rupture**, and **`96.1%` Hemorrhage** uptime (`#1` Wild King: `87.4%` / `82.8%` / `98.1%`). Verify `Garrote` runs `9` ticks (`27s`) per cast — if it only ticks `6×` (`18s`), the Rogue forgot **`1/1 Blood Splatter [sp=1329256]`**!
   - **Red Flag:** `<80%` Garrote or Rupture uptime on ST bosses, `<90%` Hemo debuff uptime (loses `+40%` bleed damage!), or spamming `Ghostly Strike [sp=14278]` on CD while `>7s` remain on Garrote (wasting `[sp=1329326]`!).
5. **Unused or Poorly Timed `Preparation [sp=14185]` / `Vanish [sp=1857]` / `Premeditation [sp=14183]`:**
   - **Check:** Verify `Premeditation` is used pre-pull (`-2s`) AND on its `2m` CD (plus reset by `Prep`), `Vanish` is used offensively to cover a missed `Ghostly Strike` or refresh `Garrote`, and `Preparation` is cast ONLY when `Shank`, `Premeditation`, and `Ghostly Strike` are all on CD (never hold `Prep` until the fight ends unused!).
6. **Sub-4-CP Finishers or Mid-Fight `Eviscerate [sp=11300 / 31016]` Spam:**
   - **Check:** `Death Mark` and `Rupture` must be cast at **`4–5` CP** (a `1–3` CP Death Mark slashes both storage rate and damage cap!). `Eviscerate` should ONLY appear in the final `6.0s` of a boss or on dying `<6s` priority adds (`0` casts on `#1` Bandalar; `2` final-6s dumps on `#1` Wild King).
7. **Missing Dual `Elemental Sharpening Stone [item=18262]` or Missing One Hand's Poison:**
   - **Check:** Inspect Gear (`"Critical +2%"` on BOTH MH & OH!) AND Damage Done for **both** `Deadly Poison IV [sp=11354]` AND `Instant Poison VI [sp=11337]` (or intentional dual Deadly). Because Forever triple-stacks **Poisons + Sharpening Stones + Windfury**, missing either stone forfeits **`+2%` sheet Melee Crit (`EV-0310`)** AND directly lowers **`Death Mark`'s cap**!
8. **Wrong Spec / Obsolete `Hemo Seal Fate` (`28/2/21`) or Missing `Coup de Grace` / `Efficient Strikes`:**
   - **Check:** Talent split MUST be **`12/8/31`**, **`13/7/31`**, or **`14/6/31`** with `3/3 Coup de Grace [14162]`, `2/2 Efficient Strikes [13732]`, `1/1 Blood Splatter [1329256]`, `5/5 Boot Knife [1329286]`, and `1/1 Death Mark [1316709]`. Flag any `28/2/21` (`0/440` Top-20) or missing `3/3 Coup de Grace` (`-20%` Death Mark!).
9. **Wrong Boss-Type / Zone-Tag Trinkets:**
   - **Check:** Verify **`Seal of the Dawn [13209]`** on `Gharalis` & `Kathris` (`100%` Top-20!), **`Royal Seal of Eldre'Thalas [18465]`** on all Humanoid bosses (`Bandalar`, `Eclipse`, `Ala'ro`, `Stillwind`, `Council`, `Wild King`, `Tangleclaw`, `Del'lynar`, `Sonya`), **`Vilebranch [270275]` / `Guard Captain [19120]`** in outdoor Hyjal, **`Wild God's Favor [278487]`** on Beasts (`Khalith`, `Chillhowl`), and **`Eranikus [10455]`** on `Bandalar` / `Council`.
10. **Missing Natural Raid Flask, `+20 Agi` Well Fed `[sp=1248420]`, or `Thistle Tea [sp=9512]` / `Major Frenzy [sp=1251940]`:**
    - **Check Exact Spell IDs:** Look for `Flask of Natural Aggression [sp=1293741]` (`+2%` Crit) or `Natural Precision [sp=1293742]` (`+2%` Exp), `Elixir of the Mongoose [sp=17538]`, `Juju Power [sp=16323]` / `Greater Strength [sp=11405]`, `Juju Might [sp=16329]` / `Winterfall Firewater [sp=17038]`, and **`Well Fed [sp=1248420]`** (`+20` Agi — **do NOT accept `Well Fed XP Boost [sp=1243969]` alone!**). Verify **`Thistle Tea [sp=9512]`** (`1×` per boss, `2×` on `Umbrinoth`) and **`Major Frenzy Potion [sp=1251940]`** (`1×` `<2m`, `2×` `2:15+`, `3–4×` `Umbrinoth`).
11. **Non-Optimal Weapon Speed / Enchants or Missing 5pc Grimstitch Synergy:**
    - **Check:** Slow high-damage MH (`2.5–2.9s`, e.g., `Deathbringer`, `Deepscar`, `Yjn'raathma`, `Rumination`) — flag fast `1.5–1.8s` daggers/swords in MH (cripples `Hemorrhage` & `Windfury`!). Flag missing `Crusader [ench=1900]` on MH (and prefer dual `Crusader` over `+15 Agi` OH), missing `+5 Agi` Neck `[ench=904]` / `+9 Agi` Bracer `[ench=7656]` / `+10 Agi` Gloves `[ench=8206]`, or wearing `4pc Grimstitch` when a 5th piece is available (`-5` Energy Death Mark!).
12. **Zero Engineering Explosives on Cleave/Add Bosses (`Bandalar`, `Council`, `Gloomlurker`, `Umbrinoth`) or Wasted `Poised [sp=1328826]`:**
    - **Check:** Verify `SAF-T Clever Dynamite [sp=1269282]` / `Goblin Sapper Charge [sp=13241]` on stacked add fights (`#1` Bandalar gained `+21.9 DPS` from `2× SAF-T Dynamite` alone!). Also check `0.00s–2.00s` cast log: opening with `Shank` (`5` Energy) instead of `Garrote`/`Ghostly Strike` throws away `Poised [sp=1328826]`'s `-10` Energy discount!
