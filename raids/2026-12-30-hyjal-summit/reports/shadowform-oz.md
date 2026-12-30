# Shadowform Oz — Shadow Priest Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` | **Zone:** Hyjal Summit (`Zone 3002`, 13/13 Clear in `93m 33.9s`) | **Spec:** Shadow Priest `14/3/34` (`iLvl 62`) | **Boss Summary:** `644.1 DPS` (`1,274,956` dmg across `1,979.54s`), `64.7` Avg Parse (`92` Best / `25` Worst), `95.3 HPS` (`188,567` heal), `1` Death (`F46`), `0` Interrupts, `0` Dispels | **Trash Summary (25 Pulls):** `554.7 DPS` (`650,355` dmg across `1,172.42s`), `34.4 HPS`

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + `ALL_TRASH_COMBINED`)

> **Channel-Aware Dead-Time Methodology:** Because `Mind Flay [18807]` is a 3.00s channel logged only at channel start, a raw `>2.5s` inter-event scanner counts normal 3.0s Mind Flay channels as gaps (producing `1,006.3s` raw `>2.5s` across bosses and `618.6s` across trash = `1,624.9s` raid-wide). The table below reports **both** the raw `>2.5s` pre-audit sum and the **exact channel-adjusted True Dead-GCD Time** (subtracting `3.00s` per full Mind Flay, actual cast duration per completed Mind Blast, and `1.50s` per instant GCD, while charging 100% of cancelled Mind Blast time, opener delay, and tail idle).

| Fight | Encounter | Dur (s) | DPS | WCL Parse % | Raid Share | `#1` Zone 3002 DPS | Active % | HPS (Parse) | MF-Adj GCD Eff. | Raw `>2.5s` / **True Dead-GCDs** | Deaths | Headline Forensic Note |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **F1** | Bandalar, Summit Guardian | 116.50 | 822.4 | **75** | 5.03% | 1,217.4 (`Jroo Xd`) | 97.58% | 112.9 (93) | 88.8% | 46.9s / **13.2s (11.4%)** | 0 | Cleanest MF (`2.93` t/c, 0 clips), but trinket+pot late (`00:04.27`), `-204` SW:P DPS vs `#1`. |
| **F7** | Ancient of Decay | 73.74 | 739.6 | **87** | 5.31% | — | 96.48% | 158.2 (95) | 89.5% | 39.7s / **8.1s (10.9%)** | 0 | Flawless `3.00` MF ticks/cast (`36/12`), used 1 of 2 total `Inner Focus`; `12.5%` MB miss (`1/8`). |
| **F9** | Time-Lost Battalion | 149.28 | 577.8 | **64** | 5.40% | — | 95.11% | 70.9 (64) | 85.4% | 71.1s / **26.1s (17.5%)** | 0 | MF fell to `2.16` t/c (`41/19`), `39.3s` SW:P drop on Basaltus, only `6/9` SW:D (`27.5s` avg). |
| **F14** | Sylvestris and Stormwraith | 148.34 | 757.0 | **80** | 5.67% | — | 98.74% | 44.4 (45) | 88.0% | 77.6s / **20.7s (13.9%)** | 0 | Strong `2.82` MF t/c (`62/22`), but `0` SW:P on Stormwraith for first `45.3s` & `15.7s` Sylvestris drop. |
| **F20** | Priestess of the Eclipse | 95.70 | 625.0 | **77** | 5.16% | — | 97.33% | 75.5 (32) | 73.7% | 50.4s / **27.1s (28.3%)** | 0 | Back-to-back cancelled MBs (`01:08.15`, `01:12.12`) on Collapsing Star; `2.18` MF t/c; no Eye of Beast. |
| **F24** | The Restoration of Ala'ro | 224.05 | 506.6 | **50** | 5.99% | — | 83.50% | 17.1 (10) | 65.6% | 125.2s / **79.4s (35.4%)** | 0 | `6.86s` late pull, `16.59s` gap (`01:49.40`), `3/13` SW:D, `52.4%` DP uptime, `0` Spellblast Pot, trinket at `02:26.24`! |
| **F27** | Tracker Stillwind | 130.87 | 605.8 | **57** | 5.13% | — | 97.90% | 102.6 (51) | 84.8% | 74.3s / **26.7s (20.4%)** | 0 | Worst MF ticks/cast (`2.10`, `42/20`, 4 clips), `15.4%` MB miss (`2/13`), `16.7%` SW:D miss (`1/6`). |
| **F30** | Old Gloomlurker | 123.24 | 780.0 | **92** | 6.13% | — | 95.68% | 103.9 (35) | 85.2% | 58.1s / **21.2s (17.2%)** | 0 | **Best parse (92)**: `95.6%` SW:P, `91.4%` DP, `0%` MB miss, good Foglurker multi-dot; still `3.64s` late pull. |
| **F36** | Gharalis the Abyssal | 89.71 | 575.0 | **47** | 5.45% | — | 87.94% | 109.5 (27) | 71.9% | 51.5s / **29.7s (33.1%)** | 0 | **3 MF->MF double-taps** inside IF+Pot burn (`01:04.97–01:14.52`); `8.0s` Piercing Wail CC at `01:20.03`. |
| **F41** | Kathris the Haunted | 133.81 | 635.7 | **76** | 5.42% | — | 98.78% | 133.4 (94) | 77.3% | 70.9s / **35.5s (26.5%)** | 0 | Sharp `0.10s` opener, `7/8` SW:D; `2` Soul Rip gaps (`01:08.64`, `01:57.68`), `2` early SW:P clips (`11.8s`/`12.3s`). |
| **F43** | **Council of Thorns** | 251.94 | 619.4 | **25** | 4.86% | **1,218.6** (`Jroo Xd`) | 99.38% | 18.8 (9) | 81.0% | 114.6s / **53.9s (21.4%)** | 0 | **Disaster parse:** Ignored Baelin `189.8s`, `0` trinkets/pot/IF/VE, `4/14` SW:D, `13.0%` MB miss (`3/23`), `98.7s` Astral Weakness. |
| **F44** | Nythus the Dreambound | 222.24 | 705.2 | **63** | 5.66% | — | 98.67% | 236.1 (79) | 89.1% | 104.1s / **32.8s (14.7%)** | 0 | Best VE healing (`236.1 HPS`) & double Spellblast Pot (`00:02.53`/`02:57.10`), but **9 MF clips** (`2.32` t/c) & `0` IF. |
| **F46** | **The Wild King** | 220.13 | 581.1 | **48** | 5.01% | **961.7** (`Jake Pr`, iLvl 62!) | 98.49% | 110.8 (54) | 72.9% | 121.9s / **59.9s (27.2%)** | **1** | **Died at `03:20.36`** (`5,814` Chain Lightning vs `4,927` HP; PW:S off CD `22.5s`!); `9.5%` MB miss (`2/21`), `76.3%` DP. |
| **BOSS** | **ALL 13 BOSSES COMBINED** | **1,979.54** | **644.1** | **64.7** | **5.37%** | — | **95.8%** | **95.3** | **80.7%** | **1,006.3s / 434.2s (21.9%)** | **1** | `859` casts (`813` GCD, `46` off-GCD), `10` cancelled MBs, `35` MF clips (`15` self-mashes), `13` MB resists (`6.50%`). |
| **TRASH** | **ALL 25 TRASH PULLS** | **1,172.42** | **554.7** | — | — | — | **~75%** | **34.4** | **~67.8%** | **618.6s / 377.1s (32.2%)** | **0** | `429` casts, `8` cancelled MBs, `4` zero-damage pulls (`F15/F29/F33/F35`) + `F10` (`0` hits), `13,344` Rain of Arrows DT. |

