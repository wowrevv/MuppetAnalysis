# Jet Lagg — Restoration Druid Full Hyjal Summit GCD-by-GCD Forensic Review

**Character:** Jet Lagg (`Restoration Druid`, `11/0/40`, `ilvl 63`, Stats: `344 Int / 511 Spi / 295 Sta`)  
**Raid Scope:** All 13 Hyjal Summit Bosses (`32:59.55` combat) + All 25 Hyjal Trash Pulls (`19:32.42` combat)  
**Overall Totals:** **1,672,404 Boss Healing (`844.8 HPS`, 35.5% of Raid Boss Healing, 41.60% OH)** | **864,199 Trash Healing (`737.1 HPS`)** | **2,536,603 Total Healing (`804.6 HPS`, 39.87% OH)** | **93.8 Avg Parse (Three 99s: F7, F14, F41)** | **#1 Raid Healer on 11/13 Bosses** | **35 Dispels (#2 in Raid)** | **1 Verified Death (`F33 Underdusk Frenzy`, 0 Boss Deaths)**

> **Executive Verdict:** Jet Lagg is already our guild's primary healing backbone—carrying more than a third of all boss healing, winning 11 of 13 raid HPS meters, posting three 99s (`F7`, `F14`, `F41`), and ranking #2 in the entire raid with 35 dispels. **However, raw parse percentiles hide a massive 360–600 HPS ceiling gap against `#1` Zone 3002 Classic+ Forever Restoration Druids—even on bosses where Jet Lagg casts at HIGHER CPM than `#1` (`F1 Bandalar`: 34.0 vs 33.1 CPM; `F46 The Wild King`: 29.7 vs 28.6 CPM).** Five concrete, mathematically verified leaks explain the entire gap: (1) an inverted **Rejuvenation R10-spam spell mix** (`44.1%` OH) instead of `#1`'s **Regrowth R9 dominance** (`21–31%` OH), compounded by 20 wasted `Rejuv R1 [774]` GCDs on `F46`; (2) **43.7% `Swiftmend [18562]` utilization (59/135)** despite Forever Swiftmend **not consuming HoTs**, plus **0 `Tranquility` casts** and **7/13 unused `Nature's Swiftness [17116]`**, directly contributing to preventable tank deaths on `F43` and `F44`; (3) the **`F33 Underdusk Frenzy` post-death buff catastrophe**, where dying in 5.43s wiped `Greater Cleric's Elixir [1250926]` and `Greater Mageblood Elixir [1250948]` after just `5.41s` of total uptime all night and left Jet Lagg with **ZERO `Gift of the Wild [21850]` for the final FIVE bosses (`F36–F46`)** and **ZERO `Arcane Brilliance [23028]` on `F36–F44`**; (4) **19 `Regrowth R7 [9856]` HoT collisions** (12 completely blocked by active R9 + 7 overwrites); and (5) **333.19s of true dead gaps `>2.5s`**, **33 cancelled boss casts** (6 on `F20` alone), **2 unenchanted slots**, a dead point in `Moon and Stars [16821]`, and clipped/self-only `Innervate [29166]` usage.

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + `ALL_TRASH_COMBINED`)

*Note on Parse Count:* Verified boss parses across the 13 encounters are `[97, 99, 86, 99, 87, 92, 96, 90, 95, 99, 95, 90, 94]` (**93.8 average**, **three 99s** on `F7`, `F14`, `F41`, plus `97` on `F1` and `96` on `F27`). *True Dead Gaps (`>2.5s`)* exclude active `BeginCast -> Cast` durations (`Regrowth` 1.95s, `Wild Growth` 2.43s, `Healing Touch` 2.91s) so casting time is never miscounted as idle air.

| Fight | Encounter | Duration | HPS (% Raid) | Overheal % | WCL Parse | Raid Rank | `#1` Zone 3002 HPS | WCL Active % | GCD Busy % | True Gaps `>2.5s` | Deaths | Fight-Specific Headline Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar, Summit Guardian | 1:56.50 | **962.7** (47.4%) | 44.08% | **97** | #1 | 1,563.7 (`Littlecat Ofc`) | 97.50% | **90.0%** | 3.08s (1) | 0 | Best GCD cadence (`34.0` CPM > `#1`'s `33.1`), but 35 Rejuv R10 (`54.0%` OH) vs `#1`'s 35 Reg9 (`11.0%` OH) costs -601 HPS. |
| **F7** | Ancient of Decay | 1:13.74 | **938.0** (42.4%) | 43.60% | **99** | #1 | 1,200.8 (`Megs Megsy`) | 99.66% | 83.4% | 3.67s (1) | 0 | 99 parse + strong WG (`12.4%` OH), but `3.67s` idle opener (raid FF only 79.3%), only 2/5 Swiftmends, 8x Reg7 (`42.3%` OH). |
| **F9** | Time-Lost Battalion | 2:29.28 | **622.0** (38.9%) | **56.11%** | **86** | #1 | 1,219.3 (`Nemnem Ceycey`) | 97.37% | 76.5% | 20.10s (6) | 0 | Lowest parse + worst OH (`56.1%`; Rejuv `60.8%`, WG `64.7%`); 6 dispels + Orianna Rebirth (`0:49.91`), no Serenity used. |
| **F14** | Sylvestris & Stormwraith | 2:28.34 | **818.9** (35.1%) | 42.35% | **99** | #1 | 1,195.1 (`Betsujin Druid`) | 98.66% | 73.4% | 28.87s (8) | 0 | 99 parse, but 5 cancelled casts, only 3/10 Swiftmends, NS wasted on instant Rejuv (`0:43.54`), Innervate clipped (`2:14.01`). |
| **F20** | Priestess of the Eclipse | 1:35.70 | **775.9** (31.3%) | 36.64% | **87** | #2 | 1,387.9 (`Seradelphine`) | **90.61%** | **64.3%** | 19.27s (5) | 0 | Worst mechanical fight: `23.8` CPM, **6 cancelled casts** (2x opener Reg9, 2x WG right as Gondor died at `1:13.67`), 2/7 SM. |
| **F24** | The Restoration of Ala'ro | 3:44.05 | **749.2** (32.8%) | 46.36% | **92** | #1 | 1,338.2 (`Plush Plushington`) | 95.81% | 68.4% | **68.68s** (15) | 0 | `6.64s` opener delay; burned `Serenity` at `1:19.40` straight into an `11.85s` Wave 1->2 intermission; Innervate clipped (`3:27.85`). |
| **F27** | Tracker Stillwind | 2:10.87 | **909.8** (34.2%) | 38.51% | **96** | #1 | 1,322.6 (`Angua Swift`) | 98.13% | 76.5% | 26.00s (7) | 0 | Strong Reg9 output (`50.9%` of heal), but hit by 3 Freezing Traps (`1:06.21`, `1:31.46`, `1:34.84`), 5 cancels, 2x blocked R7 on Dingyy. |
| **F30** | Old Gloomlurker | 2:03.24 | **902.6** (45.1%) | 39.92% | **90** | #1 | 1,545.9 (`Nyrdle Wastaken`) | 96.32% | 73.3% | 17.46s (5) | 0 | Only **2/9 Swiftmends** (`89.12s` gap!), Innervate cast at `1:53.25` with `9.99s` left (50% wasted!), 1x blocked R7 on Dingyy. |
| **F36** | Gharalis the Abyssal | 1:29.71 | **963.7** (37.4%) | **22.68%** | **95** | #1 | 1,612.0 (`치킨파괴자 아즈랗`) | 97.43% | 69.6% | 26.10s (4) | 0 | Sharpest OH (`22.7%`), but **NO GotW/AB/Cleric's/Mageblood** post-F33; `6.22s`+`5.94s` early gaps; `10.03s` tail = Piercing Wail CC (`1:20.0`). |
| **F41** | Kathris the Haunted | 2:13.81 | **891.0** (50.7%) | 41.14% | **99** | #1 | 1,311.8 (`Trop Jeune`) | 98.96% | 77.6% | 18.03s (4) | 0 | 99 parse carrying **50.7% of raid healing** with 0 cancels; **NO GotW/AB/Cleric's/Mageblood**; only 4/9 SM; `8.41s` gap during Soul Tether/Rip. |
| **F43** | Council of Thorns | 4:11.94 | **962.9** (32.2%) | 28.92% | **95** | #1 | 1,323.9 (`Lightwater Xx`) | 99.33% | 81.0% | **53.13s** (13) | 0 | 12x Poison dispels + 0 cancels, but **NO GotW/AB**, `92.11s` SM gap, **NS unused**, Superior Mana Pot (`1:16.14`), 3.75s heal pause as Dingyy died. |
| **F44** | Nythus the Dreambound | 3:42.24 | **922.6** (32.6%) | 47.03% | **90** | #2 | 1,406.5 (`Phonics Form`) | 98.42% | 73.5% | 30.03s (8) | 0 | 7 raid deaths; **NO GotW/AB**, 0 Dark Runes, **SM ready 20s while Dingyy died by 8 HP (`2:02.01`)**, cancelled Rebirth (`0:40.48`), `3.20s` gap on Brambles. |
| **F46** | The Wild King | 3:40.13 | **686.1** (28.1%) | 43.35% | **94** | #1 | 1,192.2 (`Voq Voq`) | 98.31% | 80.0% | 18.76s (6) | 0 | 10x Malignancy dispels, but **NO GotW**, **20 wasted `Rejuv R1` GCDs (1,942 heal!)**, 3x blocked R7 (`3.6` ticks/cast!), -506 HPS vs same-spec `#1`. |
| **BOSS TOTAL** | **All 13 Bosses** | **32:59.55** | **844.8** (35.5%) | **41.60%** | **93.8** | **#1 (11/13)** | — | **97.3%** | **76.0%** | **333.19s (83)** | **0** | **882 / 1,319.7** theoretical on-GCD casts; **59/135 Swiftmends (43.7%)**; **33 cancels**; **0 Tranquility**. |
| **TRASH** | **`ALL_TRASH_COMBINED` (25 Pulls)** | **19:32.42** | **737.1** (864.2k) | ~36.5% | — | — | — | — | **63.7%** | **355.8s** | **1** (`F33`) | **430 / 781.6** on-GCD casts; 4 zero-cast pulls (`F10, F15, F29, F35`); **died `F33` (`0:05.43`) losing Cleric's/Mageblood/GotW/AB**. |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit

