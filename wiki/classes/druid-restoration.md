# Restoration Druid — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` (Phase 1, Alliance `<Muppets>`) | **Last Updated:** `2026-12-31` | **Sim Engine:** `wowsims/forever` (`commit 3fd7059` — gear-planner stub, no healing sim/APL yet) | **Live Meta Snapshot:** `2026-12-31` (Top-20 + Top-200 Outliers `n=4,390` & 6 Batch O4 Deep-Dives across Hyjal Summit 20m & The Barrow Deeps 10m)
> **Cross-Links:** [Global Forever Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit](../bosses/hyjal-summit.md) · [The Barrow Deeps](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md) · [Druid Balance APL](../apls/druid/balance/defaults.siml) *(no Resto APL in sim)*
> **Sibling Druid Specs:** [Balance Druid](./druid-balance.md) · [Feral Druid](./druid-feral.md) · [Guardian Druid](./druid-guardian.md)
> **Healer Peers:** [Holy Priest](./priest-holy.md) · [Discipline Priest](./priest-discipline.md) · [Holy Paladin](./paladin-holy.md) · [Restoration Shaman](./shaman-restoration.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Restoration Druid is the **undisputed #1 throughput healer in Phase 1 of Classic+ Forever (`1.60.1`)**, ranking **#1 in Top-20 median HPS on 21 of 22 raid bosses** — averaging **`1,175.5` Top-20 median / `1,355.4` `#1` HPS in Hyjal Summit (20m)** (vs. Holy Priest `1,062.8`, Resto Shaman `884.8`, Holy Paladin `820.2`, Disc Priest `785.4`) and **`1,172.0` Top-20 median / `1,322.2` `#1` HPS in The Barrow Deeps (10m)** (vs. Holy Priest `1,087.7`, Holy Paladin `919.4`, Resto Shaman `881.6`, Disc Priest `816.4`).

What defines Forever Restoration Druid is a **hybrid Spirit-compounding + HoT-crit + Regrowth-blanketing engine**:
- **All HoTs Can Critically Strike (150%):** `Rejuvenation`, `Regrowth` ticks, `Wild Growth` ticks, and `Tranquility` ticks all crit. Because `Improved Regrowth [sp=17074]` grants `+50%` crit chance to `Regrowth` (affecting both the direct heal AND the 27-second HoT — `#1` logs verify **`66%–72%` crit rate on Regrowth HoT ticks!**), `Regrowth R9 [sp=9858]` becomes the single highest-throughput spell in the kit (`57%–68%` of total effective HPS in live `#1` parses!).
- **What Is MISSING vs. TBC/WotLK:** Forever Phase 1 deliberately omits **Tree of Life form**, **Lifebloom**, **Nourish**, and **Efflorescence**. (Note: `wowsims/forever` still contains an un-migrated TBC comment/test string referencing `Tree of Life 0/0/61` inside `restoration_test.go` — ignore that; it does not exist in-game.)

### Core Forever Abilities, Reworked Talents & Verified Go/DBC Mechanics

| Mechanic / Spell | Spell ID(s) | Exact Forever Mechanics (Verified from `wowsims/forever` DBC/Go & Live Logs) | Critical Difference vs. 2004 Vanilla / TBC |
| :--- | :--- | :--- | :--- |
| **Bloom** *(Talent / Heal)* | Talent `[sp=1328621]`<br>Heal `[sp=1328622]` | When your `Rejuvenation` or `Regrowth` **expires due to duration**, instantly heals the target for **`100%` of your current Spirit** (`50%` of Spirit if dispelled). **Can crit (`150%`).** Overwriting/refreshing early **suppresses** Bloom! | Brand-new Forever T3 Resto capstone-level talent (replaced `Gift of the Earthmother`). Converts Spirit directly into throughput (`6.4%–10.0%` of `#1` HPS!). |
| **Swiftmend** | `[sp=18562]` | Instant, `20%` base mana, `15.0s` base CD (`12.0s` w/ T1 5pc `[sp=1301250]`, **`9.0s`** w/ T1 5pc + `Idol of Swiftness [item=279250]`). Heals for the **full total duration** of the strongest active `Rejuvenation` or `Regrowth` HoT on the target (works on **other Druids' HoTs** too) and **DOES NOT consume the HoT**! Scales with `Genesis [sp=1223081]` (`+10%`). | Moved from T7 capstone to T4. Non-consuming + full-duration scaling creates massive synergy with `Nature's Splendor [sp=1223083]` (`+3s` Rejuv / `+6s` Regrowth). |
| **Wild Growth** | R1 `[sp=408120]` (`550` mana)<br>R2 `[sp=1238214]` (`755` mana)<br>R3 `[sp=1238215]` (`1050` mana) | **Party-locked** AoE HoT (`43.5 yd` radius around target), **`3.0s` base cast (`2.5s` w/ `Naturalist 5/5`)**, `6.0s` category CD (effective `~8.0–8.5s` cycle including cast time). Ticks `7` times over `7s` (front-loaded decay curve), `0.066` `+Heal` coef/tick (`0.462` total/target × 5 = `2.31` across a full party), scales w/ `Gift of Nature` + `Genesis`. **Each target hit rolls `Omen of Clarity` independently (5 rolls/cast)!** | Completely reworked from WotLK instant smart-heal into a Prayer-of-Healing-style party-locked casted HoT. Huge mana cost (`1050`) makes it prime `Clearcasting` fodder. |
| **Regrowth** *(Max P1: R9)* | R9 `[sp=9858]` (`525` mana)<br>R7 `[sp=9856]` (`370` mana)<br>R6 `[sp=9750]` (`305` mana) | `2.0s` cast. R9 base: `965–1,077` direct (`0.286` coef) + `142`/tick × 7 ticks (`0.071` coef/tick) over `21s` → **`27s` (9 ticks!)** with `Nature's Splendor [sp=1223083]`. **Both direct + HoT ticks get `+50%` crit from `Improved Regrowth 5/5` (`[sp=17074]`).** | Dramatically cheaper than Vanilla (`525` vs `880` mana) and HoT crits. Becomes `#1` HPS engine in Forever. |
| **Rejuvenation** *(Max P1: R10)* | R10 `[sp=9841]` (`335` mana)<br>R8 `[sp=9839]` (`235` mana)<br>R7 `[sp=8910]` (`195` mana)<br>R1 `[sp=774]` (`25` mana) | Instant, `12s` (`4` ticks) → **`15s` (`5` ticks)** with `Nature's Splendor`. `0.20` `+Heal` coef per tick (`1.00` total over 5 ticks!). Multiplied overall by `Gift of Nature` (`+10%`), `Genesis` (`+10%`), and `Improved Rejuvenation` (`+15%`). **Note:** R11 `[sp=25299]` is an AQ20 book rank (`book_ranks.go`) **unavailable in Phase 1**. | Overall multiplicative scaling (not base-only like Vanilla) + crittable ticks + Bloom expiry trigger. |
| **Omen of Clarity** *(Baseline!)* | Passive `[sp=16864]`<br>Buff `[sp=16870]` | **Baseline class passive** (`10.0s` ICD, **`2.0 PPM`** measured per `spell_overrides.go`, `15s` buff reducing next spell cost by `100%`). Proc chance per cast = `2.0 × base_cast_time_after_talents / 60` (`1.5s` for instants; haste/NG do **not** alter roll weight). Proc arrives 1 spell-batch after cast completes (never refunds its own cast). | No longer requires Balance talent points or 10-min self-buff maintenance. Triggers on healing casts AND offensive casts (`Wrath`, `Wild Growth` 5× rolls). |
| **Reflection & Spirit Regen** | `[sp=17106]` (3/3) | **`50%` of Spirit mana regen continues while casting** (up from 15% in Vanilla!). Forever Spirit regen (`sim/core/mana.go`): `Spirit / 4` MP/s for first 50 Spirit, then **`6.25 + Spirit / 8` MP/s** above 50, credited on **`100ms` ticks** (not 2s ticks!). With `Reflection 3/3`, **`1 Spirit = 0.3125 MP5` in-combat while casting** (before `Innervate` / `Insight` / `Blue Dragon`!). | Over **3.3×** stronger in-combat regen than Vanilla; smooth `100ms` mana ticks eliminate Vanilla 2s FSR tick-gambling. |
| **Living Spirit** | `[sp=1309631]` (3/3) | **`+15%` total Spirit** (T5 Resto). Compounds multiplicatively with `Blessing of Kings` (`×1.10`), `Dark Inspiration` (`×1.15`), `Mystic Mushroom` (`×1.05`), and `Enchant Weapon - Insight` (`×2.00` during proc!). | New TBC import into Classic+ Forever; backbone of Spirit-compounding + `Bloom` scaling. |
| **Nature's Splendor** | `[sp=1223083]` (1/1) | Increases duration of **`Rejuvenation` (+3s → 15s / 5 ticks)**, **`Regrowth` (+6s → 27s / 9 ticks)**, `Moonfire` (+3s), and `Insect Swarm` (+2s). | Mandatory T3 Balance pickup (`11` pts). Directly increases `Swiftmend` heal size by `+25%` (Rejuv) / `+28.6%` (Regrowth). |
| **Genesis** & **Nature's Majesty** | `[sp=1223081]` (5/5)<br>`[sp=1223082]` (2/2) | `Genesis`: **`+10%` periodic healing/damage AND `+10%` `Swiftmend`**. `Nature's Majesty`: **`+4%` spell & melee crit** in all forms. | Mandatory T1/T2 Balance path en route to `Nature's Splendor`. |
| **Nature's Grace** | Talent `[sp=16880]`<br>Buff `[sp=16886]` | Non-periodic spell/heal crits grant **`+10%` cast speed AND `-10%` GCD for `3.0s`** (`talents_balance.go`). **Both stack on GCD → `1.227s` GCD** (`1.5 / 1.1 × 0.9`)! Arrives 1 spell-batch after crit lands; not consumed by casts. | Reworked from Vanilla's `-0.5s` next cast. Powers the `21/0/30` NG/RG Regrowth/Rejuv weaving spec (`49.7%` uptime on `#1` Council!). |
| **Heart of the Wild** | `[sp=17003]` (5/5) | Moved to **T1 Resto** (`+10%` Intellect, `+20%` Bear Stam, `+10%` Cat Str — note Forever is `10%` Int at 5/5, not 20%!). | Accessible in T1 Resto with zero Feral investment. |
| **Gift of Nature** & **Improved Rejuv** | `[sp=17104]` (5/5)<br>`[sp=17111]` (3/3) | `Gift of Nature` moved to T3 Resto (`+10%` all healing, no Insect Swarm prereq). `Improved Rejuv` (`+15%` Rejuv) now gates `Improved Regrowth`. Both are **overall multipliers** (scaling `+Healing` too!). | Massively stronger than Vanilla's base-only talent multipliers. |
| **Innervate** | `[sp=29166]` | Instant, `5%` base mana, `6 min` CD, `20s` duration: **`+400%` Spirit + MP5 regen** (multiplies Spirit regen & flat MP5 per `mana.go`, though periodic energizes stay flat) and **`100%` regen continues while casting**. **Note:** `Read Leyline` cannot be used during `Innervate`. | Can be cast on self or high-Spirit priests/druids. Snapshot/weapon-swap Spirit staves or line up with `Insight` + `Serenity Field`! |
| **Tranquility** & **Imp. Tranquility** | `[sp=9863]`<br>`[sp=17123]` (2/2) | `10s` channel (ticks every `2s` = 5 ticks), `925` mana, `5 min` base CD (`2 min` CD + `-100%` threat w/ 2/2 talent), **party-locked** (`20 yd` radius), `0.067` `+Heal` coef/tick (`285` base). | **Dead button in raids** (`0` casts across all `#1` deep dives!). Too weak, party-locked, 20 yd radius, and channel-locks you out of Regrowth/Swiftmend/WG. |
| **Revive**, **Barkskin**, **Faerie Fire**, **Thorns** | Revive `[sp=1237951]`<br>Barkskin `[sp=22812]`<br>FF `[sp=9907]`<br>Thorns `[sp=9910]` | `Revive` = baseline OOC rez (no more 30-min Rebirth dungeon lock). `Barkskin` = `-20%` phys dmg + **no cast pushback**, usable while stunned/feared/incapacitated (`1 min` CD). `Faerie Fire R4` = `-505` armor (`40s`, `115` mana). `Thorns R6` now **scales with Spell Power**. | `Faerie Fire` can be maintained by any Druid (Feral/Guardian/Balance), freeing Resto GCDs unless you are the sole Druid. |

### Downranking Penalty Formula (Verified from `sim/core/aura_helpers.go`)

Classic+ Forever enforces a strict **linear spell-level `+Healing` coefficient penalty** (`HealCoefficientShare`):
- A healing spell rank retains **`100%` of its `+Healing` coefficient** only if its `MaxLevel >= casterLevel - 12` (i.e., **`MaxLevel >= 48`** at level 60).
- Below `MaxLevel 48`, it loses `5%` of its coefficient per level down to a **`10%` floor** at `MaxLevel <= 28`: `share = max(0.10, min(1.0, (MaxLevel + 32 - 60) / 20))`.
- **Crucial Consequence:**
  - `Regrowth R6 [sp=9750]` (`MaxLevel 47`) keeps **`95%`** of its `+Healing` coefficient for only `305` mana — the mathematical HPM sweet spot!
  - `Regrowth R7 [sp=9856]` (`MaxLevel 53`) keeps **`100%`** (`370` mana).
  - `Rejuvenation R7 [sp=8910]` (`MaxLevel 45`) keeps **`85%`** (`195` mana); `Rejuvenation R8 [sp=9839]` (`MaxLevel 51`) keeps **`100%`** (`235` mana).
  - `Rejuvenation R1 [sp=774]` (`MaxLevel 9`) drops to the **`10%` coefficient floor** — NEVER cast R1 for HoT healing! Its ONLY valid use is `25`-mana downtime **`Bloom [sp=1328622]`** (`100%` Spirit, unpenalized by rank!) and `Omen of Clarity` fishing!
  - `Healing Touch R7 [sp=8903]` (`MaxLevel 43`) keeps **`75%`** (`425` mana); `R8 [sp=9758]` (`MaxLevel 49`) keeps **`100%`** (`520` mana).

> [!IMPORTANT]
> **Critical Mechanics Trap — Regrowth Downrank HoT Collisions:**
> With `Nature's Splendor [sp=1223083]`, `Regrowth` HoTs last **`27.0s` (9 ticks)**. Casting a lower-rank `Regrowth` (`R6 [9750]` / `R7 [9856]`) onto a target who already has active **`Regrowth R9 [9858]`** triggers *"A more powerful spell is already active"* — the direct heal lands, but the HoT is **blocked**! Conversely, casting `R9` onto a target with active `R6`/`R7` **overwrites the lower HoT early and cancels its `Bloom [1328622]` expiry proc!** Only cast downranked `Regrowth` (`R6`) on targets **without** an active higher-rank Regrowth.

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### Source Discrepancy Alert: Guide vs. Sim vs. Live Top-20 (`2026-12-30`)

> [!WARNING]
> **Major 3-Way Divergence:**
> 1. **Wowhead Guide:** Recommends **`13/0/38` Deep Resto** (5/5 `Starlight Wrath`, 0/5 `Tranquil Spirit`) as primary raid spec and **`21/0/30` NG/RG** as the alternative when Wild Growth is overhealed. Never mentions `18/0/33`.
> 2. **Wowsims Forever (`3fd7059`):** **No Restoration build, preset, or APL exists** (`enableHealing: false`, gear-planner only; `restoration_test.go` has a skipped TBC `0/0/61` placeholder).
> 3. **Live Top-20 WCL Reality (`440` parses across Hyjal + Barrow Deeps):**
>    - **`11/0/40`** is actually the **#1 most played build overall** (`98/260 = 37.7%` in Hyjal; **`90/180 = 50.0%`** in Barrow Deeps!), beating Wowhead's `13/0/38` (`92/260 = 35.4%` Hyjal; `47/180 = 26.1%` Barrow).
>    - **`18/0/33`** is a massive **#3 meta pillar** (`51/260 = 19.6%` Hyjal; `32/180 = 17.8%` Barrow — even #1 most-used on Sonya Darkhallow!) that drops `Nature's Focus 5/5` to grab `Insect Swarm` / Balance utility while keeping `Wild Growth`!
>    - **`21/0/30` (NG/RG)** is rare in aggregate (**`6/260 = 2.3%`** Hyjal; **`0/180 = 0.0%`** Barrow), **yet it holds the World `#1` parse on Council of Thorns** (`Lightwater Xx`, `1,323.9 HPS`, `49.7%` `Nature's Grace` uptime)!

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype | Hyjal Summit (20m, `n=260`) | The Barrow Deeps (10m, `n=180`) | World `#1` Bosses Won | Key Strengths & Trade-Offs |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`11/0/40`** | **Deep Resto — Pure Throughput/Mana** | **98 (37.7%)** | **90 (50.0%)** | **10 / 22** *(4 Hyjal, 6 Barrow)* | Minimal 11-pt Balance (`Genesis 5`, `Majesty 2`, `Splendor 1` + 3 filler) frees 2 pts in Resto (`Tranquil Spirit 2/5` or `Subtlety 2/3` or `Imp. Tranq 2/2`). Best all-rounder & Barrow Deeps king. |
| **`13/0/38`** | **Deep Resto — Wrath-Weave (Wowhead Std)** | **92 (35.4%)** | **47 (26.1%)** | **9 / 22** *(6 Hyjal, 3 Barrow)* | Exact Wowhead Deep Resto: `Starlight Wrath 5/5` + `Genesis 5/5` + `Majesty 2/2` + `Splendor 1/1` = 13 Bal; skips `Tranquil Spirit`/`Subtlety` in 38 Resto. Faster `Wrath` filler for OOC/JoW + DPS. |
| **`18/0/33`** | **Deep Resto — Zero Pushback / Balance Utility** | **51 (19.6%)** | **32 (17.8%)** | **0 / 22** *(dominant on Sonya: 7/20)* | Drops `Nature's Focus 5/5` (relying on Paladin `Concentration Aura` / `Barkskin`) to invest 5 extra Balance pts (`Insect Swarm 1/1` `-2%` boss hit + `Moonglow` / `Nature's Reach` / `Moon & Stars`) while keeping **Wild Growth**. |
| **`16/0/35`** | **Hybrid Utility Deep Resto** | **7 (2.7%)** | **5 (2.8%)** | **0 / 22** | Trims 3 pts from `Nature's Focus` (2/5) or `Heart of the Wild` to grab `Insect Swarm` (16 Bal) + `Wild Growth`. |
| **`21/0/30`** | **NG/RG (Nature's Grace + Imp. Regrowth)** | **6 (2.3%)** | **0 (0.0%)** | **1 / 22** *(#1 Council of Thorns!)* | Skips `Wild Growth`, `Nature's Swiftness`, and `Naturalist` to grab **`Nature's Grace [sp=16880]`** (`+10%` haste & `-10%` GCD = `1.227s` GCD on every crit!). Unmatched sustained single/multi-target Regrowth+Rejuv output. |
| **`15/0/36`** / **`19/0/32`** / Other | **Niche Flex Splits** | **6 (2.3%)** *(incl. 2 `?`)* | **6 (3.3%)** | **2 / 22** *(Ala'ro `19/0/32`, Del'lynar `15/0/36`)* | Custom trims between `Nature's Focus`, `Heart of the Wild`, `Subtlety`, and `Moonglow`/`Insect Swarm` (still taking `Wild Growth`). |

### Decoded Core Talent Allocations

#### 1. `11/0/40` Deep Resto (Verified from `#1` Wild King `Voq Voq`) — **Default Raid Meta**
- **Balance (11 pts):** `Genesis 5/5 [1223081]`, `Nature's Majesty 2/2 [1223082]`, `Nature's Splendor 1/1 [1223083]`, plus **3 T2 bridge points** (`Nature's Reach 2/2 [16819]` + `Moonglow 1/3 [16845]` — or `Starlight Wrath 3/5 [16814]` to reach T3).
- **Restoration (40 pts):** `Nature's Focus 5/5 [17063]`, `Heart of the Wild 5/5 [17003]`, `Naturalist 5/5 [17069]`, `Reflection 3/3 [17106]`, `Gift of Nature 5/5 [17104]`, `Bloom 1/1 [1328621]`, **`Tranquil Spirit 2/5 [24968]`** *(flex: `Subtlety 2/3 [17118]` on heavy-add threat fights)*, `Improved Rejuvenation 3/3 [17111]`, `Swiftmend 1/1 [18562]`, `Nature's Swiftness 1/1 [17116]`, `Living Spirit 3/3 [1309631]`, `Improved Regrowth 5/5 [17074]`, `Wild Growth 1/1 [408120]`.

#### 2. `13/0/38` Deep Resto (Wowhead Standard) — **Hyjal Speed-Clear / Wrath-Weaving**
- **Balance (13 pts):** `Starlight Wrath 5/5 [16814]`, `Genesis 5/5 [1223081]`, `Nature's Majesty 2/2 [1223082]`, `Nature's Splendor 1/1 [1223083]`.
- **Restoration (38 pts):** Identical to `11/0/40` minus the 2 flex points in `Tranquil Spirit`/`Subtlety`.
- **Why run `13/0/38` over `11/0/40`?** `Tranquil Spirit 2/5` only cuts `Healing Touch`/`Tranquility` mana by `4%` — barely relevant when HT is cast `1–8` times per boss — whereas `Starlight Wrath 5/5` drops `Wrath` to a `1.5s` cast for faster OOC/JoW mana weaving and trash DPS.

#### 3. `18/0/33` Deep Resto — **Raid Utility / Insect Swarm Variant**
- **Balance (18 pts):** Adds `Insect Swarm 1/1 [5570]` (`-2%` boss hit — massive tank mitigation if no Balance Druid is in raid!) + `Nature's Reach 2/2` (`36 yd` FF/IS/Wrath) + `Moonglow 3/3` (`-25%` damage/Thorns mana) or `Moon & Stars 2/2`.
- **Restoration (33 pts):** Drops `Nature's Focus 5/5` (relying on Paladin `Concentration Aura` + `Barkskin`) while retaining EVERY core healing talent (`HotW 5/5`, `Naturalist 5/5`, `Reflection 3/3`, `Gift of Nature 5/5`, `Bloom 1/1`, `Imp. Rejuv 3/3`, `Swiftmend 1/1`, `NS 1/1`, `Living Spirit 3/3`, `Imp. Regrowth 5/5`, `Wild Growth 1/1`).

#### 4. `21/0/30` NG/RG (Verified from `#1` Council `Lightwater Xx`) — **Regrowth-Machine / Non-WG Boss Specialist**
- **Balance (21 pts):** `Starlight Wrath 5/5 [16814]`, `Genesis 5/5 [1223081]`, `Moonglow 3/3 [16845]`, `Moon & Stars 2/2 [16821]`, `Nature's Majesty 2/2 [1223082]`, `Nature's Reach 2/2 [16819]`, `Nature's Splendor 1/1 [1223083]`, **`Nature's Grace 1/1 [16880]`**. *(Flex: swap `Moonglow`/`Moon & Stars` for `Insect Swarm 1/1` or `Imp. Entangling Roots 3/3`.)*
- **Restoration (30 pts):** `Nature's Focus 5/5`, `Heart of the Wild 4/5`, `Reflection 3/3`, `Gift of Nature 5/5`, `Bloom 1/1`, `Improved Rejuvenation 3/3`, `Swiftmend 1/1`, `Living Spirit 3/3`, `Improved Regrowth 5/5`. *(Skips `Naturalist`, `Nature's Swiftness`, and `Wild Growth` — `Naturalist` only reduces `HT`/`WG`, NOT `Regrowth`!)*
- **When to swap to `21/0/30`:** Fights with relentless multi-target/tank rot where parties are split or Holy Priests snipe party AoE (e.g., **Council of Thorns**, **Bandalar**, **Nythus**). Warning: You give up `Nature's Swiftness` emergency saves and `Wild Growth`, which is why **`0/180`** Barrow Deeps Top-20 druids drop WG in tight 10-man comps.

---

## 3. Rotation, Cooldowns & Translated Sim APL

> **Wowsims Forever APL Status:** `wiki/apls/druid/` contains APLs for [Balance](../apls/druid/balance/defaults.siml), Feral Cat, and Feral Bear only. In `commit 3fd7059`, `ui/specs/druid/restoration/spec.ts` sets `enableHealing: false` and returns an empty `APLRotation`. The priority list below is **triangulated directly from Forever DBC mechanics, Wowhead's Patch 1.60.1 rotation guide, and cast-by-cast forensic breakdowns of all three live `#1` deep dives** (`Bandalar 1,563.7 HPS`, `Council 1,323.9 HPS`, `The Wild King 1,192.2 HPS`).

### Live `#1` Healing & Cast Breakdown Proof (Why `Regrowth R9` Is King)

| Spell | `#1` Bandalar (`Littlecat Ofc`, `144.9s`, `1,563.7 HPS`) | `#1` Council (`Lightwater Xx`, `21/0/30`, `266.3s`, `1,323.9 HPS`) | `#1` Wild King (`Voq Voq`, `11/0/40`, `231.0s`, `1,192.2 HPS`) | Key Forensic Takeaway |
| :--- | :---: | :---: | :---: | :--- |
| **`Regrowth R9 [9858]`** | **`57.23%`** (`35` casts, `14.5` CPM, `11.0%` OH) | **`67.86%`** (`78` casts, `17.6` CPM, `24.8%` OH) | **`58.79%`** (`52` casts, `13.5` CPM, `26.1%` OH) | **Uncontested #1 HPS spell in ALL specs!** `66%–68%` HoT crit rate; `7.5–8.3` ticks/cast. |
| **`Rejuvenation R10 [9841]`** | **`18.90%`** (`22` casts, `9.1` CPM, `20.0%` OH) | **`14.81%`** (`37` casts, `8.3` CPM, `35.7%` OH) | **`11.08%`** (`23` casts, `6.0` CPM, `29.5%` OH) | Core instant blanket + `Swiftmend` / `Bloom` feeder. |
| **`Bloom [1328622]`** | **`9.67%`** (`62` procs, `151.1 HPS`, `40.0%` OH) | **`10.04%`** (`101` procs, `132.9 HPS`, `56.2%` OH) | **`6.43%`** (`68` procs, `76.7 HPS`, `62.5%` OH) | Passive Spirit-scaled powerhouse (`~10%` of total HPS!). |
| **`Wild Growth R3 [1238215]` + `R1 [408120]`** | `4.03%` (`2` R3 casts) | `0%` *(21/0/30)* | **`14.13%`** (`8` R3 + `3` R1 casts, `168.4 HPS`) | High-value burst party AoE when `3+` in one group are hurt; prime `Clearcasting` sink. |
| **`Swiftmend [18562]`** | `2.32%` (`2` casts, `2.6k` avg) | **`6.32%`** (`12` casts, `2.7` CPM, `5.4%` OH!) | **`4.65%`** (`7` casts, `1.8` CPM, `0%` OH!) | Non-consuming instant tank/spike lifesaver; near-0% overheal! |
| **Downranked `Regrowth R6 [9750]`** | `6.13%` (`6` casts, **`9.0/9.0` ticks/cast!**) | `0%` | `1.05%` (`2` casts, **`9.0/9.0` ticks/cast!**) | Used strictly on non-R9 targets — **ZERO HoT collisions!** |
| **`Rejuvenation R1 [774]`** | `0.40%` (`6` casts, `25` mana) | `0.25%` (`4` casts) | `0%` (`3` R8 `[9839]`) | Pure downtime `Bloom` (`100%` Spirit) + `Omen of Clarity` fishing. |
| **`Healing Touch R10 [9889]` / `R7 [8903]`** | `1.33%` (`1` NS+R10) | `0.72%` (`1` R10) | `2.92%` (`1` NS+R10 + `7` R7) | Emergency `NS + HT R10` only (or rare R7 tank filler when HoTs already active). |
| **Total CPM / Overheal %** | **`33.1` CPM** / **`17.79%` OH** | **`33.3` CPM** / **`30.46%` OH** | **`28.6` CPM** / **`31.49%` OH** | Relentless `~29–33` CPM active casting; never sit idle waiting for damage. |

### Translated Priority Order (Human-Readable APL)

#### A. Pre-Pull (`-5.0s` to `0.0s`)
1. Confirm full raid buffs (`Gift of the Wild [sp=21850]`, `Thorns [sp=9910]` on tanks — scales with SP!), `Lesser Mana Oil [item=20747 / sp=25120]` (or `Wizard Oil [item=20750 / sp=25121]` on <90s zero-mana sprints), Flask + Elixirs + Spirit/Heal Food + `Kreeg's Stout Beatdown [item=18284 / sp=22790]`.
2. **`-3.5s`:** Pre-blanket Main Tank (and Off-Tank) with **`Rejuvenation R10 [sp=9841]`** so `Swiftmend [sp=18562]` is live on Pull `0.0s` and `Bloom [sp=1328622]` pops at `+11.5s`.
3. **`-2.0s`:** Pre-cast **`Regrowth R9 [sp=9858]`** on Main Tank timed to land right after pull damage (or `0.0s` on first raid AoE wave).
4. **If sole Druid in raid (and no Warlock covering `Curse of Recklessness [sp=11717]`):** Apply **`Faerie Fire R4 [sp=9907]`** on GCD #1 (`-505` armor for 40s; refresh before drop). Note: `Faerie Fire [sp=9907]` and `Curse of Recklessness [sp=11717]` do **NOT** stack (`-505` Armor each) — let a Feral/Guardian/Balance Druid or assigned Warlock hold the slot if present.

#### B. Emergency / Triage Priority (Always Overrides Normal Rotation)
1. **Imminent Death (`<35%` HP + HoT already active + `Swiftmend` ready):** **`Swiftmend [sp=18562]`** (instant, non-consuming, heals for full duration of highest active HoT; `~1.9k–2.6k` non-crit / `~3.0k–3.9k` crit).
2. **Imminent Death (`<30%` HP + no HoT or `Swiftmend` on CD):** **`Nature's Swiftness [sp=17116]` + `Healing Touch R10 [sp=9889]`** (`~3.0k+` instant save). *(Alternative in sudden party wipe: `NS + Wild Growth R3 [sp=1238215]`.)*
3. **Imminent Death (no HoT, `NS` on CD, `Swiftmend` ready):** **`Rejuvenation R10 [sp=9841]` → `Swiftmend [sp=18562]`** (`1.5s` two-GCD save, or `1.23s` under `Nature's Grace`).
4. **Lethal Poison/Curse Dispel:** **`Abolish Poison [sp=2893]`** / **`Remove Curse [sp=2782]`** immediately on deadly raid debuffs (e.g., *Ancient of Decay*, *Council of Thorns*, *Khalith's Ruinous Blight*).

#### C. Single-Target / Tank & Multi-Target Spike Priority (Core `Regrowth` Engine)
1. **Maintain `Regrowth R9 [sp=9858]`** on active tanks and any raid member taking sustained/spike damage (`2.0s` cast, `27s` HoT, `+50%` crit). **Do NOT refresh early** unless the target needs an immediate direct heal AND you accept forfeiting the `Bloom [1328622]` proc.
2. **Weave `Rejuvenation R10 [sp=9841]`** on incoming-damage targets (instant, `15s` HoT, sets up `Swiftmend` + `Bloom`).
   - **In `21/0/30` NG/RG Spec:** Follow the **`Regrowth R9` (crit triggers `Nature's Grace [16886]` for `3.0s`) → `Rejuvenation R10` ×2 (`1.227s` GCD each!) → `Regrowth R9` (hasted to `1.82s`!)** cadence to maintain **`~50%` `Nature's Grace` uptime** (`Lightwater Xx` hit `51` procs / `49.70%` uptime on Council!).
3. **Spend `Clearcasting [sp=16870]` (`Omen of Clarity`) immediately** on your most expensive needed heal: **`Wild Growth R3 [1238215]`** (`1,050` mana saved!) > **`Regrowth R9 [9858]`** (`525` mana saved) > **`Healing Touch R10 [9889]`** (`755` mana saved). Never waste `Clearcasting` on `Rejuvenation R1` or `Wrath`!
4. **Use `Swiftmend [sp=18562]` proactively on cooldown** whenever a HoT'd tank or DPS is missing `>=2,000` HP — because it **never consumes HoTs**, holding Swiftmend for "true emergencies" wastes huge throughput (`#1` Council cast `12` Swiftmends = `2.7` CPM; `#1` Wild King cast `7` = `1.8` CPM).
5. **Avoid hard-casting `Healing Touch`** unless the target already has both `Regrowth` + `Rejuvenation`, `Swiftmend` is on CD, and heavy sustained tank damage continues (use `HT R7 [sp=8903]` or `R8 [sp=9758]`).

#### D. Party / Raid-Wide AoE & Trash Priority
1. **`3+` injured players in the SAME party (within `43.5 yds`):** Pre-cast **`Wild Growth R3 [sp=1238215]`** (`2.5s` cast w/ `Naturalist 5/5`) timed to finish immediately after the AoE pulse lands (or use **`Wild Growth R1 [sp=408120]`** for `550` mana during light-to-moderate sustained party rot, as `#1` Wild King did `3×`). Remember: each `Wild Growth` rolls `Omen of Clarity` **5 times** (once per party member)!
2. **Damage spread across multiple parties (or `<=2` hurt per group):** Blanket **`Regrowth R9 [9858]`** on heavy rot targets + **`Rejuvenation R10 [9841]`** on moderate targets, letting HoTs expire naturally for **`Bloom [1328622]`** procs.
3. **Zero-damage / downtime filler:**
   - Cast **`Rejuvenation R1 [sp=774]`** (`25` mana) on tanks/melee taking periodic chip damage to fish cheap `Bloom [1328622]` (`100%` Spirit) + `Omen of Clarity` procs (NEVER cast R1 on targets who need actual R10 healing, and NEVER overwrite an active R10!).
   - Or cast **`Wrath` (R1 `[5176]` or R8 `[9912]`)** on a boss debuffed with `Judgement of Wisdom [sp=20355]` for mana-positive `Omen of Clarity` fishing + free boss damage.
4. **Trash Clears:** Pre-HoT tanks (`Rejuv R10` + `Regrowth R9`) on approach; `Wild Growth R3` on melee cleave packs; weave `Wrath` / `Hurricane [sp=17402]` + `Barkskin [sp=22812]` / `Goblin Sapper Charge [item=10646 / sp=13241]` or `SAF-T Clever Dynamite [item=260814 / sp=1269282]` (zero Engineering required!) on low-damage AoE packs; `Abolish Poison` / `Remove Curse` proactively.

#### E. Major Cooldown, Trinket & Mana Alignment
- **`Major Mana Potion [item=13444]` (`sp=17531`, 2m CD) & `Dark/Demonic Rune [20520/12662]` (`sp=27869/16666`, 2m CD):** Pop your first pair as soon as you are down **`~2,000` mana** (typically `0:30–0:45` into the fight) so you get **2–4 full uses** on 3–8 minute bosses (`+75` effective MP5 from pots alone + `~55` MP5 from runes!).
- **`Innervate [sp=29166]` (6m CD, 20s):** Pop around **`60–70%` mana** on long fights (`Council`, `Ala'ro`, `Wild King`, `Sonya`, `Umbrinoth`) so it recovers `70–80%` of your mana bar and comes back off CD on 6:30+ kills (`Wild King` / `Umbrinoth`). **Pro tech:** Pair `Innervate` with **`Serenity Field [sp=1291103]` (`+72` Spirit)** or wait for an **`Insight [sp=1299796]` (`+100%` Spirit)** / **`Aura of the Blue Dragon [sp=23684]` (`+150` Spirit)** proc to **double** Innervate's mana return! *(High Order Skyborne: NEVER overlap `Read Leyline [1259705]` with `Innervate` — Read Leyline is locked out while Innervate is active!)*
- **`Elune's Light [sp=1259799]` (Night Elf, `+10%` crit for 15s, 3m CD):** Pop during peak Regrowth/WG spam windows (first use `<0:30`, second use on CD on 3:30+ bosses).
- **`Barkskin [sp=22812]` (1m CD):** Press before raid-wide physical pulses/knockbacks or when targeted by adds to prevent pushback during `2.5s` `Wild Growth` or `2.0s` `Regrowth` casts.

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Stat Priority & Forever Scaling Math

**`Spirit` > `Spell Healing` > `Spell Crit` > `Spell Haste` > `MP5` > `Intellect` > `Stamina`** *(note: meet boss survival Stamina/Resistance thresholds first — especially Nature Res in Hyjal & Fire Res on Umbrinoth!)*

1. **Spirit (King Stat — Both Throughput AND Regen):**
   - **Regen:** `6.25 + Spirit / 8` MP/s out of casting → **`0.3125 MP5` per Spirit while casting** with `Reflection 3/3` (before `Innervate`!).
   - **Throughput (`Bloom [1328621]`):** Every expired `Rejuvenation`/`Regrowth` heals for **`100%` of Spirit** (`~1.0` Spell Healing equivalence per point of Spirit on heavy HoT-expiry fights!).
   - **Multiplicative Compounding:** `Blessing of Kings (×1.10)` × `Living Spirit (×1.15)` × `Dark Inspiration Shadow Priest aura (×1.15)` × `Mystic Mushroom (×1.05)` = **`×1.527` permanent Spirit multiplier** — and during **`Enchant Weapon - Insight [1299796]` (`×2.00`)**, your Spirit hits **`3.05×` base** (`656+` buffed Spirit → `1,312+` Spirit during Insight procs, making every `Bloom` hit for `1,300+` non-crit / `1,950+` crit!).
2. **Spell Healing (`+Healing`):** Scales every tick (`Rejuv 0.20/tick = 1.00` over 5 ticks; `Regrowth 0.286 direct + 0.639 HoT = 0.925` over 9 ticks; `Wild Growth 0.462/target × 5 = 2.31` total; `HT 1.00`).
3. **Spell Critical Strike:** `60 Intellect = 1% Spell Crit`. Massive jump in Forever because **all HoTs crit (`150%`)**, and in `21/0/30` NG/RG every direct crit procs `Nature's Grace`.
4. **Spell Haste:** Reduces `Regrowth` (`2.0s`), `Wild Growth` (`2.5s`), and `GCD` (`1.5s` down to the **`1.0s` hard floor**).
5. **MP5 / Intellect:** `1 Int = 15 Mana` + `1/60%` Spell Crit. Strong on sub-2-minute bursts; outscaled by compounding Spirit on 3–8 minute raid fights.

### Best Alliance Race Comparison (Classic+ Forever — `<Muppets>`)

| Alliance Race | Key Healing Racials | Raid Verdict |
| :--- | :--- | :--- |
| **High Order Skyborne** | `Wind Blessed [sp=1259710]` (**`+2%` Spell Haste** passive), `Read Leyline [sp=1259705]` (`+50%` HP/Mana regen for `15s`, `2m` CD — cannot overlap `Innervate`), `Walk on Air [sp=1259416]` | **BiS Overall** (permanent `2%` haste + extra mana regen CD proven in `#23` `4:49` Elder Tangleclaw `Gin Nea` + knockback fall safety). |
| **Night Elf** | `Elune's Light [sp=1259799]` (**`+10%` Spell Crit for `15s`**, `3m` CD), `Quickness [sp=20582]` (`+2%` speed / `+1%` Dodge), `Shadowmeld [sp=20580]` | **Co-BiS Throughput** (`#1` Bandalar `Littlecat Ofc` used `Elune's Light`!). Huge HoT-crit burst on 2–3 minute throughput bosses. |

### Key Phase 1 Set Bonuses & Idols

- **Tier 1 — `Grovekeeper` Restoration (`[item-set=2112]`, Phase 1 Raid BiS 5pc):**
  - **2P `[sp=1300943]`:** `+10 Spirit`
  - **3P `[sp=1301006]`:** `+15 yd` Rebirth range, `-50%` Rebirth mana cost
  - **4P `[sp=1301077]`:** `+26` Healing Power / `+9` Spell Damage
  - **5P `[sp=1301250]`:** **`-3.0s` `Swiftmend` cooldown** (`15s → 12s`). **Mandatory Phase 1 goal:** Take Cover + Pauldrons + Chestguard + Handguards + Legguards (skip `Grovekeeper Boots [280967]`, whose stats lag far behind `Footpads of the Sisterhood [278522]`).
- **Tier 0.5 — `Feralheart Raiment` (`[item-set=1667]`, Pre-Raid BiS & Live Early-P1 `#1` Gear!):**
  - **3P `[sp=18378]`:** `+8 MP5`
  - **4P `[sp=450608]`:** **`1.0 PPM`** on mana-costing casts (`spell_overrides.go`) to restore **`200 Mana`** (`~16.7` effective MP5!). Both `#1` Council (`4pc`) and `#1` Wild King (`6pc`) wore Feralheart pieces while farming T1 tokens.
- **Idol Hierarchy (Verified from `item_idols.go` & `#1` Logs):**
  1. **`Idol of Swiftness [item=279250]` (`[sp=1306488]`):** **`-3.0s` `Swiftmend` CD** (crafted Enchanting epic). Stacks with T1 5P for a **`9.0s` `Swiftmend` CD**! Phase 1 BiS.
  2. **`Idol of Synthesis [item=272429]` (`[sp=1291075]`):** Each active HoT on the target reduces Swiftmend CD by `1s` on cast (`-1s` to `-3s` CD; 50 Badges at Pix Xizzix). Equipped by `#1` Wild King (`Voq Voq`).
  3. **`Mystic Mushroom [item=249396]` (`[sp=1248751]`):** **`+5%` total Spirit** (BoP Enchanting craft — compounds to `~+40` raid-buffed Spirit!). Equipped by `#1` Council (`Lightwater Xx`) for massive `Bloom` + `Reflection` scaling.
  4. **`Idol of Rejuvenation [item=22398]` (`[sp=27853]`):** Reworked in Forever → `+5%` initial `Regrowth` heal on targets affected by your `Rejuvenation`. Situational tank-heal option.

### Phase 1 Raid BiS vs. Pre-Raid BiS Highlights

| Slot | Phase 1 Raid BiS | Pre-Raid BiS / Early-P1 `#1` Live Meta | Notes |
| :--- | :--- | :--- | :--- |
| **Head** | `Grovekeeper Cover [280977]` (T1, Onyxia) | `Living Crown [252561]` (LW — `+73 Heal/+18 Int/+14 Spi`) | `Living Crown` has higher raw stats; swap to T1 Cover only when unlocking **T1 5P**. |
| **Neck** | `Umbrinoth's Heart [278913]` (Umbrinoth) | `Animated Chain Necklace [18723]` / `Jeweled Amulet of Cainwyn [1443]` | `#1` Council ran `Cainwyn` for raw Spirit; `#1` Wild King ran `Animated Chain`. |
| **Shoulder** | `Grovekeeper Pauldrons [280976]` (T1, Kathris) | `Shoulders of the First Priestess [279487]` / `Feralheart Mantle [226785]` | `First Priestess` (`+24 Spirit!`) wins raw stats until T1 5P. |
| **Back** | `Shroud of Vitality [278317]` (Minderel) | `Hide of the Wild [18510]` (LW) | `Shroud` (`+37 Heal/+15 Spi`) beats `Hide` (`+42 Heal/+10 Int`) via Spirit/Bloom. |
| **Chest** | `Grovekeeper Chestguard [280974]` (T1, Wild King) | `Embrace of the Wind Serpent [12462]` / `Feralheart Embrace [226783]` | `Embrace` (`+30 Spirit!`) is phenomenal for Spirit/Bloom builds before T1 5P. |
| **Wrist** | `Shackles of Lost Sisters [278505]` (Kathris) | `Feralheart Bindings [226782]` (T0.5) / `Specterskin Bracers [278434]` | High Spirit + Heal raid upgrades (`+42 Heal/+13 Spi`). |
| **Hands** | `Grovekeeper Handguards [280965]` (T1, Ravus) | `Hands of the Ancestors [278947]` / `Feralheart Gauntlets [226784]` | T1 Gloves have weak stats — wear ONLY to complete **T1 5P** (still better than T1 Boots). |
| **Waist** | `Belt of Restorative Gales [278272]` (Sylvestris) | `Sash of Mercy [14553]` / `Feralheart Cord [226780]` | `Restorative Gales` (`+59 Heal/+15 Int/+15 Spi`, **0 Stam!**) — swap if HP-checked. |
| **Legs** | `Grovekeeper Legguards [280971]` (T1, Sonya) | `Lucid Slumber Leggings [278448]` / `Leggings of Arcana [12756]` | `Chaps of Faded Reverie [278408]` is another strong non-tier alternative. |
| **Feet** | `Footpads of the Sisterhood [278522]` (Mave) | `Footwraps of Serenity [278455]` / `Feralheart Sandals [226781]` | Never use `Grovekeeper Boots [280967]` — off-piece Feet is the optimal T1 5P skip. |
| **Rings** | `Astraea's Promise [278498]` + `Warden's Signet of Resolve [275983]` | `Votive Ring [278519]` / `Blessed Band of Light [272407]` / `Band of Mending [22334]` | Only one Hyjal Rep ring (`Signet of Resolve`) can be equipped at once. |
| **Weapon** | **`Taldramir, the Whispering Wood [266153]`** (Legendary 2H) | **1H+OH:** `Fang of the Forlorn [278223]` + `Premier GM Tome [278157]` / `Lei [19312]` / `Penelope's Rose [15805]`<br>**2H:** `Gallowsbough [278664]` | `Taldramir` (`Awakened Wisp [1278877]`, `10s` ICD, `720` HoT over `18s`, flourishes below `20%` HP) is unmatched BiS. Otherwise **1H+OH > 2H** because Off-Hand gets `+12 Spirit` enchant `[7660]` while MH still runs `Insight`! *(Warning: `Matron's Call [278551]` whelps risk stray pulls!)* |
| **Idol** | `Idol of Swiftness [279250]` (`-3s` SM CD) | `Idol of Synthesis [272429]` / `Mystic Mushroom [249396]` | `Swiftness` + T1 5P = **`9.0s` Swiftmend**. |

### Live Top-20 Trinket Adoption & Pairing Meta (`2026-12-30`)

| Trinket (`Item ID`) | Exact Forever Effect (DBC-Verified) | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Guide vs. Live Meta Verdict |
| :--- | :--- | :---: | :---: | :--- |
| **`Serenity Field [272439]`** | Passive `+21 Heal / +7 SP`; On-Use **`+72 Spirit for 15s`** (`[sp=1291103]`, `6m` CD) | **184 (70.8%)** | **155 (86.1%)** | **Universal #1 Trinket.** Compounds with `Insight`/`Innervate`/`Bloom`! (125 Badges) |
| **`Darkmoon Card: Blue Dragon [19288]`** | **`3%` proc on spell cast** (`[sp=23688]` — tooltip wrongly says 2%!) → **`+150 Spirit for 15s`** (`[sp=23684]`) | **151 (58.1%)** | **129 (71.7%)** | **Mandatory on long fights:** `19/20 (95%)` on Wild King (`6:47`) & `17/20 (85%)` on Umbrinoth (`8:01`). Achieves `14%–32%` uptime in `#1` logs! |
| **`Royal Seal of Eldre'Thalas [18470]`** | Passive **`+22 Heal / +7 SP / +15 Nature Resistance`** | **137 (52.7%)** | **46 (25.6%)** | **Hyjal Superstar (2× Barrow adoption!)**: `#1` on 8/13 Hyjal bosses (`16/20` on Decay!) thanks to shorter kills + Nature Res. **`0/20`** on Umbrinoth! |
| **`Second Wind [11819]`** | Passive `+15 Heal / +5 SP`; On-Use `63 MP/s` for `10s` (`15m` CD) — **DOUBLED in Mountainous areas (`126 MP/s = 1,260 mana`)!** | **16 (6.2%)** | **6 (3.3%)** | **GUIDE DISCREPANCY:** Wowhead rates "Optional-HP", yet live Hyjal raiders pick it **2.7× more than `Burst of Knowledge`** (`#1` on Nythus & Sonya!) due to Hyjal's Mountainous 2× multiplier! |
| **`Burst of Knowledge [item=11832]`** | Passive `+8 MP5`; On-Use `-150` spell mana cost for `10s` (`[sp=15646]`, `6m` CD) | **6 (2.3%)** | **8 (4.4%)** | **SLEEPER BURST TECH:** `<5%` overall Top-200 (`119/2,595` Hyjal, `97/1,795` Barrow), yet **`Zonie Noonie` hit World `#2` on Nythus (`1,393.5 HPS`)** pairing it with `Royal Seal` on a sub-3m kill (`4/200` adoption)! |
| **`Mindtap Talisman [item=18371]`** | Passive `+6 MP5`; On-Use `+1,250 mana` over `10s` (`-60 Int` for `2m`, `7m` CD) | **5 (1.9%)** | **4 (2.2%)** | Budget fallback (`37` Hyjal / `37` Barrow Top-200) if lacking Blue Dragon. |
| **`Shard of the Scale [item=17064]`** / **`Briarwood Reed [item=12930]`** / **`Chained Essence [item=10455]`** / **`Cleansed Vilebranch Icon [item=270276]`** | Niche / pre-BiS / Alliance Hinterlands quest bridge / Fire-or-Dragonkin swaps | `2` / `0` / `0` / `0` | `2` / `2` / `2` / `0` | `Chained Essence of Eranikus [item=10455]` climbs to **`14/200 (7.0%)`** on Umbrinoth Top-200 for add-pack cleave; Alliance **`Cleansed Vilebranch Icon [item=270276]`** (`2/199` on Khalith Top-200) is a clean fresh-60 bridge; `Luffa [item=19141]` clears bleeds on Tracker Stillwind (`1/20`). |

**Dominant Trinket Pairings (`85.3%` of Hyjal `n=258`; `84.4%` of Barrow `n=180`):**
- **`Darkmoon Card: Blue Dragon` + `Serenity Field`:** **`93/258 (36.0%)`** Hyjal | **`111/180 (61.7%)`** Barrow Deeps *(Standard Sustain / Progression / 10-man Default)*
- **`Royal Seal of Eldre'Thalas` + `Serenity Field`:** **`75/258 (29.1%)`** Hyjal | **`28/180 (15.6%)`** Barrow Deeps *(Short `<2:45` Hyjal Throughput / Nature-Res Bosses)*
- **`Darkmoon Card: Blue Dragon` + `Royal Seal of Eldre'Thalas`:** **`52/258 (20.2%)`** Hyjal | **`13/180 (7.2%)`** Barrow Deeps *(Long Nature-Damage Fights: Wild King, Council, Stillwind)*

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Verified from Wowhead, `db.json`, `#1` Logs & 102 Batch O4 Logs)

| Slot | BiS Enchant | Enchant ID / Spell ID | Exact Stat Bonus | Notes & Live `#1` / Batch O4 Alternatives |
| :--- | :--- | :---: | :--- | :--- |
| **Weapon (1H or 2H)** | **`Enchant Weapon - Insight`** | `eff=8216`<br>Apply `[sp=1248757]`<br>Proc `[sp=1248758→1299796]` | **`35%` chance on cast/heal (`45s` ICD) → `+100%` Spirit for `10s`** | **100% mandatory (`3/3` `#1` deep dives AND `6/6` Batch O4 outliers — even at `iLvl 54.06`!).** Rolls once per cast (`TestInsightRollsOncePerCast`), achieving **`18.5%–27.4%` real uptime** (`~20%` avg Spirit!). Crushes `Mighty Healing Power [sp=1248636]` (`+100 Heal` 2H) & `Healing Power [sp=22750]` (`+55 Heal` 1H) once buffed Spirit exceeds `~250`. |
| **Off-Hand** | **`Enchant Off-Hand - Excellent Spirit`** | `eff=7660` / `[sp=1219578]` | **`+12 Spirit`** | Used by `#1` Council & `#10` 834-Spirit Ala'ro (`Penelope's Rose`). Very popular live alt (`10x` in O4 logs, **`3/6` Batch O4 Resto Druids!**): **`Wisdom [eff=7661 / sp=1219579]`** (`+6 Int/+5 Spi`). |
| **Head** | **`Lesser Arcane Amalgamation`** | `eff=1510` / `[sp=15406]` | **`+8 Spirit`** | Used by `#1` Council, `#1` Wild King, `#10` Ala'ro & `#23` Elder Tangleclaw (`Living Crown`). Throughput alt: `Arcanum of Focus [eff=2544 / sp=22844]` (`+8 SP/Heal`, used by `#2` Nythus `Zonie Noonie`). *(Note: Wowhead gear-planner table erroneously lists `Voracity [11649]` — Forever Spirit Libram is `Lesser Arcane Amalgamation [15406]`!)* |
| **Neck** | **`Enchant Necklace - Healing Power`** | `eff=8219` / `[sp=1249058]` | **`+11 Heal / +4 SP`** | Live-verified (`8x` in O4 logs; `4/6` Batch O4 Resto Druids & both `#1` Council / `#1` Wild King). |
| **Shoulder** | **`Chromatic Mantle of the Dawn`** *(or `Nature` / `Shadow Mantle`)* | `item=18182`<br>`eff=2486` (NR)<br>`eff=2487` (SR) | `+5 All Res` *(or `+5 Nature` / `+5 Shadow Res`)* | Live O4 logs confirm `+5 Nature Res [eff=2486]` (`15x`, `#1` & `#3` Wild King), `+5 All Res [item=18182]` (`7x`), and `+5 Shadow Res [eff=2487]` (`5x`, `#10` Ala'ro & `#2` Nythus!). |
| **Back** | **`Enchant Cloak - Greater Resistance`** | `eff=1888` / `[sp=20014]` | **`+5 All Resistances`** | Used by `#1` Council, `#1` Wild King & `3/6` O4 Resto Druids (`15x` in O4 logs). Umbrinoth/Onyxia Fire-res swap: **`+12 Fire Resistance [eff=2463]`** (`3x` in O4 logs, worn by `#2` Nythus `Zonie Noonie` on `Shroud of Vitality`). |
| **Chest** | **`Enchant Chest - Greater Stats`** | `eff=1891` / `[sp=20025]` | **`+4 All Stats`** | Used by `#1` Council & `#10` Ala'ro (`Embrace`). Throughput armor-kit ladder (`81x` / `18x` in O4 logs): `Mystic Rugged Armor Kit [eff=8492 / sp=1254770]` (`+6 SP/+40 Armor`), budget mid-tier `Spell Power +5 / Armor +32 [eff=8489]` (`#2` Nythus & `#5` Well of Sorrow), or starter `+4 SP / +24 Armor [eff=8485]`. |
| **Wrist** | **`Enchant Bracer - Healing Power`** | `eff=2566` / `[sp=23802]` | **`+24 Heal / +8 SP`** | Used by `#1` Wild King & `4/6` Batch O4 Resto Druids. Pure Spirit-stacking alt: **`+9 Spirit [eff=1884]`** (used by `#1` Council & `#10` 834-Spirit Ala'ro!). Budget: `Lesser Healing Power [sp=1248498]`. |
| **Hands** | **`Mystic Rugged Armor Kit`** *(or `+1% Haste`)* | `eff=8492` / `[sp=1254770]`<br>`eff=931` (Haste) | **`+6 SP / +40 Armor`** *(or `+1% Haste`)* | `#1` Wild King & `#23` Tangleclaw ran `[eff=8492]`; `#1` Council, `#3` Wild King & `#10` Ala'ro ran **`+1% Haste [eff=931]`** (`12x` in O4 logs) for faster `Regrowth`/`GCD`! Budget alt: `+5 SP / +32 Armor [eff=8489]`. |
| **Legs** | **`Lesser Arcane Amalgamation`** | `eff=1510` / `[sp=15406]` | **`+8 Spirit`** | Used by `#1` Council, `#10` Ala'ro & `#23` Tangleclaw. Throughput alt: `Mystic Rugged Armor Kit [eff=8492]` (`#1` & `#3` Wild King) or budget `[eff=8489]`. |
| **Feet** | **`Enchant Boots - Speed`** | `eff=8737` / `[sp=1328948]` | **`+8%` Movement Speed** | Live O4 standard (`38x` in O4 logs; `#1` & `#3` Wild King, `#23` Tangleclaw). Static Spirit alt: **`+5 Spirit [eff=851 / sp=20024]`** (`#1` Council & `#10` Ala'ro); budget throughput: `[eff=8489]` (`#2` Nythus & `#5` Well of Sorrow). |

### Weapon Oils & Consumables (180-Log Live Reality Ground Truth)

> [!TIP]
> **Live 180-Log Consumable Tech & Stacking Rules (Verify Exact Buff `sp=` IDs!):**
> - **Weapon Oil:** Apply **`Lesser Mana Oil [item=20747 / sp=25120]`** (`+10 MP5` & **`+20 Healing Power`** for `30m` — `34/180` live endgame logs, **`5/6` Batch O4 Resto Druids!**) to your MH/2H (stacks cleanly with `Enchant Weapon - Insight [eff=8216]`!). Use **`Wizard Oil [item=20750 / sp=25121]`** (`+24 SP/Heal` — `60/180` live caster logs) ONLY on zero-mana-concern sub-90s burns.
> - **Flask:** **`Flask of Distilled Wisdom [item=13511 / sp=17627]`** (`+2,000` Max Mana — logged as `Distilled Wisdom [sp=17627]`, `30/180` live logs, **`100%` (`6/6`) across ALL Batch O4 Resto Druids** and both `#1` Council & `#1` Wild King!).
>   - **Forever Hyjal / Barrow Zone-Bonus Flasks:** **`Flask of Natural Aggression [item=274274 / sp=1293741]`** (`+30 Stam` + **`+2%` ALL Crit** in Mount Hyjal, Hyjal Summit & The Barrow Deeps — `30/180` live logs; viable throughput/HP swap on sub-2m Hyjal sprints if mana is completely solved, though Stamina-only in Onyxia's Lair!). **`Flask of Natural Accuracy [item=274273 / sp=1293740]`** (`+30 Stam + 2% Hit` in Hyjal/Barrow — `6/180` live logs; physical/tank hit-cap flask, not for Resto). **`Flask of Natural Swiftness [item=274276 / sp=1293743]`** (`+30 Stam + 2% Haste` in Hyjal/Barrow — `0/180` live sightings; watch DBC naming bug where `sp=1293743` shares the label `"Flask of Natural Accuracy"`). Use `Flask of the Titans [item=13510 / sp=17626]` (`6/180`) or `Flask of Chromatic Resistance [item=13513 / sp=17629]` (`3/180`) only for extreme progression survival checks.
> - **Elixir Stack (All Stack Together!):**
>   1. **Healing:** `Greater Cleric's Elixir [item=250333 / sp=1250926]` (**`+40 Healing Power`** — `5/180` live logs).
>   2. **Mana Regen:** `Greater Mageblood Elixir [item=250341 / sp=1250948]` (**`+20 MP5`** — `7/180` live logs).
>   3. **2% Spell Crit Slot (UNIVERSAL LIVE TECH — `164/180` LOGS!):** **`Elixir of the Mongoose [item=13452 / sp=17538]`** (`+25 Agi` + **`+2%` ALL Crit — including Spell & HoT Crit!**). Used by **`5/6` Batch O4 Resto Druids** AND `#1` Council & `#1` Wild King instead of `Elixir of the Owl [item=250337 / sp=1250940]` (`4/180`), `Elixir of the Whale [item=250348 / sp=1250981]` (`2/180`), or `Elixir of Sages [item=250338 / sp=1250941]` (whose `+25 Spirit`/`Int` is overwritten by `Prayer of Spirit`/`Arcane Brilliance`, making all four functionally identical `+2%` Spell Crit elixirs — buy whichever is cheapest!).
>   4. **Survivability:** **`Elixir of the Phalanx [item=250329 / sp=1250920]`** (`+400 HP / +500 Armor` — `68/180` live logs; strictly outclasses and replaces `Elixir of Greater Fortitude [item=250335 / sp=1250931]`).
> - **Alcohol & Blasted Lands (Stack With Everything):**
>   - **`Kreeg's Stout Beatdown [item=18284 / sp=22790]`** (**`+25 Spirit / -5 Int`** — `13/180` live logs; 100% uptime on `#1` Council, `#1` Wild King & `#10` 834-Spirit Ala'ro! Stacks with **`Rumsey Rum Black Label [item=21151 / sp=25804]`** `+15 Stam`, `53/180` live logs!).
>   - **`Gizzard Gum [item=8424 / sp=10693]`** (**`+25 Spirit`** — stacks with everything; backup with `Cerebral Cortex Compound [item=8423 / sp=10692]` `+25 Int`, `4/180`).
> - **Stat Food (SIM DISCREPANCY!):** Ignore `wowsims/forever`'s default `Soaring Pamplona [item=250066]` (`+20 Int`). Live healers split between **`Sage's Tea [item=249870 / sp=1249927]`** (`+44 Healing Power` — `20/180` live logs, **`4/6` Batch O4 Resto Druids!**) and **`Wicked Smoothie [item=249876 / sp=1249926]`** (`+20 Spirit` — `4/180` live logs, **`2/6` Batch O4 Resto Druids** including `#1` Council & `#10` 834-Spirit Ala'ro!). Classic alt: `+12 Stam/+12 Spirit [sp=19710]` (`#1` Wild King). *Audit trap: `Well Fed XP Boost [sp=1243969]` is NOT stat food!*
> - **Combat Mana & Speedrun Utility / Explosives:** **`Major Mana Potion [item=13444 / sp=17531]`** (`69/180` live logs; Forever also offers `Restored Mana Potion [item=282013 / sp=1312702]` for `20%` max mana) + **`Dark Rune [item=20520 / sp=27869]`** (`42/180`) / **`Demonic Rune [item=12662 / sp=16666]`** (`25/180`, shared 2m CD independent of potions!). Never waste pot CD on `Major Mender's Potion [item=250949]` (`+88 Heal`). Live-verified trash/cleave explosives & engineering: **`Goblin Sapper Charge [item=10646 / sp=13241]`** (`74/180`), **`Dense Dynamite [item=18641 / sp=23063]`** (`31/180`), **`SAF-T Clever Dynamite [item=260814 / sp=1269282]`** (`11/180` — zero Engineering required, boss-safe!), `SAF-T Teleport [item=260830]`, `Ultralight Goblin Glider [item=260825]`, and `Masterwork Target Dummy [item=16023]`.

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### A. Hyjal Summit (20-Man) — All 13 Bosses (`2026-12-30` Live Meta)

*(Resto Druid ranks **#1 Top-20 Median HPS on 12 of 13 Hyjal bosses** and #2 by just 3 HPS on Sylvestris while still holding the #1 max parse!)*

| # | Boss (`ID`) | `#1` HPS (`Player`) | Top-20 Med | Med Dur | Dominant Talent Split (Top-20) | Top Trinkets (of 20) | Fight-Specific Tips, Cheese & Spec Swaps |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | **1,563.7** (`Littlecat Ofc`) | `1,313.7` | `3:26` | `13/0/38` (6), `11/0/40` (6), `18/0/33` (4) | Serenity (14), Royal Seal (12), Blue Dragon (9) | Heavy tank + raid Nature/AoE rot (`#1` ran `Regrowth R9` 57% + `Rejuv R10` 19% + `Bloom` 10% + `Elune's Light`, only `2` WGs!). Keep HoTs rolling on Treant-cleave melee & tanks; fish `Rejuv R1 [774]` only in calm windows. |
| 2 | **Ancient of Decay** (`3344`) | **1,200.8** (`Megs Megsy`) | `1,051.0` | `1:48` | **`11/0/40` (11)**, `18/0/33` (5), `13/0/38` (3) | **Royal Seal (16)**, Serenity (12), Blue Dragon (7), Second Wind (3) | Short Nature/poison burst fight (`1:48`) → **`Royal Seal` peaks at 80% adoption** (`+15 NR` + Heal)! Pre-roll `Abolish Poison [2893]` on melee/tanks; `Wild Growth R3` through spore/decay pulses. |
| 3 | **Time-Lost Battalion** (`3339`) | **1,219.3** (`Nemnem Ceycey`) | `1,038.0` | `2:40` | `13/0/38` (9), `11/0/40` (8), `18/0/33` (2) | Serenity (16), Blue Dragon (11), Royal Seal (10) | Multi-target add/mini-boss waves with heavy melee spikes (`Phasic Rend` / Vaelorian bursts). Pre-HoT both tanks + aggressive melee; keep `Swiftmend` + `NS+HT` ready for tank/melee 2-tap combos! |
| 4 | **Sylvestris & Stormwraith** (`3340`) | **1,195.1** (`Betsujin Druid`) | `984.2` | `2:34` | `13/0/38` (8), `11/0/40` (6), `18/0/33` (6) | Serenity (15), Royal Seal (11), Blue Dragon (11) | Twin-boss fight; only boss where Holy Priest edges Resto med (`987` vs `984`). High `18/0/33` uptake (`30%`) for `Insect Swarm` dual-target uptime + heavy `Regrowth` dual-tank coverage. |
| 5 | **Priestess of the Eclipse** (`3341`) | **1,387.9** (`Seradelphine Skybunny`) | `1,231.5` | `1:44` | `13/0/38` (9), `11/0/40` (7), `18/0/33` (3) | Serenity (16), Blue Dragon (10), Royal Seal (8) | Fast `1:44` raid-damage burn (`Lunar Mark` ticks `~700/s` + `Lunar Cascade` bursts!). Blanket `Regrowth R9` + `Rejuv R10` onto `Lunar Mark` targets instantly; `Wild Growth` on cascade waves. |
| 6 | **The Restoration of Ala'ro** (`3342`) | **1,338.2** (`Plush Plushington`) | `1,097.8` | `4:37` | `13/0/38` (7), `18/0/33` (6), `11/0/40` (5) | Serenity (17), Royal Seal (11), Blue Dragon (11) | Long (`4:37`) escort/boss-heal + wave encounter! **`#1` ran `19/0/32`** (Balance utility + WG). Keep `Regrowth R9` + `Rejuv R10` + `Swiftmend` rolling on **Ala'ro** AND watch `Huntress Sylandris` `Lunar Rage` (`2.4k/s` melee burst!). Pop Mana Pot/Rune early for 2–3 cycles. |
| 7 | **Tracker Stillwind** (`3343`) | **1,322.6** (`Angua Swift`) | `1,190.4` | `2:35` | `13/0/38` (8), `11/0/40` (8), `21/0/30` (1) | Blue Dragon (12), Royal Seal (11), Serenity (10) | High movement + bleeds/traps (`1/20` runs **`Luffa [19141]`** bleed-clear tech!). Pre-HoT raid with instant `Rejuv R10` while repositioning; `Swiftmend` bleed targets on CD; `Enchant Boots - Speed` shines. |
| 8 | **Old Gloomlurker** (`3338`) | **1,545.9** (`Nyrdle Wastaken`) | `1,420.8` | `2:03` | **`11/0/40` (11)**, `13/0/38` (6), `18/0/33` (3) | Serenity (18), Royal Seal (10), Blue Dragon (8) | **Highest Hyjal Median HPS (`1,420.8`!)** — relentless raid-wide rot in a `2:03` sprint. Zero downtime: spam `Regrowth R9` + `Wild Growth R3` on CD (`Serenity Field` 90% adoption); burn mana aggressively (`Royal Seal` > `Blue Dragon`). |
| 9 | **Gharalis the Abyssal** (`3345`) | **1,612.0** (`치킨파괴자 아즈랗`) | `1,387.1` | `2:15` | `13/0/38` (10), `18/0/33` (6), `11/0/40` (4) | Serenity (16), Royal Seal (12), Blue Dragon (10) | **Highest `#1` Hyjal HPS (`1,612.0`!)**. Intense multi-target + AoE water/frost/nature damage (`2:15`). Assign yourself a melee/ranged stack for `Wild Growth R3` on CD while rolling `Regrowth R9` across raid; keep `Abolish Poison`/`Remove Curse` ready. |
| 10 | **Kathris the Haunted** (`3346`) | **1,311.8** (`Trop Jeune`) | `1,052.5` | `2:35` | `13/0/38` (8), `11/0/40` (7), `18/0/33` (4) | Blue Dragon (15), Serenity (12), Royal Seal (6), Second Wind (3) | Haunting/curse/shadow pressure (`Remove Curse [2782]` duty!) + mana drain/movement pushes **`Blue Dragon` to 75%**. Watch `Second Wind` (3/20) for extra Mountainous mana sustain. |
| 11 | **Council of Thorns** (`3347`) | **1,323.9** (`Lightwater Xx`) | `1,235.2` | `3:58` | **`11/0/40` (11)**, `13/0/38` (5), `21/0/30` (**#1!**) | Serenity (17), Blue Dragon (15), Royal Seal (8) | **Signature `21/0/30` NG/RG Showcase!** `3:58` multi-boss marathon w/ `Emerald/Astral Weakness` + heavy poisons (`Abolish Poison` duty!). `#1` cast `78× Regrowth R9` + `37× Rejuv R10` + `12× Swiftmend` (`0` WGs, `101` Blooms, `49.7%` NG uptime) w/ `Mystic Mushroom` + `656` Spirit! |
| 12 | **Nythus the Dreambound** (`3348`) | **1,406.5** (`Phonics Form`) | `1,283.2` | `3:37` | `13/0/38` (7), `11/0/40` (6), `18/0/33` (5) | Blue Dragon (13), Serenity (13), Royal Seal (10), Second Wind (**#1!**) | Lethal tank + raid combo: `Breath of Decay` (`6.4k+` tank hits) + **`Crushing Brambles` (`1.2k–1.7k` every `1.5s` for `9s`!)** + `Rootbound Agony`. Immediately slam `Regrowth R9` + `Swiftmend` onto Bramble targets; NEVER leave tanks un-HoT'd before Breath! (`#1` ran `Royal Seal` + `Second Wind`!) |
| 13 | **The Wild King** (`3349`) | **1,192.2** (`Voq Voq`) | `996.1` | `6:47` | **`11/0/40` (8)**, `13/0/38` (6), `18/0/33` (4) | **Blue Dragon (19 — 95%!)**, Royal Seal (12), Serenity (8) | **Hyjal's Marathon (`6:47` median!)** — `Blue Dragon` is mandatory (`95%` adoption!). Manage `Assimilation [1269532]` + Phase 2 `Chain Lightning` spikes; weave **`Wild Growth R3 + R1`** (`#1` cast `8× R3` + `3× R1` = `14.1%` HPS) + `Regrowth R9` (`58.8%`). Pop `Innervate` `<2:00` so you get **2 full uses**! |

### B. The Barrow Deeps (10-Man) — All 9 Bosses (`2026-12-30` Live Meta)

*(Resto Druid ranks **#1 Top-20 Median HPS on ALL 9 of 9 Barrow Deeps bosses** — `11/0/40` dominates at `50%`, `21/0/30` drops to `0%`, and `Serenity Field` + `Blue Dragon` dominates 61.7% of all pairs!)*

| # | Boss (`ID`) | `#1` HPS (`Player`) | Top-20 Med | Med Dur | Dominant Talent Split (Top-20) | Top Trinkets (of 20) | Fight-Specific Tips, Cheese & Spec Swaps |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **1,866.5** (`Hoofs Withthefur`) | `1,727.7` | `3:07` | **`11/0/40` (11)**, `18/0/33` (6), `13/0/38` (2) | Serenity (16), Blue Dragon (9), Royal Seal (8) | **Highest HPS Boss in Phase 1 (`1,727.7` med / `1,866.5` `#1`!)**. Relentless 10-man raid-wide AoE/add damage — `Wild Growth R3` hits **50% of the entire raid every cast!** Alternate WG between Group 1 & Group 2 while rolling `Regrowth R9` + `Rejuv R10` nonstop. |
| 2 | **Khalith the Dreadspinner** (`3489`) | **1,377.6** (`Nemnem Ceycey`) | `1,200.1` | `2:59` | **`11/0/40` (14 — 70%!)**, `13/0/38` (4), `18/0/33` (2) | Serenity (18), Blue Dragon (14), Royal Seal (5) | Dual-boss (`Khalith` + `Broodweaver Arrax`) + **`Coiled Gallows`** hang mechanic + **`Ruinous Blight` (deadly Poison!)**. Own `Abolish Poison [2893]` on tanks/melee immediately; pre-HoT both tanks and `Swiftmend` Gallows victims as they drop. |
| 3 | **Amethrax** (`3484`) | **1,288.5** (`Am Mm`) | `1,148.6` | `2:04` | **`11/0/40` (10)**, `13/0/38` (6), `18/0/33` (2) | Serenity (18), Blue Dragon (16), Royal Seal (5) | Fast `2:04` heavy raid-damage encounter. `Serenity Field` (90%) + `Blue Dragon` (80%) sustain aggressive `Regrowth R9` + `Wild Growth R3` spam across both 5-man parties. |
| 4 | **Elder Tangleclaw** (`3486`) | **1,171.2** (`Hool Ovari`) | `1,077.0` | `2:14` | **`11/0/40` (13)**, `13/0/38` (6), `17/0/34` (1) | **Serenity (20 — 100%!)**, Blue Dragon (15), Royal Seal (4) | Periodic `Raging Rumbler` AoE add waves (`~1:04` & `~1:40`). Pre-blanket melee/tank with `Rejuv R10` + `Regrowth R9` right before Rumbler waves land, then fire `Wild Growth R3` into the melee group as AoE starts! |
| 5 | **Chillhowl** (`3491`) | **1,534.5** (`Bid Doublezug`) | `1,239.2` | `1:28` | `11/0/40` (9), `13/0/38` (7), `18/0/33` (3) | **Blue Dragon (18)**, Serenity (14), Royal Seal (7) | **Fastest, spikiest Barrow burst (`1:28`, `1,534.5` `#1`!)**. Intense Frost raid-wide AoE pulses — pre-cast `Wild Growth R3` on every AoE cycle and burn mana freely (`Regrowth R9` spam + `Barkskin` through pushback). *(Ensure `Deepscar Seer` trash is dead before pull!)* |
| 6 | **Torment of the Sayaad** (`3485`) | **1,309.2** (`Absolute Yewnit`) | `1,186.4` | `2:18` | **`11/0/40` (12)**, `13/0/38` (6), `18/0/33` (2) | Serenity (17), Blue Dragon (14), Royal Seal (7) | Mind-control / seduce / reflect mechanics + high sustained 10m damage. Keep `Rejuv R10` + `Regrowth R9` rolling on tanks & melee so HoTs carry through brief CC windows; watch positioning to avoid charm/cleave. |
| 7 | **Del'lynar Songwood** (`3487`) | **1,017.6** (`Quick Life`) | `917.4` | `2:49` | `11/0/40` (8), `18/0/33` (6), `13/0/38` (4) | Serenity (15), Blue Dragon (12), Royal Seal (4), Burst (3) | Lowest raw HPS boss in Barrow (`917.4` med) with movement (`Inexorable Advance` waves). High `18/0/33` uptake (`30%`) — weave `Insect Swarm` / `Wrath` in low-damage windows and save `Wild Growth` / `Swiftmend` for wave collapses. |
| 8 | **Sonya Darkhallow** (`3490`) | **1,069.9** (`Szambo Bloom`) | `947.5` | `5:05` | **`18/0/33` (7 — #1 split!)**, `11/0/40` (6), `13/0/38` (5) | Serenity (17), Blue Dragon (14), Royal Seal (6) | Long (`5:05`) multi-phase encounter (`Effigy` LoS + `Avatar of Vengeance` immunity phase). **`18/0/33` is the #1 talent split** (`Insect Swarm` + mana efficiency). Respect Effigy LoS; plan `2–3` Mana Pot/Rune cycles + `Innervate`. |
| 9 | **Umbrinoth** (`3488`) | **1,265.0** (`Elrata Grande`) | `1,104.2` | `8:01` | `13/0/38` (7), `11/0/40` (7), `18/0/33` (4) | **Serenity (20 — 100%!)**, **Blue Dragon (17 — 85%!)**, Chained Essence (2), **`Royal Seal (0!)`** | **Phase 1 Endurance Boss (`8:01` median, Fel Imp/Felhunter waves, heavy Fire damage!)**. Swap **`Royal Seal` → `0%` adoption** (Nature Res is dead here!) and lock in **`Serenity Field` + `Blue Dragon`**. Pop `Innervate` `<1:45` for **2 guaranteed casts**, drink `Major Mana Pot` + `Dark Rune` on strict `2:00` CD (`4` each!), and wear Fire Res pieces if raid-assigned (most 10m rosters flex to 3 healers here). |

---

## 7. Top-200 Long-Kill, Low-iLvl & Sleeper-Build Secrets

Expanding the sample **10×** beyond Top-20 speed kills to **all Top-200 Restoration Druid parses (`n=2,595` Hyjal Summit + `n=1,795` The Barrow Deeps = `4,390` parses, `2026-12-31`)** plus **6 forensic Batch O4 deep-dives** exposes why non-BiS Druids and progression guilds on **1.9×–2.1× longer kills** still post Top-50 and even **World `#2`–`#5`** numbers.

### Top-200 Macro Shifts (`n=4,390` Parses) & 6/6 Universal Constants

- **Talents Scale Deeper Into Endurance & Utility:** Across Top-200, **`11/0/40`** remains #1 (`1,052/2,595 = 40.5%` Hyjal; `745/1,795 = 41.5%` Barrow), while **`18/0/33`** surges to **`25.0%` (`449/1,795`) in Barrow Deeps** (overtaking `13/0/38`'s `23.0%` = `412/1,795`) and `22.6%` (`587/2,595`) in Hyjal as more raids rely on Paladin `Concentration Aura [sp=19746]` to trade `Nature's Focus` for `Insect Swarm [sp=5570]` (`-2%` boss hit) + Balance mana utility. `21/0/30` NG/RG stays ultra-rare (`9/2,595 = 0.35%` Hyjal; `0/1,795` Barrow).
- **Trinkets Across Top-200:** `Serenity Field [item=272439]` (`73.3%` Hyjal / `79.8%` Barrow), `Darkmoon Card: Blue Dragon [item=19288]` (`54.8%` / `55.3%`), and `Royal Seal of Eldre'Thalas [item=18470]` (`51.3%` / `40.3%`) dominate, backed by proven sleeper alternatives: `Second Wind [item=11819]` (`175` Hyjal / `123` Barrow), `Burst of Knowledge [item=11832]` (`119` / `97`), `Mindtap Talisman [item=18371]` (`37` / `37`), `Chained Essence of Eranikus [item=10455]` (`14/200` on Umbrinoth), and Alliance Hinterlands bridge `Cleansed Vilebranch Icon [item=270276]` (`2/199` on Khalith).
- **Zero-Exception Constants Across All 6 Batch O4 Outliers:**
  - **`6/6 (100%)`** ran **`Enchant Weapon - Insight [eff=8216 / sp=1299796]`** (`18.5%–27.4%` real uptime — even on an `iLvl 54.06` character in a level-39 bracer!).
  - **`6/6 (100%)`** drank **`Flask of Distilled Wisdom [item=13511 / sp=17627]`** (`100%` uptime) and real stat `Well Fed` (`4/6` `Sage's Tea [sp=1249927]`; `2/6` `Wicked Smoothie [sp=1249926]`).
  - **`5/6 (83.3%)`** ran **`Lesser Mana Oil [item=20747 / sp=25120]`** AND **`Elixir of the Mongoose [item=13452 / sp=17538]`**.
  - **`5/6 (83.3%)`** wore **ZERO pieces of T1 `Grovekeeper`** (`4/6` wore **`Feralheart Raiment` 4pc–6pc** + `Living Crown [item=252561]` + `Gift of the Elven Magi [item=13360]` + Off-Hand!), proving that **T0.5 4P (`200` mana proc) + `Insight` + Spirit/execution** crushes raw raid purple iLvl!

### Batch O4 Forensic Summary Matrix (All 6 Outlier Deep-Dives)

| Category | Player · Boss (Zone) | Rank (`HPS`) | Fight Dur vs Med | Combat iLvl vs Med | Talents | Core Gear / Trinkets / Oil / Flask | Winning Mechanical Secret |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Hyjal Long Kill** | **`Levan Doski`** · The Wild King (20m) | **`#3`** (`1,128.1`) | **`8:32`** vs `4:22` (**`1.95×`**) | `62.94` (`+0.4`) | `11/0/40` | `Feralheart 6pc`, `Elven Magi` (`Insight`+`LMO`), `Lei` (`+6 Int/+5 Spi`), `Idol of Synthesis [272429]`, `Serenity`+`Blue Dragon`, `Distilled Wisdom` | **`Regrowth R6 [9750]` (`26.7%`) outhealed `R9` (`25.8%`)** at `<7.1%` OH (saving `13.2k` mana!) + **`41× Rejuv R1 [774]` → `205` Blooms (`14.7%` HPS!)** + `4` Pots / `4` Runes. |
| **Hyjal Long + Low iLvl** | **`Lightwater Xx`** · Ala'ro (20m) | **`#10`** (`1,099.1`) | **`7:40`** vs `4:04` (**`1.89×`**) | **`59.35`** (**`-3.0`**) | `11/0/40` | **`834` Spirit!** `Embrace [12462]`, `Feralheart 4pc`, `Penelope's Rose` (`+12 Spi`), **`Mystic Mushroom [249396]`** (`iLvl 25`), `Insight`+`LMO`, `Distilled Wisdom`+`Phalanx`+`Cleric`+`Mageblood`+`Kreeg` | **Compounding `834` Spirit + `43` buffs** drove `102× Regrowth R9` (`58.9%`), `139` Blooms (`10.5%`), **`20× Swiftmend` (`2.6` CPM, `6.9%` OH)**, `14× HT R10`, and `15%` `Innervate` uptime! |
| **Hyjal Ultra-Low iLvl** | **`Sip Druid`** · Ancient of Decay (20m) | **`#47`** (`955.8`) | `1:50` vs `1:45` (`1.05×`) | **`54.06`** (**`-8.3`**) | `13/0/38` | `iLvl 39` wrists + `iLvl 45` boots + `Idol of Shifting Tides [263411]` (`iLvl 16`), `Lorespinner [18491]` (**`Insight`+`LMO`**), `Royal Seal`+`Burst`, `Distilled Wisdom` | **Pivoted to `Rejuv R10` (`44.6%`, `17.5` CPM) + `Wild Growth R3` (`30.6%`, `3.8` CPM)** + `10× Wrath R1 [5176]` for `Clearcasting` (`12.2%`) + `Insight` (`27.4%` uptime)! |
| **Hyjal Sleeper Build** | **`Zonie Noonie`** · Nythus (20m) | **`#2`** (`1,393.5`) | `2:57` vs `3:32` (`0.84×`) | `62.24` (`-0.5`) | **`17/0/34`** | `Feralheart 6pc`, `Shroud` (`+12 FR`), `Idol of Swiftness [279250]`, **`Burst of Knowledge [11832]`** (`4/200`!) + `Royal Seal`, `Insight`, `Distilled Wisdom` | **`1/5 Nature's Focus`** (via `Concentration Aura` `88.3%`) bought `Insect Swarm` + `Moonglow 3/3`; **`Burst [15646]`** fueled **`74.3%`-crit `Regrowth R9` (`50%` HPS)** + `8× Swiftmend` (`2.7` CPM)! |
| **Barrow Long Kill** | **`Gin Nea`** · Elder Tangleclaw (10m) | **`#23`** (`1,023.3`) | **`4:49`** vs `2:21` (**`2.05×`**) | `62.29` (`-0.2`) | `11/0/40` | **High Order Skyborne**, `Feralheart 6pc`, `Elven Magi` (`Insight`+`LMO`), `Idol of Rejuv [22398]`, `Serenity`+`Blue Dragon`, `Distilled Wisdom`+`Wicked Smoothie` | **Dropped `Wild Growth` to `2` casts (`2.5%`)** → pivoted to **`Rejuv R10` (`40.1%`) + `17× Swiftmend` (`3.5` CPM, `0.87%` OH!) + `10× HT R10` (`0%` OH)** + `Read Leyline [1259705]` + `2` Pots/Runes! |
| **Barrow Low iLvl** | **`Maui Druìd`** · Well of Sorrow (10m) | **`#5`** (`1,797.1`) | `3:17` vs `2:59` (`1.10×`) | **`58.44`** (**`-3.9`**) | `11/0/40` | **3pc Blue `Wildheart` + `iLvl 52` `Forest's Embrace [22272]` + `iLvl 55` pants + `iLvl 16` Idol**, `Gallowsbough [278664]` (`Insight`+`LMO`), `Serenity`+`Blue Dragon` | **Relentless `45.1` CPM ABC cadence (`69× Regrowth R9` + `48× Rejuv R10` + `16× WG R3` + `10× Swiftmend`)** at just `12.9%` Regrowth OH + `23.7%` Blue Dragon + `20.4%` Insight! |

### Why Each Outlier Archetype Beat Higher-Geared Speed Clears

1. **Marathon Kill Endurance (`1.89×–2.05×` Kill Times — `Levan Doski`, `Lightwater Xx`, `Gin Nea`):**
   - On 5–8.5 minute progression kills, sprint `Wild Growth R3` (`1,050` mana) + reckless `Regrowth R9` (`525` mana) spam runs dry around minute `3:30`. Each marathon outlier solved the mana wall through a distinct, log-proven lever:
     - **Downrank `Regrowth R6 [sp=9750]` + `Rejuv R1 [sp=774]` Bloom Engine (`Levan Doski`, `#3` Wild King, `8:32`):** Because `Regrowth R6` retains **`95%`** of `+Healing` coefficient for `220` less mana than `R9`, casting **`60× Regrowth R6` (`26.72%`, `6.91%` OH)** onto non-R9 targets saved **`13,200` mana** with zero HoT collisions! Pairing that with **`41× Rejuv R1 [sp=774]`** (`25` mana) generated **`205` `Bloom [sp=1328622]` expirations (`84.8k` healing = `14.68%` of total HPS!)** — backed by strict 2-min `4× Major Mana Potion` + `4× Demonic Rune`, `10` `Insight` procs (`19.54%`), and `6` `Blue Dragon` procs (`15.68%`).
     - **Hyper-Spirit Compounding (`Lightwater Xx`, `#10` Ala'ro, `7:40`, `iLvl 59.35`):** Wearing low-iLvl Spirit outliers — `Mystic Mushroom [item=249396]` (`iLvl 25`, `+5%` total Spirit!), `Embrace of the Wind Serpent [item=12462]` (`iLvl 55`, `+30` Spirit), `Jeweled Amulet of Cainwyn [item=1443]`, `Penelope's Rose [item=15805]` (`+12 Spirit [eff=7660]`), and `+8`/`+9`/`+5` Spirit enchants on Head/Legs/Wrists/Feet alongside `Feralheart 4pc` and a textbook 43-buff stack (`Distilled Wisdom`, `Cleric`, `Mageblood`, `Phalanx`, `Mongoose`, `Kreeg's`, `Wicked Smoothie`, `Amplify Magic [sp=10170]`) — drove **`834` buffed Spirit**, enabling `102× Regrowth R9` (`58.9%`), `139` Blooms (`10.5%`), **`20× Swiftmend` (`2.6` CPM, `6.86%` OH)**, `14× HT R10`, and `12` dispel casts (`7` Curse / `5` Poison) with zero mana collapse!
     - **10-Man `Rejuv` + On-CD `Swiftmend` Pivot (`Gin Nea`, `#23` Elder Tangleclaw, `4:49`):** When a 10-man fight doubled past median (`2.05×`), `Gin Nea` slashed `Wild Growth R3` to just **`2` casts (`2.54%`)** and leaned on `Rejuv R10` (`67` casts = `40.1%`), **`17× Swiftmend` (`3.5` CPM — once every `17.0s` at `0.87%` overheal!)**, **`10× HT R10` (`11.49%`, `0.0%` overheal!)**, and High Order Skyborne **`Read Leyline [sp=1259705]`** staggered away from `2` `Innervate` windows (`13.85%` uptime) + `2` Mana Pots / `2` Dark Runes.
2. **Low-iLvl Punching Up (`-3.9` to `-8.3` Below Median — `Sip Druid` & `Maui Druìd`):**
   - **`Sip Druid` (`#47` Ancient of Decay at `iLvl 54.06`, `-8.3` below median):** Proved that **`Enchant Weapon - Insight [eff=8216]` (`27.37%` uptime!) + `Lesser Mana Oil [item=20747]` + `Flask of Distilled Wisdom [sp=17627]` + `Elixir of the Mongoose [sp=17538]`** plus high-coefficient instant/AoE casting (`Rejuv R10` `44.6%` + `Wild Growth R3` `30.6%` + `10× Wrath R1 [sp=5176]` fishing `Clearcasting` for free `1,050`-mana WGs) lets a fresh-60 in `iLvl 39–45` quest greens heal `955.8 HPS` in Hyjal!
   - **`Maui Druìd` (`#5` World Well of Sorrow at `iLvl 58.44`, `-3.9` below median):** Wore 3pc blue `Wildheart` + `iLvl 52` `Forest's Embrace [item=22272]` + `iLvl 55` `Senior Designer's Pantaloons [item=11841]` + `iLvl 16` `Idol of Shifting Tides [item=263411]` — yet hit **`1,797.1 HPS`** purely via **`45.1` active CPM (`69× Regrowth R9` + `48× Rejuv R10` + `16× WG R3` + `10× Swiftmend`)** at just `12.89%` Regrowth overheal, anchored by `Gallowsbough [item=278664]` (`Insight` `20.35%` + `Lesser Mana Oil`) and `Blue Dragon` (`23.66%`)!
3. **Sleeper Trinket & Off-Meta Talent Split (`Zonie Noonie`, `#2` World Nythus, `1,393.5 HPS`):**
   - Equipped **`Burst of Knowledge [item=11832 / sp=15646]`** (only **`4/200 = 2.0%`** adoption on Nythus!) + `Royal Seal` (NO `Serenity Field` and NO `Blue Dragon`!) and ran an ultra-rare **`17/0/34`** split (`Genesis 5/5`, `Starlight Wrath 5/5`, `Moonglow 3/3`, `Nature's Majesty 2/2`, `Nature's Splendor 1/1`, `Insect Swarm 1/1`; trimming `Nature's Focus` down to `1/5` because Paladin `Concentration Aura [sp=19746]` covered `88.25%` of the pull!). By lining up `Burst of Knowledge`'s `-150` mana/cast window with heavy `Wild Growth R3` + `Regrowth R9` (`74.3%` crit!) + **`Idol of Swiftness [item=279250]`** (`8× Swiftmend` = `2.7` CPM), `Zonie Noonie` missed World `#1` by just `13` HPS!

### 6 Actionable Coaching Takeaways for `<Muppets>` Restoration Druids

1. **Enchant `Insight [eff=8216]` + `Lesser Mana Oil [item=20747]` BEFORE Chasing Purple Armor:** `Sip Druid` (`iLvl 54.06`, `#47` Decay) and `Maui Druìd` (`iLvl 58.44`, `#5` Well of Sorrow) prove that **`Insight` (`19%–27%` uptime) + `Lesser Mana Oil` + `Distilled Wisdom [sp=17627]` + `Elixir of the Mongoose [sp=17538]` + `Serenity Field` / `Blue Dragon`** outweigh `+4` to `+8` combat iLvls of unoptimized epics!
2. **Never Judge Resto Gear by Combat iLvl — Protect `Feralheart 4P` & Low-iLvl Spirit Gems:** `Lightwater Xx` (`iLvl 59.35`, `834` Spirit, `#10` Ala'ro at `7:40`) proved that **`Mystic Mushroom [item=249396]` (`iLvl 25`, `+5%` Spirit) + `Embrace of the Wind Serpent [item=12462]` (`iLvl 55`, `+30` Spirit) + `Feralheart 4P` (`200` mana proc)** outperform `iLvl 64+` non-Spirit pieces on 4–8 minute progression kills until you unlock **T1 `Grovekeeper` 5P**.
3. **Adopt the Two-Speed `Regrowth` Gearshift on `4:30+` Progression Kills:** On sub-3-minute kills, pump `Regrowth R9 [sp=9858]` + `Wild Growth R3 [sp=1238215]`. On **5–8 minute marathons** (`Wild King`, `Ala'ro`, `Umbrinoth`, or slow `Tangleclaw` clears), mix in **`Regrowth R6 [sp=9750]`** (`95%` coef, `-220` mana/cast!) on **non-R9 targets** and `Rejuv R1 [sp=774]` during low-damage lulls to fuel `10%–15%` `Bloom` HPS without going OOM — or pivot in 10-mans to `Rejuv R10` + on-CD `Swiftmend` (`3.5` CPM!) + `HT R10` while cutting expensive `Wild Growth` spam.
4. **Stop Sitting Idle — Raw CPM Beats Gear (`45.1` CPM = World `#5` in Blues):** `Maui Druìd` beat full-epic Druids by casting **every single GCD** (`21.1` CPM `Regrowth R9` + `14.6` CPM `Rejuv R10` + `4.9` CPM `WG R3` + `3.1` CPM `Swiftmend` = `45.1` CPM!). If a `<Muppets>` Druid is `<28` CPM on heavy rot bosses (`Well of Sorrow`, `Gloomlurker`, `Gharalis`, `Nythus`), fix GCD uptime before worrying about gear drops.
5. **Leverage Alliance Paladin `Concentration Aura [sp=19746]` to Flex `17/0/34` or `18/0/33`:** Whenever `<Muppets>` has a Holy/Prot Paladin keeping `Concentration Aura` on healer groups (`85%+` uptime) and lacks a Balance Druid, trim `Nature's Focus` to `0/5–1/5` (`17/0/34` or `18/0/33`) to bring **`Insect Swarm [sp=5570]`** (`-2%` boss melee hit on tanks!) without giving up `Wild Growth` or `Nature's Swiftness`.
6. **Don't Sleep on `Burst of Knowledge [item=11832]` or `Second Wind [item=11819]` While Farming `Blue Dragon`:** If you don't own `Darkmoon Card: Blue Dragon` yet, **`Burst of Knowledge`** (`#2` World Nythus!) on sub-3-minute burst bosses and **`Second Wind`** (`1,260` mana in Mountainous Hyjal!) are proven Top-10 bridge trinkets alongside `Serenity Field [item=272439]`, `Royal Seal of Eldre'Thalas [item=18470]`, and Alliance Hinterlands `Cleansed Vilebranch Icon [item=270276]`.

---

## 8. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

When auditing a Restoration Druid combat log on `forever.warcraftlogs.com`, check these **12 high-signal failure modes** first:

1. **Starving `Regrowth R9 [sp=9858]` (Treating Forever Like 2004 Vanilla HT/Rejuv Spam):**
   - *Red Flag:* `Regrowth R9` is `<40%` of total healing while `Healing Touch` hard-casts or `Rejuvenation` spam dominate on heavy-damage bosses (exception: `<iLvl 56` fresh-60s leaning on `Rejuv`/`WG` or `2.0×` 10-man endurance kills pivoting to `Rejuv`+`Swiftmend`).
   - *Benchmark:* Live `#1` logs derive **`57%–68%` of effective HPS from `Regrowth R9 [9858]`** (`13.5–17.6` CPM, `66%–74%` HoT crit rate).
2. **Downranked `Regrowth` HoT Collisions (`R6 [9750]` / `R7 [9856]` Cast Onto Active `R9 [9858]`):**
   - *Red Flag:* `Regrowth R6/R7` average ticks/cast is `<7.5` (out of `9.0` with `Nature's Splendor`) or combat log shows blocked HoTs / early R9 overwrites killing `Bloom [1328622]` procs.
   - *Benchmark:* Downranking `Regrowth R6 [9750]` is **elite marathon tech** on `5–8m` kills (`#3` Wild King `Levan Doski` cast `60× R6` at `6.91%` overheal, saving `13,200` mana!), but ONLY when cast strictly on non-R9 targets (`9.00 / 9.00` ticks/cast — zero rank collisions!).
3. **Suppressing `Bloom [sp=1328622]` via Early HoT Overwrites or Missing the Talent:**
   - *Red Flag:* `Bloom [1328622]` is missing (`0` heals = didn't talent `[1328621]`!) OR `<5%` of total healing because Rejuv/Regrowth are refreshed early on tanks before expiry (`<15.0s` / `<27.0s`).
   - *Benchmark:* `Bloom [1328622]` must contribute **`6.4%–14.7%` of total effective HPS** (`62–205` procs on 2.5–8.5m bosses).
4. **Holding `Swiftmend [sp=18562]` Like Vanilla (Forgetting It Doesn't Consume HoTs!):**
   - *Red Flag:* `<1.0` CPM on `Swiftmend` during high-damage fights (`0–2` casts on 3–4 minute bosses) or tank deaths while `Swiftmend` sat off CD with active HoTs on the tank.
   - *Benchmark:* `1.8–3.5` CPM (`15s` base CD → `9s` w/ T1 5P + `Idol of Swiftness`; `#23` Tangleclaw hit `3.5` CPM at `0.87%` overheal!).
5. **Missing `Enchant Weapon - Insight [eff=8216 / sp=1299796]` (Or Running `+55`/`+100` Healing Power Enchant Instead):**
   - *Red Flag:* `Insight [sp=1299796]` absent from `[BUFFS]` (or `0%` uptime).
   - *Benchmark:* **100% mandatory (`3/3` `#1` logs AND `6/6` Batch O4 outliers)** on MH/2H — expect **`18%–27%` uptime**, supercharging `Reflection`, `Innervate`, and `Bloom` simultaneously.
6. **Wasting `Clearcasting [sp=16870]` (`Omen of Clarity`) Procs on Cheap Spells or Letting Them Expire:**
   - *Red Flag:* Spending `Clearcasting` on `Rejuvenation R1 [774]`, `Abolish Poison`, `Wrath`, or letting the `15s` buff expire while mana is `<90%`.
   - *Benchmark:* Spend every `Clearcasting` on **`Wild Growth R3 [1238215]`** (`1,050` mana), **`Regrowth R9 [9858]`** (`525` mana), or **`Healing Touch R10 [9889]`** (`755` mana).
7. **Casting `Tranquility [sp=9863]` on Raid Bosses:**
   - *Red Flag:* Any `Tranquility [9863]` channel in boss combat (locks you into a weak, 20-yd party-locked channel while stopping Regrowth/Swiftmend/WG).
   - *Benchmark:* **`0` casts** across all live `#1` AND Batch O4 outlier logs.
8. **Misusing `Rejuvenation R1 [sp=774]` During Heavy Damage:**
   - *Red Flag:* High `Rejuv R1` cast counts during lethal damage windows (R1 suffers the **`10%` `+Healing` floor penalty**!) or casting R1 onto active R10 targets.
   - *Benchmark:* R1 is strictly a `25`-mana **downtime / marathon** `Bloom` + `OOC` fishing tool (`0–6` casts on short kills; up to `41` casts on `8:32` Wild King marathons solely in calm windows to trigger `100%`-Spirit Blooms!).
9. **Wrong Flask, Missing `Lesser Mana Oil`, Missing Cheap `2%` Crit Elixir, or XP-Food Fakeout:**
   - *Red Flag:*
     - Missing `Distilled Wisdom [sp=17627]` (inspect exact `sp=17627`!; `Flask of Natural Aggression [sp=1293741]` is only acceptable on sub-2m Hyjal sprints if mana is completely solved), `Greater Cleric's Elixir [sp=1250926]`, `Greater Mageblood Elixir [sp=1250948]`, `Elixir of the Phalanx [sp=1250920]`, `Kreeg's Stout Beatdown [sp=22790]`, or `Lesser Mana Oil [item=20747 / sp=25120]` (`eff=2625`).
     - Missing the `2%` Spell Crit elixir slot (`Elixir of the Mongoose [sp=17538]` / `Owl [sp=1250940]` / `Whale [sp=1250981]` / `Sages [sp=1250941]`).
     - Having ONLY `Well Fed XP Boost [sp=1243969]` without actual stat food (`Well Fed [sp=1249927]` Sage's Tea / `[sp=1249926]` Wicked Smoothie / `[sp=19710]` +12 Spirit).
10. **Late or Unused Mana Cooldowns (`Innervate [29166]`, `Major Mana Potion [17531]`, `Dark/Demonic Rune [27869/16666]`):**
    - *Red Flag:* Running OOM with `0–1` mana potions/runes on `3:30+` fights, or holding `Innervate` until `<15%` mana on `6:30+` fights (`Wild King` / `Umbrinoth`) and losing a 2nd cast! Also check High Order Skyborne logs for wasted **`Read Leyline [1259705]`** attempts overlapping `Innervate`.
11. **Low Cast Activity (`<26` CPM) / Excessive Cancel-Casting (`>5%` Cancels) / `21/0/30` NG Uptime Collapse:**
    - *Red Flag:* Idle gaps `>4.0s` between casts, cancelling `Wild Growth` / `Regrowth` repeatedly (`>5` cancels/boss), or running `21/0/30` NG/RG with `<35%` `Nature's Grace [16886]` uptime (`#1` hits `49.7%`; top 10-man rot parses push `45` CPM!).
12. **Zero Poison/Curse Dispel Ownership or Missing `Faerie Fire [9907]` (When Sole Druid Without CoR):**
    - *Red Flag:* `0` `Abolish Poison [2893]` casts on *Ancient of Decay*, *Council of Thorns*, or *Khalith* (`Ruinous Blight`); `0` `Remove Curse [2782]` on *Kathris*, *Ala'ro*, or curse trash; or `0%` `Faerie Fire [9907]` uptime on bosses when no Feral/Guardian/Balance Druid or Warlock `Curse of Recklessness [11717]` covers the `-505` Armor slot.