*Note on Boss Spell Distribution (`1,274,956` total boss damage):* `Shadow Word: Pain [10894]` `413,269` (`32.41%`, `208.8 DPS`, `180` casts / `941` ticks = `5.23 t/c`), `Mind Flay [18807]` `367,874` (`28.85%`, `185.8 DPS`, `248` casts / `604` ticks = `2.44 t/c`), `Mind Blast [10947]` `242,166` (`18.99%`, `122.3 DPS`, `200` casts / `187` hits = `6.50%` miss), `Devouring Plague [19280]` `156,053` (`12.24%`, `78.8 DPS`, `73` casts / `505` ticks = `6.92 t/c`), `Shadow Word: Death [1309636]` `95,350` (`7.48%`, `48.2 DPS`, `72` casts / `71` hits = `1.39%` miss), `Thorns [9910]` `244` (`0.02%`).

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2.1 Master Boss-by-Boss Cadence, Cooldown Drift & Clipping Table

Verified empirically from `1,599` timestamped `casts_events` across the raid:
- **`Mind Blast [10947]` (`4/5 Improved Mind Blast`):** Cast time `1.505s` median; exact cooldown `C -> next B` is **`6.00s`** (`min 5.974s`, `p05 5.997s`, `7.50s` full cycle). Oz's raid-wide `C -> next B` median is **`7.95s`** and mean is **`8.98s`** (`+2.98s` average drift per cycle — `200` boss casts vs `268` theoretical).
- **`Shadow Word: Death [1309636]`:** Exact cooldown **`18.00s`** (`min 18.00s`, `p10 19.16s`). Oz's raid-wide median is **`24.01s`** (`+6.01s` median drift — `72` boss casts vs `117` theoretical).
- **`Devouring Plague [19280]`:** Exact duration/cycle **`24.00s`** (`min 23.98s`, `p10 24.25s`). Oz's median is **`26.89s`** (`73` boss casts vs `90` theoretical; `0` early `<22s` DP clips — good restraint, poor recast tightness on long fights).
- **`Mind Flay [18807]`:** Exact 3-tick channel **`3.00s`**. Oz clipped **`35` boss Mind Flays** before `2.90s` (`18` at `<2.00s` losing 2 ticks, `17` at `2.00–2.90s` losing 1 tick), including **`15` direct `Mind Flay -> Mind Flay` self-clips at `1.44s–1.88s`** from button-mashing without a `[nochanneling:Mind Flay]` macro!

| Fight | Th. 1.5s GCDs | Actual C (GCD / Off) | Opener Delay | Canc. MB | MF Clips (`MF->MF` Mash) / WCL `t/c` | MB Casts / Th. (`Avg CD`) | SW:D Casts / Th. (`Avg CD`) | DP Casts / Th. (`Uptime`) | SW:P Casts (`Tgts` / `Up%`) | VE (`Up%`) | Major CDs & Potions (`MM:SS.ss`) | Largest True Dead Gaps (`MM:SS.ss`, Cause Verified via Enemy Casts) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| **F1** | 77.7 | 59 (55/4) | `0.54s` | 0 | 0 (`0`) / `2.93` | 12/16 (`8.52s`) | 5/7 (`25.96s`) | 5/5 (`69.5%`) | 16 (`12` / `93.4%`) | 3 (`57.7%`) | WA `00:04.27`, Pot `00:04.28`, Eye `01:13.95`, **0 IF** | `01:35.75->01:39.06` (`+1.80s` idle, SW:P->SW:P, **avoidable**) |
| **F7** | 49.2 | 36 (32/4) | `0.58s` | 0 | 0 (`0`) / `3.00` | 8/10 (`7.98s`) | 4/5 (`22.06s`) | 3/4 (`88.2%`) | 3 (`1` / `90.2%`) | 1 (`40.7%`) | WA+Pot `00:02.52`, **IF `00:19.43`**, Eye `00:48.14` | None `>=1.5s` (cleanest boss cadence of the night!) |
| **F9** | 99.5 | 69 (66/3) | `0.72s` | 1 | 3 (`1`) / `2.16` | 15/20 (`7.72s`) | 6/9 (`27.46s`) | 6/7 (`84.7%`) | 16 (`10` / `85.9%`) | 4 (`65.7%`) | WA+Pot `00:03.22`, Eye `00:55.19`, **0 IF** | `01:53.89->01:58.04` (`+4.14s`, canc. MB->SW:D); `00:49.03->00:55.52` (`+3.48s`, MF->MB); `02:12.04->02:16.70` (`+3.15s`, MB->SW:P) |
| **F14** | 98.9 | 68 (65/3) | `0.35s` | 0 | 1 (`1`) / `2.82` | 18/20 (`7.08s`) | 7/9 (`23.88s`) | 6/7 (`67.1%`) | 10 (`2` / `92.9%`) | 2 (`40.5%`) | WA+Pot `00:05.73`, Eye `00:59.93`, **0 IF** | `01:55.19->02:00.26` (`+2.07s`, MF->MB); `00:22.53->00:27.45` (`+1.92s`, MF->MB) |
| **F20** | 63.8 | 38 (36/2) | `0.68s` | **2** | 1 (`0`) / `2.18` | 10/13 (`7.13s`) | 4/6 (`22.86s`) | 4/4 (`92.9%`) | 5 (`1` / `95.6%`) | 1 (`31.4%`) | WA+Pot `00:02.54`, **0 Eye, 0 IF** | `01:08.15->01:12.12` (`+3.97s`, 2x canc. MB on Collapsing Star movement — **no instant fallback!**); `00:18.66->00:23.68` (`+3.50s`, Starfall) |
| **F24** | 149.4 | 81 (79/2) | **`6.86s`** | **2** | 2 (`2`) / `2.26` | 18/30 (`9.50s`) | **3/13** (`24.19s`) | 8/10 (`52.4%`) | 30 (`24` / `73.7%`) | 1 (`13.4%`) | WA `02:26.24` (!), ManaPot `02:57.42`, **0 Pot, 0 Eye, 0 IF** | `01:49.40->02:06.00` (`+16.59s`, canc. MB into wave lull); `00:00->00:06.86` (`+6.86s` late pull, **avoidable**); `01:28.16->01:37.01` (`+5.85s`) |
| **F27** | 87.2 | 57 (54/3) | `0.42s` | 1 | 4 (`2`) / **`2.10`** | 13/18 (`8.78s`) | 6/8 (`21.40s`) | 5/6 (`87.8%`) | 6 (`1` / `93.7%`) | 3 (`68.8%`) | WA+Pot `00:03.04`, Eye `00:37.26`, **0 IF** | `01:06.34->01:13.17` (`+5.33s`, Freezing Trap dodge); `00:57.72->01:03.30` (`+4.08s`, Howling Wind); `00:11.06->00:14.16` (`+3.09s`, canc. MB) |
| **F30** | 82.2 | 57 (54/3) | **`3.64s`** | 0 | 3 (`1`) / `2.50` | 14/17 (`7.53s`) | 5/7 (`26.46s`) | 5/6 (`91.4%`) | 12 (`4` / `95.6%`) | 2 (`40.3%`) | WA+Pot `00:06.00`, Eye `00:28.75`, **0 IF** | `00:00->00:03.64` (`+3.64s` late pull, **avoidable**); `01:35.64->01:42.04` (`+3.41s`, MF->MB); `01:15.62->01:21.02` (`+2.39s`, MF->SW:P) |
| **F36** | 59.8 | 37 (32/5) | `0.53s` | 1 | 3 (**`3`**) / `2.18` | 9/12 (`7.23s`) | 4/5 (`24.17s`) | 3/4 (`80.3%`) | 4 (`2` / `86.8%`) | 1 (`33.4%`) | WA+Pot `00:53.26` (P2 Kathris), **IF `01:03.03`**, **0 Eye** | `01:19.09->01:29.71` (`+10.62s`: **8.0s `Piercing Wail [1287735]` CC at `01:20.03`**); `00:46.11->00:53.93` (`+6.32s`, P2 swap); `00:21.15->00:28.06` (`+5.41s`, 2x `Blessed Water`) |
| **F41** | 89.2 | 55 (53/2) | **`0.10s`** | 0 | 3 (`1`) / `2.38` | 13/18 (`9.18s`) | 7/8 (`20.81s`) | 5/6 (`85.2%`) | 8 (`2` / `94.5%`) | 2 (`44.8%`) | WA+Pot `00:01.79`, **0 Eye, 0 IF** | `01:08.64->01:18.28` (`+8.13s`, `Soul Rip`/`Fragmented Soul` phase); `01:57.68->02:06.54` (`+7.36s`, `Soul Tether`); `00:30.93->00:37.56` (`+5.13s`) |
| **F43** | 168.0 | 112 (106/6) | `0.00s` | 1 | 4 (`2`) / `2.47` | 23/34 (`9.26s`) | **4/14** (`78.76s`) | **7/11** (`58.5%`) | 42 (`11` / `99.5%`) | **0 (`0%`)** | **0 WA, 0 Eye, 0 Pot, 0 IF**; DemRune `00:57.05`/`03:31.23`, ManaPot `01:55.59` | `01:00.14->01:07.63` (`+5.98s`, **avoidable**); `00:38.43->00:43.62` (`+3.69s`, **avoidable**); `00:33.93->00:38.43` (`+2.99s`); `01:37.13->01:40.01` (`+2.88s`, canc. MB) |
| **F44** | 148.2 | 103 (98/5) | `0.82s` | 1 | **9** (`2`) / `2.32` | 26/30 (`6.99s`) | 10/13 (`22.72s`) | 9/10 (`91.7%`) | 11 (`2` / `93.1%`) | 7 (`82.9%`) | WA+Pot `00:02.52`, Eye `00:31.49`, Pot#2 `02:57.10`, **0 IF** | `00:08.87->00:13.85` (`+3.48s`, MB->MF, **avoidable**); `00:54.47->00:59.18` (`+3.21s`, Unstable Dream); `03:02.59->03:07.10` (`+3.00s`, Crushing Brambles) |
| **F46** | 146.8 | 87 (83/4) | `0.28s` | 1 | 2 (`0`) / `2.50` | 21/30 (`7.85s`) | **7/13** (`29.20s`) | 7/10 (`76.3%`) | 17 (`10` / `95.1%`) | 4 (`54.5%`) | WA+Pot `00:02.51`, Eye `00:58.74`, ManaPot `02:50.58`, **0 IF** | `03:19.09->03:40.13` (`+19.54s`, **DEAD at `03:20.36`**); `00:59.01->01:03.78` (`+3.26s`, MB->PW:S); `01:27.52->01:33.77` (`+3.25s`, MF->SW:P); `02:36.47->02:40.99` (`+3.02s`) |