### 2.1 Measured Spell Cast Times (Verified from `BeginCast -> Cast` Deltas)
From Jet Lagg's own millisecond event stream (`1%` Glove Haste + raid haste baseline):
- **`Regrowth` (`sp=9858` R9 & `sp=9856` R7):** `1.95s` median (`1.93s–1.97s` un-pushbacked; up to `2.79s` under pushback)
- **`Wild Growth` (`sp=1238215`):** `2.43s` median (`8.0s` cooldown; verified min spacing `8.08s` on `F44`)
- **`Healing Touch` (`sp=9889` R11):** `2.91s` median (with `Naturalist 5/5`)
- **`Read Leyline` (`sp=1259705`):** `0.49s` median (`2:00` cooldown; verified min spacing `127.0s`)
- **`Swiftmend` (`sp=18562`):** Instant (`1.5s` GCD, `15.0s` cooldown; verified min spacing `15.07s` on `F43`; **does NOT consume HoTs**)
- **`Serenity` (`sp=1291103`):** Off-GCD (`+72 Spirit` for `15.0s`, `5:00` live cooldown; verified min spacing `339.0s` `F30 -> F36`)

### 2.2 All 13 Bosses: GCD Cadence, Spell Split, Cancels, Dead Gaps & Cooldown Alignment

