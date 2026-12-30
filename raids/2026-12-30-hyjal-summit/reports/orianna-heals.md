# Orianna Heals — Shadow / Holy Priest Full Hyjal Summit GCD-by-GCD Forensic Review

> **Forensic Scope & Spec Split Discovery:** Combat-log spell-ID telemetry across all 13 Hyjal Summit bosses (`1,979.54s`) and all 25 Hyjal trash pulls (`1,172.42s`, `2,018` cast/begincast events) reveals that Orianna Heals did **not** merely swap Shadow → Holy after `F7`. Orianna played a **5-Boss Shadow / 8-Boss Holy split**:
> - **Shadow (`15/3/33`, 5 bosses = `537.00s` + 8 trash pulls = `476.02s`):** `F1` Bandalar, `F7` Ancient of Decay, **`F30` Old Gloomlurker, `F36` Gharalis the Abyssal, `F41` Kathris the Haunted** (plus trash `F3–F6`, `F37–F40`). Average DPS: **398.6 DPS** (`214,047` boss dmg), **14.4 avg DPS parse** (`9, 25, 22, 8, 8`). *(Note: the `38 / 56 / 53` WCL healing parses on `F30 / F36 / F41` are Shadow Priest `Vampiric Embrace` + `Devouring Plague` passive healing parses, not Holy healing dips.)*
> - **Holy (`20/31/0`, 8 bosses = `1,442.55s` + 14 trash pulls + 3 zero-cast pulls):** `F9` Time-Lost Battalion, `F14` Sylvestris & Stormwraith, `F20` Priestess of the Eclipse, `F24` Restoration of Ala'ro, `F27` Tracker Stillwind, `F43` Council of Thorns, `F44` Nythus the Dreambound, `F46` The Wild King. Average HPS: **697.2 HPS** (`1,005,689` effective boss healing), **87.4 avg HPS parse** (`77, 95, 99, 80, 94, 93, 65, 96`), beating same-raid Holy mirror **Arabella Ivanovic (`17/34/0`)** on **7 of 8 shared Holy bosses by `+136,373` healing (`+94.5 HPS`)**.

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

*True GCD Efficiency below is channel-aware (`Mind Flay` = `3.0s` channel, not flagged as dead time) and cast-aware (`B → C` cast time counted as active, while cancelled `B` casts and `>2.5s` gaps between `action_end` and `next_action_start` are counted as true idle time).*

| Fight | Encounter | Spec | Dur | DPS / HPS | WCL Parse | Raid Rank | #1 Zone 3002 Forever Benchmark | Active % | True GCD Eff / Idle >2.5s | Deaths | Fight-Specific Forensic Headline |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| **F1** | Bandalar, Summit Guardian | **Shadow** | 116.50s | **451.3 DPS** *(75.8 VE HPS)* | **9** DPS *(78 HPS)* | #7 DPS | **1,217.4 DPS** (`Jroo Xd`, Shadow) | 97.39% | **96.6%** / 0.0s (0) | 0 | High uptime, crushed by Rank 5 Flay (`17314`), `Distilled Wisdom`, 0 DPS consumes, 6+ unenchanted slots, `Mithril Spurs`, & 5 ST SW:P vs `#1`'s 19 multi-dot SW:P. |
| **F7** | Ancient of Decay | **Shadow** | 73.74s | **442.1 DPS** *(92.1 VE HPS)* | **25** DPS *(82 HPS)* | #3 DPS | **1,023.5 HPS** *(Holy #1)* | 97.22% | **97.4%** / 0.0s (0) | 0 | Near-perfect GCD uptime, but only `28` ticks on `15` Rank 5 Mind Flays (`1.87`/cast — 17 lost ticks), 0 stat food, 0 Shadow elixirs/flask. |
| **F9** | Time-Lost Battalion | **Holy** | 149.28s | **512.7 HPS** | **77** HPS | #4 HPS | **1,327.3 HPS** (`Mortivius Magnificus`) | 98.13% | **69.3%** / **29.4s (4)** | **2*** | Died at `00:27.94` to Basaltus melee (`4,843`, `710` overkill, no `Inner Fire`/no `Fade`), stood **11.78s AFK in Spirit of Redemption**, rezzed at `00:51.36`; **0 dispels** (Arabella `18`). |
| **F14** | Sylvestris & Stormwraith | **Holy** | 148.34s | **687.0 HPS** | **95** HPS | #5 HPS | **1,102.4 HPS** (`Dark Dawns`) | 97.07% | **83.1%** / 10.5s (2) | 0 | Elite 95 parse (+2.0 HPS over Arabella), despite **6.62s opener delay**, 5 cancelled casts, `0%` stat food, and **missing `Prayer of Spirit` + `Prayer of Fortitude` + `GotW`**. |
| **F20** | Priestess of the Eclipse | **Holy** | 95.70s | **819.5 HPS** | **99** HPS | #6 HPS | **1,120.3 HPS** (`Mortivius Magnificus`) | 95.26% | **83.0%** / 2.7s (1) | 0 | **Best fight of the night (99 parse, +311.7 HPS over Arabella)** via huge PoH (`202.7`) & PoM (`200.6`); still **0 dispels** (Arabella `9`, Gondor died to `Lunar Mark`) & missing food/Spirit/Fort. |
| **F24** | Restoration of Ala'ro | **Holy** | 224.05s | **621.0 HPS** | **80** HPS | #6 HPS | **1,264.7 HPS** (`Rise Shine`) | 97.61% | **83.2%** / 2.7s (1) | 0 | Only Holy boss lost to Arabella (`-103.2 HPS`): **11 cancelled casts**, massive **69.31s PoM drought**, `33.79%` OH vs Arabella `12.70%`, 0 food, missing Spirit/Fort/GotW. |
| **F27** | Tracker Stillwind | **Holy** | 130.87s | **778.4 HPS** | **94** HPS | #6 HPS | **1,255.8 HPS** (`Megsy Megs`) | 98.05% | **82.5%** / 8.8s (2) | 0 | Strong 94 parse (`+149.1 HPS` vs Arabella) led by `Flash Heal [10917]` (`295.1`) & `PoM` (`248.3`), but wasted `Inner Focus` on PoM (`00:35.16`) & still lacked Spirit/Fort. |
| **F30** | Old Gloomlurker | **Shadow** | 123.24s | **452.2 DPS** *(108.3 VE HPS)* | **22** DPS *(38 HPS)* | #8 DPS | **1,414.3 HPS** *(Holy #1)* | 95.09% | **93.3%** / 0.0s (0) | 0 | Swapped back to Shadow; wasted GCD #1 casting `Shadowform [15473]` in combat (`00:01.03`), Rank 5 Mind Flay (`59` hits / `23` casts), Mind Blast drifted to `10.16s` avg (`16.56s` max), still no Spirit/Fort. |
| **F36** | Gharalis the Abyssal | **Shadow** | 89.71s | **369.4 DPS** *(153.0 VE HPS)* | **8** DPS *(56 HPS)* | #7 DPS | **1,401.4 HPS** *(Holy #1)* | 87.86% | **86.5%** / 10.6s (2) | 0 | Brutal 8 DPS parse: `7.27s` dead tail after `01:20.03` `Piercing Wail`, `3.30s` gap on `Boiling Scream`, only `36` hits on `18` Rank 5 Mind Flays (`2.00`/cast), `MB` drifted to `13.33s` avg (`22.72s` max). |
| **F41** | Kathris the Haunted | **Shadow** | 133.81s | **299.0 DPS** *(81.4 VE HPS)* | **8** DPS *(53 HPS)* | #17 DPS | **1,231.0 HPS** *(Holy #1)* | 90.20% | **79.2%** / **21.7s (4)** | 0 | Worst boss of the raid: **8 clipped Mind Flays** (`41` hits / `22` casts = `1.86`/cast), `21.7s` dead gaps around `Shadow Vent`/`Soul Tether`, `MB` drifted to `15.35s` avg (`35.27s` max), `2/8` MB resisted. |
| **F43** | Council of Thorns | **Holy** | 251.94s | **771.0 HPS** | **93** HPS | #6 HPS | **1,117.3 HPS** (`Dark Dawns`) | 97.87% | **82.5%** / **24.8s (8)** | 0 | Elite **19.49% overheal** & `+102.6 HPS` vs Arabella; popped all 4 elixirs **mid-fight (`02:07–02:18`)**, went OOM at `03:24` (casting `4x Lesser Heal R1` & `3x GH R2`), late `Contingency Plan` (`03:50.21` — 23s after MT died). |
| **F44** | Nythus the Dreambound | **Holy** | 222.24s | **665.2 HPS** | **65** HPS | #6 HPS | **1,415.9 HPS** (`Megsy Megs`) | 89.45% | **82.5%** / **27.4s (1)** | **1** | Beat Arabella by `+110.9 HPS`, but wasted `Unstable Dream` (+1000% mana regen) on 11x Rank 7 Renews, stutter-cancelled **4 straight Flash Heals**, died to `Crushing Embrace` at `03:16.24`, and stood **15.03s completely AFK in Spirit of Redemption**. |
| **F46** | The Wild King | **Holy** | 220.13s | **752.9 HPS** | **96** HPS | #5 HPS | **1,413.3 HPS** (`Megsy Megs`) | 99.43% | **82.2%** / **16.2s (3)** | 0 | Clutch **96 parse (+139.9 HPS vs Arabella)** & `1` `Dreadful Screech` dispel, marred by a **10.12s dead gap** (`00:36.49–00:46.61`) that wasted `Inner Focus` on self `PW:S` & skipped Cleric's/Mageblood after F44 death. |
| **BOSS** | **13-Boss Totals (5 Sh / 8 Ho)** | **Split** | **1,979.54s** | **108.1 DPS / 535.1 HPS** *(398.6 Sh / 697.2 Ho)* | **67.7** WCL *(14.4 Sh / 87.4 Ho)* | — | `#1` Holy Avg: **1,244.4 HPS** | — | **84.7%** / **154.7s (28)** | **3*** | **56 cancelled boss casts**, **15 clipped MF (`<2.75s`) / 80 lost MF ticks**, **453 R7 Renews (0 R9)**, **177 R5 Mind Flays (0 R6)**, **5 total dispels**. |
| **TRASH** | **ALL_TRASH_COMBINED (25 Pulls)** | **8 Sh / 14 Ho / 3 AFK** | **1,172.42s** | **146.9 DPS** (`172.2k`) / **299.4 HPS** (`351.0k`) | — | — | — | — | **510 casts (26.1 CPM)** / **209.6s >2.5s** | **0** | Active on 22/25 pulls (zero casts on `F15, F33, F35`), `23` cancelled casts, `10` clipped Mind Flays, `3` dispels (`F28` Mistrot), `1` Silence interrupt (`F6` Wrath). |