### 2.2 Opener Sequencing Audit (Chronically Late Off-GCD Buffs)

Across **10 of 13 bosses**, Oz fired his opening `Mind Blast [10947]` (and frequently `Shadow Word: Pain [10894]` and `Devouring Plague [19280]`) **BEFORE** activating `Analyzing Weaknesses [1291101]` (`+5%` spell crit) and `Major Spellblasting Potion [1251932]` (`+47` Spell Power, 30s):
- **F1 Bandalar:** `00:00.54` B:MB -> `00:02.05` C:MB -> `00:02.10` SW:P -> `00:03.60` DP -> **ONLY THEN `00:04.27` Analyzing Weaknesses + `00:04.28` Spellblasting Potion**! Both opening Mind Blast AND both DoT applications missed the `+47 SP` / `+5% crit` window.
- **F14 Sylvestris:** `00:00.35` B:MB -> `00:02.06` SW:P -> `00:03.55` DP -> `00:05.05` SW:D -> **ONLY THEN `00:05.73` Analyzing Weaknesses + Spellblasting Potion** (four full spells wasted unbuffed!).
- **F30 Old Gloomlurker:** `00:03.64` late B:MB -> `00:05.38` SW:P -> **`00:06.00` Analyzing Weaknesses + Spellblasting Potion**.
- **F44 Nythus (`222.2s`):** Popped Potion #1 late at `00:02.53` (after MB), then drifted Potion #2 all the way to `02:57.10` (`174.56s` gap instead of `120.0s`).
- **F43 Council (`251.9s`) & F24 Ala'ro (`224.1s`):** Zero Spellblasting Potions popped at all; on F24 `Analyzing Weaknesses` wasn't pressed until **`02:26.24`** (`146.24s` into the fight!).

### 2.3 Mind Flay Channel Clipping & Early DoT Clipping Forensics

- **Mind Flay (`248` boss casts -> `604` hits = `2.44 ticks/cast`, `140` missing ticks vs `744` theoretical):**
  - Exact breakdown of the `35` boss Mind Flays cut short (`<2.90s` to next GCD): **`18` clipped before `2.00s` (1 tick only)** and **`17` clipped at `2.00–2.90s` (2 ticks)**.
  - **`15` of those `18` sub-2.0s clips were pure `Mind Flay -> Mind Flay` self-clips at `1.44s–1.88s`** (spamming the Mind Flay key at the end of the 1.5s GCD!).
  - **Worst offender — F36 Gharalis (`47` parse):** Immediately after popping `Inner Focus` (`01:03.03`) inside `Major Spellblasting Potion` + `Analyzing Weaknesses`, Oz cast `Mind Flay` at `01:04.97` -> clipped at **`1.50s`** by `Mind Flay` (`01:06.47`) -> clipped at **`1.49s`** by `Mind Flay` (`01:07.96`), then clipped `01:13.00` at **`1.52s`** by `Mind Flay` (`01:14.52`). Three straight self-clips inside his single burn window destroyed `~3,600+` damage (`~40 DPS` on an 89.7s fight!).
  - **Second worst — F44 Nythus (`9` clipped Mind Flays, `2.32 t/c`) & F27 Tracker (`4` clips, `2.10 t/c`):** Including `1.44s` and `1.50s` self-clips on Nythus and back-to-back `1.51s` self-clips on Tracker.
