# Feral Cat Druid — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Sim Commit:** `3fd7059` (`wowsims/forever`) | **Live Meta:** `2026-12-30` (`Hyjal Summit` 20m & `The Barrow Deeps` 10m Top-20)  
> **Primary APL:** [adaptive.apl.siml](../apls/druid/feralcat/adaptive.apl.siml) | **Bear Flex APL:** [feralbear/adaptive.apl.siml](../apls/druid/feralbear/adaptive.apl.siml)  
> **Cross-References:** [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit](../bosses/hyjal-summit.md) · [The Barrow Deeps](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)  
> **Sibling Specs:** [Guardian Bear Druid](./druid-guardian.md) · [Balance Druid](./druid-balance.md) · [Restoration Druid](./druid-restoration.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

In Classic+ Forever (Patch `1.60.1`), Feral Cat Druid is a **weapon-scaling, bleed-amplified, cooldown-gated Energy striker** that ranks **#11 of 20 DPS specs in 20-man Hyjal Summit** (`1,064.5` avg Top-20 median / `1,145.6` avg `#1`) and climbs to **#6 of 20 DPS specs in 10-man The Barrow Deeps** (`1,025.0` avg Top-20 median / `1,172.0` avg `#1`). Beyond competitive single-target DPS, Cat brings raidwide `+3%` melee & spell crit ([`Leader of the Pack`](#leader-of-the-pack)), armor shred (`Faerie Fire`), combat resurrection (`Rebirth`), `Innervate`, and instant Bear off-tanking without leaving melee gear.

### Core Classic+ Forever Reworks (Verified from `wowsims/forever` Go Engine & Spell DB)

1. **Powershifting Replaced by `Shifting Power [sp=1322605]` + Reworked `Furor [sp=17056]`:**
   - **Vanilla Powershifting is dead.** `Furor [sp=17056]` (moved to Feral Row 1, swapping places with `Heart of the Wild`) no longer grants flat `40` Energy on entering Cat Form. Instead, shifting into Cat Form restores `20%/40%/60%/80%/100%` of your **stored Cat Energy** plus `2/4/6/8/10` Energy per second spent outside Bear/Dire Bear Form (capped at `20..100` Energy). **In Bear/Dire Bear Form, stored Cat Energy pauses regeneration** (`forms.go:pauseCatEnergy`), preserving your exact Energy pool for when you return to Cat.
   - **`Shifting Power [sp=1322605]`** (31-pt Feral capstone, Cat Form only, **1.00s Cat GCD**, **8.00s CD**) spends `55%` of base mana (reduced `10/20/30%` by `Natural Shapeshifter` or `-40` flat by `Idol of Shifting Tides`) to grant **`+40` Energy** (`+45` with `Wolfshead Helm [item=8345]`).
   - **October 8 Hotfix:** `Shifting Power` **cannot be cast at 100 Energy** (`shifting_power.go`).
   - **Threat Quirks:** `Shifting Power` generates `0.5` split threat per Energy gained, **unscaled by Cat Form's `-29%` threat modifier** (`Cat Form (Passive) [sp=3025]`).
   - **`Wolfshead Helm [item=8345]` is Obsolete in Raids:** Its Forever equip effect (`[sp=17768]`) only adds **`+5` Energy** to `Shifting Power` (once every `8s`, NOT every `1.5s` powershift) and `+50%` instant Rage (`+5` Rage) to `Enrage`. Simming `Wolfshead Helm` loses **`-28.6 DPS`** vs pre-raid `Feralheart Cap [item=226792]` (`844.67` vs `873.26 DPS`) because it has zero level-60 stats and breaks 4pc Feralheart.

2. **Weapon DPS, Weapon Enchants, Weightstones & Windfury Totem ALL Scale the Cat Paw (`forms.go` & `imbue_test.go`):**
   - Cat Form's `1.00s` base auto-attack paw derives its damage range directly from the equipped main-hand weapon's **unrounded table DPS** with `±20%` (`0.4` total) variance (`pawMin = floor(0.8 * DPS)`, `pawMax = round(1.2 * DPS)`), **then adds flat permanent weapon enchants (`Enchant 2H Weapon - Superior Impact [sp=20030]` = `+9`) AND temporary weapon stones (`Dense Weightstone [item=12643]` / `Dense Sharpening Stone [item=12404]` = `+8`) directly onto every `1.00s` paw swing — independent of the weapon's listed speed!**
   - That `+17` flat weapon damage on a `1.00s` paw equals `+17` base white DPS *before* haste, crit, `Naturalist`, `Windfury`, and **`Shred`'s `200%` weapon-damage multiplier**!
   - **Windfury Totem (`[sp=10610]`) & Flametongue Totem BOTH work in Cat Form AND stack with Weightstones/Sharpening Stones** (`imbue_test.go`) because Forever weapon totems are party auras rather than temporary main-hand enchants. In live `#1` logs, `Windfury Totem` alone accounts for **`7.3%–7.8%` of total Cat DPS (`88–96 DPS`)**.

3. **Bleeds Can Crit, Read Attack Power Dynamically on Every Tick & Power `Rend and Tear [sp=1223246]`:**
   - **Bleed Ticks Crit:** Both `Rake [sp=9904]` and `Rip [sp=9896]` periodic ticks roll melee crit (observed at **`40.9%–51.6%` tick crit** in `#1` Bandalar & Wild King logs!).
   - **Dynamic AP (No AP Snapshotting!):** Both `Rake` (`rake.go`) and `Rip` (`rip.go`) read `MeleeAttackPower` **on each individual tick**, not at cast time. Popping `Mighty Rage Potion` or AP procs immediately buffs already-active `Rake` and `Rip` ticks.
   - **CRITICAL `Rip [sp=9896]` 4-CP AP Cap (`rip.go`):** `Rip` ticks every `2.0s` for `12.0s` (`6` ticks; `14.0s` / `7` ticks with `Idol of the Dream [item=220606]`). While base damage (`19 + 31.9 * CP` per tick) scales through 5 CP, **`Rip`'s Attack Power coefficient (`0.0114 * AP * min(CP, 4)` per tick) caps at 4 Combo Points!** The 5th CP adds `+31.9` base damage/tick (`+191.4` over `12s` before multipliers), **not** additional AP scaling.
   - **`Rake [sp=9904]` Ignores Armor (`rake.go`):** Neither `Rake`'s initial hit (`76 + 0.065 * AP`) nor its 3 periodic ticks (`42 + 0.065 * AP` every `3.0s` for `9.0s`) are reduced by target Armor.
   - **`Rend and Tear [sp=1223246]`:** Increases damage of your melee abilities (`Shred`, `Claw`, `Ravage`, `Ferocious Bite`, `Rake` hit & ticks, `Rip` ticks, `Pounce Bleed` ticks) on bleeding targets by **`3%/6%/9%/12%/15%`** (verified from Forever Patch `1.60.1` trait-tree curve in `spells_auto_gen.go` — see discrepancy callout below!). **Any player's bleed** (`Rake`, `Rip`, `Lacerate`, `Deep Wounds`, `Garrote`, `Rupture`, another Druid's bleed) activates it, and a bleed's own ticks count themselves as bleeding. Does NOT function on Bleed-Immune targets.

4. **`Predatory Discipline [sp=1328613]` Completely Reinvents `Ferocious Bite`:**
   - **Forever Custom Talent (`ferocious_bite.go`):** *"Your Ferocious Bite ability no longer converts extra Energy into damage, but still deals extra damage based on your excess Energy."*
   - Mechanically, `Ferocious Bite` costs only its base **`35` Energy** (or `0` with Clearcasting), **keeps ALL remaining Energy above 35**, AND still receives the full bonus damage (`3.1` dmg/excess Energy on Rank 5 `[sp=22829]`; `3.3` on Book Rank 6 `[sp=31018]`, plus `0.037 * CP * AP`, scaled by `Rend and Tear` & `Natural Instinct`)!
   - **Result:** Pooling to `65–85` Energy before pressing `Ferocious Bite` mid-fight while `Rip` is already ticking turns `Ferocious Bite` into an absurdly efficient DPET nuke (`7.4%–9.7%` of `#1` raid DPS, averaging `2.4k–3.1k` per cast!).

5. **New Passive `Poised [sp=1328829]` (`[sp=1328827]` Buff):**
   - While at `100` Energy out of combat, grants `Poised [sp=1328827]`, reducing the Energy cost of your **first Cat ability by `10` Energy** (`Ravage` `60→50`, `Shred` `42→32`, `Rake` `35→25`).
   - **Interaction:** A `Clearcasting`-free cast **preserves `Poised`** for the next paid cast (`poised.go`), whereas a missed/dodged/parried paid cast consumes `Poised`.