*\*WCL logs 2 death entries on `F9` (`00:27.94` fatal hit triggering `Spirit of Redemption` + `00:42.95` Spirit expiration) plus 1 on `F44` (`03:31.27` Spirit expiration `15.03s` after `Crushing Embrace` instakill at `03:16.24`), for 3 logged death rows across 2 actual death events.*

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2A. Boss-by-Boss GCD, Cancelled Cast, Channel Clip & Cooldown Cadence Matrix

| Fight | Spec | Dur | Completed Casts | On-GCD Actions | GCD-Eq / Theo | True Eff % | Opener Delay (First Spell) | Cancelled Casts (Time Lost) | Mind Flay Hits/Casts (Lost Ticks) | True Dead Gaps >2.5s (`MM:SS.ss`) & Root Cause | Core CD Avg Interval & Major CD Timestamps |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :--- | :--- |
| **F1** | Shadow | 116.5s | 54 | 53 | 75.0 / 77.7 | **96.6%** | `00:00.66` (`Mind Blast`) | 1 (`0.74s` at `01:55.77` kill) | `59/23` (**10 lost**, 1 `<2.75s` at `00:38.47`) | **None (`0.0s`)** | **MB**: `8.97s` avg (`7.50s` CD, max `12.22s`); **SW:D**: `26.04s` avg (`4` casts); **DP**: `24.98s`; `00:43.90` `Eureka!`. |
| **F7** | Shadow | 73.7s | 37 | 36 | 47.9 / 49.2 | **97.4%** | `00:00.48` (`Mind Blast`) | 0 | `28/15` (**17 lost**, 2 `<2.75s` at `00:55.66`, `01:05.81`) | **None (`0.0s`)** | **MB**: `8.74s` avg (max `11.46s`); **SW:D**: `21.80s` avg (`4` casts); **DP**: `24.59s`; `00:15.10` `Eureka!`. |
| **F9** | Holy | 149.3s | 70 | 67 | 69.0 / 99.5 | **69.3%** | `00:00.90` (`PW:S` self) | **10 (`11.87s`)**: `00:18.59`, `00:42.68`, `01:25.81`, `01:40.60` PoH, `01:42.53` PoH, `01:45.72`, `02:03.04`, `02:23.88`, `02:27.81`, `02:29.04` | — | **29.41s (4)**: `00:02.40–00:07.03` (`4.63s` post-pull idle); **`00:27.30–00:39.72` (`12.41s` AFK in Spirit!)**; `00:42.69–00:51.36` (`8.67s` dead → brez); `01:40.54–01:44.24` (`3.70s` double PoH cancel). | **PoM**: `7/15` (`21.24s` avg, `44.5s` max); `00:17.32` `IF` → `FH R7` (suboptimal); `00:26.76` `Eureka!` (died 1.2s later); `01:55.92` `Mindtap`; **0 Mana Pot / 0 Dark Rune**. |
| **F14** | Holy | 148.3s | 77 | 74 | 82.2 / 98.9 | **83.1%** | **`00:06.62`** (`PW:S`) | 5 (`7.30s`): `00:48.90`, `01:06.14` PoH, `01:06.70` PoH, `01:23.99`, `02:24.47` PoH | — | **10.49s (2)**: `00:00.00–00:06.62` (`6.62s` late pull opener); `02:24.47–02:28.34` (`3.87s` cancelled PoH at kill). | **PoM**: `8/15` (`15.89s` avg, `25.9s` max); `00:29.22` `IF` → `GH R4`; `00:58.56` `Mana Pot`; `01:15.44` `Mindtap`; **0 Dark Rune / 0 Eureka!**. |
| **F20** | Holy | 95.7s | 50 | 48 | 52.9 / 63.8 | **83.0%** | `00:00.05` (`Renew`) | 3 (`4.95s`): `00:09.96`, `00:15.74` PoH (`2.71s`), `01:34.21` | — | **2.69s (1)**: `00:15.76–00:18.45` (`2.69s` PoH cancel + re-cast). | **PoM**: `4/10` (`19.10s` avg, `25.2s` max); `00:15.19` `IF` → `PoH` (good!); `00:35.85` `Mana Pot`; **0 Mindtap / 0 Dark Rune / 0 Eureka!**. |
| **F24** | Holy | 224.1s | 121 | 116 | 124.2 / 149.4 | **83.2%** | `00:00.23` (`PW:S`) | **11 (`~11s`)**: `01:00.22`, `01:01.57`, `01:43.93` PoH, `02:35.71`, `02:51.85` GH, `03:03.51`, `03:10.10`, `03:23.14`, `03:31.55`, `03:36.70`, `03:43.46` | — | **2.67s (1)**: `01:52.87–01:55.54` (`2.67s` movement/retarget). | **PoM**: `9/23` (`23.81s` avg, **`69.3s` drought!**); `00:23.52` & `02:32.37` `Mana Pot`; `00:56.09` `Dark Rune`; `01:10.64` `IF` → `PoH`; `01:43.23` `Mindtap` (missed 2nd `IF` & 2nd `Dark Rune`). |
| **F27** | Holy | 130.9s | 75 | 72 | 72.0 / 87.2 | **82.5%** | `00:01.77` (`FH R7`) | 6 (`~6.5s`): `00:03.57`, `00:10.57`, `00:39.24`, `01:39.67`, `01:41.59` PoH (`3.0s`), `02:10.66` | — | **8.75s (2)**: `00:03.26–00:08.19` (`4.93s` opener FH cancel + movement); `01:41.59–01:45.41` (`3.82s` `Freezing Trap` wave + PoH cancel). | **PoM**: `8/14` (`13.77s` avg, `25.3s` max — best PoM fight); `00:30.77` `Mana Pot`; `00:35.16` `IF` → **`PoM` (wasted!)**; `00:50.22` `Dark Rune`; **0 Mindtap / 0 Eureka!**. |
| **F30** | Shadow | 123.2s | 57 | 56 | 76.7 / 82.2 | **93.3%** | `00:01.03` (**`Shadowform`**!) | 0 | `59/23` (**10 lost**, 1 `<2.75s` at `01:03.69`) | **None (`0.0s`)** | **MB**: `10.16s` avg (**`16.56s` max!**); **SW:D**: `20.50s` avg (`6` casts); **DP**: `24.83s`; `00:30.88` `Eureka!`. |
| **F36** | Shadow | 89.7s | 37 | 36 | 51.7 / 59.8 | **86.5%** | `00:00.54` (`SW:P`) | 0 | `36/18` (**18 lost**, 3 `<2.75s` at `00:15.91`, `00:24.93`, `00:38.64`) | **10.57s (2)**: `00:47.61–00:50.91` (`3.30s` `Boiling Scream` silence/movement); `01:22.44–01:29.71` (`7.27s` `Piercing Wail` fear at `01:20.03` → AFK to kill). | **MB**: `13.33s` avg (`6` casts, **`22.72s` max**); **SW:D**: `27.35s` (`3` casts); **DP**: `28.15s`; `00:26.20` `Eureka!`. |
| **F41** | Shadow | 133.8s | 56 | 56 | 70.6 / 89.2 | **79.2%** | `00:00.59` (`Mind Blast`) | 0 | **`41/22` (25 lost!!, 8 `<2.75s`!)** | **21.69s (4)**: `00:33.98–00:41.27` (`7.29s`); `01:10.57–01:14.12` (`3.55s`); `01:15.62–01:18.93` (`3.31s` `Shadow Vent` + `Stratholme Holy Water`); `01:57.22–02:04.76` (`7.54s` `Soul Tether` / `Birth` phase). | **MB**: `15.35s` avg (`8` casts, **`35.27s` max!**); **SW:D**: `45.34s` (`3` casts); **DP**: `29.73s`; **0 `Eureka!`**. |
| **F43** | Holy | 251.9s | 141 | 128 | 138.5 / 168.0 | **82.5%** | `00:03.02` (`PW:S`) | 6 (`8.32s`): `01:40.24`, `02:36.62` GH R2, `03:15.02` PoH, `03:24.69` GH R2 (`2.83s`), `03:39.41` LH R1, `03:53.38` LH R1 | — | **24.75s (8)**: `00:00.00–00:03.02` (`3.02s` pull); `00:31.15–00:33.87` (`2.73s`); `02:35.06–02:37.62` (`2.56s`); **`03:24.71–04:11.53` (FIVE `2.80–3.60s` OOM-regen gaps totaling `16.44s`!)**. | **PoM**: `15/26` (`17.63s` avg, `38.2s` max); **2x `IF` → `PoH`** (`00:11.29`, `03:18.99` — great!); `2x Mana Pot`, `2x Dark Rune`, `01:33.66` `Mindtap`, `03:49.39` `Eureka!`, `03:50.21` `Contingency Plan` (late). |
| **F44** | Holy | 222.2s | 125 | 120 | 122.3 / 148.2 | **82.5%** | `00:01.18` (`Renew`) | **8 (`6.96s`)**: `00:37.87`, `01:26.87`, `02:13.75`, `02:33.32`, **`03:10.49`, `03:11.03`, `03:11.47`** (4-cast stutter!), `03:14.86` (killed mid-cast) | — | **27.37s (1)**: **`03:14.86–03:42.24` (`27.37s`)** — killed by `Crushing Embrace` at `03:16.24` → **15.03s AFK in `Spirit of Redemption`** (`03:16.24–03:31.27`) + `10.97s` dead to kill. | **PoM**: `10/23` (`19.69s` avg, `35.6s` max); `00:12.48` `IF` → `PoH` (missed 2nd `IF` at `03:12`); `00:51.73` `Mindtap`; `00:55.86` `Unstable Dream`; `02:29.96` `Mana Pot` (late! missed 1st); `02:36.04` `Dark Rune` (missed 1st). |
| **F46** | Holy | 220.1s | 121 | 116 | 120.6 / 146.8 | **82.2%** | `00:01.29` (`Renew`) | 6 (`9.97s`): `00:16.71`, `00:23.44` GH R2 (`2.38s`), **`00:37.35` PoH (`3.0s`)**, `02:07.12`, `02:24.78`, `03:27.19` | — | **16.16s (3)**: `00:23.09–00:25.82` (`2.73s` GH R2 cancel); **`00:36.49–00:46.61` (`10.12s` dead gap after `Malignancy` + PoH cancel!)**; `01:13.97–01:17.29` (`3.31s` `Savage Slam`). | **PoM**: `11/23` (`20.47s` avg, `34.4s` max); `00:35.87` `Mana Pot` (missed 2nd at `02:36`!); `00:36.50` **`IF` → self `PW:S` 10s later (wasted!)**; `01:36.13` `Dark Rune` (late); `02:33.68` `Mindtap`. |