- **Shadow Word: Pain Early Recasts (`<22.0s` on identical target+instance):** `17` boss occurrences, splitting into two causes:
  1. *Resisted-cast re-applications (`1.50s–3.05s` apart, caused by being under Spell Hit cap):* F20 `00:03.01->00:04.51` (`1.50s`), F14 `00:29.10->00:32.10` (`3.00s`), F24 `02:22.05->02:25.10` (`3.05s`), F43 `00:27.42->00:28.91` (`1.50s`), F43 `02:05.80->02:07.31` (`1.51s`), F43 `02:33.04->02:34.59` (`1.56s`), F44 `00:27.22->00:30.23` (`3.01s`).
  2. *Genuine premature clips (`7.4s–19.1s` early, throwing away ticks):* F43 Mave `02:59.71->03:07.12` (`7.41s`), F27 Tracker `01:39.75->01:50.54` (`10.79s`), F41 Kathris `00:29.44->00:41.23` (`11.80s`) & `01:54.27->02:06.54` (`12.27s`), F43 Baelin `03:14.22->03:27.72` (`13.50s`), F24 Sylandris `00:11.37->00:28.50` (`17.13s`), F36 Gharalis `00:02.08->00:21.15` (`19.08s`).

### 2.4 All 25 Trash Pulls Participation & Pace Audit (`F3`–`F40`)

Across `1,172.42s` (`19m 32.4s`) of Hyjal trash, Oz averaged **`554.7 DPS` (`650,355` dmg)** with **`377.14s` (`32.2%` — `6m 17s`!) of true channel-adjusted dead time** (`618.61s` raw `>2.5s` gaps), **`8` cancelled Mind Blasts**, **`8` clipped Mind Flays**, and **`4` zero-damage pulls + `1` zero-hit pull**:

| Pull | Pack | Dur (s) | DPS | Active % | Casts (SWP/MB/MF/DP/SWD) | Opener | Raw `>2.5s` / **True Dead** | Issue / Note |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: | ---: | :--- |
| **F3** | Steelbark Ancient | 54.4 | 209.2 | 78.9% | 20 (4/5/6/2/2) | **`9.7s`** | 29.7s / **16.2s (29.8%)** | Nearly 10s late to engage; 16th in raid. |
| **F4** | Druid of the Claw | 115.9 | 549.2 | 85.6% | 44 (13/10/13/4/3) | `3.3s` | 65.3s / **32.2s (27.7%)** | 1 canc. MB, 1 MF clip; 17th in raid. |
| **F5** | Druid of the Claw | 25.7 | 714.6 | 78.1% | 11 (3/3/3/1/1) | `3.6s` | 11.1s / **7.2s (28.1%)** | Solid burst once engaged; late pull. |
| **F6** | Druid of the Claw | 71.4 | 553.1 | 69.2% | 24 (8/6/8/2/0) | **`5.5s`** | 40.6s / **24.1s (33.8%)** | 0 SW:D, 1 canc. MB, 5.5s late; Orianna Silenced Wrath here, Oz cast 0 Silences. |
| **F10** | Huntress | 3.2 | 228.6 | 46.8% | **0** (0/0/0/0/0) | `1.5s` | 0.0s / **3.2s (100%)** | **2 cancelled Mind Blasts**, 0 completed casts (use instant SW:P/SW:D!). |
| **F11** | Blackthorne Sentinel | 39.4 | 589.4 | 74.1% | 13 (5/2/4/1/0) | **`6.4s`** | 26.1s / **14.1s (35.9%)** | 6.4s late, 1 canc. MB, 0 SW:D; PW:S at `23.95s`. |
| **F12** | Druid of the Claw | 38.9 | 732.0 | 91.1% | 18 (5/4/5/2/2) | `1.1s` | 17.5s / **5.4s (14.0%)** | Strong pull (14% true dead). |
| **F13** | Druid of the Claw | 56.8 | 777.6 | 74.7% | 23 (8/6/5/2/2) | `0.9s` | 25.1s / **15.3s (27.0%)** | Best trash DPS (`777.6`), crisp `0.9s` opener. |
| **F15** | Lady Starsong / Elder pack | 11.7 | **0.0** | **0%** | **0** | **`11.7s`** | 0.0s / **11.7s (100%)** | **AFK / 0 casts on 11.7s pull.** |
| **F16** | Lady Starsong / Elder pack | 17.1 | 546.1 | 76.0% | 7 (1/2/2/1/1) | `2.5s` | 6.6s / **3.6s (21.2%)** | Only 1 SW:P on multi-mob pack. |
| **F17** | Blackthorne Sentinel | 28.9 | 721.3 | 80.1% | 14 (6/3/3/1/1) | `2.3s` | 9.2s / **3.8s (13.0%)** | Clean multi-DoT (`6` SW:P, 13% dead). |
| **F18** | Ancient Protector | 30.4 | 614.9 | 86.7% | 13 (2/3/4/1/1) | `2.5s` | 12.5s / **6.3s (20.7%)** | Solid cadence; 2x PW:S/VE. |
| **F19** | Elder Frostsaber | 83.8 | 713.0 | 68.6% | 31 (14/6/7/2/2) | `2.8s` | 47.2s / **26.8s (32.0%)** | Strong `14` SW:P multi-dot, but 32% dead. |
| **F22** | Snow Giant | 159.4 | **439.7** | **61.3%** | 55 (20/10/12/6/4) | `2.3s` | 91.0s / **59.1s (37.1%)** | **Nearly 1 full minute of true dead time** on longest trash chain! |
| **F23** | Stone Giant | 44.6 | 645.8 | 64.3% | 16 (6/3/4/1/1) | **`11.9s`** | 24.9s / **15.6s (35.0%)** | **11.9s late to cast first spell!** |
| **F25** | Blackthorne Ranger | 34.5 | 530.3 | 72.9% | 12 (6/2/2/1/1) | **`6.0s`** | 20.7s / **13.6s (39.2%)** | 6.0s late, 1 canc. MB; soaked `Rain of Arrows` (`13,344` raid trash DT!). |
| **F26** | Snow Giant | 16.7 | 481.0 | 81.0% | 9 (1/2/3/1/1) | `1.0s` | 5.7s / **1.2s (7.2%)** | Cleanest trash cadence (`7.2%` dead). |
| **F28** | Lady Starsong / Elder pack | 111.9 | 507.8 | 75.3% | 41 (12/11/12/2/2) | **`4.9s`** | 62.4s / **35.5s (31.7%)** | Only `2` DP & `2` SW:D in 112s; 2 MF clips; 16th in raid. |
| **F29** | Old Gloomlurker pull | 8.7 | **0.0** | **0%** | **0** | **`8.7s`** | 0.0s / **8.7s (100%)** | **AFK / 0 casts.** |
| **F33** | Underdusk Frenzy | 5.4 | **0.0** | **0%** | 2 (0 offensive!) | **`5.4s`** | 3.0s / **5.4s (100%)** | **Drank Greater Arcane + Greater Mageblood Elixir mid-pull instead of casting!** |
| **F35** | Underdusk Frenzy | 5.0 | **0.0** | **0%** | **0** | **`5.0s`** | 0.0s / **5.0s (100%)** | **AFK / 0 casts.** |
| **F37** | Ancient Protector | 95.7 | 610.8 | 81.3% | 35 (11/7/12/3/2) | `3.6s` | 58.6s / **26.8s (28.0%)** | Three `~9–10s` raw gaps (`00:27.10`, `00:49.75`, `01:17.48`); only 2 SW:D in 96s. |
| **F38** | Stone Giant | 26.2 | 694.9 | 88.0% | 11 (2/3/4/1/1) | `1.4s` | 13.7s / **3.7s (14.2%)** | Clean short pull. |
| **F39** | Druid of the Claw | 52.8 | 520.6 | 93.1% | 16 (8/3/4/1/0) | `1.1s` | 32.2s / **22.8s (43.2%)** | Cancelled MB at `00:18.59` followed by `8.69s` dead gap; 0 SW:D. |
| **F40** | Druid of the Claw | 33.9 | 769.0 | 79.9% | 14 (6/3/3/1/0) | `3.1s` | 15.5s / **9.7s (28.6%)** | Good SW:P spread; `5.5s` gap after VE (`00:17.95`). |

