# Restoration Shaman — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` (Phase 1) | **Last Updated:** `2026-12-31` *(Alliance `<Muppets>` & 180-Log Live Consumable Audit)* | **Sim Engine:** `wowsims/forever` (`commit 3fd7059`) | **Live Top-20 Meta Snapshot:** `2026-12-30` (Hyjal Summit 20m `n=260` & The Barrow Deeps 10m `n=180`)
> **Cross-Links:** [Chain Heal APL](../apls/shaman/restoration/chain_heal.apl.json) · [Mana-First R1 Riptide APL](../apls/shaman/restoration/mana_first.apl.json) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit](../bosses/hyjal-summit.md) · [The Barrow Deeps](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)
> **Sibling Shaman Specs:** [Enhancement Shaman](./shaman-enhancement.md) · [Elemental Shaman](./shaman-elemental.md)
> **Healer Peers:** [Restoration Druid](./druid-restoration.md) · [Holy Priest](./priest-holy.md) · [Discipline Priest](./priest-discipline.md) · [Holy Paladin](./paladin-holy.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

In Phase 1 of Classic+ Forever (`Patch 1.60.1`), **Restoration Shaman** is the premier **raid-utility + smart-cleave healer**, ranking **#3 of 5 healers in Hyjal Summit (20m)** (`884.8` Top-20 median / `1,043.2` `#1` average HPS — behind Resto Druid `1,175.5` and Holy Priest `1,062.8`, ahead of Holy Paladin `820.2` and Disc Priest `785.4`) and **#4 of 5 in The Barrow Deeps (10m)** (`881.6` Top-20 median / `1,037.5` `#1` average HPS — peaking at **`1,501.0` med / `1,747.5` `#1`** on *Well of Sorrow* and ranking `#3` on *Sonya Darkhallow* and *Umbrinoth*).

What makes Restoration Shaman indispensable in every speedrun and progression roster is the combination of **reworked `2.0s` `Chain Heal` + non-consuming `+50%` `Riptide` amplification**, **`2.0s` passive-buffed `Healing Wave`**, **Water Shield + `50%` Spirit mana sustain**, and **irreplaceable party totems** (`Windfury Totem`, `Grace of Air Totem`, `Strength of Earth Totem`, `Mana Tide Totem`, `Poison/Disease Cleansing Totem`, and `Tremor Totem`).

> [!CAUTION]
> **Critical Forever Clarifications — What Does NOT Exist in Patch 1.60.1:**
> 1. **NO `Earth Shield`, `Earthliving Weapon`, `Tidal Waves`, or `Ancestral Awakening`:** None of these TBC/WotLK spells exist in Classic+ Forever Phase 1 (`sim/shaman/spell_data_auto_gen.go`). *(Ignore the uncompiled legacy `_heals.go` stub in `wowsims/forever`.)*
> 2. **NO AQ20 Book Ranks in Phase 1 (`sim/core/spelldata/book_ranks.go`):** `Healing Wave R10 [sp=25357]`, `Strength of Earth Totem R5 [sp=25361]`, `Grace of Air Totem R3 [sp=25359]`, and `Flame Shock R6 [sp=29228]` are **Phase 2 AQ20 book drops unavailable in Phase 1**. Live Phase 1 maximum ranks are **`Healing Wave R9 [sp=10396]`**, **`Strength of Earth Totem R4 [sp=10442]`**, **`Grace of Air Totem R2 [sp=10627]`**, and **`Flame Shock R5 [sp=10448]`**. *(Wowhead's guide mistakenly links the Phase 2 book IDs — never flag `10396`/`10442`/`10627` as downranks!)*
> 3. **NO Vanilla Air-Totem Twisting (`Windfury` ↔ `Grace of Air`):** In Forever, `Windfury Totem [sp=10614]` is a **static 5-minute 30-yd party aura** (not a lingering 10s weapon buff), AND **`Grace of Air Totem [sp=10627]` stacks with `Windfury Totem` (`EV-0102`)**. Dropping `Grace of Air` immediately removes your own `Windfury Totem` aura — never twist! Instead, one Shaman in a melee group drops permanent `Windfury Totem` and a second Shaman (if present) drops permanent `Grace of Air Totem`.

### Core Forever Abilities, Reworked Talents & Engine-Verified Math (`wowsims/forever`)

| Mechanic / Spell | Spell ID(s) | Exact Forever Mechanics (Verified from `sim/shaman/`, DBC & `EV-*` Logs) | Critical Difference vs. 2004 Vanilla / TBC / WotLK |
| :--- | :--- | :--- | :--- |
| **Riptide** *(T7 Capstone)* | R1 `[sp=408521]` (`150`m)<br>R2 `[sp=1239242]` (`180`m)<br>**R3 `[sp=1239243]`** (`230`m) | Instant, **`8.0s` CD** (`7.0s` w/ 5pc T1 `[sp=1301713]`), `40 yd`, `15.0s` HoT (`5` ticks every `3.0s`; `0.20` `+Heal` coef/tick = **`1.00` total coef**; base tick: R1 `89`, R2 `115`, R3 `161`; ticks **can crit** — `20%–36%` in `#1` logs). **Boosts direct `Chain Heal` casts on the target by `+50%` across ALL 3 bounces** (`Effect 3 BasePoints: 50`) and **DOES NOT consume the HoT** (`riptide.go`)! Different ranks from one caster **coexist simultaneously** (`EV-0281`), though the `+50%` CH bonus does not stack. *Note:* Live `#1` logs record `5.1–5.9` hits/cast (`8–9` casts → `45–47` hits); Wowhead's outdated Rotation/Abilities tabs falsely say `25%` and `6s` CD — DBC confirms **`+50%` and `8.0s` CD**! | Brand-new Forever capstone. Unlike WotLK, **Chain Heal never consumes Riptide**, letting you pump 5–6 consecutive `+50%` Chain Heals off one 15s HoT! |
| **Chain Heal** | R1 `[sp=1064]` (`260`m)<br>**R2 `[sp=10622]`** (`315`m)<br>**R3 `[sp=10623]`** (`405`m) | `2.5s` base cast → **`2.0s` with `Purification 5/5 [sp=16178]`!** `0.714` `+Heal` coef; jumps to **3 targets** with **`0.50` bounce decay** (`100% → 50% → 25%` = `1.75×` total, or **`2.625×` when targeting a `Riptide` ally!**). Base heal: R1 `251` (`MaxLvl 45` → `85%` coef), **R2 `335` (`MaxLvl 51` → `100%` coef!)**, **R3 `490` (`MaxLvl 59` → `100%` coef)**. | `0.5s` faster cast (`2.0s` vs `2.5s` Vanilla) + `+50%` Riptide synergy + `R2` keeps full `100%` `+Healing` scaling. |
| **Healing Wave** *(Max P1: R9)* | R7 `[sp=8005]` (`340`m)<br>R8 `[sp=10395]` (`440`m)<br>**R9 `[sp=10396]`** (`560`m) | `3.0s` base cast → **`2.0s`** with `Improved Healing Wave 5/5 [16182]` (`-0.5s`) + `Purification 5/5 [16178]` (`-0.5s`)! `0.857` `+Heal` coef. Base heal: R7 `685` (`MaxLvl 45` → `85%` coef), R8 `972` (`MaxLvl 53` → `100%` coef), **R9 `1,344` (`MaxLvl 61` → `100%` coef)**. Amplified **`+25%` passively** by `Healing Way 3/3` and `+10%` by `Purification`. | `2.0s` cast (was `2.5s` Vanilla) + instant `+25%` passive `Healing Way` makes `HW R9` a `2.7k+` tank nuke (`35.2%` of `#1` Wild King HPS!). |
| **Lesser Healing Wave** | R4 `[sp=10466]` (`235`m)<br>R5 `[sp=10467]` (`305`m)<br>**R6 `[sp=10468]`** (`380`m) | `1.5s` cast, `0.429` `+Heal` coef. Base heal: R4 `426` (`MaxLvl 49` → `100%`), R5 `608` (`MaxLvl 57` → `100%`), R6 `820` (`MaxLvl 65` → `100%`). Emergency fast spot-heal (`1–3` casts/boss in `#1` logs); significantly worse HPM than `2.0s` `HW R8/R9` and `CH R2/R3`. | Unchanged core niche; eclipsed by `2.0s` `HW`/`CH` outside sub-2.0s tank triage. |
| **Water Shield** *(T3 Talent)* | Buff `[sp=408510]`<br>Mana `[sp=408511]` | Instant, **`0` mana**, `10 min` dur, **`3` globes** (**`4` globes** with `Totem of Sustaining [item=23200]`, verified `EV-0347`!). When hit by any attack/spell OR **when any of your spells/heals critically strikes**, consumes 1 globe (**`3.5s` ICD**) to restore **`2%` of Maximum Mana** (`~160–200` mana/proc raid-buffed). Mutually exclusive with `Lightning Shield`. | Huge Forever sustain engine! Turns Crit Chance + Max Mana (`Distilled Wisdom` / `Ancestral Knowledge`) directly into continuous mana regen. |
| **Purification (5/5)** | `[sp=16178]` | **`+10%` healing on ALL heals & Riptide HoT** AND **`-0.5s` cast time on BOTH `Healing Wave` AND `Chain Heal`** (`-0.1s` per rank!). | Massive Forever upgrade — Vanilla `Purification` had zero cast-time reduction! |
| **Healing Way (3/3)** | `[sp=29206]` | **Permanent passive `+8% / +17% / +25%` Healing Wave healing** (no stacking ramp required!). | Reworked from Vanilla's clunky 3-stack buff into an always-on `+25%` multiplier. |
| **Mindfulness (3/3)** & **Spirit Regen** | `[sp=1223033]` | Allows **`17% / 33% / 50%` of Spirit mana regen to continue while casting** (stacks additively with `Polished Driftwood Icon [249398]` `+8%` → **`58%`**!). Forever Spirit formula (`sim/core/mana.go`, `EV-0253`): `Spirit/4` MP/s up to `50` Spirit, then **`6.25 + Spirit/8` MP/s** above `50`, ticking every **`100ms`**. At `58%` casting regen, **`1 Spirit = 0.3625 MP5` in combat** (doubled during `Insight`!). | Brand-new Forever T2 Resto talent; makes Spirit genuinely competitive with MP5. |
| **Tidal Focus (5/5)** | `[sp=16179]` | Reduces `HW`, `LHW`, `CH`, and `Riptide` mana cost by **`-2%` to `-10%`** AND grants **`+1%` to `+5%` unified Melee & Spell Hit**. | Added `+5%` unified Hit (helps emergency `Earth Shock` interrupts / `Flame Shock`). |
| **Thundering Strikes (5/5)** *(T1 Enh!)* | `[sp=16255]` | **`+1%` to `+5%` Critical Strike Chance with ALL spells AND attacks** (`A_MOD_CRIT_PCT`, verified in `spells_auto_gen.go`!). | **HUGE Forever rework:** Vanilla was melee-only; Forever gives **+5% Heal Crit** for 5 Enh points! |
| **Ancestral Knowledge (5/5)** *(T1 Enh!)* | `[sp=17485]` | **`+2%` to `+10%` total Intellect** (`A_MOD_TOTAL_STAT_PERCENTAGE`). Scales Max Mana, Spell Crit, AND `Water Shield` `2%` mana procs! | Reworked from Vanilla's `+5%` flat mana into multiplicative `+10%` Intellect. |
| **Tidal Mastery (5/5)** & **Ancestral Healing (3/3)** | `[sp=16194]`<br>`[sp=16176]` → `[sp=16177]` | `Tidal Mastery`: **`+5%` Crit** on healing spells (incl. `Riptide` & `Chain Heal`) and Lightning spells (`+10%` total heal crit with `Thundering Strikes 5/5`!). `Ancestral Healing`: healing crits apply **`Ancestral Fortitude [sp=16177]`** (**`+8% / +17% / +25%` Armor for `15s`**) to target. | Crit double-dips into `Ancestral Fortitude` tank mitigation + `Water Shield` mana procs. |
| **Mana Tide Totem (R4)** | Summon `[sp=1325256]`<br>Tick `[sp=1325257]` | `5 min` CD, `1.0s` GCD, `60` mana, `12s` dur (`13s` DBC): pulses **`363` flat mana every `3s` (`4` ticks = `1,452` mana)** to party members within `30 yds` (`40 yds` w/ 3pc T1 `[sp=1301059]`). **Water slot** — dropping any other Water totem destroys it! | Flat `363`/tick party energize (not `%`-based like TBC). Never overwrite with Mana Spring/Poison Cleansing! |
| **Restorative Totems (5/5)** | `[sp=16187]` | **`+25%` `Mana Spring Totem [10497]`** (`10 → 12.5` mana/2s = `31.25` MP5), **`+50%` `Healing Stream Totem [10463]`** (`11 base + 0.022 Heal` × `1.5` every 2s to party), AND **`+25%` `Enamored Water Spirit [20503]`** (`33 → 41.25` mana/2s, `EV-0347`). | Key differentiator between `0/10/41` (takes 5/5) and `0/17/34` (drops to 0/5 for Ghost Wolf). |
| **Improved Ghost Wolf (2/2)** & **Totem QoL** | IGW `[sp=16262]`<br>Call `[sp=437009]`<br>Recall `[sp=36936]`<br>Drop-4 `[sp=66842]` | `Improved Ghost Wolf 2/2` (T4 Enh): **instant cast + usable indoors**! `Totemic Call [437009]` (`30s` DBC CD, `25%` base mana): teleports active totems up to `30 yds`. `Totemic Recall [36936]`: destroys totems & refunds `25%` unreduced base mana. `Call of the Elements/Ancestors/Spirits` (`66842/66843/66844`, `3.0s` cast): pre-pull drops all 4 totems at once. | Massive raid mobility & totem QoL upgrades over Vanilla. |

### Downranking Penalty Math (`sim/core/aura_helpers.go`, `EV-0243`)

Classic+ Forever enforces a linear `+Healing` coefficient penalty on low-level heal ranks:
- Full **`100%` `+Healing` coefficient** requires `MaxLevel >= casterLevel - 12` (**`MaxLevel >= 48`** at level 60). Below `48`, the rank loses `5%` coefficient per level down to a **`10%` floor** at `MaxLevel <= 28`: `share = max(0.10, min(1.0, (MaxLevel + 32 - 60) / 20))`.
- **Practical Restoration Shaman Breakpoints:**
  - **`Chain Heal R2 [10622]`** (`MaxLvl 51`): **`100%` coef** for `315` base mana (`283` w/ Tidal Focus) — **the #1 mana-saving downrank**!
  - **`Chain Heal R1 [1064]`** (`MaxLvl 45`): drops to **`85%` coef** — avoided by all `#1` logs (`0` casts!).
  - **`Riptide R1 [408521]`** (`MaxLvl 48`) & **`R2 [1239242]`** (`MaxLvl 58`): BOTH keep **`100%` coef** AND grant the full **`+50%` Chain Heal boost**!
  - **`Healing Wave R8 [10395]`** (`MaxLvl 53`): **`100%` coef** (`440` base mana vs `560` for `R9 [10396]`). **`HW R7 [8005]`** (`MaxLvl 45`) drops to `85%`; **`HW R6 [959]`** (`MaxLvl 37`) collapses to `45%` — never cast `HW <= R6`!
  - **`Lesser Healing Wave R4 [10466]`** (`MaxLvl 49`) & **`R5 [10467]`** (`MaxLvl 57`): keep **`100%` coef**.

### Alliance Race Selection (Patch 1.60.1)

- **Alliance — Dwarf** *(sole Alliance Shaman race on Classic+ Forever — `<Muppets>` raids both Dwarf Shamans and Alliance Paladins together!)*: **`Stoneform [sp=20594]`** (clears Bleeds/Poisons/Diseases + `10%` physical damage reduction for `8s` — clutch on *Tracker Stillwind*, *Ancient of Decay*, and *Khalith*) and `Artisan's Precision [sp=1259719]` (`+1%` hit — minor bonus for emergency `Earth Shock` interrupts).

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### Source Discrepancy Alert: Guide vs. Sim vs. Live Top-20 (`2026-12-30`)

> [!WARNING]
> **Critical 3-Way Divergence — DO NOT Copy the Wowsims Default Talent Preset!**
> 1. **Wowsims Forever (`presets.ts`, `commit 3fd7059`):** Defaults to **`0/0/51` (`--5533523315513151`)** — putting **0 points in Enhancement** and dumping 10 points into `Natural Grace 3/3`, `Totemic Focus 5/5`, and `Improved Reincarnation 2/2`, **forfeiting `+5%` ALL Spell Crit (`Thundering Strikes`) and `+10%` Intellect (`Ancestral Knowledge`)**!
> 2. **Live Top-20 WCL Reality (`n=440` across Hyjal & Barrow Deeps):** **`0/0/51` has `0/440 (0.0%)` adoption!** Literally ZERO Top-20 Restoration Shamans run it.
> 3. **Wowhead Guide & Live Meta Agree on `0/10/41` vs. `0/17/34`:**
>    - **`0/10/41` ("Restorative Totems")** is the overwhelming meta king — **`205/260 (78.8%)`** in Hyjal Summit, **`142/180 (78.9%)`** in Barrow Deeps, and **`22/22 (100%)` of all World `#1` parses across BOTH raids!**
>    - **`0/17/34` ("Indoor Instant Ghost Wolf")** is the clear `#2` mobility alternative (`48/260 = 18.5%` Hyjal; `31/180 = 17.2%` Barrow), peaking at **`40%` (8/20)** on *Torment of the Sayaad* and **`30%` (6/20)** on *Del'lynar Songwood* and *The Wild King*.

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype | Hyjal Summit 20m (`n=260`) | The Barrow Deeps 10m (`n=180`) | World `#1` Bosses Won | Key Strengths & Trade-Offs |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`0/10/41`** | **Deep Resto + T1 Enh Crit/Int (Meta King)** | **205 (78.8%)** | **142 (78.9%)** | **22 / 22 (100%!)** | Takes **both** `5/5 Thundering Strikes` (`+5%` heal crit) + `5/5 Ancestral Knowledge` (`+10%` Int) AND **every** throughput/totem Resto talent (`5/5 Restorative Totems`, `3/3 Healing Focus`, `3/3 Healing Way`, `3/3 Mindfulness`). |
| **`0/17/34`** | **Indoor Instant Ghost Wolf Mobility** | **48 (18.5%)** | **31 (17.2%)** | **0 / 22** | Digs 7 pts deeper into Enh (`2/2 Earth's Grasp`, `2/2 Guardian Totems`, `1/1 Shamanistic Focus`, **`2/2 Improved Ghost Wolf`**) by cutting `Restorative Totems 5/5` + `2/3 Healing Focus`. Elite speedrun/movement QoL; minor throughput/party-mana loss. |
| **`0/5/46`** | **Totemic Focus / Survivability Resto** | **5 (1.9%)** | **4 (2.2%)** | **0 / 22** | Drops either `5/5 Ancestral Knowledge` or `5/5 Thundering Strikes` to grab `Totemic Focus 5/5` (`-25%` totem mana) or `Improved Reincarnation 2/2` (`+4%` HP) + `Natural Grace 3/3` (`-15%` threat). |
| **`0/11/40`** / **`0/12/39`** / **`0/13/38`** | **Niche Flex Splits** | **2 (0.8%)** | **2 (1.1%)** *(+1 `?`)* | **0 / 22** | Trims 1–3 pts from `Restorative Totems` / `Healing Focus` for `Guardian Totems` (`-2s` Grounding CD) or `Earth's Grasp`. |
| **`0/0/51`** | **Wowsims Default Stub** | **0 (0.0%)** | **0 (0.0%)** | **0 / 22** | **AVOID!** Loses `+5%` heal crit and `+10%` Int for low-value filler points. |

### Decoded Core Talent Allocations

#### 1. `0/10/41` — Standard Raid BiS *(Verified 100% Identical Across All 3 `#1` Deep-Dives!)*
- **Enhancement (10 pts):** **`Thundering Strikes 5/5 [16255]`** (`+5%` all crit) · **`Ancestral Knowledge 5/5 [17485]`** (`+10%` Intellect).
- **Restoration (41 pts):**
  - **T1:** `Improved Healing Wave 5/5 [16182]` (`-0.5s` HW) · `Tidal Focus 5/5 [16179]` (`-10%` heal mana, `+5%` hit)
  - **T2:** `Mindfulness 3/3 [1223033]` (`50%` casting spirit regen) *(0 pts in `Natural Grace`, `Totemic Focus`, `Imp. Reincarnation`)*
  - **T3:** `Ancestral Healing 3/3 [16176]` (`+25%` target armor on crit) · `Healing Focus 3/3 [16181]` (`70%` pushback resist) · `Water Shield 1/1 [408510]`
  - **T4:** `Tidal Mastery 5/5 [16194]` (`+5%` heal crit) · `Restorative Totems 5/5 [16187]` (`+25%` Mana Spring/EWS, `+50%` Healing Stream) · `Mana Tide Totem 1/1 [16190]`
  - **T5:** `Healing Way 3/3 [29206]` (`+25%` HW) · `Nature's Swiftness 1/1 [16188]`
  - **T6:** `Purification 5/5 [16178]` (`+10%` all healing, `-0.5s` HW & CH cast time)
  - **T7:** `Riptide 1/1 [408521]`
- **Flex Swaps within `0/10/41`:** If your party is 4 physical melee (making `Mana Spring` irrelevant and `Healing Stream` minor), you may move 2–3 pts out of `Restorative Totems` into `Improved Reincarnation 2/2 [16184]` (`+4%` passive max HP for 1-shot checks like *Nythus*/*Umbrinoth*) or `Natural Grace [29187]` (`-5%` to `-15%` threat on heavy add-spawn fights).

#### 2. `0/17/34` — Indoor Instant Ghost Wolf Build *(Movement & Speedrun Variant)*
- **Enhancement (17 pts):** `Earth's Grasp 2/2 [16043]`, `Thundering Strikes 5/5 [16255]`, `Ancestral Knowledge 5/5 [17485]`, `Guardian Totems 2/2 [16258]` (`+20%` Stoneskin/Windwall, `-2s` Grounding CD), `Shamanistic Focus 1/1 [1223030]` (`-45%` Shock mana), **`Improved Ghost Wolf 2/2 [16262]`** (instant indoor Ghost Wolf!).
- **Restoration (34 pts):** Identical to `0/10/41`, minus **`Restorative Totems 5/5 → 0/5`** and **`Healing Focus 3/3 → 1/3`** (`23%` pushback resist — rely on Paladin `Concentration Aura` when available).
- **When to Swap to `0/17/34`:** Heavy-movement or fast trash-sprint encounters where instant indoor `Ghost Wolf` gets you back to planting `2.0s` `Chain Heal` casts faster — notably **Torment of the Sayaad (40% adoption)**, **Del'lynar Songwood (30%)**, **The Wild King (30%)**, **Tracker Stillwind (25%)**, **Kathris (25%)**, **Chillhowl (25%)**, and Hyjal/Barrow speedrun clears.

---

## 3. Rotation, Cooldowns & Translated Sim APL

> **Synced Sim APLs:** [`wiki/apls/shaman/restoration/chain_heal.apl.json`](../apls/shaman/restoration/chain_heal.apl.json) ("Chain Heal") · [`wiki/apls/shaman/restoration/mana_first.apl.json`](../apls/shaman/restoration/mana_first.apl.json) ("Chain Heal — Rank 1 Riptide")

### Sim APL vs. Live `#1` Forensic Discrepancy

> [!IMPORTANT]
> **4 Key Divergences Between Wowsims APLs and Real `#1` Raid Logs:**
> 1. **Riptide Rank Coexistence (`R3 + R2` or `R1` in Sim vs. Pure `R3` in Live `#1` Logs):** `chain_heal.apl.json` alternates `Riptide R3 [1239243]` and `Riptide R2 [1239242]` on the same dummy (`EV-0281`), while `mana_first.apl.json` uses `Riptide R1 [408521]` solely as a cheap `+50%` Chain Heal primer. In **all 3 live `#1` deep-dives**, Shamans cast **100% `Riptide R3 [1239243]`** (`8–9` casts, `72%–93%` uptime) — spreading R3 across priority targets for real HoT healing + CH amplification. *(Save R3+R2 double-stacking strictly for extreme single-tank rot like Nythus/Umbrinoth, and use R1 only when critically low on mana!)*
> 2. **`Chain Heal R3 [10623]` vs. Pure `Chain Heal R2 [10622]`:** Both sim APLs spam `Chain Heal R2 [10622]` exclusively. Live `#1` Shamans lead with **`Chain Heal R3 [10623]` (`43.7%–84.7%` of total healing)** and throttle down to **`Chain Heal R2 [10622]`** (`2.7%–34.1%`) dynamically to match mana budget to kill time!
> 3. **`Healing Wave R9 [10396]` Tank Pumping:** Neither sim APL casts `Healing Wave`, yet `#1` *The Wild King* (`Altys Loot`) derived **`35.17%` of total HPS from `20× Healing Wave R9`** (`2.7k` avg, `19.4%` OH) during heavy single-target/tank windows!
> 4. **Party Utility Totems Override `Healing Stream Totem`:** Both sim APLs drop `Healing Stream Totem [10463]` whenever Mana Tide isn't active. In live raids, Water slot belongs to **`Mana Spring Totem [10497]`** (healer/caster group) or **`Poison/Disease Cleansing Totem [8166/8170]`** on poison/disease bosses (*Ancient of Decay*, *Council*, *The Wild King*, *Khalith*), plus Air/Earth party buffs (`Windfury`/`Grace of Air` + `Strength of Earth`/`Tremor`).

### Live `#1` Healing & Cast Breakdown Proof (`2026-12-30`)

| Spell (`Spell ID`) | `#1` Bandalar (`Daex Caeruleus`, `125.7s`, `1,008.1 HPS`) | `#1` Council (`Xxuu Sham`, `147.7s`, `1,089.9 HPS`) | `#1` Wild King (`Altys Loot`, `160.1s`, `952.2 HPS`) | Forensic Coaching Takeaway |
| :--- | :---: | :---: | :---: | :--- |
| **`Chain Heal R3 [10623]`** | **`52.64%`** (`27` casts, `2.5k` avg, `28.7%` OH) | **`84.74%`** (`53` casts, `2.6k` avg, `23.3%` OH) | **`43.68%`** (`28` casts, `2.4k` avg, **`1.6%` OH!**) | Uncontested throughput engine (`2.0s` cast, `+50%` into Riptide targets). |
| **`Chain Heal R2 [10622]`** | **`34.09%`** (`21` casts, `2.1k` avg, `38.4%` OH) | `2.71%` (`2` casts, `2.2k` avg) | **`11.49%`** (`9` casts, `1.9k` avg, `30.9%` OH) | `100%` `+Heal` coef for `-90` base mana; seamless sustain throttle! |
| **`Healing Wave R9 [10396]`** | `2.49%` (`1` NS+HW, `3.2k`) | `1.67%` (`1` NS+HW, `2.7k`) | **`35.17%`** (`20` casts, **`2.7k` avg**, `19.4%` OH) | Dominant tank/single-target bomb (`2.0s` cast, `+25%` Healing Way!). |
| **`Riptide R3 [1239243]`** | **`7.51%`** (`8` casts, `45` hits, `92.5%` up) | **`10.12%`** (`9` casts, `46` hits, `80.3%` up) | **`9.66%`** (`8` casts, `47` hits, `72.2%` up) | Maintained near-continuously (`~3.0–3.8` CPM) as the `+50%` CH primer! |
| **`Lesser Healing Wave R6 [10468]`** | `3.28%` (`3` casts, `1.4k` avg) | `0.76%` (`1` cast, `1.2k`) | `0%` (`0` casts) | Rare emergency spot-heal (`<5%` of total healing). |
| **`Water Shield [408510]`** | `5` casts (`74.5%` up) | `4` casts (`60.9%` up) | `3` casts (`38.2%` up, `Innervate` received) | Refresh immediately on 0 globes (`0` mana); target **`>=75%` uptime**! |
| **Mana CDs & Utility** | `Mana Tide`, `Serenity`, `Second Wind`, `Mana Pot`, `Demonic Rune`, `NS` | `Mana Tide`, `Mana Spring`, `Poison Cleansing`, `GoA`, `SoE`, `Searing`, `Totemic Call`, `Mana Pot`, `Dark Rune`, `NS` | `Poison Cleansing`, `4× Cure Poison`, `Tremor`, `GoA`, `2× Mana Pot`, `Dark Rune`, `NS` | Top Shamans weave dispels, totems, and strict 2m Pot/Rune cycles without dropping cast tempo! |

### Translated Priority Order (Sim APL + Live Raid Execution)

#### Pre-Pull & Opener
1. **`-10s` to `-4s`:** Verify **`Lesser Mana Oil`** on MH/2H (30m) and **`Water Shield [sp=408510]`** (3 globes; 4 with `Totem of Sustaining`) active.
2. **`-3.5s`:** Cast **`Call of the Elements [sp=66842]`** (`3.0s` cast) to drop all 4 assigned party totems cleanly without wasting in-combat GCDs (e.g., `Strength of Earth R4 [10442]`, `Windfury R3 [10614]` or `Grace of Air R2 [10627]`, `Mana Spring R4 [10497]` or `Poison Cleansing [8166]`, and `Searing Totem [10438]` / Resistance totem).
3. **`0.0s` Pull:** Immediately cast **`Riptide R3 [sp=1239243]`** onto the Main Tank (or first melee stack anchor) so `Chain Heal` gets the **`+50%` multiplier** on cast #1 and `Ancestral Fortitude` activates early!

#### Core Combat Priority (AoE / Raid Cleave — Default Restoration Loop)
1. **Off-GCD Mana Sustenance (Exact Sim Thresholds):**
   - Drink **`Major Mana Potion [item=13444]`** at **`<60%–70%` mana** (early first pop guarantees 2–4 uses on `3–8` min fights!).
   - Use **`Dark Rune [20520]` / `Demonic Rune [12662]`** at **`<70%` mana** (independent `2m` CD — never overlap with lethal boss AoE!).
   - Fire **`Second Wind [15604]`** / **`Serenity Field [1291103]`** / **`Burst of Knowledge [15646]`** on CD during heavy spam windows (`Burst` cuts `150` off base cost *before* `Tidal Focus`, slashing `CH R3` from `364 → 229` mana for `10s`!).
2. **Refresh `Water Shield [sp=408510]` (`0` Mana, `1.5s` GCD):** Re-cast whenever all 3 (or 4) globes expire (`auraIsInactive`), ideally during movement or between AoE pulses. *(Never sit OOM at 0% Water Shield uptime!)*
3. **Drop `Mana Tide Totem R4 [sp=1325256]` at `<=55%–75%` Party Mana:** Drop as early as your healer/caster group can absorb `1,452` mana without overcapping so you get a 2nd cast on `5:15+` fights (*The Wild King*, *Sonya*, *Umbrinoth*). **CRITICAL:** Do **NOT** drop `Mana Spring`, `Healing Stream`, `Poison Cleansing`, or `Enamored Water Spirit` for `12.5s` afterward (`auraIsInactive[1325257]`)!
4. **Maintain Assigned Party Totems (`1.0s` GCD):** Keep `Windfury`/`Grace of Air`, `Strength of Earth`/`Tremor`, and `Poison/Disease Cleansing`/`Mana Spring`/`Healing Stream` active. On moving bosses (*Council*, *Ala'ro*, *Time-Lost*, *Umbrinoth*), use **`Totemic Call [sp=437009]`** (`1` GCD, `30s` CD) to relocate all 4 totems rather than spending 4 GCDs recasting them.
5. **Emergency Tank Save:** **`Nature's Swiftness [sp=16188]` (off-GCD) + `Healing Wave R9 [sp=10396]`** (instant `3.0k+` bomb, `3 min` CD) — or `NS + Chain Heal R3` onto a `Riptide` target during raid-wide collapse!
6. **Maintain `Riptide R3 [sp=1239243]` on Primary Chain Heal Anchor(s) (`8.0s` CD, `15.0s` dur):**
   - Always keep `Riptide` active on the **Main Tank** and/or **melee stack target** you bounce `Chain Heal` off — **`+50%` healing on ALL 3 jumps** without consuming the HoT!
   - *Mana-Crisis Tech (`mana_first.apl.json`):* If starving for mana on `5–8` min fights (*Umbrinoth*, *The Wild King*), downrank to **`Riptide R1 [sp=408521]`** (`135` net mana, `100%` `+Heal` coef, still gives the full **`+50%` Chain Heal boost!**).
   - *Single-Tank HoT Stack Tech (`chain_heal.apl.json`, `EV-0281`):* On extreme single-tank rot when raid AoE is quiet, you can stack **`Riptide R3 [1239243]` + `Riptide R2 [1239242]`** on the same tank (both HoTs tick concurrently!).
7. **Pump `Chain Heal` into `Riptide`-Tagged Targets (`2.0s` Cast):**
   - Use **`Chain Heal R3 [sp=10623]`** (`364` net mana) during heavy raid/melee damage and short `<2:45` kills.
   - Throttle to **`Chain Heal R2 [sp=10622]`** (`283` net mana, **`100%` `+Heal` coef!**) during moderate sustained damage or `3:30+` endurance fights to extend mana by `+28.6%` casts per bar!
   - **Target Selection Rule:** Always cast `Chain Heal` **directly onto a `Riptide`-buffed ally within `12.5 yds` of injured teammates** (melee stack or tank), NOT onto an un-Riptided ally — even if the Riptided target is at 85% HP, the **`+50%` multiplier applies to Jump #2 and Jump #3 too!**

#### Single-Target / Tank-Spike Priority (e.g., *The Wild King*, *Nythus*, *Sonya*)
1. Keep **`Riptide R3 [1239243]`** rolling on the tank (instant heal-over-time + enables instant pivot to `+50%` `Chain Heal` if melee splashes).
2. Cast **`Healing Wave R9 [sp=10396]`** (`2.0s` cast, `+25%` `Healing Way`, `504` net mana) for heavy tank hits (`2.5k–3.5k+` heals, triggers `Ancestral Fortitude` `+25%` armor on crits) — downrank to **`Healing Wave R8 [sp=10395]`** (`396` net mana, **`100%` coef**) during moderate steady tank intake.
3. Use **`Lesser Healing Wave R6 [sp=10468]`** (`1.5s` cast) ONLY when a target will die in `<2.0s` and `Nature's Swiftness` is on CD.

#### Trash & Speedrun Cleave Priority
- Pre-drop **`Magma Totem [sp=10587]`** (if mana permits) + **`Windfury Totem`** + **`Strength of Earth`**; weave **`Fire Nova [sp=408345]`** on `10s` CD during safe trash pulls for high free AoE DPS while keeping `Riptide` + `Chain Heal R2` rolling on the melee stack.
- Cast **`Totemic Recall [sp=36936]`** at the end of every trash pull before moving to prevent stray totem aggro AND refund **`25%`** of base totem mana!

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Exact Rating Conversions & Stat Priority (`Patch 1.60.1`)

Classic+ Forever uses **unified Hit, Crit, and Haste ratings** (`10` Hit = `1%`, **`14` Crit = `1%`**, **`10` Haste = `1%`** — Haste scales cast speed AND shortens GCD down to `1.0s`). Shamans gain **`15` Mana + `0.0169%` Spell Crit per Intellect** (`~59.2` Int = `1%` crit) and **`0.125` MP/s out-of-combat per Spirit above 50** (`0.3625` MP5 in-combat with `Mindfulness 3/3` + `Polished Driftwood Icon`).

**Endgame Stat Priority:**
1. **`+Healing Power`** — King of throughput AND mana efficiency (zero impact on mana burn rate; `Chain Heal` `0.714 × 1.75 × 1.5 = 1.874` effective `+Heal` coef on a 3-target Riptide bounce; `Riptide` `1.00`; `HW` `0.857 × 1.25 = 1.071`).
2. **Spell Crit Chance (`14` rating = `1%`)** — Triple-dips on Restoration Shaman: `150%` crit heals (including Riptide ticks!) + **`Water Shield` `2%` max mana procs** (`3.5s` ICD) + **`Ancestral Fortitude` `+25%` tank armor**.
3. **Haste / Cast Speed (`10` rating = `1%`)** — Speeds up `2.0s` `Chain Heal` / `Healing Wave` and reduces `1.5s` GCD (`Riptide`/`Water Shield`/`Totems`). Massive on short `<2:45` fights; balance against mana burn on `5–8` min marathons.
4. **Intellect** — Scales multiplicatively with `Ancestral Knowledge 5/5` (`+10%`) & `Blessing of Kings` (`+10%`), boosting Max Mana (and therefore `Water Shield` `2%` refund size!) + Spell Crit.
5. **Spirit ≈ MP5** — With `Mindfulness 3/3` (`50%`) + `Polished Driftwood Icon` (`+8%`), `1 Spirit = 0.3625 MP5` baseline (`~0.44+` MP5 with `Kings` + `Insight` / `Serenity Field`). Flat MP5 still wins on zero-Spirit builds; Spirit pulls ahead when stacking `Insight` + `Serenity Field` + `Kreeg's`.
6. **Stamina / Resistances** — Hit survival thresholds on *Nythus*, *Wild King*, and *Umbrinoth* (Fire Res); zero throughput value beyond staying alive. *(Hit / Spell Piercing have zero healing value.)*

### Set Bonuses: T1 (`The Spiritcaller`) vs. T0.5 (`The Five Thunders`) vs. PvP `Wartide`

| Set (`Set ID`) | Thresholds & Exact Forever Effects | Live Meta Verdict |
| :--- | :--- | :--- |
| **The Spiritcaller (T1 Resto, `2109`)** | **2pc `[1300960]`:** `+10` Spirit · **3pc `[1301059]`:** `+10 yd` Fire & Water totem radius (`30 → 40 yd`!) · **4pc `[1301093]`:** `+26` Heal / `+9` SP · **5pc `[1301713]`:** **`-1.0s` Riptide CD (`8.0s → 7.0s`)** | **GUIDE vs. REALITY:** Wowhead Phase 1 BiS equips **0pc T1** because off-pieces (`Circlet`, `Final Bloom`, `Gloomhide`, `Chaps`) carry far more raw `+Healing` (`+55`–`+86` vs T1's `+29`–`+40` + Nature Res). Use **off-piece BiS for pure HPS parses**, OR wear **3pc/5pc T1** on Nature-heavy / spread fights (*Council*, *Nythus*, *The Wild King*) where `40 yd` Mana Tide / Poison Cleansing + `7.0s` Riptide shine! |
| **The Five Thunders (T0.5, `1679`)** | **4pc `[sp=450626]` → `The Furious Storm [sp=27775]`:** `1.0 PPM` on spell casts for **`+65` Healing & SP for `10s`** (`13.4%` uptime on `#1` Council!) · 6pc/8pc utility | **Elite Pre-Raid / Early Phase 1 Bridge:** `#1` *Council of Thorns* (`Xxuu Sham`, `1,089.9` HPS!) wore **6pc `The Five Thunders`**! |
| **Premier Linkmail (Alliance PvP, `2090`)** | **2pc `[sp=467550]`:** **`+44` Healing Power** (Shoulders + Boots) | **Pre-Raid BiS 2pc** (`Premier Linkmail Pauldrons [item=274222]` + `Premier Linkmail Walkers [item=274217]`) — worn by `#1` *Bandalar* (`Daex Caeruleus`)! |

### Phase 1 Raid BiS & Pre-Raid BiS Highlights

| Slot | Phase 1 Raid BiS (Wowhead & Live `#1` Chase) | Pre-Raid BiS | Key Notes & Live `#1` Tech |
| :--- | :--- | :--- | :--- |
| **Weapon (2H)** | **`Taldramir, the Whispering Wood [266153]`** *(Legendary: `+188` Heal, `+40` Int, `+16` Spi, `720` HoT/20% flourish Wisp)*<br>**`Gallowsbough [278664]`** *(Khalith: `+184` Heal, `+32` Int, **`+21` Crit = `1.5%`!**)* | `Glowing Brightwood Staff [812]` / `Hammer of the Grand Crusader [18717]` | `#1` *Bandalar* ran **`Gallowsbough` + `+100` Heal 2H enchant (`8212`)** = `+284` Healing + `1.5%` Crit from weapon alone! |
| **Weapon (1H) + OH/Shield** | **`Matron's Call [278551]`** *(Onyxia: `+184` Heal, `+11` Spi, **`4.65 PPM` Onyxia Whelpling** Fireball DPS — `EV-0307`!)*<br>**`Fang of the Forlorn [278223]`** *(Elder Minderel: `+184` Heal, `+13` Spi, `+18` Heal in Snowy areas)*<br>**OH/Shield:** **`Evergreen Shield [279262]`** (`+23` Heal, `+14` Crit + `+1%` Crit shield enchant!) / `Lei of the Lifegiver [19312]` / `Despair's End [278405]` | `Gift of the Elven Magi [13360]` / `Lorespinner [18491]` + `Lei of the Lifegiver [19312]` / `Penelope's Rose [15805]` | `#1` *Wild King* ran **`Matron's Call` + `Lei`** (`2,201` free bonus Whelp DPS); `#1` *Council* ran **`Gift of the Elven Magi` (`Revelation`) + `Penelope's Rose`**. *(Caution: `Matron's Call` whelps can occasionally pull stray trash packs!)* |
| **Head** | `Circlet of Preserved Moments [278940]` (Del'lynar: `+86` Heal, `+26` Int) / `Hood of Twisted Renewal [278247]` | **`Living Crown [252561]`** (LW: `+73` Heal, `+18` Int, `+14` Spi) | **`Living Crown` is worn by ALL 3 `#1` Shamans!** Massive early-phase value. |
| **Neck** | `Umbrinoth's Heart [278913]` (`+40` Heal, `+10` Int, `+11` Spi) | `Animated Chain Necklace [18723]` / `Tooth of Gnarr [13141]` | `Animated Chain` worn by `#1` Bandalar & `#1` Wild King. |
| **Shoulders** | `Final Bloom Spaulders [278481]` (`+55` Heal, `+20` Int, `4` MP5) / `Spritewing Mantle [278263]` (`+31` Heal, `+26` Int, `+14` Crit) | `Premier Linkmail Pauldrons [item=274222]` (2pc) / `Mantle of Five Thunders [227011]` | `#1` Wild King wore `Spritewing Mantle` (`+1%` Crit + `26` Int). |
| **Back** | `Shroud of Vitality [278317]` (`+37` Heal, `+15` Spi) / **`Cloak of Wild Majesty [280205]`** (`+33` Heal, **`+10` Haste**) | `Hide of the Wild [18510]` / `Drape of Recovery [272413]` | `#1` Council wore **`Cloak of Wild Majesty`** (`+1%` Haste!). |
| **Chest** | `Gloomhide Chestguard [278422]` (`+68` Heal, `+21` Int, `+15` Spi, **`+14` Crit**) / `Robe of Unseen Whispers [278420]` | `Robes of the Exalted [13346]` / `Red Dragonscale Breastplate [15047]` | `Gloomhide` is undisputed raid BiS (`+68` Heal + `1%` Crit!). |
| **Wrist** | `Shackles of Lost Sisters [278505]` (`+42` Heal, `+13` Spi) / `Snowdrift Bindings [278321]` (`+18` Heal, `+19` Int, `+7` Crit) | `Loomguard Armbraces [13969]` / `Bracers of Five Thunders [227009]` | `Spiritbound Wristguards [278257]` also strong. |
| **Hands** | `Hands of the Ancestors [278947]` (`+53` Heal, `+16` Int, `+16` Spi) / `Soulwake Gauntlets [278438]` (`+24` Heal, `+14` Crit) / `Rothide Handguards [278430]` | `Hands of the Exalted Herald [12554]` / `Mender's Mail Gauntlets [252587]` | `Soulwake` (`#1` Wild King) and `Rothide` (`#1` Bandalar) add Crit/Stam. |
| **Waist** | `Belt of Restorative Gales [278272]` (`+59` Heal, `+15` Int, `+15` Spi — 0 Stam!) | `Sash of Mercy [14553]` / `Wisdom of the Timbermaw [19047]` | Swap to `Defiance Waistcord [278986]` if HP-checked. |
| **Legs** | **`Legwraps of Gathering Flame [278970]`** *(Stand-still BiS: `+44` Heal → **`+88` Heal after 5s stationary** `[sp=1309243]` + `+14` Crit!)*<br>`Chaps of Faded Reverie [278408]` (`+66` Heal, `+27` Int, `8` MP5) | `Padre's Trousers [18386]` / **`Ironfeather Leggings [252486]`** (`+38` Heal/SP, `+14` Crit) | **`Legwraps of Gathering Flame`** (worn by `#1` Wild King — `21.6%` double-proc uptime!) is an overlooked turret-fight BiS sleeper! |
| **Feet** | `Footpads of the Sisterhood [278522]` (`+48` Heal, `+16` Spi) | `Premier Linkmail Walkers [item=274217]` (2pc) / `Ogreseer Tower Boots [13282]` | `Footwraps of Serenity [278455]` strong alt. |
| **Rings** | `Astraea's Promise [278498]` (`+40` Heal, `+14` Spi) + `Warden's Signet of Resolve [275983]` (`+39` Heal, `+15` Spi) | `Fordring's Seal [16058]` + `Band of Mending [22334]` / `Blessed Band of Light [272407]` | `Votive Ring [278519]` strong raid alt. |
| **Relic (Totem)** | **`Polished Driftwood Icon [249398]`** *(Enchanting: **`+8%` casting Spirit regen** → `58%` total!)*<br>**`Totem of Sustaining [23200]`** *(Scholo: **`+1` max Water Shield charge** `3 → 4`, `EV-0347`!)* | Same (both pre-raid obtainable!) | `#1` Bandalar & `#1` Wild King ran **`Polished Driftwood Icon`**; `#1` Council ran **`Totem of Sustaining`** (fewer WS refresh GCDs during CH spam!). Alts: `Tidal Totem [272431]` (`-5%` HW mana), `Totem of Tides [22345]` (`-5%` Riptide mana). |

### Live Top-20 Trinket Adoption Table (`2026-12-30`)

> [!IMPORTANT]
> **Guide vs. Live Top-20 Biome & Trinket Reality (`n=440`):**
> 1. **Hyjal Summit (`zone=16597`) is tagged `Forest/Grassland` + `Mountainous` (`db.json` `areaTypes: [1, 2]`):**
>    - **`Second Wind [11819]` DOUBLES (`630 → 1,260` Mana!)** in Hyjal — driving **`56.5%`** Hyjal adoption.
>    - **`Cleansed Vilebranch Icon [item=270276]` TRIPLES (`+8 → +24` Heal/SP + `7` Crit Rating!)** in Hyjal — **completely omitted from Wowhead's trinket table**, yet the Hinterlands Forest trinket slot hit **`14.6%` (`38/260`)** combined leaderboard adoption in Hyjal and won **4 World `#1` Hyjal parses** (*Tracker Stillwind*, *Old Gloomlurker*, *Nythus*, *The Wild King*)!
> 2. **The Barrow Deeps (`zone=16871`) is tagged `Haunted` + `Cavernous` (`areaTypes: [7, 8]`):**
>    - `Second Wind` is **NOT doubled** here (`630` mana only), and `Cleansed Vilebranch Icon [item=270276]` drops to `+8` Heal (`1.1%` Alliance / `4.4%` combined).
>    - **`Dormant Heart of the Mountain [249473]`** (`+7` All Res + `+40` Heal for `15s` on `Healing Wave` casts) won **2 World `#1` Barrow Deeps parses** (*Well of Sorrow* `1,747.5` HPS & *Sonya Darkhallow* `794.6` HPS!), while **`Burst of Knowledge [11832]`** rose to **`15.6%`** (`#1` on *Sayaad* & *Umbrinoth*) and **`Enamored Water Spirit [20503]`** tripled to **`5.0%`**.
> 3. **Unlike Resto Druid (`58%–72%`), `Darkmoon Card: Blue Dragon [19288]` is niche (`4.6%` Hyjal / `7.2%` Barrow)** because Shamans lack `Living Spirit`/`Innervate`/`Bloom` Spirit scaling.

| Rank | Trinket (`Item ID`) | Exact Classic+ Forever Stats & Effect (`db.json` / DBC) | Biome Interaction | Hyjal 20m (`n=260`) | Barrow 10m (`n=180`) | Live Meta Verdict |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **1** | **Serenity Field `[item=272439]`** | `+21` Heal, `+7` SP; **Use (`6m`):** `+72` Spirit for `15s` `[sp=1291103]` | None | **234 (90.0%)** | **157 (87.2%)** | **Universal #1 BiS Trinket** (`125` Badges). Mandatory baseline slot in both raids! |
| **2** | **Second Wind `[item=11819]`** | `+15` Heal, `+5` SP; **Use (`15m`):** `630` Mana over `10s` `[sp=15604]` | **2× (`1,260` Mana) in Mountainous (Hyjal!)** | **147 (56.5%)** | **100 (55.6%)** | **#1 Co-Trinket in Hyjal** (`13/22` World `#1` parses across both raids!). Slightly over-kept in Barrow where it isn't doubled. |
| **3** | **Burst of Knowledge `[item=11832]`** | `+8` MP5; **Use (`6m`):** `-150` base Mana cost for `10s` `[sp=15646]` (`EV-0347`: `CH R3` `364 → 229` mana!) | None | **35 (13.5%)** | **28 (15.6%)** | **Best Barrow Deeps / Marathon Mana Active** — won `#1` on *Ancient of Decay*, *Torment of the Sayaad*, & *Umbrinoth* (`7:56`)! |
| **4** | **Royal Seal of Eldre'Thalas `[item=18471]`** | `+18` Heal, `+18` SP, **`+15` Nature Res**, `+18` SP vs Demons *(Shaman version has NO Haunted MP5!)* | None (Demon SP only) | **33 (12.7%)** | **17 (9.4%)** | Solid passive throughput + Nature Res stick (`#1` on *Del'lynar*; `30%` on *Kathris*, `25%` on *Council*). |
| **5** | **Cleansed Vilebranch Icon `[item=270276]`** | `+8` Heal/SP, **`+7` Crit Rating (`0.5%` Crit)** | **3× (`+24` Heal/SP) in Forest/Grassland (Hyjal!)** | **10 (3.8%)**<br>*(38 = 14.6% slot)* | **2 (1.1%)** | **UNDERRATED HYJAL PARSE KING!** Alliance Hinterlands reward — omitted by Wowhead, yet this Forest `+24` Heal / `+0.5%` Crit slot won **4 Hyjal `#1` parses** (*Stillwind*, *Gloomlurker*, *Nythus*, *Wild King*)! |
| **6** | **Darkmoon Card: Blue Dragon `[item=19288]`** | `3%` proc on spellcast: **`+150` Spirit for `15s`** `[sp=23688]` | None | **12 (4.6%)** | **13 (7.2%)** | Viable long-fight sustain option if stacking high Spirit + `Insight` + `Driftwood Icon`. |
| **7** | **Enamored Water Spirit `[item=20503]`** | `+4` MP5, `+15` Frost Res; **Use (`10m`):** Water Totem (`41.25` mana/2s × 12 = **`495` party mana** w/ `5/5 Restorative Totems`, `EV-0347`!) | None | **4 (1.5%)** | **9 (5.0%)** | Strong caster-party utility (`10%` on *Well*, *Khalith*, *Sonya*, *Umbrinoth*). **Warning: overwrites Water slot (`Mana Tide`/`Mana Spring`)!** |
| **8** | **Mindtap Talisman `[item=18371]`** | `+6` MP5; **Use (`7m`):** `+1,250` Mana over `10s` (`-60` Int for `2m`) `[sp=1302205]` | None | **3 (1.2%)** | **8 (4.4%)** | Barrow sustain fallback when lacking `Second Wind` / `Burst of Knowledge`. |
| **9** | **Eye of the Beast `[item=13968]`** | **`+1.0%` Spell Crit** `[sp=1318956]`; Use (`5m`): `+7%` Spell Hit `20s` | None | **8 (3.1%)** | **2 (1.1%)** | Pure Crit stick feeding `Water Shield` + `Ancestral Fortitude` (`#1` *Umbrinoth* paired w/ `Burst`!). |
| **10** | **Dormant Heart of the Mountain `[item=249473]`** | `+7` Fire/Frost/Nature/Shadow Res; **`Healing Wave` casts grant `+40` Heal for `15s`** `[sp=1249118]` | None | **0 (0.0%)** | **5 (2.8%)** | **Barrow Deeps Secret Weapon:** Won **`#1` on *Well of Sorrow* (`1,747.5` HPS!) AND `#1` on *Sonya Darkhallow* (`794.6` HPS!)**! |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Guide vs. Live `#1` Reality Check)

> [!TIP]
> **Two Massive Live `#1` Enchant Discoveries Omitted by Wowhead:**
> 1. **Haste Enchants Give SPELL HASTE in Forever DBC (`spells_auto_gen.go`):** Both **`Arcanum of Rapidity [item=18329 / ench=2543 / sp=22841]`** (Head & Legs) and **`Enchant Gloves - Minor Haste [ench=931 / sp=13928]`** (Hands) include `A_MOD_CASTING_SPEED_NOT_STACK` (**`+1%` Spell Cast Speed each!**). **`#1` Wild King (`Altys Loot`) stacked ALL THREE (`+3%` Cast Speed from Head + Legs + Hands!)**, and `#1` Bandalar ran `Minor Haste [931]` on Hands!
> 2. **Weapon Enchant Flexibility (All 3 Won World `#1` Parses!):** Wowhead pushes `Insight [8216]` for 1H and `Mighty Healing Power [8212]` for 2H. In live `#1` logs, **every single `#1` deep-dive picked a different enchant**: `#1` Bandalar ran **`Mighty Healing Power [8212]` (`+100` Heal on `Gallowsbough`)**, `#1` Wild King ran **`Healing Power [2505]` (`+55` Heal on `Matron's Call`)**, and `#1` Council ran **`Revelation [8217]` (`+100%` next non-periodic heal crit, feeding `Water Shield` + `Ancestral Fortitude`!)**. Reserve **`Insight [8216]`** for `>3:30` endurance fights (*Umbrinoth*, *Sonya*, *The Wild King*) when running high Spirit (`300+`).

| Slot | Phase 1 BiS Enchant | Enchant / Spell ID | Exact Bonus & Live `#1` Verification |
| :--- | :--- | :---: | :--- |
| **2H Weapon** | **Enchant 2H Weapon - Mighty Healing Power** *(Throughput)*<br>**Enchant Weapon - Insight** *(Marathon Spirit Sustain)* | `ench=8212` (`[sp=1248636]`)<br>`ench=8216` (`[sp=1248758→1299796]`) | `+100` Heal / `+34` SP (**`#1` Bandalar** on `Gallowsbough`!) *or* `35%` proc (`45s` ICD) → `+100%` Spirit `10s` (`EV-0229`: rolls once per cast!). |
| **1H Weapon** | **Enchant Weapon - Healing Power** *(Throughput)*<br>**Enchant Weapon - Revelation** *(Crit/Water Shield)*<br>**Enchant Weapon - Insight** *(Endurance Mana)* | `ench=2505` (`[sp=22748]`)<br>`ench=8217` (`[sp=1248806→1323418]`)<br>`ench=8216` (`[sp=1248758→1299796]`) | `+55` Heal (**`#1` Wild King** on `Matron's Call`!) · `+100%` next heal crit (**`#1` Council**, `5.6%` uptime!) · `+100%` Spirit `10s` (`~20%` uptime on long fights). |
| **Shield** | **Enchant Shield - Critical Strike** | `ench=7664` (`[sp=1220623]`) | **`+1%` All Critical Strike Chance** (BiS on `Evergreen Shield [279262]`). |
| **Off-Hand** *(non-shield)* | **Enchant Off-Hand - Wisdom** *(or Excellent Spirit)* | `ench=7661` (`[sp=1219579]`)<br>*Alt:* `ench=7660` (`[sp=1219578]`) | **`+6` Int, `+5` Spi** (`#1` Council & `#1` Wild King!) *or* `+12` Spirit (if running `Insight`). |
| **Head** | **Arcanum of Rapidity** *(Haste Parse BiS)*<br>**Arcanum of Focus** *(Throughput)* / **Lesser Arcane Amalg.** | `ench=2543` (`[sp=22841]`)<br>`ench=2544` (`[sp=22844]`) / `1509` | **`+1%` Spell & Attack Haste** (`#1` Wild King!) · `+8` Heal/SP (`#1` Bandalar) · `+8` Int (`#1` Council). |
| **Neck** | **Enchant Necklace - Healing Power** | `ench=8219` (`[sp=1249058]`) | **`+11` Healing, `+4` SP** (**3/3 `#1` Shamans!**). |
| **Shoulders** | **Chromatic Mantle of the Dawn** `[item=18182]` *(or Nature Mantle)* | `[sp=22599]` / `ench=2486` | `+5` All Resistances *(or `+5` Nature Res — `#1` Council!)*. |
| **Back** | **Enchant Cloak - Greater Resistance** | `ench=1888` (`[sp=20014]`) | `+5` All Resistances (`#1` Wild King). Alt: `Superior Defense [20015]` (`+70` Armor). |
| **Chest** | **Enchant Chest - Major Intellect** *(or Greater Stats)* | `ench=1893` (`[sp=20028]`)<br>*Alt:* `ench=1891` (`[sp=20025]`) | **`+10` Intellect** (**3/3 `#1` Shamans!** — beats Wowhead's `+4` All Stats `20025` due to `Ancestral Knowledge` + `Water Shield`!). |
| **Wrists** | **Enchant Bracer - Healing Power** *(budget: Lesser Heal)* | `ench=2566` (`[sp=23802]`)<br>*Budget:* `ench=8209` (`[sp=1248498]`) | **`+24` Healing, `+8` SP** (`#1` Council & `#1` Wild King); budget `+16` Heal (`#1` Bandalar). |
| **Hands** | **Enchant Gloves - Minor Haste** *(Haste BiS!)*<br>**Mystic Rugged Armor Kit** `[item=252487]` | `ench=931` (`[sp=13928]`)<br>`ench=8492` (`[sp=1254770]`) | **`+1%` Spell & Attack Haste** (**`#1` Bandalar & `#1` Wild King!**) · `+6` SP + `+40` Armor (`#1` Council). *(AQ40 `+35` Heal `25079` unavailable in P1!)* |
| **Legs** | **Arcanum of Rapidity** *(Haste BiS)* / **Arcanum of Focus** / **Mystic Rugged Armor Kit** | `ench=2543` / `2544` / `8492` | **`+1%` Cast Speed** (`#1` Wild King) · `+8` Heal/SP · `+6` SP / `+40` Armor (`#1` Bandalar) · `+8` Int (`#1` Council). |
| **Feet** | **Enchant Boots - Speed** *(or Mystic Rugged Armor Kit)* | `ench=8737` (`[sp=1328948]`)<br>*Alt:* `ench=8492` (`[sp=1254770]`) | **`+8%` Run Speed** (`#1` Bandalar & `#1` Council — mandatory if `0/10/41` without Ghost Wolf!) · `+6` SP (`#1` Wild King). |

### Weapon Imbues & Consumables (Cross-Checked Against Forever DBC & All 3 `#1` Buff Lists!)

> [!CAUTION]
> **Weapon Imbue Rule for Restoration Shaman:** NEVER apply `Rockbiter`, `Flametongue`, `Frostbrand`, or `Windfury Weapon` as Restoration! Temporary Shaman weapon imbues **overwrite** **`Lesser Mana Oil`** (`+10` MP5 / `+20` Heal). Always use **`Lesser Mana Oil [item=20747]`** (or `Wizard Oil [20750]` on `<90s` pure burst kills) — oils stack cleanly with permanent enchants (`Insight`, `Revelation`, `+55`/`+100` Heal)!

| Category | Phase 1 BiS Consumable | Exact Item / Buff ID | Effect & Guide vs. Sim vs. Live `#1` Notes |
| :--- | :--- | :---: | :--- |
| **Flask** | **Flask of Distilled Wisdom** *(BiS)*<br>*Sprint Alt:* **Flask of Natural Aggression** | `[item=13511]` / **`[sp=17627]`**<br>`[item=274274]` / **`[sp=1293741]`** | **`+2,000` Max Mana** (2 hrs, persists through death; **`30/180` live logs**, **3/3 `#1` Shamans!**). Also boosts every `Water Shield` globe refund by `+40` mana! *Sprint Alt:* **`Flask of Natural Aggression [item=274274 / sp=1293741]`** (`30/180` live logs) grants `+30` Stamina + **`+2%` ALL Crit (incl. Spell Crit)** inside **Mount Hyjal, Hyjal Summit & The Barrow Deeps** (Stamina-only in Onyxia's Lair; viable only on `<2m` mana-solved speedkills). *(NEVER drink `Flask of Supreme Power [item=13512 / sp=17628]` — `0` Healing Power!)* |
| **Weapon Oil** | **Lesser Mana Oil** *(BiS)*<br>*Sprint Alt:* **Wizard Oil** | `[item=20747]` / `[sp=25120]`<br>`[item=20750]` / `[sp=25121]` | **`+10` MP5 & `+20` Healing** (30 min, buffed in Forever; **`34/180` live logs**). Stacks with permanent weapon enchants. *Sprint Alt:* **`Wizard Oil [item=20750]`** (`+24` SP/Heal, `60/180` live logs) on sub-90s zero-mana kills. |
| **Crit Elixir** | **Elixir of the Mongoose** *(Live Meta!)*<br>*Alt:* **Elixir of the Owl / Whale** | `[item=13452]` / **`[sp=17538]`**<br>`[item=250337]` / `[item=250348]` | **HUGE LIVE TECH:** **ALL 3 `#1` Shamans drank `Elixir of the Mongoose [sp=17538]` (`164/180` live logs)!** In Forever DBC (`A_MOD_CRIT_PCT`), Mongoose gives **`+2%` ALL Crit (including Spell/Heal Crit!)** + `25` Agi at a fraction of the price of `Owl` (`4/180`) / `Whale` (`2/180`), whose Int/Spi conflicts with `Arcane Intellect`/`Prayer of Spirit` anyway! |
| **Healing Elixir** | **Greater Cleric's Elixir** | `[item=250333]` / `[sp=1250926]` | **`+40` Healing Power** (1 hr; `5/180` live logs) — stacks with Crit elixir & Mageblood! |
| **Mana Regen Elixir** | **Greater Mageblood Elixir** | `[item=250341]` / `[sp=1250948]` | **`+20` MP5** (1 hr; `7/180` live logs) — stacks with Cleric's & Crit elixir! |
| **Defensive Elixir** | **Elixir of the Phalanx** *(or Greater Fortitude)* | `[item=250329]` / **`[sp=1250920]`**<br>`[item=250335]` / **`[sp=1250931]`** | `+400` HP + `+500` Armor (**`68/180` live logs**, `#1` Wild King) or `+400` HP (`#1` Council). Stacks with all healing/mana/crit elixirs! |
| **Stat Food / Drink** | **Sage's Tea** *(BiS Healing)*<br>*Alt:* **Wicked Smoothie** *(Spirit)* | `[item=249870]` / **`[sp=1249927]`**<br>`[item=249876]` / `[sp=1249926]` | **`Sage's Tea [sp=1249927]` (`+44` Healing Power, `20/180` live logs) — 3/3 `#1` Shamans!** (`Wicked Smoothie [1249926]` `4/180`.) *Audit Rule:* Always verify exact `sp=1249927`/`1249926` — **`Well Fed XP Boost [sp=1243969]` grants 0 stats!** |
| **Alcohol & Blasted Lands** | **Kreeg's Stout Beatdown** *(or Rumsey Rum)* + **Gizzard Gum** *(or Cerebral Cortex)* | `[item=18284]` (`[sp=22790]`) / `[item=21151]` (`[sp=25804]`)<br>`[item=8424]` (`[sp=10693]`) | **`Kreeg's` (`13/180` live logs):** `+25` Spirit / `-5` Int (or **`Rumsey Rum Black Label [sp=25804]`**, `+15` Stamina, `53/180` live logs) + `+25` Spirit (`Gizzard Gum`) or `+25` Int (`Cerebral Cortex [item=8423 / sp=10692]`, `4/180`). Both stack with everything! |
| **Combat Mana** | **Major Mana Potion** + **Dark / Demonic Rune** | `[item=13444]` (`[sp=17531]`)<br>`[item=20520]` (`[sp=27869]`) / `[item=12662]` (`[sp=16666]`) | **3/3 `#1` Shamans pop BOTH** on independent `2 min` CDs (**`69/180` Major Mana / `42/180` Dark Rune / `25/180` Demonic Rune** live logs)! |
| **Engineering Utility** | `SAF-T Teleport [260830]` · `Ultralight Goblin Glider [260825]` · `Masterwork Target Dummy [16023]` · `Goblin Sapper Charge [10646]` | — | `SAF-T Teleport` (5m CD blink, **no Engineering required!**) gets `0/10/41` Shamans back to casting fast on heavy-movement bosses. |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### A. Hyjal Summit (20-Man) — All 13 Bosses (`2026-12-30` Live Meta)

*Zone Biome Tags: **`Forest/Grassland` + `Mountainous`** → `Second Wind` DOUBLES (`1,260` Mana), `Cleansed Vilebranch Icon [item=270276]` TRIPLES (`+24` Heal/SP + `0.5%` Crit).*

| # | Boss (`ID`) | `#1` HPS (`Player`) | Top-20 Med | Med Dur | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3 / 20`) | Restoration Shaman Fight-Specific Tips, Totems & Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | **1,007.8** (`Daex Caeruleus`) | `922.7` | `2:11` | `0/10/41` (17)<br>`0/17/34` (3) | `Serenity` (19)<br>`Second Wind` (13)<br>`Burst` (3) / `Royal Seal` (2) | **#1 Deep-Dive Blueprint (`125.7s`):** Pure cleave showcase — `CH R3` (`52.6%`, 27 casts) + `CH R2` (`34.1%`, 21 casts) + `Riptide R3` (`7.5%`, `92.5%` up!) + `3× LHW` + `1× NS+HW`. Anchor `Riptide` on the tank/melee Treant-cleave stack and turret `Chain Heal` nonstop. |
| 2 | **Ancient of Decay** (`3344`) | **912.0** (`Zhydyn Vex`) | `765.8` | `1:30` | `0/10/41` (14)<br>`0/17/34` (4) | `Serenity` (18)<br>`Second Wind` (8)<br>`Burst` / `Royal Seal` (4) | Short `1:30` Nature/Poison sprint (`#1` ran `Burst of Knowledge` + `Serenity`!). **Drop `Poison Cleansing Totem [8166]`** pre-pull in melee group (auto-cleanses spores/decay!) + `Nature Resistance Totem [10601]` if assigned; burn mana hard with `CH R3`. |
| 3 | **Time-Lost Battalion** (`3339`) | **1,096.3** (`Pseck One`) | `853.5` | `2:32` | `0/10/41` (19)<br>`0/17/34` (1) | `Serenity` (17)<br>`Second Wind` (15)<br>`Royal Seal` (4) | Multi-wave add & mini-boss cleave (`Phasic Rend` spikes). Pre-`Riptide` both tanks, use **`Totemic Call [437009]`** when waves reposition, and keep `NS + HW R9` primed for sudden tank 2-taps. |
| 4 | **Sylvestris & Stormwraith** (`3340`) | **1,066.3** (`Altys Loot`) | `834.0` | `2:28` | `0/10/41` (16)<br>`0/17/34` (4) | `Serenity` (16)<br>`Second Wind` (10)<br>`Burst` (4) | Dual-boss fight with heavy `Ruination` movement (`20%` take `0/17/34` Ghost Wolf!). Refresh `Water Shield` and toss `Riptide R3` while dodging, then plant for `2.0s` `CH R3` bounces on stacked melee/tanks. |
| 5 | **Priestess of the Eclipse** (`3341`) | **1,030.6** (`Pseck One`) | `870.5` | `1:56` | `0/10/41` (18)<br>`0/17/34` (2) | `Serenity` (19)<br>`Second Wind` (12)<br>`Burst` (4) | Fast `1:56` raid burst (`Lunar Mark` + `Lunar Cascade`). Immediately `Riptide` `Lunar Mark` victims and bounce `CH R3` into their clump; spend 100% of mana aggressively with `Mana Tide` at ~70% mana. |
| 6 | **The Restoration of Ala'ro** (`3342`) | **1,164.7** (`Text Offender`) | **`1,027.8`** | `2:55` | `0/10/41` (15)<br>`0/17/34` (4) | **`Serenity` (20 — 100%!)**<br>`Second Wind` (12)<br>`Burst` (4) | **Highest Hyjal Shaman Median (`1,027.8`!) & `#1` Max (`1,164.7`!)** — escort/NPC-heal + waves. Keep **`Riptide R3`** rolling on **Ala'ro** (or tank) and pump **`Healing Wave R9 [10396]`** (`+25%` Healing Way!) during heavy single-target NPC/Huntress `Lunar Rage` spikes, pivoting to `CH R3` when melee/Ala'ro clump! |
| 7 | **Tracker Stillwind** (`3343`) | **1,078.5** (`Altys Loot`) | `943.4` | `2:21` | `0/10/41` (15)<br>**`0/17/34` (5 — 25%!)** | `Serenity` (19)<br>`Second Wind` (15)<br>`Burst` (2) / `Vilebranch Icon` | High movement + traps/bleeds (`25%` take `0/17/34` Ghost Wolf; `#1` ran the Forest `+24` Heal/`0.5%` Crit trinket slot — Alliance: **`Cleansed Vilebranch Icon [item=270276]`**!). Dwarf Shamans: save `Stoneform` to wipe lethal bleeds; bounce `CH R3` off Riptided melee stacks. |
| 8 | **Old Gloomlurker** (`3338`) | **1,142.5** (`Makey Makey`) | **`1,014.3`** | `1:58` | `0/10/41` (15)<br>`0/17/34` (4) | `Serenity` (19)<br>`Second Wind` (10)<br>`Vilebranch Icon` / `Royal Seal` (2) | **#2 Highest Hyjal HPS (`1,014.3` med / `1,142.5` `#1`!)** — non-stop `1:58` melee/raid rot. Stack **`Cleansed Vilebranch Icon [item=270276]`** + **`Serenity Field`** (matches `#1`'s Forest trinket slot!), lock in `Riptide R3` → relentless `CH R3` spam, and pop `Mana Tide` + `Pot/Rune` early! |
| 9 | **Gharalis the Abyssal** (`3345`) | **1,004.7** (`Mael Thunderkirk`) | `874.1` | `2:16` | `0/10/41` (15)<br>`0/17/34` (4) | `Serenity` (17)<br>`Second Wind` (9)<br>`Burst` (3) | Heavy multi-target water/frost splash + **Fear** — **maintain `Tremor Totem [sp=8143]`** (`100%` uptime in your group!) and `Frost Resistance Totem [10479]` if raid-assigned; weave `CH R3` into stacked groups. |
| 10 | **Kathris the Haunted** (`3346`) | **924.1** (`Large Oilrig`) | `794.5` | `2:32` | `0/10/41` (15)<br>**`0/17/34` (5 — 25%!)** | **`Serenity` (20 — 100%!)**<br>`Second Wind` (10)<br>`Royal Seal` (6) | Heavy movement (`Soul Tether`) + Fear/Shadow pressure (`25%` run `0/17/34` Ghost Wolf!). Drop **`Tremor Totem [8143]`** for fear pulses, refresh `Water Shield` + `Riptide` while moving tethers, and use `Totemic Call` on repositions. |
| 11 | **Council of Thorns** (`3347`) | **1,089.9** (`Xxuu Sham`) | `988.3` | `3:28` | `0/10/41` (17)<br>`0/17/34` (3) | `Serenity` (16)<br>`Second Wind` (8)<br>`Royal Seal` (5) | **#1 Deep-Dive Blueprint (`147.7s`):** **84.7% `CH R3` (`53` casts, `21.5` CPM!)** + `10.1%` `Riptide R3` (`9` casts, `80.3%` up) + `Totem of Sustaining` (4-charge WS) + `6pc Five Thunders` + **`Poison Cleansing Totem [8166]`** + `Totemic Call`! Keep melee group's poisons cleared without losing CH cadence. |
| 12 | **Nythus the Dreambound** (`3348`) | **1,092.2** (`Altys Loot`) | `897.4` | `3:05` | `0/10/41` (15)<br>`0/17/34` (3)<br>`0/5/46` (2) | `Serenity` (16)<br>`Second Wind` (14)<br>`Burst` (3) / `Vilebranch Icon` | Lethal tank + raid spike combo (`Breath of Decay` `6.4k+` + **`Crushing Brambles`** `1.5k/1.5s` for `9s`!). Pre-cast **`Healing Wave R9 [10396]`** into Breath (keeping `Ancestral Fortitude` `+25%` armor up!), immediately **`Riptide` + `HW R9` / `NS+HW`** on Bramble victims, and throttle `CH R2` between bursts. |
| 13 | **The Wild King** (`3349`) | **952.4** (`Altys Loot`) | `716.0` | `3:15` | `0/10/41` (14)<br>**`0/17/34` (6 — 30%!)** | `Serenity` (18)<br>`Second Wind` (11)<br>`Burst` (4) / `Vilebranch Icon` (2) | **#1 Deep-Dive Blueprint (`160.1s`):** **30% run `0/17/34` Ghost Wolf!** Hybrid split: **`CH R3` (`43.7%`, `1.6%` OH!) + `HW R9` (`35.2%`, `20` casts!) + `CH R2` (`11.5%`) + `Riptide R3` (`9.7%`)** + **`Tremor Totem [8143]`** (for `Dreadful Screech` fear!) + **`Poison Cleansing Totem` + `Cure Poison`** + `Legwraps of Gathering Flame` + `3%` Haste enchants! |

### B. The Barrow Deeps (10-Man) — All 9 Bosses (`2026-12-30` Live Meta)

*Zone Biome Tags: **`Haunted` + `Cavernous`** → `Second Wind` is NOT doubled (`630` Mana only), `Cleansed Vilebranch Icon [item=270276]` is NOT tripled (`+8` Heal only) → `Burst of Knowledge`, `Enamored Water Spirit`, `Mindtap Talisman`, and `Dormant Heart of the Mountain` rise sharply!*

| # | Boss (`ID`) | `#1` HPS (`Player`) | Top-20 Med | Med Dur | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3 / 20`) | Restoration Shaman Fight-Specific Tips, Totems & Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **`1,747.5`** (`Dasani Clearwater`) | **`1,501.0`** | `3:27` | `0/10/41` (18)<br>`0/17/34` (2) | `Serenity` (14)<br>`Second Wind` (9)<br>`Burst` (4) / `Dormant Heart` (**#1!**) | **Highest Resto Shaman HPS Boss in Phase 1 (`1,501.0` med / `1,747.5` `#1`, ranking `#3` healer!)**. Non-stop 10m raid AoE — `Chain Heal` hits `30%` of the raid per cast! **`#1` ran `Dormant Heart of the Mountain [249473]`** (weaving `HW` every `15s` for `+40` Heal buff!) + `Serenity Field`. |
| 2 | **Khalith the Dreadspinner** (`3489`) | **1,106.2** (`Limpbizkit Enjoyer`) | `781.2` | `2:33` | `0/10/41` (17)<br>`0/17/34` (2) | `Serenity` (16)<br>`Second Wind` (9)<br>`Royal Seal` (4) | Dual-target (`Khalith` + `Arrax`) + **`Coiled Gallows`** + **`Ruinous Blight` (deadly Poison!)**. **Drop `Poison Cleansing Totem [8166]` immediately** AND weave **`Cure Poison [526]`** onto off-party targets! Pre-cast `HW R9` on Gallows drop victims; stay spread so Chain Heal still bounces to melee. |
| 3 | **Amethrax** (`3484`) | **959.0** (`Andreas Gabbaheal`) | `827.7` | `2:14` | `0/10/41` (17)<br>`0/17/34` (2) | `Serenity` (17)<br>`Second Wind` (15)<br>`Burst` (3) | Fast `2:14` sustained solo-tank + raid cleave. Anchor `Riptide R3` on MT (for `Ancestral Fortitude` + `+50%` CH bounce into melee) and pump `CH R3` + `HW R9` on tank spikes. |
| 4 | **Elder Tangleclaw** (`3486`) | **904.0** (`Pey Day`) | `788.4` | `2:13` | `0/10/41` (16)<br>`0/17/34` (3) | **`Serenity` (20 — 100%!)**<br>`Second Wind` (11)<br>`Burst` (5) | `Raging Rumbler` AoE add waves (`~1:04` & `~1:40`). Pre-cast `Riptide R3` on melee/tank right before each Rumbler wave lands, pop `Burst of Knowledge` (`25%` adoption!), and chain `CH R3` through the melee stack. |
| 5 | **Chillhowl** (`3491`) | **1,019.1** (`Andreas Gabbaheal`) | `809.4` | `1:39` | `0/10/41` (14)<br>**`0/17/34` (5 — 25%!)** | `Serenity` (19)<br>`Second Wind` (12)<br>`Blue Dragon` (3) | Fastest Barrow burst (`1:39`) with heavy Frost AoE (`25%` run `0/17/34` Ghost Wolf!). **Drop `Frost Resistance Totem [sp=10479]`** (Fire slot — huge raid DR!), burn 100% of your mana on `CH R3` + `Riptide R3`, and pop `Mana Tide` at ~75% mana. |
| 6 | **Torment of the Sayaad** (`3485`) | **1,115.7** (`Doney Doney`) | `1,005.3` | `2:00` | `0/10/41` (12)<br>**`0/17/34` (8 — 40%!)** | `Serenity` (18)<br>`Second Wind` (14)<br>`Burst` (**#1!** 2) | **Peak `0/17/34` Ghost Wolf Boss (`40%` adoption!)** & `#2` highest Barrow HPS (`1,005.3` med!). **Maintain `Tremor Totem [8143]`** against Charm/Seduce/Fear, use `Grounding Totem [8177]` on nasty casts, and pump `Burst` + `CH R3` through heavy 10m AoE. |
| 7 | **Del'lynar Songwood** (`3487`) | **763.8** (`Slim Static`) | `680.7` | `2:57` | `0/10/41` (14)<br>**`0/17/34` (6 — 30%!)** | `Serenity` (18)<br>`Second Wind` (9)<br>`Royal Seal` (**#1!** 5) | Heavy wave movement (`Inexorable Advance`) → **`30%` run `0/17/34` Ghost Wolf!** Toss `Riptide R3` and refresh `Water Shield` while sidestepping waves, use `Totemic Call` if party shifts, and throttle `CH R2` between bursts. |
| 8 | **Sonya Darkhallow** (`3490`) | **794.6** (`Angie Stone`) | `726.2` | `4:40` | **`0/10/41` (19 — 95%!)** | `Serenity` (17)<br>`Second Wind` (11)<br>`Burst` (4) / `Dormant Heart` (**#1!**) | **Shaman ranks `#3` healer (`726.2` med, beating Holy Paladin!)** on this `4:40` multi-phase tank-buster (`Forceful Kick → Shadow Strike` + `Effigy` LoS). **`#1` ran `Dormant Heart of the Mountain [249473]`** (`+40` Heal on `HW` casts!) + `Second Wind` — pre-cast **`HW R9 [10396]`** into `Shadow Strike` to keep `Ancestral Fortitude` up, respect Effigy LoS, and cycle `2×` Mana Pot + `2×` Dark Rune! |
| 9 | **Umbrinoth** (`3488`) | **927.4** (`Lightwater Zz`) | `814.3` | **`7:56`** | `0/10/41` (15)<br>`0/17/34` (3) | `Serenity` (18)<br>`Second Wind` (10)<br>`Burst` (**#1!**) / `EWS` (2) | **Phase 1 Ultimate 8-Min Endurance Check (`7:56` med — Shaman ranks `#3` healer!)**. **Mandatory `Fire Resistance Totem [sp=10538]`** (occupies Water slot — coordinate with `Mana Tide` and `Enamored Water Spirit` so you don't drop Fire Res permanently during big breaths!). Pop **`Mana Tide` `<2:00`** for **2 full casts**, drink **`4× Major Mana Pot` + `4× Dark/Demonic Rune`** on strict `2m` CD, throttle to **`CH R2 [10622]` + `HW R8 [10395]`** (and `Riptide R1 [408521]` if low mana!), and equip Fire Res swaps as needed. |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

When auditing a Restoration Shaman combat log on `forever.warcraftlogs.com`, inspect these **11 high-signal failure modes** first:

1. **Starving `Riptide` or Casting `Chain Heal` Into Non-Riptided Targets:**
   - *Red Flag:* `Riptide R3 [1239243]` casts `<2.5` CPM (`<60%` target uptime) OR `Chain Heal` primary targets rarely match the active `Riptide` target.
   - *Benchmark:* `Riptide` grants **`+50%` healing across ALL 3 Chain Heal jumps** without being consumed! All `#1` logs hold **`72%–93%` Riptide uptime** (`3.0–3.8` CPM) as their primary CH anchor.
2. **Low `Water Shield [sp=408510]` Uptime (`<70%`) or Zero Refreshes:**
   - *Red Flag:* `Water Shield` drops after 3 crits/hits and stays off for `30–90s`, forfeiting `160–200` mana every `3.5s` ICD.
   - *Benchmark:* Refresh immediately (`0` mana!) — target **`75%+` uptime** (equip `Totem of Sustaining [23200]` for a 4th charge if struggling to weave refreshes!).
3. **Destroying `Mana Tide Totem [sp=1325256]` Early With Another Water Totem:**
   - *Red Flag:* Dropping `Mana Spring [10497]`, `Healing Stream [10463]`, `Poison Cleansing [8166]`, `Fire Resistance [10538]`, or `Enamored Water Spirit [20503]` within `12.5s` of dropping `Mana Tide Totem` (check `0.01s` timestamps — `Mana Tide [1325257]` ticks `<4` times!).
   - *Benchmark:* Always let all **4 ticks (`1,452` party mana)** finish before touching the Water slot; drop `Mana Tide` early enough on `5:15+` bosses (*Wild King*, *Sonya*, *Umbrinoth*) to get **2 casts**.
4. **Wrong Talent Build (`0/0/51` Sim Preset or Skipping `Thundering Strikes 5/5` / `Ancestral Knowledge 5/5`):**
   - *Red Flag:* Running `0/0/51` (Wowsims default!) or spending `<10` points in Enhancement without taking `Thundering Strikes 5/5 [16255]` (`+5%` ALL spell crit!) and `Ancestral Knowledge 5/5 [17485]` (`+10%` Intellect!).
   - *Benchmark:* **`0/10/41`** (`78.9%` of Top-20, `22/22` `#1`s) or **`0/17/34`** (`18.0%`, indoor instant Ghost Wolf).
5. **Bad Downranking (`Chain Heal R1 [1064]` or `Healing Wave <= R7 [8005]` Spam) OR Never Using `Chain Heal R2 [10622]` When OOM:**
   - *Red Flag:* Casting `CH R1 [1064]` (`85%` coef penalty — `0` casts in all `#1` logs!) or `HW R6/R7` (`45%`/`85%` coef penalty) during heavy healing; conversely, going OOM at `2:30` spamming `100%` `CH R3 [10623]` with `0` `CH R2 [10622]` (`100%` coef for `-90` base mana!).
   - *Note:* **NEVER** flag `Healing Wave R9 [10396]`, `Strength of Earth R4 [10442]`, or `Grace of Air R2 [10627]` as downranks — R10/R5/R3 are unavailable Phase 2 AQ20 book ranks!
6. **Over-Casting `Lesser Healing Wave [10468]` Instead of `2.0s` `Healing Wave R8/R9` or `Chain Heal`:**
   - *Red Flag:* `Lesser Healing Wave` exceeds **`>15%`** of total healing on sustained bosses (horrible HPM compared to `2.0s` `HW R8/R9` with `+25%` `Healing Way` and `2.0s` `CH R2/R3`).
   - *Benchmark:* `#1` logs keep `LHW` at **`0%–3.3%`** (`0–3` emergency casts/boss).
7. **Attempted Vanilla Air-Totem Twisting OR Dropped Party Utility Totems:**
   - *Red Flag:* Alternating `Windfury Totem [10614]` and `Grace of Air Totem [10627]` every 10s (in Forever, WF is a static aura with no lingering buff — twisting **destroys** WF uptime and wastes `250` mana/GCD!), OR missing `Tremor Totem [8143]` on fear bosses (*Gharalis*, *Kathris*, *Wild King*, *Sayaad*), `Poison Cleansing Totem [8166]` on poison bosses (*Decay*, *Council*, *Wild King*, *Khalith*), `Frost Res` on *Chillhowl*, or `Fire Res` on *Umbrinoth*.
8. **Using Shaman Weapon Imbues (`Flametongue`/`Rockbiter`/`WF`) Over `Lesser Mana Oil`:**
   - *Red Flag:* Missing `Lesser Mana Oil` on weapon (`+10` MP5 / `+20` Heal) or accidentally running a DPS weapon imbue as Restoration.
9. **Wrong Flask, Missing Cheap `2%` Crit Elixir (`Mongoose`), or XP-Food Fakeout:**
   - *Red Flag:*
     - Missing `Distilled Wisdom [sp=17627]` (or accidentally drinking `Supreme Power [sp=17628]` — `0` Healing Power!).
     - Missing the `+2%` Spell Crit elixir slot (`Elixir of the Mongoose [sp=17538]` — used by 3/3 `#1` Shamans! — or `Elixir of Sages`/`Owl`/`Whale`), `Greater Cleric's [1250926]`, `Greater Mageblood [1250948]`, or `Kreeg's Stout Beatdown [22790]`.
     - Having ONLY `Well Fed XP Boost [sp=1243969]` without stat food (`Well Fed [sp=1249927]` Sage's Tea `+44` Heal or `[sp=1249926]` Wicked Smoothie `+20` Spi).
10. **Late or Unused Mana Consumables & `Nature's Swiftness [sp=16188]` Neglect:**
    - *Red Flag:* Running OOM with `0` `Dark/Demonic Runes [27869/16666]` or waiting until `<15%` mana to pop `Major Mana Potion [17531]` (forfeiting a 2nd–4th cycle on `3–8` min fights); or letting tanks die while `Nature's Swiftness [16188]` sits unused all fight.
11. **Biome-Mismatched Trinkets & Low Cast Tempo (`<24` CPM):**
    - *Red Flag:* Wearing **`Cleansed Vilebranch Icon [item=270276]`** (`+8` Heal only!) in Haunted **Barrow Deeps** instead of `Burst of Knowledge` / `Dormant Heart` / `Enamored Water Spirit` / `Mindtap`, OR skipping `Second Wind` (`1,260` Mana!) / **`Cleansed Vilebranch Icon [item=270276]`** (`+24` Heal + `0.5%` Crit!) in Forest/Mountainous **Hyjal Summit**; or excessive idle gaps (`<24` total CPM vs. `#1` Shamans at `30–36+` effective CPM).
