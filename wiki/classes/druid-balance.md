# Balance Druid — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 Meta Snapshot:** `2026-12-30` (`Hyjal Summit 20m` `n=260` + `The Barrow Deeps 10m` `n=180` + `3` `#1` Deep-Dives)
> **Linked APL & Sim Config:** [`balance/defaults.siml`](../apls/druid/balance/defaults.siml)
> **Sibling Druid Specs:** [Feral (Cat)](./druid-feral.md) · [Guardian (Bear)](./druid-guardian.md) · [Restoration](./druid-restoration.md)
> **Related Wiki Pages:** [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit Boss Brain](../bosses/hyjal-summit.md) · [The Barrow Deeps Boss Brain](../bosses/barrow-deeps.md) · [2026-12-30 Weekly Meta](../meta/2026-12-30-weekly-meta.md)

---

## Guide vs. Sim vs. Live Top-20: Critical Discrepancies at a Glance

Before auditing any Balance Druid combat log, account for these **7 verified divergences** between the Wowhead Patch 1.60.1 guide, `wowsims/forever` (`3fd7059`), and live `2026-12-30` Top-20 logs:

| Topic | Wowhead Guide (`1.60.1`) | Wowsims Forever (`defaults.siml`) | Live Top-20 & `#1` Reality (`2026-12-30`) | Audit Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Core Talent Split** | `35/0/16` or `38/0/13` (`5/5 Nature's Focus`, **`0/5 Heart of the Wild`**) | `33/0/18` (`5/5 Nature's Focus` + `5/5 Heart of the Wild`, `2/5 Dreamstate`, `0/3 Subtlety`) | **`36/0/15`** dominates (**`145/260 = 55.8%`** Hyjal, **`104/180 = 57.8%`** Barrow): `0/5 Nature's Focus`, `5/5 Heart of the Wild`, `5/5 Dreamstate`, `2/3 Subtlety`. `33/0/18` (`33/260` Hyjal) took `#1` on Council & Wild King. | **Never skip `5/5 Heart of the Wild` (`+10%` Int).** `36/0/15` is default; `33/0/18` wins heavy pushback/AoE (`Council`). |
| **Max `Starfire` Rank in Phase 1** | Lists `Starfire R7 [sp=25298]` | Defaults to `Starfire R7 [sp=25298]` (`Book of Starfire VII`, AQ20) | **100% (`3/3`) of Phase 1 `#1` logs cast `Starfire R6 [sp=9876]`** (`0` casts of `25298`). | **Do NOT flag `[sp=9876]` as downranking in Phase 1.** Rank 7 book is AQ20-gated. |
| **Crit Elixir** | `Elixir of the Owl [item=250337]` (`+25` Int, `+2%` Crit) | `Elixir of the Owl [item=250337]` | **100% (`3/3`) of `#1` logs use `Elixir of the Mongoose [item=13452 / sp=17538]`** (`+25` Agi, `+2%` **All** Crit). | `Arcane Brilliance [sp=23028]` overwrites Owl's `+25` Int under Forever's `ElixirStat` rules; Mongoose gives identical `+2%` spell crit + armor/dodge. |
| **Trinkets (Hyjal vs. Barrow)** | `Weakness Analyzer` + `Prism of Duality` (lists Forest icons situational; omits `Rune of the Dawn`, `Draconic Infused Emblem`, `Chained Essence`) | `Weakness Analyzer` + `Prism of Duality` | Hyjal Top-20: **Forest Icons (`177/260 = 68.1%`)**, `Weakness Analyzer` (`149/260 = 57.3%`), `Eye of the Beast` (`85/260 = 32.7%`), **`Rune of the Dawn` (`38/40 = 95%` on Undead bosses!)**, `Draconic Infused Emblem` (`11/20 = 55%` on Nythus), `Prism of Duality` only `25/260 (9.6%)`. | Always audit boss-type trinket swaps (`Rune of the Dawn` on Gharalis/Kathris, Forest icons in Hyjal, `Draconic` on Nythus/Umbrinoth, `Chained Essence` on Bandalar/Umbrinoth). |
| **Head & Legs Enchants** | `Arcanum of Focus [ench=2544]` (`+8` SP) | **`Arcanum of Rapidity [ench=2543]` (`+1%` Haste)** | Live `#1` logs predominantly run `Arcanum of Focus [ench=2544]` (`3/3` on Head; `2/3` on Legs). | Sim proves `1% Haste ≈ 9.52–10.0 SP > +8 SP`, making `Arcanum of Rapidity` mathematically BiS if available. |
| **Weapon & Off-Hand Enchants** | 2H `Spellblasting` (`+65` SP) for bosses; omits Off-Hand enchants | `Soulrip Staff` + `Spellblasting [ench=7662]` | `2/3` `#1` logs (`Bandalar`, `Wild King`) run **1H + `Revelation [ench=8217]`** + Off-Hand with **`Enchant Off-Hand - Wisdom [ench=7661]`** (`+6` Int / `+5` Spi). | Check Off-Hand enchant on any 1H+OH raider (`Wisdom [7661]` or `Superior Intellect [7659]`); `Revelation` is competitive on 1H+OH. |
| **Race Ranking (ST vs. AoE)** | Skyborne > Night Elf > Tauren everywhere | Night Elf (`1,056.8` short / `1,027.7` long) **edges Windshaper Skyborne** (`1,051.0` / `1,020.1`) on non-Elemental ST; Skyborne crushes AoE (`6,071.9` vs `5,986.8`). | Both Alliance (Night Elf / High Order Skyborne) and Horde (Windshaper Skyborne / Tauren) post World `#1` logs. | Night Elf `Elune's Light` (`+10%` crit / 15s) leads pure non-Elemental ST; Skyborne (`+2%` Haste, `+5%` vs Elementals) leads AoE & Elemental bosses. |

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Classic+ Forever transforms Balance Druid from 2004 Vanilla's OOM `Starfire` turret into an **Eclipse-weaving Arcane/Nature hybrid caster** with **uncapped DoT crits, cooldown-free `Hurricane` AoE, baseline `Omen of Clarity`, and raid-wide `Moonkin Aura`**.

### Core Reworked Mechanics (Verified from `wowsims/forever` Go Engine & `spells_auto_gen.go`)

1. **`Eclipse [sp=408248]` (3/3) & `Eclipse` Buff `[sp=408255]`:**
   - Grants **`+20%` flat critical strike chance to `Wrath`** (`+7% / +13% / +20%` per rank).
   - Every landed **`Wrath`** grants **`2` charges** of `Eclipse [sp=408255]` (max `4` stacks, `15s` duration). Each stack reduces the base cast time of your next `Starfire` by **`-0.50s`** (`-0.17s / -0.33s / -0.50s` per rank) — turning talented `3.00s` `Starfire` into **`2.50s` base** before Haste.
   - **Critical Engine Rule (`sim/druid/talents_balance.go`):** `Eclipse` triggers on **`CallbackOnCastResult`** (`OutcomeLanded`, `TriggerImmediately = true`) — charges are awarded as soon as the `Wrath` cast resolves its hit roll (so a `Starfire` queued immediately behind a hit-capped `Wrath` consumes a charge without waiting for travel time). A missed/resisted `Wrath` grants **0 charges**, and **every `Starfire` cast consumes 1 charge even if `Starfire` misses**.

2. **`Nature's Grace [sp=16880]` → Triggered Buff `[sp=16886]`:**
   - Completely reworked vs. 2004 Vanilla (`-0.5s` next cast): any **non-periodic** spell crit grants **`+10%` casting speed AND `-10%` GCD duration for `3.0s`** (not consumed on cast!).
   - Under `Nature's Grace`, a `1.50s` GCD drops to **`1.227s`** (`1.50 × 0.90 / 1.10`) before gear/racial haste!
   - **Batching & Exclusions (`talents_balance.go`):** Arrives **one spell batch after the crit**, so a cast queued simultaneously with a projectile landing does not benefit; **DoT ticks and `Hurricane` ticks `[sp=1278759]` NEVER trigger `Nature's Grace`** (even when they crit).

3. **Baseline `Omen of Clarity [sp=16864]` → `Clearcasting [sp=16870]` (Supercharged in `Moonkin Form`):**
   - Baseline passive (`2.0` RPPM, `10.0s` ICD outside Moonkin Form).
   - **`Moonkin Form [sp=24858]` doubles proc chance (`+100%` → `4.0` RPPM) AND halves ICD (`-50%` → `5.0s` ICD)!**
   - Proc chance per cast = `RPPM × omenSpeed(spell) / 60`, where `omenSpeed` uses cast time **after talent/set reductions** (`Starfire` = `3.0s`, `Wrath` = `1.5s`, instants = `1.5s`) — **Haste and `Nature's Grace` do NOT reduce proc chance**.
   - **Massive Forever Change:** **`Wrath [sp=9912]` does NOT consume `Clearcasting [sp=16870]`!** You can bank `Clearcasting` through a `Wrath` cast and spend it on high-mana `Starfire` (`236` mana), `Moonfire` (`281` mana), or `Hurricane` (`1,121` mana).
   - **AoE & Helpful Cast Quirks (`omen_of_clarity.go`):** Casting `Hurricane` rolls `Omen of Clarity` **once per active enemy in range** at cast start (after consuming any existing `Clearcasting`, so a free `Hurricane` can immediately re-proc `Clearcasting`!), whereas `Hurricane` ticks never roll it. In `Moonkin Form`, helpful spells (`Thorns`, `Innervate`, `Mark of the Wild`, `Nature's Grasp`) also roll `Omen`; shifting forms does not.