6. **Baseline `Omen of Clarity [sp=16864]` (`Clearcasting [sp=16870]`):**
   - Baseline passive for all Druids (`2.0` base RPPM, **`10.0s` ICD**).
   - **Speed Scaling (`omen_of_clarity.go`):** Auto-attacks and melee specials roll chance as `2.0 * swingSpeed / 60` (`3.33%` per hit in Cat Form's `1.0s` paw; haste does NOT alter proc chance per swing, so haste increases procs/min via more swings!).
   - **October 15 Hotfix:** `Faerie Fire` cast **in Cat/Bear/Dire Bear Form NO LONGER procs Omen of Clarity**. Out-of-combat humanoid/caster spells (e.g., `Mark of the Wild`, `Thorns`, `Rejuvenation`) CAN still fish a **pre-pull `Clearcasting`** (`+9.3 DPS` on `180s` fights, `+15.2 DPS` on short fights in `TestFeralCat.results`!).

7. **No `Tiger's Fury` and No `Mangle` in Forever Cat Rotation:**
   - **`Mangle` does not exist** in Classic+ Forever (Bears received `Lacerate [sp=414644]` and `Primal Bite [sp=407995]` instead; Cats use `Shred [sp=9830]` behind or `Claw [sp=9850]` from front).
   - **`Tiger's Fury` is unused/removed** from Forever Cat gameplay (absent from the Forever `spells_auto_gen.go` sim table, Wowhead 1.60.1 guide, and 100% of live `#1` parses; `Shifting Power` + `Predatory Discipline` fill the Energy-burst design slot).

8. **Critical Raid Utility & Aura Stacking Changes:**
   - <a id="leader-of-the-pack"></a>**`Leader of the Pack [sp=17007]` (buff `[sp=24932]`):** Now **raidwide (45 yd)** and grants **`+3%` melee AND spell crit**, sharing the exclusive `RaidCrit` category with `Moonkin Aura [sp=24907]`. Positioning matters: if a Balance Druid and Feral Druid are at opposite ends of a boss, melee near the Balance Druid can flip between `Moonkin Aura` and `Leader of the Pack`, though both grant identical `3%` universal crit.
   - **`Faerie Fire [sp=9907]` vs `Curse of Recklessness`:** Merged into baseline `Faerie Fire` (free & `6.0s` CD with `1.0s` Cat GCD while shapeshifted; `115` mana & `0s` CD in humanoid). **`Faerie Fire` (`-505` armor) and `Curse of Recklessness` (`-640` armor) are MUTUALLY EXCLUSIVE (`MinorArmorReduction`) in Classic+ Forever** (`debuffs_auto_gen.go`). If a Warlock maintains `Curse of Recklessness`, the Feral Druid does **not** need to spend Cat GCDs on `Faerie Fire`; if no Warlock runs `CoR` (common in 10m and 20m melee-light comps), the Feral maintains `95%+` `Faerie Fire` uptime.
   - **Consumables & `Barkskin [sp=22812]` Usable in Cat Form:** Potions (`Mighty Rage`, `Major Mana`), `Thistle Tea`, `Demonic/Dark Runes`, **`Goblin Sapper Charge`**, and `Barkskin` (`-20%` physical damage taken, usable while stunned/feared/incapacitated!) can ALL be used **without breaking Cat Form** (`mechanics_test.go`). **Warning:** Drinking elixirs (`Mongoose`, `Firewater`) mid-combat DOES break Cat Form!

### Core Cat Ability Reference Table (Level 60, Talented `8/33/10` or `9/32/10`)

| Ability (Max Rank) | Spell ID | Base / Talented Cost | GCD / CD | Forever Mechanics & Scaling (`spells_auto_gen.go`) |
| :--- | :---: | :---: | :---: | :--- |
| **`Shred` (R5)** | `9830` | `60` → **`42` Energy** (`3/3 Shredding Attacks`) | `1.0s` / — | `200%` paw dmg + `80`, `+1` CP (+1 extra on crit via `2/2 Blood Frenzy`). **Must be behind target.** Scales with `Savage Fury (+10%)`, `Rend and Tear`, `Natural Instinct (+20% crit dmg)`. |
| **`Claw` (R5)** | `9850` | `45` → **`40` Energy** (`5/5 Ferocity`) | `1.0s` / — | `140%` paw dmg + `115`, `+1` CP. Front-facing fallback only — being forced into `Claw` costs **`-15.1%` DPS (`-131.8 DPS` in sim)**. |
| **`Rake` (R4)** | `9904` | `40` → **`35` Energy** (`5/5 Ferocity`) | `1.0s` / — | Direct hit `76 + 0.065*AP` + `3` ticks over `9s` (`42 + 0.065*AP` per `3s` tick), `+1` CP. **Ignores Armor**, ticks **crit**, reads **dynamic AP**, scales with `Savage Fury`, `Genesis (+10%)`, `Rend and Tear`. |
| **`Rip` (R6)** | `9896` | **`30` Energy** + `1–5` CP | `1.0s` / — | `6` ticks over `12s` (`7` ticks / `14s` w/ `Idol of the Dream`): `(19 + 31.9*CP + 0.0114*min(CP,4)*AP)`/tick. **Ignores Armor**, ticks **crit**, **dynamic AP**, **AP scaling caps at 4 CP**. |
| **`Ferocious Bite` (R5 / Book R6)** | `22829` / `31018` | **`35` Energy** + `1–5` CP | `1.0s` / — | R5: `87 + 160*CP + 3.1*excessEnergy + 0.037*CP*AP` (R6 Book: `102 + 181*CP + 3.3*excessEnergy + 0.037*CP*AP`). With **`Predatory Discipline`**, **keeps ALL excess Energy!** |
| **`Ravage` (R4)** | `9867` | **`60` Energy** (`50` w/ `Poised`) | `1.0s` / — | `435%` paw dmg + `98`, `+1` CP. Requires `Prowl [sp=9913]` (NOT `Shadowmeld`) + behind target. **Cannot be dodged, parried, or blocked.** |
| **`Pounce` (R3)** | `9827` (`9826` dot) | **`50` Energy** (`40` w/ `Poised`) | `1.0s` / — | `2s` stun + `18s` bleed (`31 + 0.025*AP` / `3s` tick), `+1` CP. PvP / stun utility only — `Ravage` is far stronger on raid bosses. |
| **`Shifting Power`** | `1322605` | `55%` Base Mana (`~684` mana) | `1.0s` / **`8.0s`** (`7.0s` w/ 5pc T1, `7.5s` w/ Howling Idol) | Grants **`+40` Energy** (`+45` w/ Wolfshead). Cannot be cast at `100` Energy. |
| **`Faerie Fire` (R4)** | `9907` | **`0` cost in Cat/Bear** (`115` mana humanoid) | `1.0s` Cat / `6.0s` CD in form | `-505` Armor for `40s`. Mutually exclusive with `Curse of Recklessness`. Does **not** proc `Omen of Clarity` while shapeshifted. |
| **`Feral Charge (Cat)`** | `414924` (`1238122`) | **`0` Energy** | `1.5s` / `30s` (shared w/ Bear Charge) | `8–25 yd` leap **behind target**. Does not consume `Clearcasting`. |

---

### Guide vs. Sim vs. Live Top-20 Discrepancies (Read First!)

> [!WARNING]
> The Wowhead Patch `1.60.1` Feral Druid DPS guide contains **multiple major inaccuracies and omissions** that directly contradict both `wowsims/forever` game-file code and live `2026-12-30` Top-20 WCL logs. Analysts must audit against **Sim + Live Top-20**, never the Wowhead guide alone:

| Topic | Wowhead 1.60.1 Guide Claim | Wowsims Forever (`3fd7059`) & Game Files | Live Top-20 Meta (`2026-12-30`) | Verdict for Raid Audits |
| :--- | :--- | :--- | :--- | :--- |
| **Hit Talents & Hit Cap** | Stats page falsely claims *"Feral Druids do not have any hit chance increases from talents, so all 8% must come from gear."* | **`Nature's Reach [sp=16819]` grants `+2%` (1/2) or `+4%` (2/2) Melee & Spell Hit!** (`talents_balance.go`). | **`9/32/10`** (`2/2` Reach = `4%` hit) = `158/260` (`60.8%`) Hyjal & `102/180` (`56.7%`) Barrow; **`8/33/10`** (`1/2` Reach = `2%` hit) = `101/260` (`38.8%`) Hyjal & `71/180` (`39.4%`) Barrow. | **Gear hit target is ONLY `4%` (`40` rating) in `9/32/10` or `6%` (`60` rating) in `8/33/10`!** Flag over-capped hit gear. |
| **`Rend and Tear` & `Blood Frenzy` Numbers** | Claims `Rend and Tear` is `4–20%` and `Blood Frenzy` is `50%` extra CP. | Patch `1.60.1` talent curves: **`Rend and Tear` = `3%/6%/9%/12%/15%`** (`+3%`/pt); **`Blood Frenzy` = `50%/100%`** extra CP on builder crits (`spells_auto_gen.go`). | Both `#1` Bandalar & `#1` Wild King take `2/2 Blood Frenzy` (`100%` CP on crit) + `5/5 Rend and Tear` (`15%`). | Each extra point in `Rend and Tear` is `+3%` (not `+4%`); `Blood Frenzy` `2/2` guarantees 2 CP per crit builder. |
| **Mid-Fight `Ferocious Bite` (`Predatory Discipline`)** | Completely omits `Predatory Discipline [sp=1328613]` and says only use Bite when target has `<=3s` left. | `Predatory Discipline` **keeps all excess Energy** on Bite; APL actively weaves **high-Energy mid-fight Bites** whenever `Rip` has `>=4s` left. | `#1` Bandalar cast `4` Bites (`2.3 CPM`, `7.4%` dmg); `#1` Wild King cast **`7` Bites (`2.3 CPM`, `9.7%` dmg, `3.1k` avg)**. | **Mid-fight Bite weaving is mandatory.** Zero mid-fight Bites = major DPS loss; Bite at low Energy or over Rip = audit flag. |
| **4pc Feralheart (T0.5) vs. "True BiS"** | Guide "True BiS" drops Feralheart entirely for off-pieces (`Thaloruun`, `Theramore`, `Stillwater`) or 5pc T1 `Grovekeeper`. | Default Sim preset wears **4pc Feralheart (`Cap`, `Epaulets`, `Bands`, `Walkers`)** for `Nature's Bounty [sp=27784]` (`20` Energy / `5s` proc off white swings, `1.0` RPPM). | **BOTH `#1` Bandalar & `#1` Wild King wear 4pc Feralheart (`Cap/Epaulets/Bands/Walkers`)** — `18.43%` `Nature's Bounty` uptime on Wild King! | **4pc Feralheart Energy proc is still live raid BiS** until full top-end epics overcome its Energy economy. |
| **BiS Trinkets (Hyjal vs. Barrow Deeps)** | Guide lists `Blackhand's Breadth` + `Behemoth Bones` unconditionally (ignores biome/mob bonuses). | `Blackhand's Breadth` is **`+1%` crit passive + `+5%` crit target mark on-use (`20s` / `5m` CD)**; `Vilebranch`/`Guard Captain` give **`+42` AP + `7` Hit in Forest/Grassland (Hyjal)**; `Seal of the Dawn` = `+78` AP vs Undead. | **Hyjal Top-20:** `Blackhand's` `240/260 (92.3%)`, `Vilebranch+GuardCapt` `172/260 (66.2%)`, `Seal of the Dawn` `38/40 (95%)` on Gharalis/Kathris, `Behemoth Bones` ONLY `14/260 (5.4%)`! **Barrow Top-20:** `Behemoth Bones` surges to `89/180 (49.4%)`. | **Swap trinkets by zone & boss mob type!** Wearing `Behemoth Bones` in Hyjal instead of `Vilebranch`/`Guard Captain`/`Seal`/`Chicken` is a clear downgrade. |
| **BiS Idol** | Guide recommends `Idol of the Dream [220606]` (`+2s` Rip) and ignores `Idol of Primal Attraction [278969]`. | `Idol of Primal Attraction` (`+1s` Rake per Shred, **`+3s` vs Demons**) beats `Idol of the Dream` in sim (`874.00` vs `873.26` even vs non-Demon!). | `#1` Wild King wore **`Idol of Primal Attraction`** (`14` Rake casts → **`62` ticks = `4.43` ticks/cast, `92.5%` uptime**); `#1` Bandalar wore `Idol of the Dream` (`12` casts → `31` ticks). | **`Idol of Primal Attraction [278969]` is Raid BiS** (mandatory vs Demons like Torment & Umbrinoth); `Idol of the Dream` is Pre-Raid / alternate BiS. |
| **Gloves Enchant & Spell-Power Elixirs** | Guide lists `Gloves - Greater Agility [sp=20012]` (`+7` Agi in Vanilla) and omits `Flask of Natural Aggression` and SP elixirs. | In Forever, `Enchant Gloves - Greater Agility [sp=20012]` (effect ID `8206`) grants **`+10 Agility`**! Sim also stacks `Flask of Natural Aggression`, `Greater Arcane Elixir`, and `Elixir of Fire Power` to buff `Dragonbreath Chili` + `Sapper`. | **BOTH `#1` Bandalar & `#1` Wild King run `Flask of Natural Aggression [sp=1293741]`, `Agility +10 (8206)` gloves, `Mighty Rage Potion`, `Thistle Tea`, `Sapper`, and `Dragonbreath Chili`** (`#1` Bandalar also stacked `Greater Arcane Elixir` + `Elixir of Fire Power`!). | Verify **`Flask of Natural Aggression [sp=1293741]`**, **`Agility +10` (`8206`)** gloves, **`Mighty Rage Potion [sp=17528]`**, and **`Thistle Tea [sp=9512]`**. |

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

Every competitive Classic+ Forever Feral Cat build shares **49 locked talent points** (`8/32/10` minus the 1 flex point across Balance/Feral), with the entire live meta boiling down to a **single-point trade-off** between **`9/32/10`** and **`8/33/10`**:

### Decoded Core Talent Builds

| Build | Talent String (`wowsims`) | Exact Tree Allocation | When to Run It |
| :--- | :--- | :--- | :--- |
| **`9/32/10` Hit-Flex Cat** *(Wowhead PvE / Live Majority)* | `050022-53200032123012124001-055` | **Bal (9):** `Genesis 5/5`, `Nature's Majesty 2/2`, **`Nature's Reach 2/2` (`+4%` Hit)**<br>**Feral (32):** `Ferocity 5/5`, `Furor 3/5`, `Feral Swiftness 2/2`, `Shredding Attacks 3/3`, `Savage Fury 2/2`, `Feral Charge 1/1`, `Sharpened Claws 2/2`, `Predatory Strikes 3/3`, `Predatory Discipline 1/1`, `Blood Frenzy 2/2`, `Leader of the Pack 1/1`, `Natural Instinct 2/2`, **`Rend and Tear 4/5` (`12%`)**, `Shifting Power 1/1`<br>**Resto (10):** `Heart of the Wild 5/5`, `Naturalist 5/5` | **Default when gear has `4.0%–5.9%` Hit** (e.g., wearing 4pc Feralheart + `Don Julio's Band` + `Cutthroat's Signet` + `Vilebranch`/`Guard Captain` or swapping off hit trinkets onto `Seal of the Dawn` / `Behemoth Bones` / `Battle Chicken`). Frees 2% gear hit budget for Crit/Agi/AP/Str pieces. |
| **`8/33/10` Max-Bleed Cat** *(Wowsims Default / `#1` Bandalar & `#1` Wild King)* | `050021-53200032123012125001-055` | Identical to `9/32/10`, moving **1 point from `Nature's Reach` (`2/2 → 1/2`, `-2%` Hit)** into **`Rend and Tear` (`4/5 → 5/5`, `+3%` damage on bleeding targets, `12% → 15%`)**. | **BiS throughput once your gear reaches `>=6.0%` Hit** (e.g., `Don Julio's` 1% + `Cutthroat's` 1% + `Vest of the Lightless Sky` 1% + `Godhunter Grips` 0.5% + `Cloak of the Unerring` 1% + `Gloomrunner's Ring` 1.5% + `Vilebranch`/`Guard Captain` 0.7%), or when running `8/33/10` in high-gear raids. Beats `9/32/10` by ~`+1.5%–2.2%` when hit-capped! |
| **`8/33/10` or `9/32/10` Hybrid Off-Tank** *(Sim / Wowhead Hybrid — **NOT** used in Top-20 Cat)* | `050012-50230302123110125011-055` *(Sim)* / `050022-50230302123110124011-055` *(Wowhead)* | Drops `Furor 3/5`, `Shredding Attacks 3/3`, `Blood Frenzy 2/2` to pick up `Feral Instinct 3/3`, `Thick Hide 3/3`, `Lacerate 1/1`, `Primal Bite 1/1`. **Uses `Claw` instead of `Shred` in Cat!** | **Only for dedicated Guardian Main/Off-Tanks who Cat-weave (`~5.5%` lower Cat DPS in sim: `825.2` vs `872.7 DPS`).** See [Guardian Bear Druid](./druid-guardian.md). **NEVER run full `0/41/10` Bear talents while DPSing in Cat!** |

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Hyjal Summit Top-20 (`n=260`) | Barrow Deeps Top-20 (`n=180`) | Key Notes & Boss Swaps |
| :--- | :---: | :---: | :--- |
| **`9/32/10`** (`2/2` Reach, `4/5` Rend & Tear) | **`158 / 260` (`60.8%`)** | **`102 / 180` (`56.7%`)** | Majority build on **12 of 13 Hyjal bosses** and **6 of 9 Barrow bosses**; won **10/13 Hyjal `#1`s** and **6/9 Barrow `#1`s**. |
| **`8/33/10`** (`1/2` Reach, `5/5` Rend & Tear) | **`101 / 260` (`38.8%`)** | **`71 / 180` (`39.4%`)** | Majority on **Kathris (`13/20`)**, **Khalith (`10/20`)**, tied on **Chillhowl (`10/20`)** & **Umbrinoth (`10/20`)**; won **#1 Bandalar**, **#1 Ala'ro**, **#1 Council**, **#1 Wild King**, **#1 Khalith**, **#1 Chillhowl**, **#1 Sonya**! |
| **`9/33/9`** (`4/5` Naturalist, `5/5` Rend & Tear) | `1 / 260` (`0.4%`) | `5 / 180` (`2.8%`) | Niche swap trading `1/5 Naturalist` (`-2%` all dmg, which affects whites + WF) for `5/5 Rend & Tear` (`+3%` melee abilities only) — mathematically inferior to `8/33/10` when hit-capped. |
| **`9/31/11`** (`1/3` Natural Shapeshifter/Reflection) | `0 / 260` (`0.0%`) | `2 / 180` (`1.1%`) | Rare mana-conservation variant seen only on `Sonya Darkhallow` (`4:22` fight). |

**Flex-Point Rule & Cat-Bear Flexing:**
- **Never respec to `0/41/10` Bear talents if you spend `>50%` of a fight in Cat Form!** Losing `Shredding Attacks 3/3` (`Shred` jumps from `42` to `60` Energy), `Genesis 5/5`, and `Nature's Majesty 2/2` craters Cat output by **`-300+ DPS`**. On bosses requiring brief 3rd-tank windows (e.g., *The Wild King* Phase 3 `Dire Laceration`), stay in **`8/33/10` or `9/32/10`** Cat talents, shift to Dire Bear Form (`Furor 3/5` gives `60%` chance for `10` Rage and preserves `60%` of stored Cat Energy!), hold threat with `Growl`/`Maul`/`Swipe`/`Faerie Fire`, and shift back to Cat when your tank window ends.
- **Zero-Flexibility Core:** `Ferocity 5/5`, `Shredding Attacks 3/3`, `Blood Frenzy 2/2`, `Predatory Discipline 1/1`, `Natural Instinct 2/2`, `Leader of the Pack 1/1`, `Shifting Power 1/1`, `Genesis 5/5`, `Nature's Majesty 2/2`, `Heart of the Wild 5/5`, and `Naturalist 5/5` are **100% mandatory** in every pure Cat DPS build.

---

## 3. Rotation, Cooldowns & Translated Sim APL

> **Canonical Source:** [wiki/apls/druid/feralcat/adaptive.apl.siml](../apls/druid/feralcat/adaptive.apl.siml)

### A. Pre-Pull & Opener Sequence

1. **`-15s to -5s` (Optional Pre-Pull Clearcasting Fish):** Cast humanoid spells (`Mark of the Wild`, `Thorns`, `Rejuvenation`) out of combat until `Omen of Clarity [sp=16864]` procs `Clearcasting [sp=16870]`, then enter `Cat Form [sp=768]` (`+9.3 to +15.2 DPS` in sim!).
2. **`-33s` (Optional MCP Cheese Only):** If running `Manual Crowd Pummeler [item=9449]` in weapon-swap slot (`swap1`), equip MCP `>=30s` before pull so its `30s` equip CD finishes before combat, then swap back to main weapon after the `30s` `Haste [sp=13494]` expires. *(Note: `0/2` live `#1` deep dives used MCP — raid weapons like `Sorlandris` / `Abysswalker` + `+9/+8` flat paw damage make MCP unnecessary on most fights, though still supported by the APL.)*
3. **`-1.0s`:** Cast **`Prowl [sp=9913]`** (only if raid already has `Faerie Fire` or boss distance `<=10 yd`, or `<=30 yd` with `Clearcasting`; otherwise skip `Prowl` so you don't crawl at stealth speed!). Ensure **`Poised [sp=1328827]`** (`-10` Energy on first ability) is active by sitting at `100` Energy.
4. **`-0.01s`:** Pop **`Dash [sp=9821]`** (usable inside `Prowl` without breaking stealth!).
5. **`0.00s` Pull:**
   - If you own raid `Faerie Fire` (`CoR` not assigned), apply **`Faerie Fire [sp=9907]`** (`0` Energy, breaks `Prowl` — so drop `Prowl` and charge/run in instead of wasting `Prowl`!).
   - Otherwise, open from behind with **`Ravage [sp=9867]`** (`50` Energy with `Poised`, or `0` with pre-pull `Clearcasting`, keeping `Poised` for the next cast!).
   - Immediately cast **`Rake [sp=9904]`** (`35` Energy) to guarantee a bleed is active for `Rend and Tear` (if no other raid bleed is already up).
   - Pop off-GCD burst window together: **`Elune's Light [sp=1259799]`** + **`Blackhand's Breadth [sp=1318944]`** (if first in raid rotation) + **`Mighty Rage Potion [sp=17528]`** (`+60` Str = `+132` AP with `Heart of the Wild` & `Kings`, buffing all dynamic `Rake`/`Rip` ticks!).
   - Fire **`Shifting Power [sp=1322605]`** as soon as Energy `<=53` (`<=48` with `Howling Idol` or 5pc T1), build to `5 CP` with `Shred`, and apply **`5-CP Rip [sp=9896]`**.

### B. Single-Target Priority Order (Translated from `adaptive.apl.siml`)

Every single decision in Classic+ Forever Feral Cat revolves around **three rules**: (1) **Never clip `Rake` or `Rip`**, (2) **Fire `Shifting Power` on CD at `<=53` Energy without capping**, and (3) **Pool high Energy (`65–85`) before pressing `Ferocious Bite` mid-fight** so `Predatory Discipline` converts your entire Energy bar into free bonus damage without spending it!

1. **Maintain Raid `Faerie Fire [sp=9907]`:** Cast when debuff has `0s` remaining (`max_overlap=0s`) **only if** your raid does not run `Curse of Recklessness` (`CoR` is mutually exclusive and superior armor shred).
2. **Return to Cat Form (`[sp=768]`):** Immediately after any utility cast (`Innervate`, `Rebirth`, off-heal, Bear taunt).
3. **Final-Global Execute `Ferocious Bite [sp=22829]`:** If target dies in `<=1.0s` and you have `>=2` CP, press `Ferocious Bite` immediately.
4. **Major Off-GCD Cooldowns & Mana Potions:**
   - Use **`Elune's Light [sp=1259799]`** (`+10%` crit, `15s` / `3m` CD), on-use trinkets (`Blackhand's Breadth`, `Flamebreak Talisman`, `Golden Banana`), and **`Mighty Rage Potion [sp=17528]`** (or `Potion of Beast/Demon Slaying` pre-fight/on-pull).
   - On long fights (`>=15s` remaining), drink **`Major Mana Potion`** when `<1,400` mana and missing `>=2,250` mana (before dipping OOM on `Shifting Power`!).
5. **Mid-Fight `Ferocious Bite` (with `Predatory Discipline [sp=1328613]`):**
   - Cast **`Ferocious Bite`** when **ALL** of the following hold:
     - `Rip` has **`>=4.0s` remaining** (`>=2.0s` on short `<60s` Claw-hybrid fights).
     - You have **`>=4` CP** (with `Blood Frenzy`; `>=5` CP without `Blood Frenzy`).
     - Your Energy is pooled to the target threshold:
       - **`>=65` Energy** with `2/2 Blood Frenzy` (or **`>=60` Energy** if already at `5` CP!).
       - **`>=45` Energy** if **`Clearcasting [sp=16870]`** is active (`Clearcasting` makes the `35` base Energy free, leaving all `45+` Energy as pure bonus Bite damage!).
   - *Bleed-Immune Targets Only:* Skip `Rake`/`Rip` completely; pool to **`5 CP` + `>=95` Energy** and spam `Ferocious Bite`.
6. **`Shifting Power [sp=1322605]`:** Cast on cooldown whenever **`Energy <= 53`** (`<=48` if `Shifting Power` CD `<8s` via 5pc T1 or `Howling Idol`). Because Cat regenerates `20` Energy every `2.0s` (or `10/s` effective), casting at `<=53` guarantees zero Energy overcap (`53 + 40 = 93`).
7. **`Thistle Tea [item=7676]` (`Restore Energy [sp=9512]`) & Runes:**
   - Pop **`Thistle Tea`** (`+100` Energy, `5m` CD, usable in Cat Form, shares Conjured CD with Runes!) at **`<=15` Energy** (ideally inside `Elune's Light` / `Mighty Rage` burst!).
   - On `>3m` fights where mana runs dry after Tea, use **`Demonic Rune [item=12662]`** or **`Dark Rune [item=20520]`** when Tea is on CD, missing `>=1,500` mana, and HP `>2,000`.
8. **Fight-End `Ferocious Bite`:** If target has **`<8.0s` to live** (`Rip` won't finish ticking) and you have **`5` CP**, dump into `Ferocious Bite`.
9. **Spend `Clearcasting [sp=16870]` on `Shred [sp=9830]`:** Whenever `Clearcasting` is up and you didn't spend it on a mid-fight Bite, immediately press **`Shred`** (saves `42` Energy — the highest Energy value per proc!).
10. **Apply / Refresh `Rip [sp=9896]`:**
    - Cast when target is not bleed-immune, `Rip` has **expired** (`is_inactive`, never clip!), target has **`>=8.0s` left to live**, AND:
      - You have **`5` CP**, **OR**
      - You have **`4` CP** and one more `Shred` cannot fund a next-GCD `Rip` (`Energy + 10 < ShredCost + RipCost` = `<82` Energy, i.e., `<72` current Energy — remember `Rip`'s AP scaling caps at `4` CP, so firing an immediate `4`-CP `Rip` beats delaying `Rip` by 3+ seconds!).
11. **Apply / Refresh `Rake [sp=9904]`:** Cast when target is not bleed-immune, `Rake` has **expired** (never clip!), and target has **`>3.0s` left to live**. *(With **`Idol of Primal Attraction [item=278969]`**, every `Shred` extends `Rake` by `+1.0s` — or `+3.0s` vs Demons — dramatically lowering `Rake` refresh frequency!)*
12. **Combo-Point Builder (`Shred [sp=9830]`, fallback `Claw [sp=9850]`):**
    - Cast **`Shred`** (behind target; `Claw` only if forced in front or untalented in `Shredding Attacks`) when you are **NOT** holding Energy for an imminent mid-fight `Ferocious Bite` window, AND either:
      - You have **`<4` CP**, **OR**
      - You are at `4` CP and **`Energy >= 60`** (`>=65` Ferocity/Idol Hybrid, `>=70` Howling/5pc T1) so you won't Energy-cap while waiting for `Rip` or `Bite`.
13. **Self-`Innervate [sp=29166]` (Long Fights Only):** Only if not assigned to a healer, `<1,400` mana, `<=30` Energy, no `Clearcasting`, and `>=15s` remaining. Immediately shift back to `Cat Form` next GCD.

### C. 2–3 Target Cleave & AoE / Trash Priority

Feral Cat has **no multi-target melee cleave** in Cat Form (`Swipe` is Bear-only), so cleave and trash damage rely on **multi-`Rake`**, **`Goblin Sapper Charge` / `SAF-T Clever Dynamite`**, and occasional **`Hurricane [sp=17402]`** on large `5+` mob trash packs:

- **2–3 Targets (e.g., *Sylvestris & Stormwraith*, *Time-Lost Battalion*, *Khalith & Arrax*, *Council of Thorns*):**
  1. Keep **`Shifting Power`** on strict `8s` CD (`<=53` Energy).
  2. Maintain **`Rake [sp=9904]`** on **all active targets** (`>6s` to live) — tab-`Rake` ignores armor and deals massive DPET!
  3. Maintain **`5-CP Rip [sp=9896]`** on the priority kill target (`>=8s` to live), spending `Shred` on that target (especially with `Idol of Primal Attraction` extending your priority target's `Rake`).
  4. When stacked adds spawn (*Bandalar* Treants, *Council* Treants, *Nythus* Brambles, *Umbrinoth* adds), drop **`Goblin Sapper Charge [item=10646]`** (usable IN Cat Form — `#1` Bandalar hit `4,372` across 6 targets!) + **`SAF-T Clever Dynamite [item=260814]`** (`2,247` across 5 targets!).
- **5+ Target Trash Packs:**
  - If mana is full and `Barkskin [sp=22812]` is ready (prevents pushback!), shifting out for `Barkskin` + **`Hurricane [sp=17402]`** (`10s` channel, also slows enemy attack speed by `20%` and rolls `Omen of Clarity` once per target on cast!) followed by multi-`Rake` tabbing in Cat Form delivers Top-3 raid trash DPS (`550+` trash DPS).

### D. Energy Tick, Pooling & Cooldown Alignment Notes

- **GCD & Energy Cadence:** Cat Form runs a **`1.00s` GCD** (vs `1.50s` in Bear/Humanoid). Energy regenerates passively at `20` Energy / `2.0s` (`10/s`), supplemented by `Shifting Power` (`+40` / `8s` = `+5.0/s`), `4pc Feralheart` (`20` / `5s` at `1.0` RPPM ≈ `+0.33/s`), and `Clearcasting` (`~2.0` procs/min ≈ `+1.4/s` saved Energy). Because of this ~`16.7/s` total Energy income vs `35–42` Energy abilities, **brief `2.5–3.8s` pooling pauses are normal**, while **`>4.5s` gaps are true DPS stalls**.
- **Stacking Multiplicative Burst:** Align **`Elune's Light [sp=1259799]`** (`+10%` crit, `15s`) + **`Blackhand's Breadth [sp=1318944]`** (`+5%` crit, `20s`) + **`Mighty Rage Potion [sp=17528]`** (`+60` Str, `20s`) + **`Thistle Tea [sp=9512]`** (`+100` Energy). Crit directly double-dips via `Natural Instinct` (`220%` melee crit damage) AND `Blood Frenzy` (`100%` extra CP on builder crits) AND critting `Rake`/`Rip` ticks!

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### A. Exact Forever Rating Conversions & Caps (`base_stats_auto_gen.go`)

| Stat | Forever Conversion (Level 60) | Boss Cap (Level 63 Target) | Notes & `CatEp` Sim Weights (`feral_ep.ts`) |
| :--- | :---: | :---: | :--- |
| **Feral Combat Skill** | `+1` skill (`Sorlandris`) | — | **`4.84` EP/pt** — reduces glancing penalty & miss/dodge! |
| **Weapon DPS (MH)** | Scales `1.0s` Cat paw directly | — | **`2.17` EP/DPS** — single largest slot upgrade (`Sorlandris` / `Abysswalker` `67.1–67.2` DPS vs TUF `56.5`). |
| **Flat Physical / Weapon Dmg** | Adds directly to `1.0s` paw | — | **`1.88` EP/pt** — why `+9` Superior Impact & `+8` Weightstone are unbeatable! |
| **Melee Hit** | **`10` Hit Rating = `1.0%` Hit** | **`8.0%` total** (`80` rating) | **`0.58` EP/rating** until cap. **Subtract `Nature's Reach`!** Need only **`4.0%` (`40` rating)** in `9/32/10` or **`6.0%` (`60` rating)** in `8/33/10`. |
| **Expertise** | **`10` Exp Rating = `1.0%` Dodge/Parry red.** | **`6.5%` Dodge cap** (`65` rating) | **`0.55` EP/rating** from behind (`14.0%` parry cap if front-facing). |
| **Crit Chance** | **`14` Crit Rating = `1.0%` Crit**; **`20` Agi = `1.0%` Crit** | Soft crit cap (`~55–60%` white) | **`0.53` EP/rating** (`7.42` EP per `1%` crit). Double-dips via `Blood Frenzy` + `Natural Instinct` + critting bleeds. |
| **Agility** | `1` Agi = `1` AP + `0.05%` Crit + `0.05%` Dodge + `2` Armor | — | **`0.68` EP/pt** — scales with `Kings (+10%)`. Strictly beats Strength (`0.68` vs `0.60`)! |
| **Strength** | `1` Str = `2` AP (`2.2` AP in Cat w/ `5/5 HotW`, `2.42` w/ `Kings`) | — | **`0.60` EP/pt** — scales with `Heart of the Wild (+10%)` and `Kings (+10%)`. |
| **Attack Power** | `14` AP = `1` white DPS | — | **`0.245` EP/pt** — powers dynamic `Rake`/`Rip` ticks and `Bite`. |
| **Haste** | **`10` Haste Rating = `1.0%` Haste** | — | **`0.21` EP/rating** — speeds white swings, `Windfury`, `Feralheart 4pc`, and `Omen of Clarity` procs (does NOT speed Energy regen). |
| **Armor Penetration** | Flat armor reduction | Boss armor (`~3,731` base) | **`0.083` EP/pt** — does NOT affect `Rake` or `Rip` (already ignore armor). |
| **Intellect / MP5 / Spirit** | `1` Int = `15` Mana (`+10%` w/ `HotW`) | Enough for `Shifting Power` | **`0.051` EP/Int**, **`0.072` EP/MP5** — matters on `>3.5m` fights (*Sonya*, *Umbrinoth*). |

**Race Ranking (`general-racials.md`):**
- **Alliance BiS: Night Elf** — **`Elune's Light [sp=1259799]`** (`+10%` crit for `15s`, `3m` CD) is by far the strongest Feral Cat racial; `Shadowmeld [sp=20580]` offers emergency combat threat-pause (threat returns on cancel; does **not** unlock `Ravage`).
- **Horde BiS: Windshaper Skyborne** — **`Wind Blessed [sp=1259710]`** (`+2%` passive Haste) + **`Elemental Insight [sp=1259707]`** (`+5%` dmg vs Elementals); Tauren offers zero Cat DPS racials (`+5%` Total Health via `Endurance [sp=20550]` is Guardian-only).

### B. Key Set Bonuses & Phase 1 Gear Highlights (Raid BiS vs. Pre-Raid BiS)

| Set | Pieces | Forever Set Bonuses | Meta Verdict |
| :--- | :---: | :--- | :--- |
| **`Feralheart Raiment` (T0.5 Reissue)** | **4pc** (`Cap [226792]`, `Epaulets [226790]`, `Bands [226788]`, `Walkers [226794]`) | **2pc:** `+8` All Res · **3pc:** `+8` MP5 · **4pc (`[sp=450608]` → `Nature's Bounty [sp=27784]`):** `1.0` RPPM on landed white swings to restore **`20` Energy over `5s`** (`4`/sec) · **5pc:** `5%` chance when struck for `+10%` speed | **STILL RAID BiS FOR `#1` PARSES!** Worn by **BOTH `#1` Bandalar & `#1` Wild King** (`18.43%` Energy buff uptime!) AND `wowsims` default preset. |
| **`Grovekeeper Ferocity` (T1 Feral)** | 5pc (`Antlers [280992]`, `Mantle [280993]`, `Leathers [280994]`, `Mitts [280997]`, `Kilt [280995]`, `Sandals [280996]`) | **2pc (`[1300934]`):** `+1%` Haste · **3pc (`[1300999]`):** Instant-ish `Hibernate` in Cat (`15s` CD) · **4pc (`[1301075]`/`[1335843]`):** `+24` AP (`+60` AP vs Demons) · **5pc (`[1301247]`):** **`Shifting Power` CD `-1.0s`** (`8s → 7s`!) | Strong survival/Nature-Res option (`+40` Sta / `+44` NR) and Demon-fight swap (5pc + 4pc shines on *Umbrinoth*); slightly behind non-tier + 4pc Feralheart on non-Demon fights (`~1.5%`). |
| **`Symbols of Unending Life` (AQ20)** | 3pc (Future Phase) | **3pc (`[26107]`):** Avoided `Rip`/`Bite` refunds `+30` extra Energy. | Not Phase 1. |

| Slot | Live `#1` / Raid BiS (Verified `db.json` & `#1` Logs) | Pre-Raid BiS (Wowhead / Sim) | Key Stats & Notes |
| :--- | :--- | :--- | :--- |
| **Main Hand** | **`Sorlandris, Branch of a Thousand Shapes [item=278477]`** (*The Wild King*) **or** **`Abysswalker Greathammer [item=280206]`** (*Gharalis*) | `The Unstoppable Force [item=19323]` (AV Exalted) > `Legionite Glaive [item=250619]` (BS) | `Sorlandris`: **`67.2` DPS**, `17 Str / 25 Agi / 19 Sta / 16 Int` + **`+1` Feral Combat Skill** (`#1` Wild King). `Abysswalker`: **`67.1` DPS**, `27 Str / 25 Sta` + `1.5 PPM` Holy proc (**3x vs Undead/Demons** + `+36 AP vs Undead`; `#1` Bandalar, beats TUF by `+11.7` sim DPS even on non-Undead!). |
| **Idol (Relic)** | **`Idol of Primal Attraction [item=278969]`** *(Raid BiS)* or **`Idol of the Dream [item=220606]`** *(Enchanting BoP)* | `Idol of the Dream [item=220606]` (`+2s` Rip) > `Howling Idol [item=272427]` (`-0.5s` SP CD) > `Idol of Ferocity [item=22397]` (`-2` Claw/Rake) | **`Idol of Primal Attraction`** extends `Rake` by `+1s` per `Shred` (**`+3s` vs Demons**): beats `Idol of the Dream` in sim (`874.0` vs `873.3`) and won `#1` Wild King! |
| **Head** | **`Feralheart Cap [item=226792]`** *(for 4pc)* or **`Thaloruun, Crown of the Wild King [item=278488]`** *(non-4pc)* | `Feralheart Cap [226792]` > `Eye of Rend [12587]` | `Thaloruun` (`ilvl 75`: `28 Str / 20 Agi / 21 Crit / 10 Exp`) is the highest raw-stat helm if breaking 4pc Feralheart. |
| **Neck** | **`Amulet of the Darkmoon [item=19491]`** | `Amulet of the Darkmoon [19491]` > `Mark of Fordring [15411]` | `10 Str / 19 Agi / 10 Sta` — uncontested Phase 1 BiS (`#1` Bandalar & `#1` Wild King). |
| **Shoulders** | **`Feralheart Epaulets [item=226790]`** *(for 4pc)* or `Theramore Pauldrons [271955]` / `Twin Fang Mantle [278660]` | `Feralheart Epaulets [226790]` > `Dark Warder's Pauldrons [22241]` | Both `#1` logs lock `Feralheart Epaulets` for the 4pc Energy proc. |
| **Back** | **`Phantom Commander Cloak [item=278259]`** (`#1` Bandalar) or **`Cloak of the Unerring [item=278412]`** (*Tracker*) | `Cape of the Black Baron [item=13340]` (`#1` Wild King) | `Phantom Commander` (`23 Agi / 10 AP / -5% Fear hit`) if hit-capped; `Cloak of the Unerring` (`16 Str / 7 Agi / 10 Hit`) if needing Hit for `8/33/10`. |
| **Chest** | **`Vest of the Lightless Sky [item=278509]`** (`#1` Bandalar) or **`Timbermaw Tunic [item=252484]`** (`#1` Wild King) | `Timbermaw Tunic [252484]` (LW BoE) > `Dawn Armor [252483]` | `Vest of the Lightless Sky` (`23 Str / 18 Agi / 10 Hit / 21 Crit`) enables `8/33/10`; `Timbermaw Tunic` (`33 Str / 18 Agi / 14 Crit`) stays elite all Phase 1! |
| **Wrists** | **`Feralheart Bands [item=226788]`** *(for 4pc)* or `Bands of the Abyss [item=278435]` (*Gharalis*, `+39 AP vs Undead`) | `Feralheart Bands [226788]` > `Forest Stalker's Bracers [19587]` > `Warpwood Bracers [270124]` | Both `#1` logs lock `Feralheart Bands` for 4pc. |
| **Hands** | **`Godhunter Grips [item=278390]`** (`#1` Wild King; `+24 AP vs Beasts`) or `Theramore Gloves [271948]` | `Timbermaw Brawlers [item=19049]` (`#1` Bandalar) | `Godhunter Grips` (`18 Str / 19 Agi / 5 Hit` + `+24 AP vs Beasts`); `Timbermaw Brawlers` (`21 Str / 14 Agi`) is a tiny step down without BG grind. |
| **Waist** | **`Shifter's Belt [item=272396]`** (Pix Xizzix, 100 tokens) | `Shifter's Belt [272396]` > `Might of the Timbermaw [19044]` | `14 Str / 24 Agi / 11 Sta` — uncontested Phase 1 BiS (`#1` Bandalar & `#1` Wild King). |
| **Legs** | **`Warbear Woolies [item=15065]`** (LW BoE!) | `Warbear Woolies [15065]` | `28 Str / 18 Agi / 12 Sta` — still worn by **BOTH `#1` Bandalar & `#1` Wild King** and Wowhead True BiS! |
| **Feet** | **`Feralheart Walkers [item=226794]`** *(for 4pc)* or **`Stillwater Striders [item=278930]`** (*Well of Sorrow*) | `Feralheart Walkers [226794]` > `Swiftwalker Boots [12553]` | `Stillwater Striders` (`26 Agi / 14 Crit` + `+1%` crit, **`+2%` in water!**) is god-tier on *Well of Sorrow* (`3483`) or non-4pc sets. |
| **Rings** | **`Don Julio's Band [item=19325]`** + **`Gloomrunner's Ring [item=278426]`** (*Old Gloomlurker*) / **`Cutthroat's Signet [item=272408]`** | `Don Julio's Band [19325]` (`10 Hit / 14 Crit / 14 AP`) + `Cutthroat's Signet [272408]` (`14 Agi / 10 Hit`) | `Gloomrunner's Ring` (`13 Agi / 15 Hit`) gives `1.5%` hit to comfortably drop `Nature's Reach` to `1/2` (`8/33/10`). |

### C. Live Top-20 Trinket Adoption Table (`2026-12-30` — Hyjal Summit vs. The Barrow Deeps)

| Trinket Name | Item ID | Forever Effect & Biome/Mob Conditional | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Audit / Usage Rule |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **`Blackhand's Breadth`** | `13965` | Passive `+1%` Melee/Ranged Crit (`[1318954]`) + **On-Use (`[1318944]`, `5m` CD):** Marks target for **`+5%` Crit for `20s`** (**`+10%`** vs Orcs/Ogres). | **`240 / 260 (92.3%)`** | **`168 / 180 (93.3%)`** | **Universal Slot 1 BiS!** Must chain its `20s` mark with raid melee — **never overlap!** |
| **`Cleansed Vilebranch Medallion`** *(A)* / **`Rune of the Guard Captain`** *(H)* | `270275` / `19120` | `+7` Hit Rating (`0.7%` hit) + `+14` AP, **TRIPLED (`+42` AP total) in Forest & Grassland areas!** | **`96 + 76 = 172 / 260 (66.2%)`** | `14 + 20 = 34 / 180 (18.9%)` | **Default Hyjal Slot 2 BiS** (`Hyjal` = Forest/Grassland!). Swap OFF in Barrow Deeps unless needing the `0.7%` hit. |
| **`Behemoth Bones`** | `280065` | Passive **`+34` AP** + On-Use (`[1315849]`, `5m` CD) `480–530` heal to self & nearest ally. | `14 / 260 (5.4%)` | **`89 / 180 (49.4%)`** | **Default Barrow Deeps Slot 2 BiS** (`70–80%` adoption on *Del'lynar* & *Sonya*!). Rarely worn in Hyjal. |
| **`Seal of the Dawn`** | `13209` | Passive **`+78` AP vs Undead** (`[23930]`). | **`40 / 260 (15.4%)`** *(**`38/40 = 95%`** on Gharalis & Kathris!)* | `0 / 180 (0.0%)` | **Mandatory Swap** on **Gharalis (`3345`)** and **Kathris (`3346`)** (`19/20` on both!). |
| **`Gnomish Battle Chicken`** | `10725` | On-Use (`30m` CD): `1.5m` pet + **`Battle Squawk [23060]` (`+5%` party Attack Speed!)** (`888.8` sim DPS, `#1` sim pre-Naxx trinket!). | **`23 / 260 (8.8%)`** *(**`9/20 = 45%`** on Bandalar!)* | `10 / 180 (5.6%)` *(**`4/20`** on Chillhowl)* | **#1 Speedrun / Parse-Chase Slot 2** on *Bandalar* (`#1` Benus `90.9%` Squawk uptime!), *Wild King*, and *Chillhowl*! |
| **`Heart of Wyrmthalak`** | `22321` | `+13` Fire Res + `1.95 PPM` proc (`112–168` Fire dmg, 3x vs Orcs). | `4 / 260 (1.5%)` | **`20 / 180 (11.1%)`** *(**`7/20 = 35%`** on Umbrinoth!)* | Strong Fire-Res + proc swap on **Umbrinoth (`3488`)** and high-proc fights. |
| **`Flamebreak Talisman`** | `280071` | `+17` Fire Res + On-Use (`[1315878]`, `5m` CD): `+33` Agi for `30s` (**`+66` Agi** if an Elemental is nearby!). | `10 / 260 (3.8%)` *(**`6/20`** Gloomlurker, `#1` Decay)* | `9 / 180 (5.0%)` *(`#1` Tangleclaw)* | Burst Slot 2 on short (`~1:10–1:40`) fights & Elemental encounters (*Decay*, *Old Gloomlurker*, *Tangleclaw*). |
| **`Golden Banana`** | `270226` | On-Use (`[1287571]`, `5m` CD): `+16` All Stats `15s` (**`+32` All Stats for `30s` in Forest/Grassland!**). | `8 / 260 (3.1%)` *(`#1` Nythus!)* | `3 / 180 (1.7%)` | Underrated Hyjal burst trinket (`+32` Agi + `32` Str + `32` Int for `30s` = huge burst window, won `#1` Nythus!). |
| **`Wild God's Favor`** | `278487` | `+20` Nature Res + **`+90` AP vs Beasts**! | `2 / 260 (0.8%)` *(Sylvestris)* | `5 / 180 (2.8%)` *(**`4/20`** Chillhowl!)* | **Best-in-Slot Beast trinket** on **Chillhowl (`3491`)** and Beast bosses. |
| **`Chained Essence of Eranikus`** | `10455` | On-Use (`[12766]`, `10m` CD): `20s` AoE poison cloud (`140` Nature/2s, 2x vs Trolls). | `1 / 260 (0.4%)` *(Council)* | `6 / 180 (3.3%)` *(**`6/20 = 30%`** Umbrinoth!)* | AoE add-pad swap on **Umbrinoth (`3488`)** (`30%` Top-20 adoption!). |
| **`Right Tusk of Umbrinoth`** | `280573` | `+11` Expertise Rating + `1.75 PPM` Shadowflame proc (`343–441`) **vs Demons** (`[1309322]`). | `0 / 260` | `3 / 180 (1.7%)` *(`#1` Umbrinoth!)* | **Demon BiS** once looted (`#1` Umbrinoth `1,094.7 DPS`, strong on *Torment* too!). |
| **`Arcanite Dragonling`** | `16022` | `1m` Engineering pet (`1h` CD, `874.2` sim DPS). | `2 / 260 (0.8%)` | `2 / 180 (1.1%)` *(`#1` Amethrax & `#1` Torment!)* | Niche 1-boss Engineering parse bomb (`#1` on 2 Barrow bosses!). |
| **`Bolt's Charged Eyeball`** / **`The Hanging Thread`** | `280032` / `278939` | Eyeball: Nature proc (3x vs Dinosaurs); Thread: `+30` AP + `10` Sta + `15` SR + `10s` Knockback Immunity (`3m` CD). | `0` / `1` | `4` *(Amethrax)* / `3` | Situational swaps (`Hanging Thread` negates boss knockbacks while holding `30` AP!). |
| **`Hand of Justice`** | `11815` | `+12` AP + `3%` extra-attack proc (`2s` ICD, 3x vs Dwarves; nerfed from Vanilla!). | `1 / 260 (0.4%)` | `1 / 180 (0.6%)` | Decent filler (`874.4` sim DPS), outclassed by biome/mob trinkets and `Behemoth Bones` in live logs. |

---

## 5. Enchants, Weapon Imbues & Consumables

Cross-checked slot-by-slot against `wowsims/forever` `db.json` AND **100% verified from live `#1` Bandalar (`Benus Benus`) & `#1` Wild King (`Java Pspspspsps`) deep-dive logs**! See also [Consumables & Enchants](../mechanics/consumables-and-enchants.md).

### A. Slot-by-Slot Enchants (Forever Enchant IDs)

| Slot | BiS Cat Enchant | Spell / Enchant ID | Budget / Hybrid Alternative | Verification Notes |
| :--- | :--- | :---: | :--- | :--- |
| **Main Hand** | **`Enchant 2H Weapon - Superior Impact`** (`+9` Weapon Damage) | `sp=20030` (`eff=1896`) | — (Never use Agility or Crusader!) | **Mandatory!** Adds `+9` flat damage to every `1.0s` Cat paw swing (`+14.0` sim DPS over `Crusader` `861.0`!). |
| **Weapon Imbue (Temp)** | **`Dense Weightstone [item=12643]`** (Maces/Staves) / **`Dense Sharpening Stone [item=12404]`** (Polearms) | `sp=16622` / `16138` (`eff=1703`) | Never use Mana/Wizard/Frost Oil! | Adds **`+8` flat damage** to every `1.0s` paw swing **AND stacks with `Windfury Totem` in Forever!** Both `#1` logs show `Weapon Damage +9 Weighted +8 (1896)`. |
| **Head** | **`Lesser Arcanum of Voracity`** (`+8` Agility) | `item=11647` (`eff=1508`) | `Arcanum of Rapidity [18329]` (`+1%` Haste) | Both `#1` logs run `+8 Agility (1508)`. |
| **Neck** *(New in Forever!)* | **`Enchant Necklace - Agility`** (`+5` Agility) | `sp=1249059` (`eff=904`) | `Enchant Necklace - Strength [1249019]` | **Neck enchants exist in Classic+ Forever!** Both `#1` logs run `Agility +5 (904)`. |
| **Shoulders** | **`Chromatic Mantle of the Dawn`** (`+5` All Res) or boss-specific `+5` Nature/Fire Res (`2486`/`2483`) | `item=18182` (`2486` NR / `2483` FR) | `Nature Mantle of the Dawn [18172]` | `#1` Bandalar ran `+5 NR (2486)`, `#1` Wild King ran `+5 FR (2483)`. |
| **Back** | **`Enchant Cloak - Agility`** (`+5` Agility) | `sp=1219587` (`eff=7667`) | `Enchant Cloak - Lesser Agility [13882]` (`+3`) / `Subtlety (2621)` | Both `#1` logs run `+5 Agility (7667)`. |
| **Chest** | **`Enchant Chest - Greater Stats`** (`+4` All Stats) | `sp=20025` (`eff=1891`) | `Enchant Chest - Stats [13941]` (`+3`) | Both `#1` logs run `All Stats +4 (1891)`. |
| **Wrists** | **`Enchant Bracer - Superior Agility`** (`+9` Agility) | `sp=1248599` (`eff=7656`) | `Enchant Bracer - Greater Agility [1248500]` | Both `#1` logs run `+9 Agility (7656)`. |
| **Hands** | **`Enchant Gloves - Greater Agility`** (**`+10` Agility in Forever!**) | `sp=20012` (`eff=8206`) | `Enchant Gloves - Superior Strength [1248640]` | **Verify `Agility +10 (8206)`!** Both `#1` logs run `8206`. |
| **Legs** | **`Lesser Arcanum of Voracity`** (`+8` Agility) | `item=11647` (`eff=1508`) | `Forceful Rugged Armor Kit [252488]` | Both `#1` logs run `+8 Agility (1508)`. |
| **Feet** | **`Enchant Boots - Greater Agility`** (`+7` Agility) | `sp=20023` (`eff=1887`) | `Enchant Boots - Speed [1328948]` (`8737`, Hybrid/movement) | Both `#1` logs run `Agility +7 (1887)` (`Feral Swiftness` already grants `+30%` indoor speed in Cat!). |

### B. Full Raid Consumable Stack (Cross-Checked Against `#1` Bandalar & `#1` Wild King Buffs)

> [!IMPORTANT]
> Always inspect exact `[BUFFS]` **Spell IDs (`sp=`)** — never deduplicated buff names! `Well Fed XP Boost [sp=1243969]` is NOT stat food; look specifically for **`Well Fed [sp=1248420]`** (`+20` Agi from `Swiftstrike Steak` / `Flank au Poivre`)!

| Category | Mandatory / `#1` Consumable | Buff / Cast `sp=` | Stacking & `#1` Log Verification |
| :--- | :--- | :---: | :--- |
| **Flask** | **`Flask of Natural Aggression [item=274274]`** | **`sp=1293741`** | `+30` Sta + **`+2%` Crit in Hyjal Summit & The Barrow Deeps** (`2h`, persists through death). **100% of `#1` logs & Sim use this** — NEVER run `Titans` or `Wisdom` as Cat DPS! |
| **Agility Elixir** | **`Elixir of the Mongoose [item=13452]`** | `sp=17538` | `+25` Agi + `+2%` Crit (`1h`). Note: `2%` crit elixirs do not stack with other `2%` crit elixirs. |
| **Strength** | **`Juju Power [item=12451]`** | `sp=16323` | `+30` Str (`30m`). Stacks with `Mongoose` & `Juju Might`/`Firewater`. Both `#1` logs ran `16323`. |
| **Attack Power** | **`Juju Might [item=12460]`** (`+40` AP) or **`Winterfall Firewater [item=12820]`** (`+35` AP) | `sp=16329` / `17038` | Mutually exclusive with each other; `#1` Bandalar ran `Juju Might`, `#1` Wild King ran `Firewater`. |
| **Blasted Lands** | **`Ground Scorpok Assay [item=8412]`** (`+25` Agi) or **`R.O.I.D.S. [item=8410]`** (`+25` Str) | `sp=10669` / `10667` | Mutually exclusive (`#1` Bandalar ran `Scorpok [10669]`; `#1` Wild King ran `R.O.I.D.S. [10667]`). `Scorpok` slightly wins (`Agi > Str`). |
| **Stat Food** | **`Swiftstrike Steak [item=250072]`** or **`Flank au Poivre [item=250069]`** (`+20` Agi) | **`sp=1248420`** | Both `#1` logs ran `Well Fed [1248420]` (`+20` Agi). Do NOT eat Stamina or Strength food (`Bear Bruscitti` / `Stag Steak`) when Agi food is available! |
| **Bonus Proc Food** | **`Dragonbreath Chili [item=12217]`** | `sp=15851` | **STACKS ON TOP OF `Well Fed`!** Both `#1` logs ran it (`3.3–5.0` free DPS); scales with Spell Power elixirs! |
| **Parse-Chase SP Elixirs** | **`Greater Arcane Elixir`** + **`Elixir of Fire Power`** | `sp=17539` / `7844` | **Used by `#1` Bandalar AND `wowsims` default preset!** Stacks with melee elixirs and buffs `Dragonbreath Chili` + `Goblin Sapper Charge` + `SAF-T Dynamite` Fire damage! |
| **Health / Survival / Mana** | **`Elixir of the Phalanx [250329]`** (`+400` HP, `+500` Armor) + **`Rumsey Rum Black Label [21151]`** (`+15` Sta) + **`Gift of Arthas [9088]`** + **`Greater Mageblood Elixir [250341]`** (`+20` MP5) | `1250920` / `25804` / `11371` / `1250948` | Both `#1` logs ran `Phalanx`, `Rumsey Rum`, and `Gift of Arthas` (plus `Mageblood` on long fights). |
| **Combat Potion (2m CD)** | **`Mighty Rage Potion [item=13442]`** (`+60` Str / `20s`) — **or** `Potion of Beast Slaying [250955]` / `Potion of Demon Slaying [9224]` (`+180` AP / `5m`!) — **or** `Major Mana Potion [13444]` on `4m+` fights | **`sp=17528`** / `1252559` / `11406` | **BOTH `#1` logs drank `Mighty Rage Potion [17528]` in Cat Form!** (`+60` Str = `+132` AP w/ HotW + Kings, crushing `Major Frenzy Potion`'s `+80` AP!). Use `Beast/Demon Slaying` (`+180` AP for `5m`) on *Chillhowl*, *Torment*, and *Umbrinoth*! |
| **Conjured / Rune CD** | **`Thistle Tea [item=7676]`** (`+100` Energy, `5m` CD) / **`Demonic Rune [12662]`** (long fights) | **`sp=9512`** | **Usable in Cat Form!** Both `#1` logs used `Thistle Tea [9512]` inside burst windows (`<=15` Energy). Shares Conjured CD with Demonic/Dark Runes. |
| **Explosives (Engi)** | **`Goblin Sapper Charge [item=10646]`** (`1m` CD) + **`SAF-T Clever Dynamite [item=260814]`** | `sp=13241` / `1269282` | **Sapper does NOT break Cat Form!** `#1` Bandalar gained `+63.3 DPS` from Sapper + SAF-T on adds; `#1` Wild King gained `+21.6 DPS` from Sapper. |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

> Source: Live `2026-12-30` Top-20 WCL data across all **13 Hyjal Summit (20m)** bosses and all **9 The Barrow Deeps (10m)** bosses. See [Hyjal Summit](../bosses/hyjal-summit.md) and [The Barrow Deeps](../bosses/barrow-deeps.md) for full encounter timelines.

### A. Hyjal Summit (Zone `3002`, 20-Man — Forest/Grassland Biome)

| # | Boss Name (ID) | `#1` DPS (`Player`) | Top-20 Med | Med Kill | Dominant Talents (`9/32` vs `8/33`) | Top Slot-2 Trinkets *(w/ `Blackhand's`)* | Fight-Specific Feral Cat Tips, Tricks & Swaps |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **1** | **Bandalar, Summit Guardian** (`3337`) | **`1,233.7`** *(Benus Benus)* | `1,173.8` | `1:44` | `9/32/10` (`12`) / `8/33/10` (`8`, `#1`) | **`Battle Chicken` (`9`)**, `Vilebranch` (`6`), `Guard Capt` (`5`) | **#1 Battle Chicken boss (`45%` Top-20)!** Pop Chicken on pull (`90.9%` Squawk); drop **Sapper + SAF-T Dynamite** when Treants stack (`+63` DPS!); keep `Poised` + `Ravage` opener clean (never `Pounce`!). |
| **2** | **Ancient of Decay** (`3344`) | **`1,254.2`** *(Teo Fang)* | `1,145.1` | `1:09` | **`9/32/10` (`15`, `#1`)** / `8/33/10` (`5`) | `Vilebranch` (`9`), `Guard Capt` (`4`), **`Flamebreak` (`3`, `#1`)**, `Chicken` (`3`) | Short `~1:09` burst burn! `Flamebreak Talisman` (`#1`) or `Chicken` shines; apply `Faerie Fire` at `0:01` if assigned (never delay `15s`!), pop `Mighty Rage` + `Elune's Light` + `Thistle Tea` on pull. |
| **3** | **Time-Lost Battalion** (`3339`) | **`951.8`** *(Dan Dangler)* | `897.4` | `2:30` | `9/32/10` (`11`, `#1`) / `8/33/10` (`9`) | `Vilebranch` (`10`, `#1`), `Guard Capt` (`7`) | Multi-boss swap fight (`Astraea`/`Vaelorian`/`Basaltus`). Multi-`Rake` stacked bosses; watch `Phasic Rend` threat and keep `Shifting Power` rolling through target swaps (`15/19` drift kills parses). |
| **4** | **Sylvestris and Stormwraith** (`3340`) | **`1,133.3`** *(Teo Fang)* | `1,039.5` | `2:18` | `9/32/10` (`12`, `#1`) / `8/33/10` (`8`) | `Guard Capt` (`8`, `#1`), `Vilebranch` (`8`), **`Wild God's Favor` (`2`)** | Dual-target bleed paradise (`94%+` `Rake`, `79%+` `Rip` uptime). Multi-`Rake` both when stacked; `Wild God's Favor` (`+90` AP vs Beasts) works on Beast phase; stay behind hitboxes during swaps. |
| **5** | **Priestess of the Eclipse** (`3341`) | **`1,243.2`** *(Pan Cakes)* | `1,156.1` | `1:17` | `9/32/10` (`13`, `#1`) / `8/33/10` (`7`) | `Guard Capt` (`8`, `#1`), `Vilebranch` (`8`) | Fast `~1:17` single-target burn. Use `Feral Swiftness` + `Dash`/`Feral Charge (Cat)` to minimize `Collapsing Star` dodge downtime (`0` gaps `>4.5s`!); pop `Thistle Tea` in opener burst (`0:05–0:10`), not at `0:32`. |
| **6** | **The Restoration of Ala'ro** (`3342`) | **`897.2`** *(Zultherek)* | `856.6` | `2:42` | `9/32/10` (`12`) / `8/33/10` (`8`, `#1`) | `Vilebranch` (`8`, `#1`), `Guard Capt` (`8`), `Behemoth` (`3`) | **Stay OUT of melee during `Huntress Sylandris`'s `Lunar Rage [1306811]` (`2.4k/s` aura)!** Use `Barkskin` if clipped; push fast before 2nd `Crystallize`; be ready to off-heal/`Rebirth`/`Innervate` if emergencies hit. |
| **7** | **Tracker Stillwind** (`3343`) | **`1,122.6`** *(Pawz Cat)* | `1,039.2` | `2:01` | `9/32/10` (`12`, `#1`) / `8/33/10` (`8`) | `Guard Capt` (`8`, `#1`), `Vilebranch` (`7`), `Chicken` (`2`) | **DO NOT skip `Rip`!** Keep full `Rake` + `5-CP Rip` rotation; use `Feral Charge (Cat)` to snap back behind boss instantly after knockbacks/`Freezing Trap` repositions. |
| **8** | **Old Gloomlurker** (`3338`) | **`1,199.6`** *(Tdevz Armadillo)* | `1,108.9` | `1:37` | **`9/32/10` (`14`, `#1`)** / `8/33/10` (`6`) | `Vilebranch` (`6`, `#1`), `Guard Capt` (`6`), **`Flamebreak` (`6`)** | **`Flamebreak Talisman` spikes to `30%` (`6/20`)** due to Elemental adds/mechanics (`+66` Agi for `30s`!). Tight `1:37` burn — open cleanly with `Ravage` + `Rake` + `Mighty Rage` + `Elune's Light`. |
| **9** | **Gharalis the Abyssal** (`3345`) | **`1,039.7`** *(Po Ot)* | `952.3` | `1:29` | **`9/32/10` (`14`, `#1`)** / `8/33/10` (`6`) | **`Seal of the Dawn` (`19/20 = 95%`, `#1`!)** | **UNDEAD BOSS!** Mandatory **`Seal of the Dawn [13209]`** (`+78` AP vs Undead) + **`Abysswalker Greathammer`** (`3x` Holy proc + `+36` AP) + **`Bands of the Abyss`** (`+39` AP). Pre-buff before pull; `Barkskin` if caught in `Piercing Wail` fear! |
| **10** | **Kathris the Haunted** (`3346`) | **`1,117.5`** *(Po Ot)* | `1,058.0` | `1:46` | **`8/33/10` (`13`)** / `9/32/10` (`7`, `#1`) | **`Seal of the Dawn` (`19/20 = 95%`, `#1`!)** | **UNDEAD BOSS!** Mandatory **`Seal of the Dawn [13209]`** (`95%` Top-20!). **Only Hyjal boss where `8/33/10` is majority (`65%`)** — swapping off `Vilebranch`/`Guard Captain` favors higher gear hit sets. Minimize `Soul Tether` / `Fragmented Soul` transition dead air; `Feral Charge` back immediately. |
| **11** | **Council of Thorns** (`3347`) | **`1,122.1`** *(Bro Bear)* | `1,035.2` | `2:44` | `9/32/10` (`10`) / `8/33/10` (`9`, `#1`) | `Vilebranch` (`11`, `#1`), `Guard Capt` (`8`) | **DO NOT respec full `0/41/10` Bear** unless assigned permanent 3rd tank! Multi-`Rake` stacked councilors, Sapper Treant waves, use `Chained Essence`/`Sapper` if stacking adds; watch `Baelin` cleave & interrupt `Tranquility` (Bear `Bash` backup). |
| **12** | **Nythus the Dreambound** (`3348`) | **`1,362.2`** *(Po Ot)* | **`1,258.8`** | `2:38` | **`9/32/10` (`14`, `#1`)** / `8/33/10` (`6`) | `Vilebranch` (`10`), `Guard Capt` (`7`), **`Golden Banana` (`#1`!)** | **Highest Hyjal Feral DPS boss!** Hard-swap **`Crushing Bramble`** adds IMMEDIATELY (`Shred`/`Bite`, saves raid lives!), watch `2:38`–`3:30` for a 2nd `Elune's Light` + `Mighty Rage`, and keep `Rebirth` keybound for `Breath of Decay` tank deaths. `Golden Banana` (`+32` All Stats `30s` in Forest) won `#1`! |
| **13** | **The Wild King** (`3349`) | **`1,215.4`** *(Java Pspspspsps)* | `1,117.5` | `3:04` | `9/32/10` (`12`) / `8/33/10` (`8`, `#1`) | `Vilebranch` (`10`, `#1`), `Guard Capt` (`6`), `Battle Chicken` (`4`) | **`Idol of Primal Attraction [278969]` won `#1`** (`14` Rakes → `62` ticks, `92.5%` uptime!). Open from `Prowl` with `Ravage`; **if flexing Bear for P3 `Dire Laceration`, stay in `8/33/10` or `9/32/10` Cat talents** (never `0/41/10`!). Remember 2nd `Elune's Light` + `Mighty Rage` at `3:00+`! |

### B. The Barrow Deeps (Zone `3003`, 10-Man — Underground / Non-Forest Biome)

| # | Boss Name (ID) | `#1` DPS (`Player`) | Top-20 Med | Med Kill | Dominant Talents (`9/32` vs `8/33`) | Top Slot-2 Trinkets *(w/ `Blackhand's`)* | Fight-Specific Feral Cat Tips, Tricks & Swaps |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **1** | **Well of Sorrow** (`3483`) | **`2,000.5`** *(Teo Fang)* | **`1,721.8`** | `1:54` | **`9/32/10` (`16`, `#1`)** / `8/33/10` (`4`) | **`Behemoth Bones` (`11`, `#1`)**, `Guard Capt` (`5`), `Flamebreak` (`2`) | **2,000+ DPS parse showcase!** Damage-amp water encounter — equip **`Stillwater Striders [278930]`** (`+2%` crit in water!) if owned; align `Elune's Light` + `Blackhand's` + `Mighty Rage` + `Thistle Tea` + `Sapper` with the burn/amp window. |
| **2** | **Khalith the Dreadspinner** (`3489`) | **`1,121.4`** *(Hasse Löv)* | `1,002.9` | `1:59` | **`8/33/10` (`10`, `#1`)** / `9/32/10` (`8`) | **`Behemoth Bones` (`9`, `#1`)**, `Vilebranch` (`3`), `Flamebreak` (`2`), `Wyrmthalak` (`2`) | Dual-target (`Arrax` `463k` + `Khalith` `308k`). **Kite `Fixate [1308207]` out of melee** using `Feral Swiftness` + `Dash` so you never get cocooned; **hard-swap `Coiled Gallows` (`11.6k` HP) immediately** (`Shred`/`Bite`) or teammates get instant-executed! Multi-`Rake` both bosses. |
| **3** | **Amethrax** (`3484`) | **`1,113.1`** *(Po Ot)* | `990.0` | `1:50` | `9/32/10` (`11`, `#1`) / `8/33/10` (`9`) | **`Behemoth Bones` (`8`)**, `Bolt's Eyeball` (`3`), `Wyrmthalak` (`3`), **`Dragonling` (`#1`)** | Crystal/elemental cave fight (`1:50`). `Behemoth Bones` is standard Slot 2; `Arcanite Dragonling` won `#1` (`1,113.1`). Maintain strict `Faerie Fire` (`0` overlap with `CoR` if Warlock runs it) and `Shifting Power` cadence. |
| **4** | **Elder Tangleclaw** (`3486`) | **`1,148.1`** *(Pan Cakes)* | `984.6` | `1:38` | `9/32/10` (`10`, `#1`) / `8/33/10` (`9`) | **`Behemoth Bones` (`9`)**, `Guard Capt` (`4`), `Vilebranch` (`3`), **`Flamebreak` (`2`, `#1`)** | Fast `1:38` melee check. Pop full burst on pull (`Flamebreak` won `#1`); stay strictly behind hitbox to avoid front-facing `Claw` penalty (`-15%` DPS). |
| **5** | **Chillhowl** (`3491`) | **`1,142.0`** *(Skye Dawg)* | `1,039.8` | `1:21` | **Tie `8/33/10` (`10`, `#1`) / `9/32/10` (`10`)** | **`Behemoth Bones` (`6`)**, **`Wild God's Favor` (`4`)**, **`Battle Chicken` (`4`)**, `Vilebranch` (`3`, `#1`) | **BEAST BOSS (`1:21` burn)!** **`Wild God's Favor [278487]`** (`+90` AP vs Beasts) + **`Godhunter Grips`** (`+24` AP vs Beasts) + **`Potion of Beast Slaying [250955]`** (`+180` AP vs Beasts, `5m`!). Kill `Deepscar Seer` BEFORE pulling! Sidestep `Stalagmite Upheaval` & `Snowlder Toss`, `Barkskin` `Furious Smash`. |
| **6** | **Torment of the Sayaad** (`3485`) | **`1,196.6`** *(Po Ot)* | `967.8` | `1:38` | **`9/32/10` (`13`, `#1`)** / `8/33/10` (`7`) | **`Behemoth Bones` (`12`)**, `Guard Capt` (`2`), **`Dragonling` (`#1`)**, `Right Tusk` (`1`) | **DEMON BOSS!** **`Idol of Primal Attraction [278969]`** extends `Rake` by **`+3s` per `Shred`** (virtually permanent `Rake`!); drink **`Potion of Demon Slaying [9224]`** (`+180` AP vs Demons, `5m`!); `Abysswalker Greathammer` (`3x` Holy proc) & `Right Tusk of Umbrinoth` crush here. |
| **7** | **Del'lynar Songwood** (`3487`) | **`943.3`** *(Po Ot)* | `816.4` | `2:08` | `9/32/10` (`12`, `#1`) / `8/33/10` (`6`) | **`Behemoth Bones` (`14/20 = 70%`, `#1`)**, `Chicken` (`2`) | Strict **`1:43` DPS race** to skip 2nd `Inexorable Advance`! Use `Feral Swiftness` + `Dash`/`Feral Charge (Cat)` to dodge `Arcane Orb` & `Arcane Images` while keeping **`95%+` active time** (never stand in `Overflowing Mana`). |
| **8** | **Sonya Darkhallow** (`3490`) | **`788.3`** *(Dellie Dwerfssön)* | `728.8` | `4:22` | `9/32/10` (`12`) / `8/33/10` (`6`, `#1`) | **`Behemoth Bones` (`16/20 = 80%`, `#1`)**, `Wyrmthalak` (`2`) | Long **`4:22` endurance fight** — **mana management check** (`Mageblood` + `Demonic Rune` + `Major Mana Potion`!). Tank boss next to Effigy pillar for **1-step LoS** on `Mark of the Raven` (`3.0s` cast) without dropping melee uptime (`>95%` target); burn `Avatar of Vengeance` cleanly; 2nd `Elune's Light` at `3:00`! |
| **9** | **Umbrinoth** (`3488`) | **`1,094.7`** *(Ænia Xer)* | `972.9` | `7:50` | **Tie `9/32/10` (`10`, `#1`) / `8/33/10` (`10`)** | **`Heart of Wyrmthalak` (`7`)**, **`Chained Essence` (`6`)**, `Behemoth` (`4`), **`Right Tusk` (`#1`!)** | **DEMON END-BOSS (`7:50` marathon)!** Mandatory **`Idol of Primal Attraction`** (`+3s` Rake/Shred vs Demons), **`Potion of Demon Slaying [9224]`** (refresh at `5:00`!), **`Right Tusk of Umbrinoth`** (`#1`!) or **`Heart of Wyrmthalak`** (Fire Res) / **`Chained Essence`** (adds). Run **`Greater Mageblood`** + `Demonic Runes` + `Major Mana Pots` + `Innervate` to sustain `50+` `Shifting Power` casts; align **2–3 `Elune's Light`** windows! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Future raid analysts MUST verify every single one of these **12 high-signal Feral Cat failure modes** when auditing logs:

1. **`Shifting Power [sp=1322605]` Drift or Low CPM (`<6.0` CPM on Patchwerk fights):**
   - On an `8.00s` CD (`7.00s` w/ 5pc T1), theoretical max is `~7.5 CPM`; `#1` logs hit **`6.3–6.8 CPM`** (`Bandalar 6.3`, `Wild King 6.8`). Flag any single-target boss below `80%` theoretical casts or gaps `>12s` between casts — every missed `Shifting Power` throws away `40` Energy (`~1` full `Shred`!). Also flag casting `Shifting Power` above `60` Energy (wasted Energy overcap) or running OOM without `Major Mana Potion` / `Demonic Rune` on `>3.5m` fights.
2. **Missing Mid-Fight `Ferocious Bite [sp=22829]` Weaving (`Predatory Discipline`) — OR Skipping `Rip [sp=9896]` for Bite Spam:**
   - **Flag A (Zero mid-fight Bites):** `#1` logs cast `Ferocious Bite` at **`2.3 CPM` (`7.4%–9.7%` of total DPS)** while `Rip` is already ticking (`>=4s` left) and Energy is `>=65`. Zero mid-fight Bites means the player is following the outdated Wowhead guide instead of exploiting `Predatory Discipline [sp=1328613]`!
   - **Flag B (Biting over `Rip`):** Casting `0` or `<55%` uptime `Rip` while spamming `10+` low-average Bites (`<1.8k` avg vs `#1`'s `2.4k–3.1k` avg) loses `~85–100 DPS`.
3. **Low `Rake [sp=9904]` (`<85%`) or `Rip [sp=9896]` (`<70%`) Uptime — or Clipping Bleeds:**
   - `#1` logs hold **`89.5%–92.5%` `Rake` uptime** and **`71.5%–80.3%` `Rip` uptime**. Check `0.01s` cast intervals: re-casting `Rake` `<9.0s` (without `Primal Attraction`) or `Rip` `<12.0s` (`<14.0s` w/ `Idol of the Dream`) clips final ticks and wastes Energy/CP. Also verify **`Idol of Primal Attraction [278969]`** on Demon bosses (`Torment`, `Umbrinoth`) — `Rake` CPM should drop sharply (`~4.5 CPM` vs `6.9 CPM`) while uptime stays `>90%`.
4. **High `Claw [sp=9850]` Usage on Behind-Accessible Bosses (`>1–2` Claws/fight):**
   - Both `#1` Bandalar (`27` Shred / `0` Claw) and `#1` Wild King (`53` Shred / `0` Claw) cast **ZERO `Claws`**. Being forced into front-facing `Claw` costs **`-15.1%` DPS (`-132 DPS` in sim)**. Check boss positioning or missing `Shredding Attacks 3/3`!
5. **Cat-Forming in `0/41/10` Pure Bear Talents (The Hybrid Spec Blunder):**
   - If a Feral off-tank spends `>50%` of a fight in Cat Form while specced `0/41/10` (missing `Shredding Attacks 3/3`, `Genesis 5/5`, `Nature's Majesty 2/2`), Cat DPS collapses by **`-300+ DPS`**. Flag immediately: brief off-tank bosses (*The Wild King* P3, *Council*) MUST be run in **`8/33/10` or `9/32/10`** (or dedicated `8/33/10` Hybrid only if main-tanking).
6. **Botched Pull Openers (`Pounce`, Post-Pull `Prowl`, Late `Shifting Power`, or `>2.5s` Opener Delay):**
   - Flag opening with `Pounce [sp=9827]` instead of `Ravage [sp=9867]` (wastes `Poised` and huge weapon damage), casting `Prowl` *after* combat starts (breaks/wastes GCD), or delaying first `Shifting Power` past `0:06`.
7. **`Blackhand's Breadth [sp=1318944]` Unpressed or Overlapping Raid Melee (`<20s` Gap):**
   - Flag equipping `Blackhand's Breadth [13965]` (`92%–93%` Top-20 adoption) and failing to activate its `20s` `+5%` crit debuff (`0` casts!), OR popping it `<20s` after another melee/hunter already applied `[sp=1318944]` (direct uptime waste!).
8. **Wrong Biome/Mob Trinket Equipped (`Behemoth Bones` in Hyjal, Missing `Seal of the Dawn` on Undead):**
   - Flag wearing `Behemoth Bones [280065]` across Hyjal Summit instead of `Cleansed Vilebranch Medallion [270275]` / `Rune of the Guard Captain [19120]` (`+42` AP + `0.7%` hit in Forest!) or `Gnomish Battle Chicken [10725]`.
   - Flag missing **`Seal of the Dawn [13209]`** on **Gharalis (`3345`)** or **Kathris (`3346`)** (`95%` Top-20!).
   - Flag missing **`Wild God's Favor [278487]`** / `Beast Slaying` on **Chillhowl**, or missing `Demon Slaying` / `Idol of Primal Attraction` on **Torment** & **Umbrinoth**.
9. **Wrong Flask, Missing `Well Fed [sp=1248420]`, Wrong Combat Potion, or Zero `Thistle Tea [sp=9512]`:**
   - **Flask:** Must be **`Flask of Natural Aggression [sp=1293741]`** (`+2%` crit in Hyjal/Barrow), never `Titans` or `Wisdom`.
   - **Food:** Must show **`Well Fed [sp=1248420]`** (`+20` Agi), NOT merely `Well Fed XP Boost [sp=1243969]` or Stamina food (`1248406`)! Flag `0` **`Dragonbreath Chili [sp=15851]`** (stacks free on top of `Well Fed`).
   - **Combat Potion & Tea:** Flag `0` **`Mighty Rage Potion [sp=17528]`** (or `Beast/Demon Slaying` on matching bosses) — remember `Mighty Rage` (`+60` Str = `+132` AP) beats `Major Frenzy` (`+80` AP)! Flag `0` **`Thistle Tea [sp=9512]`** on short/medium fights where mana wasn't needed for `Demonic Rune`.
   - **Mid-Combat Elixir Breaks:** Flag drinking `Mongoose` or `Firewater` mid-combat (forces an unshift out of Cat Form, costing `2` GCDs + mana!).
10. **Missing `+9` Weapon Enchant, Missing `+8` Weightstone/Sharpening Stone, or Wrong Gloves/Neck Enchants:**
    - Flag `Crusader` or `+25` Agi on 2H weapon instead of **`Superior Impact (+9) [sp=20030]`** (`eff=1896`) + **`Dense Weightstone/Sharpening Stone (+8)`** (`eff=1703`) — missing those two costs `~25–35 DPS` directly off the `1.0s` paw!
    - Flag unenchanted Neck (Forever has **`Enchant Necklace - Agility +5 (904)`**!) or outdated `+7` Agi gloves instead of Forever's **`Agility +10 (8206)`**.
11. **`Faerie Fire [sp=9907]` Assignment & `Curse of Recklessness` Exclusivity Check:**
    - Because `Faerie Fire` and `Curse of Recklessness` do **not** stack in Forever (`MinorArmorReduction`), flag TWO opposite errors:
      - If raid has **NO `Curse of Recklessness`**, Feral MUST maintain **`>=92%` `Faerie Fire`** applied within the first `3s` (flag late `0:15` first cast or `<85%` uptime!).
      - If raid **DOES** maintain `95%+` `Curse of Recklessness`, flag wasting Cat GCDs casting `Faerie Fire` (especially since in-form `Faerie Fire` no longer procs `Omen of Clarity`!).
12. **Zero `Windfury Totem [sp=10610]` / `Leader of the Pack` Group Placement & True Dead Gaps (`>4.5s`):**
    - Because `Windfury Totem` works in Cat Form (`88–96 DPS` = `~7.5%` of `#1` DPS!), flag any Feral placed outside a Shaman group (`0` `Windfury` hits!).
    - Flag any `>4.5s` non-pooling, non-mechanic cast gap (`>3` per boss) or `0`-DPS trash pulls (`Feral` should be top-3 raid trash DPS via multi-`Rake`, `Sapper`, and `Barkskin` + `Hurricane`).