---

### 2B. Shadow Rotation Forensic Breakdown (`F1, F7, F30, F36, F41` — Why Parses Crashed to `9 / 25 / 22 / 8 / 8`)

1. **Rank 5 `Mind Flay [17314]` Bound Instead of Max-Rank 6 `Mind Flay [18807]`:**
   - Across all 5 Shadow bosses (`101` casts) and 8 Shadow trash pulls (`76` casts), Orianna cast **Rank 5 `Mind Flay [17314]` 177 times and Rank 6 `[18807]` ZERO times**.
   - Rank 5 (learned at level 52) has ~23% lower base damage (`294–330` vs Rank 6's `390–426`) plus spell-coefficient penalty. On Bandalar (`F1`), Orianna's Mind Flay averaged **`330.8`/tick** (`848.7`/cast, `167.5 DPS`), compared to `#1` Shadow Priest `Jroo Xd` casting **Rank 6 `[18807]`** for **`668.1`/tick** (`2,004.2`/cast, `301.9 DPS`).
2. **80 Missing Mind Flay Ticks (`2.21` Ticks/Cast vs `#1`'s `3.00` Ticks/Cast):**
   - Across `101` Shadow boss Mind Flay casts (`303` possible ticks), Orianna landed only **`223` ticks** (`73.6%` tick completion): `59/23` on `F1`, `28/15` on `F7` (`1.87`/cast!), `59/23` on `F30`, `36/18` on `F36` (`2.00`/cast!), and `41/22` on `F41` (`1.86`/cast!).
   - Millisecond cast deltas show **both** early mid-channel clips (`15` casts cut at `1.27s–2.65s`, including **8** on `F41`: `00:15.73 [1.52s]`, `00:25.31 [2.28s]`, `00:41.27 [1.59s]`, `01:00.09 [1.50s]`, `01:03.08 [1.50s]`, `01:25.21 [2.65s]`, `01:27.86 [1.91s]`, `01:29.77 [1.50s]`) **and** last-millisecond 3rd-tick clips (`2.80s–2.99s` on `F1, F30, F36, F41`). Compare directly to `#1` `Jroo Xd`: **`51` hits from `17` casts = `3.00` ticks/cast (0 lost ticks)**.
3. **Pure Single-Target Tunneling on Bandalar (`F1`) & Severe `Mind Blast` / `SW:D` Cooldown Drift:**
   - On `F1` Bandalar, `#1` `Jroo Xd` cast **`19` `Shadow Word: Pain [10894]`** (`131` ticks, **`529.6 DPS` from SW:P alone** via multi-dotting adds/spawns). Orianna cast only **`5` SW:Ps** (`35` ticks, `96.7 DPS`) — leaving over **`400+ DPS`** on the floor on Bandalar alone.
   - With `4/5 Improved Mind Blast [15273]`, `Mind Blast [10947]` has a `6.0s` CD + `1.5s` cast = **`7.50s`** cast-to-cast cadence (verified as Orianna's exact `min` on `F1`, `F7`, `F30`, `F41`). Yet Orianna's average MB interval drifted to **`8.97s` (`F1`), `8.74s` (`F7`), `10.16s` (`F30`), `13.33s` (`F36`), and `15.35s` (`F41`, max `35.27s`)**.
   - `Shadow Word: Death [1309636]` (`~18.0s` CD; min `17.98s` on `F30`) drifted to `26.04s` (`F1`, only `4` casts vs `#1`'s `6`), `27.35s` (`F36`), and `45.34s` (`F41`, only `3` casts in `133.8s`).
   - On `F30` (`Old Gloomlurker`), Orianna forgot to enter **`Shadowform [15473]`** before pull and burned GCD #1 (`00:01.03`) toggling it in combat (`99.16%` uptime).
   - On `F1`, `F7`, `F36`, `F41`, Orianna suffered **5 boss spell resists** (`1/13` MB on `F1`, `1/9` MB + `1/4` SW:D on `F7`, `1/6` MB on `F36`, **`2/8` MB on `F41`**) due to missing spell hit gear beyond `Shadow Focus (5/5)`.

---

### 2C. Holy Rotation Forensic Breakdown (`F9, F14, F20, F24, F27, F43, F44, F46`)

1. **453 Casts of Downranked `Renew Rank 7 [10927]` — ZERO Max-Rank `Renew Rank 9 [10929]`:**
   - Across all 8 Holy bosses (`311` casts, `279,196` healing = `27.76%` of Holy output) and trash (`142` casts), Orianna cast **Rank 7 `Renew [10927]` exclusively**, averaging just **`183.6` effective/tick** (`898`/cast) with **`48.5%–56.8%` overheal** on 7 of 8 bosses (`23.21%` on `F43`).
   - Every `#1` `20/31/0` Holy Priest (`Megsy Megs` on Bandalar & Wild King; `Dark Dawns` on Council) casts **100% Rank 9 `Renew [10929]`**, hitting **`415.2–464.4` effective/tick** (`1,953–2,313`/cast) with only **`10.4%–23.0%` overheal**, generating **`562–605 HPS` from Renew alone** (nearly matching Orianna's entire healing kit!).
   - **Most glaring abuse — `F44` `Unstable Dream [1270810]` (`00:55.86`–`01:25.86`):** During 30 seconds of **+1,000% mana regeneration and +15% spell haste**, Orianna cast only `1` `Prayer of Healing` (`00:59.69`), `3` `Flash Heals`, `3` `PW:S`, `2` `PoM`, and **11 casts of Rank 7 `Renew [10927]`** (`00:57.02` through `01:20.99`)! Burning an infinite-mana haste window on a level-44 downranked HoT with `50.79%` overheal instead of blasting `Prayer of Healing` / `Rank 9 Renew` / `Greater Heal R4` directly capped `F44` at a `65` parse.
2. **`Prayer of Mending [1240827 / 1313381]` Severe Cooldown Drift (`~72` Missed Casts):**
   - `Prayer of Mending` has a **`10.0s` cooldown** (verified by Orianna's `10.01s` min on `F27` and `F43`), and was Orianna's highest-efficiency spell on raid-damage bosses (`4.8k`/cast on `F20`, `4.1k`/cast on `F27`, `3.9k`/cast on `F46`, `791.8`/bounce overall).
   - Yet Orianna cast only **`72` PoMs across `1,442.55s`** of Holy boss combat (`~144` theoretical @ 10s, averaging **`13.77s–23.81s`** between casts!), with huge droughts: **`69.3s`** on `F24`, **`44.5s`** on `F9` (death-affected), **`38.2s`** on `F43`, **`35.6s`** on `F44`, and **`34.4s`** on `F46`. Compare `#1` `Megsy Megs` on Wild King (`16` PoMs in `191.0s` = `11.9s` avg, `362.5 HPS`) vs Orianna on Wild King (`11` PoMs in `220.1s` = `20.5s` avg, `194.5 HPS`).
3. **56 Cancelled Casts & Wasted `Inner Focus` / `Mana Pot` / `Dark Rune` / Gnome Racial Cooldowns:**
   - Orianna cancelled **`56` begincasts across the 13 bosses** (`55` on the 8 Holy bosses alone!), led by `11` on `F24`, `10` on `F9`, `8` on `F44` (including **4 consecutive `Flash Heal` stutter-cancels in 1.4s** at `03:10.49`, `03:11.03`, `03:11.47`, `03:11.89`), and `6` each on `F27`, `F43`, `F46`.
   - **`F46` `00:36.49–00:46.61` (`10.12s` Dead Gap + Wasted `Inner Focus`):** Right after `00:35.23` `Malignancy`, Orianna popped `00:35.87` `Restore Mana` and `00:36.50` `Inner Focus`, began `Prayer of Healing` at `00:37.35`, **cancelled it**, stood idle for **`10.12s`**, and burned `Inner Focus` on a self `Power Word: Shield` at `00:46.61`. Similarly, `Inner Focus` was wasted on `Flash Heal R7` on `F9` (`00:17.32`) and on `PoM` on `F27` (`00:35.16`) — never paired with `PoH` (`~1,000+` mana saved) on those 3 fights.
   - **`F43` Council of Thorns OOM Tail (`03:24–04:11`):** Even after `2x Mana Pot`, `2x Dark Rune`, `2x Inner Focus`, and `1x Mindtap`, Orianna ran completely dry in the final 45 seconds — dropping to `3x Greater Heal Rank 2 [10963]` and `4x Lesser Heal Rank 1 [2050]` (`90.3` avg heal!) to fish for `Darkmoon Card: Blue Dragon` procs (`7` procs, `35.05%` uptime), incurring **five `2.8–3.6s` regen gaps (`16.44s`)**.
   - **Gnome Priest Racials Severely Underused:** `Contingency Plan [1277640]` (instant auto-save shield+HoT below 35% HP) was cast **ONCE in the entire raid** — at `03:50.21` on `F43`, **23.3 seconds AFTER tank `Dingyy Il` already died to melee at `03:26.87`** — and **ZERO times** on `F44` Nythus (where `Dingyy Il` died twice!) or `F46` Wild King. `Eureka! [1259823]` (8.0s caster CD) was skipped on **6 of 8 Holy bosses** (`F14, F20, F24, F27, F44, F46`) and `F41` Shadow.

---

### 2D. All 25 Hyjal Trash Pulls Forensic Audit (`F3–F40`)

| Pull | Mob Group | Dur | Spec | Casts | CPM | Opener | Canc | Clip MF | Idle >2.5s | DPS (SB) | Top 3 Casts & Trash Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | Shadow | 25 | 27.6 | 1.32s | 0 | 0 | 0.0s | 213.1 | `MF R5:10, SW:P:4, MB:4` — Clean cadence. |
| **F4** | Druid of the Claw | 115.9s | Shadow | 50 | 25.9 | 1.55s | 2 | **4** | 12.1s | 322.0 | `MF R5:19, SW:P:13, MB:7` — Good multi-SW:P, 4 clipped MFs. |
| **F5** | Druid of the Claw | 25.7s | Shadow | 12 | 28.0 | 1.63s | 0 | 1 | 0.0s | 427.5 | `MF R5:5, SW:P:3, Silence:1` — Solid burst. |
| **F6** | Druid of the Claw | 71.4s | Shadow | 30 | 25.2 | 2.88s | 0 | 3 | 8.6s | 440.6 | `MF R5:13, SW:P:7, MB:6` — Only interrupt all night (`Silence` on `Wrath`!). |
| **F10** | Huntress | 3.2s | Holy | 1 | 18.7 | 1.08s | 2 | 0 | 0.0s | 0.0 | `FH:1` — Stray 3s pull. |
| **F11** | Blackthorne Sentinel | 39.4s | Holy | 16 | 24.4 | 4.36s | 1 | 0 | 7.4s | 0.0 | `PW:S:4, GH:3, Renew:3` — `4.36s` late pull. |
| **F12** | Druid of the Claw | 38.9s | Holy | 21 | 32.4 | 0.59s | 1 | 0 | 3.0s | 0.0 | `Renew:12, PoM:3, FH:3` — High CPM (`32.4`). |
| **F13** | Druid of the Claw | 56.8s | Holy | 21 | 22.2 | **6.12s** | 0 | 0 | **23.0s** | 0.0 | `Renew:15, PW:S:4, PoM:1` — `23.0s` idle/late pull. |
| **F15** | Lady Starsong / Elder... | 11.7s | **AFK(0)** | **0** | **0.0** | **11.65s** | 0 | 0 | **11.7s** | 0.0 | **Zero casts on 11.7s trash pull.** |
| **F16** | Lady Starsong / Elder... | 17.1s | Holy | 11 | 38.5 | 1.75s | 0 | 0 | 0.0s | 0.0 | `Renew:8, PW:S:2, PoM:1` — Peak trash CPM (`38.5`). |
| **F17** | Blackthorne Sentinel | 28.9s | Holy | 17 | 35.3 | 2.14s | 0 | 0 | 0.0s | 0.0 | `Renew:10, PW:S:3, PoM:2` — Clean (`35.3` CPM). |
| **F18** | Ancient Protector | 30.4s | Holy | 16 | 31.6 | 0.59s | 1 | 0 | 3.4s | 0.0 | `FH:7, PW:S:4, Renew:3` — Active tank healing. |
| **F19** | Elder Frostsaber | 83.8s | Holy | 42 | 30.1 | **6.16s** | 1 | 0 | 12.4s | 0.0 | `FH:18, Renew:14, PW:S:7` — `6.16s` late opener (`Shakin Bacøn` died at `00:12.08`!). |
| **F22** | Snow Giant | 159.4s | Holy | 68 | 25.6 | **6.05s** | **6** | 0 | **42.6s** | 3.3 | `Renew:38, PW:S:13, PoM:6` — `42.6s` idle & `6` cancelled casts on longest trash pull. |
| **F23** | Stone Giant | 44.6s | Holy | 17 | 22.9 | 2.44s | 1 | 0 | 11.1s | 0.0 | `Renew:14, PoM:2, PW:S:1` — Light damage. |
| **F25** | Blackthorne Ranger | 34.5s | Holy | 16 | 27.8 | 0.47s | 0 | 0 | 0.0s | 0.0 | `Renew:7, PoH:3, PW:S:3` — Fast PoH response to `Rain of Arrows`. |
| **F26** | Snow Giant | 16.7s | Holy | 7 | 25.2 | 3.39s | 2 | 0 | 6.2s | 0.0 | `Renew:3, PW:S:1, IF:1` — Short pull. |
| **F28** | Lady Starsong / Elder... | 111.9s | Holy | 55 | 29.5 | 2.37s | **4** | 0 | 13.7s | 1.1 | `Renew:15, FH:13, PW:S:7` — **3 `Mistrot` dispels** + `2x Levitate` mid-pull (`5.54s` wasted). |
| **F29** | Old Gloomlurker | 8.7s | Util | 2 | 13.8 | **7.20s** | 0 | 0 | 7.2s | 0.0 | `PW:S:2` — Pull/reset snippet. |
| **F33** | Underdusk Frenzy | 5.4s | **AFK(0)** | **0** | **0.0** | **5.43s** | 0 | 0 | **5.4s** | 0.0 | **Zero casts (`Jet Lagg` died at `00:05.43`).** |
| **F35** | Underdusk Frenzy | 5.1s | **AFK(0)** | **0** | **0.0** | **5.05s** | 0 | 0 | **5.0s** | 0.0 | **Zero casts.** |
| **F37** | Ancient Protector | 95.7s | Shadow | 36 | 22.6 | 3.72s | 1 | 1 | **21.4s** | 366.2 | `MF R5:14, SW:P:11, MB:4` — Three `7–8s` AFK gaps (`00:27.6`, `00:51.3`, `01:17.6`). |
| **F38** | Stone Giant | 26.2s | Shadow | 12 | 27.5 | 0.60s | 1 | 0 | 0.0s | 439.3 | `MF R5:4, SW:P:3, MB:2` — Clean pull. |
| **F39** | Druid of the Claw | 52.8s | Shadow | 23 | 26.1 | 1.53s | 0 | 1 | 8.0s | 360.7 | `SW:P:9, MF R5:7, MB:4` — `8.1s` gap at `00:12.04`. |
| **F40** | Druid of the Claw | 33.9s | Shadow | 12 | 21.2 | **7.47s** | 0 | 0 | 7.5s | 430.5 | `SW:P:5, MF R5:4, MB:2` — `7.47s` late arrival. |
| **ALL** | **25 Trash Pulls Total** | **1,172.4s** | **Split** | **510** | **26.1** | — | **23** | **10** | **209.6s** | **146.9 DPS / 299.4 HPS** | Participated in `22/25` pulls (`0` casts on `F15, F33, F35`); `350,970` trash healing + `172,202` trash dmg. |

---

## Section 3: Spec-Specific Deep Forensic Audits & Mirror / `#1` Forever Benchmark Diff

### 3A. Talent Tree Diff vs `#1` Forever Benchmarks & Same-Raid Mirror

1. **Shadow Build (`15/3/33`) vs `#1` Bandalar Shadow (`Jroo Xd`, `16/0/35`, `1,217.4 DPS`):**
   - **What Orianna skipped:** **`Early Demise (2/2)` (`sp=1310076`)** (core Shadow DPS talent taken by `#1`), **`Inner Focus (1/1)` (`sp=14751`)** (free +25% crit on a key cast), `Mental Strength (5/5 vs 4/5)`, and `Shadow Reach (2/2 vs 1/2)`.
   - **Where Orianna spent those 5 points:** `Twilight Focus (3/3)` in Holy (pushback protection — unneeded in Shadow PvE over raw DPS!), `Silent Resolve (3/3 vs 2/3)`, and `Silence (1/1)` (utility, only used for 1 interrupt on `F6` trash). Dropping `Twilight Focus (3/3)` + 1pt `Silent Resolve` + `Silence` unlocks full `16/0/35` with `Early Demise (2/2)`, `Inner Focus (1/1)`, `Mental Strength (5/5)`, and `Shadow Reach (2/2)`.
2. **Holy Build (`20/31/0`) vs `#1` Forever Holy (`Megsy Megs` & `Dark Dawns`, both `20/31/0`) & Same-Raid Mirror (`Arabella Ivanovic`, `17/34/0`):**
   - Orianna is already on the **exact `#1` Forever `20/31/0` Disc/Holy chassis** (`Soul Warding [402000]` + `Prayer of Mending [401859]` + `Holy Binding [1328569]` + `Spirit of Redemption [20711]`), which is why Orianna crushed `Arabella Ivanovic` (`17/34/0`, missing `Soul Warding` — only `6.9k` PW:S all night vs Orianna's `188.4k` total / `129.3k` on 8 bosses!).
   - **Micro-optimization vs `#1` (`Megsy Megs` / `Dark Dawns`):** Both `#1` `20/31/0` Priests take **`Spiritual Guidance (5/5)`** (+25% Spirit → +Healing) and **`Mental Agility (3/3)`** (-10% instant mana cost — huge for `Renew` + `PW:S` + `PoM`, which make up **`59.7%`** of Orianna's Holy healing!), whereas Orianna is at `Spiritual Guidance (4/5)` and `Mental Agility (2/3)` (spending points on `Inner Focus (1/1)` and `Litany of Light (2/2 vs 1/2)` — plus `Megsy Megs` drops `Divine Fury (5/5)` entirely in favor of `Twilight Focus (3/3)` + `Holy Nova (1/1)` + `Holy Reach (1/2)` because `#1` Holy Priests cast almost zero `Greater Heals`). Even keeping `Inner Focus` + `Divine Fury`, moving 1 point from `Litany of Light (2→1)` into **`Spiritual Guidance (4→5)`** gives Orianna an immediate free `+23` passive Healing Power at `452` Spirit!

---

### 3B. Gear, Enchant, Temp-Oil & Exact-`sp=` Consumable Audit (All `F1 → F24 → F46` Swaps)

#### 1. Gear & Enchant Audit (Shadow `F1` vs Holy `F24`/`F46` vs `#1` Benchmarks)
- **Shadow Set (`F1`, ilvl 63) — Disaster-Tier Preparation (7 Unenchanted Armor/Accessory Slots + `Mithril Spurs` + Wrong Weapon Oil):**
  - **6+ Unenchanted Slots:** `Head: Crown of the Hollow Queen (65)` (missing `+8 Healing/SP`), `Neck: Tempest Talisman (58)` (missing `+6 SP`), `Shoulder: Deadwalker Mantle (62)` (missing `+5 All Res`), `Chest: Garb of Endless Gleam (65)` (missing `+6 SP & +40 Armor`), `Wrist: Rootsilk Cuffs (65)` (missing `+16 SP`), `Hands: Shadowy Laced Handwraps (60)` (missing `+6 SP & +40 Armor`), `Back: Hide of the Wild (62)` (missing `+5 All Res` — also a healing cloak!).
  - **Boots:** `Maleki's Footwraps (62)` had **`Mithril Spurs` (`id=464`)** — mounted speed instead of `Speed Increase` (`id=8737`) or `+6 SP & +40 Armor`!
  - **Weapon:** `Mastersmith's Hammer (60)` had **NO permanent Spell Power enchant** and **`Lesser Mana Oil` (`id=2625`)** instead of **`+65 Spell Power` + `Wizard Oil`** (`Jroo Xd`: `Key to the Kingdom` + `+65 SP Wizard Oil`).
  - **Healing Pieces Left Equipped in Shadow:** `Votive Ring`, `Blessed Band of Light`, `Hide of the Wild`, `Penelope's Rose`, `Torch of Light`, and `Darkmoon Card: Blue Dragon` (only `Briarwood Reed` was a DPS trinket).
- **Holy Set (`F24` & `F46`, ilvl 64 — identical across both snapshots; 11 slot swaps from `F1`):**
  - Swapped into **4P Tier 1 Conviction** (`Halo of Conviction [70]`, `Pauldrons of Conviction [70]`, `Leggings of Conviction [72]`, `Handguards of Conviction [60]` — activating `2P Spirit [1300954]`, `3P Fear Ward [1301041]`, `4P Healing/Damage [1301085]`), `Jeweled Amulet of Cainwyn`, `Robes of the Exalted`, `Whipvine Cord`, `Sayaadstep Sandals`, `Wyrmthalak's Shackles`, `Mindtap Talisman`, and `Gift of the Elven Magi (63)` with `Insight Lesser Mana Oil (id=8216)`.
  - **Remaining Unenchanted / Suboptimal Holy Slots vs `#1` (`Megsy Megs` / `Dark Dawns`):**
    * **`Back: Hide of the Wild (62)`** — **UNENCHANTED** (`Dark Dawns` uses `+5 All Resistances [1888]`).
    * **`Shoulder: Pauldrons of Conviction (70)`** — **UNENCHANTED** (`+5 All Resistances [2488]` available).
    * **Throughput Enchant Gaps vs `#1`:** Orianna uses `Spirit +8` on Head & Legs (`+16 Spirit` = `~3.2 +Healing`), `All Stats +3` on Chest, and `Haste +1%` on Hands; `#1` Holy Priests run **`+8 Healing/SP [2544]`** on Head & Legs and **`+6 SP & +40 Armor [8492]`** on Chest & Hands (`+28` raw Healing Power), plus `Serenity Field (65)` trinket over `Mindtap Talisman (61)`.

#### 2. Exact-`sp=` Consumable & Raid-Buff Forensics (All 13 Bosses)
- **Flask (`13/13` uptime, WRONG flask on all 5 Shadow bosses):** `Distilled Wisdom [17627]` (`100%` on all 13 bosses). Correct for Holy — **wrong on all 5 Shadow bosses (`F1, F7, F30, F36, F41`)**, giving up **`+150 Spell Power`** vs `#1` `Jroo Xd`'s `Supreme Power [17628]`.
- **Stat Food (`8/13` bosses — MISSING on 5 bosses!):** `Well Fed [1249927]` (`100%`) + `Well Fed XP Boost [1243969]` (`100%`) were active on `F9, F27, F30, F36, F41, F43, F44, F46` — and **COMPLETELY MISSING on `F1, F7, F14, F20, F24`** (`5` bosses, vs Arabella's **`13/13`**!). Also `0/13` `Dragonbreath Chili [15851]` on the 5 Shadow bosses.
- **Shadow Offensive Consumables (`0/5` Shadow bosses!):** ZERO `Elixir of Shadow Power [11474]`, ZERO `Greater Arcane Elixir [17539]`, ZERO `Major Spellblasting Potion [1251932]`, ZERO `Goblin Sapper Charge [13241]` / `Dense Dynamite [23063]` (which gave `#1` `Jroo Xd` `74.3 DPS` + massive SP/crit scaling on Bandalar).
- **Holy Healing Elixirs (`Greater Cleric's Elixir [1250926]` & `Greater Mageblood Elixir [1250948]`) — Chaotic Management:**
  - Active at pull on `F9` (`18.70%` until death at `00:27.94`), then **NEVER re-drunk for 7 straight bosses (`F14, F20, F24, F27, F30, F36, F41`)**.
  - On `F43` (`Council of Thorns`), `Fortitude [1250931]` (`45.07%`), `Mongoose [17538]` (`48.11%`), `Greater Cleric's` (`46.90%`), and `Greater Mageblood` (`49.37%`) were all clicked **MID-COMBAT between `02:07.56` and `02:18.39`** (causing a `2.81s` Renew gap at `02:13.86–02:16.67`!).
  - Kept on `F44` (`88.30%` until death at `03:16.24`), then **NOT re-drunk for `F46` Wild King (`0%`)**.
- **CRITICAL RAID-BUFF BLACKOUT (`F14, F20, F24, F27, F30` — 5 Consecutive Bosses!):**
  - After dying on `F9` (`00:27.94`), Orianna played **FIVE CONSECUTIVE BOSSES (`F14, F20, F24, F27, F30` — 40+ minutes!) with ZERO `Prayer of Spirit [27681]` AND ZERO `Prayer of Fortitude [21564]`**, plus **ZERO `Gift of the Wild [21850]` on `F14, F20, F24`**! That threw away `~44 Spirit` (`Spiritual Guidance` +Healing + `Blue Dragon` MP5) and `~700 Max HP` across 4 Holy bosses and 1 Shadow boss.
  - **`Inner Fire [10952]` Missing on 11 of 13 Bosses:** Only active on `F7` (`100%`) and `F41` (`100%`), missing on **`F1, F9, F14, F20, F24, F27, F30, F36, F43, F44, F46`** — whereas BOTH `#1` Holy (`Megsy Megs`) and `#1` Shadow (`Jroo Xd`) maintain **`100.00%` `Inner Fire`**.

---

### 3C. Exact Death Forensics (`F9` & `F44` — Root Lethal Trigger vs `Spirit of Redemption` AFK)

1. **`F9` — Time-Lost Battalion (Fatal Hit at `00:27.92`, Spirit Expiration at `00:42.95`):**
   - `00:12.43–00:16.44`: `Fel Kindling [1290729]` ticks 5x on Orianna (`1,032` absorbed, `527` damage taken — never dispelled by Orianna!).
   - `00:23.14` (`1234737`): `Huntress` `Glaive` hits Orianna for `958` (`6,017 → 5,059 HP`).
   - `00:24.32` (`1235923`): Orianna self-shields (`PW:S`, `1,198` absorb).
   - `00:24.82` (`1236424`): `Huntress` melee hits for `2,063` (`1,198` absorbed, `865` through → `4,238 HP`). **Threat alarm bells are screaming — mobs are in melee on Orianna!**
   - `00:25.80`: Casts `Renew` on `Archdruid Bam`. **NO `Fade [10942]` (`0` casts on F9!). NO self-Flash Heal.**
   - `00:26.76`: Pops `Eureka! [1259823]` — still **no `Fade`**.
   - `00:27.92` (`1239522`): Boss **`Basaltus`** melees Orianna for **`4,843` (`710` overkill)** → triggers **`Spirit of Redemption`** at `00:27.94` (`1239537`). **Because `Inner Fire [10952]` was missing (`0%` uptime), Orianna lacked `+1,395` armor (~15% extra physical DR ≈ `~850` damage saved on a `5,553` raw hit), which alone would have prevented the `710` overkill!**
   - **`00:27.94 → 00:39.72` (`11.78s` COMPLETELY AFK IN SPIRIT OF REDEMPTION!):** Casts **nothing for 11.78 seconds**, then casts just two Rank 7 `Renew`s (`00:39.72`, `00:41.19`) and gets a `Flash Heal` (`00:42.68`) interrupted when `Spirit of Redemption` expires at **`00:42.95` (`1254551`, `15.014s` later)**. Rezzes at `00:51.36` with all buffs/elixirs wiped.
2. **`F44` — Nythus the Dreambound (Instant-Kill at `03:16.24`, Spirit Expiration at `03:31.27`):**
   - `03:03.34` (`5546674`): `Crushing Bramble` roots raid targets with `Crushing Embrace [1334278]` (`3.0s` warning debuff = `1.35%` uptime on Orianna).
   - `03:06.32` (`5549655`): `Crushing Bramble` begins the `10.0s` lethal cast `Crushing Embrace [1331365]`.
   - `03:10.49–03:11.89`: Orianna stutter-cancels **4 `Flash Heal`s in a row**, completes two `Flash Heal`s (`03:13.37`, `03:14.86`), and starts another `Flash Heal` at `03:14.86`.
   - **`03:16.24` (`5559573`, exact `88.30%` timestamp where all buffs/elixirs drop!):** Orianna's `Crushing Bramble` finishes `Crushing Embrace [1331365]` and **instantly kills Orianna from 100% HP (`5,762 / 5,762` at `03:16.12`)**, triggering `Spirit of Redemption`.
   - **`03:16.24 → 03:31.27` (`15.03s` COMPLETELY AFK IN SPIRIT OF REDEMPTION!):** While Nythus still had 26 seconds of lethal raid damage left (`Rootbound Agony` + `Breath of Decay`), Orianna cast **ZERO spells for the entire 15.03-second `Spirit of Redemption` duration** before expiring at `03:31.27` (`5574606`, WCL `KB = None`). *(Raid DPS failed to break Orianna's bramble in time, so the death itself is shared with DPS — **wasting all 15 seconds of free Angel healing is 100% on Orianna**.)*

---

### 3D. Direct Same-Raid Mirror Diff: Orianna Heals (`20/31/0`) vs Arabella Ivanovic (`17/34/0`)

| Metric (Shared 8 Holy Bosses unless noted) | Orianna Heals (`20/31/0`, ilvl 64) | Arabella Ivanovic (`17/34/0`, ilvl 63) | Forensic Verdict |
| :--- | :---: | :---: | :--- |
| **Shared 8 Holy Bosses Effective Healing** | **`1,005,689` (`697.2 HPS`)** | `869,316` (`602.6 HPS`) | **Orianna wins 7 of 8 bosses by `+136,373` (`+94.5 HPS`)** (`+311.7` F20, `+191.3` F9, `+149.1` F27, `+139.9` F46, `+110.9` F44, `+102.6` F43, `+2.0` F14; only lost F24 `-103.2`). |
| **Shared 8 Holy Bosses Avg Parse** | **`87.4`** (`99` best, 5x `93+`) | `67.0` (`95` best on F14) | Orianna's `20/31/0` `Soul Warding` + `Flash Heal`/`PoH` burst crushes `17/34/0`. |
| **`Power Word: Shield [10901]` Output** | **`129,331` (8 bosses) / `188,377` (ALL)** | `6,908` (ALL raid — `3` casts!) | Massive structural advantage for Orianna's `Soul Warding` spec. |
| **Total Raid Dispels (`Dispel Magic [988]`)** | **`5` total (`5` during Holy fights)** | **`53` total (`32` during Orianna's Holy fights)** | **Brutal failure by Orianna:** `0` vs `18` on `F9` Battalion; `0` vs `9` on `F20` Priestess (`Gondor` died to `Lunar Mark`); `1` vs `3` on `F24`; `3` vs `2` on `F28`; `1` vs `0` on `F46`. |
| **Renew Rank Used** | `453x` **Rank 7 `[10927]`**, `0x` Rank 9 | `474x` Rank 7 `[10927]`, `50x` Rank 9 `[10929]` | **Both** raid Priests over-rely on Rank 7 instead of `#1`'s 100% Rank 9 `[10929]`. |
| **Overheal % (F14 / F24 / F43 / F46)** | `39.1% / 33.8% / 19.5% / 33.1%` | `24.4% / 12.7% / 14.4% / 37.7%` | Arabella is much cleaner on `F14` & `F24` (where Orianna lost by `-103.2 HPS`). |
| **Stat Food (`Well Fed [1249927]`)** | **`8/13` bosses** (missing `F1, F7, F14, F20, F24`) | **`13/13` bosses (`100%`)** | Arabella had 100% consumable discipline; Orianna dropped food for 5 bosses. |
| **Deaths (All 13 Bosses + Trash)** | `3` logged (`2` lethal triggers: `F9`, `F44`) | **`0` deaths all night** | Orianna's `F9` death was 100% preventable (`Inner Fire` + `Fade`). |

---

## Section 4: Legitimate Data-Backed Strengths

1. **Legitimately Elite `20/31/0` Holy Throughput Ceiling (`87.4` Avg Parse, FIVE `93–99` Parses):** Across all 8 Holy bosses, Orianna delivered **697.2 HPS** (`1,005,689` effective healing) — peaking at a **99 parse (`819.5 HPS`) on `F20` Priestess of the Eclipse**, **96 (`752.9 HPS`) on `F46` The Wild King**, **95 (`687.0 HPS`) on `F14` Sylvestris**, **94 (`778.4 HPS`) on `F27` Tracker Stillwind**, and **93 (`771.0 HPS`) on `F43` Council of Thorns**.
2. **Decisive `+94.5 HPS` Victory Over Same-Raid Mirror (`7–1` Head-to-Head):** Despite dying on `F9` and `F44` and missing `Prayer of Spirit` on 4 Holy bosses, Orianna out-healed `Arabella Ivanovic` by **`+136,373` effective healing** on their 8 shared Holy bosses — winning by `+311.7 HPS` on `F20`, `+191.3 HPS` on `F9`, `+149.1 HPS` on `F27`, and `+139.9 HPS` on `F46`.
3. **High-Value `Soul Warding [402000]` Shield Mastery:** Orianna leveraged `20/31/0` exactly as `#1` Forever Holy Priests do, delivering **`129,331` effective `Power Word: Shield [10901]` absorption (`100` casts, `12.86%` of Holy boss output, `0.68%` OH on `F44`, `6.68%` OH on `F43`)** versus Arabella's `6,908` all raid.
4. **Clutch Low-Overheal & Mana-CD Execution on `F43` Council of Thorns (`19.49%` OH, `93` Parse):** On the raid's longest, highest-healing fight (`251.94s`, `754k` raid healing), Orianna posted a razor-sharp **`19.49%` overheal** (`5.79%` OH on `PoH`, `2.71%` OH on `FH R7`), paired **both `Inner Focus` casts (`00:11.29`, `03:18.99`) with `Prayer of Healing`**, and committed `2x Restore Mana`, `2x Dark Rune`, and `1x Mindtap`.
5. **High Mechanical Pressing Rate on Shadow Openers (`96.6%` on `F1`, `97.4%` on `F7`):** Orianna did not AFK on early Shadow fights (`0.0s` dead gaps `>2.5s` on `F1`, `F7`, and `F30`, with `0.48s–0.66s` openers). That proves fixing Rank 6 Mind Flay, channel clipping, gear/enchants, and DPS consumables will immediately skyrocket Shadow DPS without needing a personality transplant.

---

## Section 5: Brutally Honest Priority Action Plan (12 Ultra-Specific, Timestamp-Backed Fixes)

1. **Train & Bind Max-Rank `Mind Flay Rank 6 [18807]` and Stop Clipping Tick 3 (`+150–250 DPS` on Shadow Swaps):**
   - Delete `Mind Flay Rank 5 [17314]` (`177` casts all night, `336.9` avg tick vs `#1`'s `668.1` on Rank 6 `[18807]`) from every action bar immediately.
   - Wait for the full `3.0s` 3rd tick before pressing `Mind Blast` or re-channeling. You lost **`80` out of `303` possible Mind Flay ticks (`2.21`/cast)** across your 5 Shadow bosses (`41/22` on `F41`, `28/15` on `F7`, `36/18` on `F36`) vs `#1` `Jroo Xd`'s **`3.00`/cast (`51/17`)**.
2. **Actually Cast Spells During `Spirit of Redemption [20711]` (`26.8s` of Free Infinite-Mana Healing Thrown Away!):**
   - On `F9` (`00:27.94`–`00:42.95`), you sat **11.78s AFK** before casting two Rank 7 Renews; on `F44` (`03:16.24`–`03:31.27`), you cast **ZERO spells for all 15.03 seconds**.
   - The instant `Spirit of Redemption` triggers, slam `Prayer of Healing [10961]` / `Greater Heal Rank 4 [10965]` / `Flash Heal Rank 7 [10917]` for 15 straight seconds — that alone is `15k–25k` free raid healing per trigger.
3. **Replace `Renew Rank 7 [10927]` Spam (`453` Casts, `0` Rank 9) With Max-Rank `Renew Rank 9 [10929]` — Especially During `Unstable Dream`:**
   - `#1` `20/31/0` Holy Priests (`Megsy Megs`, `Dark Dawns`) cast **100% Rank 9 `Renew [10929]`** (`415–464` effective/tick, `562–605 HPS` from Renew alone). Your Rank 7 averaged `183.6`/tick with `48.5%–56.8%` overheal on 7 of 8 Holy bosses.
   - Never waste `F44` `Unstable Dream [1270810]` (`00:55.86`–`01:25.86`, **+1,000% mana regen & +15% haste**) on `11` casts of Rank 7 Renew — blast `Prayer of Healing`, `Renew Rank 9`, and `Greater Heal Rank 4` for the full 30s.
4. **Stop Playing Shadow in Unenchanted Healing Gear With `Distilled Wisdom` & `Mithril Spurs`:**
   - On `F1` & `F7`, you wore `Distilled Wisdom [17627]` instead of `Supreme Power [17628]` (`-150 SP`), zero `Shadow Power [11474]` (`-40 SP`), zero `Greater Arcane Elixir [17539]` (`-35 SP`), zero `Major Spellblasting Potion [1251932]`, zero `Sappers`/`Dynamite`, `Lesser Mana Oil` with no permanent enchant on `Mastersmith's Hammer`, **`Mithril Spurs`** on boots, and **7 unenchanted slots** (`Head, Neck, Shoulder, Chest, Wrist, Hands, Back`).
   - Either gear, enchant (`+65 SP + Wizard Oil`, `+16 SP` wrist, `+6 SP/+40 Armor` chest/hands/legs, `+8 SP` head, `+6 SP` neck), and pot your Shadow set properly (plus re-spec `15/3/33 → 16/0/35` for **`Early Demise (2/2)`** + **`Inner Focus (1/1)`**), **or stay Holy full-time where you parse 87–99**.
5. **Fix Your Dispel Contribution (`5` vs Arabella's `53`; `0` on `F9` & `F20`):**
   - Even excluding your 5 Shadow bosses and 8 Shadow trash pulls, Arabella out-dispelled you **`32` to `5`** during your Holy segments — including **`18–0` on `F9` Battalion** (`Fel Kindling` ticked 5x on you personally!) and **`9–0` on `F20` Priestess** (where `Gondor` died to `Lunar Mark`). Bind `Dispel Magic [988]` on mouseover and actively clear `Fel Kindling`, `Lunar/Umbral Mark`, and `Lucent Beam`.
6. **Eliminate Post-Death Buff Blackouts (`5` Bosses Without `Prayer of Spirit` / `Prayer of Fortitude`; `11/13` Without `Inner Fire`):**
   - After dying on `F9` (`00:27.94`), you played **`F14, F20, F24, F27, F30`** with **`0%` `Prayer of Spirit [27681]`** (`-44 Spirit` → lost `Spiritual Guidance` +Healing & `Blue Dragon` regen) and **`0%` `Prayer of Fortitude [21564]`** (`-700 HP`), plus `0%` `Gift of the Wild` on `F14–F24`.
   - Maintain **`Inner Fire [10952]`** at `100%` on every boss (`2/13` tonight). Its `+1,395` armor alone would have prevented the `710` overkill from `Basaltus` on `F9` (`00:27.92`), and pairing it with **`Fade [10942]`** (`0` casts on `F9` despite taking `Huntress` melee 3.1s earlier!) eliminates your only preventable boss death.
7. **Lock `Prayer of Mending [1240827]` Onto Its `10.0s` Cooldown (`~72` Missed Casts Across 8 Holy Bosses):**
   - Your PoM averaged `13.8s–23.8s` (`72` casts vs `~144` theoretical), with massive droughts (`69.3s` on `F24`, `38.2s` on `F43`, `35.6s` on `F44`, `34.4s` on `F46`). At `792`/bounce (`3.9k–4.8k`/cast on raid-damage bosses), tightening PoM from `~19s` to `~11s` adds **`+80–150 HPS`** on every single Holy boss.
8. **Cut Your `56` Cancelled Boss Casts & Fix `Inner Focus [14751]` Pairings:**
   - Stop stutter-cancelling `Flash Heal` (`11` cancels on `F24`, `10` on `F9`, `8` on `F44` including 4 in 1.4s at `03:10.49`–`03:11.89`) and cancelling `3.0s` `Prayer of Healing` casts (`01:40.60` & `01:42.53` on `F9`; `00:37.35` on `F46` which triggered a **`10.12s` dead gap** and wasted `Inner Focus` on self `PW:S` at `00:46.61`).
   - Pair `Inner Focus` **exclusively** with `Prayer of Healing` (as you did cleanly on `F20`, `F24`, `F43`, `F44`) — never on `Flash Heal` (`F9` `00:17.32`), `PoM` (`F27` `00:35.16`), or `PW:S` (`F46` `00:46.61`).
9. **Fix `13/13` Stat Food & Stop Skipping / Mid-Fight Chugging Healing Elixirs:**
   - Eat `Well Fed [1249927]` before **every** pull (`8/13` tonight — missing on `F1, F7, F14, F20, F24` vs Arabella's `13/13`).
   - Re-drink `Greater Cleric's Elixir [1250926]` + `Greater Mageblood Elixir [1250948]` immediately after any death (`F9` death left them at `0%` on `F14, F20, F24, F27`; `F44` death left them at `0%` on `F46`) and check durations pre-pull so you never waste `2.8s` chugging 4 elixirs mid-combat like `F43` (`02:07–02:18`).
10. **Press Your Gnome Priest Racials (`Contingency Plan [1277640]` & `Eureka! [1259823]`):**
    - `Contingency Plan` (free instant tank-save below 35% HP) was cast **ONCE all raid** (`F43` `03:50.21` — 23s *after* `Dingyy Il` already died at `03:26.87`). Cast it on the MT every single boss (especially `F44` Nythus and `F46` Wild King).
    - Cast `Eureka!` on every Holy boss (`0` casts on `F14, F20, F24, F27, F44, F46`) and `F41` Shadow.
11. **Finish Holy Gear Enchants & Move 1 Talent Point Into `Spiritual Guidance (5/5)`:**
    - Enchant `Hide of the Wild` (`+5 All Resistances [1888]`) and `Pauldrons of Conviction` (`+5 All Resistances [2488]`), and upgrade `Halo`/`Leggings` (`Spirit +8` → `+8 Healing/SP [2544]`) and `Robes`/`Handguards` (`+6 SP & +40 Armor [8492]`) to match `#1` Holy Priests (`Megsy Megs` / `Dark Dawns`).
    - Move 1 Holy point from `Litany of Light (2→1)` into **`Spiritual Guidance (4→5)`** (`+5%` of `452+` Spirit = `+23+` permanent Healing Power), and pair with `Mental Agility (3/3)`.
12. **Tighten Shadow Multi-Dotting, `Mind Blast`/`SW:D` Cadence, Pre-Pull `Shadowform`, & Trash Pull Readiness:**
    - Multi-dot adds on `F1` Bandalar (`5` SW:Ps vs `#1`'s `19`), cast `Shadowform [15473]` *before* pull (`F30` `00:01.03`), stop drifting `Mind Blast` (`8.7s–15.4s` avg vs `7.50s` cadence) and `SW:D` (`21s–45s` vs `18s` CD), and eliminate `6–7s` late openers on Holy bosses/trash (`F14` `00:06.62`, `F19` `00:06.16`, `F22` `00:06.05`, `F40` `00:07.47`) plus the `3` zero-cast trash pulls (`F15, F33, F35`).
