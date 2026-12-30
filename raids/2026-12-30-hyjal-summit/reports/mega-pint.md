# Mega Pìnt — Subtlety Rogue Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` (Classic+ Forever — Hyjal Summit 13/13, Zone 3002, 2026-12-30)  
**Spec & Gear:** Subtlety Rogue `12/8/31` (ilvl `62` on F1 → `63` from F24–F46; Combat/Blade Flurry dual-spec swap on 8 trash pulls)  
**Headline Totals:** **761.8 Boss DPS** (`1,507,951` dmg over `1,979.54s`, **64.1% avg parse**, **71.5% avg across 11 alive bosses**, best **95%**) | **484.6 Trash DPS** (`568,212` dmg over `1,172.42s`, `+72.1 DPS` ahead of mirror) | **-188.4 Boss DPS** behind same-raid Subtlety mirror **Pikz Xo** (`950.1 Boss DPS`, `85.5%` avg parse, running **0 flasks / 0 Chili / 0 Sappers**) | **2 Deaths** (F24 Ala'ro, F44 Nythus) | **4 Interrupts** (all F43 Tranquility Kicks) | **1,017.40s** Boss dead gaps `>2.5s` (`595.69s` Trash; `1,613.08s` combined).

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

| Fight | Encounter | Dur | Mega Pìnt DPS | Parse % | Raid Rank | Mirror Pikz Xo DPS (%) | `#1` Zone 3002 DPS (`Player`) | Active % | Casts (CPM) | Dead Gaps `>2.5s` | Deaths | Fight-Specific Forensic Headline |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **F1** | Bandalar, Summit Guardian | 1:56.5 | **1,030.6** | 82% | #16 | 1,164.3 (96%) | 1,419.3 (`Murray Bladethorn`) | 95.70% | 75 (38.6) | 47.17s | 0 | Botched opener (`DM` pre-bleeds, `4.95s` idle in Frenzy Pot), `16.22%` Hemo miss/parry, `0` Vanish, `Prep` at `01:49.70` (`6.8s` TTD). |
| **F7** | Ancient of Decay | 1:13.7 | **1,072.4** | **95%** | **#2** | 1,053.6 (94%) | 1,404.8 (`Established Vl`) | 96.85% | 49 (39.9) | 29.39s | 0 | **Best fight of night** — beat mirror Pikz & placed `#2` raid overall; still only `4` DMs (`3.3` CPM) & `7.73s` gap at `00:35.28`. |
| **F9** | Time-Lost Battalion | 2:29.3 | **680.7** | 61% | #14 | 764.1 (84%) | 1,022.6 (`Ananas Jaffa`) | 91.18% | 78 (31.4) | 74.23s | 0 | Only `6` DMs (`2.4` CPM), `68.2%` Garrote (`60.9s` gap), `60.0%` GS & `10.26%` Hemo miss/parry, `0` Prep, held 2nd Frenzy Pot. |
| **F14** | Sylvestris and Stormwraith | 2:28.3 | **935.7** | 83% | #15 | 1,012.2 (94%) | 1,282.5 (`Threeraqi Exhausted`) | 97.17% | 91 (36.8) | 58.80s | 0 | Opened with `Cheap Shot` (`00:03.15`), delayed Frenzy Pot to `01:34.1`, `9th DM` unexploded (`4.89s` TTD), `Prep` with no 2nd Vanish. |
| **F20** | Priestess of the Eclipse | 1:35.7 | **1,026.4** | **92%** | #15 | 1,050.0 (94%) | 1,416.2 (`Cron Ics`) | 97.64% | 58 (36.4) | 45.05s | 0 | Clean opener & `92%` parse, but only `5` DMs (`3.1` CPM), `6` Shanks (`25.6s` max gap), `0` Vanish/Prep, `8.55s` gap at `00:34.40`. |
| **F24** | The Restoration of Ala'ro | 3:44.1 | **560.3** | **43%** | #16 | 641.7 (66%) | 1,094.1 (`Slezi Docheri`) | 72.07% | 94 (25.2) | 148.90s | **1** | **Preventable death** at `01:01.38` eating 3 `Lunar Rage` ticks while casting GS/Garrote (`~47.4s` lost); `0` Frenzy Pots, `0` Vanish. |
| **F27** | Tracker Stillwind | 2:10.9 | **946.7** | 81% | #16 | 1,062.3 (95%) | 1,293.6 (`Apoc Il`) | 97.92% | 77 (35.3) | 61.31s | 0 | `10.26%` Hemo miss/parry, `48.1s` Garrote gap (`77.5%`), `0` Prep, held 2nd Frenzy Pot (`130.9s`), `9.67s` & `8.54s` Freezing Trap gaps. |
| **F30** | Old Gloomlurker | 2:03.2 | **707.4** | **40%** | #18 | 1,029.8 (94%) | 1,332.6 (`Masa Bosh`) | 95.31% | 72 (35.1) | 60.73s | 0 | **Alive collapse (`-322.4` vs Pikz):** `5.72s` pull AFK, unexploded add DM (`01:31.36`), Rupture `44s` gap + `2.67s` clip, `26.4%` Melee miss, no Chili. |
| **F36** | Gharalis the Abyssal | 1:29.7 | **831.9** | 82% | #16 | 827.7 (82%) | 1,159.6 (`Apoc Il`) | 93.46% | 55 (36.8) | 35.29s | 0 | Beat mirror Pikz (`+4.2 DPS`); `11.09s` tail idle largely forced by `8.01s` `Piercing Wail [1287735]` at `01:20.03`, `0` Vanish before Prep. |
| **F41** | Kathris the Haunted | 2:13.8 | **646.2** | **54%** | #14 | 959.7 (95%) | 1,339.6 (`Apoc Il`) | 97.13% | 66 (29.6) | 77.76s | 0 | **Alive collapse (`-313.5` vs Pikz):** `23.96s` stall (`00:26.6–00:50.6`), `47.8%` Rupture / `60.6%` Garrote, `6` DMs, `0` Vanish/Prep, `7` WF hits. |
| **F43** | Council of Thorns | 4:11.9 | **761.6** | **42%** | #15 | 772.5 (45%) | 1,267.0 (`Nameless One`) | 98.81% | 151 (36.0) | 96.64s | 0 | **4/4 clutch Tranquility Kicks** (`0.79–1.17s`), but `16` vs `22` DMs (`16th` unexploded `5.03s` TTD), `1.01s` Rupture clip, `0` Vanish, `1/2` Pots. |
| **F44** | Nythus the Dreambound | 3:42.2 | **260.6** | **3%** | #15 | 1,156.6 (83%) | 1,458.6 (`Reiju Chwan`) | 32.21% | 40 (10.8) | 188.06s | **1** | **Catastrophic threat/knockback 1-shot** (`6,670` Melee at `00:57.33` after `Unstable Dream` + `Evisc`/`DM`), dead `164.9s` (`-100.6` raid Boss DPS!). |
| **F46** | The Wild King | 3:40.1 | **1,011.6** | 75% | **#3** | 1,084.8 (90%) | 1,362.9 (`Noddle Xd`) | 98.74% | 129 (35.2) | 94.06s | 0 | `#3` raid overall, but `-115.7 DPS` behind Pikz on `Death Mark` alone (`13` vs `19`), `5` Eviscerates, `0` Vanish, `1/2` Frenzy Pots, `6.30s` gap post-Prep. |
| **ALL BOSSES** | **13 Hyjal Bosses Combined** | **32:59.5** | **761.8** | **64.1%** | — | **950.1 (85.5%)** | **1,297.6 avg `#1`** | **91.4% avg** | **1,035 (31.4)** | **1,017.40s** | **2** | **`-188.4 DPS` vs mirror:** `-100.6` F44 death + `-9.2` F24 death + `-78.6` alive execution deficit (`863.8` vs `965.3` on 11 alive bosses). |
| **TRASH** | **ALL_TRASH_COMBINED (25 Pulls)** | **19:32.4** | **484.6** | — | — | **~412.5** | — | **78.8% avg** | **606 (31.0)** | **595.69s** | **0** | **Beat Pikz by `+72.1 DPS`** via Combat `Blade Flurry` dual-spec on 8 AoE pulls (`640 DPS` avg), despite `3` AFK pulls (`F15, F33, F35`) & `6` unexploded DMs. |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2.1 Understanding Rogue Energy Cadence vs True Dead Gaps (`1,017.40s` Boss / `595.69s` Trash)
A Subtlety Rogue operates on a `1.0s` GCD gated by `20` energy per `2.0s` tick (`10` energy/s baseline), boosted by `Shank [1329549]` (`10s` CD energy refund + `Boot Knife [1329285]` finisher discount), `Ruthlessness [14156]`, `Eureka! [1259812]`, and `Restore Energy [9512]` (Thistle Tea). Because pooling `35` energy for back-to-back `Hemorrhage` casts naturally creates `2.5–3.5s` intervals, raw `>2.5s` gaps MUST be decomposed into **three distinct buckets** (computed directly across all `1,658` cast events without top-20 truncation):

- **Bosses (`1,017.40s` total `>2.5s`):**
  1. **Death Floor Downtime:** **`203.88s`** (`F24` `37.82s` until post-rez Firewater + `F44` `166.06s` tail dead).
  2. **Alive Extended Dead Gaps (`>=4.00s`):** **`401.43s` across `65` gaps** — a mix of forced boss CC/movement (F36 `Piercing Wail` `8.01s`, F41 `Soul Rip`/`Aura of Fear` `15.6s`, F27 `Freezing Trap` `8.7s`, F46 `Fixate` `12.7s`) and massive unforced rotational stalls (`F1 00:08.88–00:13.82` `4.95s` idle during Frenzy Pot, `F1 01:25.00–01:32.59` `7.60s`, `F7 00:35.28–00:43.01` `7.73s`, `F30 00:00.00–00:05.72` `5.72s` pull delay + `00:21.81–00:27.94` `6.13s`, `F41 00:26.62–00:50.58` `23.96s` collapse, `F43 02:00.26–02:07.98` `7.73s`, `F46 02:36.51–02:42.81` `6.30s` post-Prep).
  3. **Energy-Starved Micro-Gaps (`2.50–3.99s`):** **`412.08s` across `137` gaps** — heavily inflated because Mega Pìnt drifted `Shank` (`129/172` boss casts), wasted energy on `55` `Ghostly Strike` casts and `37` `Eviscerates`, and missed `8` second `Major Frenzy Potions`.
- **Trash (`595.69s` total `>2.5s`):** **`311.30s`** across `45` gaps `>=4.00s` + **`284.39s`** across `90` gaps `2.50–3.99s`.

### 2.2 Complete Per-Boss GCD, Rotation & Cooldown Forensic Table (All 13 Bosses)

| Fight | GCD / Off-GCD (GCD/m) | 1st Cast / Tail Idle | `>2.5s` Total (`>=4s` Alive / Death) | `Death Mark` Cast/Hit (Max*) | `Shank` (Max*) | `Garrote` Up% (Casts) | `Rupture` Up% (Casts) | `Van` / `Prep` / `Pot` | `Evis` / `GS` | `Hemo` Miss% | Worst Dead Gaps (`MM:SS.ss`) & Mechanical vs Laziness Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **F1** | 68 / 7 (35.0) | 0.93s / 0.53s | 47.17s (`21.0s` / `0s`) | **8/8** (11) | 9 (11) | **69.6%** (3) | **71.6%** (4) | `0`/`1`/`1` | 2 / **4** | **16.22%** | `00:08.88–00:13.82` (`4.95s`, **unforced** in Frenzy Pot!), `01:25.00–01:32.59` (`7.60s`, Treant/Force of Nature). Opener `DM` pre-bleeds, `Rupture` delayed to `00:19.8`. |
| **F7** | 43 / 6 (35.0) | 0.78s / 1.88s | 29.39s (`17.6s` / `0s`) | **4/4** (7) | 6 (7) | 88.8% (3) | 83.8% (3) | `0`/`0`/`1` | 3 / 2 | 0.00% | `00:35.28–00:43.01` (`7.73s`, post-Spore Explosion `00:31.8`), `00:16.22–00:21.95` (`5.73s`, Rotting Breath). Cleanest opener (`00:00.78 Premed → 00:01.59 Garrote`). |
| **F9** | 71 / 7 (28.5) | 0.40s / 4.74s | 74.23s (`49.2s` / `0s`) | **6/6** (14) | 8 (15) | **68.2%** (4) | 78.3% (6) | `1`/`0`/`1` | 2 / 5 | **10.26%** | `02:00.16–02:08.51` (`8.35s`, movement after Sprint), `02:12.96–02:19.54` (`6.58s`, **unforced**), `00:57.34 GS → 01:02.19 Vanish` (wasted GS!). `60.0%` GS miss. |
| **F14** | 80 / 11 (32.4) | 0.59s / 0.38s | 58.80s (`16.4s` / `0s`) | **9/8** (14) | 12 (14) | 80.5% (5) | 87.9% (6) | `1`/`1`/`1` | 3 / 5 | 5.13% | Opened `Cheap Shot` (`00:03.15`), `DM` pre-bleed (`00:07.15`), Pot delayed to `01:34.1`, `00:38.55–00:45.38` (`6.83s` Elune's Grace → Vanish), `02:23.45` DM unexploded (`4.89s` TTD). |
| **F20** | 52 / 6 (32.6) | 0.40s / 0.07s | 45.05s (`19.0s` / `0s`) | **5/5** (9) | 6 (9) | 84.7% (3) | 74.0% (4) | `0`/`0`/`1` | 2 / 3 | 3.57% | `00:34.40–00:42.95` (`8.55s`, Starfall/Collapsing Star dodge), `00:23.34–00:29.81` (`6.46s`, Collapsing Star). Zero Vanish/Prep. |
| **F24** | 82 / 12 (22.0) | 0.09s / 0.48s | 148.90s (`65.2s` / `37.8s`) | **6/6** (18) | 9 (18) | N/A† (7) | N/A† (5) | `0`/`1`/`0` | **7** / 6 | N/A† | **Died `01:01.38`** (`Lunar Rage` x3), `01:00.82–01:48.17` (`47.35s` out), `01:50.17–02:09.83` (`19.66s` wave transition), **`0` Frenzy Pots**, `7` Evisc, `Prep` at `03:29.03` w/ `0` Vanish. |
| **F27** | 70 / 7 (32.1) | 0.40s / 0.34s | 61.31s (`23.2s` / `0s`) | **8/8** (12) | 9 (13) | 77.5% (4) | 84.1% (5) | `1`/`0`/`1` | 2 / 3 | **10.26%** | `01:32.98–01:42.66` (`9.67s`) & `01:02.39–01:10.93` (`8.54s`) — `Freezing Trap [1294444]` (`5x`, `6.65%` = `8.7s`), `48.1s` Garrote drought, `0` Prep, `1/2` Pots. |
| **F30** | 66 / 6 (32.1) | **5.72s** / 1.10s | 60.73s (`36.6s` / `0s`) | **6/5** (12) | 10 (12) | 82.0% (6) | **61.9%** (5) | `1`/`0`/`1` | 2 / 5 | 3.13% | **`5.72s` pull AFK** (no Stealth/Premed), `00:21.81–00:27.94` (`6.13s` **unforced**), `01:20.31–01:28.35` (`8.04s` add swap), `01:31.36` DM unexploded on add, **`2.67s` Rupture clip** (`01:47.64→01:50.31`), `26.42%` Melee miss. |
| **F36** | 47 / 8 (31.4) | 1.26s / **11.09s** | 35.29s (`21.5s` / `0s`) | **5/5** (8) | 7 (9) | 78.0% (3) | 73.6% (3) | `0`/`1`/`1` | 3 / 2 | 4.17% | `01:18.62–01:29.71` (`11.09s` tail: `8.01s` forced by `Piercing Wail [1287735]` at `01:20.03`), `00:22.8–00:28.3` (`5.47s`), `Prep` at `00:39.46` w/ `0` Vanish. |
| **F41** | 59 / 7 (26.5) | 0.41s / 2.38s | 77.76s (`58.9s` / `0s`) | **6/6** (13) | 8 (13) | **60.6%** (3) | **47.8%** (3) | `0`/`0`/`1` | 2 / 4 | 0.00% | **`23.96s` collapse** (`00:26.62–00:50.58`: only 1 Sprint + 1 Hemo; `Soul Rip` `5.0s` + `Aura of Fear` `10.6s`), `01:53.11–02:07.42` (`14.32s` w/ Healing Pot), `0` Vanish/Prep, `1/2` Pots. |
| **F43** | 140 / 11 (33.3) | 0.69s / 2.02s | 96.64s (`20.5s` / `0s`) | **16/15** (24) | 22 (24) | 84.0% (8) | 86.9% (11) | `0`/`1`/`1` | 3 / **7** | 3.03% | **4/4 Kicks** (`00:42.13, 01:26.09, 02:50.75, 03:13.85`), but **`1.01s` Rupture clip** (`01:45.28→01:46.30`), `04:06.91` DM unexploded (`5.03s` TTD), `0` Vanish, `1/2` Pots, `02:00.26–02:07.98` (`7.73s`). |
| **F44** | 34 / 6 (9.2) | 0.99s / **166.06s** | 188.06s (`5.2s` / `166.1s`) | **3/3** (5) | 4 (6) | 24.3% (2) | 19.8% (2) | `0`/`0`/`1` | 1 / 2 | 5.00% | `00:28.08–00:33.32` (`5.24s` Bramble root → Escape Artist), then **1-shot dead at `00:57.37`** (`166.06s` tail idle = `74.2%` of fight dead). |
| **F46** | 120 / 9 (32.7) | 1.55s / 0.66s | 94.06s (`47.1s` / `0s`) | **13/13** (21) | 19 (21) | 85.1% (7) | 78.7% (8) | `0`/`1`/`1` | **5** / **7** | 5.00% | `01:11.06–01:18.36` (`7.30s`, Savage Slam/Fixate), `02:36.51–02:42.81` (`6.30s` **unforced** right after `Prep → Premed`!), `0` Vanish, `1/2` Pots, `5` Eviscerates. |
| **TOTAL** | **932 / 103 (28.2)** | **1.14s avg** | **1,017.40s (`401.4s` / `203.9s`)** | **95/92** (`168`*) | **129** (`172`*) | **78.4%‡** (58) | **76.4%‡** (65) | **`4`/`6`/`12`** (`20`*) | **37 / 55** | **5.45% ALL** | **Only 56.5% of benchmark `Death Mark` volume, 75.0% of `Shank` volume, 60.0% of `Major Frenzy Potion` windows, and 4 total boss `Vanishes`.** |

*\*Theoretical max `Death Mark` & `Shank` casts computed on alive fight time at `10.5s` benchmark cadence (Pikz Xo & `#1` Murray/Noddle achieve `5.1–5.9` CPM = `10.1–11.7s` intervals), excluding the final `6.0s` for `Death Mark`. †F24 ability damage table omitted uptime percentages; cast counts verified 100% from millisecond cast events. ‡Duration-weighted uptime across the 11 alive bosses with damage tables (all-12 weighted including F44 death: `71.51%` Garrote, `69.26%` Rupture, `30.29%` Death Mark).*

### 2.3 Specific Rotational Failures Proved by Millisecond Timestamps
1. **Unexploded `Death Mark [sp=1325758]` Casts (9 Total: 3 on Bosses + 6 on Trash):**
   - **F14 (`02:23.45`):** Cast `Death Mark` on Sylvestris with **`4.89s` TTD** before kill (`02:28.34`) → `9` casts / `8` hits (`0` dmg).
   - **F30 (`01:31.36`):** Cast `Death Mark` on `Mist-Forgotten Horror (id=121)`; final cast on that add was `01:35.75` (`+4.39s`) before it died `<6.0s` → `6` casts / `5` hits (`0` dmg).
   - **F43 (`04:06.91`):** Cast `Death Mark` on `Mave Whisperwind` with **`5.03s` TTD** before kill (`04:11.94`) → `16` casts / `15` hits (`0` dmg).
   - **Trash (`39` casts / `33` hits = 6 unexploded):** Most egregious was **F26 Snow Giant (`00:16.55`)** cast with **`0.11s` left in the pull** (`00:16.66`), plus `F19` Frostsaber (`00:08.19`, last cast `+1.03s`) and `F22` Frostsaber (`02:05.65`, last cast `+4.61s`).
2. **Double-Clipped `Rupture [sp=11275]` (Overwriting Fresh 21s Bleeds):**
   - **F43 Council (`01:45.28` → `01:46.30`):** Cast `Rupture` back-to-back **1.01 seconds apart** on the exact same target (`Mave Whisperwind`), lighting 5 CP and energy on fire.
   - **F30 Old Gloomlurker (`01:47.64` → `01:50.31`):** Cast `Rupture` **2.67 seconds apart** on `Old Gloomlurker` — after previously letting `Rupture` sit completely absent for **`43.97s`** (`00:14.8` → `00:58.8`)!
3. **`Death Mark` Fired With Missing Bleeds (Throwing Away the 2x Bleed Multiplier):**
   - In Classic+ Forever, `Garrote` (`27.0s`, 9 ticks) and `Rupture` (`~21s`, ~10.5 ticks) feed into `Death Mark` at **2x storage rate**. Across `95` boss `Death Mark` casts, **`30` (31.6%)** were cast with no active `Rupture`, **`11` (11.6%)** with no active `Garrote`, and **`4`** with **ZERO bleeds active**: `F1 00:03.63` (Bandalar), `F9 01:21.95` (Astraea), `F14 00:07.15` (Sylvestris), and `F43 04:06.91` (Mave).
4. **Botched Openers & `Preparation [sp=14185]` Misuse:**
   - **F1 Bandalar:** `00:00.93 Premeditation` → **`2.70s` dead gap** → `00:03.63 Eureka! + Death Mark` (0 bleeds!) → `00:04.64 Ghostly Strike → 00:05.64 Garrote` (never even Stealth-opened!) → `00:08.88 Major Frenzy Potion` → **`4.95s` dead gap** (`00:08.88–00:13.82`) burning a sixth of his Frenzy Potion AFK → first `Rupture` finally landed at **`00:19.8`**! Then pressed `Preparation` at **`01:49.70`** (`6.8s` before boss death) without ever casting `Vanish`.
   - **F14 Sylvestris:** Opened with `00:03.15 Cheap Shot` instead of `Garrote`, delaying `Garrote` until `00:11.78` and `Major Frenzy Potion` until `01:34.1`!
   - **F30 Old Gloomlurker:** First cast at **`00:05.72`** (`Ghostly Strike`), zero Stealth opener, zero `Premeditation` until `00:49.54`.
   - **5 of 6 `Preparation` Bosses Had ZERO `Vanish` (`F1, F24, F36, F43, F46`):** Mega Pìnt used `Preparation` solely as a `Premeditation` reset (`F36 00:39.46→00:39.87`, `F43 00:46.90→00:47.12`, `F46 02:36.23→02:36.51`, `F24 03:29.03→03:29.25`) — and on the one boss where he DID `Vanish` + `Prep` (`F14`: `Vanish 00:45.38`, `Prep 01:39.96`), he **never cast the reset 2nd Vanish**! Even worse, on `F9` (`00:57.34 GS → 01:02.19 Vanish`) and `F14` (`00:38.55 GS → 00:45.38 Vanish`), he burned `Ghostly Strike` right before `Vanish`.
5. **Cancelled Casts:** Only **1** cancelled cast across all 38 fights — `F37 Ancient Protector` (`00:18.50`, cancelled `Dense Dynamite [23063]`, followed by a `7.33s` dead gap).

### 2.4 All 25 Hyjal Trash Pulls Forensic Audit (`1,172.4s`, `606` Casts, `484.6` Trash DPS)

| Pull | Pack | Dur | Spec Mode | DPS | Active % | Rank | Casts (CPM) | 1st Cast / Tail | Dead `>2.5s` | Key Trash Findings (`SnD` / `BF` / `DM` / Errors) |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| **F3** | Steelbark Ancient | 54.4s | Subtlety | 193.8 | 91.3% | #17 | 36 (39.7) | 3.45s / 0.52s | 20.3s | High-armor tree; `3` DM, `0` SnD. |
| **F4** | Druid of the Claw | 115.9s | Subtlety | 487.3 | 96.4% | #18 | 69 (35.7) | 1.09s / 0.65s | 55.6s | `5` DM, `3` off-GCD `Pick Pocket` macros (`0.00–0.03s` pre-Garrote, harmless). |
| **F5** | Druid of the Claw | 25.7s | Subtlety | 600.5 | 76.7% | #16 | 13 (30.3) | **5.69s** / 0.88s | 13.2s | `5.69s` late to pull; `1` DM. |
| **F6** | Druid of the Claw | 71.4s | Subtlety | 525.1 | 90.3% | #17 | 40 (33.6) | 2.15s / 1.64s | 36.3s | `2` DM, `36.3s` dead gaps (`>50%` of pull). |
| **F10** | Huntress | 3.2s | Subtlety | 616.3 | 95.9% | #13 | 3 (56.1) | 0.13s / 0.04s | 0.0s | Instant `0.13s` snap-engagement (`3` Hemos). |
| **F11** | Blackthorne Sentinel | 39.4s | Subtlety | 645.0 | 84.7% | #15 | 22 (33.5) | **5.23s** / 1.31s | 19.1s | `5.23s` late pull. |
| **F12** | Druid of the Claw | 38.9s | **Combat (BF)** | **829.1** | 92.0% | #15 | 21 (32.4) | 2.90s / 1.30s | 19.2s | **Dual-spec swap!** `1` BF, `1` CB, `2` SnD, `13` SS — huge cleave spike. |
| **F13** | Druid of the Claw | 56.8s | **Combat (BF)** | 578.9 | 93.9% | #16 | 30 (31.7) | 3.29s / 0.55s | 27.5s | `2` SnD, `15` SS (`BF` on CD from F12). |
| **F15** | Lady Starsong / Elder | 11.7s | **AFK** | **0.0** | **0%** | — | **0 (0.0)** | — | 0.0s | **100% AFK** (likely swapping back to Subtlety after F14). |
| **F16** | Lady Starsong / Elder | 17.1s | Subtlety | **108.5** | **11.8%** | #14 | **3 (10.5)** | **14.52s** / 0.64s | 14.5s | **14.52s late** — arrived for the final `2.6s` of the pull. |
| **F17** | Blackthorne Sentinel | 28.9s | **Combat (BF)** | **830.6** | 76.6% | #15 | 18 (37.4) | 1.93s / 0.84s | 12.6s | **Best trash pull:** `1` BF, `1` CB, `1` SnD, `6` SS. |
| **F18** | Ancient Protector | 30.4s | **Combat (BF)** | 522.1 | 70.5% | #15 | 15 (29.6) | **7.89s** / 0.89s | 11.9s | `7.89s` late pull; `2` SnD, `1` Vanish (only trash Vanish!). |
| **F19** | Elder Frostsaber | 83.8s | Subtlety | 409.4 | 70.8% | #15 | 40 (28.6) | 4.83s / **5.87s** | 52.5s | `52.5s` dead gaps (`62.6%` of pull), `00:08.19` DM wasted on dying add. |
| **F22** | Snow Giant | 159.4s | Subtlety | 420.4 | 79.4% | #17 | 77 (29.0) | 3.87s / 1.41s | **90.5s** | `90.5s` dead gaps (`56.8%` of pull), `02:05.65` DM on dying Frostsaber. |
| **F23** | Stone Giant | 44.6s | Subtlety | 514.0 | 84.8% | #16 | 25 (33.6) | 4.52s / 0.41s | 20.9s | `2` DM, `4.52s` pull delay. |
| **F25** | Blackthorne Ranger | 34.5s | Subtlety | 519.8 | 75.4% | #15 | 16 (27.8) | **8.38s** / 0.81s | 18.7s | `8.38s` pull delay. |
| **F26** | Snow Giant | 16.7s | Subtlety | 495.5 | 73.5% | #15 | 10 (36.0) | 1.04s / 0.11s | 9.5s | **Unexploded DM at `00:16.55`** (`0.11s` TTD!). |
| **F28** | Lady Starsong / Elder | 111.9s | Subtlety | 433.6 | 83.7% | #18 | 55 (29.5) | 3.35s / 2.82s | **63.2s** | `63.2s` dead gaps (`56.5%`), only `3` DMs in `112s`. |
| **F29** | Old Gloomlurker (pack) | 8.7s | Subtlety | 59.3 | 0.0% | #1 | 5 (34.4) | 1.97s / 1.30s | 0.0s | Pre-boss reset/scuff pull (`5` casts). |
| **F33** | Underdusk Frenzy | 5.4s | **AFK** | **0.0** | **0%** | — | **0 (0.0)** | — | 0.0s | **100% AFK** (short 5s pack). |
| **F35** | Underdusk Frenzy | 5.0s | **AFK** | **0.0** | **0%** | — | **0 (0.0)** | — | 0.0s | **100% AFK** (short 5s pack). |
| **F37** | Ancient Protector | 95.7s | **Combat (BF)** | **404.0** | 76.7% | #18 | 41 (25.7) | **8.29s** / 0.46s | **61.9s** | `8.29s` late, **cancelled `Dense Dynamite` (`00:18.50`)**, `10.49s` & `8.85s` AFK gaps, `4` SnD, `1` BF. |
| **F38** | Stone Giant | 26.2s | **Combat (BF)** | 649.0 | 84.9% | #17 | 15 (34.4) | 3.93s / 0.66s | 11.1s | `1` SnD, `9` SS. |
| **F39** | Druid of the Claw | 52.8s | **Combat (BF)** | **761.2** | 93.1% | #17 | 33 (37.5) | 2.23s / 1.50s | 18.2s | Strong cleave: `1` BF, `1` CB, `3` SnD, `14` SS. |
| **F40** | Druid of the Claw | 33.9s | **Combat (BF)** | 551.7 | 90.2% | #16 | 19 (33.6) | 0.82s / 0.75s | 18.8s | `2` SnD, `9` SS. |

**Trash Summary:** Smart Combat `Blade Flurry` dual-spec swapping (`640 DPS` avg across 8 cleave pulls vs `429 DPS` across 14 Subtlety pulls) carried Mega Pìnt `+72.1 DPS` ahead of mirror Pikz Xo on trash (`484.6` vs `~412.5`), but slow pull engagement (`5.2–14.5s` late on `F5, F11, F16, F18, F25, F37`), `3` zero-cast pulls (`F15, F33, F35`), `6` unexploded trash Death Marks, and `595.7s` of `>2.5s` gaps left another `+80–100` Trash DPS untouched.

---

## Section 3: Spec-Specific Deep Forensic Audits & Mirror / `#1` Forever Benchmark Diff

### 3.1 Classic+ Forever Subtlety Meta Verification — The 0-Slice-and-Dice Question Answered
**Verdict: 0 `Slice and Dice [sp=6774]` on Subtlety bosses is NOT a bug — it is the verified `#1` Classic+ Forever Subtlety meta.**
- `#1` Bandalar **Murray Bladethorn** (`1,419.3 DPS`): **`0` Slice and Dice casts.**
- `#1` Wild King **Noddle Xd** (`1,362.9 DPS`): **`0` Slice and Dice casts.**
- Same-raid mirror **Pikz Xo** (`950.1 Boss DPS`, `96%` F1 / `90%` F46): **`0` Slice and Dice casts on F1, F43, F46.**
- **Mega Pìnt**: **`0` Slice and Dice on all 13 Subtlety bosses**, and **`17` Slice and Dice casts** when dual-spec swapped to Combat (`Sinister Strike` + `Blade Flurry`) on 8 trash pulls (`F12, F13, F17, F18, F37–F40`).
- **Why:** In Classic+ Forever, `Death Mark [sp=1325758]` (6s damage-storage detonation with **2x bleed storage**) + `Shank [sp=1329549]`/`Boot Knife [sp=1329286]` + `Blood Splatter [sp=1329256]` makes channeling 100% of combo points into `90–97%` `Garrote`/`Rupture` and `5.1–5.9 CPM` `Death Mark` strictly superior to spending combo points on `Slice and Dice`. Mega Pìnt's boss problem is **not** 0-SnD — it is failing to convert those saved combo points into `Death Mark` (`2.88` CPM) and `Garrote`/`Rupture` (`78.4%`/`76.4%`)!

### 3.2 Talent Tree Audit: Mega Pìnt (`12/8/31`) vs `#1` Zone 3002 (`13/7/31`)
Both `#1` Murray Bladethorn (Bandalar `1,419.3`) and `#1` Noddle Xd (Wild King `1,362.9`) run **`13/7/31`**, exposing **two glaring DPS talent leaks** in Mega Pìnt's `12/8/31`:

| Talent (`sp=`) | Mega Pìnt (`12/8/31`) | `#1` Murray (`13/7/31`) | `#1` Noddle (`13/7/31`) | Forensic Impact |
|---|---|---|---|---|
| **Lethality `[14128]`** | **1/2** | **2/2** | **2/2** | **Direct DPS Loss:** Missing half of Lethality's crit-damage bonus on `Hemorrhage`, `Ghostly Strike`, and builders across `680+` casts. |
| **Elusiveness `[13981]`** | **0/2** | **2/2** | **2/2** | **Major CD Loss:** Reduces `Vanish` & `Evasion` cooldowns — enabling multi-Vanish boss fights without waiting 5 minutes. |
| **Precision `[13705]`** | 3/3 | 2/3 | 2/3 | Over-investing `3/3` in Combat locks out the 13th Assassination point (`2/2 Lethality`) when gear + `Grimstitch 2P` already cap yellow Hit! |
| **Heightened Senses `[30894]`** | **2/2** | 0/2 | 0/2 | Pure PvP filler (stealth detection / ranged dodge) stealing 2 points straight out of **`2/2 Elusiveness`**. |
| **Quick Getaway `[1310728]`** | 2/2 | 1/2 | 1/2 | Extra PvP Sap utility point instead of Subtlety PvE mobility/stealth cadence. |
| **Improved Gouge `[13741]`** | 2/3 | 0/3 (`2/2 Imp EA`) | 0/3 (`2/3 Imp SnD`) | Filler points in Combat/Assassination — `2/2 Imp Expose Armor` (Murray) provides optional raid armor utility if needed. |

### 3.3 Gear, Enchant, Gear Swap (`F1→F24→F46`), Temp Stone & Exact-`sp=` Consumable Audit
- **1 Unenchanted Mandatory Slot (ALL 13 BOSSES):**
  - **F1:** `Head` — `Mask of the Unforgiven` (ilvl 57) — **UNENCHANTED**.
  - **Gear Swap (`F1 → F24`):** Swapped `Head` to newly looted **`Mask of Festering Madness` (ilvl 65, itemId `278237`)** — **ALSO UNENCHANTED for F24–F46!** (Only gear swap all night; bumped ilvl `62 → 63`, Agility `410 → 440`, Crit `112 → 98`). Both `#1` Murray and `#1` Noddle run **`Agility +8 [1508]`** on Head.
- **Sub-Optimal Enchants & Temp Weapon Stones vs `#1`:**
  - **Chest (`Grimstitch Chestpiece`, ilvl 72) & Legs (`Devilsaur Leggings`, ilvl 60):** Both wear **`Attack Power +10 and Armor +40 [8491]`** instead of **`All Stats +4 [1891]`** (Chest) and **`Agility +8 [1508]`** (Legs, scaling with `Blessing of Kings` + crit!) used by both `#1` Murray & Noddle.
  - **Temp Weapon Stones (`Persuader` MH / `Bonescraper` OH):** Mega Pìnt ran `Crusader [1900]` + **`Weighted +8`** (MH) / **`Sharpened +8`** (OH). **BOTH `#1` Murray Bladethorn AND `#1` Noddle Xd ran `Crusader` + `Critical +2%` on BOTH weapons (`+4%` melee crit!)** — massively outscaling `+8` flat weapon damage for a `2/2 Lethality` bleed/crit/Death Mark spec (and temp stones stack with `Instant Poison VI` / `Deadly Poison IV` and `Windfury Totem` in Forever!).
  - **Shoulder (`Grimstitch Spaulders`, ilvl 70):** Unenchanted (Murray runs `+5 Nature Resistance [2486]` for Hyjal survivability; Noddle runs none). All other enchantable slots (`Neck +5 Agi`, `Back +5 Agi`, `Wrist +9 Agi`, `Hands +10 Agi`, `Feet +7 Agi`, `Weapons Crusader`) are properly enchanted.
- **Exact-`sp=` Flask & Consumable Audit (13 Bosses):**
  - **WRONG HYJAL FLASK — `Flask of Natural Accuracy [sp=1293740]` (`+30 Stam + 2% Hit`, `100%` all 13 bosses):** Mega Pìnt already has **`9–10%` Hit** without a flask (`3/3 Precision [13705]` `3%` + `Grimstitch 2P Bonus [sp=1300956]` `1%` + `Devilsaur 2P` `2%` + `Don Julio's Band` `1%` + `Cutthroat's Signet` `1%` + `Mask of the Unforgiven` `2%` / `Mask of Festering Madness` `1–2%`). He was the **ONLY raider in the entire 20-man raid** drinking `Natural Accuracy` while 3 other melee + `#1` Murray Bladethorn drank **`Flask of Natural Aggression [sp=1293741]` (`+30 Stam + 2% Crit`)**!
  - **Stat Food & Chili — VERIFIED ACTIVE:** `Well Fed [sp=1248420]` (`100%` all 13 bosses — identical to `#1` Murray & Noddle!) + `Well Fed XP Boost [sp=1243969]` (`100%`) + **`Dragonbreath Chili [sp=15851]`** (`11,137` dmg / `160` hits across trash & 11/12 logged bosses; only dropped on **F30 Old Gloomlurker**!).
  - **Elixirs & Potions:** `Elixir of the Mongoose [17538]` (`100%` on 12 bosses, `83.0%` on F24 because he re-popped it immediately after rez!), `Winterfall Firewater [17038]` (`100%` on 12 bosses, `83.4%` F24 post-rez), `Juju Power [16323]` (`100%` all 13 bosses), `Restore Energy [9512]` (Thistle Tea, **`13/13` bosses**!). **CRITICAL LEAK:** **`Major Frenzy Potion [sp=1251940]` = only `12/20` possible boss casts** (`0/2` on F24, delayed to `01:34.1` on F14, and skipped 2nd pot on `F9, F14, F27, F41, F43, F46` vs Pikz Xo's `18` pots!).
  - **Engineering Bombs:** Used `10` `Goblin Sapper Charges [13241]` (`18,809` dmg) + `16` `Dense Dynamites [23063]` (`25,204` dmg), but **`0` `SAF-T Clever Dynamite [1269282]`** (Pikz Xo did `40.8 DPS` on F43 alone with 3 `SAF-T Clever Dynamites` vs Mega Pìnt's `17.1 DPS` with 2 `Dense Dynamites`).
- **Raid Buff Context (Honest Attribution):** Mega Pìnt had **`0% Battle Shout [11551]` on 8 of 13 bosses** (`F1, F7, F14, F20, F27, F30, F41, F43` — only buffed on `F9, F24, F36, F44, F46`), **`0% Trueshot Aura [20906]` on 10/13**, and **`0% Leader of the Pack [24932]` on 10/13**. Windfury Totem procs were consistent (`334` hits ALL vs Pikz Xo's `352`), except a severe **F41 Kathris** drought (`7` WF hits = `19.6 DPS`). Armor debuffs (`Sunder Armor` `96–99%`, `Faerie Fire` `94–96%`, `Hemorrhage` `96–99%`) were solid raid-wide.

### 3.4 Death Forensics (Millisecond-by-Millisecond 20s Recaps)

#### Death #1 — F24 `The Restoration of Ala'ro` at `01:01.38` (`ts=2724165`) — **100% Preventable Greed**
- **Cause:** `Huntress Sylandris (id=104)` cast `Lunar Rage [sp=1306794]` at `00:46.34` (pulsing AoE). Mega Pìnt switched back onto Sylandris while `Lunar Rage [sp=1306811]` was still active:
  - `00:59.34`: **Lunar Rage Tick #1** hits for **`2,393`** (`HP: 6,357 → 3,964`, `61.5%`).
  - `00:59.83` (`+0.49s`): Instead of stepping out, Mega Pìnt greed-casts **`Ghostly Strike [14278]`** into Sylandris.
  - `01:00.35`: **Lunar Rage Tick #2** hits for **`2,392`** (`HP: 3,964 → 1,572`, `24.4%`).
  - `01:00.82` (`+0.47s`): At `24%` HP, instead of backing out / Vanishing / potting, Mega Pìnt greed-casts **`Garrote [11290]`**.
  - `01:01.35`: **Lunar Rage Tick #3** hits for **`1,572 + 817` overkill** (`2,389` raw) → **DEAD at `01:01.38`!**
- **Unused Defensives:** **`Vanish [1857]` (READY, UNUSED)**, **`Evasion [5277]` (READY — not pressed until `03:35.39`!)**, **`Healing Potion [17534]` (READY — potion CD untouched all fight!)**. Cost **`~47.4s`** dead/rebuffing (`01:00.82` → next combat cast `01:48.17`), dropping him to `43%` (`-81.4 DPS` vs Pikz).

#### Death #2 — F44 `Nythus the Dreambound` at `00:57.37` (`ts=5420708`) — **Catastrophic Threat/Knockback 1-Shot (`-100.6` Raid Boss DPS!)**
- **Cause:** `Nythus the Dreambound (id=138)` began casting `Unstable Dream [sp=1270643]` at `00:50.83` (5.0s cast finishing at `00:55.83`, knocking back/resetting positioning while Mega Pìnt was already ticking under `Rootbound Agony [1270260]` at `5,775 / 6,448` HP):
  - `00:50.17`: Mega Pìnt casts `Death Mark [1325758]` → `00:52.44` pops `Restore Energy [9512]` (Thistle Tea) → chains **5 consecutive Hemorrhages** (`00:51.16, 00:52.17, 00:53.17, 00:54.17, 00:55.16`).
  - `00:55.83 / 00:55.86`: `Unstable Dream [1270643 / 1270810]` fires.
  - `00:56.18`: Mega Pìnt immediately casts **`Eviscerate [11300]`** right as his `00:50.17` **`Death Mark` detonates (~`00:56.17`)** — spiking peak burst threat directly on top of the tank's `Unstable Dream` knockback window!
  - `00:57.33` (`+1.15s`): **Nythus turns and Melee 1-shots Mega Pìnt for `5,775 + 895` overkill (`6,670` raw)** → **DEAD at `00:57.37`!**
- **Unused Defensives:** **`Vanish [1857]` (100% READY, UNUSED)**, **`Feint [11303]` (100% READY, UNUSED)**, **`Evasion [5277]` (100% READY, UNUSED)**. Stayed dead for **`164.87s` (`74.2%` of the fight)**, collapsing to **`260.6 DPS` (`3%` parse)** vs Pikz Xo's `1,156.6 DPS` (`83%`).

### 3.5 Direct Same-Raid Mirror Diff: Mega Pìnt (`761.8`) vs Pikz Xo (`950.1`, `-188.4 Boss DPS`)
Both Rogues ran **`12/8/31` Subtlety**, same ilvl (`62`), same raid kills — yet **Pikz Xo ran `0` flasks, `0` Dragonbreath Chili, and `0` Goblin Sappers** and still beat Mega Pìnt by **`+188.4 Boss DPS`** (`85.5%` vs `64.1%` avg parse):
- **Mirror Gap Decomposition (`-188.4 Boss DPS`):**
  1. **F44 Nythus Death:** **`-100.6` Raid Boss DPS** (`53.4%` of gap).
  2. **F24 Ala'ro Death:** **`-9.2` Raid Boss DPS** (`4.9%` of gap).
  3. **11 Alive Bosses Pure Execution Deficit:** Mega Pìnt averaged **`863.8 DPS` (`71.5%`)** vs Pikz Xo's **`965.3 DPS` (`87.5%`)** = **`-101.4` Alive Boss DPS (`-78.6` Raid Boss DPS, `41.7%` of gap)**!

| Ability / Metric | **ALL** (MP vs Pikz) | **F1 Bandalar** (MP vs Pikz vs `#1` Murray) | **F43 Council** (MP vs Pikz) | **F46 Wild King** (MP vs Pikz vs `#1` Noddle) |
|---|---|---|---|---|
| **Total DPS (Parse%)** | Boss `761.8` vs `950.1` | `1,030.6` (82%) vs `1,164.3` (96%) vs `1,419.3` | `761.6` (42%) vs `772.5` (45%) | `1,011.6` (75%) vs `1,084.8` (90%) vs `1,362.9` |
| **Death Mark `[1325758]`** | `122c/116h` (`105.4`) vs `177c/174h` (`167.7`) | **`8c` (`210.0`)** vs **`11c` (`305.5`)** vs **`11c` (`376.7`)** | **`16c/15h` (`150.0`)** vs **`22c/22h` (`198.5`)** | **`13c` (`182.5`)** vs **`19c` (`298.2`)** vs **`15c` (`343.8`)** |
| **Hemorrhage `[16511]`** | `680c` (`5.45%` ms) vs `891c` (`3.70%` ms) | `37c` (**`16.22%` ms**) vs `35c` (`0.00%` ms) vs `35c` (`5.71%`) | `66c` (`110.2`) vs `70c` (`96.7`) | `60c` (`166.6`) vs `62c` (`173.8`) vs `50c` (`218.4`) |
| **Garrote `[11290]`** | `83c` (`55.2%`) vs `93c` (`67.4%`) | `3c` (**`69.6%`**) vs `4c` (`91.9%`) vs `4c` (`97.0%`) | `8c` (`84.0%`) vs `10c` (`97.5%`) | `7c` (`85.1%`) vs `8c` (`93.1%`) vs `6c` (`87.4%`) |
| **Rupture `[11275]`** | `85c` (`47.2%`) vs `108c` (`59.4%`) | `4c` (**`71.6%`**) vs `6c` (`91.8%`) vs `6c` (`93.4%`) | `11c` (`86.9%`) vs `11c` (`93.4%`) | `8c` (`78.7%`) vs `10c` (`92.8%`) vs `7c` (`82.8%`) |
| **Shank `[1329549]`** | `206c` vs **`258c`** | `9c` vs **`11c`** vs **`11c`** | `22c` vs **`24c`** | `19c` vs `19c` vs `17c` (`176s`) |
| **Eviscerate `[11300]`** | `82c` vs `56c` | `2c` vs `1c` vs **`0c`** | `3c` vs `2c` | **`5c`** vs `1c` vs `2c` |
| **Ghostly Strike `[14278]`** | **`70c`** vs `48c` | **`4c`** vs `2c` vs `2c` | `7c` vs `7c` | **`7c`** vs `6c` vs `4c` |
| **Vanish / Prep** | **`5` / `6`** vs **`17` / `7`** | **`0` / `1`** vs **`2` / `1`** vs **`2` / `1`** | **`0` / `1`** vs **`2` / `1`** | **`0` / `1`** vs **`2` / `1`** vs `1` / `0` |
| **Major Frenzy Pot** | **`12`** vs **`18`** | `1` vs `1` vs `1` | **`1`** vs **`2`** | **`1`** vs **`2`** vs **`2`** |
| **Bombs (DPS)** | `26` (`14.0` ALL) vs `5` (`4.8` ALL) | Sapper+Dense (`14.9`) vs SAF-T (`27.3`) vs SAF-T (`21.9`) | Sapper+Dense (`36.5`) vs **SAF-T (`40.8`)** | Sapper+Dense (`21.1`) vs `0` vs Sap+Dense (`10.8`) |

**The Punchline:** On **F1** (`-95.5 DPS`), **F43** (`-48.5 DPS`), and **F46** (`-115.7 DPS`), **`Death Mark` ALONE accounts for nearly 100% of Mega Pìnt's alive deficit against Pikz Xo** — driven directly by fewer `Vanish` refreshes, lower `Garrote`/`Rupture` uptimes, slower `Shank` cadence, excess `Eviscerate`/`Ghostly Strike` casts, and skipped 2nd `Major Frenzy Potions`.

---

## Section 4: Legitimate Data-Backed Strengths

1. **Trash Dominance & Smart Combat Dual-Spec Swapping (`+72.1 Trash DPS` Ahead of Mirror):** Mega Pìnt beat Pikz Xo on trash (`484.6` vs `~412.5 DPS`, `568,212` dmg) by actively dual-spec swapping into Combat (`Blade Flurry [13877]`, `Sinister Strike [11294]`, `17` `Slice and Dice [6774]`) for 8 multi-target trash pulls, averaging `640 DPS` across them and peaking at **`830.6 DPS` (F17)** and **`829.1 DPS` (F12)**.
2. **Genuine Peak Boss Execution (`F7` 95% `#2` Overall, `F20` 92%, `F46` `#3` Overall):** On clean patchwerk/burst windows when alive, Mega Pìnt proved his ceiling — placing **`#2` raid overall on F7 Ancient of Decay (`1,072.4 DPS`, `95%` parse, beating Pikz Xo's `1,053.6`)**, beating Pikz on **F36 Gharalis (`831.9` vs `827.7`)**, hitting `92%` on **F20 Priestess (`1,026.4`)**, and placing **`#3` raid overall on F46 The Wild King (`1,011.6`)**.
3. **4/4 Clutch `Tranquility` Interrupts on F43 Council of Thorns:** Landed **4 Kicks `[sp=1769]`** on `Mave Whisperwind`'s `Tranquility [sp=1280634]` at `00:42.13` (`0.86s` reaction), `01:26.09` (`1.17s`), `02:50.75` (`0.79s`), and `03:13.85` (`0.83s`) — 3rd-most interrupts in the entire raid (`#1` among Rogues; Pikz Xo had `0` on F43).
4. **High Consumable Effort Where Others Skipped:** Delivered **`13/13` `Restore Energy [9512]` (Thistle Tea)** on every boss, **`10/13` `Goblin Sapper Charges [13241]`** (`18.8k` dmg), **`16` `Dense Dynamites`** (`25.2k`), `100%` `Well Fed [1248420]` + `Juju Power [16323]` + `Mongoose [17538]` + `Firewater [17038]`, **`Dragonbreath Chili [15851]`** (`11.1k` dmg), and immediately re-popped `Firewater` (`01:38.64`) + `Mongoose` (`01:39.46`) after his F24 battle-rez.
5. **Verified Classic+ Forever Subtlety Core Compliance:** Correctly ran `0` Slice and Dice on all 13 Subtlety bosses (matching `#1` Murray, `#1` Noddle, and Pikz Xo) and maintained `94–99%` `Hemorrhage` debuff uptime on clean fights (`F1 94.3%`, `F14 97.0%`, `F43 98.7%`, `F46 98.6%`).

---

## Section 5: Brutally Honest Priority Action Plan (11 Timestamp-Backed Fixes Ranked by ROI)

1. **Eliminate Preventable Threat & AoE Greed Deaths (`+109.8` Raid Boss DPS Potential):**
   - **F44 Nythus (`00:57.37`):** The moment Nythus begins `Unstable Dream [1270643]` (`00:50.83–00:55.83`), **hold `Eviscerate` and press `Vanish [1857]` or `Feint [11303]`** before your `Death Mark` detonates (`00:56.17`). Getting 1-shot by a `6,670` Melee with `Vanish`, `Feint`, and `Evasion` untouched cost `-100.6` Boss DPS across the whole raid.
   - **F24 Ala'ro (`01:01.38`):** Step out of `Huntress Sylandris`'s `Lunar Rage [1306811]` after Tick #1 (`00:59.34`, `2,393`) — NEVER stand inside pulsing AoE to cast `Ghostly Strike` (`00:59.83`) and `Garrote` (`01:00.82`) at `24%` HP while `Vanish`, `Evasion`, and potion CD sit idle.
2. **Drive `Death Mark [sp=1325758]` From `2.88` CPM to `5.2–5.8` CPM (`+90 to +120` Alive Boss DPS):**
   - Treat `Death Mark` as a rigid `10.5s` priority finisher once `Garrote` + `Rupture` are rolling. You cast only `95/168` possible boss `Death Marks` (`8` vs `11` on F1 `-95.5 DPS`; `16` vs `22` on F43 `-48.5 DPS`; `13` vs `19` on F46 `-115.7 DPS`).
   - **Hard TTD Rule (`<6.0s`):** Never press `Death Mark` with `<6.0s` target life — eliminates **9 dead casts** (`F14 02:23.45` `4.89s` TTD, `F30 01:31.36` dying Horror, `F43 04:06.91` `5.03s` TTD, and `6` trash casts including `F26` at `0.11s` TTD). Use `Eviscerate` ONLY in `<6s` execute windows.
   - **Bleed Rule:** Never fire `Death Mark` with zero bleeds (`F1 00:03.63`, `F9 01:21.95`, `F14 00:07.15`) — establish `Garrote` on GCD #1 (`Stealth`) and keep `Rupture` `>90%` so `Death Mark` stores 2x bleed ticks.
3. **Actually Press `Vanish [sp=1857]` Before AND After `Preparation [sp=14185]` (`+40 to +60` DPS):**
   - You cast only **4 Vanishes across all 13 bosses** (vs Pikz Xo's `17` and `#1` Murray's `2` in a single `111s` Bandalar kill), and pressed `Preparation` on `F1, F24, F36, F43, F46` with **`0` Vanishes**.
   - Standardize the Subtlety loop: **Pre-pull `Stealth → Premeditation → Garrote` → `Vanish #1 → Garrote` at `~00:27–00:30` → `Preparation` → `Vanish #2 → Premeditation → Garrote` at `~00:55–01:00`**. Never burn `Ghostly Strike` right before `Vanish` (`F9 00:57.34`, `F14 00:38.55`), and never wait until `6.8s` before kill to hit `Preparation` (`F1 01:49.70`).
4. **Lock `Shank [sp=1329549]` Strictly on `10s` Cooldown & Cut Excess `Eviscerates`/`Ghostly Strikes` (`+35 to +50` DPS):**
   - You missed **`~43` boss `Shank` casts** (`129/172`, `3.91` CPM vs `#1`/Pikz `5.7–5.9` CPM; max gaps `18.8s` F1, `25.6s` F20, `36.9s` F41, `38.6s` F9). Every delayed `Shank` loses 2 `Boot Knife` combo points + energy refund + finisher discount.
   - Cut boss `Eviscerates` (`37` casts — `5` on F46 vs Pikz `1`, `#1` Murray `0`) to `<6s` TTD only, and stop pressing `Ghostly Strike` (`55` boss casts vs `48` total for Pikz) unless `Garrote` actually needs a refresh and `Vanish` is on CD.
5. **Fix `Garrote [11290]` (`78.4%` → `93%+`) & `Rupture [11275]` (`76.4%` → `92%+`) + Zero Clipping (`+35 to +55` DPS):**
   - Refresh `Garrote` every `25–27s` (`Vanish` or `Ghostly Strike → Garrote`) — eliminate massive droughts like `F9` (`60.9s`), `F41` (`50.4s`), `F27` (`48.1s`), and `F1` (`36.1s`).
   - Refresh `Rupture` every `~20–21s` — stop both `43–53s` dropouts (`F30` `43.97s`, `F41` `53.12s`) AND panicked double-clips (`F43 01:45.28 → 01:46.30` `1.01s` apart; `F30 01:47.64 → 01:50.31` `2.67s` apart).
6. **Respec `12/8/31` → `#1` `13/7/31` (`2/2 Lethality` + `2/2 Elusiveness`):**
   - Move 1 point from `Precision [13705]` (`3/3 → 2/3`) into **`Lethality [14128]` (`1/2 → 2/2`)** for full crit-damage scaling on builders.
   - Move 2 points from PvP filler `Heightened Senses [30894]` (`2/2 → 0/2`) into **`Elusiveness [13981]` (`0/2 → 2/2`)** to slash `Vanish`/`Evasion` cooldowns and match both `#1` Murray & Noddle.
7. **Enchant Your Helm (`Agility +8 [1508]`) & Upgrade Chest/Legs/Temp Weapon Stones (`+30 to +45` DPS):**
   - Enchant `Mask of Festering Madness` (unenchanted all night after swapping off unenchanted `Mask of the Unforgiven`!) with **`Agility +8 [1508]`**, swap Chest (`Grimstitch Chestpiece`) to **`All Stats +4 [1891]`**, and swap Legs (`Devilsaur Leggings`) to **`Agility +8 [1508]`**.
   - **Replace `Weighted +8` / `Sharpened +8` with `Critical +2%` weapon stones on BOTH weapons** (`+4%` melee crit, matching `#1` Murray & Noddle — stacks with poisons & Windfury!).
8. **Swap `Flask of Natural Accuracy [1293740]` → `Flask of Natural Aggression [1293741]` (`+2% Crit`):**
   - With `Grimstitch 2P [1300956]` + `Devilsaur 2P` + `Don Julio's Band` + `Cutthroat's Signet` + `Mask` + `Precision`, you already clear the `9%` yellow hit cap. Stop paying for white-only hit and swap to `Natural Aggression` (`+2% Crit`, worn by `#1` Murray & 3 melee in your own raid).
9. **Drink Your 2nd `Major Frenzy Potion [1251940]` & Upgrade Bombs to `SAF-T Clever Dynamite [1269282]` (`+20 to +35` DPS):**
   - You only drank **`12/20`** possible boss `Major Frenzy Potions` — `0` on **F24** (`224s`), `01:34.1` first pot on **F14**, and skipped 2nd pot on **F9, F14, F27, F41, F43 (`252s`), F46 (`220s`)**. Pop Pot #1 at `00:02–00:04` (after `Garrote`, right before `Death Mark` #1) and Pot #2 immediately at `02:02–02:04`.
   - Swap `Dense Dynamite` (`17.1 DPS` on F43) for **`SAF-T Clever Dynamite [1269282]`** (Pikz hit `40.8 DPS` on F43 and `27.3 DPS` on F1; `#1` Murray uses it exclusively). Also refresh `Dragonbreath Chili` before F30!
10. **Fix Your Openers & Lock Behind Boss Hitboxes (Eliminate Frontal Parries):**
    - Standardize EVERY boss opener from Stealth: **`Pre-pull Stealth → 00:00.5 Premeditation → 00:01.0 Garrote → Hemo → Frenzy Pot + Eureka! → 00:03.5 Death Mark → Shank → Hemo → Rupture`** — never open with `Cheap Shot` (`F14 00:03.15`), never delay pull by `5.72s` (`F30`), and never go idle `4.95s` inside Frenzy Pot (`F1 00:08.88–00:13.82`).
    - **Stop swinging into boss fronts:** Your `16.22%` `Hemorrhage` miss/dodge/parry on **F1 Bandalar** (`6/37` vs Pikz `0.00%`), `10.26%` + `60.0%` GS miss on **F9**, `10.26%` on **F27**, and `26.42%` Melee miss on **F30** point straight to frontal parries/positioning drift.
11. **Eliminate Boss Collapse Stalls (`F30, F41`) & Trash Pull Delays (`F15, F16, F33, F35, F37`):**
    - On **F41 Kathris**, pre-position for `Soul Tether [1270498]` (`00:30, 01:08, 01:53`) so you don't lose `23.96s` (`00:26.62–00:50.58`) and `14.32s` (`01:53.11–02:07.42`) — ask Raid Lead for consistent **Battle Shout** group assignment (`0%` BS on 8/13 bosses!) and stay in Shaman Windfury range (`7` WF hits on F41).
    - On **F46 Wild King**, eliminate the `6.30s` dead gap right after `Prep → Premeditation` (`02:36.51–02:42.81`).
    - On **Trash**, finish dual-spec swaps cleanly during run-ins so you don't AFK `F15, F33, F35` (`0%`), arrive `14.52s` late to `F16`, or cancel `Dense Dynamite` (`00:18.50`) after an `8.29s` pull delay on `F37`.