*Trash Avoidable Damage Taken Warning:* Oz soaked **`13,344` damage from `Rain of Arrows [1323243]`** (11 ticks across Blackthorne Ranger packs), **`4,952` from `Starfall [1300361]`**, **`4,668` from `Frost Aura [1284377]`**, **`3,160` from `Cleave [19632]`**, and **`3,085` from `Falling [3]`**.

---

## Section 3: Spec-Specific Deep Forensic Audits & Mirror / `#1` Forever Benchmark Diff

### 3.1 The `F43 Council of Thorns` (25 Parse) Autopsy — Why `#1` Jroo Xd Nearly Doubled You

Council of Thorns (`251.94s`) is a **4-boss shared health pool** encounter (`Elder Sendariel`, `Lady Starsong`, `Mave Whisperwind`, `Baelin Ashleaf` — all 4 stayed alive from `00:01` to `04:01–04:11`). Every `Shadow Word: Pain [10894]` tick on all 4 bosses damages the shared health bar directly. Here is why you scored a **25 parse (`619.4 DPS`)** vs `#1` Jroo Xd (`1,218.6 DPS`, `183.76s`):

1. **Multi-DoT Abandonment (`-417.0 DPS` from SW:P alone!):**
   - **Baelin Ashleaf:** Cast SW:P at `00:04.4`... and then **ignored him for `189.8 seconds` (`00:04.4` -> `03:14.2`)**! Only `4` total SW:P casts (`00:04.4, 03:14.2, 03:27.7, 03:58.0`) instead of `10–11` -> **~55 missed SW:P ticks (~24,100 lost damage)**.
   - **Lady Starsong:** First SW:P delayed until **`00:33.9`**, then dropped from `00:57.9` to `01:20.0` (`22.1s` gap) -> only `8` casts (`00:33.9, 01:20.0, 01:52.7, 02:18.1, 02:45.2, 03:12.7, 03:37.9, 04:04.7`).
   - **Mave Whisperwind:** Dropped `16.4s` (`00:56.4 -> 01:12.8`) and clipped early at `02:59.7 -> 03:07.1` (`7.41s`).
   - **Result:** Oz logged **`42` SW:P casts (`10.0 CPM`) -> `240` ticks (`0.95 ticks/sec` = `332.8 DPS`)** vs `#1` Jroo Xd's **`50` SW:P casts (`16.3 CPM`) -> `356` ticks (`1.94 ticks/sec` = `749.8 DPS` — MORE THAN OZ'S ENTIRE CHARACTER DPS!!)**.
2. **Complete Cooldown Blackout (`0` of `5` Major Buttons Pressed!):** On your longest boss fight of the night (`4m 12s`), you logged **`0` `Analyzing Weaknesses`**, **`0` `Eye of the Beast`**, **`0` `Major Spellblasting Potion`**, **`0` `Inner Focus`**, and **`0` `Vampiric Embrace`** (while mirror Sammish had to respec Holy to heal Council!).
3. **`10` Missed `Shadow Word: Death` Casts & `3` Resisted Mind Blasts:** Only **`4/14` SW:D** (`00:13.33, 00:51.80, 01:54.22, 04:09.60`, `78.76s` avg CD -> `17.9 DPS`!), **`7/11` DP (`58.45%` uptime)**, and **`13.04%` Mind Blast miss (`3/23` resisted!)** while `Eye of the Beast` (`+7%` hit) sat unpressed!
4. **Positioning & AoE Deficit:** Oz stood inside Lady Starsong's 20-yard aura taking **`Astral Weakness [1289131]` for `98.7s` (`39.18%` uptime, `+25%` Arcane/Nature damage taken)**, while `#1` Jroo Xd added **`Chained Essence of Eranikus [1300240]` (`8,667` dmg)** + **`Dense Dynamite [23063]` x2 (`6,527`)** + **`Goblin Sapper Charge [13241]` (`4,406`)** = **`+106.7` bonus AoE DPS**.

### 3.2 `F46 The Wild King` Death Forensics (`03:20.36`) — 100% Preventable 1-Shot

- **Exact Fatal Sequence (`F46` ends at `03:40.13`, `220.13s`):**
  - Wild King's Wild Form casts **`Chain Lightning [1269904]`** on a clockwork **`~14s` timer** (`02:37.84`, `02:51.19`, `03:06.97`, **`03:20.34`**, `03:34.89`).
  - `03:19.09`: Oz casts `Shadow Word: Pain` on a `Wild Spirit`.
  - `03:19.17`: `Dreamfall [1269185]` ticks for `123` (`4,804 / 4,927 HP`).
  - `03:20.34`: Valdrus Blackthorne casts `Chain Lightning [1269904]` targeting Prot Paladin tank `Eg Bert`.
  - `03:20.35`: `Chain Lightning` bounces into Oz for **`5,814` Nature damage (`4,804` + `1,010` overkill)** -> **instant death at `03:20.36`** (`19.76s` before kill, costing `~60–70` F46 DPS!).
