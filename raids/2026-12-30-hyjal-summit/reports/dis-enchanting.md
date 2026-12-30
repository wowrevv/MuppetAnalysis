# Dis Enchanting — Affliction Warlock Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` (Hyjal Summit 13/13 — Zone 3002, 2026-12-30) | **Spec:** Affliction `35/11/5` (dual-specced Demonology Tank for `F43` Council of Thorns) | **Item Level:** `57` (`F1`–`F24`) → `56` (`F46`) | **Overall Boss DPS:** `605.6` (`1,198,782` dmg across `33m 00s`, **56.2 avg parse**, best **85**) | **Overall Trash DPS:** `427.5` (`501,204` dmg across `19m 32s` / 25 pulls) | **Deaths:** `0` | **Mirror Benchmark:** Lockbron James (`35/11/5` Affliction, ilvl `62` — `885.7` Boss DPS / `792.0` Trash DPS)

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

> **Methodology Note on Channel-Aware GCD Efficiency:** Naive inter-cast gap scanners flag active 6.0s `Wrack [1316697]` and 15.0s `Hellfire [11684]` channels as "dead time." Every efficiency and dead-gap metric below is computed directly from millisecond `casts_events` timestamps **after properly accounting for active channel windows (`Wrack` up to 6.00s, `Hellfire`/`Drain Soul` up to 15.00s) and hard-cast durations (`B`→`C`)**. True Dead-GCD (`>2.5s`) counts only genuine idle time *after* the previous GCD, cast, or channel ended. Because `F43` Council of Thorns saw Dis Enchanting dual-spec Demonology to Warlock-tank Lady Starsong, both overall and 12-boss Affliction-only averages are tracked.

| Fight | Boss / Scope | Dur | DPS | Mirror DPS (Lockbron) | Diff vs Mirror | WCL Parse % | Warlock Rank | `#1` Zone 3002 DPS | WCL Active % | True Busy % (Channel-Aware) | True Dead Gaps `>2.5s` (s) | Deaths | Fight-Specific Forensic Headline |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: | :---: | :--- |
| **F1** | Bandalar, Summit Guardian | 1:56.5 | **976.0** | 1,353.3 | `-377.3` | **85** | 2/2 | `1,471.5` (Gaudi Ftd) | 97.81% | **98.2%** | `0.00s` (0) | 0 | Best parse! Pre-summoned Infernal (`141.4 DPS`), 0 dead gaps; bled `-377 DPS` to 0 enchants, `Restore Mana` instead of MSP, 7 Life Taps & opener tap `+00:05.98`. |
| **F7** | Ancient of Decay | 1:13.7 | **780.3** | 981.6 | `-201.3` | **81** | 2/2 | — | 96.78% | **97.5%** | `0.00s` (0) | 0 | Strong single-target (`4.09` Wrack ticks/cast, 0 dead gaps, highest normalized Shadow ticks of raid); missed `Major Spellblasting Potion` (0) & dropped 2 Nightfall procs. |
| **F9** | Time-Lost Battalion | 2:29.3 | **514.4** | 687.4 | `-173.0` | **37** | 2/2 | — | 91.32% | **99.1%** | `0.00s` (0) | 0 | **Crash #3:** 99.1% busy, yet **13 Life Taps (`19.5s`, 5 double-chains + tap `1.68s` pre-death)**, 0 MSP despite CD ready, 5 CoEs on adds (none on Basaltus/Astraea), `82.3%` BoA. |
| **F14** | Sylvestris and Stormwraith | 2:28.3 | **735.9** | 956.9 | `-221.0` | **63** | 2/2 | — | 98.12% | **99.0%** | `0.00s` (0) | 0 | Clean 99.0% uptime + `Bane of Doom` (`80.9%`, `72.4 DPS`) + Dark Rune; delayed `CoE` (`+00:04.95`) & `MSP` (`+00:07.26`), 8/20 Wracks clipped `<3s`, 2 Nightfall procs dropped. |
| **F20** | Priestess of the Eclipse | 1:35.7 | **588.6** | 769.8 | `-181.2` | **45** | 2/2 | — | 96.92% | **95.9%** | `2.59s` (1) | 0 | Solid DoT uptimes (`93.7%/95.2%/92.4%`) & `4.00` Wrack ticks/cast; delayed `MSP` to `+00:18.37`, 6 Life Taps (`16.2%` GCDs), `2.59s` gap at `+01:13.97` during Collapsing Star. |
| **F24** | The Restoration of Ala'ro | 3:44.1 | **360.7** | 575.3 | `-214.6` | **12** | 2/2 | — | 98.24% | **96.3%** | `2.81s` (1) | 0 | **Crash #1 (12%):** 38 casts into shielded/reduced `Elder Minderel` (`Death Coil` hit for `8`!), **17 CoEs + 22 Life Taps**, `33.4%` BoA, 0 MSP, 3 clipped Hellfires (**5 ticks = `5.7 DPS`**). |
| **F27** | Tracker Stillwind | 2:10.9 | **655.0** | 812.9 | `-157.9` | **56** | 2/2 | — | 97.35% | **95.2%** | `3.28s` (1) | 0 | `3.84` Wrack ticks/cast & 4/4 Nightfall conv; `3.28s` idle at `+01:36.15` dodging Freezing Traps (not trapped), delayed `MSP` (`+00:06.20`) & `CoE` (`+00:03.59`). |
| **F30** | Old Gloomlurker | 2:03.2 | **731.4** | 1,002.4 | `-271.0` | **80** | 2/2 | — | 96.72% | **96.4%** | `0.00s` (0) | 0 | Bounce back to 80% with `Bane of Doom` (`94.7%`) + `Elemental Purging`; drank Purging *mid-fight* (`+00:23.46`) locking out MSP, `CoE` delayed to `+00:07.82` (on Foglurker!), `3.27` Wrack ticks/cast. |
| **F36** | Gharalis the Abyssal | 1:29.7 | **572.7** | 664.8 | `-92.1` | **32** | 2/2 | — | 94.04% | **88.4%** | `8.14s` (1) | 0 | **Crash #2 (32%):** Sat full `8.01s` `Piercing Wail` (`+01:20.03`) with `Will to Survive` OFF CD, tapped `1.37s` pre-death, 0 `Weakness Analyzer` (ready `+00:23.8s`), 3 `Shadow Wards`, `66.9%` SL. |
| **F41** | Kathris the Haunted | 2:13.8 | **655.6** | 772.8 | `-117.2` | **67** | 2/2 | — | 97.81% | **92.1%** | `9.31s` (2) | 0 | Strong `4.24` Wrack ticks/cast & `209.0` Wrack DPS; two CC gaps (`2.84s` at `+00:34.08`, `6.47s` at `+01:14.95` via Soul Tether/Rip/Tortured Mind without `Will to Survive`), late `MSP` (`+00:10.63`). |
| **F43** | Council of Thorns | 4:11.9 | **243.3** | 1,138.9 | `-895.6` | **34** | 2/2* | `1,814.1` (Pao Omega) | 99.04% | **89.1%** | `0.00s` (0) | 0 | **Demo Warlock Tanking `Lady Starsong` (`532.4 DTPS`, 0 deaths, `15/15` Moonfire Devours at `0.084s` avg!)**; **23 cancelled casts** (13 by Devour Magic macro!), `AW` eaten in `1.09s`, 0 Fire Power/MSP. |
| **F44** | Nythus the Dreambound | 3:42.2 | **747.1** | 983.4 | `-236.3` | **57** | 2/2 | — | 99.43% | **98.9%** | `0.00s` (0) | 0 | Elite `98.9%` busy, `4.00` Wrack ticks/cast, 4 Hellfires (`145.6 DPS`), 7/7 Nightfall; **dropped `Well Fed [1249520]`**, `AW` eaten in `9.03s` by SB crit, 1 late `MSP` (`+01:47.55` — missed 2nd pot!). |
| **F46** | The Wild King | 3:40.1 | **736.7** | 807.0 | `-70.3` | **82** | 2/2 | `1,085.6` (Toxicfluid) | 98.21% | **96.2%** | `6.41s` (1) | 0 | Elite 82% parse within `70.3 DPS` of Lockbron! Pre-summoned Infernal (`116.7 DPS`), 12/12 Nightfall, `0.26s` Savage Slam break; **20 Life Taps** (incl. `+00:00.11` pull!), double-pressed Hellfire `+00:31.21`, only 1 MSP. |
| **ALL** | **13 Bosses Combined** | **33:00** | **605.6** | **885.7** | **`-280.1`** | **56.2** | **2/2** | — | **97.1%** | **95.9%** | **`32.54s` (7)** | **0** | **`658.4` vs `848.8` (`-190.4 DPS`) across the 12 Affliction bosses** (excluding F43 Demo tanking). Zero deaths, high raw activity, throttled by 0 perm enchants, Life Tap bloat & F24/F36/F9 execution. |
| **TRASH** | **ALL_TRASH_COMBINED (25 Pulls)** | **19:32** | **427.5** | **792.0** | **`-364.5`** | — | **2/2** | — | **78.4%** | **90.1%** | — | **0** | **52.2% of all trash GCDs (`253` casts) dealt ZERO damage:** `130` CoEs, `66` Life Taps, `35` Drain Souls (`563` dmg), `20` `Unending Breath`/`Detect Invis` mid-combat, `4` zero-DPS pulls (`F15, F29, F33, F35`). |