| Fight | On-GCD / Theo | Busy % | 1st Cast | Tail Idle | Canc | True Dead Gaps `>2.5s` (Worst Timestamps & Mechanic vs Avoidable Verdict) | Rej10 / Rej1 | Reg9 / Reg7 | WG | SM / Theo | Major CDs, Pots, Runes & Innervate (`MM:SS.ss`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **F1** | 63 / 77.7 | **90.0%** | **0:00.23** | 0.71s | 0 | **3.08s (1):** `1:23.12->1:26.20` (`3.08s`, `SM->Innervate`, Force of Nature spawn — minor). | 35 / 0 | 12 / 7 | 2 | 5 / 8 | Leyline `0:22.76`, Serenity `0:23.51`, Pot `0:24.63`, Rune `0:25.18`, **Inn->Self `1:26.20`**. NS: **0**. |
| **F7** | 35 / 49.2 | 83.4% | **0:03.67** | 1.77s | 1 | **3.67s (1):** `0:00.00->0:03.67` (**avoidable** opener wait; raid FF down 15.25s). EOF Reg9 cancel `1:11.97`. | 14 / 0 | 6 / 8 | 3 | **2 / 5** | Leyline `0:13.51`, Serenity `0:14.12`, **NS+HT `0:35.69`**. Pot/Rune/Inn: **0**. |
| **F9** | 68 / 99.5 | 76.5% | 0:01.69 | 1.92s | 2 | **20.10s (6):** `1:21.13->1:25.43` (`4.30s`), `0:26.15->0:30.27` (`4.11s`, right as Orianna died at `0:27.94`!), `2:16.50->2:19.75` (`3.24s`), `1:10.67->1:13.64` (`2.97s`), `0:04.09->0:06.90` (`2.82s`). Cancel: Reg7 `0:21.34`. | 32 / 0 | 15 / 1 | 5 | 6 / 10 | **NS+HT `0:45.68`**, Rebirth(Orianna) `0:49.91`, Pot `0:53.64`, Rune `0:53.98`, **Inn->Self `1:48.20`**. Serenity: **0**. |
| **F14** | 62 / 98.9 | 73.4% | 0:02.83 | 0.65s | **5** | **28.87s (8):** `2:08.73->2:14.01` (`5.28s`, **avoidable** before Innervate), `0:33.03->0:37.40` (`4.37s`), `0:02.83->0:06.92` (`4.09s`), `0:43.70->0:53.08` (3x `~3.1s` gaps around NS misfire & Storm Leap). 5 cancels (`WG 0:39.91`, `Reg7 1:07.47`, `HT 1:16.53`, `Reg9 1:21.39`, EOF). | 22 / 0 | 15 / 8 | 7 | **3 / 10** | **NS->Rejuv misfire `0:43.54`**, Leyline `1:41.05`, Serenity `1:41.59`, Pot `1:45.84`, Rune `1:46.28`, **Inn->Self `2:14.01` (clipped 5.7s!)**. |
| **F20** | 36 / 63.8 | **64.3%** | **0:04.17** | 0.73s | **6** | **19.27s (5):** `0:00.00->0:04.17` (**avoidable** opener), then **2x cancelled opener Reg9 (`0:04.17`, `0:05.46` -> 1st heal at `0:08.83`!)**; `0:15.38->0:19.57` (`4.19s` cancelled WG), `1:13.05->1:17.13` (`4.08s` after **2x cancelled WG `1:10.95`/`1:13.05`** during Collapsing Star right as Gondor died `1:13.67`!), `0:22.47->0:26.38` (`3.91s`), `0:27.92->0:30.84` (`2.92s` cancelled Reg9). | 16 / 0 | 14 / 1 | **1** | **2 / 7** | **NS+HT `0:43.79`**, Leyline `1:01.40`, Serenity `1:02.27`. Pot/Rune/Inn: **0**. |
| **F24** | 90 / 149.4 | **68.4%** | **0:06.64** | 1.86s | 3 | **68.68s (15):** `1:19.40->1:31.25` (**`11.85s` Wave 1->2 transition** — mechanic, BUT wasted 79% of Serenity!), `2:02.98->2:10.11` (`7.12s`, Debilitate), `0:00.00->0:06.64` (`6.64s` opener), `3:21.60->3:27.85` (`6.25s`, Cyclone window), `1:52.80->1:57.89` (`5.10s`, **avoidable**), `2:12.06->2:16.30` (`4.24s`, **avoidable**), `0:56.55->1:00.12` (`3.57s`, right as Claude/Mega died!). 3 Reg9 cancels. | 46 / 0 | 23 / 5 | 4 | **6 / 15** | Pot+Rune `0:36.31`/`0:36.78` & `2:40.34`/`2:40.77`, Leyline `1:18.18`, **Serenity `1:19.40` (wasted in RP!)**, **Inn->Self `3:27.85` (clipped 3.8s!)**. NS: **0**. |
| **F27** | 58 / 87.2 | 76.5% | 0:00.45 | 1.44s | **5** | **26.00s (7):** `0:11.96->0:17.51` (`5.56s`, cancelled Reg7 during Multi-Shot), `1:31.02->1:35.88` (`4.86s`, **hit Freezing Trap `1:31.46`/`1:34.84`** after Dash!), `1:01.52->1:05.53` (`4.01s`, Howling Wind), `1:43.14->1:46.26` (`3.12s`, cancelled Reg9). 5 cancels (incl. `HT 2:03.45`). | 22 / 0 | 20 / 3 | 3 | 6 / 9 | Leyline `0:34.51`, Serenity `0:35.24`, Pot `0:50.00`, Rune `0:50.33`, **Inn->Self `1:41.69`**. NS: **0**. |
| **F30** | 52 / 82.2 | 73.3% | 0:02.54 | 1.85s | 3 | **17.46s (5):** `1:47.40->1:53.25` (`5.85s`, Gruesome Wail -> Innervate), `0:26.78->0:30.49` (`3.71s`, **avoidable**), `0:33.40->0:36.18` (`2.78s`), `1:02.19->1:04.77` (`2.58s`). 3 Reg9 cancels (`0:36.18`, `1:25.22`, EOF). | 28 / 0 | 8 / 5 | 7 | **2 / 9** | Leyline `0:59.72`, Serenity `1:00.56`, Pot `1:01.82`, Rune `1:02.19`, **Inn->Self `1:53.25` (50% WASTED — 9.99s left!)**. NS: **0**. |
| **F36** | 38 / 59.8 | 69.6% | 0:00.69 | **10.03s** | 0 | **26.10s (4):** `1:19.68->1:29.71` (`10.03s`, **Piercing Wail [1287735] 8.0s CC at `1:20.0`** — mechanic), `0:02.66->0:08.88` (`6.22s`, **avoidable**), `0:08.88->0:14.83` (`5.94s`, **avoidable**), `0:57.27->1:01.17` (`3.91s`, **avoidable**). | 25 / 0 | 4 / 4 | 2 | **2 / 6** | Leyline `0:56.76`, Serenity `0:57.27`, Pot `1:01.17`, Rune `1:01.58`. NS/Inn: **0**. |
| **F41** | 60 / 89.2 | 77.6% | **0:03.24** | 0.29s | 0 | **18.03s (4):** `0:32.39->0:40.80` (`8.41s`, Soul Tether + **Soul Rip [1269555] 5.0s** — mechanic), `1:13.79->1:17.31` (`3.52s`, Soul Tether), `0:00.00->0:03.24` (`3.24s` opener), `0:12.91->0:15.78` (`2.87s`). | 27 / 0 | 19 / 1 | 5 | **4 / 9** | Barkskin `0:20.74`, Leyline `0:55.07`, Serenity `0:55.82`, Pot `0:56.75`, **Inn->Self `1:33.69`**. Rune/NS: **0**. |
| **F43** | 124 / 168.0 | 81.0% | **0:06.50** | **4.92s** | 0 | **53.13s (13):** `0:15.72->0:22.78` (`7.06s`, **avoidable** right after healing Felhunter `Zhaadrom`!), `0:00.00->0:06.50` (`6.50s` **avoidable** opener), `4:07.02->4:11.94` (`4.92s` tail), `3:46.47->3:50.88` (`4.41s`), `3:28.36->3:32.56` (`4.20s`), `2:53.01->2:57.04` (`4.03s`), plus `3:54.40->4:04.67` (3 consecutive `3.0–3.6s` gaps). | 54 / 0 | 30 / 0 | 5 | **9 / 17** | Leyline `1:14.17` & `3:22.17`, Serenity `1:15.55`, **Superior Mana Pot `[17530]` `1:16.14`** + Rune `1:16.90`, **Inn->Self `2:00.28`**, Major Pot `3:22.84` + Rune `3:23.65`. **NS: 0 (Dingyy died `3:26.87`!)**. |
| **F44** | 91 / 148.2 | 73.5% | 0:02.27 | 2.59s | **4** | **30.03s (8):** `3:27.74->3:33.32` (`5.58s`), `2:56.26->3:00.95` (`4.69s`), **`0:40.48->0:44.82` (`4.33s` cancelled Rebirth -> 7.37s zero-heal stall while Claude died!)**, `0:15.40->0:18.72` (`3.32s`), `2:02.97->2:06.25` (`3.28s`), **`2:19.19->2:22.39` (`3.20s` right as Mass Totems & Doubt died!)**, `0:37.45->0:40.48` (`3.03s`). Cancelled WG `0:55.49` (Unstable Dream). | 26 / 0 | 42 / 0 | **13** | **5 / 15** | Leyline `0:32.04` & `3:24.43`, Serenity `0:34.06`, **NS+WG `0:57.34`**, Pot `2:02.97`, Rebirth(Dingyy) `2:08.19`, **Inn->Arabella `3:20.97`** (received ext. Inn). **Dark Rune: 0**. |
| **F46** | 105 / 146.8 | 80.0% | 0:01.54 | 2.85s | **4** | **18.76s (6):** `1:50.95->1:55.80` (`4.84s`, Fixate kite), `0:56.91->0:59.78` (`2.87s`), `1:59.96->2:02.81` (`2.85s`), `3:37.28->3:40.13` (`2.85s` EOF HT cancel), `2:57.12->2:59.94` (`2.82s`), `2:50.54->2:53.08` (`2.54s`). 4 cancels (`WG 0:24.33`, `Reg9 1:38.97`, `Reg9 2:49.62`, `HT 3:37.28`). | 32 / **20** | 19 / 5 | 9 | **7 / 15** | Leyline `1:44.94`, Serenity `1:46.83`, Pot `2:35.31`, Rune `2:35.67`, **Inn->Self `3:04.75`**, **NS+Reg9 `3:08.58`**. |

### 2.3 All 25 Hyjal Trash Pulls Participation Audit (`F3..F40`)
Across `1,172.42s` (`19:32.42`) of Hyjal trash, Jet Lagg delivered **864,199 effective healing (`737.1 HPS`)** with **433 total casts (`430` on-GCD / `781.6` theoretical, `63.7%` busy)**. Trash participation was strong on medium pulls (`73–86%` busy on `F3, F6, F12, F13, F16, F17, F26, F39, F40`), moderate/late on long chain pulls (`51–58%` busy on `F22, F23, F28, F37, F38` with `4–16s` opener delays), and had **4 zero-cast pulls** (three micro-pulls under 12s plus `F35` while recovering/repositioning after `F33`).

| Pull | Mob Pack | Dur | Casts (On-GCD) | Busy % | 1st Cast | Gaps `>2.5s` | Top Spells & Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.41s | 26 (26) | **82.5%** | 0.35s | 5.31s | Rej:15, Reg:7, WG:3, SM:1 (1 EOF Reg9 cancel) |
| **F4** | Druid of the Claw | 115.94s | 44 (44) | 63.6% | 0.99s | 43.33s | Rej:27, Reg:11, SM:3, WG:3 (2 cancels; 2x R7->R9 collisions!) |
| **F5** | Druid of the Claw | 25.70s | 6 (6) | **38.5%** | **16.32s** | 16.32s | Rej:3, Reg:2, SM:1 (drinking/trailing — 16.3s late opener) |
| **F6** | Druid of the Claw | 71.42s | 32 (32) | 79.2% | 1.11s | 10.47s | Rej:14, Reg:13, WG:3, SM:2 (1 cancel; 1x R7->R9 + 1x R9->R7 clip) |
| **F10** | Huntress | 3.21s | **0 (0)** | 0.0% | 0.89s | 0.00s | 1 Reg9 BeginCast cut off by 3.2s pack death (micro-pull) |
| **F11** | Blackthorne Sentinel | 39.37s | 15 (15) | 72.3% | **9.50s** | 15.33s | Rej:6, Reg:5, HT:2, SM:1 (9.5s late entry) |
| **F12** | Druid of the Claw | 38.93s | 19 (19) | **81.3%** | 1.62s | 3.47s | Rej:12, Reg:5, SM:1, WG:1 (2 cancels) |
| **F13** | Druid of the Claw | 56.79s | 28 (28) | 77.1% | 5.20s | 14.90s | Rej:22, Reg:4, SM:2 (1 WG cancel) |
| **F15** | Starsong / Sendariel trash | 11.65s | **0 (0)** | 0.0% | — | 0.00s | Zero casts during 11.65s skirmish |
| **F16** | Starsong / Sendariel trash | 17.14s | 9 (9) | **84.0%** | 2.42s | 0.00s | Rej:7, Reg:2 |
| **F17** | Blackthorne Sentinel | 28.86s | 13 (13) | 78.5% | 3.04s | 3.04s | Rej:7, Reg:5, WG:1 (1 Leyline EOF cancel) |
| **F18** | Ancient Protector | 30.36s | 12 (12) | 66.7% | 5.99s | 11.27s | Rej:6, Reg:5, SM:1 (1 Reg9 cancel) |
| **F19** | Elder Frostsaber | 83.84s | 27 (27) | 66.7% | 6.17s | 31.00s | Reg:12, Rej:10, WG:2, Revive:1 (`Shakin Bacøn` died `0:12.08` — 10s Rez cast) |
| **F22** | Snow Giant | 159.36s | 48 (47) | **51.8%** | 2.80s | **73.54s** | Rej:27, Reg:13, WG:4, SM:1, Barkskin:1 (4 cancels incl. 3x straight Reg9 cancels `0:46–0:49`!) |
| **F23** | Stone Giant | 44.60s | 14 (14) | 52.2% | 0.10s | 22.31s | Rej:7, Reg:3, Travel Form:1, SM:1, Leyline:1 |
| **F25** | Blackthorne Ranger | 34.54s | 13 (12) | 68.1% | 5.80s | 12.69s | Reg:9, Rej:2, WG:1, **NS+Reg9 `0:15.49`** (Claude Pal) |
| **F26** | Snow Giant | 16.66s | 6 (6) | **83.9%** | 1.43s | 4.70s | Reg:4, Rej:1, WG:1 (1 EOF Reg9 cancel) |
| **F28** | Starsong / Sendariel trash | 111.89s | 37 (37) | **57.6%** | 4.05s | **55.83s** | Rej:16, Reg:13, SM:4, HT:1 |
| **F29** | Old Gloomlurker trash | 8.72s | **0 (0)** | 0.0% | — | 0.00s | Zero casts during 8.72s pull |
| **F33** | **Underdusk Frenzy** | **5.43s** | **3 (2)** | 55.2% | **4.01s** | 4.01s | **DIED (`0:05.43`)**: idle 4.01s -> NS+Reg9 (`0:04.13`) -> Pearl of Elune (`0:04.88`). **No Barkskin!** |
| **F35** | Underdusk Frenzy | 5.05s | **0 (0)** | 0.0% | — | 0.00s | Zero casts during 5.05s pull |
| **F37** | Ancient Protector | 95.65s | 33 (33) | **55.0%** | 4.00s | **50.55s** | Rej:23, Reg:7, SM:1, Thorns:1 (1x R7->R9 + 1x R9->R7 clip) |
| **F38** | Stone Giant | 26.19s | 8 (8) | 52.8% | 3.82s | 13.96s | Rej:4, Reg:2, SM:1, WG:1 |
| **F39** | Druid of the Claw | 52.78s | 23 (23) | 73.2% | 2.25s | 8.96s | Rej:14, Reg:5, WG:2, SM:2 (1 EOF Reg7 cancel) |
| **F40** | Druid of the Claw | 33.93s | 17 (17) | **85.8%** | 2.32s | 0.00s | Rej:9, Reg:6, WG:1, SM:1 |

---

## Section 3: Spec-Specific Deep Forensic Audits & `#1` Forever Benchmark Diff

### 3.1 Head-to-Head `#1` Classic+ Forever Benchmark Diff (Why Higher CPM Still Loses by 360–600 HPS)

Across all 13 bosses, Jet Lagg's spell mix is **inverted** relative to every `#1` Zone 3002 Restoration Druid:
- **Jet Lagg (All 13 Bosses):** `379x Rejuv R10 [9841]` (**44.12% OH**, `1,152` eff/cast) + `20x Rejuv R1 [774]` (`97` eff/cast) vs `227x Regrowth R9 [9858]` (**31.94% OH**, `2,851` eff/cast) + `48x Regrowth R7 [9856]` (**42.06% OH**, `1,578` eff/cast) + `66x Wild Growth [1238215]` (`3,358` eff/cast) + `59x Swiftmend [18562]` (**7.60% OH**, `2,040` eff/cast). Ratio = **1.67 Rejuv R10 : 1 Regrowth R9**.

Now compare Jet Lagg directly against the three `#1` Forever deep-dive parses on the **exact same bosses**:

| Metric | **F1 Bandalar**: Jet Lagg (`11/0/40`) | **#1 Bandalar**: `Littlecat Ofc` | **F43 Council**: Jet Lagg (`11/0/40`) | **#1 Council**: `Lightwater Xx` (`21/0/30`) | **F46 Wild King**: Jet Lagg (`11/0/40`) | **#1 Wild King**: `Voq Voq` (`11/0/40`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Duration / HPS** | 1:56.5 / **962.7** | 2:24.9 / **1,563.7** (`+601.0`) | 4:11.9 / **962.9** | 4:26.3 / **1,323.9** (`+361.0`) | 3:40.1 / **686.1** | 3:51.0 / **1,192.2** (`+506.1`) |
| **Total Casts (CPM)** | 66 (**34.0** CPM) | 80 (33.1 CPM) | 129 (30.7 CPM) | 148 (**33.3** CPM) | 109 (**29.7** CPM) | 110 (28.6 CPM) |
| **Overheal %** | **44.08%** | **17.79%** | 28.92% | 30.46% | **43.35%** | **31.49%** |
| **`Regrowth R9 [9858]`** | 12 (31.3%, 21.2% OH) | **35 (57.2%, 11.0% OH)** | 30 (41.7%, 25.0% OH) | **78 (67.9%, 24.8% OH)** | 19 (34.5%, 29.5% OH) | **52 (58.8%, 26.1% OH)** |
| **Downranked Regrowth** | 7x R7 `9856` (41.4% OH) | 6x R5 `9750` (18.5% OH) | 0 | 0 | 5x R7 `9856` (**3.6 ticks/cast!**) | 2x R5 `9750` |
| **`Rejuv R10 [9841]`** | **35 (29.6%, 54.0% OH)** | 22 (18.9%, 20.0% OH) | **54 (31.9%, 27.3% OH)** | 37 (14.8%, 35.7% OH) | 32 (22.7%, 46.6% OH) | 23 (11.1%, 29.5% OH) |
| **`Rejuv R1 [774]`** | 0 | 6 (0.4%) | 0 | 4 (0.3%) | **20 (1.29% — 1,942 heal!)** | **0** |
| **`Wild Growth [1238215]`** | 2 (5.3%) | 2 (4.0%) | 5 (5.3%) | 0 (untalented) | 9 (20.7%) | 8 R2 + 3 R1 (14.1%) |
| **`Swiftmend [18562]`** | 5 (9.4%) | 2 (2.3%) | 9 (7.6%) | **12 (6.3%, 2.7 CPM)** | 7 (6.9%) | 7 (4.7%) |
| **`Bloom [1328622]`** | 46 hits (12.7%, 66.0% OH) | 62 hits (9.7%, 40.0% OH) | 84 hits (13.5%, 46.5% OH) | **101 hits (10.0%, 56.2% OH)** | 67 hits (9.7%, 69.3% OH) | 68 hits (6.4%, 62.5% OH) |
| **Key Buffs / Procs** | Distilled+Phalanx (no Cleric/Mageblood/Kreeg) | Blue Dragon 25.6%, Serenity 10.4%, Innervate 27.6% | **NO GotW, NO AB, NO Cleric/Mageblood/Kreeg** | **`Nature's Grace` 49.7%**, 656 Spi, Kreeg's, Mongoose, GotW, AB | **NO GotW, NO Cleric/Mageblood/Kreeg** | **Cleric's + Mageblood + Kreeg's + Fort + GotW + AB + Idol of Synthesis** |

**The Math Is Undeniable:** Because Classic+ Forever `Improved Regrowth` pushes BOTH Regrowth's direct heal and every single 27-second HoT tick to **66–70% crit**, every `Regrowth R9 [9858]` cast yields **2,851 effective healing in 1.95s (`1,462 HPS/cast-second`)**, whereas `Rejuvenation R10 [9841]` yields only **1,152 effective healing in 1.50s (`768 HPS/cast-second`)**—nearly **half the throughput per second** at **+12.2% higher overheal**. Every `#1` Resto Druid runs a **1.6:1 to 2.3:1 Regrowth R9:Rejuv R10 ratio**; Jet Lagg inverted it to **0.60:1**.

### 3.2 Talent Tree Forensic Comparison (`11/0/40` vs `Voq Voq 11/0/40` vs `Lightwater Xx 21/0/30`)
Jet Lagg locked the exact same `11/0/40` spec across `F1`, `F24`, and `F46`:
- **Balance (11 pts):** `Genesis 5/5`, `Nature's Majesty 2/2`, `Nature's Reach 2/2`, `Nature's Splendor 1/1`, **`Moon and Stars 1/2 [16821]`**.
- **Restoration (40 pts):** `Nature's Focus 5/5`, `Naturalist 5/5`, `Subtlety 2/3 [17118]`, `Reflection 3/3`, `Nature's Swiftness 1/1`, `Gift of Nature 5/5`, `Improved Rejuvenation 3/3`, `Improved Regrowth 5/5`, `Living Spirit 3/3`, `Heart of the Wild 5/5`, `Swiftmend 1/1`, `Bloom 1/1`, `Wild Growth 1/1`.

**Two Direct Talent Leaks vs `#1` Benchmarks:**
1. **Direct 11/0/40 Fix (vs `#1` `Voq Voq` 11/0/40):** Jet Lagg wasted **1 point in `Moon and Stars [16821]`** (Moonfire crit/damage & Starfire pushback — **0 Moonfire casts and 0 Starfire casts in the entire raid!**) and **2 points in `Subtlety [17118]`** (threat reduction on a healer who took 0 boss threat deaths). `Voq Voq` moves those exact 3 points into **`Moonglow 1/3 [16845]`** (-3% mana on Regrowth/Rejuv/HT) and **`Tranquil Spirit 2/5`** (-4% mana on HT/Tranquility), directly funding 52+ Regrowth R9 casts per boss without going OOM.
2. **High-Throughput `21/0/30` Option (vs `#1` `Lightwater Xx` 21/0/30):** On heavy Regrowth-spam bosses (`Bandalar`, `Council of Thorns`, `Nythus`), `Lightwater Xx` drops `Wild Growth`, `Nature's Swiftness`, and `Naturalist` to pick up **`Moonglow 3/3` (-9% mana on Regrowth/Rejuv!)** + **`Nature's Grace 1/1 [16880]`**. Because Regrowth crits 65–70% of the time, `Lightwater Xx` achieved **49.70% uptime on `Nature's Grace [16886]`**, cutting Regrowth's cast time from `1.95s` to **`1.45s`** and allowing **78 Regrowth R9 casts** (`898.4 HPS` from Regrowth alone!). Even if Jet Lagg stays `11/0/40` for `Wild Growth` raid coverage + `Nature's Swiftness` tank saves, fixing `Moon and Stars 1/2` -> `Moonglow 1/3` is a free 100% upgrade.

### 3.3 Swiftmend (`18562`), Bloom (`1328622`), Regrowth R7 (`9856`) Collisions & `F46` Rejuv R1 (`774`) Forensics
1. **Swiftmend Non-Consumption Waste (`59 / 135` Boss Casts = `43.7%`):** On Classic+ Forever, `Swiftmend [18562]` **does NOT consume active Rejuvenation or Regrowth HoTs**—it is a free `2,040`-average instant heal at **`7.60%` overheal** every `15.0s` (highest heal-per-GCD instant in his kit!). Yet Jet Lagg routinely forgot it for entire minutes:
   - `F43 Council of Thorns`: **92.11s drought (`0:07.95 -> 1:40.06`)** — missed 5 straight Swiftmends.
   - `F30 Old Gloomlurker`: **89.12s drought** — only **2/9 casts** all fight.
   - `F44 Nythus`: **64.78s drought (`0:06.16 -> 1:10.94`)**, **44.87s drought (`1:27.04 -> 2:11.91`)**, and **58.87s drought (`2:11.91 -> 3:10.78`)** — leaving Swiftmend ready through 6 of 7 raid deaths!
   - `F14 Sylvestris`: **3/10**; `F20 Priestess`: **2/7 (`57.75s` gap)**; `F36 Gharalis`: **2/6 (`40.53s` gap)**; `F41 Kathris`: **4/9**.
   - Simply pressing Swiftmend at 75% efficiency (`~101` casts instead of `59`) adds **+85,000+ low-overheal instant healing** and directly prevents tank deaths.
2. **Regrowth R7 (`sp=9856`) HoT Collisions (19 Total — 12 Blocked HoTs + 7 Overwrites):** With `Nature's Splendor`, Regrowth HoT lasts `27.0s` (9 ticks). Casting R7 (`9856`) onto a target that already has active R9 (`9858`) **completely blocks R7's HoT** ("a more powerful spell is already active"). Python target tracking found **12 blocked R7 HoTs (8 on bosses)** and **7 R9-over-R7 overwrites (4 on bosses)**:
   - **`F27 Tracker Stillwind`:** R9 on `Dingyy Il` (`0:02.40`), then **back-to-back blocked R7s on Dingyy at `0:09.81` (+7.41s) and `0:11.74` (+9.34s)** — 3.9s of casting with zero HoT!
   - **`F36 Gharalis`:** R9 on `Dingyy Il` (`0:29.96`), then **back-to-back blocked R7s on Dingyy at `0:44.61` (+14.65s) and `0:46.67` (+16.72s)**.
   - **`F46 The Wild King`:** Blocked R7 on `Dingyy Il` (`0:21.49`, +10.80s after R9) AND **back-to-back blocked R7s on `Archdruid Bam` at `2:55.03` (+8.70s) and `2:57.12` (+10.79s)** — cratering `F46` R7 to **18 total HoT ticks across 5 casts (`3.6` ticks/cast out of 9!)**.
   - **`F30 Old Gloomlurker`:** Blocked R7 on `Dingyy Il` (`0:19.95`, +15.46s after R9).
   - **`F7 Ancient of Decay`:** R9 overwrote active R7 on `Dingyy Il` at `0:23.42` (+6.17s), deleting 21s of HoT and its `Bloom` proc!
   - Result: R7 averaged only `6.58` HoT ticks/cast overall (`42.06%` boss OH) vs R9's `7.79` ticks/cast (`31.94%` boss OH). Note that Jet Lagg only clipped `R9->R9` **twice in the entire raid**—his R9 tracking is actually sharp; it is strictly the R7 tank downrank causing collisions.
3. **`F46 The Wild King` — The 20-Cast `Rejuvenation R1 [774]` Trap:** Between `0:12.22` and `1:35.35` on `F46` (and *no other boss*), Jet Lagg cast **`Rejuvenation R1 [774]` 20 times** across melee/DPS (`Bam, Gondor, Shakin, Claude, Pikz, Mega, Syntak, Lockbron, Dis, Oz, Barn, Miz, Mass, Sammish`) to fish for `Clearcasting [16870]` (hitting `16.00%` uptime / 8 procs—his highest of any boss) and full-Spirit `Bloom [1328622]` procs. **The math proves he massively over-fished:** those 20 casts consumed **30.0 full seconds of GCDs (`13.6%` of the entire boss!)** for just **`1,942` direct healing (`97.1`/cast)** while `F46` `Bloom` suffered **`69.28%` overheal** (`218` eff/proc -> **`~315` total effective heal per GCD**). Spending those 20 GCDs on `Regrowth R9` (`2,851` eff/cast) or `Wild Growth` (`3,358` eff/cast) is how same-spec `#1` `Voq Voq` (**0 Rejuv R1 casts**) crushed Jet Lagg by **`+506.1 HPS`** on the exact same boss.

### 3.4 Utility Forensics: Innervate (`29166`), Nature's Swiftness (`17116`), Tranquility (`0`), & Faerie Fire (`9907`)
- **Innervate (`29166`) — 9/10 Self, 0 to Arcane Mage, 3 Clipped:**
  - Targets: **9 of 10 went to `Jet Lagg`**, 1 went to Holy Priest `Arabella Ivanovic` (`F44 3:20.97`, after Jet Lagg received an external Innervate on `F44` for 20.0s), and **ZERO went to Arcane Mage `Doubt Cleanfuse`**.
  - **3 Clipped by Boss Death:** `F14` at `2:14.01` (`14.33s` left -> 5.67s wasted), `F24` at `3:27.85` (`16.20s` left -> 3.80s wasted), and **`F30` at `1:53.25` (`9.99s` left -> 50% wasted!)**.
  - **3 Bosses Unused (`F7`, `F20`, `F36`):** On fast `<1:40` fights where Jet Lagg didn't even need mana pots (`F7`, `F20`), gifting `Innervate` to Arcane Mage `Doubt Cleanfuse` at pull/burn is free raid DPS!
- **Nature's Swiftness (`17116`) — Unused on 7/13 Bosses & Misfired:**
  - Only **6 boss casts** (`F7, F9, F14, F20, F44, F46`) and **0 casts on `F1, F24, F27, F30, F36, F41, F43`**—most painfully sitting completely unused across all `4:12` of `F43 Council` while Main Tank `Dingyy Il` died!
  - **`F14 0:43.54` Misfire:** Cast `NS` -> `0.16s` later cast **`Rejuvenation [9841]`** (already instant!), leaving NS idling on his bar for `3.43s` (`2.31%` buff uptime) until `Wild Growth [1238215]` at `0:46.97`.
  - **Suboptimal Follow-ups (`F25`, `F33`, `F46`):** Used `NS + Regrowth R9` (`~1.4k` avg direct / `1.9k` on F33) instead of `NS + Healing Touch R11 [9889]` (`2,643` avg direct, `0.00%` OH across his 4 boss casts).
- **Tranquility (`740`/`8918`/`9862`/`9863`):** **0 casts across the entire 13-boss + 25-trash raid**—never once deployed during `F44 Nythus` Crushing Brambles double-deaths or `F24 Ala'ro` Lunar Rage bursts.
- **Faerie Fire (`9907`):** **0 casts all raid.** Credit to Balance Druid `Miz Xx` and Feral Druid `Archdruid Bam`, raid `Faerie Fire` averaged **92.5%** across all 13 bosses (`100%` on `F24`, `98.5%` on `F44`, `98.0%` on `F36`). However, raid FF had real armor gaps on **`F7 Ancient of Decay` (`79.32%` — 15.25s down!)**, **`F27 Tracker Stillwind` (`87.24%` — 16.70s down!)**, **`F9 Time-Lost Battalion` (`88.85%`)**, and **`F43 Council of Thorns` (`88.99%` — 27.7s down!)**. On `F7` (`3.67s` idle opener) and `F43` (`6.50s` idle opener), dropping 1 pull-second `Faerie Fire` costs zero healing and frees a Balance/Feral DPS GCD.

### 3.5 Gear, Enchant, Weapon Oil & Exact-`sp=` Consumable Audit (`F1 -> F24 -> F46`)
**Gear Swaps (`F1 -> F24 -> F46`):** **0 swaps** (identical 18-piece set all raid).

| Slot | Equipped Item (`ilvl`) | Current Enchant / Temp | Audit Verdict vs `#1` Benchmarks (`Lightwater Xx` / `Voq Voq`) |
| :--- | :--- | :--- | :--- |
| **Head** | `Grovekeeper Cover` (`70`) | **NONE (MISSING!)** | **UNENCHANTED BiS-ilvl piece.** `#1` `Lightwater Xx` runs `Spirit +8 [1510]`; `#1` `Voq Voq` runs SP/Armor enchant. |
| **Back** | `Soulwoven Drape` (`61`) | **NONE (MISSING!)** | **UNENCHANTED.** Both `Lightwater Xx` and `Voq Voq` run `+5 All Resistances [1888]` (direct mitigation on Council/Nythus/Wild King). |
| **Shoulder** | `Wildheart Spaulders` (`60`) | None | Missing ZG/Forever resist or healing shoulder enchant (`Voq Voq` has `+5 Nature Resistance [2486]`, huge on Council/Nythus/Wild King). |
| **Chest** | `Robes of the Exalted` (`63`) | `Intellect +10 [1893]` | Suboptimal vs `All Stats +4 [1891]` (`Lightwater Xx`) or `Spell Power +6 and Armor +40 [8492]` (`Voq Voq`). |
| **Legs** | `Moonwoven Leggings` (`65`) | `SP +5 and Armor +32 [8489]` | Lower tier vs `SP +6 and Armor +40 [8492]` (`Voq Voq`) or `Spirit +8 [1510]` (`Lightwater Xx`). |
| **Hands / Wrist / Feet / Neck / OH** | Wildheart / Bleak Howler / Sisterhood / Cainwyn / Penelope's | Haste +1% / +24 Heal / +5 Spi / +11 Heal +4 Dmg / +6 Int +5 Spi | Solid (`Lightwater Xx` uses `+12 Spirit [7660]` on `Penelope's Rose` for bigger `Bloom`/regen; `Voq Voq` uses `Speed Increase [8737]` on boots). |
| **Weapon** | `Fang of the Forlorn` (`70`) | **`Insight` + `Lesser Mana Oil` (`8216`)** | **VERIFIED GOOD:** `Insight [1299796]` procced cleanly (`18.0–27.1%` uptime on all 13 bosses) + `Lesser Mana Oil` active. |
| **Relic / Trinkets** | `Mystic Mushroom` (`25`) / `Serenity Field` (`65`) + `DMC: Blue Dragon` (`65`) | — | `Mystic Mushroom` (`+5% Spirit`, also used by `Lightwater Xx`) is viable for Spirit/`Bloom`, whereas **`Idol of Synthesis [272429]`** (`ilvl 65`, `-1s` Swiftmend CD per HoT, used by `Voq Voq`) is strictly superior once Swiftmend usage is fixed! |

**Exact-`sp=` Consumable & Post-`F33` Buff Catastrophe (Verified Per Boss):**
- **Present 100% on all 13 bosses:** `Distilled Wisdom [17627]` (Flask), `Well Fed [1249926]` (Stat Food), `Well Fed XP Boost [1243969]`, and `Elixir of the Phalanx [1250920]` (`+400 HP / +500 Armor`).
- **COMPLETELY MISSING (`0.00%`) ON ALL 13 BOSSES:**
  1. **`Greater Cleric's Elixir [1250926]` (`+40 Healing Power`, stacks with Flask + Phalanx):** **0.00% on all 13 bosses!** Only active for **`5,406 ms` (`5.41s`) in the entire raid**—drunk right before `F33 Underdusk Frenzy`, lost on death at `0:05.43`, and **never re-drunk**!
  2. **`Greater Mageblood Elixir [1250948]` (`+20 MP5`, stacks with Flask + Phalanx + Cleric's):** **0.00% on all 13 bosses!** Identical **`5,406 ms`** uptime in `F33`, wiped on death, **never re-drunk**!
  3. **`Kreeg's Stout Beatdown [22790]` (`+25 Spirit`, stacks with everything):** **0.00% all raid!** Both `#1` `Lightwater Xx` and `#1` `Voq Voq` ran `100%` uptime (feeding `Living Spirit`, `Reflection`, and `Bloom`!).
- **THE POST-`F33` RAID-BUFF BLACKOUT (5 STRAIGHT END-WING BOSSES!):**
  - After dying on `F33 Underdusk Frenzy`, Jet Lagg re-drank `Elixir of the Phalanx` before `F36`, **yet played ALL FIVE FINAL BOSSES (`F36 Gharalis`, `F41 Kathris`, `F43 Council of Thorns`, `F44 Nythus`, `F46 The Wild King` — 15:18 of the hardest combat in Hyjal!) with ZERO `Gift of the Wild [21850]` / `Mark of the Wild [9885]`** (missing all-stats, Spirit for `Bloom`/`Reflection`, armor, and all-resistances on himself as a Druid!).
  - He ALSO played **4 of the final 5 bosses (`F36, F41, F43, F44`) with ZERO `Arcane Brilliance [23028]`** (`-31 Intellect` = `-465` mana & spell crit), only finally getting rebuffed before `F46`!
- **In-Combat Mana Consume Leaks:** Used **`Superior Mana Potion [17530]`** instead of Major Mana Potion `[17531]` on `F43 Council` (`1:16.14`), used **0 Dark Runes** on `F44 Nythus` (a 3:42 fight with 7 deaths!), and burned `Serenity Field [1291103]` on `F24 Ala'ro` at `1:19.40` straight into an `11.85s` wave transition (`1:19.40 -> 1:31.25`) with zero casts.

### 3.6 Death Forensics (Own Death `F33`, `F34` Clarification, `F43` Dingyy, `F44` Nythus 7 Deaths & `F20` Gondor)
1. **Jet Lagg's Own Death — `F33 Underdusk Frenzy` (`0:05.43`, 100% Preventable & Costliest Death of the Raid):**
   - Took 10 melee hits from `Underdusk Frenzy` from `0:00.00` (`636`, `664`) through `0:05.41` (`1,065` + `469` overkill) out of `6,028` max HP.
   - **Zero spells cast for the first `4.01 seconds`** while dropping from `6,028 -> 1,395 HP` across 6 melee swings!
   - At `0:04.01`, cast `NS + Regrowth R9` (`+1,890` -> `3,289 HP`) instead of **`Barkskin [22812]`** (off-GCD `-20%` damage, completely unused since `F22`!) + **`Dire Bear Form`** (huge armor/HP) or **`NS + Healing Touch R11`** (`+2.6k+`), then clicked **`Pearl of Elune [1262321]`** (swim speed!) at `0:04.88` and died `0.55s` later.
   - *Clarification on `F34` (`+10.83s` after `F33`):* A second raid Underdusk Frenzy death occurred `10.83s` later in `F34` (`ts=3796680`), logged on an unmapped actor (`playerId: 0`, `3,948` max HP—not matching Jet Lagg's `6,028` max HP or scoreboard `deaths_count: 1`). Regardless, Jet Lagg's `F33` death single-handedly triggered the `F36–F46` `GotW`/`AB`/`Cleric's`/`Mageblood` wipe!
2. **`F43 Council of Thorns` — Main Tank `Dingyy Il` Death (`3:26.87`, Preventable!):**
   - At `3:22.92`, `Dingyy Il` dropped to **`5,529 / 10,689 HP` (51.7%)** and sat below `6,500 HP` for **`3.47` full seconds** before `Baelin Ashleaf`'s `4,514` Maul (`3:26.39`) + `1,714` Melee (`+2,013` overkill at `3:26.85`).
   - Jet Lagg's casts during those critical 6.6 seconds: `3:20.23` Rejuv (Shakin) -> `3:21.68–3:22.17` `Read Leyline` -> `3:22.84` Major Mana Pot -> `3:23.65` Dark Rune -> **3.75s with ZERO healing casts (`3:22.17 -> 3:25.92`)** -> began a **`2.44s` `Wild Growth`** at `3:25.92` that finished at `3:28.36` (`1.49s` *after* Dingyy died!).
   - **`Nature's Swiftness [17116]` was OFF COOLDOWN the entire `4:12` fight (0 casts)!** Casting `Regrowth R9` at `3:22.3s` instead of stalling 3.75s, OR pressing `NS + HT R11` (`+2,640–3,960 HP`) at `3:23.0–3:25.9s`, pushes Dingyy over `~9,000 HP` and he lives!
3. **`F44 Nythus the Dreambound` — Forensic Timeline of All 7 Raid Deaths:**
   - **Death #1 (`Dingyy Il` @ `0:36.20`):** Jet Lagg finished `Wild Growth` at `0:31.17`, cast `Read Leyline` (`0:31.55–0:32.04`) + `Serenity` (`0:34.06`), leaving a **`3.46s` healing pause (`0:32.04 -> 0:35.50`)**, then began `Regrowth` on `Gondor` instead of Dingyy (`7,387 HP` at `0:34.66` before `6,431` Breath + `1,076` Brambles). **Both `Swiftmend` (ready since `0:21.16`!) and `NS` were UP.**
   - **Death #2 (`Claude Pal` @ `0:40.68`):** Jet Lagg waited `3.03s` after `Regrowth` (`0:37.45 -> 0:40.48`), started `Rebirth` on Dingyy at `0:40.48`, **cancelled Rebirth**, and stalled until `0:44.82` (**`7.37s` without a completed heal**) while Claude died to `Crushing Brambles` (`326` overkill!).
   - **Death #3 (`Mega Pìnt` @ `0:57.37`):** Unhealable 1-shot melee (`6,670` > `6,448` max HP) after tank loss (Jet Lagg popped `NS + WG` at `0:57.34/0:57.53`).
   - **Death #4 (`Dingyy Il` @ `2:02.01` — DIED BY LITERALLY 8 HP!!):** Unbuffed post-rez Dingyy (`6,672 / 8,679 HP`) ate `Breath of Decay (6,431)` at `2:01.90` + `Rootbound Agony (241 + 8 overkill)` at `2:02.00`. **Jet Lagg ALREADY had active `Regrowth` (`1:56.71`) and `Rejuvenation` (`1:57.43`) on Dingyy, yet cast `Rejuv` on Eg Bert (`1:58.92`) and `Rejuv` on HIMSELF (`2:00.54`) while `Swiftmend [18562]` had been sitting OFF COOLDOWN since `1:42.04` (20 full seconds!!).** One Swiftmend (`+2,040 HP`) at `1:58.9–2:00.5` tops Dingyy to `8,679/8,679`—surviving by **~2,000 HP** instead of dying by **8 HP**!
   - **Deaths #5 & #6 (`Mass Totems` @ `2:21.29`, 83 overkill & `Doubt Cleanfuse` @ `2:22.77`, 844 overkill):** Both ate 6–7 ticks of `Crushing Brambles (1,203/1.5s)`. Jet Lagg landed a clutch `2,027` Regrowth on Doubt at `2:19.19`—then went **dead silent for `3.20s` (`2:19.19 -> 2:22.39`)** right as BOTH players died (`Mass Totems` by 83 HP!). Zero `Tranquility` used.
   - **Death #7 (`Orianna Heals` @ `3:31.27`):** `Spirit of Redemption` expiration `15.15s` after lethal damage (`~3:16.1`).
4. **`F20 Priestess of the Eclipse` — `Gondor Gondor` Death (`1:13.67`):** Jet Lagg cancelled **back-to-back `Wild Growth` casts at `1:10.95` and `1:13.05`** (a `4.08s` dead window during `Collapsing Star`), producing zero healing during the 6 seconds leading into Gondor's death.

---

## Section 4: Legitimate Data-Backed Strengths

1. **Primary Raid Healing Carry (`93.8` Avg Parse, Three `99s`, `#1` Raid Healer on `11/13` Bosses):** Delivered **1,672,404 boss healing (`844.8 HPS`, `35.5%` of total raid healing)** and **2,536,603 overall**, peaking at **50.7% of total raid healing** on `F41 Kathris` (`99` parse, 0 cancels), **47.4%** on `F1 Bandalar` (`97` parse, `90.0%` GCD busy, `0:00.23` opener), and **99 parses** on `F7 Ancient of Decay` and `F14 Sylvestris`.
2. **Elite Dispel Ownership (`#2` in Raid — 35 Verified Dispels at `89.7%` Efficiency):** Converted 39 casts (`24x Abolish Poison`, `15x Remove Curse`) into **35 clean dispels** (5x more than Balance Druid `Miz Xx`'s 7)—single-handedly anchoring poison clears on `F43 Council` (`12x Mass Insect Swarm`) and `F46 The Wild King` (`10x Malignancy`) plus crucial curse clears on `F9` (`5x Curse of the Mountain`), `F14` (`3x Ruination`), `F24` (`2x Enfeeble`), and `F41` (`2x Tortured Mind`).
3. **Zero Boss Deaths & Consistently High WCL Active Time (`97.5%+` on `10/13` Bosses):** Stayed alive through all 13 Hyjal boss encounters (including a 7-death `F44 Nythus` kill) and maintained `97.37%–99.66%` WCL healing active time on 10 of 13 bosses (`99.66%` `F7`, `99.33%` `F43`, `98.96%` `F41`).
4. **Sharp `Regrowth R9` Non-Clipping & Consistent Baseline Consumables/Enchants:** Only clipped `Regrowth R9 -> R9` **twice in the entire 38-fight raid**, maintained **100% uptime** on `Distilled Wisdom [17627]`, stat `Well Fed [1249926]`, `Elixir of the Phalanx [1250920]`, and `Insight` + `Lesser Mana Oil [8216]` (`18.0–27.1%` `Insight` proc uptime on all 13 bosses), and activated `Serenity Field [1291103]` on `12/13` bosses paired cleanly with `Read Leyline [1259705]`.
5. **High-Efficiency `Swiftmend` & `Healing Touch` Targeting When Pressed:** Although under-cast, his 59 boss `Swiftmends` hit **`7.60%` overheal** (`2,040` eff/cast) and his 4 boss `Healing Touches` hit **`0.00%` overheal** (`2,643` eff/cast), proving his triage judgment is strong when he actually pulls the trigger.

---

## Section 5: Brutally Honest Priority Action Plan (11 Ranked, Timestamp-Backed Fixes)

1. **Invert Your Core Spell Mix from `Rejuv R10` Spam to `Regrowth R9 [9858]` Dominance (`+250–400 HPS` ROI):**
   - **Evidence:** Across 13 bosses you cast `379x Rejuv R10` (`44.12%` OH, `1,152` eff/cast) vs `227x Regrowth R9` (`31.94%` OH, `2,851` eff/cast). Every `#1` Forever Resto Druid runs **1.6:1–2.3:1 Regrowth R9 : Rejuv R10** (`Littlecat` 35:22 on Bandalar; `Lightwater` 78:37 on Council; `Voq Voq` 52:23 on Wild King). On `F1` (`54.0%` Rejuv OH), `F9` (`60.8%` Rejuv OH), and `F24` (`59.6%` Rejuv OH), you burned half your mana rolling Rejuv on full-HP raid frames.
   - **Fix:** Make `Regrowth R9 [9858]` your default throughput spell (`50–65%` of total healing) on every active damage target and reserve `Rejuvenation R10 [9841]` for movement GCDs, instant Swiftmend setup, and sustained AoE rot ticks.

2. **Press `Swiftmend [18562]` On Its `15s` Cooldown — It Does NOT Consume HoTs (`+85–120 HPS` + Tank Lives Saved):**
   - **Evidence:** Only **59/135 (`43.7%`)** boss Swiftmends despite `2,040` eff/cast at `7.60%` OH. Worst droughts: **`92.11s`** on `F43` (`0:07.95 -> 1:40.06`), **`89.12s`** on `F30`, **`64.78s`** + **`44.87s`** on `F44`—leaving Swiftmend sitting ready for **20 full seconds (`1:42.04 -> 2:02.01`)** while `Dingyy Il` died by **8 HP (`2:02.01`)** with your Rejuv + Regrowth already on him!
   - **Fix:** Treat `Swiftmend [18562]` like a `15s` rotational button (target `2.8–3.5` CPM, matching/beating `Lightwater Xx`'s `2.7` CPM on Council). Never cast a self-Rejuv (`F44 2:00.54`) when a tank at `<75%` HP has an active HoT and Swiftmend is lit up.

3. **Stack Full Forever Consumables & Establish a Mandatory Post-Death Rebuff Checklist (`+80–120 HPS` & Survival):**
   - **Evidence:** **0.00% uptime on all 13 bosses** for `Greater Cleric's Elixir [1250926]` (`+40 Heal`), `Greater Mageblood Elixir [1250948]` (`+20 MP5`), and `Kreeg's Stout Beatdown [22790]` (`+25 Spirit`)—all of which stack with `Distilled Wisdom [17627]` + `Elixir of the Phalanx [1250920]` (`Voq Voq` ran all five!). Worse, after dying on `F33` (`5.41s` elixir lifespan!), you fought **all five final bosses (`F36, F41, F43, F44, F46`) without your own `Gift of the Wild [21850]`** and **four (`F36–F44`) without `Arcane Brilliance [23028]`**.
   - **Fix:** Drink `Distilled Wisdom` + `Greater Cleric's` + `Greater Mageblood` + `Elixir of the Phalanx` + `Kreeg's` + `Well Fed [1249926]` before pull #1—and after *any* death, immediately rebuff `GotW`, ping a Mage for `AB`, and re-drink all three elixirs + `Kreeg's` before the next pull.

4. **Stop Holding `Nature's Swiftness [17116]` & Deploy `Tranquility` on Raid-Wipe Windows (Prevents `F43`/`F44` Deaths):**
   - **Evidence:** **0 `Tranquility` casts all raid**; `NS` went unused on **7/13 bosses** including all `4:12` of `F43` (while `Dingyy Il` sat at `5,529 HP` for `3.47s` before dying at `3:26.87` during your `3.75s` heal pause + `2.44s` `Wild Growth`). Also misfired `NS` into instant `Rejuv` on `F14` (`0:43.54`, idling `3.43s`) and paired `NS` with `Regrowth` instead of `HT R11 [9889]` on `F25`, `F33`, `F46`.
   - **Fix:** Macro `NS + Healing Touch R11 [9889]` (`2,643` avg instant at `0%` OH) for sub-55% tank spikes (`F43 3:23`, `F44 0:35`), never waste `NS` on instant spells, and assign `Barkskin + Tranquility` to `F44` `Crushing Brambles` double-root waves (`2:13–2:23`).

5. **Eliminate `Regrowth R7 [9856]` Tank Collisions (`19` Clips / Blocked HoTs):**
   - **Evidence:** `12` R7 casts landed onto targets with active 27s R9 HoTs (blocking R7's entire HoT: `F27 0:09.81/0:11.74`, `F36 0:44.61/0:46.67`, `F46 0:21.49`, `2:55.03/2:57.12`) plus `7` R9-over-R7 clips (`F7 0:23.42`), tanking R7 to `6.58` ticks/cast (`3.6` on `F46`) at `42.1%` boss OH.
   - **Fix:** Never cast `Regrowth R7 [9856]` on tanks (`Dingyy Il` / `Eg Bert` / `Bam`) who carry active R9. Keep R9 (`9858`) on tanks; if you need a cheaper DPS pad rank, use `Regrowth R5 [9750]` strictly on non-tank frames without active Regrowth (matching `Littlecat`/`Voq Voq`).

6. **Stop Over-Fishing `Rejuvenation R1 [774]` on `F46 The Wild King` (`+200–300 HPS` on `F46`):**
   - **Evidence:** Spent **20 full GCDs (`30.0s` = `13.6%` of the fight)** from `0:12.22` to `1:35.35` casting `Rejuv R1 [774]` for **`1,942` healing (`97`/cast)** while `Bloom` overhealed `69.3%`. Same-spec `#1` `Voq Voq` cast **0 `Rejuv R1`** and beat you by **`+506.1 HPS`** at lower CPM.
   - **Fix:** Cap `Rejuv R1 [774]` proc-fishing to `3–6` casts max *only* during zero-damage lulls (like `Littlecat`'s 6 or `Lightwater`'s 4); during active `Dreamfall`/`Malignancy` damage, cast `Regrowth R9` and `Wild Growth`.

7. **Cut Cancelled Casts (`33` Boss Cancels) & Avoidable Movement/Opener Dead Gaps (`333.2s` Boss Gaps):**
   - **Evidence:** `F20 Priestess` collapsed to `64.3%` GCD busy (`23.8` CPM) from **6 cancels in `95.7s`** (back-to-back opener Reg9 cancels `0:04.17`/`0:05.46` + back-to-back WG cancels `1:10.95`/`1:13.05` as Gondor died). `F43` had a `6.50s` opener delay + `7.06s` stall (`0:15.72 -> 0:22.78`) right after healing a Warlock Felhunter (`Zhaadrom`) + `3.75s` stall as Dingyy died. `F44` had a cancelled `Rebirth` (`0:40.48` -> `7.37s` zero-heal stall while Claude died) and a `3.20s` gap (`2:19.19 -> 2:22.39`) during Brambles double-deaths. `F36` had `6.22s` + `5.94s` idle gaps right after pull (`0:02.66 -> 0:14.83`).
   - **Fix:** Pre-position *before* casting `2.43s` `Wild Growth` on movement bosses (`F20`, `F27`—also stop running into `Freezing Traps`, 3 hits on `F27`!), weave instant `Rejuv`/`Swiftmend` while moving, and never cancel a `2.0s` `Rebirth` or stall `3–4s` after off-GCD mana consumes (`Read Leyline`/Pot/Rune).

8. **Fix `Innervate [29166]` Timing & Feed Arcane Mage `Doubt Cleanfuse` on Short Bosses:**
   - **Evidence:** 9/10 went to self, **0 to `Doubt Cleanfuse`**, 3 were clipped by boss death (`F14 2:14.01`, `F24 3:27.85`, **`F30 1:53.25` = 50% wasted!**), and 0 were cast on `F7`, `F20`, `F36`.
   - **Fix:** Pop self-Innervate at ~60–70% mana (`1:00–1:30` into 2–3 min fights, never with `<25s` left!), and on sub-100s bosses (`F7`, `F20`, `F36`) where your mana never runs dry, gift `Innervate` to `Doubt Cleanfuse` for free raid speed.

9. **Stop Burning `Serenity Field [1291103]` Into RP/Wave Downtime & Fix Mana Consumes:**
   - **Evidence:** On `F24 Ala'ro`, popped `Read Leyline` (`1:18.18`) + `Serenity` (`1:19.40`) right as Wave 1 died, wasting **`11.85s` of the `15.0s` buff (`79%`)** casting zero heals until `1:31.25`. On `F43` (`1:16.14`), drank a **`Superior Mana Potion [17530]`** instead of Major Mana `[17531]`. On `F44` (3:42, 7 deaths), used **0 Dark Runes**.
   - **Fix:** Align `Read Leyline` + `Serenity` with active healing spikes (not end-of-wave transitions), purge Superior Mana Pots from your keybind, and pop `Major Mana Pot + Dark Rune` early (~65–70% mana) on 3.5+ min bosses (`F24, F43, F44, F46`) so you get 2 full cycles.

10. **Respec Dead `Moon and Stars [16821]` Point (`11/0/40` -> `Voq Voq` Template, or Test `21/0/30` `Nature's Grace`):**
    - **Evidence:** `Moon and Stars 1/2` (Moonfire/Starfire DPS) produced **0 value across 38 fights** (`0` Moonfire/Starfire casts), and `Subtlety 2/3` is dead threat utility.
    - **Fix:** Immediately move those 3 points into `Voq Voq`'s `Moonglow 1/3` + `Tranquil Spirit 2/5` for cheaper Regrowth/Rejuv/HT—or run `Lightwater Xx`'s `21/0/30` (`Moonglow 3/3` + `Nature's Grace 1/1`, `49.7%` uptime = `1.45s` Regrowth!) on pure throughput fights (`Bandalar`, `Council`, `Nythus`).

11. **Enchant Missing BiS Slots, Upgrade Relic/Enchants, Press `Barkskin` on Aggro, & Drop `Faerie Fire` on Idle Openers:**
    - **Evidence:** **2 unenchanted slots** (`Head: Grovekeeper Cover ilvl 70`, `Back: Soulwoven Drape ilvl 61`), unenchanted `Shoulder`, weak Chest (`+10 Int`) and Legs (`+5 SP/+32 Armor`) enchants, `0` `Barkskin` presses on `F33` (`0:00->0:05.43`), and `0` `Faerie Fire` casts despite `3.67s` (`F7`, raid FF `79.3%`) and `6.50s` (`F43`, raid FF `89.0%`) idle openers.
    - **Fix:** Enchant Head (`+8 Spirit` or `+6 SP/+40 Armor`), Back (`+5 All Resistances`), Shoulder (`+5 Nature Resistance`/healing), upgrade Chest/Legs to `+6 SP/+40 Armor` or `+4 All Stats`/`+8 Spirit`, acquire **`Idol of Synthesis [272429]`** for Swiftmend-heavy fights, bind **`Barkskin [22812]` + Bear Form** for trash aggro (`F33`), and tap **`Faerie Fire [9907]`** on pull #1 whenever you have a spare opener GCD (`F7`, `F43`).