- **Why Fade Was NOT the Fix — And What WOULD Have Saved You:**
  - `Fade [10942]` would **not** have prevented this death because `Chain Lightning` targeted the tank (`Eg Bert`) and jumped to Oz via chain proximity.
  - **1. Positioning:** `Chain Lightning` amplifies damage per bounce. With `2/2 Shadow Reach` (`+20%` range = 36 yd), standing inside chain-bounce range of melee/other players while dotting a `Wild Spirit` invited a `5,814` late-bounce hit.
  - **2. `Power Word: Shield [10901]` Sat Off Cooldown for `22.54 Seconds`!** Oz last cast PW:S (`952` absorb) at `02:42.81`; `Weakened Soul [6788]` expired at **`02:57.81`**. Pressing PW:S prior to the `~03:20` Chain Lightning timer lifted EHP from `4,804` to `5,756` (and `5,879` at full HP — surviving `5,814`!).
  - **3. Missing `Elixir of the Phalanx [1250920]` (`+400 HP`) & `-81 Stamina` Gear Gap:** `#1` Jake Pr (`iLvl 62`, same iLvl as Oz!) ran **`335 Stamina`** (`+81 Stam = +810 base HP` vs Oz's `254 Stam` in low-stam Felcloth), **`Elixir of the Phalanx` (`+400 HP`)**, **`+5 Nature Resistance` Shoulder**, **`+2 All Resistances` Cloak**, AND cast `PW:S` twice (`10.12%` uptime). Even JUST `Elixir of the Phalanx` (`+400 HP`) + `PW:S` (`952` absorb) = **`6,156 EHP` -> survives `5,814` with `+342 HP` left** (and a Greater Nature Protection Potion guarantees survival outright).

### 3.3 Talent Tree Audit vs `#1` Classic+ Forever Benchmarks

| Talent | Shadowform Oz (`14/3/34`) | `#1` Jake Pr Wild King (`14/3/34`, `iLvl 62`) | `#1` Jroo Xd Bandalar (`16/0/35`, `iLvl 63`) | `#1` Jroo Xd Council (`14/0/37`, `iLvl 63`) | Forensic Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`Early Demise [1310076]`** | **0/2** | **1/2** | **2/2** | 0/2 | **Major DPS loss:** `+15%/30%` SW:D execute crit, amplified by Forever Shadowform's `+100%` Shadow crit damage! |
| **`Silence [15487]`** | **1/1** | 0/1 | 0/1 | 0/1 | **100% Dead Point:** Cast **`0` times** in 38 fights! Direct 1-for-1 swap to `Early Demise`. |
| **`Twilight Focus [14913]`** | **3/3** | 3/3 | 0/3 | 0/3 | Pushback reduction (optional; Jroo drops it for `5/5 Mental Strength` + `2/2 Early Demise` / `4/5 Spirit Tap`). |
| **`Mental Strength [18551]`** | 2/5 | 2/5 | **5/5** | **5/5** | Higher mana pool on long fights (`+10%` max mana). |
| **`Silent Resolve [14523]`** | 3/3 | 3/3 | 2/3 | 0/3 | Fine for threat safety; 1–2 pts flex into Mental Strength if tanks hold threat cleanly. |
| **Core Shadow (`Darkness 5`, `Devouring Contagion 2`, `Dark Inspiration 5`, `Imp MF 2`, `Imp SW:P 2`, `Imp MB 4`, `Shadow Focus 5`, `Shadow Weaving 3`, `Shadowform 1`, `VE 1`) + Disc (`Twin Disc 5`, `Meditation 3`, `Inner Focus 1`)** | Taken | Identical | Identical | Identical | Core skeleton is 100% Forever-meta — except Oz only pressed `Inner Focus` **2 times all night**! |

### 3.4 Gear, Enchants, Spell Hit Cap & Consumables Exact-`sp=` Audit

- **Gear Swaps (`F1 -> F24 -> F46`):** **ZERO (`0`) gear swaps** across all 13 bosses (`iLvl 62`, identical stats `308 Int / 250 Spi / 254 Sta / 42 Crit`). Notably, `#1` Jroo Xd swapped `Weakness Analyzer` -> **`Chained Essence of Eranikus`** on Council (`+8,667` AoE dmg).
- **Unenchanted / Suboptimal Slots (`3` Flagged + `1` Unenchanted Shoulder):**
  1. **Head — `Felcloth Hood` (`ilvl 58`):** **UNENCHANTED** -> missing **`Healing and Spell Damage +8 [2544]`** (used by both `#1` Jroo Xd & `#1` Jake Pr).
  2. **Wrist — `Dreadmist Bracers` (`ilvl 57`):** **UNENCHANTED** -> missing **`+16 Spell Power [7665]`** (used by both `#1` parses!).
  3. **Back — `Arcanoweave Cloak` (`ilvl 65`):** **UNENCHANTED** -> missing **`+5 All Resistances [1888]`** (or `+2 All Res [65]`).
  4. **Shoulder — `Felcloth Shoulders` (`ilvl 62`):** **UNENCHANTED** -> missing **`+5 All Resistances [2488]`** or **`+5 Nature Resistance [2486]`** (used by `#1` Jroo Xd / `#1` Jake Pr).
  5. **Weapon — `Scepter of the Unholy` (`ilvl 63`):** Has `Spell Power +30 [2504]` + `Wizard Oil` (good temp oil!), whereas `#1` benchmarks wield 2H **`Key to the Kingdom` (`ilvl 70`) with `+65 Spell Power [7662]` + `Wizard Oil`**.
- **The `6.50%` Boss Mind Blast Miss Crisis (`13` Resists / `200` Boss Casts):**
  - Even with `5/5 Shadow Focus` (`+10%` Shadow Hit), Oz's Felcloth/pre-raid gear leaves him badly under the boss spell hit cap: `13` boss Mind Blast resists (`12.5%` F7, `15.4%` F27, `11.1%` F36, `13.0%` F43, `9.5%` F46) + `1` SW:D resist (F27) + multiple resisted SW:Ps forcing `1.5s` double-casts! Compare **`0.00%` Mind Blast miss** on `#1` Jroo Xd (Bandalar & Council, running T1 Shadow 2pc `+Hit` `[sp=1300955]` + `Don Mauricio's Band`) and **`0.00%`** on `#1` Jake Pr (Wild King, running `Spellweaver's Turban` + `Don Mauricio's Band`).
- **Exact-`sp=` Consumables & Raid Buff Audit (All 13 Bosses):**
  - **100% Verified Present:** `Supreme Power [17628]` (Flask, 13/13), `Shadow Power [11474]` (13/13), `Greater Arcane Elixir [17539]` (13/13), `Elixir of the Mongoose [17538]` (13/13), `Well Fed [1249520]` (stat food, 13/13) + `Well Fed XP Boost [1243969]` (13/13), `Inner Fire [10952]` (13/13), `Dark Inspiration [1326159]` (13/13), plus full raid buffs (`Kings [25898]`, `Wisdom [25894]`, `Arcane Brilliance [23028]`, `GotW [21850]`, `Fortitude [21564]`, `Spirit [27681]`, `Shadow Protection [27683]`, `Curse of the Elements [1311680]` `95–100%`, `Shadow Weaving [15258]` `94–99%`).
  - **Verified Missing Consumables / Raid Buffs vs `#1` Benchmarks:**
    - **`Major Spellblasting Potion [1251932]`:** Present on `11/13` bosses (good!), **MISSING on `F24` Ala'ro & `F43` Council** (`2` casts on F44 Nythus).
    - **`Elixir of the Phalanx [1250920]` (`+400 HP, +500 Armor`):** **0/13 bosses** (used by both `#1` Jroo Xd & `#1` Jake Pr — would have saved Oz on F46!).
    - **`Dragonbreath Chili [15851]`:** **0/13 bosses** (stacks ON TOP of `Well Fed [1249520]`).
    - **`Demonic Rune [16666]` / `Dark Rune [27869]`:** Only **`2` total casts all raid** (both on F43) — forcing a `Restore Mana [17531]` potion on F46 instead of a 2nd `Major Spellblasting Potion`.
    - **`Moonkin Aura [24907]` (`+Spell Crit`):** **0% uptime on 8/13 bosses** (`F1, F7, F9, F14, F20, F27, F30, F43`), `<6%` on `F36/F41/F44`, and only `53.4%`/`62.9%` on `F24/F46` — despite having Balance Druid `Miz Xx` in the raid! With Forever Shadowform's `+100%` Shadow crit damage bonus, missing Moonkin Aura on 11/13 bosses is a brutal group-assignment tax (`#1` Jake Pr had `99.32%` uptime on Wild King).
    - **`Headmaster's Charge [18264]` (`+Int` party buff):** **0/13 bosses** (`100%` on both `#1` benchmarks).
    - **Engineering Explosives (`Goblin Sapper Charge [13241]` / `Dense Dynamite [23063]`):** **0 casts all raid** (`+74.3 DPS` on Bandalar and `+59.5 DPS` on Council for `#1` Jroo Xd).
- **Utility Audit (`0` Dispels, `0` Interrupts):**
  - `Abolish Disease [552]` is Holy-school and drops Shadowform (rightly left to Holy Priests), **but `Dispel Magic [988]` (Discipline) does not break Shadowform** (`0` casts all raid), and `Silence [15487]` had **`0` casts** across 38 fights while fellow Shadow Priest `Orianna Heals` logged an interrupt on `F6` Wrath.

### 3.5 Direct Same-Raid Mirror (`Sammish Goodtouch`) & `#1` Forever Benchmark Comparison

> **Fair-Comparison Note:** Same-raid mirror **Sammish Goodtouch** (`14/3/34`, `iLvl 61`) swapped to **Holy healing on `F43` Council of Thorns** (`433.9 HPS`, `0.0 DPS`). Including `F43`, Oz beat Sammish `644.1` vs `406.2` Boss DPS; across the **12 shared Shadow bosses**, Oz decisively out-DPSed Sammish **`647.7` vs `465.5` DPS (`+182.2 DPS` / `+39.1%`, `68.0` vs `23.9` avg parse)**, winning **12 of 12 fights** (`+103.3` to `+242.6 DPS` margin!). **The one metric where Sammish crushed Oz:** **`Inner Focus [14751]` — Sammish pressed it `24` times vs Oz's `2`!!**

| Benchmark Fight | Metric | **Shadowform Oz (`iLvl 62`)** | Same-Raid Mirror `Sammish` (`iLvl 61`) | **`#1` Forever Benchmark** | Key Forensic Gap vs `#1` |
| :--- | :--- | ---: | ---: | ---: | :--- |
| **F1 Bandalar** | Total DPS / CPM | `822.4` / `30.4` | `586.0` / `25.2` | **`1,217.4` / `33.0`** (`Jroo Xd`, `iLvl 63`) | **`-395.0 DPS`**: SW:P `325.3` vs `529.6` (`85` vs `131` ticks), MF `222.0` vs `301.9` (`41` vs `51` hits), Engi AoE `0` vs `74.3`. |
| **F43 Council** | Total DPS / CPM | `619.4` / `26.7` | *(Swapped Holy: `433.9 HPS`)* | **`1,218.6` / `38.9`** (`Jroo Xd`, `iLvl 63`) | **`-599.2 DPS`**: SW:P `332.8` vs `749.8` (`240` vs `356` ticks), `0` CDs/pots/trinkets, `13.0%` vs `0%` MB miss, AoE `0` vs `106.7`. |
| **F46 Wild King** | Total DPS / CPM | `581.1` / `23.7` | `423.8` / `21.5` | **`961.7` / `30.9`** (`Jake Pr`, **`iLvl 62`!**) | **`-380.6 DPS` at identical iLvl 62**: Died `-19.8s`, SW:P `173.6` vs `315.4`, MF `151.4` vs `281.4`, DP `79.5` vs `116.7` (`76%` vs `94%`), `9.5%` vs `0%` MB miss, `63%` vs `99%` Moonkin Aura. |
| **All-Raid Totals** | MF `ticks/cast` | **`2.43`** (`885/364`) | `2.02` (`799/396`) | **`2.65–3.00`** | Oz beats mirror soundly, but loses `~0.45` ticks/cast vs `#1` from `MF->MF` mashing. |
| **All-Raid Totals** | `Inner Focus` | **`2` casts** | **`24` casts** | **1–2 per boss** | Oz threw away `~15–20` free `+25%` crit / 0-mana casts! |

---

## Section 4: Legitimate Data-Backed Strengths

1. **Dominant Same-Raid Shadow Leadership (`+182.2 DPS` / `+39.1%` over Mirror):** Across all 12 shared Shadow fights, you beat `Sammish Goodtouch` on **12 out of 12 bosses**, averaging `68.0` parse vs `23.9` (`+242.6 DPS` on F24, `+241.5` on F41, `+236.4` on F1, `+221.5` on F14) with higher cast volume, far better Mind Flay discipline (`2.43` vs `2.02` ticks/cast), and vastly stronger consumable/trinket usage.
2. **Peak-Ceiling Proof on `F30 Old Gloomlurker` (92 Parse) & `F7 Ancient of Decay` (87 Parse):** You proved you can execute at an upper-echelon level — `3.00` Mind Flay ticks/cast (`36/12`, `0` clips, `8.1s` true dead time) on `F7`, and `95.64%` SW:P / `91.44%` DP / `0%` MB miss / `780.0 DPS` (`92` parse) with crisp `Foglurker` multi-dotting on `F30`.
3. **Elite Consumable Baseline (Flask + Dual Elixirs + Stat Food + Offensive Potions):** Unlike many mid-parse casters, you kept **100% uptime across all 13 bosses** on `Supreme Power [17628]`, `Shadow Power [11474]`, `Greater Arcane Elixir [17539]`, `Well Fed [1249520]`, and `Wizard Oil`, AND popped `Major Spellblasting Potion [1251932]` on **11 of 13 bosses** (double-potting `F44 Nythus`).
4. **High-Value Vampiric Embrace Raid Healing (`95.3 Boss HPS`, `188,567` Total):** You delivered **`236.1 HPS`** on `F44 Nythus` (`79` heal parse, `82.86%` VE uptime), **`158.2 HPS`** on `F7` (`95` heal parse), **`133.4 HPS`** on `F41` (`94` heal parse), and **`112.9 HPS`** on `F1` (`93` heal parse), meaningfully stabilizing party health on heavy AoE fights.
5. **Zero Early `Devouring Plague` Clips (`0` `<22s` Recasts) & Crisp Target Switching on `F1` Treants (`11` SW:P casts):** You never wasted mana overwriting an active Devouring Plague early across 13 bosses, and on `F1 Bandalar` (`822.4 DPS`) you tagged `11` Treants with SW:P cleanly while holding `2.93` MF ticks/cast.

---

## Section 5: Brutally Honest Priority Action Plan (12 Ranked, Timestamp-Backed Fixes)

1. **[~+350–500 DPS on F43 / +45–60 Raid Boss DPS] Fix Your `F43 Council of Thorns` Multi-DoT & Cooldown Blackout:**
   Maintain `Shadow Word: Pain [10894]` on **all four shared-HP bosses** on a strict 24s cycle (never leave `Baelin Ashleaf` un-DoTted for `189.8s` from `00:04.4 -> 03:14.2` or delay `Lady Starsong` to `00:33.9`!). Use all cooldowns on pull and again at `02:02`–`03:00` (`Analyzing Weaknesses`, `Eye of the Beast`, `Major Spellblasting Potion` x2, `Inner Focus` x2, `Shadow Word: Death` on 18s CD instead of `4/14`, and keep `Vampiric Embrace` rolling). Stay >20 yd from `Lady Starsong` to avoid `98.7s` of `Astral Weakness [1289131]`.
2. **[+65–85 Boss DPS] Cut `434.2s` True Channel-Adjusted Boss Dead-GCD Time (`21.9%`) & `10` Cancelled Boss Mind Blasts:**
   Even after stripping `572.1s` of legitimate 3.0s Mind Flay channels from your `1,006.3s` raw `>2.5s` gaps, you still stood idle for **7 minutes 14 seconds** across 13 bosses. Eliminate avoidable mid-fight stalls (`F43` `01:00.14` `+5.98s` & `00:38.43` `+3.69s`, `F9` `01:53.89` `+4.14s` & `00:49.03` `+3.48s`, `F44` `00:08.87` `+3.48s`, `F46` `00:59.01` `+3.26s` & `01:27.52` `+3.25s`), stop starting late (`F24` `6.86s`, `F30` `3.64s`), and weave instant `SW:P`/`SW:D`/`DP`/`PW:S` while moving instead of double-cancelling `Mind Blast` (e.g., `F20` `01:08.15` & `01:12.12`).
3. **[+25–30 Boss DPS | +40+ DPS on F36] Put `/cast [nochanneling:Mind Flay] Mind Flay` on Your Bar Immediately:**
   Stop losing `140` boss Mind Flay ticks (`2.44` vs `#1` `2.86–3.00` ticks/cast = `~85,000` lost damage at `609.1`/tick). **`15` of your `35` boss clips were literal `1.44s–1.88s` `Mind Flay -> Mind Flay` double-taps**, including **three in 10 seconds inside your `F36 Gharalis` Inner Focus + Potion burn** (`01:04.97 -> 01:06.47 -> 01:07.96` and `01:13.00 -> 01:14.52`) and `9` total clips on `F44 Nythus`.
4. **[+30–40 Boss DPS] Tighten `Mind Blast` (`6.0s` CD) & `Shadow Word: Death` (`18.0s` CD) Cooldown Drift:**
   Your `Mind Blast [10947]` drifted `+2.98s` per cycle (`8.98s` mean vs `6.00s` CD, `200/268` boss casts) and `Shadow Word: Death [1309636]` drifted `+6.01s` median (`72/117` boss casts — only `3/13` on F24, `4/14` on F43, `7/13` on F46). Cast SW:D on cooldown whenever HP is safe (`1,343` avg/hit for 1 instant GCD!) and push `Devouring Plague [19280]` uptime from `52%–76%` on F24/F43/F46 up to `#1` Jake Pr's `93.9%` (`116.7 DPS`).
5. **[+25–35 Boss DPS + Survival] Enchant All 4 Missing Slots & Close Your `6.50%` Boss Mind Blast Miss Rate (`13/200` Resists):**
   Before next raid, enchant **Head** (`Felcloth Hood` -> `+8 Spell Damage [2544]`), **Wrist** (`Dreadmist Bracers` -> `+16 Spell Power [7665]`), **Back** (`Arcanoweave Cloak` -> `+5 All Resistances [1888]`), and **Shoulder** (`Felcloth Shoulders` -> `+5 All Resistances [2488]` or `+5 Nature Res [2486]`). Prioritize Spell Hit upgrades (`Conviction` T1 Shadow 2pc `[1300955]`, `Don Mauricio's Band of Domination`, `Spellweaver's Turban`, `Key to the Kingdom` `+65 SP`) to match `#1`'s **`0.00%` Mind Blast miss rate** (`13` boss resists alone cost `16,835` direct MB damage + broken SW:P casts).
6. **[+60–70 DPS on F46 / Survival] Prevent Your `F46 The Wild King` `5,814` Chain Lightning 1-Shot (`03:20.36`):**
   Track Wild Form's clockwork `~14s` `Chain Lightning [1269904]` timer (`02:37.84, 02:51.19, 03:06.97, 03:20.34`), spread at max 36-yard `Shadow Reach` range away from melee/tank chain arcs, cast **`Power Word: Shield [10901]`** (`952` absorb — sat off CD for `22.54s` after `02:57.81`!), and drink **`Elixir of the Phalanx [1250920]` (`+400 HP, +500 Armor`)** like `#1` Jake Pr (`4,804 + 400 + 952 = 6,156 EHP > 5,814` -> guaranteed survival!).
7. **[+10–15 Boss DPS + Mana Sustain] Keybind `Inner Focus [14751]` (`2` Casts in 93.6 Minutes vs Mirror's `24`!):**
   A free off-GCD `+25%` crit + `0` mana cooldown every 3 minutes was pressed ONLY on `F7@00:19.43` and `F36@01:03.03`. Macro `/cast Inner Focus` directly before a `Mind Blast` (or `Devouring Plague`) on **all 13 bosses** (and twice on 3:30+ fights F24/F43/F44/F46) to leverage Forever Shadowform's `+100%` crit damage bonus.
8. **[+12–18 Boss DPS] Fix Your Opener Macro & `Eye of the Beast [1287840]` Discipline:**
   Pop `Analyzing Weaknesses [1291101]` + `Major Spellblasting Potion [1251932]` (`+47 SP`, 30s) **pre-pull / macroed onto your first `Mind Blast`**, NEVER at `00:02.5–00:06.0` after MB + SW:P + DP already landed (`F1@00:04.27`, `F14@00:05.73`, `F30@00:06.00`). Pop `Eye of the Beast [1287840]` (`+7%` spell hit, 20s!) on **every boss** (skipped on `F20, F24, F36, F41, F43`, where you suffered `5` MB resists!), and press Potion #2 at `02:02` instead of `02:57` on 3:30+ bosses.
9. **[+10–15 Boss DPS] Respec Out of Dead `Silence [15487]` (`0` Casts All Raid) into `Early Demise [1310076]`:**
   You invested 1 talent point in `Silence` and pressed it **zero times across 38 fights**. Move it directly into `Early Demise [1310076]` (`+15%` SW:D execute crit per rank — matching `#1` Jake Pr's `14/3/34` Wild King build), or test `#1` Jroo Xd's `16/0/35` (`2/2 Early Demise` + `5/5 Mental Strength`, dropping `3/3 Twilight Focus`).
10. **[+20–30 Boss DPS] Fix Raid Party Buffs (`Moonkin Aura` Missing on 8/13 Bosses!) & Missing Consumables:**
    Request placement in Balance Druid `Miz Xx`'s group (`Moonkin Aura [24907]` was **0% on 8 bosses** and `<6%` on 3 more — massive DPS loss with Forever's `+100%` Shadow crit damage multiplier!). Add **`Dragonbreath Chili [15851]`** (stacks with `Well Fed [1249520]`), **`Elixir of the Phalanx [1250920]`**, and **`Dark/Demonic Runes`** (`2` used all night -> lets you use a 2nd Spellblasting Potion on F46 instead of `Restore Mana`).
11. **[+15–75 DPS on Cleave Bosses & Trash] Add Engineering AoE (`Goblin Sapper Charge` + `Dense Dynamite`):**
    `#1` Jroo Xd generated **`+74.3 DPS` on F1 Bandalar** (`4,685` Sapper + `3,704` Dynamite on Treants) and **`+59.5 DPS` on F43 Council** (`4,406` Sapper + `6,527` Dynamite x2) purely from off-rotation explosives (plus `Chained Essence of Eranikus` trinket swap on Council = `+47.2 DPS`).
12. **[Speedrun Pace & Trash Survival] Eliminate `377.1s` (`32.2%`) Trash Dead Time, `4` Zero-Damage Pulls & `Rain of Arrows` Soaking:**
    Stop sitting out short trash pulls (`F15`, `F29`, `F33` popped elixirs mid-combat!, `F35`), stop taking `5–12s` to cast your opener (`F3` `9.7s`, `F23` `11.9s`, `F11` `6.4s`, `F25` `6.0s`, `F6` `5.5s`), open with instant `SW:P` instead of cancelling `Mind Blast` twice on fast mobs (`F10`), step out of Blackthorne Ranger `Rain of Arrows [1323243]` (`13,344` avoidable trash damage taken!), and assist urgent `Dispel Magic [988]` calls (safe inside Shadowform!) when healers are pinned.