*\*On `F43` Council of Thorns, Dis Enchanting swapped to Demonology (`Soul Link [25228]`, `Demonic Pact [425464]`, `Demonic Knowledge [412732]`, Felhunter `Zhaadrom`) to dedicated-tank Lady Starsong while Lockbron James parsed AoE Hellfire DPS.*

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2.1 Boss-by-Boss Channel-Aware GCD Cadence, Wrack Clipping & Major Cooldown Table

| Fight | Dur | GCD Casts | True Busy % | Opener Delay | `CoE` First Cast | Wrack Casts / Hits (`T/C`) | Wrack Full (`>=5.85s`) / Clip (`<3s`) | `Life Tap` Casts (`CPM`) | `Shadow Trance` → Inst `SB` (Hard `SB`) | `Analyzing Weaknesses` (6m CD) | `Major Spellblasting Potion` (2m CD) | `Amplify Curse` / `Dark Rune` | True Dead Gaps `>2.5s` (`MM:SS.ss` & Verified Cause) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | :---: | :--- | :--- | :--- | :--- |
| **F1** | 116.5s | 50 | 98.2% | `+00:01.50` | `+00:02.98` (GCD #2) | 10 / 33 (`3.30`) | 2 / 5 | 7 (`3.6`) | 5 → 4 (`0`) | Pre-pull (`19.98s`) | **0** (`ManaPot +00:59.85`) | Pre-pull / `1` (`+00:57.40`) | None (`0.00s`) |
| **F7** | 73.7s | 28 | 97.5% | `+00:01.49` | `+00:02.99` (GCD #2) | 11 / 45 (`4.09`) | 5 / 4 | 2 (`1.6`) | 6 → 4 (`0`) | Pre-pull (`19.97s`) | **0** (Missed!) | Pre-pull / `0` | None (`0.00s`) |
| **F9** | 149.3s | 67 | 99.1% | `+00:00.11` | `+00:03.12` (GCD #3) | 15 / 53 (`3.53`) | 7 / 5 | **13** (`5.2`) | 6 → 5 (`0`) | On 6m CD (`+02:28.8`) | **0** (CD ready!) | `+00:00.10` / `0` | None (`0.00s`) |
| **F14** | 148.3s | 66 | 99.0% | `+00:00.44` | `+00:04.95` (GCD #4) | 20 / 72 (`3.60`) | 4 / 8 | 6 (`2.4`) | 12 → 10 (`0`) | `+00:06.13` (`20.01s`) | `+00:07.26` (`30.01s`) | `+00:00.44` / `1` (`+01:33.23`) | None (`0.00s`) |
| **F20** | 95.7s | 37 | 95.9% | `+00:00.85` | `+00:03.84` (GCD #3) | 12 / 48 (`4.00`) | 6 / 4 | 6 (`3.8`) | 3 → 3 (`0`) | `+00:05.41` (`20.02s`) | `+00:18.37` (`30.01s`) | `+00:00.61` / `0` | **`+01:13.97→+01:16.57` (`2.59s`)**: After 2x Life Tap during `Collapsing Star [1271414]` / `Umbral Collapse [1294914]`. |
| **F24** | 224.1s | 118 | 96.3% | `+00:01.73` | `+00:04.73` (GCD #3) | 17 / 49 (`2.88`) | 3 / 7 | **22** (`5.9`) | 2 → 2 (`0`) | `+00:06.08` (`20.00s`) | **0** (2 pots missed!) | `+00:01.41` / `0` | **`+01:22.26→+01:25.08` (`2.81s`)**: Pure slop mid-quad-Life-Tap (`79.27, 80.76, [2.81s], 85.08, 89.58`). |
| **F27** | 130.9s | 50 | 95.2% | `+00:00.65` | `+00:03.59` (GCD #3) | 19 / 73 (`3.84`) | 6 / 5 | 6 (`2.8`) | 4 → 4 (`0`) | `+00:05.18` (`20.01s`) | `+00:06.20` (`30.00s`) | `+00:00.64` / `0` | **`+01:36.15→+01:39.44` (`3.28s`)**: After 2x Life Tap dodging `Freezing Trap` wave (never trapped). |
| **F30** | 123.2s | 60 | 96.4% | `+00:01.95` | `+00:07.82` (GCD #5!) | 15 / 49 (`3.27`) | 3 / 7 | 8 (`3.9`) | 5 → 5 (`0`) | `+00:06.10` (`20.00s`) | **0** (`ElemPurg +00:23.46`) | `+01:43.65` (late!) / `0` | None (`0.00s`; `1.98s` minor gap `+00:37.39`). |
| **F36** | 89.7s | 34 | 88.4% | `+00:01.40` | `+00:04.36` (GCD #3) | 9 / 42 (`4.67`) | 6 / 3 | 4 (`2.7`) | 4 → 3 (`0`) | **0** (Ready `+00:23.8`!) | `+00:53.85` (`29.99s`) | `+01:15.75` (late!) / `0` | **`+01:20.20→+01:28.34` (`8.14s`)**: Sat full `8.01s` `Piercing Wail [1287735]` with `Will to Survive` OFF CD → tapped `1.37s` before kill! |
| **F41** | 133.8s | 50 | 92.1% | `+00:00.80` | `+00:03.74` (GCD #3) | 17 / 72 (`4.24`) | 7 / 4 | 5 (`2.2`) | 8 → 7 (`0`) | `+00:05.24` (`20.02s`) | `+00:10.63` (`30.00s`) | `+00:00.78` / `0` | **`+00:34.08→+00:36.92` (`2.84s`)** & **`+01:14.95→+01:21.42` (`6.47s`)**: `Soul Tether [1270498]` → `Tortured Mind [1289435]` (`3.48s`) & `Soul Rip [1286298]` (`5.02s`) CC. |
| **F43** | 251.9s | 126* | 89.1%* | `+00:00.30` | `+00:00.42` (GCD #1) | 0 (Demo Tank) | — | **25** (`6.0`) | 0 (Demo) | `+00:00.49` (**`1.09s`!**) | **0** (2 pots missed!) | N/A (Demo) / `0` | `0.00s` `>2.5s`, **BUT `23` cancelled casts** (`21` Searing Pain, `2` Immolate — `13` broken by Devour Magic macro!) = `~26s` lost! |
| **F44** | 222.2s | 85 | 98.9% | `+00:01.73` | `+00:04.66` (GCD #3) | 26 / 104 (`4.00`) | 10 / 9 | 12 (`3.2`) | 7 → 7 (`0`) | `+00:06.06` (**`9.03s`!**) | `+01:47.55` (1 of 2!) | `+00:01.73`, `+03:15.98` / `0` | None (`0.00s`) |
| **F46** | 220.1s | 104 | 96.2% | `+00:00.11` | `+00:04.52` (GCD #4) | 16 / 59 (`3.69`) | 6 / 5 | **20** (`5.5`) | 12 → 12 (`0`) | `+00:06.09` (`19.99s`) | `+00:20.52` (1 of 2!) | `+00:00.98`, `+03:01.91` / `1` (`+03:09.34`) | **`+02:19.61→+02:26.01` (`6.41s`)**: `Wrack` at `+02:13.61` interrupted at `1.14s` by `Dreadful Screech [1269585]` (`10.00s`, `Will to Survive` on CD from `0.26s` `Savage Slam` break at `+01:25.20`). |
| **SUM** | **1,979.5s** | **865** | **95.9%** | **Avg `0.97s`** | **12/13 Late** | **187 / 699 (`3.74`)** | **65 / 66** | **136 (`4.1`)** | **74 → 66 (`89.2%`, 0 Hard)** | **11/12 Avail (`2` eaten early)** | **7 used vs 17 Mirror** | **13 Amp / 3 Dark Runes** | **`32.54s` total true `>2.5s` gaps** (of which `~23.9s` was boss CC, `~8.7s` pure slop, plus `~26s` F43 cast cancels). |

*\*`F43` excludes `15` off-GCD pet `Devour Magic [19736]` casts by `Zhaadrom`.*

### 2.2 Opener Cadence & Rotational Execution Diagnostics

1. **Systemic Opener Ordering Flaw — `Curse of the Elements [1311680]` Delayed on 12 of 13 Bosses:**
   - You are the raid's primary `Curse of the Elements` applier (`168` total casts vs Lockbron's `20`). Yet on **12/13 bosses** (every fight except `F43`), you cast `Curse of the Elements` on **GCD #2 to GCD #5** (`+00:02.98` F1, `+00:02.99` F7, `+00:03.12` F9, `+00:04.95` F14, `+00:03.84` F20, `+00:04.73` F24, `+00:03.59` F27, **`+00:07.82` F30 — and onto a Foglurker add, not even Old Gloomlurker!** — `+00:04.36` F36, `+00:03.74` F41, `+00:04.66` F44, `+00:04.52` F46 after opening with `Life Tap` at `+00:00.11`!).
   - With **9 magic DPS** in this roster (3 Shadow Priests, 2 Affliction Warlocks, 1 Fire Mage, 1 Arcane Mage, 1 Balance Druid, 1 Enhancement Shaman), delaying `+10%` magic damage by 3.0–7.8 seconds taxes every caster's opening burst cooldowns — *including your own* `Amplify Curse + Bane of Agony` and `Corruption` ticks. `Curse of the Elements` belongs on **GCD #1 (`+00:00.00`)**, followed immediately by off-GCD `Major Spellblasting Potion` + `Analyzing Weaknesses` + `Amplify Curse` → `Bane of Agony` → `Corruption` → `Siphon Life` → `Wrack`.
2. **Wrack Channel Discipline (`3.74` ticks/cast Bosses, `3.53` ALL) — Verified Channel Clipping:**
   - In Classic+ Forever, `Wrack [1316697]` is a 6.0s channeled filler that ticks once per `1.00s` (verified on F7: `45.1s` uptime / `45` hits = `1.00s/tick`) while making `Corruption`, `Bane of Agony`, and `Siphon Life` tick **100% faster (2x speed)**.
   - Credit where due: your **`3.74` ticks/cast on bosses (`3.53` ALL)** actually **beats Lockbron James (`3.24` ALL, `2.86` on F46)** and proves you fixed severe channel-clipping habits on single-target bosses (`F36` `4.67`, `F41` `4.24`, `F7` `4.09`, `F20`/`F44` `4.00`).
   - Still, **`66/187` (`35.3%`)** of your boss Wrack casts were clipped below `3.0s` (worst on `F24` `2.88` ticks/cast, `F30` `3.27`, `F1` `3.30` with `5/10` `<3s`), trailing `#1` Gaudi Ftd (`4.50` on Bandalar) and `#1` Toxicfluid Forever (`4.21` on Wild King). Refresh DoTs *before* starting a 6s Wrack so you hold through tick 5–6 (`>=5.0s`) rather than aborting after 1–2 ticks.
3. **Zero Hard-Cast Shadow Bolts (`0/66`) & Nightfall Conversion (`89.2%`):**
   - Every single one of your `66` boss `Shadow Bolt [11661]` casts was an instant `Shadow Trance [17941]` proc (`0` hard-casts!). You converted **`66/74` (`89.2%`)** procs — including a perfect **`12/12` on F46 The Wild King** and `7/7` on F44 Nythus — leaving only `8` unspent procs across 13 bosses (`F1` 1, `F7` 2, `F9` 1, `F14` 2, `F36` 1, `F41` 1).
4. **Life Tap Bloat (`136` Boss / `66` Trash = `202` Casts = `5m 03s` of Zero-Damage GCDs!):**
   - You spent **`204.0 seconds` (`3m 24s` — `15.7%` of all boss GCDs!)** pressing `Life Tap [11689]` on bosses, plus `99.0s` on trash (`202` total vs Lockbron's `147` = **`+55` extra taps / `+82.5s` lost**).
   - Egregious non-optimal taps:
     * **Opener taps at near-full mana:** `F46 +00:00.11` (literal GCD #1 on pull!) and `F1 +00:05.98` (GCD #4 after 3 instants, before your first Wrack!).
     * **Pointless end-of-fight taps:** `F9 +02:27.60` (`1.68s` before boss death), `F36 +01:28.34` (`1.37s` before boss death), `F44 +03:37.03` (`5.21s` before boss death).
     * **19 multi-tap chains (`2x`–`4x` consecutive taps):** e.g., `F1` `[+01:37.43, +01:38.95, +01:40.45]`, `F24` triple-taps at `[+01:19.27, +01:20.76, +01:25.08]`, `[+01:52.71, +01:54.21, +01:55.70]`, `[+02:40.55, +02:42.04, +02:43.54]`, and `F46` **20 taps (`5.5 CPM`)** vs `#1` Toxicfluid Forever's **6 taps (`1.9 CPM`)**!
     * **Root cause:** Only **3 `Dark Rune [27869]`** casts all raid (`F1 +00:57.40`, `F14 +01:33.23`, `F46 +03:09.34`) vs Lockbron's **13 Runes (`7` Dark + `6` Demonic)**! Popping an off-GCD Rune on every 2-minute boss CD eliminates ~25–30 Life Tap GCDs instantly.
5. **`Analyzing Weaknesses [1291101]` (6-Min CD) & `Major Spellblasting Potion [1251932]` (2-Min CD) Alignment:**
   - **`Weakness Analyzer [272438]`** has a **6-minute (`360s`) cooldown** and grants `+5% Crit` for `20s` **or until you deal a non-periodic critical strike**.
     * On `F9`, it was legitimately on 6m CD (came ready at `+02:28.8s` of `2:29.3`).
     * On **`F36 Gharalis`**, it came off CD at **`+00:23.8s`** (`65.9s` left) and was **never pressed**.
     * On **`F43 Council`**, popping it at `+00:00.49` right into your pre-cast `Soul Fire` / `Searing Pain` caused a direct crit to **consume the buff in `1.09s`** (`18.9s` wasted).
     * On **`F44 Nythus`**, popping it at `+00:06.06` then firing an instant Nightfall `Shadow Bolt` at `+00:13.65` caused that bolt to crit at `+00:15.09`, **destroying the buff after `9.03s`** (`11.0s` of +5% DoT/Wrack crit wasted!). Hold Nightfall `Shadow Bolt` (`10s` proc duration) until the final 2 seconds of `Analyzing Weaknesses`.
   - **`Major Spellblasting Potion [1251932]` (`+47 SP` / 30s, 2m CD):** Used only **7 times** across 13 bosses vs Lockbron's **17 times (`13/13` bosses!)**.
     * **0 used on 6 bosses:** `F1` (drank `Restore Mana [17531]` at `+00:59.85` instead!), `F7`, `F9` (pre-potted `Potion of Elemental Purging` left the 2m potion CD completely ready — Lockbron stacked BOTH!), `F24` (3m44s fight = 2 pots missed!), `F30` (drank `Potion of Elemental Purging` *23.46s into combat* instead of pre-potting >2m prior, locking out MSP!), and `F43` (4m12s fight = 2 pots missed!).
     * **Missed 2nd pots due to late 1st pots:** `F44` (`+01:47.55` on a `3:42.2` fight!) and `F46` (`+00:20.52` on a `3:40.1` fight — `#1` Toxicfluid Forever double-potted on a *shorter* `3:08.3` kill!).
   - **`Hellfire [11684]` Execution Bug on `F46` & `F24`:** On `F46`, you accidentally double-pressed `Hellfire` at `+00:31.21` and `+00:32.68` (`1.47s` clip before a full `15.06s` channel). On `F24`, you never cast `Hellfire` until `+02:48.03`, then clipped all three casts (`3.22s`, `2.07s`, `1.51s` = `5` total hits, `5.7 DPS`).

### 2.3 All 25 Hyjal Trash Pulls Forensic Audit (`F3`–`F40` — `427.5` vs Mirror `792.0` DPS)

| Pull | Mob Group | Dur | DPS | WCL Active | Busy % | Opener | `CoE` | `Hellfire` | `Drain Soul` | `Life Tap` | `Util` (`UB`/`DI`/`Mount`/`Armor`) | Forensic Callout |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 338.2 | 82.1% | 89.0% | **`+00:05.95`** | 1 | 1 | 2 | 3 | **1** | **Opened pull at `+00:05.95` by casting `Unending Breath` on `Pikz Xo`!** |
| **F4** | Druid of the Claw | 115.9s | 431.9 | 96.3% | 92.6% | `+00:01.57` | **13** | 3 | 2 | 7 | 0 | `13` CoE + `7` LT + `2` DS = `22/47` zero-dmg GCDs (`33s`). |
| **F5** | Druid of the Claw | 25.7s | 345.5 | 84.1% | 93.3% | `+00:00.81` | 3 | 0 | 2 | 2 | 0 | `7/13` casts dealt 0 damage; 0 Hellfire. |
| **F6** | Druid of the Claw | 71.4s | 502.6 | 75.9% | 94.4% | `+00:01.67` | 8 | 3 | 2 | 2 | **2** | Cast `Detect Invisibility` (`+00:45.04`) & `Unending Breath` (`+00:46.51`) mid-combat. |
| **F10** | Huntress | 3.2s | 70.4 | 0.0% | 63.6% | `+00:01.17` | 0 | 0 | **2** | 0 | 0 | Only 2 `Drain Soul` shard snipes. |
| **F11** | Blackthorne Sentinel | 39.4s | **696.3** | 83.5% | 91.1% | `+00:03.08` | 4 | 2 | 0 | 0 | 0 | **Best trash pull** — 0 LT, 0 DS, 0 util spam, 2 clean Hellfires! |
| **F12** | Druid of the Claw | 38.9s | 481.1 | 91.4% | 99.2% | `+00:00.19` | 5 | 1 | 2 | 1 | 1 | Mid-pull `Demon Armor` refresh. |
| **F13** | Druid of the Claw | 56.8s | **653.3** | 93.5% | 97.6% | `+00:01.24` | 8 | 3 | 0 | 5 | 0 | Strong 3-Hellfire cleave despite 8 CoEs. |
| **F15** | Lady Starsong / Pack | 11.7s | **0.0** | **0.0%** | 25.9% | **`+00:05.94`** | 0 | 0 | 0 | 0 | **1** | **ZERO-DPS PULL #1:** Only action was `Summon Felsteed` at `+00:05.94`. |
| **F16** | Lady Starsong / Pack | 17.1s | 369.6 | 81.8% | 94.2% | `+00:00.99` | 0 | 0 | 1 | 1 | 0 | Clutch `Will to Survive` on `Heavy Stomp`. |
| **F17** | Blackthorne Sentinel | 28.9s | 553.2 | 62.7% | 88.0% | `+00:03.37` | 4 | 1 | 0 | 0 | 0 | Late entry (`+00:03.37`), 4 CoEs before 1 Hellfire. |
| **F18** | Ancient Protector | 30.4s | 262.5 | 76.0% | 88.9% | `+00:03.32` | 3 | 0 | **3** | 2 | 0 | `8/14` casts zero damage (`3` DS + `3` CoE + `2` LT). |
| **F19** | Elder Frostsaber | 83.8s | 336.6 | 58.4% | 86.4% | **`+00:07.74`** | **12** | 4 | 2 | 7 | **2** | **Worst pull entry (`+00:07.74`)** + `Unending Breath`/`Detect Invis` (`+00:31.97`, `+00:33.47`) + `23/36` zero-dmg casts. |
| **F22** | Snow Giant | 159.4s | 332.5 | 58.7% | 88.9% | `+00:01.90` | **18** | 4 | **7** | **13** | **6** | **Biggest trash sink:** `18` CoE + `13` LT + `7` DS + **6 `UB`/`DI` casts** (`+00:57.41`..`+01:55.53`) = `44/70` (`62.9%`) zero-dmg GCDs! |
| **F23** | Stone Giant | 44.6s | 550.8 | 93.0% | 97.7% | `+00:00.99` | 5 | 2 | 1 | 2 | 0 | Clean 97.7% uptime + `Will to Survive` on `Heavy Stomp`. |
| **F25** | Blackthorne Ranger | 34.5s | 481.5 | 59.2% | 92.3% | `+00:02.64` | 5 | 2 | 1 | 3 | 0 | `9/14` zero-dmg casts, 2 Hellfires salvaged DPS. |
| **F26** | Snow Giant | 16.7s | 536.7 | 87.0% | 92.3% | `+00:01.28` | 1 | 0 | 1 | 0 | 0 | Clean short pull. |
| **F28** | Lady Starsong / Pack | 111.9s | 440.2 | 75.8% | 86.0% | **`+00:06.47`** | **12** | 5 | 1 | 7 | 0 | Late `+00:06.47` entry + `20/45` zero-dmg casts. |
| **F29** | Old Gloomlurker Trash | 8.7s | **0.0** | **0.0%** | 95.4% | `+00:00.40` | 1 | 0 | 0 | 0 | **2** | **ZERO-DPS PULL #2:** Cast `Unending Breath` x2 (`+00:00.40`, `+00:01.90`) + 1 CoE = 0 dmg. |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | **0.0%** | **0.0%** | `+00:05.43` | 0 | 0 | 0 | 0 | 0 | **ZERO-DPS PULL #3:** Completely AFK (`0` casts). |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | **0.0%** | 29.7% | `+00:00.92` | 0 | 0 | 0 | 0 | **1** | **ZERO-DPS PULL #4:** Only cast `Detect Invisibility` at `+00:00.92`. |
| **F37** | Ancient Protector | 95.7s | 348.7 | 78.9% | 91.7% | **`+00:05.32`** | **11** | 2 | **3** | 7 | **6** | Late `+00:05.32` entry + **6 `UB`/`DI` casts** (`+00:31.96`..`+01:21.60`) + `27/46` (`58.7%`) zero-dmg GCDs! |
| **F38** | Stone Giant | 26.2s | 504.5 | 89.2% | 97.0% | `+00:00.79` | 2 | 0 | 2 | 0 | 0 | Clean fast opener. |
| **F39** | Druid of the Claw | 52.8s | 502.5 | 91.6% | 95.2% | `+00:01.07` | 8 | 2 | 0 | 4 | 0 | `12/20` zero-dmg casts, 2 Hellfires carried. |
| **F40** | Druid of the Claw | 33.9s | **605.0** | 82.6% | 92.7% | `+00:02.48` | 6 | 2 | 1 | 0 | 0 | Strong finish when Hellfiring cleanly. |
| **TOT** | **25 Trash Pulls** | **1,172.4s** | **427.5** | **78.4%** | **90.1%** | **4 Zero-DPS** | **130** | **37** | **35** | **66** | **22** | **`253` zero-dmg GCDs (`52.2%`!)** cost `-364.5 DPS` (`-427,340` dmg) vs Lockbron (`792.0 DPS`). |

---

## Section 3: Spec-Specific Deep Forensic Audits & Mirror / `#1` Forever Benchmark Diff

### 3.1 Talent Tree Comparison vs `#1` Forever Affliction Warlocks

- **Your Affliction Build (`F1`, `F24`, `F46`):** `35/11/5` (`CkQAAAAAAAAAAAAAAAAAAAAAAAAgBAGzgxMzYmxYYmB`) — **100% IDENTICAL** point-for-point to both `#1` Zone 3002 single-target/cleave parsers (`Gaudi Ftd` `1,471.5 DPS` Bandalar; `Toxicfluid Forever` `1,085.6 DPS` Wild King) AND same-raid mirror `Lockbron James` (`885.7 Boss DPS`):
  - **Affliction (35):** `5/5 Suppression`, `5/5 Improved Corruption`, `5/5 Malevolence`, `2/2 Improved Life Tap`, `2/2 Improved Bane of Agony`, `3/3 Pandemic`, `1/1 Amplify Curse`, `2/2 Nightfall`, `1/1 Siphon Life`, `3/3 Soul Siphon`, `5/5 Shadow Mastery`, `1/1 Wrack`.
  - **Demonology (11):** `5/5 Demonic Embrace`, `3/3 Fel Vitality`, `2/2 Demonic Aegis`, `1/1 Demonic Sacrifice`.
  - **Destruction (5):** `5/5 Improved Shadow Bolt`.
- **`#1` Council Specialist (`Pao Omega`, `1,814.1 DPS`):** `40/11/0` — trades `5/5 Improved Shadow Bolt` for `3/3 Fel Concentration` + `2/2 Grim Reach` solely to eliminate Hellfire pushback on pure AoE Council parsing.
- **Your `F43` Council of Thorns Dual-Spec (Demonology Tank):** You swapped to Demonology (`Soul Link [25228]`, `Demonic Knowledge [412732]`, `Demonic Pact [425464]`, Felhunter `Zhaadrom`) specifically to tank `Lady Starsong`, then swapped back to `35/11/5` for `F44`–`F46`. **Verdict:** Zero talent issues — your spec is already 100% BiS for Forever Affliction, and your F43 dual-spec saved the raid's Council kill.

### 3.2 Gear, Enchant, Weapon Oil & Consumable Exact-`sp=` Audit

#### A. Zero Permanent Enchants on the Entire Character Sheet (`+133 SP + 1% Crit` Left in Town!)

Every permanent enchant below is **verified directly from `#1` Classic+ Forever Affliction Warlocks** (`Gaudi Ftd`, `Pao Omega`, `Toxicfluid Forever`):

| Slot | Equipped Item (ilvl) | Your Enchant (`id`) | `#1` Forever Standard (`id`) | Missing Stats |
| :--- | :--- | :--- | :--- | :--- |
| **Weapon** | `Soul Harvester` (ilvl 52) | **`Wizard Oil` ONLY (`2627`)** — **NO PERM ENCHANT!** | **`+65 Spell Power` (`7662`, Enchant 2H Weapon - Spellblasting) + `Brilliant Wizard Oil` (`2628`)** | **`+77 SP` + `+1% Crit`** (`+65` perm + `+12 SP / +1% crit` oil upgrade!) |
| **Head** | `Tempestwing Circlet` (**ilvl 70 Epic!**) | **NONE** | `Healing and Spell Damage +8` (`2544`) | **`+8 SP`** |
| **Neck** | `Nacreous Shell Necklace` (ilvl 61) | **NONE** | `+6 Spell Power` (`8218`) | **`+6 SP`** |
| **Chest** | `Robes of Servitude` (ilvl 52) | **NONE** | `Spell Power +6 and Armor +40` (`8492`) / `Intellect +8` (`913`) | **`+6 SP, +40 Armor`** |
| **Legs** | `Dreadmist Leggings` (ilvl 61) | **NONE** | `Healing and Spell Damage +8` (`2544`) / `SP +6 & Armor +40` (`8492`) | **`+8 SP`** |
| **Feet** | `Kayser's Boots of Precision` (ilvl 61) | **NONE** | `Spell Power +6 and Armor +40` (`8492`) / `Speed Increase` (`8737`) | **`+6 SP, +40 Armor`** |
| **Wrist** | `Magister's Bindings` (ilvl 57) | **NONE** | `+16 Spell Power` (`7665`) | **`+16 SP`** |
| **Hands** | `Dreadmist Wraps` (ilvl 59) | **NONE** | `Spell Power +6 and Armor +40` (`8492`) | **`+6 SP, +40 Armor`** |
| **Back** | `Archivist Cape` (ilvl 61) | **NONE** | `+5 All Resistances` (`1888`) | **`+5 All Res`** |
| *Shoulder* | *`Berylline Pads` (**ilvl 36!!**)* | *(No shoulder enchants in phase)* | *`Demonheart Spaulders` (ilvl 70) / `Mantle of the Timbermaw` (ilvl 61)* | *Gear upgrade priority #1 (`+7 SP` lvl 31 quest shoulders!)* |

- **Gear Swap Trace (`F1` / `F24` → `F46`):** Identical across all 18 slots EXCEPT Finger 1: swapped `Seal of Rivendare` (ilvl 63, `0 SP`) → **`Band of the Unicorn` (`itemId 7553`, ilvl 48, `+13 SP`)** for `F46` The Wild King, dropping Intellect from `355` → `336` (`-19 Int`) and average ilvl from `57` → `56`. While `+13 SP` edges out `Seal of Rivendare` on raw spell damage, both rings trail Forever pre-BiS/BiS (`Don Mauricio's Band of Domination`, `Channeler's Ring`, `Rune Band of Wizardry`).
- **Verified Forever Biome Trinket (`Cleansed Vilebranch Icon [270276]`, ilvl 51):** Do **NOT** replace this purely for ilvl — its Forest/Grassland biome bonus triples its stats to `+24 SP / +1.5% Crit`, and `#1` Council parser `Pao Omega` wears the exact same trinket. Your biggest actual gear anchors are **ilvl 36 `Berylline Pads`**, **ilvl 52 `Robes of Servitude` (`+23 SP`)**, and **ilvl 52 `Soul Harvester`** (good `+73 Shadow SP / +1% Hit`, but completely unenchanted!).

#### B. Exact-`sp=` Consumable, Demonic Sacrifice & Raid Buff Audit

| Category / Buff (`sp=`) | Dis Enchanting (13 Bosses) | Lockbron James (Mirror) | `#1` Forever Standard | Forensic Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Flask: `Supreme Power [17628]`** | **13/13 (100%)** | 13/13 | 100% | **Elite** — zero gaps. |
| **Elixirs: `Shadow Power [11474]` + `Greater Arcane [17539]` + `Mongoose [17538]`** | **13/13 (100%)** | 13/13 | 100% | **Elite** — full core stack. |
| **Stat Food: `Well Fed [1249520]`** (`+ XP Boost [1243969]`) | **12/13** (Dropped **F44**!) | 13/13 | 100% | Re-eat before F44 Nythus (`0%` stat food on a 3m42s boss). |
| **`Elixir of Fire Power [7844]` (`+40 Fire SP`)** | **0/13** | **13/13** | 100% (`Toxicfluid`) | **Missing!** Buffs every Hellfire + all `72` Fire tank casts on `F43`! |
| **`Infallible Mind [10692]` (`+25 Int`)** | **0/13** | **9/13** | Situational | Easy extra mana/crit to cut Life Tap pressure. |
| **`Elixir of Greater Fortitude [1250931]` / `Phalanx [1250920]`** | **0/13** | **13/13** (Phalanx) | 100% (Gr. Fort) | Stacks on top of Flask + Elixirs; crucial for `F43` tanking & Hellfire. |
| **`Major Spellblasting Potion [1251932]` (`+47 SP` / 30s)** | **7 casts (7/13)** | **17 casts (13/13)** | **2x on >3m fights** | **-10 potions (`5m` of `+47 SP` lost!)**; drank `Restore Mana` on F1. |
| **`Potion of Elemental Purging [1252558]` (`+105 SP` vs Elem)** | **2/13** (`F9`, `F30`) | `1/13` (`F9` + MSP!) | `F43` (`Pao`) | Smart on Elementals (`Basaltus`/`Gloomlurker`), but **pre-pot >2m prior** to stack MSP too! |
| **`Dark Rune [27869]` / `Demonic Rune [16666]`** | **3 total** | **13 total** (`7+6`) | 1–2 per boss | **-10 runes** directly drove your `+55` extra Life Taps! |
| **`Oil of Immolation [11350]` (`Fire Shield [11351]`)** | **0 casts** | **37 casts (`24,367` dmg)** | Optional | Free melee-range AoE damage during Hellfire pulls. |
| **`Dragonbreath Chili [15851]`** | **0/13** | 0/13 | Optional | Stacks ON TOP of `Well Fed [1249520]`! |
| **`Gift of the Wild [21850]`** | **7/13 (0% on `F1`–`F24`!)** | — | 100% | **Missing on the first 6 straight bosses!** Ask Druid healers before pull. |
| **`Moonkin Aura [24907]` (`+3% Spell Crit`)** | **0% on 7 bosses; `1.7–7.6%` on 4** | Caster group | Caster group | Stuck in melee group (`LotP` 85–98%, `Battle Shout` 92–99%) all night! |

#### C. Demonic Sacrifice (`Touch of Shadow [18791]`) & Per-Tick Spell Power Forensics

In Classic+ Forever, **`Demonic Sacrifice [18788]` is inverted from Vanilla: sacrificing an Imp grants `Touch of Shadow [18791]` (`+15% Shadow Damage`)**, while Succubus grants `Burning Wish [18789]` (`+15% Fire Damage`). WCL Forever omits passive 2-hour self-buffs like `Touch of Shadow` and `Demon Armor` unless cast/faded mid-fight (none of the three `#1` Warlocks display `[18791]` in their buff table either).

Computing **crit-normalized base Shadow ticks (`avg_hit / (1 + 0.5 × crit%)`)** reveals two critical truths:
1. **Your `-25%` Shadow tick deficit vs Lockbron James (`Corruption` `293.9` vs `392.8`; `Wrack` `377.0` vs `502.7`; `Bane of Agony` `230.3` vs `287.7`) — while `Hellfire` (tiny 2.2%/tick SP coeff) was actually *higher* (`253.3` vs `246.8`) — is dominated by your missing `~220–260` Shadow Spell Power** (`+133 SP` from 0 permanent enchants + oil, ilvl `57` vs `62` gear, and `7` vs `17` `Major Spellblasting Potions`).
2. **Pre-Summoned Infernal (`F1`) vs Non-Infernal (`F7`) Dip:** Your normalized non-crit ticks jumped `+12%–21%` on `F7 Ancient of Decay` (no Infernal: `Corr 326.3`, `BoA 264.2`, `SL 116.4`, `Wrk 392.1` — even *without* MSP!) compared to `F1 Bandalar` (`Corr 261.9`, `BoA 214.0`, `SL 100.6`, `Wrk 342.0` — pre-summoned Infernal + multi-dotting un-debuffed Treants) and `F20`/`F27`/`F46` (`SL 103.6–108.7`). Because summoning any demon cancels `Demonic Sacrifice` (without `Demonic Pact`), **always verify your Imp `Touch of Shadow [18791]` buff is active on every non-Infernal fight and immediately after swapping back from Felhunter `Zhaadrom` post-`F43`!**

### 3.3 Forensic Dissection of the 4 Crash Bosses & `F43` Warlock-Tanking Audit

1. **`F24: The Restoration of Ala'ro` (`12%` Parse, `360.7` DPS vs Mirror `575.3` [69%]):**
   - **Root Cause #1 — Tunneling Shielded/Reduced `Elder Minderel`:** You poured **38 of 121 casts (`31.4%`)** into `Elder Minderel` (`11` Wracks, `11` Corruptions, `6` SL, `3` BoD, `3` BoA, `2` SB, `1` Death Coil, `1` CoE) while damage was severely reduced — `Death Coil` hit for **`8` damage**, `Shadow Bolt` averaged **`506.5`**, `Corruption` averaged **`223.9`** (vs `331.5` normal), and `Bane of Agony` averaged **`170.7`**.
   - **Root Cause #2 — Zero-Damage GCD Hemorrhage:** `17` `Curse of the Elements` casts (`25.5s`, including `9` on short-lived `Blackthorne Sentinels`) + **`22` `Life Taps` (`33.0s`, `5.9 CPM`**, with a **`2.81s` dead gap** inside a quad-tap chain at `+01:19.27..+01:29.58`!) = **`58.5s` (`26.1%` of the entire fight!)** dealing zero damage.
   - **Root Cause #3 — Abandoned `Bane of Agony` (`33.38%` uptime), `0` Potions, Clipped `Hellfire`:** Only `7` BoA casts across `3m 44s`, **0 `Major Spellblasting Potions`**, and `0` Hellfires for the first `2m 48s` — followed by three heavily clipped channels (`+02:48.03` `3.22s`, `+03:18.76` `2.07s`, `+03:22.32` `1.51s` → **`5` hits total = `1,275` dmg / `5.7 DPS`**!).
2. **`F36: Gharalis the Abyssal` (`32%` Parse, `572.7` DPS vs Mirror `664.8` [60%]):**
   - **Smoking Gun (`+01:20.03 → +01:28.34`, `8.14s` Dead Gap):** `Kathris` cast `Piercing Wail [1287735]` at `+01:20.03`, locking you out for the **full `8.008s` (`8.93%` of the fight)** while your Human racial `Will to Survive [1259718]` was **100% OFF COOLDOWN** (last used `17.5` minutes earlier on `F24`!). When CC ended at `+01:28.34` with `1.37s` left on the boss, you pressed **`Life Tap`**.
   - Compounded by **`0` `Analyzing Weaknesses`** (came off 6m CD at `+00:23.8s`), **`3` `Shadow Ward [11740]` casts (`4.5s` = `5.0%` of the fight** despite only `55.0 DTPS`), **`66.89%` `Siphon Life` uptime**, late `Major Spellblasting Potion` (`+00:53.85`), and late `Amplify Curse` (`+01:15.75`).
3. **`F43: Council of Thorns` (`34%` Parse, `243.3` DPS vs Mirror `1,138.9` [93%]) — Dedicated Tank Audit:**
   - **First, HUGE credit:** You dual-specced Demonology (`Soul Link`, `Demonic Pact`, `Demonic Knowledge`, `Demon Armor` `99.5%`), pre-cast `Soul Fire` onto `Lady Starsong` (`+00:00.30`), soaked **`532.4 DTPS`** (`86` Arcane Wraths `63.8k`, `15` Moonfires `21.6k`, `11` Starsurges `30.4k`, `5` Mass Insect Swarms `18.4k`, splitting `39.0k` via `Soul Link`) with **0 deaths**, and `Zhaadrom` devoured **`15/15` Moonfires with an unreal `0.084s` average reaction time (`1,261ms` total debuff duration across 4m12s!)**.
   - **The Hidden Bug — `23` Cancelled Casts (`21` `Searing Pain` + `2` `Immolate`):** Even after filtering out interleaved pet `Devour Magic` events, **23 casts truly aborted mid-flight — and `13` of those `23` (`+00:21.62`, `+00:39.42`, `+00:55.28`, `+01:11.02`, `+01:29.85`, `+02:01.44`, `+02:19.76`, `+02:37.91`, `+02:55.20`, `+03:11.40`, `+03:27.47`, `+03:43.99`, `+03:59.30`) aborted right as `Zhaadrom` cast `Devour Magic`!** Because `Devour Magic [19736]` is a pet ability **off your GCD and castbar**, you either have `/stopcasting` inside your dispel macro or are tapping movement keys when dispelling — costing **`~26s` (`10.3%` of the fight)** of threat & DPS! Plus `Analyzing Weaknesses` (`+00:00.49`) was eaten in `1.09s`, you had `0` `Elixir of Fire Power` across `72` Fire casts, `0` `Major Spellblasting Potions`, and `25` `Life Taps` (`0` Dark Runes) while taking `532.4 DTPS`.
4. **`F9: Time-Lost Battalion` (`37%` Parse, `514.4` DPS vs Mirror `687.4` [86%]):**
   - `99.1%` busy, yet bled `-173 DPS` via **`13` `Life Taps` (`19.5s` = `13.1%` of fight**, `5` double-tap chains + `+02:27.60` tap `1.68s` before death), **`0` `Major Spellblasting Potion`** despite pre-potted `Potion of Elemental Purging` leaving the 2m potion CD open (Lockbron used BOTH!), **`5` `Curse of the Elements` casts** wasted on short adds (`Archer` x2, `Huntress`, `id:77`) while never putting CoE on `Basaltus` or `Astraea`, `82.26%` `Bane of Agony` uptime, and only `1` short `6.63s` `Hellfire` (`25.0 DPS`).

### 3.4 Side-by-Side Same-Raid Mirror Diff (`Dis Enchanting` vs `Lockbron James` — ALL Combat)

| Ability (`sp=`) | Dis Enchanting DMG (Casts / Hits) | Lockbron James DMG (Casts / Hits) | Dis Avg Hit vs Mirror Avg Hit | Forensic Takeaway |
| :--- | ---: | ---: | :---: | :--- |
| **`Corruption [11672]`** | `434,823` (`284` / `1,487`) | `751,856` (`349` / `1,928`) | `293.9` vs **`392.8`** (`-25.2%`) | `-317k` dmg: `-25%` per-tick SP gap + `65` fewer casts (multi-dotting + trash). |
| **`Bane of Agony [11713]`** | `301,932` (`108` / `1,314`) | `574,101` (`186` / `2,000`) | `230.3` vs **`287.7`** (`-20.0%`) | `-272k` dmg: `78` fewer casts (huge deficit on F24 & multi-target trash!). |
| **`Hellfire [11684]` / `[11682]`** | `371,281` (`49` / `1,471`) | `548,203` (`49` / `2,224`) | **`253.3`** vs `246.8` (`+2.6%`) | **Same `49` casts, yet `-753` hits (`-33.9%`)!** Better positioning/timing + F43 tanking. |
| **`Wrack [1316697]`** | `286,159` (`216` / `759`) | `433,545` (`268` / `863`) | `377.0` vs **`502.7`** (`-25.0%`) | **Dis wins ticks/cast (`3.53` vs `3.24`)**, loses `-147k` purely on `-25%` SP + fewer casts. |
| **`Siphon Life [18881]`** | `90,122` (`76` / `789`) | `125,560` (`108` / `921`) | `114.2` vs **`136.3`** (`-16.2%`) | `-35k` dmg: lower SP + `32` fewer casts. |
| **`Shadow Bolt [11661]`** | `82,333` (`82` / `76`) | `121,054` (`92` / `84`) | `1,083` vs **`1,441`** (`-24.8%`) | Both strictly Nightfall procs; `-25%` SP gap. |
| **`Inferno [1122]`** | `48,240` (`0` in-fight / `421`) | `54,026` (`1` / `469`) | `114.7` vs `115.2` (`-0.4%`) | **Virtually tied!** Both pre-summoned cleanly on `F1` & `F46` (1-hr CD). |
| **`Bane of Doom [603]`** | **`47,659`** (`11` / `10`) | `42,779` (`6` / `6`) | `4.8k` vs **`7.1k`** (`-32.4%`) | Smart usage on `F14`/`F24`/`F30`/`F43` (`+4.9k` total over mirror). |
| **`Fire Shield [11350]`** | `0` (`0`) | `24,367` (`37` / `446`) | — vs `54.6` | Lockbron used `Oil of Immolation` on AoE pulls. |
| **`Life Tap [11689]`** | `0` (**`202` casts**) | `0` (`147` casts) | — | **Dis spent `+55` extra GCDs (`+82.5s`) tapping.** |
| **`Curse of the Elements [1311680]`** | `0` (**`168` casts**) | `0` (`20` casts) | — | **Dis carried `148` extra CoE GCDs (`222s`!)** — `130` on trash alone! |
| **`Drain Soul` + `UB`/`DI`** | `563` (**`55` casts**) | `0` (`0` casts) | — | **`55` wasted trash GCDs (`82.5s`!)** — Lockbron cast `0`. |
| **`MSP` + `Dark/Demonic Runes`** | `7` MSP + `3` Runes | **`17` MSP + `13` Runes** | — | **`-10` potions + `-10` runes** directly explain DPS & mana gaps. |
| **TOTAL ALL COMBAT** | **`1,699,986`** (`605.6` B / `427.5` T) | **`2,681,810`** (`885.7` B / `792.0` T) | **`-981,824` (`-36.6%`)** | `-226k` from F43 tanking; remaining `-756k` = enchants/gear + trash bloat + pots/runes + F24. |

---

## Section 4: Legitimate Data-Backed Strengths

1. **Elite `95.9%` True Channel-Aware Boss GCD Busy Efficiency & `0` Deaths:** Once active 6s `Wrack` and 15s `Hellfire` channels are accurately modeled, you played at **`98.2%` (F1), `97.5%` (F7), `99.1%` (F9), `99.0%` (F14), and `98.9%` (F44)** busy with **zero deaths** across all 13 bosses and 25 trash pulls — proving your raw mechanical uptime is not lazy at all.
2. **Heroic `F43` Council of Thorns Demonology Warlock-Tank Execution (`0.084s` Dispel Reaction!):** Dual-speccing Demonology (`Soul Link`, `Demonic Pact`, `Demon Armor` `99.5%`) to hold `Lady Starsong` for `4m 12s` at **`532.4 DTPS`** with **0 deaths**, while `Zhaadrom` devoured **`15/15` Moonfires in `1,261ms` total (`0.084s` average!)**, was an elite raid-carrying utility performance.
3. **Four `80+` Parses (`85` F1, `82` F46, `81` F7, `80` F30) Despite `ilvl 56–57` & Zero Enchants:** Finishing within **`70.3 DPS`** of ilvl 62 Lockbron James on `F46 The Wild King` (`736.7` vs `807.0`), matching `#1` Toxicfluid Forever's Infernal DPS (`116.7` vs `118.5`) with **both 1-hour Infernals** deployed cleanly (`F1` `141.4 DPS`, `F46` `116.7 DPS`), proves your ceiling is easily `85–95+` once gear/enchants/consumables catch up.
4. **Superior Wrack Ticks/Cast vs Mirror & Zero Hard-Cast Shadow Bolts:** Averaging **`3.74` Wrack ticks/cast on bosses (`3.53` ALL)** outperformed mirror Lockbron James (`3.24` ALL, `2.86` F46), while firing **`0` hard-cast Shadow Bolts** (`66/66` instant Nightfall procs, `89.2%` conversion, **`12/12` on F46**) shows disciplined modern Forever Affliction priority.
5. **Core Raid Consumable Discipline & Clutch `Will to Survive` Reactions:** **`13/13`** `Flask of Supreme Power [17628]`, `Shadow Power [11474]`, `Greater Arcane Elixir [17539]`, `Elixir of the Mongoose [17538]`; **`12/13`** stat `Well Fed [1249520]`; smart `Potion of Elemental Purging [1252558]` on Elemental bosses (`F9`, `F30`); and instantaneous Human racial `Will to Survive [1259718]` CC breaks on `F24 Cyclonic Winds` (`0.357s`) and `F46 Savage Slam` (`0.262s`).

---

## Section 5: Brutally Honest Priority Action Plan (11 Ultra-Specific, Timestamp-Backed Fixes)

1. **Enchant ALL 9 Unenchanted Slots + Upgrade to `Brilliant Wizard Oil [2628]` (`+133 SP + 1% Crit` Immediately — Estimated `+90–120` Boss DPS):**
   - You currently carry **ZERO permanent enchants** anywhere on your character sheet. Before next raid, apply:
     * **Weapon (`Soul Harvester`):** `Enchant 2H Weapon - Spellblasting` (**`+65 Spell Power [7662]`**) + **`Brilliant Wizard Oil [2628]`** (`+36 SP, +1% Crit` instead of `+24 SP` `Wizard Oil [2627]`).
     * **Wrist (`Magister's Bindings`):** **`+16 Spell Power [7665]`**.
     * **Head (`Tempestwing Circlet`, ilvl 70!) & Legs (`Dreadmist Leggings`):** **`Healing and Spell Damage +8 [2544]`** x2.
     * **Neck (`Nacreous Shell Necklace`):** **`+6 Spell Power [8218]`**.
     * **Chest, Hands, Feet:** **`Spell Power +6 and Armor +40 [8492]`** x3 (or `Speed Increase [8737]` on Feet).
     * **Back (`Archivist Cape`):** **`+5 All Resistances [1888]`**.
   - Simultaneously replace **ilvl 36 `Berylline Pads` (`+7 SP`)** and **ilvl 52 `Robes of Servitude` (`+23 SP`)** as top upgrade priorities.
2. **Fix Your `F43 Council` `Devour Magic` Macro — Recover `23` Cancelled Casts (`~26s` / `10.3%` of Fight!):**
   - Remove `/stopcasting` (and stop tapping movement keys) when triggering `Zhaadrom`'s `Devour Magic [19736]`. Use a clean `/cast [@player] Devour Magic` pet macro so Zhaadrom keeps its elite `0.084s` Moonfire dispel speed **without aborting 13+ mid-flight `Searing Pain` and `Immolate` casts** (`+00:21.62`, `+00:39.42`, `+00:55.28`, `+01:11.02`, `+01:29.85`, `+02:01.44`, `+02:19.76`, `+02:37.91`, `+02:55.20`, `+03:11.40`, `+03:27.47`, `+03:43.99`, `+03:59.30`).
3. **Completely Overhaul `F24 The Restoration of Ala'ro` (12% → 70%+ Parse, `+200+` DPS):**
   - Stop dumping `38` casts into shielded/damage-reduced `Elder Minderel` (where `Death Coil` hit for `8` and `Corruption` averaged `223.9`).
   - Stop burning **`17` `Curse of the Elements` (`25.5s`) + `22` `Life Taps` (`33.0s`)** on short-lived adds; keep `Bane of Agony` above `90%` (was **`33.38%`**!), drink `Major Spellblasting Potion` twice on the `3m 44s` fight (was `0`), and channel full `Hellfire` windows on grouped add waves instead of clipping 3 late casts to `5` total ticks (`5.7 DPS`).
4. **Cut `Life Tap` Bloat (`202` Casts → `<135`) & Pop `Dark Rune [27869]` / `Demonic Rune [16666]` on Every 2-Min Boss CD:**
   - You pressed `Life Tap` **202 times (`5m 03s`!)** with only **3 `Dark Runes`** all night vs Lockbron's `147` taps and `13` Runes (`#1` Toxicfluid tapped only `6` times on `F46` vs your **`20`**!).
   - Eliminate opener taps (`F46 +00:00.11`, `F1 +00:05.98`), end-of-fight taps (`F9 +02:27.60`, `F36 +01:28.34`, `F44 +03:37.03`), and triple/quad-tap chains (`F1`, `F24` x3, `F44`, `F46` x2). Bind `Dark/Demonic Rune` to pop off-GCD at ~60% mana on every boss >90s.
5. **Use `Major Spellblasting Potion [1251932]` (`13/13` Bosses, Double-Pot >3m Fights) + Pre-Pot `Elemental Purging`:**
   - Never drink `Restore Mana [17531]` on `F1` (`+00:59.85`) when `Major Spellblasting Potion` + `Dark Rune` is free DPS.
   - Pop `Major Spellblasting Potion` at **`+00:01.5s`** (right after GCD #1 `CoE`), not `+00:18.37` (`F20`), `+00:53.85` (`F36`), `+01:47.55` (`F44`), or `+00:20.52` (`F46`), so you get **2 full potions** on every 3m+ boss (`F24`, `F43`, `F44`, `F46` — jumping from `7` to `16–17` potions raid-wide).
   - On Elemental bosses (`F9 Basaltus`, `F30 Old Gloomlurker`), pre-drink `Potion of Elemental Purging [1252558]` **2+ minutes before pull** (it lasts 5 minutes!) instead of `+00:23.46` mid-fight on `F30`, allowing you to stack `+105 Elemental SP` **AND** `+47 SP` `Major Spellblasting Potion` simultaneously just like Lockbron did on `F9`!
6. **Move `Curse of the Elements [1311680]` to GCD #1 (`+00:00.00`) on Every Boss:**
   - Stop delaying `Curse of the Elements` to GCD #2–#5 (`+00:02.98` to `+00:07.82` on 12/13 bosses, and put it on `Old Gloomlurker` first instead of `Foglurker` on `F30`!). Putting CoE up at `+00:00.00` amps all 9 magic DPS from second zero and boosts your own `Amplify Curse + Bane of Agony` opener.
7. **Master `Weakness Analyzer [272438]` (6m CD) & `Will to Survive [1259718]` on `F36`, `F43`, and `F44`:**
   - On **`F36 Gharalis`**, press `Will to Survive` immediately on `Piercing Wail [1287735]` (`+01:20.03` — sitting the full `8.01s` cost ~9% of the fight!), drop unnecessary `Shadow Ward` GCDs (`3` casts = `4.5s` at `55 DTPS`), and press `Analyzing Weaknesses` the instant its 6m CD finishes (`+00:23.8s`).
   - On **`F44 Nythus`** (`+00:06.06`, eaten at `9.03s` by Nightfall `Shadow Bolt` at `+00:13.65`) and **`F43 Council`** (`+00:00.49`, eaten at `1.09s` by `Soul Fire`), never cast a direct-damage spell during your 20s `Analyzing Weaknesses` window — hold `Shadow Trance` procs (`10s` duration) until the final 2 seconds of the buff so all DoTs and Wrack ticks keep `+5%` crit for the full 20 seconds!
8. **Stop Burning `52.2%` of Trash GCDs (`253` Zero-Damage Casts) & Enter Pulls on the Tank (`+250–350` Trash DPS):**
   - Completely cut mid-combat `Unending Breath [5697]` (`11` casts!) and `Detect Invisibility [11743]` (`9` casts!) spam (`F3 +00:05.95`, `F6`, `F19`, `F22` x6, `F29` x2, `F35` x1, `F37` x6 = `30s` of dead air!).
   - Stop spamming `35` Rank 1 `Drain Souls` mid-trash (`563` total dmg) — snipe 1 shard cleanly on dying mobs only when low.
   - Stop tab-casting `130` `Curse of the Elements` onto packs that die in 8 seconds; CoE the high-HP primary mob(s), drop `Corruption` on the top 2–3, then **step directly into melee and channel full `Hellfire` windows** (fixing your `-33.9%` Hellfire hit deficit vs Lockbron's `2,224` hits on the exact same `49` casts!) and eliminate the 4 zero-DPS pulls (`F15`, `F29`, `F33`, `F35`) and `5–8s` late entries (`F3`, `F19`, `F28`, `F37`).
9. **Add Full Missing Stacking Consumables (`Elixir of Fire Power`, `Greater Fortitude`/`Phalanx`, `Infallible Mind`, `Well Fed` on F44):**
   - Run **`Elixir of Fire Power [7844]` (`+40 Fire SP`)** `13/13` (boosts every `Hellfire` AND all `72` Fire tank casts on `F43` Council!), add **`Elixir of Greater Fortitude [1250931]`** / **`Phalanx [1250920]`** + **`Infallible Mind [10692]`**, consider **`Oil of Immolation [11350]`** (`24.4k` free AoE fire dmg for Lockbron) and **`Dragonbreath Chili [15851]`**, and never let `Well Fed [1249520]` expire before `F44 Nythus`.
10. **Clean Up Remaining `<3s` Wrack Clips (`35.3%`) & `F46` Double-Hellfire (`+00:31.21`):**
    - Before hitting `Wrack [1316697]`, check your DoT timers (`Corruption`, `Bane of Agony`, `Siphon Life`) — if any expires in `<3s`, refresh it *first* so your Wrack channels cleanly to `5–6` ticks (`4.2–4.5` `#1` benchmark vs your `3.74`), especially on `F1` (`3.30`), `F30` (`3.27`), and `F24` (`2.88`). Never double-tap `Hellfire` (`F46 +00:31.21 → +00:32.68` wasted a GCD + extra self-damage) and keep `Siphon Life` above `85%` on `F36` (`66.9%`) and `F44` (`76.7%`).
11. **Pre-Pull Checklist: Verify Imp `Demonic Sacrifice` (`Touch of Shadow [18791]`), `Gift of the Wild [21850]`, & Caster Group (`Moonkin Aura [24907]`):**
    - You pulled the first **6 bosses (`F1`–`F24`) with `0%` `Gift of the Wild`**, spent **11/13 bosses** in a melee group with **`0%–7.6%` `Moonkin Aura`** (missing `+3% Spell Crit`), and showed a suspicious normalized tick dip on `F1` (`Infernal`) vs `F7`. Build a 3-item pre-pull check: (1) Imp sacrificed (`Touch of Shadow [18791]`, `+15% Shadow`, especially after `F43` Felhunter!), (2) `Gift of the Wild` + `Well Fed [1249520]` active, (3) ask Raid Lead for a caster-group swap alongside Balance Druid `Miz Xx` (`Moonkin Aura`)!