4. **DoT Ticks Can Crit (`ATTR_EX_8_PERIODIC_CAN_CRIT = 0x200`):**
   - Both **`Moonfire [sp=9835]`** and **`Insect Swarm [sp=24977]`** carry `ATTR_EX_8_PERIODIC_CAN_CRIT` in Classic+ Forever!
   - Verified in live `#1` logs: `Moonfire` DoT ticks crit at `25%–37.5%`, and `Insect Swarm` ticks crit at `12.9%–20.3%`, scaling with `Vengeance [sp=16909]` (`+100%` crit damage bonus → `200%` crits on Arcane and Nature spells!).

5. **`Moonkin Form [sp=24858]` + Passives `[sp=24905]` & `[sp=24907]`:**
   - **Raid-Wide `RaidCrit` Aura:** `Moonkin Aura [sp=24907]` is `E_APPLY_AREA_AURA_RAID` with a **`45 yd` radius** granting **`+3%` ALL Crit (Melee, Ranged, AND Spell — identical raid-wide buff to Feral's `Leader of the Pack [sp=24932]`, sharing the single mutually exclusive `RaidCrit` slot!)** to the entire raid, NOT just your 5-man party and NOT spell-only! Because they give the exact same `+3%` All Crit, dynamic transitions between `Moonkin Aura` and `LotP` cost zero crit to anyone, and WCL omits untouched `100%`-uptime passive raid auras when no Druid shifts form mid-fight.
   - Absorbs old `Moonfury`: **`+10%` Arcane & Nature damage**, `+360%` base & bonus Armor, Polymorph immunity, and `Omen of Clarity` `2×` RPPM / `0.5×` ICD. `Remove Curse [sp=2782]` is castable in `Moonkin Form`; `Abolish Poison [sp=2893]` and heals drop form.

6. **Cooldown-Free, Haste-Scaled `Hurricane [sp=17402]` → Tick `[sp=1278759]`:**
   - **No 60-second cooldown!** `10.0s` channel (`10` ticks at `1.0s` base interval, **accelerated by Spell Haste**), `8 yd` radius, `1,495` base mana (`1,121` with `3/3 Moonglow`), `-20%` enemy melee attack speed.
   - Each tick deals `132` base Nature damage + `0.03` SP coeff (`0.30` total over 10 ticks), scales with `Genesis` (`+10%`), **cannot partially resist** (`SpellFlagNoPartialResist`), and **can crit** (`200%` with `Vengeance`).
   - On heavy AoE fights (`Council of Thorns`), `Hurricane` reaches **`88.7%` of total damage (`1,845.6` DPS from Hurricane alone)**.

7. **Reworked Key Talents & Mana Engine:**
   - **`Starlight Wrath [sp=16814]` (5/5):** `-0.5s` cast time on **both** `Wrath` (`2.0s → 1.5s`) and `Starfire` (`3.5s → 3.0s`) AND **`-50%` mana cost on `Wrath`**!
   - **`Moonglow [sp=16845]` (3/3):** Moved to Tier 2; **`-25%` mana cost** on damaging spells (`Wrath`, `Starfire`, `Moonfire`, `Insect Swarm`, `Hurricane`). Combined with `Starlight Wrath`, `Wrath` costs just **`~45` mana** (base `120 × 0.5 × 0.75` / additive floor `~30–45`), making `Wrath` virtually mana-neutral.
   - **`Heart of the Wild [sp=17003]` (5/5):** Moved from Feral to **Restoration Tier 1**; grants **`+10%` total Intellect** (`+2%/pt`), directly boosting mana pool, spell crit, and `Innervate` value.
   - **`Naturalist [sp=17069]` (5/5):** `+10%` **all damage dealt** (Arcane, Nature, and item procs/explosives) + `-0.5s` `Healing Touch`/`Wild Growth` cast time.
   - **`Reflection [sp=17106]` (3/3):** **`50%` Spirit mana regeneration** continues while casting (up from Vanilla's `15%`!).
   - **`Dreamstate [sp=408258]` (5/5):** Replaces `Moonfury` in Balance Tier 6. Casting **`Innervate [sp=29166]`** (`+400%` Spirit regen, `100%` while casting, `20s`, `6 min` CD) on another player grants **you `20%–100%` of its effect as well** — turning every Balance Druid into a zero-loss healer mana battery!
   - **`Nature's Reach [sp=16819]` (2/2):** `+20%` Balance range (`30 yd → 36 yd`) AND **`+4%` Spell & Melee Hit**.
   - **`Nature's Splendor [sp=1223083]` (1/1):** `Moonfire` `+3s` (`12s → 15s`, `5` ticks), `Insect Swarm` `+2s` (`12s → 14s`, `7` ticks; **`16s / 8` ticks** with `Swarming Idol [item=272430]`, **`20s / 10` ticks** with `5pc T1` + `Swarming Idol`).
   - **`Moon and Stars [sp=16821]` (2/2):** `+10%` `Moonfire` damage & crit chance + **`100%` pushback immunity on `Starfire`**.
   - **`Barkskin [sp=22812]`:** `1 min` CD, `15s` duration, `-20%` physical damage taken, **`100%` spell pushback immunity**, usable while stunned/feared/incapacitated, and **castable in `Moonkin Form`**.

### Core Balance Spell Reference Table (`Patch 1.60.1`, Level 60)

| Spell | Phase 1 Max Rank & ID | Base Cast (Talented) | Base Mana (`3/3 Moonglow`) | Base Damage | SP Coeff | Forever Mechanics Notes |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| **Starfire** | Rank 6 `[sp=9876]` *(R7 `[sp=25298]` = AQ20 book)* | `3.5s` (`3.0s` / **`2.5s` Eclipse**) | `315` (`236`) | `439–516` Arcane | **`1.00`** | Consumes 1 `Eclipse` charge on cast complete (even on miss). `100%` pushback immune (`Moon & Stars`). |
| **Wrath** | Rank 8 `[sp=9912]` | `2.0s` (`1.5s`) | `120` (`~30–45` w/ SW+MG) | `92–102` Nature *(+PPL)* | **`0.571`** | Travel speed `20 yd/s`. `+20%` crit (`Eclipse`), grants `2` `Eclipse` charges on hit roll. **Never consumes `Clearcasting`.** |
| **Moonfire** | Rank 10 `[sp=9835]` *(R1 `[sp=8921]`)* | Instant (`1.5s` GCD) | `375` (`281`) | `129–150` hit + `60`/3s (`5` ticks = `15s`) | `0.15` hit + `0.13`/tick (`0.80` total w/ NS) | **Ticks crit (`200%` w/ Vengeance).** Most expensive ST spell; `+10%` crit/dmg (`Moon & Stars`), `+10%` DoT (`Genesis`). |
| **Insect Swarm** | Rank 5 `[sp=24977]` | Instant (`1.5s` GCD) | `160` (`120`) | `31`/2s (`7` ticks = `14s`; `8` ticks w/ Idol) | `0.158`/tick (`1.106` / `1.264` w/ Idol) | **Ticks crit (`200%`), full Spell Piercing per tick (`SpellFlagFullResistanceTicks`).** Applies `-2%` enemy hit debuff. |
| **Hurricane** | Rank 3 `[sp=17402]` / Tick `[sp=1278759]` | `10s` Channel (`1.0s` base tick, Haste-scaled) | `1,495` (`1,121`) | `132`/s Nature (`8 yd` radius) | `0.03`/tick (`0.30` total) | **0s CD!** No partial resists; ticks crit (`200%`); casts roll `Omen` & `Draconic Emblem` **per enemy**; ticks roll neither `Omen` nor `Nature's Grace`. |
| **Faerie Fire** | Rank 4 `[sp=9907]` | Instant (`1.5s` GCD) | `115` | `-505` Armor (`40s`) | — | Mandatory raid debuff if no Feral/Guardian/Resto maintains it; `36 yd` range with `Nature's Reach`. |
| **Innervate** | `[sp=29166]` | Instant (`6 min` CD) | `5%` base | `+400%` Spirit regen (`20s`) | — | `100%` mana regen while casting. With `5/5 Dreamstate`, **always cast on a healer/caster** to get `200%` raid value! |

### Races (Verified from `general-racials.md` & `TestBalance.results`)

| Race | Faction | Forever Racials Relevant to Balance | `TestBalance` Sim DPS (`Short ST` / `Long ST` / `Long Multi`) | Verdict |
| :--- | :---: | :--- | :---: | :--- |
| **Night Elf** | Alliance | `Elune's Light [sp=1259799]` (`+10%` Crit, `15s`), `Shadowmeld [sp=20580]` (in-combat threat drop, `2m` CD), `Quickness [sp=20582]` (`+2%` move speed, `+1%` dodge) | **`1,056.8`** / **`1,027.7`** / `5,986.8` | **#1 Single-Target** (non-Elemental); `Shadowmeld` threat drop is huge on pull/AoE. |
| **High Order Skyborne** | Alliance | `Wind Blessed [sp=1259710]` (`+2%` Haste), `Elemental Insight [sp=1259707]` (`+5%` vs Elementals), `Read Leyline [sp=1259705]` (`+50%` HP/Mana regen `15s`, cannot stack w/ Innervate) | `~1,051+` / `~1,020+` / **`6,071.9+`** | **#1 Multi-Target, Elemental Bosses & Mana Sustain** (`Read Leyline` pre-pull in APL!). |
| **Windshaper Skyborne** | Horde | `Wind Blessed [sp=1259710]` (`+2%` Haste), `Elemental Insight [sp=1259707]` (`+5%` vs Elementals), `Skysight [sp=1259686]` (`+15%` move speed `30s`) | `1,051.0` / `1,020.1` / **`6,071.9`** | **#1 Horde PvE & Speedrun Race** (`+2%` Haste + burst sprint between packs). |
| **Tauren** | Horde | `Endurance [sp=20550]` (`+5%` HP), `War Stomp [sp=20549]` (`2s` AoE stun, `1.5m` CD), `Plainsrunning [sp=1259918]` | `1,044.1` / `1,024.3` / `5,940.6` | Lowest raw PvE DPS (`-12.8` ST / `-131.3` AoE), but sturdy HP + AoE stun utility. |

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

Every competitive Balance Druid starts from the **same 44-point DPS skeleton** (`31` Balance + `13` Restoration):
- **Mandatory 31 Balance Points:** `5/5 Starlight Wrath [sp=16814]`, `5/5 Genesis [sp=1223081]`, `3/3 Moonglow [sp=16845]`, `2/2 Moon and Stars [sp=16821]`, `2/2 Nature's Majesty [sp=1223082]`, `2/2 Nature's Reach [sp=16819]`, `1/1 Nature's Splendor [sp=1223083]`, `1/1 Insect Swarm [sp=5570]`, `5/5 Vengeance [sp=16909]`, `1/1 Nature's Grace [sp=16880]`, `3/3 Eclipse [sp=408248]`, `1/1 Moonkin Form [sp=24858]`.
- **Mandatory 13 Restoration Points:** `5/5` Tier 1 (**`5/5 Heart of the Wild [sp=17003]`** in Live Meta & Sim — **NOT** `Nature's Focus` alone as Wowhead suggests!), `5/5 Naturalist [sp=17069]`, `3/3 Reflection [sp=17106]`.

The **remaining 7 flex points** create the live meta splits across **`Dreamstate [sp=408258]`** (Balance), **`Subtlety [sp=17118]`** (Resto `-10%/pt` threat), **`Nature's Focus [sp=17063]`** (Resto `14%/pt` Arcane/Nature pushback resist), and CC talents (`Overgrowth [sp=17245]` / `Improved Entangling Roots [sp=16918]` / `Improved Starfire [sp=16850]`):

### Live Top-20 Talent Distribution (`2026-12-30`) vs. Guide & Sim

| Talent Split | Exact Flex Allocation (Beyond 31 Bal + `HotW`/`Nat`/`Ref`) | Source / Origin | Hyjal Summit Top-20 (`n=260`) | Barrow Deeps Top-20 (`n=180`) | When to Run It |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`36/0/15`** | `5/5 Dreamstate`, `5/5 HotW`, `2/3 Subtlety`, `0/5 Nature's Focus` | **Live Meta #1** (`Bandalar #1` decoded) | **`145/260 (55.8%)`** | **`104/180 (57.8%)`** | **Default all-around raid spec.** Max `+10%` Int (`HotW`), full `100%` Innervate sharing (`5/5 Dreamstate`), `-20%` threat (`2/3 Subtlety`). |
| **`35/0/16`** | `4/5 Dreamstate`, `5/5 HotW`, `3/3 Subtlety` *(or Wowhead AoE Threat: `5/5 NF`, `0/5 HotW`)* | Live #2 Hyjal / Wowhead AoE Threat | `47/260 (18.1%)` | `24/180 (13.3%)` | Threat-tight pulls, weak-threat tanks, or heavy trash `Hurricane` spam (prefer `5/5 HotW` over `5/5 NF`). |
| **`33/0/18`** | `2/5 Dreamstate`, `5/5 HotW`, **`5/5 Nature's Focus`**, `0/3 Subtlety` (`5532220115001321--5553`) | **Wowsims `defaults.siml`** (`Council #1` & `Wild King #1` decoded) | `33/260 (12.7%)` | `28/180 (15.6%)` | **Best spec for heavy raid-damage `Hurricane`/`Wrath` pushback** (`Council of Thorns`, `Torment`, `Chillhowl`, `The Wild King`). |
| **`38/0/13`** | `5/5 HotW` (or `5/5 NF`), `0/3 Subtlety`, + `7` Balance flex (`5/5 Dreamstate` + `2/2 Overgrowth`/`Imp Starfire`, or Wowhead CC `3/3 Imp Roots` + `2/2 Overgrowth` + `2/2 Imp Starfire`) | Wowhead CC / Max Balance Flex (`Sonya #1`) | `15/260 (5.8%)` | `11/180 (6.1%)` | Utility/CC fights or raids with strong Paladin `Salvation` / high tank threat needing `0` points in `Subtlety`. |
| **`34/0/17`** | `3/5 Dreamstate`, `5/5 HotW`, `4/5` split (`NF`/`Subtlety`) | Hybrid (`Umbrinoth #1`) | `9/260 (3.5%)` | `6/180 (3.3%)` | Long endurance fights (`Umbrinoth` 8m+) balancing `Dreamstate` with extra pushback/threat mitigation. |
| **`31/0/20`** | `0/5 Dreamstate`, `5/5 HotW`, `5/5 NF`, `2/3 Subtlety` (or `Natural Shapeshifter`) | Self-Innervate / High-Resto (`Battalion #1`) | `8/260 (3.1%)` | `5/180 (2.8%)` | Fights where you keep `Innervate` for yourself or shift out frequently for dispels/off-heals. |
| **`37/0/14`** | `5/5 Dreamstate`, `1` flex Bal, `1/3 Subtlety` | Minor variant | `3/260 (1.2%)` | `2/180 (1.1%)` | Marginal variant of `36/0/15`. |

> **Why Live Meta Rejects Wowhead's `0/5 Heart of the Wild`:** With `2/2 Moon and Stars`, `Starfire` ALREADY has `100%` pushback immunity, and `Barkskin [sp=22812]` covers `15s` of pushback-free `Hurricane` every `60s`. Taking `5/5 Nature's Focus` *instead of* `5/5 Heart of the Wild` forfeits **`+35–40` Intellect** (`+525–600` max mana + `~0.6%` Spell Crit) on every fight. If you want `Nature's Focus`, take **both** (`33/0/18`, matching Wowsims & `#1` Council/Wild King) rather than cutting `Heart of the Wild`.

---

## 3. Rotation, Cooldowns & Translated Sim APL

Full synced source file: [`wiki/apls/druid/balance/defaults.siml`](../apls/druid/balance/defaults.siml).

### Translated Wowsims Forever APL (Human-Readable Priority)

#### A. Pre-Pull Sequence (Exact Timing from `defaults.siml`)
Let `T_flight = Wrath travel_time` (`distance / 20s`, e.g., `1.00s` at `20 yd`), `T_pull = Wrath cast_time + T_flight`, and `T_ley = Wrath hasted_GCD + T_pull + 0.05s`:
1. **`-T_ley` (~`-4.0s`):** If wearing `Headmaster's Charge [item=13937]` for pre-pull buffing, activate it (`+20` party Intellect, `15 min` buff) and swap to your main weapon before combat.
2. **`-T_ley` (~`-4.0s`, High Order Skyborne only):** Cast **`Read Leyline [sp=1259705]`** (`1.5s` GCD finishes `50–100ms` before first `Wrath`).
3. **`-(T_pull - 0.05s)` (~`-2.45s` at `20 yd`):** Pre-cast **`Wrath #1`** so it lands `~0.05s` after pull (immediately banking `2` `Eclipse` charges).
4. **`-(T_flight - 0.05s)` (~`-0.95s`):** Immediately queue **`Wrath #2`** as `Wrath #1` finishes casting (banking up to `4` `Eclipse` charges right at pull — protecting against an early miss and setting up immediate `Starfire` spam!).

#### B. Single-Target Priority (Strict Sim APL Order)
1. **Potions & Runes (Off-GCD):**
   - Drink **`Major Mana Potion [item=13444]`** if `< 80%` mana (only if fight length threatens OOM; otherwise prioritize offensive pot!).
   - Drink **`Major Spellblasting Potion [item=250937]`** (`+47` SP for `30s`, `2 min` CD) on pull / CD when mana allows (note: in live `#1` sub-3 min logs, players use **1–2× `Major Spellblasting Potion`** and rely on `Innervate` + `Demonic/Dark Rune` instead of mana pots!).
   - Pop **`Dark Rune [item=20520]` / `Demonic Rune [item=12662]`** if `< 70%` mana (`1 min` CD, separate from potions!).
2. **Major Cooldowns & On-Use Items (`autocast_other_cooldowns`):**
   - Use **`Weakness Analyzer [item=272438]`** (`Analyzing Weaknesses [sp=1291101]`: `+5%` crit until next non-periodic crit), **`Eye of the Beast [item=13968]`** (`+7%` Spell Hit for `20s` — pop on pull if under hit cap!), **`Elune's Light [sp=1259799]`** (Night Elf `+10%` crit for `15s` — align with `Major Spellblasting Potion`), and Engineering explosives (**`SAF-T Clever Dynamite [item=260814]`** / **`Goblin Sapper Charge [item=10646]`** on cleave/melee range) + **`Oil of Immolation [item=8956]`** (`Fire Shield [sp=11350]`, `3s` category CD — does NOT share potion CD!).
3. **`Innervate [sp=29166]`:** Cast when `< 40%` mana (live logs & healers often call it at `30%–50%` mana so you get a second cast on `6m+` fights like `Umbrinoth`). With `5/5 Dreamstate`, **NEVER self-cast** when a healer or arcane mage needs mana — gifting gives **both** of you `100%`!
4. **Boss Execute Finisher (`remaining_time <= 2.5s`):** Cast **`Moonfire [sp=9835]`** as a final instant-cast damage snipe when no hard cast can finish before boss death.
5. **Maintain DoTs (Only if Target Lives `> 8s` — Zero Early Clipping!):**
   - **`Moonfire [sp=9835]`:** Apply/refresh ONLY after it expires (`max_overlap=none`). `15s` duration (`5` ticks).
   - **`Insect Swarm [sp=24977]`:** Apply/refresh ONLY after it expires (`max_overlap=none`). `14s` base / **`16s`** with `Swarming Idol` / **`20s`** with `5pc T1 + Idol`.
   - *Rule:* Never clip an active `Moonfire` or `Insect Swarm` tick! Let the last tick land first.
6. **`Starfire [sp=9876]` under `Eclipse [sp=408255]` (`$eclipse_handler`):**
   - Cast `Starfire` whenever:
     - `Eclipse` buff is active (`>= 1` stack) and you are not currently casting `Starfire`; **OR**
     - `Eclipse` has `>= 2` stacks while you are currently finishing a `Starfire` (queueing the second hasted `Starfire`); **OR**
     - You are hit-capped (`17%` total spell hit) and currently finishing a `Wrath` (since its hit roll will grant `2` charges on cast complete).
   - *Under-Hit-Cap Adjustment:* If below `17%` hit, wait for the `Wrath` cast result (or keep `2+` stacks banked) before queueing `Starfire`; **never hardcast an un-Eclipsed `3.0s` `Starfire`!**
7. **`Wrath [sp=9912]` (Generator & Mana-Conserve Filler):**
   - Cast `1` `Wrath` every `2` `Starfires` to regenerate `2` `Eclipse` charges (`1:2` cycle).
   - **OOM Lever:** Because `Wrath` costs only `~30–45` mana and deals respectable Nature DPS (with `+20%` crit from `Eclipse`), shifting to **`Wrath` spam** and/or dropping `Moonfire` (`281` mana) keeps DPS high while waiting for `Innervate` / Runes.
   - **Clearcasting Banking:** Never panic-spend `Clearcasting` on `Wrath` — `Wrath` **does not consume** `Clearcasting [sp=16870]`, so carry it into your next `Starfire`, `Moonfire`, or `Hurricane`.

#### C. 2–4 Target Cleave & 5+ Target AoE / Trash Priority (`defaults.siml`)
- **2–3 Targets (Living `> 8s`):** Multi-DoT **`Moonfire [sp=9835]`** and **`Insect Swarm [sp=24977]`** on all targets (up to `max_dots=4`, zero overlap!), alternating `IS → MF` per target so `Moonfire` direct crits space out `Nature's Grace` procs (`1.227s` GCD!), then run `Wrath → 2× Starfire` on the primary skull target.
- **4 Targets:** Apply `Moonfire` + `Insect Swarm` to all `4` targets first (if they will survive `> 8s`), **then immediately channel `Hurricane [sp=17402]`** once both DoTs are active on all `4`. On short-lived trash (`< 8s` TTD), skip DoTs and go straight to `Hurricane`.
- **5+ Targets (`Bandalar` adds, `Council of Thorns` treants, `Well of Sorrow` adds, `Umbrinoth` Imps/Felhunters, Trash):** **Immediately channel `Hurricane [sp=17402]` nonstop** (0s CD!). Pair with **`Barkskin [sp=22812]`** whenever taking AoE/cleave damage to prevent channel pushback, and weave **`Goblin Sapper Charge` / `Chained Essence of Eranikus`** on pull/wave spawns.
- **Movement Rule:** Never stand idle while repositioning — cast instant `Insect Swarm` / `Moonfire` refreshes (or `Moonfire R1 [sp=8921]` if conserving mana and R10 DoT is already active, since Forever preserves the higher-rank DoT while landing R1's direct hit!) or `Faerie Fire` refresh.

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Exact Rating Conversions & Caps (`sim/core/base_stats_auto_gen.go`)
- **Spell Hit Cap (Level 63 Boss):** **`17.0%`** total (`16%` base miss + `1%` resist floor eliminated on Forever; `defaults.siml` targets `17%`).
  - `2/2 Nature's Reach [sp=16819]` grants **`4.0%`** → **Need `13.0%` (`130` Hit Rating)** from gear (or `120` with `Artisan's Precision` Dwarf / `2pc T1` `+1%` Hit).
  - **Conversion:** **`10.0` Hit Rating = `1.0%` Spell Hit**.
- **Spell Crit Conversion:** **`14.0` Crit Rating = `1.0%` Spell Crit** (`60` Intellect = `1.0%` Spell Crit).
- **Spell Haste Conversion:** **`10.0` Haste Rating = `1.0%` Spell Haste** (scales both cast times AND `Hurricane` tick speed!).

### Stat Weights: Wowhead Guide vs. Wowsims Forever (`TestBalance-StatWeights-Default` & `presets.ts`)

| Stat | Wowsims Phase 1 BiS (`TestBalance.results`, per 1 stat) | Wowsims Phase 1 BiS (per `1%` / rating equiv) | Wowsims Pre-Raid BiS (`presets.ts`) | Wowhead Guide (`1.60.1`) | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Spell Piercing** | **`1.92`** | `1.92` / pt | — | `1.98` / pt | Highest per-point stat against non-zero boss resistances. |
| **Spell Damage** | **`1.00`** | `1.00` / pt | `1.00` | `1.00` | Baseline reference (`1.00` EP). |
| **Spell Hit** | `0.72` / rating *(at `15.6%`)* | `7.19` / `1%` *(BiS)* · **`11.50`** / `1%` *(Pre-Raid)* | **`1.15`** / rating | `11.73` / `1%` | **#1 stat below cap** because missed `Wrath` = zero `Eclipse` charges! |
| **Spell Haste** | **`0.95`** / rating | **`9.52`** / `1%` *(BiS)* · **`10.00`** / `1%` *(Pre-Raid)* | **`1.00`** / rating | `9.66` / `1%` | **Beats Crit per `1%` AND beats Crit Rating by `+46%` per point!** |
| **Spell Crit** | `0.65` / rating | `9.13` / `1%` *(BiS)* · `10.08` / `1%` *(Pre-Raid)* | `0.72` / rating | `10.82` / `1%` *(overstated)* | `200%` crits (`Vengeance`) + `Nature's Grace`, but `14` rating/`1%` drags rating value below Haste. |
| **Arcane Damage** | `0.66` | `0.66` / pt | `0.62` | `0.62` | `Starfire` + `Moonfire` share (~62%–66% of ST DPS). |
| **Nature Damage** | `0.34` | `0.34` / pt | `0.38` | `0.38` | `Wrath` + `Insect Swarm` (spikes massively on `Hurricane` AoE!). |
| **Intellect** | `0.24` | `0.24` / pt | `0.23` | `0.27` | Multiplied by `+10%` (`5/5 Heart of the Wild`) & `+10%` (`Kings`). |
| **MP5 / Spirit** | `0.095` / `0.056` | — | `0.08` / `0.02` | — / `0.05` | Spirit scaled by `50%` in-combat regen (`Reflection`) + `Innervate`. |

### Phase 1 Raid BiS vs. Pre-Raid BiS & Set Bonuses

- **Set Bonuses Worth Knowing:**
  - **`Feralheart Raiment [itemset=1667]` (Tier 0.5 — Pre-Raid BiS, worn by `#1` Wild King `Dobbieofc Druid`!):** `2pc`: `+8` All Res; `3pc`: `8` MP5; **`4pc [sp=450608]`**: chance on spellcast to restore `200` mana; `5pc`: `5%` proc `+10%` run speed; **`6pc [sp=14047]`**: `+23` Spell Power (+`40` AP). Full 6pc is Pre-Raid BiS and roughly `~7%` behind full Phase 1 off-piece BiS.
  - **`Grovekeeper Eclipse [itemset=2114]` (Tier 1 Balance):** **`2pc [sp=1300940]`**: `+1%` Spell Hit; `3pc`: `-15s` `Nature's Grasp` CD; **`4pc [sp=1335846/1301073]`**: `+14` SP (`+35` total SP vs. **Demons** — strong on `Torment` & `Umbrinoth`!); **`5pc [sp=1301242]`**: **`Insect Swarm` duration `+4s`** (`18s` / `20s` w/ `Swarming Idol`). Full T1 is roughly equal to 6pc T0.5 (`~7%` behind Active BiS off-pieces), though `2pc`/`4pc` are solid stepping stones or Demon-boss swaps.

| Slot | Phase 1 Raid BiS (`Wowhead` / `defaults.siml`) | Key Stats | Source | Pre-Raid BiS / Situational Swap |
| :--- | :--- | :--- | :--- | :--- |
| **Head** | `Starsong Circlet [item=278457]` | `29` SP, `18` Hit, `5` Pierce, `13` Int | Lady Starsong (Hyjal) | `Feralheart Cowl [item=226773]` / `Spellweaver's Turban [item=22267]` (`33` SP, `10` Hit) |
| **Neck** | `King's Covenant [item=278495]` | `27` SP, `11` Hit, `6` Int | Valdrus Blackthorne (Hyjal) | `Orb of the Darkmoon [item=19426]` / `Nacreous Shell Necklace [item=22403]` |
| **Shoulders** | `Deepburn Mantle [item=278946]` | `26` SP, `15` Hit, `14` Crit | Umbrinoth (Barrow) | `Feralheart Spaulders [item=226778]` / `Auroral Epaulets [item=278607]` |
| **Back** | `Decayer's Drape [item=278270]` | `16` SP, `10` Hit, `5` Pierce | Ancient of Decay (Hyjal) | `Arcanoweave Cloak [item=272411]` (`75` Reals: `16` SP, `10` Hit, `8` Int) |
| **Chest** | `Starshaper Vestments [item=278307]` | `36` SP, `14` Crit, `21` Int | Anara Chillwind (Hyjal) | `Feralheart Vest [item=226776]`; **Humanoids:** `Vest of Unshackled Beasts [item=278541]`; **Demons:** `Darlissa's Embrace [item=278964]` |
| **Wrist** | `Bracers of the Unmade King [item=280208]` | `18` SP, `3` Pierce, `12` Int | Valdrus Blackthorne (Hyjal) | `Feralheart Wraps [item=226775]` / `Master's/Adventurer's Bracers of Magic` |
| **Hands** | `Songwood Grasps [item=278941]` | `19` SP, `19` Hit, **`10` Haste**, `12` Int | Del'lynar Songwood (Barrow) | `Feralheart Hands [item=226777]` / `Gloves of Unbound Thought [item=279485]` |
| **Waist** | `Belt of the Archmage [item=18405]` *(or `Wildkeeper's Cord [item=278204]`)* | `20` SP, `14` Crit, `16` Int *(`16` SP, `15` Hit, `5` MP5)* | Tailoring *(Bandalar)* | `Belt of the Archmage` is both Pre-BiS & BiS; `Ban'thok Sash [item=11662]` budget Hit |
| **Legs** | `Miststalker Leggings [item=278414]` | `36` SP, `28` Crit, `12` Int | Old Gloomlurker (Hyjal) | `Ironfeather Leggings [item=252486]` (LW: `38` SP, `14` Crit, `18` Int — very close!) |
| **Feet** | `Summitrider Footpads [item=278274]` | `14` SP, `19` Hit, `15` Int, `11` Spi | Sylvestris (Hyjal) | `Feralheart Galoshes [item=226774]`; **Humanoids:** `Footpads of Final Judgment [item=278976]`; **Undead:** `Footwraps of the Fallen Watch [item=278254]` |
| **Rings** | `Signet of Darkhallow [item=278981]` + `Band of the Bound Wyrm [item=278395]` *(or `Warden's Signet of Brilliance [item=275982]`)* | `16` SP/`12` Hit/`3` Pierce + `15` SP/`13` Hit *(or `18` SP/`14` Crit)* | Sonya (Barrow) + Hyjal / Watchers Exalted | `Rune Band of Wizardry [item=22339]` + `Channeler's Ring [item=272406]` (`75` Reals) |
| **Weapon** | **2H:** `Soulrip Staff [item=278229]` (`98` SP, `28` Crit + `2` RPPM Shadow/Mana drain, `3×` Undead) | **1H+OH:** `The Tangleclaw [item=278668]` / `Astralthorn Dagger [item=278454]` (`98` SP, `3` Pierce) + `Ancient Cornerstone Grimoire [item=17067]` (`21` SP + Skeleton) | Kathris / Tangleclaw / Starsong / Onyxia | Pre-BiS: `Headmaster's Charge [item=13937]` (`+20` party Int pre-pull swap!) or `Ironbark Staff [item=20069/20220]`; `Hand of Edward the Odd [item=2243]` + `Therazane's Touch [item=19315]` took `#1` Wild King! |
| **Idol** | `Swarming Idol [item=272430]` (`+2s` `Insect Swarm`) **OR** `Idol of the Wild Court [item=278460]` (`Wrath` crits extend `IS` `+1s`, `+3s` vs Beasts) | Equal ST BiS (`Wild Court` pulls ahead on Beasts & `TestBalance`: `1,025.8`) | `50` Reals (Pix Xizzix) / Lady Starsong | `Idol of the Moon [item=23197]` (`+33` Moonfire dmg); `Talons of Wrath [item=249441]` (`50%` on Wrath for `35` Mana — endurance option) |

### Live Top-20 Trinket Adoption Table (`2026-12-30` — Hyjal `n=260` & Barrow Deeps `n=180`)

| Trinket & Item ID | Classic+ Forever Effect | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Boss-Specific Verdict |
| :--- | :--- | :---: | :---: | :--- |
| **`Weakness Analyzer [item=272438]`** | Passive **`+18` SP**; On-Use `Analyzing Weaknesses [sp=1291101]`: `+5%` crit for `20s` or until next non-periodic crit (`6m` CD). (`125` Reals) | **`149 (57.3%)`** | **`133 (73.9%)`** | **Universal Slot 1 anchor.** Always verify on-use cast in logs! |
| **`Jewel of the Guard Captain [item=270225]`** *(H)* / **`Cleansed Vilebranch Icon [item=270276]`** *(A)* | Passive `+8` SP, `+7` Crit Rating (`0.5%` crit); **tripled to `+24` SP in Forest/Grassland zones** (`Hyjal Summit`!). | **`177 (68.1%)`** *(104 H + 73 A)* | `32 (17.8%)` *(14 H + 18 A)* | **Mandatory in Hyjal Summit!** Unequip inside non-Forest Barrow Deeps bosses (only `8` SP outside Forest!). |
| **`Eye of the Beast [item=13968]`** | Passive **`+1%` Spell Crit**; On-Use `[sp=1287840]`: **`+7%` Spell Hit for `20s`** (`5m` CD). | **`85 (32.7%)`** | **`103 (57.2%)`** | **#2 trinket in Barrow Deeps** & best hit-bridge trinket pre-cap. |
| **`Rune of the Dawn [item=19812]`** | Passive **`+46` Spell Power vs. Undead**. | **`38 (14.6%)`** | `0 (0.0%)` | **Hard BiS (`19/20 = 95%`) on BOTH `Gharalis` and `Kathris`!** |
| **`Prism of Duality [item=278304]`** | Passive **`+12` Hit Rating** (`1.2%` Hit); **`2.65` RPPM** (`0.1s` ICD) `123–185` Arcane/Nature bolt (**`3×` vs. Elves**). | `25 (9.6%)` | `21 (11.7%)` | Sim ST BiS (`#1` Wild King & `#1` Khalith); skyrockets vs. Elf bosses (`Anara`, `Sylvestris`, `Tracker`, `Del'lynar`, `Sonya`). |
| **`Draconic Infused Emblem [item=22268]`** | `+15` Fire Res; **`8%` proc** on spell hit (`+35` SP for `10s`, **doubled to `+70` SP vs. Dragonkin**; **rolls per enemy on `Hurricane` cast!**). | `20 (7.7%)` | `24 (13.3%)` | **BiS swap on `Nythus` (`11/20 = 55%`, `#1`!)** and elite on **`Umbrinoth` (`8/20 = 40%`)** (Fire Res + Imp/Felhunter `Hurricane` rolls). |
| **`Briarwood Reed [item=12930]`** | Passive **`+15` SP** (doubled to `+30` SP in Marsh/Swamp areas). | `7 (2.7%)` | `28 (15.6%)` | Solid passive SP fallback in Barrow Deeps (`7/20` on `Well of Sorrow`, `#1` on `Tracker` & `Sonya`). |
| **`Wild God's Blessing [item=291869]`** | `+20` Nature Res + **`+53` Spell Power vs. Beasts**. | `3 (1.2%)` | `13 (7.2%)` | **Best Beast-slayer swap:** `6/20 (30%)` on `Khalith` & `Chillhowl`, `3/20` on `Sylvestris`. |
| **`Chained Essence of Eranikus [item=10455]`** | On-Use `Cloud of Chained Essence [sp=12766/1300240]`: `140` Nature/2s AoE cloud for `20s` (`10m` CD, `100%` hit, `2×` vs. Trolls). | `3 (1.2%)` | `4 (2.2%)` | **World `#1` AoE cheese trinket on BOTH `Bandalar` (`101.0` DPS) AND `Umbrinoth` (`4/20`)!** |
| **`Old Gloomlurker Eye [item=278419]`** | `+15` Nature Res + **`+35` Spell Power vs. Elementals** + Stealth Detect on-use. | `4 (1.5%)` | `0 (0.0%)` | Elemental swap (`2/20` on `Ancient of Decay` & `Old Gloomlurker`). |
| **`Bolt's Charged Eyeball [item=280032]`** | Proc `60` Nature dmg (`3×` vs. Dinosaurs). | `2 (0.8%)` | `0 (0.0%)` | Niche `Bandalar` swap (`2/20`). |
| **`Inverted Stopwatch [item=278975]`** | Passive **`+15` Haste Rating** (`1.5%` Haste); On-Use backwards sprint. | `1 (0.4%)` | `1 (0.6%)` | Underrated raw Haste passive (`1.5%` Haste ≈ `14.3` SP); rare drop (`Del'lynar`). |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Verified Against `db.json` & `#1` Deep-Dives)

| Slot | BiS Raid Enchant (`[ench=ID]` / `[sp=ID]`) | Effect | Alternative / Live Meta Notes |
| :--- | :--- | :--- | :--- |
| **Head** | **`Arcanum of Rapidity [ench=2543 / sp=22841]`** *(Sim BiS)* | **`+1%` Haste** (`~9.52–10.0` SP) | `Arcanum of Focus [ench=2544 / sp=22843]` (`+8` SP — used by `3/3` `#1` logs for cost/availability). |
| **Legs** | **`Arcanum of Rapidity [ench=2543 / sp=22841]`** *(Sim BiS)* | **`+1%` Haste** (`~9.52–10.0` SP) | `Arcanum of Focus [ench=2544]` (`+8` SP) > `Mystic Rugged Armor Kit [ench=8492]` (`+6` SP). |
| **Neck** | **`Enchant Necklace - Spell Power [ench=8218 / sp=1249057]`** | **`+6` Spell Power** | `3/3` `#1` logs have this! Never leave Neck unenchanted. |
| **Shoulders** | `Nature Mantle of the Dawn [ench=2486]` *(or Resist Mantle)* | `+5` Nature Res (resist fights) | No Phase 1 SP shoulder enchant; `2/3` `#1` logs run `+5` NR. |
| **Back** | **`Enchant Cloak - Subtlety [ench=2621 / sp=25070]`** *(or `Greater Resistance [ench=1888]`)* | `-2%` Threat (or `+5` All Res) | All `3/3` `#1` logs use `+5` All Resistances `[ench=1888]`; `Subtlety` if threat-capped. |
| **Chest** | **`Mystic Rugged Armor Kit [ench=8492 / item=252487]`** | **`+6` SP, `+40` Armor** | Beats `+8` Int; `Mystic Thick Armor Kit [ench=8489]` (`+5` SP) is budget fallback. |
| **Wrist** | **`Enchant Bracer - Greater Spellpower [ench=7665 / sp=1220624]`** | **`+16` Spell Power** | Mandatory (`3/3` `#1` logs). |
| **Hands** | **`Enchant Gloves - Arcane Power [ench=7647 / sp=1213626]`** *(ST)* | **`+20` Arcane SP** (`~13.2` SP ST) | **`Enchant Gloves - Minor Haste [ench=931]`** (`+1%` Haste, `Bandalar #1`!) or **`Natural Power [ench=8213]`** (`+20` Nature SP) for `Hurricane`/AoE sets. |
| **Feet** | **`Mystic Rugged Armor Kit [ench=8492 / item=252487]`** *(Static)* | **`+6` SP, `+40` Armor** | **`Enchant Boots - Speed [ench=8737]`** (`Council #1`!) for heavy movement/positioning bosses. |
| **2H Staff** | **`Enchant 2H Weapon - Spellblasting [ench=7662 / sp=1219580]`** | **`+65` Spell Power** | `Mighty Spell Power [ench=8211]` (`+55` SP) budget option. |
| **1H Main Hand** | **`Enchant Weapon - Revelation [ench=8217 / sp=1248806]`** | `8%` base proc (diminishes w/ crit) on non-crit → `Revelation [sp=1323400]` (`+100%` crit on next non-periodic spell, also procs `Nature's Grace`!). | Used by `Bandalar #1` & `Wild King #1`. |
| **Off-Hand** | **`Enchant Off-Hand - Wisdom [ench=7661 / sp=1219579]`** | **`+6` Intellect, `+5` Spirit** | Or `Superior Intellect [ench=7659]` (`+9` Int — slightly higher pure SP EP). `2/2` 1H+OH `#1` logs enchanted their Off-Hand! |

### Weapon Imbue & Consumables Checklist (Verified by Exact `sp=` & `#1` Logs)

1. **Weapon Imbue:** **`Wizard Oil [item=20750 / sp=25121]`** (`+24` SP, `30 min`). Stacks with permanent weapon enchants (`Spellblasting` or `Revelation`). Zero excuse to miss it!
2. **Flask (1 Active, Stacks with ALL Elixirs):**
   - **`Flask of Supreme Power [item=13512]` → `Supreme Power [sp=17628]`** (`+150` SP, `2h`). **Mandatory on every boss** (`3/3` `#1` logs).
   - *Trap Check:* `Flask of Natural Accuracy [item=274273]` (`+2%` Hit in Hyjal/Barrow ≈ `23` SP max), `Natural Aggression` (`+2%` Crit ≈ `18` SP), `Natural Swiftness` (`+2%` Haste ≈ `19` SP), and `Flask of Distilled Wisdom [sp=17627]` (`+2000` Mana) are **massive DPS downgrades (`-125+` SP!)** vs. `Supreme Power [sp=17628]`.
3. **Elixirs (Stack Across Distinct Groups — Verified from `docs/consumables.md`):**
   - **Spell Power Group (`13/126`):** **`Greater Arcane Elixir [item=13454 / sp=17539]`** (`+35` SP, `1h`) — `3/3` `#1` logs.
   - **Nature Spell Power Group (`13/8`):** **`Elixir of Nature Power [item=250343 / sp=1250972]`** (`+40` Nature SP, `1h`) — **stacks with Greater Arcane Elixir!** Boosts `Wrath`, `Insect Swarm`, and `Hurricane`.
   - **Critical Strike Group (`290/0` — Pick ONE only):** **`Elixir of the Mongoose [item=13452 / sp=17538]`** (`+25` Agi, `+2%` **All** Crit) **OR** `Elixir of the Owl [item=250337 / sp=1250940]` (`+25` Int, `+2%` Crit). Because `Arcane Brilliance [sp=23028]` overwrites Owl's `+25` Int in Forever's `ElixirStat` pool, **all `3/3` `#1` logs drink `Mongoose [sp=17538]`**!
   - **Mana Regen Group (`85/0`):** **`Greater Mageblood Elixir [item=250341 / sp=1250948]`** (`+20` MP5, `1h`) — stacks with all of the above.
   - **Zanza / Blasted Lands Group:** **`Cerebral Cortex Compound [item=8423 / sp=10692]`** (`+25` Int, `1h` — stacks with `Arcane Brilliance` and elixirs!).
   - **Rum Group:** `Rumsey Rum Black Label [item=21151 / sp=25804]` (`+15` Stamina, stacks with food!).
4. **Stat Food (`Well Fed` Verification Trap!):**
   - **`Baked Salmon [item=13935]` / `Lobster Stew [item=13933]`** → casts `Nutritious Food [sp=1249516]` → grants **`Well Fed [sp=1249520]` (`+28` Spell Damage, `15 min`)** — verified on **`3/3` `#1` logs**!
   - **WCL Trap:** Every food also applies **`Well Fed XP Boost [sp=1243969]`**. Always verify `Well Fed [sp=1249520]` (`+28` SP) is present and NOT `Stamina` food or `XP Boost` alone!
5. **Combat Potions, Runes & Explosives:**
   - **Potion CD (`2m` / `1m` shared category 4):** **`Major Spellblasting Potion [item=250937 / sp=1251932]`** (`+47` SP for `30s`, `2m` CD — used `1–2×` per boss in `#1` logs!) vs. **`Major Mana Potion [item=13444]`** (`1,350–2,250` mana, `1m` CD — only on long endurance fights like `Sonya`/`Umbrinoth` if `Innervate` + Runes aren't enough).
   - **Rune CD (`1m` separate CD):** **`Dark Rune [item=20520]` / `Demonic Rune [item=12662]`** (`900–1,500` mana, `600–1,000` self-dmg).
   - **Explosives & Free-CD Damage:** **`Goblin Sapper Charge [item=10646 / sp=13241]`** (`450–750` Fire AoE — used on `Wild King #1`!), **`SAF-T Clever Dynamite [item=260814 / sp=1269282]`** (`340–460` Fire AoE, `30 yd`), and **`Oil of Immolation [item=8956 / sp=11350]`** (`Fire Shield [sp=11351]`, `50` Fire/3s within `5 yd` for `15s`, **separate `3s` category 79 CD — does NOT trigger potion CD!** Used `2×` on `Wild King #1`).

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (20-Man — All 13 Bosses, `2026-12-30` Top-20)

> **Zone Rule:** Hyjal Summit counts as a **Forest/Grassland** zone — **`Jewel of the Guard Captain [item=270225]` (H)** / **`Cleansed Vilebranch Icon [item=270276]` (A)** (`+24` SP + `0.5%` Crit) are active on **all 13 bosses** (`177/260 = 68.1%` Top-20 adoption).

| Boss (`WCL ID`) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents | Top Trinkets (`n/20`) | Fight-Specific Tips, Cheese & Swap Notes |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Bandalar, Summit Guardian** (`3337`) | **`1,461.0`** | `1,246.3` | `3:09` | `36/0/15` (`8/20`), `33/0/18` (`4/20`) | `Weakness` (`12`), `Eye` (`9`), `Forest Icon` (`9`), **`Chained Essence` (`2`, `#1`!)** | **Add-wave `Hurricane` feast!** `#1` dealt `65.5%` (`957` DPS) via `7×` `Hurricane` + `6.9%` (`101` DPS) via `Chained Essence of Eranikus [item=10455]` + `Barkskin` during add waves; `Starfire`/`Wrath` between waves. |
| **Ancient of Decay** (`3344`) | **`1,168.0`** | `1,059.2` | `1:11` | `36/0/15` (`10/20`), `35/0/16` (`5/20`) | **`Forest Icon` (`18/20`)**, `Eye` (`9`), `Weakness` (`9`), `Old Gloomlurker Eye` (`2`) | **Short `~71s` burn!** Zero mana issues — pop `Major Spellblasting Potion` + `Elune's Light` + `Weakness Analyzer` on pull; skip `Innervate` or gift to a healer on pull (`5/5 Dreamstate`). `Old Gloomlurker Eye` (`+35` SP vs Elementals) viable. |
| **Time-Lost Battalion** (`3339`) | **`856.1`** | `821.0` | `2:49` | `36/0/15` (`10/20`), `34/0/17` (`3`), `35/0/16` (`3`) | `Forest Icon` (`16`), `Weakness` (`14`), `Eye` (`6`), `Prism` (`3`) | **Multi-target / wave gauntlet.** Maintain `Moonfire` + `Insect Swarm` on `2–3` long-lived enemies (`Basaltus`, `Vaelorian`), swap `Hurricane` on stacked add clusters; watch aggro (`2/3–3/3 Subtlety` / `Shadowmeld`). |
| **Sylvestris and Stormwraith** (`3340`) | **`980.0`** | `925.5` | `2:43` | **`36/0/15` (`15/20`)**, `33/0/18` (`3/20`) | `Weakness` (`16`), `Forest Icon` (`13`), `Eye` (`7`), **`Wild God's Blessing` (`3`)** | **2-target cleave dream!** Keep `Moonfire` + `Insect Swarm` rolling on BOTH Sylvestris & Stormwraith (`~100%` uptime on both), funnel `Wrath → 2× Starfire` into primary kill target. `Wild God's Blessing` (`+53` SP vs Beasts) shines on Stormwraith. |
| **Priestess of the Eclipse** (`3341`) | **`906.9`** | `862.2` | `1:36` | `36/0/15` (`11/20`), `35/0/16` (`4/20`) | `Weakness` (`14`), `Forest Icon` (`14`), `Eye` (`9`), `Prism` (`3`) | **Fast `~96s` Elf boss (`Anara Chillwind`)!** `Prism of Duality [item=278304]` procs deal **`3×` damage vs. Elves**! Watch `Lunar Mark` dispels & `Lunar Cascade` positioning; use instant DoT refreshes during movement. |
| **The Restoration of Ala'ro** (`3342`) | **`868.7`** | `825.6` | `3:03` | `36/0/15` (`9/20`), `35/0/16` (`5/20`), `38/0/13` (`3/20`) | `Weakness` (`14`), `Forest Icon` (`12`), `Eye` (`9`), `Prism` (`4`) | **Multi-phase + Elf adds (`Huntress Sylandris`).** `3:03` duration allows **2× `Major Spellblasting Potion`** (`0:00` & `2:05`). Ranged avoids `Lunar Rage` melee one-shots; keep `Moonfire`/`IS` on active adds (`>8s` TTD). |
| **Tracker Stillwind** (`3343`) | **`942.5`** | `865.4` | `2:16` | `36/0/15` (`11/20`), `35/0/16` (`4/20`), `33/0/18` (`4/20`) | `Weakness` (`13`), `Forest Icon` (`13`), **`Prism` (`6/20`)**, `Eye` (`5`) | **Elf + Pet cleave!** **`Prism of Duality` surges to `6/20` (`30%`)** (`3×` proc dmg vs. Elf!). Multi-DoT boss + pet when both are active; shift/reposition cleanly around `Freezing Trap`. |
| **Old Gloomlurker** (`3338`) | **`1,145.4`** | `1,010.9` | `1:54` | **`36/0/15` (`13/20`)**, `35/0/16` (`4/20`) | `Forest Icon` (`15`), `Eye` (`10`), `Weakness` (`9`), `Old Gloomlurker Eye` (`2`) | **High-uptime `~1:54` Elemental/add fight.** Skyborne `Elemental Insight` (`+5%` vs Elementals) & `Old Gloomlurker Eye` (`+35` SP vs Elementals) excel; cleave adds with DoTs/`Hurricane` when stacked. |
| **Gharalis the Abyssal** (`3345`) | **`936.8`** | `840.6` | `2:35` | `36/0/15` (`11/20`), `35/0/16` (`4/20`), `#1 = 33/0/18` | **`Rune of the Dawn` (`19/20`!)**, `Forest Icon` (`12`), `Weakness` (`6`) | **UNDEAD BOSS — Mandatory `Rune of the Dawn [item=19812]` (`+46` SP)!** Also swap `Footwraps of the Fallen Watch [item=278254]` & `Soulrip Staff` (`3×` proc vs Undead!). Stay max `36 yd` range for fear/AoE positioning. |
| **Kathris the Haunted** (`3346`) | **`976.8`** | `880.7` | `2:03` | `36/0/15` (`11/20`), `33/0/18` (`4/20`), `35/0/16` (`4/20`) | **`Rune of the Dawn` (`19/20`!)**, `Forest Icon` (`14`), `Weakness` (`5`) | **UNDEAD BOSS — Mandatory `Rune of the Dawn [item=19812]` (`95%` adoption)!** Use instant DoTs when breaking `Soul Tether`; `2:03` kill = 1–2× `Major Spellblasting Potion`. |
| **Council of Thorns** (`3347`) | **`2,081.4`** | `1,782.2` | `4:44` | `36/0/15` (`12/20`), `35/0/16` (`6/20`), **`#1 = 33/0/18`** | `Weakness` (`12`), `Forest Icon` (`12`), `Eye` (`10`), `Draconic` (`2`) | **Balance Druid's Crown Jewel (`2,081` DPS!).** `#1` (`33/0/18` w/ `5/5 Nature's Focus` + `Speed` boots) channeled **`29×` `Hurricane`** (`88.7%` of total dmg!), used `3×` `Barkskin` for pushback immunity, `12×` `Abolish Poison` (spot-cleansing council poisons!), and `1×` `Rebirth`. Exploit `Astral Weakness [sp=1289131]` (`+25%` Arcane/Nature dmg taken) windows! |
| **Nythus the Dreambound** (`3348`) | **`1,049.9`** | `982.6` | `3:02` | **`36/0/15` (`14/20`)**, `38/0/13` (`2`), `35/0/16` (`2`) | `Forest Icon` (`13`), **`Draconic Infused Emblem` (`11/20`, `#1`!)**, `Weakness` (`10`) | **DRAGONKIN BOSS — Equip `Draconic Infused Emblem [item=22268]` (`+70` SP proc vs Dragonkin!)!** Move immediately out of `Crushing Brambles [sp=1271000]` (`1,203`/1.5s) while refreshing `Moonfire`/`Insect Swarm` mid-step; stand clear of frontal `Breath of Decay`. |
| **The Wild King** (`3349`) | **`950.1`** | `884.8` | `3:10` | `36/0/15` (`10/20`), **`#1 = 33/0/18`**, `35/0/16` (`3/20`) | `Forest Icon` (`16`), `Weakness` (`15`), **`Prism` (`4`, `#1`!)**, `Eye` (`4`) | **Sustained `~3:10` ST + adds (`Valdrus`).** `#1` maintained `96.1%` `Insect Swarm` + `93.6%` `Moonfire`, `32` `Starfire` / `20` `Wrath` (`11.5` / `7.2` CPM, `78.9%` `Eclipse` uptime!), `2×` `Major Spellblasting Potion`, `1×` `Innervate`, `1×` `Goblin Sapper Charge` + `2×` `Oil of Immolation`! **Spread for `Chain Lightning [sp=1269904]`** (`5.8k` one-shot if chained!). |

### The Barrow Deeps (10-Man — All 9 Bosses, `2026-12-30` Top-20)

> **Zone Rule:** The Barrow Deeps is **NOT** a Forest/Grassland zone! Unequip `Jewel of the Guard Captain` / `Cleansed Vilebranch Icon` (`+8` SP only here) for **`Weakness Analyzer [item=272438]` (`73.9%`)** + **`Eye of the Beast [item=13968]` (`57.2%`)** / `Prism of Duality` / `Briarwood Reed` / boss-type slayers (`Wild God's Blessing` on Beasts, `Draconic` / `Chained Essence` on Umbrinoth).

| Boss (`WCL ID`) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents | Top Trinkets (`n/20`) | Fight-Specific Tips, Cheese & Swap Notes |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Well of Sorrow** (`3483`) | **`1,394.2`** | `1,334.1` | `2:10` | **`36/0/15` (`14/20`)**, `#1 = 35/0/16` | `Eye` (`11`), `Weakness` (`11`), **`Briarwood Reed` (`7`)**, `Forest Icon` (`7`), `Draconic` (`3`) | **Heavy multi-target/add encounter (`1,334` med!).** Multi-DoT `Moonfire`/`Insect Swarm` across durable adds and drop `Hurricane` on stacked waves (`4+` targets); `Briarwood Reed` spikes to `35%` here. |
| **Khalith the Dreadspinner** (`3489`) | **`1,073.0`** | `979.8` | `2:07` | `36/0/15` (`11/20`), `35/0/16` (`3`), `33/0/18` (`3`) | `Weakness` (`11`), `Eye` (`9`), **`Wild God's Blessing` (`6/20`)**, `Briarwood` (`4`), `Prism` (`2`, `#1`!) | **BEAST + Add Swap (`Broodweaver Arrax` + `11.6k` `Coiled Gallows`)!** Equip **`Wild God's Blessing [item=291869]` (`+53` SP vs Beasts, `30%` Top-20)**. Hard-swap `Starfire`/`Moonfire` to instantly delete `Coiled Gallows`, kite `Fixate` cleanly (shapeshift breaks snares!). |
| **Amethrax** (`3484`) | **`960.5`** | `889.0` | `1:57` | `36/0/15` (`9/20`), `35/0/16` (`4`), `33/0/18` (`4`) | **`Weakness` (`18/20`)**, `Eye` (`14/20`), `Draconic` (`2`, `#1`!), `Prism` (`2`) | **Clean `~1:57` burn.** Single `Major Spellblasting Potion` + `Weakness Analyzer` + `Eye of the Beast` opener; zero early DoT clipping, push `>75%` `Eclipse` uptime. |
| **Elder Tangleclaw** (`3486`) | **`898.6`** | `860.1` | `1:48` | `36/0/15` (`12/20`), `33/0/18` (`3`), `35/0/16` (`2`) | `Weakness` (`14`), `Eye` (`8`), `Forest Icon` (`8`), `Briarwood` (`5`), `Prism` (`5`) | **Short `~1:48` fight.** Watch threat on pull (`2/3 Subtlety`), pre-cast `Wrath` × 2, and pop `Barkskin` if targeted by physical/AoE bursts; verify `Faerie Fire` uptime if no Feral/Guardian is in the 10-man! |
| **Chillhowl** (`3491`) | **`949.3`** | `886.1` | `1:26` | `36/0/15` (`12/20`), **`#1 = 33/0/18`**, `38/0/13` (`2`) | `Weakness` (`15`), `Eye` (`11`), **`Wild God's Blessing` (`6/20`)**, `Briarwood` (`3`), `Prism` (`3`) | **Fast `~86s` BEAST sprint!** Equip **`Wild God's Blessing [item=291869]` (`+53` SP vs Beasts, `30%` Top-20)** & **`Idol of the Wild Court [item=278460]`** (`+3s` `IS` extension on Wrath crits vs Beasts!). Clear `Deepscar Seer` before pull; full burn with `Spellblasting Pot`. |
| **Torment of the Sayaad** (`3485`) | **`938.6`** | `852.9` | `1:49` | `36/0/15` (`11/20`), **`33/0/18` (`6/20`)** | `Weakness` (`16`), `Eye` (`15`), `Draconic` (`3`), `Prism` (`2`) | **DEMON boss (`Darlissa`)!** Swap **`Darlissa's Embrace [item=278964]`** (or `4pc T1` `+35` SP vs Demons). `33/0/18` surges to `30%` for pushback resilience; use `Barkskin` (usable while incapacitated/charmed/feared!). |
| **Del'lynar Songwood** (`3487`) | **`743.9`** | `669.8` | `2:25` | `36/0/15` (`12/20`), `33/0/18` (`4`), `35/0/16` (`3`) | **`Weakness` (`17/20`)**, `Eye` (`14/20`), `Prism` (`4`), `Draconic` (`2`) | **Elf boss + movement/phase downtime!** **`Prism of Duality` (`3×` vs Elves)** is elite; keep `Moonfire`/`Insect Swarm` ticking across phase transitions and pre-cast `Wrath` as he re-engages to snap straight into `Eclipse`. |
| **Sonya Darkhallow** (`3490`) | **`658.8`** | `617.9` | `4:57` | `36/0/15` (`10/20`), `33/0/18` (`3`), `35/0/16` (`3`), `#1 = 38/0/13` | **`Weakness` (`17/20`)**, `Eye` (`14/20`), `Draconic` (`3`), `Briarwood` (`2`, `#1`!) | **Long `~5:00` endurance + Elf/Humanoid!** Plan **2× `Major Spellblasting Potion` (or 1× Mana Pot)** + **3–4× `Dark/Demonic Rune`** + **`Innervate` at ~`1:30`** so it resets if prolonged. Use `Moonkin Form`'s `+360%` armor + `Barkskin` to shrug off `Fan of Knives`; swap Humanoid gear (`Vest of Unshackled Beasts` / `Footpads of Final Judgment`). |
| **Umbrinoth** (`3488`) | **`985.2`** | `872.4` | **`8:16`** | **`36/0/15` (`13/20`)**, `35/0/16` (`4/20`), `#1 = 34/0/17` | `Weakness` (`14`), **`Draconic` (`8/20`)**, `Eye` (`7`), **`Chained Essence` (`4`, `#1`!)**, `Prism` (`3`) | **8-Minute Demon Endurance + `Nether Tear` Add Waves!** Mandatory Fire Resistance (`Draconic Infused Emblem` gives `+15` FR + per-enemy `Hurricane` proc rolls!). **`Chained Essence of Eranikus [item=10455]`** + **`Hurricane`** + **`Goblin Sapper Charge`** obliterate `Fel Imp` (`1:31`) & `Felhunter` (`4:42`, must die to stop `24k` `Fel Infusion` heals!) + `20%` triple-portal waves (`#1` DPS!). **`Innervate` twice** (`~1:30` & `~7:30` — gift to healer w/ `5/5 Dreamstate`!) + `Dark/Demonic Runes` on CD (`1m`) + `4pc T1` / `Darlissa's Embrace` vs Demon. |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Every Stage 2 Balance Druid analyst **MUST** audit these 11 concrete failure modes against `0.01s` combat log events:

1. **Un-Eclipsed `Starfire` Hardcasts (Rotation Killer #1):**
   - Check `Eclipse [sp=408255]` uptime (`#1` Wild King = **`78.9%`**) and the `Starfire : Wrath` cast ratio (`~1.6:1` to `2.0:1` on ST; `#1` Wild King = `32` Starfire / `20` Wrath). Casting `Starfire` with `0` stacks of `Eclipse [sp=408255]` adds `+0.50s` wasted cast time — usually caused by being below `17%` hit (missing `Wrath`) or blindly queueing a 3rd `Starfire`.
2. **Early DoT Clipping or Lazy DoT Drops (`Moonfire [sp=9835]` / `Insect Swarm [sp=24977]`):**
   - On single-target bosses, target **`>90%` uptime** on both `Insect Swarm` (`#1` Wild King = `96.1%`) and `Moonfire` (`93.6%`), with **zero** refreshes before expiry (`max_overlap=none`). Also flag casting `Moonfire`/`IS` on trash mobs that die in `<8s` instead of channeling `Hurricane`.
3. **Zero or Late `Hurricane [sp=17402]` on `4+`-Target Fights & Trash (`Bandalar`, `Council`, `Well of Sorrow`, `Umbrinoth`, Trash):**
   - `Hurricane` has **NO cooldown** on Forever! On `Council of Thorns` (`#1` = `29` casts, `88.7%` dmg) and `Bandalar` (`#1` = `7` casts, `65.5%` dmg), any Balance Druid single-targeting through `4+` stacked adds is leaving **`+500 to +1,000 DPS`** on the floor. Also flag **clipped/pushed-back `Hurricane` channels** missing `Barkskin [sp=22812]`!
4. **False-Positive Check — `Starfire Rank 6 [sp=9876]` vs. Actual Downranking Bugs:**
   - **NEVER flag `Starfire R6 [sp=9876]` in Phase 1** (`R7 [sp=25298]` is an AQ20 book). **DO flag** accidental sub-max casts of `Wrath` (`!= 9912`), `Moonfire` (`!= 9835` unless intentional R1 `[sp=8921]` movement filler under an active R10 DoT), `Insect Swarm` (`!= 24977`), or `Hurricane` (`!= 17402`).
5. **Missing `5/5 Heart of the Wild [sp=17003]` (Wowhead Guide Trap):**
   - Check decoded talents! Any raider running `5/5 Nature's Focus` with **`0/5 Heart of the Wild`** followed the Wowhead guide blindly and threw away **`+10%` total Intellect**. Recommend `36/0/15` (default) or `33/0/18` (`HotW` + `Nature's Focus` both!).
6. **Self-Casting `Innervate [sp=29166]` While Talented Into `Dreamstate [sp=408258]` (or `0` Casts on `3m+` Fights):**
   - Casting `Innervate` on yourself when you spent `5/5` points in `Dreamstate` wastes a full healer `Innervate` (`+400%` Spirit regen for `20s`) for zero extra personal mana! Verify target != self on every `Dreamstate`-specced Balance Druid, and flag `0` casts on `3m+` fights (`Council`, `Ala'ro`, `Wild King`, `Sonya`, `Umbrinoth`).
7. **Wrong Flask, Missing `Wizard Oil`, Missing `Elixir of Nature Power`, or `Well Fed XP Boost` Trap:**
   - Verify exact buff IDs: **`Supreme Power [sp=17628]`** (flag `Distilled Wisdom [sp=17627]` or Natural flasks `-125+` SP!), **`Greater Arcane Elixir [sp=17539]`**, **`Elixir of Nature Power [sp=1250972]`** (stacks with GAE!), **`Elixir of the Mongoose [sp=17538]`** (or `Owl [sp=1250940]`, NOT both!), **`Well Fed [sp=1249520]`** (`+28` SP — NOT `Well Fed XP Boost [sp=1243969]` alone!), and **`Wizard Oil`** on weapon.
8. **Zero Boss-Type Trinket Swaps (`Rune of the Dawn`, Forest Icons, `Draconic Infused Emblem`, `Wild God's Blessing`):**
   - **Hyjal Undead (`Gharalis`, `Kathris`):** Missing `Rune of the Dawn [item=19812]` (`+46` SP, `95%` Top-20 adoption!).
   - **Hyjal General:** Missing `Jewel of the Guard Captain [item=270225]` / `Cleansed Vilebranch Icon [item=270276]` (`+24` SP + `0.5%` crit, `68.1%` Top-20).
   - **Barrow Deeps:** Leaving Forest Icons equipped inside Barrow Deeps (drops to `+8` SP!) or skipping `Wild God's Blessing [item=291869]` (`+53` SP vs Beasts) on `Khalith`/`Chillhowl` and `Draconic Infused Emblem` on `Nythus`/`Umbrinoth`.
9. **Unused On-Use Trinkets, Potions & Runes:**
   - Audit casts of **`Analyzing Weaknesses [sp=1291101]`** (`Weakness Analyzer`), **`Eye of the Beast [sp=1287840]`**, **`Major Spellblasting Potion [sp=1251932]`** (`1×` on `<2m` bosses, `2×` on `2:30+` bosses!), and **`Dark/Demonic Rune`** (`1m` CD — never drink a Mana Potion when a Rune + `Innervate` covers mana!).
10. **Dropped `Moonkin Form [sp=24858]` (Losing Raid-Wide `3%` Crit + `10%` Damage + `2×` Omen):**
    - Check `Moonkin Form [sp=24858]` / `Moonkin Aura [sp=24907]` uptime (`>98%` on standard fights; `#1` Council dropped briefly only for `12×` `Abolish Poison` + `Rebirth` and still held `93.7%` uptime!). Staying in caster form after decursing/off-healing costs `-10%` damage, half your `Clearcasting` procs, and `-3%` crit for the entire raid.
11. **Missing `Faerie Fire [sp=9907]` Ownership & Unenchanted Gear Slots:**
    - If no Feral/Guardian/Resto Druid is maintaining `Faerie Fire` (`-505` armor), Balance MUST apply it on pull (`36 yd` range, 1 GCD every `40s`). Also audit **`Enchant Necklace - Spell Power [ench=8218]`**, **`Enchant Off-Hand - Wisdom [ench=7661]`** (if 1H+OH), and **`Arcanum of Rapidity [ench=2543]`** / `Focus [ench=2544]` on Head & Legs.
