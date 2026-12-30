# Sammish Goodtouch — Shadow Priest Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` (2026-12-30) | **Zone:** Hyjal Summit (Zone 3002 — 13/13 Clear, 93:34 total window) | **Spec:** Shadow Priest (`14/3/34`) | **iLvl:** `61` (F1/F24) → `60` (F46)  
**Raid-Wide Verdict:** **23.9 Avg DPS Parse** (lowest in raid across 12 DPS bosses; blank `-` DPS parse on F43 Council due to full-fight flex-healing) | **406.2 Overall Boss DPS** (`804,130` dmg / `1,979.54s`) | **465.5 DPS on 12 DPS Bosses** (`804,130` dmg / `1,727.60s`) — trailing exact same-spec mirror **Shadowform Oz** by **-237.8 DPS overall** (`406.2` vs `644.1`) and **-182.2 DPS (-28.1%) across the 12 shared DPS bosses** (`465.5` vs `647.7`), and trailing `#1` Zone 3002 Shadow Priests (**Jroo Xd** `1,217.4` Bandalar / `1,218.6` Council; **Jake Pr** `961.7` Wild King) by **-538 to -631 DPS** on DPS fights.

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

> **Methodology Note on Dead Gaps:** Because `Mind Flay [sp=18807]` is a `3.00s` channel that emits only a single start event (`C`), naive `>2.5s` cast-gap totals (`1,085.9s` bosses / `652.5s` trash) capture both genuine dead time AND normal `2.50s–3.00s` Mind Flay channels. Both **Raw `>2.5s` Gaps** and **Channel-Adjusted Pure Idle** (exact idle seconds remaining after subtracting `1.50s` GCDs, cast durations, and `3.00s` Mind Flay channels) are reported below so zero legitimate channel time is misclassified.

| Fight | Encounter | Dur | Sam DPS | Oz (Mirror) DPS (Δ) | WCL Parse | `#1` Zone 3002 DPS | Active % | GCDs (Act / Theo) | Raw >2.5s Gaps | Pure Idle | Deaths | Forensic Headline |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar, Summit Guardian | 116.5s | **586.0** | 822.4 (`-236.4`) | **22** | **1,217.4** *(Jroo Xd)* | 95.50% | 48 / 77.7 | 62.6s (19) | **17.7s** | 0 | 10/20 MF clipped at 2.5–3.0s; only 5 SW:P on Treants vs `#1` 19 total SW:P (529.6 DPS from SW:P alone); IF wasted on MF (`00:06.20`). |
| **F7** | Ancient of Decay | 73.7s | **529.7** | 739.6 (`-209.9`) | **44** | — | 89.05% | 35 / 49.2 | 36.1s (12) | **2.6s** | 0 | Tightest cadence all night (2.6s idle), but **1.76 ticks/cast** on MF (11/17 clipped!), 63.4% SW:P uptime, **0 Inner Focus**, Inner Fire 29.0%. |
| **F9** | Time-Lost Battalion | 149.3s | **474.5** | 577.8 (`-103.3`) | **34** | — | 93.10% | 62 / 99.5 | 87.3s (20) | **20.2s** | 0 | Three late target-swap blackouts (`7.93s`, `6.63s`, `6.44s`); 13/26 MF clipped in 2.5–3.0s zone; 15.4% MB miss rate & 20% SW:D miss rate. |
| **F14** | Sylvestris & Stormwraith | 148.3s | **535.5** | 757.0 (`-221.5`) | **21** | — | 95.41% | 63 / 98.9 | 76.6s (20) | **13.9s** | 0 | Only 10 SW:P casts on a 2-boss cleave fight (4 overwritten `<21s`); DP uptime collapsed to **48.54%**; 2 cancelled MB casts; IF held until `01:18.62`. |
| **F20** | Priestess of the Eclipse | 95.7s | **404.8** | 625.0 (`-220.2`) | **21** | — | 92.95% | 37 / 63.8 | 47.9s (11) | **26.0s** | 0 | **Dropped Shadowform twice** (`00:24.16`, `00:47.30`) for 70.1% OH self-Renew; **11.01s** blackout (`01:07.31–01:18.32`) + **6.31s** tail idle; **1.58** MF tpc. |
| **F24** | Restoration of Ala'ro | 224.1s | **264.0** | 506.6 (`-242.6`) | **7** | — | 75.69% | 78 / 149.4 | 142.6s (20) | **78.4s** | 0 | **Disaster #1 (7 parse):** 0 stat food, expired Wizard Oil, 15.2s out of Shadowform healing Ala'ro (`01:57.24–02:12.43`), **78.4s pure idle**, 30.3% DP uptime. |
| **F27** | Tracker Stillwind | 130.9s | **472.8** | 605.8 (`-133.0`) | **19** | — | 95.17% | 55 / 87.2 | 68.6s (20) | **19.7s** | 0 | **1.73** MF ticks/cast (13/26 clipped, 6 `<2.0s`); MB drifted to 11.6s avg CD (10/18); 3/6 SW:P overwritten at 11.6s–14.2s. |
| **F30** | Old Gloomlurker | 123.2s | **593.7** | 780.0 (`-186.3`) | **57** | — | 92.83% | 51 / 82.2 | 65.7s (20) | **22.0s** | 0 | **Best parse (57):** 89.35% DP uptime & 6.20 SW:P tpc, yet still threw away **+5.17s** pull delay, 3.54s post-opener gap, and 11/20 MF clips. |
| **F36** | Gharalis the Abyssal | 89.7s | **445.5** | 575.0 (`-129.5`) | **14** | — | 91.70% | 33 / 59.8 | 55.4s (14) | **21.1s** | 0 | **13.15s** tail gap (`01:16.56–END`, hit by Piercing Wail at `01:20.03`), **28.57% MB miss rate** (2/7), 4/6 SW:P overwritten `<15s`, 6.05s transition gap. |
| **F41** | Kathris the Haunted | 133.8s | **394.2** | 635.7 (`-241.5`) | **14** | — | 96.13% | 47 / 89.2 | 74.6s (13) | **44.8s** | 0 | **48.9s lost in 4 gaps** (`11.58s`, `7.66s`, `10.08s`, **`19.55s`** `01:49.64–02:09.19` skipping entire 3rd Soul wave); 8/18 MB, **69.7s** SW:D drought. |
| **F43** | Council of Thorns | 251.9s | **0.0** *(433.9 HPS)* | 619.4 (`-619.4`) | **-** *(18 heal)* | **1,218.6** *(Jroo Xd)* | *(99.33% H)* | 84 / 168.0 | 120.9s (20) | **117.4s** | 0 | **Flex-healed in 14/3/34 Shadow spec** (T1 Disc/Holy 2P + healing food `[1249927]`): **46.6% idle**, 8 cancelled heals, 0 IF, 2x **Lesser Heal R1**, 0 dispels. |
| **F44** | Nythus the Dreambound | 222.2s | **574.2** | 705.2 (`-131.0`) | **24** | — | 97.70% | 100 / 148.2 | 107.2s (20) | **28.8s** | 0 | Kept F43 healing food `[1249927]`, logged **31 melee swings + 6 WF procs**, **1.78 MF tpc** (21/37 clipped!), **11/16 SW:P overwritten `<21s`** (incl. `1.50s` double-tap). |
| **F46** | The Wild King | 220.1s | **423.8** | 581.1 (`-157.3`) | **10** | **961.7** *(Jake Pr)* | 96.23% | 77 / 146.8 | 140.4s (20) | **71.6s** | 0 | **Disaster #2 (10 parse):** 0 food, 0 oil, 8 bare slots (ilvl 60), **71.6s idle** (`11.35s`, `10.79s`, `8.61s`), 13/17 early SW:Ps, **1 SW:P on adds**, 6x VE, **75.7s** SW:D gap. |
| **12 DPS** | **12 DPS Bosses (Excl. F43)** | **1,727.6s** | **465.5** | **647.7 (`-182.2`)** | **23.9** | **962–1,219** | **92.6%** | **686 / 1,151.7** | **965.0s** | **366.9s** | **0** | Even excluding F43 Council healing, Sammish loses **-182.2 DPS (-28.1%)** to Oz and averages **23.9 parse**. |
| **13 ALL** | **All 13 Bosses Combined** | **1,979.5s** | **406.2** *(113.1 HPS)* | **644.1 (`-237.8`)** | **23.9** *(12 DPS)* | **962–1,219** | — | **770 / 1,319.7** | **1,085.9s** | **484.3s** | **0** | **484.3s pure idle (24.5% of all boss time)**, 14 cancelled casts, 0 Spellblasting/Mongoose, 0 dispels, 0 interrupts. |
| **TRASH** | **ALL_TRASH_COMBINED (25 pulls)** | **1,172.4s** | **431.3** *(24.4 HPS)* | — | — | — | **~71.0%** | **423 / 781.6** | **652.5s** | **301.7s** | **0** | **5 zero-cast pulls** (F10, F15, F29, F33, F35), **301.7s pure idle (25.7%)**, 7 cancelled casts, 2.02 MF tpc (148 casts / 299 hits), 0 SW:D on F37/F39/F40. |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2A. All 13 Bosses — Exact GCD, Opener, CD Drift, Clipping & Dead-Gap Breakdown

> **Verified Classic+ Forever Shadow Priest Cooldowns & Timings:**
> - `Mind Blast [sp=10947]` with `4/5 Improved Mind Blast [sp=15273]`: **`1.50s` cast + `6.00s` CD = `7.50s` cast-to-cast cycle** (verified min `'C'-to-'C'` `7.49s` on F46, `7.50s` on F36/F44).
> - `Shadow Word: Death [sp=1309636]`: **`18.0s` CD** (verified min `17.99s` on F44).
> - `Devouring Plague [sp=19280]`: **`24.0s` DoT / `24.0s` cycle** (no 3-min Vanilla CD; verified min `23.99s` on F30, 8 ticks/cast max).
> - `Shadow Word: Pain [sp=10894]` with `2/2 Improved SW:P [sp=15275]`: **`24.0s` DoT / 8 ticks** (`#1` Jroo Xd achieved `6.89` ticks/cast across 19 casts on Bandalar).
> - `Mind Flay [sp=18807]`: **`3.00s` channel / 3 ticks** at `1.0s`, `2.0s`, `3.0s` (`#1` Jroo Xd achieved `3.00` ticks/cast — 51 hits on 17 casts on Bandalar).
> - `Vampiric Embrace [sp=15286]`: **`30.0s` duration** on Classic+ Forever (verified across single-cast fights: F1 `25.76% × 116.5s = 30.01s`, F7 `40.69% × 73.74s = 30.00s`, F30 `24.34% × 123.24s = 30.00s`, F36 `33.44% × 89.71s = 30.00s`).

| Fight | Dur | GCDs (Act/Theo) | CPM | Opener (`+s` & 1st Cast) | Canc. Casts | Pure Idle | MF Casts / Hits (`tpc`) / `2.5–3.0s` Clips | MB Casts / Theo (`Avg CD`) | SW:D Casts / Theo (`Avg CD`) | DP Casts / Theo (`Up %`) | SW:P Casts (`Early <21s` / `tpc`) | IF Casts (Target) | Worst Dead Gaps (`MM:SS.ss` & Cause) |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | 116.5s | 48 / 77.7 | 25.2 | `+2.13s` SW:P | 0 | 17.7s | 20 / 46 (`2.30`) / **10** | 9 / 16 (`11.0s`) | 4 / 7 (`30.7s`) | 4 / 5 (`82.4%`) | 10 (`4` / `5.30`) | 1 (MF ❌) | `00:49.16–00:55.93` (**6.77s**, Heaven's Wrath movement), `01:17.20–01:21.35` (**4.15s**, idle before Treants), `00:55.93–00:59.68` (**3.75s**, idle after SW:P) |
| **F7** | 73.7s | 35 / 49.2 | 28.5 | `+0.69s` VE ❌ | 0 | 2.6s | 17 / 30 (`1.76`) / **7** (+4 `<2s`) | 7 / 10 (`8.8s`) | 3 / 5 (`26.1s`) | 3 / 4 (`67.6%`) | 4 (`1` / `3.75`) | **0** ❌ | `01:00.62–01:04.30` (**3.68s**, Mycosis movement); cleanest cadence of night but extreme MF clipping |
| **F9** | 149.3s | 62 / 99.5 | 25.3 | `+0.62s` VE ❌ | 0 | 20.2s | 26 / 54 (`2.08`) / **13** | 13 / 20 (`9.8s`) | 5 / 9 (`30.0s`) | 6 / 7 (`67.7%`) | 10 (`3` / `3.90`) | 1 (MB ✓) | `01:53.91–02:01.84` (**7.93s**, Astraea→Basaltus), `02:11.46–02:18.09` (**6.63s**, no EC—pure target-swap lag), `02:22.66–02:29.10` (**6.44s**, Astraea→Huntress) |
| **F14** | 148.3s | 63 / 98.9 | 25.9 | `+1.36s` VE ❌ | 2 | 13.9s | 26 / 62 (`2.38`) / **10** | 14 / 20 (`8.2s`) | 6 / 9 (`25.9s`) | 5 / 7 (`48.5%`) | 10 (`4` / `6.00`) | 1 (MB ✓, late `01:18.62`) | `01:31.29–01:35.37` (**4.08s**), `01:49.84–01:53.88` (**4.04s**), `00:56.93–01:00.90` (**3.96s**, Ruination); 2 cancelled MB casts |
| **F20** | 95.7s | 37 / 63.8 | 23.8 | `+1.54s` DP | 0 | 26.0s | 12 / 19 (`1.58`) / **4** (+3 `<2s`) | 8 / 13 (`9.3s`) | 3 / 6 (`24.0s`) | 4 / 4 (`75.2%`) | 4 (`0` / `6.75`) | 1 (MB ✓, late `01:19.95`) | `01:07.31–01:18.32` (**11.01s**, Collapsing Star movement—zero instant casts!), `01:29.39–END` (**6.31s** tail after PW:S), `01:02.55–01:07.31` (**4.77s**) |
| **F24** | 224.1s | 78 / 149.4 | 21.4 | `+1.65s` SW:P | 1 | **78.4s** | 16 / 32 (`2.00`) / **3** (+10 `>3.35s`) | 16 / 30 (`12.7s`) | 7 / 13 (`34.2s`) | 6 / 10 (`30.3%`) | 24 (`6` / `3.38`) | 1 (MB ✓, `00:56.46`) | `01:28.28–01:37.97` (**9.70s**, idle/Debilitate), `01:47.98–01:57.24` (**9.25s**, no EC—pre-heal freeze), `01:57.24–02:12.43` (15.2s healing Ala'ro), `03:32.63–03:40.05` (**7.42s**), `01:39.57–01:45.59` (**6.02s**, cancelled MB then AFK) |
| **F27** | 130.9s | 55 / 87.2 | 25.7 | `+0.56s` VE ❌ | 0 | 19.7s | 26 / 45 (`1.73`) / **7** (+6 `<2s`) | 10 / 18 (`11.6s`) | 6 / 8 (`23.7s`) | 5 / 6 (`67.6%`) | 6 (`3` / `5.83`) | 1 (MB ✓) | `01:07.25–01:11.91` (**4.66s**, Freezing Traps), `00:32.62–00:36.87` (**4.25s**), `00:22.46–00:26.69` (**4.23s**, zero EC—pure idle!), `00:59.71–01:03.85` (**4.14s**) |
| **F30** | 123.2s | 51 / 82.2 | 25.3 | **`+5.17s`** DP ❌ | 0 | 22.0s | 20 / 43 (`2.15`) / **8** (+3 `<2s`) | 10 / 17 (`10.3s`) | 5 / 7 (`23.2s`) | 5 / 6 (`89.4%`) | 10 (`3` / `6.20`) | 1 (MB ✓) | `00:00.00–00:05.17` (**5.17s** late pull!), `00:36.96–00:41.77` (**4.81s**, Gruesome Wail), `01:39.34–01:43.28` (**3.94s**, zero EC), `00:05.17–00:08.71` (**3.54s**, zero EC) |
| **F36** | 89.7s | 33 / 59.8 | 22.7 | `+1.68s` VE ❌ | 0 | 21.1s | 13 / 27 (`2.08`) / **6** | 7 / 12 (`9.7s`) | 3 / 5 (`21.1s`) | 3 / 4 (`80.3%`) | 6 (`4` / `4.83`) | 1 (MB ✓) | `01:16.56–END` (**13.15s** tail: Piercing Wail at `01:20.03` for 8s + ~5s uncast), `00:46.62–00:52.68` (**6.05s**, Gharalis→Kathris swap), `00:59.23–01:03.00` (**3.77s**, zero EC) |
| **F41** | 133.8s | 47 / 89.2 | 21.5 | `+0.54s` VE ❌ | 1 | **44.8s** | 13 / 26 (`2.00`) / **8** | 8 / 18 (`13.0s`) | 4 / 8 (`42.4s`) | 5 / 6 (`74.1%`) | 14 (`7` / `2.71`) | 1 (MB ✓, `01:00.74`) | **`01:49.64–02:09.19` (19.55s blackout—stopped 3.3s before Soul Tether & ignored all 3rd-wave Fragmented Souls!)**, `00:30.97–00:42.55` (**11.58s**, 1st Tether), `01:09.57–01:19.65` (**10.08s**, 2nd Tether), `00:48.72–00:56.38` (**7.66s**, Shadow Vent) |
| **F43** | 251.9s | 84 / 168.0 | 20.7 | **`+4.77s`** FH ❌ | **8** | **117.4s** | *(Flex-Heal: 0 DPS)* | 0 | 0 | 0 | 0 | **0** ❌ | **32 gaps >2.5s (138.4s)**: `03:30.93–03:40.59` (**9.66s**), `00:09.27–00:15.69` (**6.42s**), `02:52.96–02:59.16` (**6.20s**), `02:22.51–02:28.59` (**6.08s**); 8 cancelled heals (3 GH, 5 FH) |
| **F44** | 222.2s | 100 / 148.2 | 27.5 | `+1.46s` SW:P | 0 | 28.8s | 37 / 66 (`1.78`) / **12** (+9 `<2s`) | 22 / 30 (`8.6s`) | 11 / 13 (`20.6s`) | 9 / 10 (`78.6%`) | 16 (**11** / `4.31`) | 2 (1 MB ✓, 1 MF ❌ `03:07.52`) | `02:44.64–02:51.57` (**6.93s**, Emerald Lightning), `02:10.47–02:15.50` (**5.03s**, Crushing Embrace), `00:56.95–01:01.78` (**4.83s**, Unstable Dream), `03:03.96–03:08.17` (**4.21s**) |
| **F46** | 220.1s | 77 / 146.8 | 21.5 | **`+3.38s`** VE ❌ | 2 | **71.6s** | 22 / 50 (`2.27`) / **5** (+6 `>3.35s`) | 16 / 30 (`12.4s`) | 8 / 13 (`28.7s`) | 8 / 10 (`68.3%`) | 17 (**13** / `4.00`) | 2 (2 MB ✓) | **`00:37.89–00:49.24` (11.35s—7s idle before Malignancy even cast!)**, **`02:14.62–02:25.41` (10.79s—Wild Form transition)**, **`01:10.62–01:19.24` (8.61s)**, `02:07.38–02:13.12` (**5.74s**), `02:25.41–02:38.62` (cancelled MB + 3 back-to-back gaps totaling 13.2s) |
| **TOT** | **1,979.5s** | **770 / 1,319.7** | **24.0** | **7/12 VE openers** | **14** | **484.3s** | **248 / 500 (`2.02`) / 93** | **140 / 228 (`10.5s`)** | **65 / 99 (`28.2s`)** | **63 / 82 (`67.9%`)** | **131 (`59` / `4.40`)** | **13** (11 MB / 2 MF) | **244 lost boss Mind Flay ticks**, **88 missed Mind Blasts**, **34 missed SW:D casts**, **19 missed DP casts**, **0 Major Spellblasting Potions**, **0 DPS Demonic Runes**. |

### 2B. Core Rotation, Opener & Cooldown Execution Forensics

1. **Broken Pull Openers (`Vampiric Embrace` First on 7/12 DPS Bosses + Late Pulls):**
   - On **F7, F9, F14, F27, F36, F41, and F46**, Sammish opened with `Vampiric Embrace [sp=15286]` as his **very first GCD** (`00:00.54–00:03.38`). Opening with VE when the raid is at 100% HP and zero DoTs/Shadow Weaving stacks exist wastes the highest-value pull GCD (delaying `SW:P`, `DP`, `Mind Blast`, and `Shadow Weaving` ramp by a full `1.50s` and causing `70%–95%` overhealing on VE ticks — e.g., F1 `95.00%` OH, F14 `94.37%` OH, F7 `92.56%` OH!). `#1` Jroo Xd cast **0 Vampiric Embraces** on both Bandalar and Council.
   - Pull reaction lagged badly on **F30 (`+5.17s`)**, **F43 (`+4.77s`)**, **F46 (`+3.38s`)**, and **F1 (`+2.13s`)** — burning 10+ free opener GCDs across the raid.
2. **Catastrophic Cooldown Drift (`Mind Blast`, `SW:D`, `Devouring Plague`):**
   - **`Mind Blast [sp=10947]`:** On a `7.50s` cast-to-cast cycle, 12 DPS bosses (`1,727.6s`) allow up to ~228 casts (`~6.0+ CPM` realistic with MF weaving; Shadowform Oz hit **6.2 CPM** on F1 and **5.7 CPM** on F46; `#1` Jake Pr hit **6.1 CPM** on F46). Sammish logged just **140 boss casts (4.86 CPM)** — averaging **10.5s** between casts (`12.4s` on F46 with a **`44.25s`** max drought; `12.7s` on F24; `13.0s` on F41 with a `27.37s` drought).
   - **`Shadow Word: Death [sp=1309636]`:** On an `18.0s` CD (`3.33 CPM` max; `#1` Jroo Xd hit **3.2 CPM** on Bandalar and `#1` Jake Pr hit **3.1 CPM** on Wild King), Sammish logged only **65 boss casts (2.26 CPM)**, including a **`75.67s`** drought on F46 Wild King (`8/13`) and a **`69.69s`** drought on F41 Kathris (`4/8`). Worse, because SW:D is instant, it is the #1 movement spell during `Collapsing Star` (F20), `Soul Tether` (F41), and `Wild Form / Fixate` (F46) — yet he routinely left it sitting off cooldown during 10–20s movement gaps.
   - **`Devouring Plague [sp=19280]`:** Only **63/82 theoretical casts** across 12 DPS bosses, dropping to **30.31% uptime** on F24, **48.54%** on F14, and **68.33%** on F46 (vs `#1` Jake Pr's **93.87%** uptime / 61 ticks on Wild King).
3. **Major Cooldowns, Mana Potions & Trinket Alignment:**
   - **Zero `Major Spellblasting Potion [sp=1251932]` casts** across the entire raid (vs Shadowform Oz's **12 casts** across 11 bosses and `#1` Jroo Xd's Bandalar/Council pots).
   - **Zero DPS `Demonic Rune [sp=16666]` casts** (only 1 cast all night, on F43 Council at `02:10.36` while healing) and only **1 DPS `Restore Mana [sp=17531]`** (F24 Ala'ro at `03:00.90`; 2nd was F43 Council at `02:09.77`).
   - **`Inner Focus [sp=14751]`** (`3m` CD): Credit where due — Sammish used IF **13 times on DPS bosses** (and 11 times on trash = **24 total**, crushing Oz's 2 casts). However, he still missed it completely on **F7 Ancient of Decay (`0`)** and **F43 Council (`0` in 4:12!)**, delayed it over a minute on **F14 (`01:18.62`)**, **F20 (`01:19.95`)**, **F24 (`00:56.46`)**, and **F41 (`01:00.74`)**, and wasted it on `Mind Flay` twice (**F1 `00:06.20`** and **F44 `03:07.52`**) and `SW:P` once (**F40 `00:11.62`**) instead of `Mind Blast` or `Devouring Plague`.

### 2C. All 25 Hyjal Trash Pulls Audit (`F3`–`F40`)

Across `1,172.42s` (`19m 32s`) of Hyjal trash (`505,706` damage, **431.3 DPS**), Sammish delivered **423 / 781.6 theoretical GCDs (`54.1%`)**, logged **`301.7s` of pure idle time (`25.7%` of all trash combat; `652.5s` raw `>2.5s` gaps)**, posted **0 casts on 5 full trash pulls**, clipped trash Mind Flays to the exact same **`2.02` ticks/cast** (`148` casts → `299` hits), cancelled **7 casts**, and cast **zero `SW:D`** across the final 3 long trash packs (`F37`, `F39`, `F40`).

| Fight | Trash Pack | Dur | DPS | Active % | Casts (`C`) | GCDs (Act/Theo) | Opener Delay | Pure Idle | Tail Idle | Worst Gap (`MM:SS.ss`) | Notes / Failures |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | **97.3** | 74.70% | 14 | 14 / 36.3 | **`+10.35s`** | **23.0s** | 2.40s | `00:18.14–00:31.18` (**13.0s**) | Pulled 10.4s late + 13.0s AFK mid-pack; lowest active-pack DPS all night |
| **F4** | Druid of the Claw | 115.9s | 482.4 | 76.12% | 49 | 48 / 77.3 | `+0.84s` | **20.6s** | 1.26s | `00:21.00–00:29.31` (**8.3s**) | 1 cancelled cast; 16 MF casts |
| **F5** | Druid of the Claw | 25.7s | 657.5 | 76.28% | 11 | 11 / 17.1 | `+2.99s` | 4.3s | 3.10s | `00:15.36–00:18.53` (3.2s) | Highest trash DPS pull; clean multi-DoT |
| **F6** | Druid of the Claw | 71.4s | **249.7** | **43.95%** | 20 | 19 / 47.6 | **`+22.71s`** | **33.0s** | 1.94s | `00:41.84–00:54.24` (**12.4s**) | **AFK for first 22.71s of pull** + another 12.4s gap; 2 MF `<2s` clips |
| **F10** | Huntress | 3.2s | **0.0** | **0%** | **0** | 0 / 2.1 | `+3.11s` | 3.1s | 0.10s | — | **0-cast pull #1:** began MB at `00:03.11`, mob died `0.10s` later (should hit instant SW:P/SW:D!) |
| **F11** | Blackthorne Sentinel | 39.4s | 618.2 | 83.84% | 17 | 16 / 26.2 | `+1.92s` | 9.5s | 1.44s | `00:12.75–00:16.63` (3.9s) | Solid pull; IF+MB at `00:09.58` |
| **F12** | Druid of the Claw | 38.9s | 593.7 | 89.07% | 18 | 18 / 26.0 | `+0.72s` | 4.2s | 1.55s | `00:22.71–00:27.49` (4.8s) | Best trash active % (`89.1%`) |
| **F13** | Druid of the Claw | 56.8s | 503.0 | 63.78% | 21 | 20 / 37.9 | `+0.34s` | **18.8s** | 4.22s | `00:26.15–00:38.19` (**12.0s**) | VE opener + 12.0s dead gap + 1 cancelled cast |
| **F15** | Lady Starsong / Elder... | 11.7s | **0.0** | **0%** | **0** | 0 / 7.8 | **`+11.65s`** | — | 11.65s | — | **0-cast pull #2:** completely absent for an 11.7s combat pull |
| **F16** | Lady Starsong / Elder | 17.1s | 614.6 | 78.81% | 10 | 9 / 11.4 | `+0.60s` | **0.1s** | 1.39s | `00:08.18–00:11.14` (3.0s) | Cleanest trash execution all raid (0.1s idle) |
| **F17** | Blackthorne Sentinel | 28.9s | 600.4 | 77.98% | 13 | 13 / 19.2 | `+1.47s` | 2.2s | 0.94s | `00:14.17–00:18.63` (4.5s) | 1 cancelled cast; solid cadence |
| **F18** | Ancient Protector | 30.4s | 591.1 | 77.70% | 14 | 14 / 20.2 | `+2.88s` | 4.6s | 0.20s | `00:05.99–00:09.14` (3.2s) | 2 MF `<2s` clips |
| **F19** | Elder Frostsaber | 83.8s | 527.9 | 71.61% | 32 | 31 / 55.9 | `+1.36s` | **20.6s** | **6.47s** | `00:29.36–00:37.30` (**7.9s**) | 1 cancelled cast + 6.47s tail idle |
| **F22** | Snow Giant | 159.4s | **394.4** | **62.61%** | 60 | 59 / 106.2 | `+3.38s` | **45.4s** | 0.23s | `02:13.02–02:25.51` (**12.5s**) | **Longest trash fight (2m39s):** 45.4s pure idle (28.5%), only 9 MB & 3 DP |
| **F23** | Stone Giant | 44.6s | 541.1 | 81.07% | 18 | 18 / 29.7 | `+4.62s` | 10.7s | 0.84s | `00:32.75–00:36.66` (3.9s) | Late `+4.62s` pull |
| **F25** | Blackthorne Ranger | 34.5s | 611.2 | 82.53% | 17 | 16 / 23.0 | `+0.59s` | 4.8s | 2.90s | `00:21.14–00:25.28` (4.1s) | Good pace; IF+MB at `00:09.45` |
| **F26** | Snow Giant | 16.7s | 429.9 | 71.97% | 7 | 7 / 11.1 | `+0.16s` | 1.4s | 2.61s | `00:11.07–00:14.05` (3.0s) | 1 cancelled cast |
| **F28** | Lady Starsong / Elder... | 111.9s | **402.7** | 71.97% | 39 | 38 / 74.6 | **`+7.26s`** | **33.0s** | 2.66s | `00:44.80–00:54.99` (**10.2s**) | Late pull (`+7.26s`), **only 1 SW:D in 112s**, cast `Levitate [sp=1706]` at `00:54.99` after 10.2s idle |
| **F29** | Old Gloomlurker (pack) | 8.7s | **0.0** | **0%** | **0** | 0 / 5.8 | **`+8.72s`** | — | 8.72s | — | **0-cast pull #3:** zero participation |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | **0%** | **0** | 0 / 3.6 | **`+5.43s`** | — | 5.43s | — | **0-cast pull #4:** zero participation (didn't tap instant SW:P/SW:D) |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | **0%** | **0** | 0 / 3.4 | **`+5.05s`** | — | 5.05s | — | **0-cast pull #5:** zero participation |
| **F37** | Ancient Protector | 95.7s | **318.5** | 67.53% | 32 | 31 / 63.8 | **`+6.21s`** | **30.1s** | 2.71s | `00:27.22–00:36.57` (**9.3s**) | Late pull (`+6.21s`), **0 SW:D casts in 95.7s**, 5 MB, 1 cancelled cast |
| **F38** | Stone Giant | 26.2s | **330.2** | **53.56%** | 10 | 10 / 17.5 | **`+5.27s`** | 8.2s | 0.21s | `00:11.54–00:15.33` (3.8s) | Late pull (`+5.27s`) |
| **F39** | Druid of the Claw | 52.8s | 516.2 | 70.91% | 19 | 19 / 35.2 | `+0.57s` | **12.8s** | 3.94s | `00:18.45–00:28.27` (**9.8s**) | **0 SW:D casts in 52.8s**, 9.8s dead gap |
| **F40** | Druid of the Claw | 33.9s | 500.4 | 75.47% | 13 | 12 / 22.6 | `+2.13s` | **11.2s** | 3.98s | `00:20.07–00:26.40` (**6.3s**) | **0 SW:D casts**, wasted Inner Focus on SW:P (`00:11.62`) |
| **ALL** | **25 Trash Pulls Total** | **1,172.4s** | **431.3** | **~71.0%** | **434** | **423 / 781.6** | **5× zero-cast** | **301.7s** | — | **652.5s raw >2.5s** | **7 cancelled casts; 148 MF → 299 hits (2.02 tpc); 0 SW:D on F37/F39/F40.** |

---

## Section 3: Spec-Specific Deep Forensic Audits & Mirror / `#1` Forever Benchmark Diff

### 3A. The Five Smoking Guns Behind a 23.9 Average Parse

#### 1. Mind Flay `[sp=18807]` "Death-Zone" Clipping (`2.50s–2.99s`) — 244 Lost Boss Ticks (`123,115` Damage)
On Classic+ Forever, `Mind Flay [sp=18807]` is a `3.00s` channel delivering 3 ticks at `1.00s`, `2.00s`, and `3.00s`. Because of `Improved Mind Flay [sp=1225139]` and `Dark Inspiration [sp=1326159]`, completing all 3 ticks is mandatory.
- Across all 12 DPS bosses, Sammish cast **248 Mind Flays** and landed only **500 hits = `2.02` ticks/cast** (and identically **`2.02` ticks/cast** on trash: 148 casts → 299 hits; overall **396 casts → 799 hits = `2.02` tpc**).
- Exact cast-to-next-cast duration buckets across all 248 boss Mind Flays prove **HOW** he lost `244` ticks:
  - **`<1.00s`:** `3` casts (`1.2%`) — zero or 1 tick.
  - **`1.00s–1.99s`:** `31` casts (`12.5%`) — 1 tick only (worst on F44 Nythus: `9` casts; F27 Tracker: `5`; F7 Decay: `4`; F20 Priestess: `3`).
  - **`2.00s–2.49s`:** `11` casts (`4.4%`) — 2 ticks.
  - **`2.50s–2.99s` ("THE DEATH ZONE"):** **`93` casts (`37.5%`!!)** — he stood channeling for `2.50s–2.99s` and cancelled **0.001s to 0.50s BEFORE tick #3 landed!** Concrete log examples: F1 `00:07.62` (`2.95s` → MB), `00:13.84` (`2.89s` → MF), `00:16.73` (`2.90s` → MB), `01:47.59` (`2.98s` → MB), `01:52.46` (`2.92s` → MF); F7 `00:46.70` (**`2.999s`** → MB!), `00:37.33` (`2.94s` → MB).
  - **`3.00s–3.35s` (clean 3-tick):** only `58` casts (`23.4%`).
  - **`>3.35s`:** `52` casts (`21.0%`) — many of which were silently aborted mid-channel by movement (which emits no cancel event) before casting again seconds later!
- **Benchmark Proof:**
  - `#1` **Jroo Xd** (F1 Bandalar): `17` MF casts → `51` hits = **`3.00` ticks/cast** (`100%` completion!).
  - Mirror **Shadowform Oz** (F1 Bandalar): `14` MF casts → `41` hits = **`2.93` ticks/cast** — outdamaging Sammish's `20` MF casts (`25,864` vs `23,407`) with **6 fewer casts!**
  - Stopping ONLY the `93` death-zone (`2.50–2.99s`) clips recovers **`46,925` boss damage (`+27.2 DPS`)** for literally `0.15s` more patience per cast; matching `#1` `3.00` tpc recovers **`123,115` boss damage (`+71.3 DPS` ceiling)**!

#### 2. Shadow Word: Pain `[sp=10894]` Chronic Early Overwriting + Multi-DoT Avoidance
- Across the 12 DPS bosses, Sammish cast **131 SW:Ps** for **576 hits (`4.40` ticks/cast out of 8 possible ticks on a 24s Imp SW:P)**.
- **59 of 131 casts (`45.0%`)** were cast on the **SAME target `<21.0s` after the previous SW:P** (`52` casts `<18.0s`!):
  - **F46 Wild King:** **13 of 17** casts were early overwrites on `Valdrus Blackthorne` (`13.84s`, `15.40s`, `18.23s`, **`6.15s`** at `00:58.50`, **`4.38s`** at `01:02.89`, `8.28s`, `9.15s`, `9.59s`, `10.77s` -> `4.00` ticks/cast). Meanwhile he cast **ONLY 1 SW:P on `Wild Spirit`** (`02:25.41`) and **0 on `Silken Tomb`**! Compare `#1` Jake Pr on Wild King: `23` SW:P casts → `130` hits (`5.65` tpc) for **`61,817` damage (`315.4 DPS`)** vs Sammish's `27,230` (`123.7 DPS`) — a **`-191.7 DPS` deficit on ONE spell!**
  - **F44 Nythus:** **11 of 16** casts were early overwrites on `Nythus` (`9.42s` at `00:29.17`, `8.46s` at `00:55.47`, `9.38s` at `01:21.62`, and a **back-to-back `1.50s` double-tap** at `02:56.22` & `02:57.71`!). Only `2` SW:Ps on `Crushing Bramble` (`00:37.26`, `00:38.77`).
  - **F36 Gharalis:** **4 of 6** casts early (`12.62s`, `9.11s`, `10.74s` on Gharalis; `14.88s` on Kathris).
  - **F1 Bandalar:** Only `5` SW:Ps on `Treants` (`10` total, `53` hits = `179.7 DPS`) vs Shadowform Oz (`16` casts, `85` hits = `325.3 DPS`) and `#1` Jroo Xd (`19` casts, `131` hits = `6.89` tpc = **`529.6 DPS` from SW:P alone**!).

#### 3. Exact Forensic Diagnosis of Every Disaster Parse (`F43`, `F24`, `F46`, `F41`, `F36`, `F20`, `F44`)
- **F43 Council of Thorns (`-` DPS Parse / `0.0 DPS` / `433.9 HPS` / `18` Heal Parse):**
  - **Why `-` parse?** Our raid started Hyjal with only 2 dedicated healers (`Arabella Ivanovic` Holy Priest, `Jet Lagg` Resto Druid; `Orianna Heals` flexed from Shadow to Holy). On F43 Council, Sammish swapped into a healing gear set (activating `Tier 1 Priest Disc/Holy 2P [sp=1300954]`, `Soul Warding [sp=402000]`, `Burst of Knowledge [sp=15646]`, and healing food `Well Fed [sp=1249927]`) while staying in **`14/3/34` Shadow talents** to dedicate-heal Warlock tank **Dis Enchanting** (`49` casts), his Felhunter **Zhaadrom** (`11` casts), and Prot Warrior **Dingyy Il** (`17` casts) — doing literally `0` damage (`0` casts of SW:P/DP/MB/MF).
  - **Why it was STILL an `18` heal parse:** Even with 99.33% WCL active-healing (carried by Renew/PoM ticks), cast-event forensics expose **`117.4s` of pure idle time (`46.6%` of the 251.9s fight!)** across 32 gaps (`03:30.93–03:40.59` **9.66s**, `00:09.27–00:15.69` **6.42s**, `02:52.96–02:59.16` **6.20s**, `02:22.51–02:28.59` **6.08s**), **`8` cancelled heals** (`3` Greater Heals at `00:26.31`, `01:23.08`, `03:14.49`; `5` Flash Heals at `00:42.41`, `01:37.44`, `02:31.40`, `02:40.09`, `02:59.16`), **`0` Inner Focus casts**, `Burst of Knowledge [sp=15646]` held until **`03:46.22`** (with 25s left!), **`2` casts of `Lesser Heal` Rank 1 `[sp=2050]`** on himself (`00:24.10` & `04:00.59` for **47.5 healing per cast** — broken keybind/downrank!), and **`2` casts of `Dispel Magic [sp=988]`** on Dis Enchanting (`01:51.23`, `02:41.82`) that removed **0 magic debuffs** (WCL `0` total dispels raid-wide!).
- **F24 The Restoration of Ala'ro (`7` Parse, `264.0 DPS` vs Oz `506.6`):** Triple failure — (1) zero stat food & expired Wizard Oil, (2) a **`27.9s` complete DPS blackout** (`01:47.98–01:57.24` 9.25s idle → `01:57.24–02:12.43` dropped Shadowform to cast 1x Renew + 4x Greater Heal on Ala'ro `id:102` → `02:12.43–02:15.90` 3.48s idle), and (3) **`78.4s` total pure idle** across 20 gaps (including `01:28.28–01:37.97` **9.70s**, `01:39.57–01:45.59` **6.02s** after a cancelled MB, and `03:32.63–03:40.05` **7.42s**), collapsing DP uptime to `30.31%` and SW:P avg hit to `245.1` across adds/Crystallize phases.
- **F46 The Wild King (`10` Parse, `423.8 DPS` vs Oz `581.1` vs `#1` Jake Pr `961.7`):** No stat food, no Wizard Oil, swapped to unenchanted ilvl 55 `Virtuous Hands` (8 unenchanted slots), pulled `+3.38s` late with VE, bled **`71.6s` pure idle** (`00:37.89–00:49.24` **11.35s**, `01:10.62–01:19.24` **8.61s**, `02:14.62–02:25.41` **10.79s**, plus `13.2s` of cancelled MB + stutter between `02:25.41–02:38.62`), wasted 6 GCDs on VE, overwrote 13/17 SW:Ps early, and hit only 1 add with SW:P.
- **F41 Kathris the Haunted (`14` Parse, `394.2 DPS` vs Oz `635.7` / `76` parse):** Four blackout gaps ate **`48.9s` (`36.5%` of the fight)**: `00:30.97–00:42.55` (`11.58s`), `00:48.72–00:56.38` (`7.66s`), `01:09.57–01:19.65` (`10.08s`), and an inexcusable **`01:49.64–02:09.19` (`19.55s`)** where he stopped casting 3.3s before `Soul Tether` (`01:52.98`) and never touched a single 3rd-wave `Fragmented Soul`! Oz posted `98.78%` active and `+241.5 DPS` higher on the exact same encounter.
- **F36 Gharalis the Abyssal (`14` Parse, `445.5 DPS` vs Oz `575.0`):** Hit by `Piercing Wail [sp=1287735]` at `01:20.03` (8.0s), resulting in a **`13.15s` tail blackout** from `01:16.56–END`, compounded by `6.05s` swap lag (`00:46.62–00:52.68`), **`28.57%` MB miss rate** (2/7 missed — zero spell hit gear!), and 4/6 early SW:P overwrites.
- **F20 Priestess of the Eclipse (`21` Parse, `404.8 DPS` vs Oz `625.0`):** Dropped `Shadowform [sp=15473]` **twice** (`00:24.16` & `00:47.30`) just to cast `Renew [sp=10929]` on himself (`70.09%` overhealing, 568 effective healing across 4 wasted GCDs + 2 Shadowform mana costs!), plus an **`11.01s`** blackout during `Collapsing Star` (`01:07.31–01:18.32`) and `6.31s` tail idle after casting `PW:S` at `01:29.39`.
- **F44 Nythus the Dreambound (`24` Parse, `574.2 DPS` vs Oz `705.2`):** Kept F43 healing food `[sp=1249927]`, clipped **21 of 37 Mind Flays** (`1.78` tpc — 9 `<2s` + 12 death-zone), overwrote **11 of 16 SW:Ps early**, and stood in melee range with the Shaman/Warrior group (`Battle Shout [sp=11551]` 98.3%, `0%` Moonkin Aura) logging **31 melee swings (`156` dmg) + 6 Windfury Totem procs (`582` dmg)**!

---

### 3B. Talent Tree Comparison (`Sammish` vs `Shadowform Oz` vs `#1` Zone 3002 Shadow Priests)

| Talent (Spell ID) | Sammish (`14/3/34`) | Oz (`14/3/34`) | `#1` Jroo Xd Bandalar (`16/0/35`) | `#1` Jroo Xd Council (`14/0/37`) | `#1` Jake Pr Wild King (`14/3/34`) | Forensic Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`Silence [sp=15487]`** | **1/1** ❌ | — | **0/1** | **0/1** | **0/1** | **Dead talent point.** Sammish logged **0 interrupts across all 13 bosses & 25 trash pulls**! |
| **`Early Demise [sp=1310076]`** | **0/2** ❌ | — | **2/2** | **2/2** | **1/2** | **Missing execute DPS.** Both `#1` Shadow Priests invest here (`+15–30%` SW:D crit at `<=20%` HP); free swap out of `Silence`. |
| **`Mental Strength [sp=18551]`** | 2/5 | — | **5/5** | 3/5 | 2/5 | Jroo Xd drops `Twilight Focus [sp=14913]` (3/3) to max `Mental Strength` (`5/5`) for deeper mana pool on burst/multi-DoT fights. |
| **`Twilight Focus [sp=14913]`** | 3/3 | — | 0/3 | 0/3 | 3/3 | Acceptable (Jake Pr runs `14/3/34` with 3/3 Twilight Focus + 1/2 Early Demise and hits `961.7 DPS`), **provided** `Silence` moves to `Early Demise`. |
| **`Improved Mind Blast [sp=15273]`** | 4/5 | — | 4/5 | 4/5 | 4/5 | Meta standard (`6.0s` CD / `7.5s` cycle); matches all `#1` builds. |
| **Core Shadow (`Darkness 5/5`, `Shadow Focus 5/5`, `Dark Inspiration 5/5`, `Imp MF 2/2`, `Devouring Contagion 2/2`, `Imp SW:P 2/2`, `Shadow Weaving 3/3`, `Twin Disciplines 5/5`, `Meditation 3/3`, `Inner Focus 1/1`)** | All maxed ✓ | All maxed ✓ | All maxed ✓ | All maxed ✓ | All maxed ✓ | Core tree is sound — **talents are NOT the primary reason for a 24 parse** (moving `Silence → Early Demise` is a clean minor upgrade). |

---

### 3C. Gear, Enchants, Temp Oil, Swaps (`F1 → F24 → F46`) & Exact-`sp=` Consumable Audit

#### 1. Slot-by-Slot Gear & Enchant Audit (`7` Unenchanted Slots on F1/F24 → `8` on F46 + Unenchanted Shoulder + Herbalism Gloves!)

| Slot | Sammish (F1 & F24) | F46 Swap | Sammish Enchant | `#1` Benchmark Enchant (Jroo Xd / Jake Pr) | Audit Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Head** | `Magister Cowl` (**ilvl 49**) | — | **NONE ❌** | `Healing and Spell Damage +8` (`eid=2544`) | **Severe gear & enchant hole** (ilvl 49 quest cowl vs `#1` ilvl 70 `Crown of Conviction` / ilvl 63 `Spellweaver's Turban` +8 SP) |
| **Neck** | `Anastari Heirloom` (60) | — | **NONE ❌** | `+6 Spell Power` (`eid=8218`) | **Missing enchant** (`+6 SP` available on Forever necks!) |
| **Shoulder** | `Shroud of the Nathrezim` (63) | — | **NONE ❌** | `+5 All Resistances` (`eid=2488`) / `+5 NR` | **Missing enchant** (uncounted in 7-slot DPS list, still bare) |
| **Chest** | `Garb of Endless Gleam` (65) | — | **NONE ❌** | `Spell Power +6 and Armor +40` (`eid=8492`) | **Missing enchant** (also a hybrid healing/SP chest) |
| **Waist** | `Virtuous Cord` (65) | — | *(n/a)* | *(n/a)* | Solid slot (part of Virtuous set) |
| **Legs** | `Magister's Leggings` (61) | — | **NONE ❌** | `Spell Power +6/+40 Armor` (`8492`) or `+8 SP` (`2544`) | **Missing enchant** |
| **Feet** | `Maleki's Footwraps` (62) | — | **NONE ❌** | `Speed Increase` (`8737`) or `SP +6/+40 Armor` (`8492`) | **Missing enchant** (Minor Speed directly cuts movement idle on F20/F24/F41/F46!) |
| **Wrist** | `Virtuous Wraps` (65) | — | **NONE ❌** | `+16 Spell Power` (`eid=7665`) | **Missing huge `+16 SP` enchant!** |
| **Hands** | `Grimm's Packing Gloves` (59) | → `Virtuous Hands` (**ilvl 55**) | **`Herbalism +5`** (`eid=909`) → **NONE ❌** | `Spell Power +6 and Armor +40` (`eid=8492`) | **Wore Herbalism +5 gloves for 12 bosses (F1–F44)**, then swapped to unenchanted ilvl 55 gloves on F46 (dropping iLvl `61→60` & raising missing enchants `7→8`) |
| **Back** | `Hide of the Wild` (62) | — | **NONE ❌** | `+5 All Resistances` (`eid=1888`) on `Arcanoweave Cloak` (65) | **Wearing a healing cloak** with zero enchant! |
| **Finger 1/2** | `Songstone of Ironforge` (60) / `Fordring's Seal` (63) | — | *(n/a)* | `Songstone` + `Don Mauricio's Band of Domination` (63) | **Healing ring (`Fordring's Seal`)** in Finger 2! |
| **Trinket 1** | `Draconic Infused Emblem` (63) | — | *(Passive proc `[sp=1318930]`: 10/13 bosses, 8.6%–33.7% up)* | `Weakness Analyzer` (65, active `Analyzing Weaknesses [1291101]`) | Functional passive SP proc, but outperformed by `Weakness Analyzer` (Oz used it 12×) |
| **Trinket 2** | **`Zarla's Snack Pouch` (ilvl 55)** | *(F43: `Burst of Knowledge`)* | **0 procs & 0 casts all raid ❌** | `Cleansed Vilebranch Icon` (51) / `Chained Essence of Eranikus` (60) / `Eye of the Beast` (Oz: 8×) | **Completely dead trinket slot across all 12 DPS bosses!** |
| **Weapon** | `Blade of the New Moon` (62) | **Lost Wizard Oil before F24!** | `Revelation Wizard Oil` (F1) → **`Revelation` ONLY (F24 & F46) ❌** | `+65 Spell Power` (`eid=7662`) + **Wizard Oil** on `Key to the Kingdom` (70) | **Temp Wizard Oil expired between F1 and F24 and was NEVER reapplied for F24–F46!** (`Revelation [1323377]` proc ran 2–4% up) |
| **Off-Hand** | `Penelope's Rose` (61) | — | `+6 Intellect and +5 Spirit` (`eid=7661`) | — | Properly enchanted, though stat stick (zero SP) |
| **Wand** | `Ritssyn's Wand of Bad Mojo` (63) | — | *(n/a)* | `Sorrow's Reflection` (70) / `Skul's Ghastly Touch` (60) | Solid wand |

**Total Missing Enchant Power:** Minimum **`+48 to +54 Spell Power`** (Head `+8`, Neck `+6`, Chest `+6`, Legs `+6/+8`, Wrist `+16`, Hands `+6`, plus Feet Speed/SP `+6`) **PLUS expired Wizard Oil** from F24–F46 (`~+36 SP / +1% crit`) **PLUS** zero `T1 Shadow 2P [sp=1300955]` Spell Hit bonus (contributing to `4.11%` overall MB miss rate, `5.21%` SW:D miss rate, and `28.57%` MB miss rate on F36!).

#### 2. Exact Spell-ID (`sp=`) Consumable & Group-Buff Audit (`Sammish` vs `Shadowform Oz` vs `#1`)

| Consumable / Raid Buff (Exact `sp=`) | Sammish (13 Bosses) | Shadowform Oz (13 Bosses) | `#1` Benchmarks (Jroo Xd / Jake Pr) | Impact |
| :--- | :---: | :---: | :---: | :--- |
| `Supreme Power [sp=17628]` (Flask) | **13/13 (100%) ✓** | 13/13 (100%) | 100% | Good — full flask uptime |
| `Shadow Power [sp=11474]` (Elixir) | **13/13 (100%) ✓** | 13/13 (100%) | 100% | Good |
| `Greater Arcane Elixir [sp=17539]` | **13/13 (100%) ✓** | 13/13 (100%) | 100% | Good |
| **`Elixir of the Mongoose [sp=17538]`** | **0/13 ❌** | **13/13 (100%)** | **100% (Both Jroo & Jake!)** | **Free +2% Crit skipped on all 13 bosses!** |
| **`Major Spellblasting Potion [sp=1251932]`** | **0/13 ❌** | **11/13 (12 casts)** | **Used on Bandalar & Council** | **Massive burst SP pot skipped every single boss!** |
| **`Well Fed` Stat Food (`[sp=1249520]` vs `[sp=1249927]`)** | **9/13 SP `[1249520]`**; **2/13 healing `[1249927]`** (F43, **F44 ❌**); **0/13 on F24 & F46 ❌** | **13/13 SP `[1249520]` (100%)** | **100% SP `[1249520]`** | **Dropped food completely on his two worst DPS parses (F24 = 7, F46 = 10) and kept healing food on F44!** |
| `Well Fed XP Boost [sp=1243969]` | 11/13 (off F24, F46) | 13/13 | 100% | Confirms food buff expired before F24 & F46 (not death — 0 deaths!) |
| `Dragonbreath Chili [sp=15851]` / `Infallible Mind [sp=10692]` | **0/13 / 0/13 ❌** | 0/13 / 0/13 | Jroo Xd: `Infallible Mind` 100% | Stackable free stats missed |
| Engineering (`Goblin Sapper [13241]` / `Dense Dynamite [23063]`) | **0 / 0** | 0 / 0 | Jroo F1: `+74.3 DPS`; F43: `+59.5 DPS` | `#1` speedrun gap on cleave bosses |
| **Temporary Weapon Oil (`Wizard Oil`)** | **F1 ✓ → OFF on F24 & F46 ❌** | Active | Active (`+65 SP Wizard Oil`) | **Expired mid-raid and never refreshed!** |
| `Moonkin Aura [sp=24907]` (Raid Group Buff) | **5/13 bosses only** (`0%` on F1, F7, F9, F20, F27, F30, F36, F44!) | — | Jake Pr F46: `99.32%` | **8 bosses without +3% Spell Crit** (placed in melee/WF group on F44!) |
| `Headmaster's Charge [sp=18264]` | **0/13** | — | **100% (Both Jroo & Jake!)** | Raid-wide caster utility missing |
| `Inner Fire [sp=10952]` | Dropped to **29% F7, 38% F14, 53% F41, 0% F43, 45% F46** | — | **100%** | Armor charges depleted & not refreshed pre-pull |

---

### 3D. Death Forensics
**0 deaths across all 13 bosses and 25 trash pulls.** Sammish kept himself alive cleanly (`49–159` boss DTPS, `0.0` trash DTPS). Crucially, having zero deaths **removes any excuse** for losing `Well Fed [sp=1249520]` on F24 & F46 or losing `Wizard Oil` between F1 and F24 — those buffs simply timed out while alive and were never reapplied.

---

### 3E. Direct Same-Raid Mirror Diff (`Sammish Goodtouch` vs `Shadowform Oz`) & `#1` Forever Attribution

Both Sammish (`14/3/34`, ilvl 61→60) and Shadowform Oz (`14/3/34`, ilvl 62) ran the **exact same spec split** in the **exact same raid** with the **exact same kill times**. Yet across the **12 shared DPS bosses (`1,727.6s`)**, Oz crushed Sammish **647.7 DPS vs 465.5 DPS (+182.2 DPS / +39.1% more damage; 68.0 vs 23.9 avg parse)** — winning **every single boss by +103.3 to +242.6 DPS**.

| Metric (All Raid Unless Noted) | Sammish Goodtouch | Shadowform Oz (Mirror) | `#1` Forever (Bandalar / Wild King) | Root Cause Attribution |
| :--- | :---: | :---: | :---: | :--- |
| **12-Boss DPS (excl. F43)** | **465.5 DPS** (`23.9` avg parse) | **647.7 DPS** (`68.0` avg parse) | **1,217.4** (F1) / **961.7** (F46) | **-182.2 DPS gap vs mirror** |
| **13-Boss DPS (incl. F43)** | **406.2 DPS** | **644.1 DPS** (`64.7` avg parse) | **1,218.6** (F43 Council) | F43 flex-heal costs `-59.3 DPS` on overall average |
| **SW:P Avg Hit / Casts / Hits / DPS** | `382.7` / `256` / `1,125` (`4.39` tpc) / `135.6` | `442.7` / `321` / `1,614` (`5.03` tpc) / `224.1` | F1: `456.3` / `19` / `131` (`6.89` tpc) / `529.6` | **`-13.6%` per-tick SP deficit + `-489` fewer ticks (overwriting + weak multi-DoT)** |
| **Mind Flay Avg Hit / Casts / Hits / tpc** | `482.7` / `396` / `799` (**`2.02` tpc**) / `122.3` | `586.6` / `364` / `885` (**`2.43` tpc**; F1 `2.93`) / `164.5` | F1: `668.1` / `17` / `51` (**`3.00` tpc**) / `301.9` | **`-17.7%` per-tick deficit + severe MF clipping (`+32` MORE casts than Oz for `-86` FEWER hits!)** |
| **Mind Blast Casts (`CPM` on DPS min) / Avg Hit** | `219` (`4.53 CPM`) / `1.1k` | `294` (`5.60 CPM`) / `1.3k` | F46: `20` (`6.1 CPM`) / `1.6k` | **`-1.07` MB CPM deficit (`-19%` cast rate) + `-15%` hit scaling** |
| **Devouring Plague Casts / Hits / Up %** | `93` / `567` / `54.92%` (`269.6` hit) | `109` / `721` / `67.48%` (`307.3` hit) | F46: `8` / `61` / `93.87%` (`374.9` hit) | **`-12.3%` per-tick deficit + `-12.6%` uptime gap** |
| **SW:D Casts / Hits / Avg Hit** | `96` / `91` / `1.2k` | `99` / `98` / `1.3k` | F46: `10` / `10` / `1.4k` | Missed CDs on F41/F46 + `5.21%` miss vs Oz's `1.01%` |
| **Spellblasting Pot / Mongoose / Active Trinkets** | **`0` / `0/13` / `0`** | **`12` / `13/13` / `20`** (`12` Weakness + `8` Eye) | Pots + Mongoose + Weakness Analyzer + Sappers | **~+80–110 DPS** combined from missing SP/crit scaling (enchants + oil + food + pots + Mongoose + trinkets) |

**Clean Decomposition of the `-182.2 DPS` Mirror Gap (12 DPS Bosses):**
1. **Gear, 7–8 Missing Enchants, Expired Oil, Dead Trinket & Missing Consumables (`-13.6%` to `-17.7%` per-hit deficit):** Accounts for **~`75–90 DPS`** (`~45%` of the gap vs Oz).
2. **Pure Rotational Execution (`2.02` MF clipping, `366.9s` DPS-boss pure idle, `59` early SW:P overwrites, missed multi-DoTs, MB/SW:D/DP CD drift, VE openers & F20/F24 Shadowform drops):** Accounts for **~`92–107 DPS`** (`~55%` of the gap vs Oz — and the majority of the remaining gap to `#1`!).

---

## Section 4: Legitimate Data-Backed Strengths

1. **Zero Deaths Across 13 Bosses & 25 Trash Pulls:** Perfect survival across a 93-minute full Hyjal clear (`0` deaths, `0.0` trash DTPS, clean boss DTPS `49–159`), proving strong positioning awareness when not freezing GCDs.
2. **Disciplined `Inner Focus [sp=14751]` Usage (`24` Casts vs Mirror's `2`):** Cast Inner Focus **24 times** across the raid (`13` on bosses, `11` on trash) with **21/24 cleanly paired into `Mind Blast [sp=10947]`** — outperforming Shadowform Oz (`2` casts total) by 12×.
3. **100% Core Flask/Elixir Commitment & Zero Shadow Downranking:** Maintained `100%` uptime on `Flask of Supreme Power [sp=17628]`, `Shadow Power [sp=11474]`, and `Greater Arcane Elixir [sp=17539]` across all 13 bosses, and cast 100% max-rank Shadow spells (`Mind Blast [10947]`, `Mind Flay [18807]`, `SW:P [10894]`, `DP [19280]`, `SW:D [1309636]`).
4. **High-Ceiling Single-Target Peaks (`F30` & `F1` DP Uptime):** Hit a **57 parse (`593.7 DPS`)** on F30 Old Gloomlurker with **`89.35%` Devouring Plague uptime** and `6.20` SW:P ticks/cast; also beat both Oz (`69.49%`) and `#1` Jroo Xd (`53.18%`) on F1 Bandalar DP uptime (`82.43%`, 31 ticks), and proved capable of crisp cadence on F7 Ancient of Decay (`2.6s` pure idle, `28.5 CPM`).
5. **Team-First Flex-Heal Willingness on F43 Council of Thorns:** Stepped up with a swapped T1 Disc/Holy 2P healing gear set to keep Warlock tank `Dis Enchanting` and Felhunter `Zhaadrom` alive across a 4:12 Council kill with zero raid deaths.

---

## Section 5: Brutally Honest Priority Action Plan (12 Ultra-Specific, Timestamp-Backed Fixes)

1. **STOP Clipping `Mind Flay [sp=18807]` in the `2.50s–2.99s` Death Zone (+27 to +71 Boss DPS):**
   - **Evidence:** `248` boss casts yielded only `500` hits (`2.02` ticks/cast; identical `2.02` on trash) vs Oz's `2.93` on F1 and `#1` Jroo Xd's `3.00`. Exactly **`93` of `248` boss Mind Flays (`37.5%`)** were cut off between `2.50s–2.99s` (e.g., F1 `00:07.62` at `2.95s`, `01:47.59` at `2.98s`; F7 `00:46.70` at `2.999s`), plus `34` cut `<2.00s` (9 on F44 Nythus alone).
   - **Fix:** Wait the extra `0.10s–0.35s` for tick #3 to land on every Mind Flay before queuing `Mind Blast` or `SW:P`. Never cancel a `2.8s` Mind Flay for a `0.2s` faster Mind Blast — that single habit deleted **`244` boss ticks (`123,115` damage)**.

2. **Enchant ALL 7–8 Bare Slots, Drop Herbalism Gloves & Replace Dead Pre-Raid Gear (~+45–60 DPS):**
   - **Evidence:** Per-tick damage trailed Shadowform Oz by **`-13.6%` (SW:P)** to **`-17.7%` (MF)** across the entire raid. You ran **7 unenchanted slots on F1–F44** (`Head` ilvl 49 `Magister Cowl`, `Neck`, `Chest`, `Legs`, `Feet`, `Wrist`, `Back` healing cloak `Hide of the Wild`) + unenchanted `Shoulder` + **`Grimm's Packing Gloves` with `Herbalism +5`** before swapping to unenchanted ilvl 55 `Virtuous Hands` on F46 (**8 bare slots**, ilvl `60`), plus a dead `Zarla's Snack Pouch` trinket (`0` procs, `0` casts) and healing ring `Fordring's Seal`.
   - **Fix:** Apply `#1` standard enchants immediately (`+8 SP` Head `[2544]`, `+6 SP` Neck `[8218]`, `+6 SP/+40 Armor` Chest/Legs/Hands `[8492]`, `+16 SP` Wrist `[7665]`, `Speed Increase` Feet `[8737]`, `+5 All Res` Shoulder/Back, `+65 SP` Weapon `[7662]`), replace `Magister Cowl` (49), `Hide of the Wild`, `Fordring's Seal`, and `Zarla's Snack Pouch` (`Weakness Analyzer` / `Cleansed Vilebranch Icon` / `Eye of the Beast` + `T1 Shadow 2P` for spell hit).

3. **Eliminate Multi-Second Idle Blackouts (`366.9s` Pure Idle on 12 DPS Bosses — +40–60 DPS):**
   - **Evidence:** F41 Kathris **`01:49.64–02:09.19` (`19.55s`)** + `11.58s` + `10.08s` + `7.66s` (`44.8s` pure idle → `14` parse vs Oz `76`); F46 Wild King **`00:37.89–00:49.24` (`11.35s`)**, **`02:14.62–02:25.41` (`10.79s`)**, **`01:10.62–01:19.24` (`8.61s`)** (`71.6s` pure idle → `10` parse); F24 Ala'ro **`01:28.28–01:37.97` (`9.70s`)**, `01:47.98–01:57.24` (`9.25s`), `03:32.63–03:40.05` (`7.42s`) (`78.4s` pure idle → `7` parse); F20 **`01:07.31–01:18.32` (`11.01s`)**.
   - **Fix:** Always be casting (`ABC`). During forced movement (`Collapsing Star`, `Soul Tether`, `Wild Form`, `Fixate`, `Heaven's Wrath`), weave instant `SW:P`, `Devouring Plague`, and `SW:D` on every `1.50s` GCD instead of running silently for 8–20 seconds.

4. **Pop `Major Spellblasting Potion [sp=1251932]`, `Elixir of the Mongoose [sp=17538]`, Refresh Wizard Oil & Fix Food (+35–50 DPS):**
   - **Evidence:** **0/13** `Major Spellblasting Potions` (Oz: `12`), **0/13** `Elixir of the Mongoose` (Oz: `13/13`, both `#1`s: `100%`), **Wizard Oil expired after F1** and stayed off through F24–F46, **`Well Fed [sp=1249520]` dropped completely on F24 (`7` parse) and F46 (`10` parse)** with zero deaths, and you kept F43 healing food `[sp=1249927]` on F44 Nythus.
   - **Fix:** Keep `Mongoose [17538]`, `Well Fed [1249520]` (never `[1249927]` on DPS bosses!), and `Wizard Oil` at `100%` across all 13 bosses; macro `Major Spellblasting Potion [1251932]` into your pull opener on every boss; carry `Demonic Runes [16666]` for long fights (F24/F43/F44/F46) so mana potions don't eat your Spellblasting cooldown.

5. **Stop Overwriting `SW:P [sp=10894]` Early & Start Multi-DoTting Every Secondary Target (+30–50 DPS on Multi-Target Bosses):**
   - **Evidence:** **`59` of `131`** boss SW:Ps were overwritten `<21.0s` on the same target — **13/17** on F46 Wild King (`4.38s`, `6.15s`, `8.28s`), **11/16** on F44 Nythus (including a `1.50s` double-tap at `02:56.22`/`02:57.71`), **4/6** on F36 Gharalis (`9.11s`, `10.74s`). Meanwhile you cast only **`1` SW:P on Wild Spirits** and **`0` on Silken Tombs** on F46 (vs `#1` Jake Pr's `23` casts / `130` ticks = `+191.7 DPS` over you on SW:P alone!), only **`5` on Bandalar Treants** (vs `#1` Jroo Xd's `19` casts / `131` ticks = `529.6 DPS` from SW:P alone), and skipped the entire 3rd Fragmented Soul wave on F41.
   - **Fix:** Never refresh SW:P on the same target before `22.5s–24.0s` (let all 8 ticks finish!). Immediately tab-SW:P every Treant (F1), both bosses (F14), every Fragmented Soul (F41), Crushing Brambles (F44), and every Wild Spirit/Silken Tomb (F46).

6. **Eliminate `Mind Blast [sp=10947]` (`7.5s` Cycle) & `SW:D [sp=1309636]` (`18s` CD) Drift (+25–35 DPS):**
   - **Evidence:** Only **140 / 228** theoretical Mind Blasts (`4.86 CPM` vs Oz `5.60–6.20` and `#1` `6.10`) with a **`44.25s`** max MB gap on F46 and **`27.37s`** on F41; only **65 / 99** theoretical SW:Ds (`2.26 CPM` vs `#1` `3.10–3.20`) with **`75.67s`** max SW:D gap on F46 and **`69.69s`** on F41.
   - **Fix:** Treat `Mind Blast` (`6.0s` CD) and `SW:D` (`18.0s` CD) as strict top-priority buttons right after maintaining `SW:P` and `Devouring Plague` — especially below 20% HP once `Early Demise` is specced.

7. **Fix Your Pull Opener — NEVER Open With `Vampiric Embrace [sp=15286]` & Pull at `00:00.00` (+10–15 DPS):**
   - **Evidence:** Opened with `Vampiric Embrace` as GCD #1 on **7 of 12 DPS bosses** (F7, F9, F14, F27, F36, F41, F46), causing `92–95%` VE overhealing while delaying DoTs and Shadow Weaving, and cast VE **6 times** on F46 (`70.3%` uptime vs `#1` Jake Pr's 3 casts & Jroo Xd's **0 casts**). Also pulled late on F30 (`+5.17s`), F43 (`+4.77s`), F46 (`+3.38s`), and F1 (`+2.13s`).
   - **Fix:** Pre-position and start casting on pull (`00:00.00–00:00.50`): `SW:P` → `Devouring Plague` → `Inner Focus + Mind Blast` → `SW:D` → full 3-tick `Mind Flay`. Only weave `Vampiric Embrace` mid-fight when raid AoE damage actually demands healing.

8. **NEVER Drop `Shadowform [sp=15473]` for Low-Value Self-Heals on DPS Fights (Fixes F20 & F24 Collapses):**
   - **Evidence:** On F20 Priestess, you dropped Shadowform **twice** (`00:24.16`, `00:47.30`) to cast `Renew [sp=10929]` on yourself for **`70.09%` overhealing** (`568` effective healing across 4 wasted GCDs + 2 Shadowform mana costs). On F24 Ala'ro, transitioning out of Shadowform to heal Ala'ro (`01:57.24–02:12.43`) turned into a **`27.9s` DPS blackout** (9.25s idle before + 15.2s healing + 3.48s idle after).
   - **Fix:** Trust `Vampiric Embrace`, `Devouring Plague` self-healing, `PW:S` (if truly lethal), or a Healthstone — never drop Shadowform for a 70% overheal Renew. On F24, only heal Ala'ro if explicitly assigned by Raid Lead, and resume DPS within `1.5s` of re-entering Shadowform.

9. **If Assigned to Flex-Heal F43 Council Again, Dual-Spec Properly & Stop Bleeding 46.6% Idle Time:**
   - **Evidence:** Healing F43 in `14/3/34` Shadow spec produced an **`18` heal parse** (`433.9 HPS`), **`117.4s` pure idle (`46.6%` of fight)**, **`8` cancelled heals**, **`0` Inner Focus casts**, `Burst of Knowledge` delayed to **`03:46.22`**, **`2` casts of `Lesser Heal` Rank 1 `[sp=2050]`** (`00:24.10`, `04:00.59` — 47.5 healing each!), and **`2` zero-value `Dispel Magic [sp=988]` casts** (`01:51.23`, `02:41.82` → `0` dispels).
   - **Fix:** Remove `Lesser Heal [sp=2050]` from your healing bars immediately, use `Inner Focus` + `Burst of Knowledge` on CD (starting `<00:30`), keep `Prayer of Mending` bouncing on CD without `6–10s` idle gaps, check debuff type before pressing `Dispel Magic`, and swap BACK to `Well Fed [sp=1249520]` immediately after F43 before pulling F44 Nythus!

10. **Clean Up `Inner Focus [sp=14751]` Discipline & Stop Holding It Over a Minute:**
    - **Evidence:** You missed `Inner Focus` completely on **F7** (`73.7s`) and **F43** (`251.9s`), held it until `01:18.62` (F14), `01:19.95` (F20), `00:56.46` (F24), and `01:00.74` (F41), and consumed it on `Mind Flay` at **F1 `00:06.20`** and **F44 `03:07.52`** (plus `SW:P` on F40 trash).
    - **Fix:** Macro `/cast Inner Focus` directly into your opener `Mind Blast` (or high-mana `Devouring Plague`) within the first 10 seconds of every boss, and re-fire it at `03:00` on every 3+ minute fight (`F24, F43, F44, F46`).

11. **Drop `Silence [sp=15487]` for `Early Demise [sp=1310076]` & Demand Moonkin Group Placement:**
    - **Evidence:** `Silence [sp=15487]` produced **0 interrupts all raid**, while both `#1` Shadow Priests invest in `Early Demise [sp=1310076]`. Simultaneously, you had **`0%` `Moonkin Aura [sp=24907]`** on **8 of 13 bosses** (F1, F7, F9, F20, F27, F30, F36, F44) and stood in the Warrior/Shaman melee group on F44 Nythus logging **31 melee swings + 6 Windfury procs**!
    - **Fix:** Move `1/1 Silence` → `1/2 Early Demise` (or copy Jroo Xd's `16/0/35` with `2/2 Early Demise` + `5/5 Mental Strength`), ask the Raid Lead for permanent Moonkin group placement alongside Shadowform Oz, and stay at ranged distance on F44 Nythus (zero melee auto-attacks!).

12. **Eliminate Trash AFK Gaps, Late Pulls & Zero-Cast Pulls (`301.7s` Pure Idle Across 25 Pulls):**
    - **Evidence:** **5 zero-cast trash pulls** (`F10`, `F15`, `F29`, `F33`, `F35`), egregious pull delays on **F6 (`+22.71s`, `249.7 DPS`)**, **F3 (`+10.35s`, `97.3 DPS`)**, **F28 (`+7.26s`, plus `Levitate` at `00:54.99` after 10.2s idle)**, **F37 (`+6.21s`)**, **F38 (`+5.27s`)**, **45.4s idle on F22**, and **0 `SW:D` casts** across `F37`, `F39`, and `F40`. Also let `Inner Fire [sp=10952]` drop to `29–53%` on F7/F14/F41/F46.
    - **Fix:** Move with the tanks between packs, refresh `Inner Fire` between pulls, tag fast/small pulls (`F10, F15, F29, F33, F35`) instantly with `SW:P` + `SW:D` instead of starting a `1.5s` Mind Blast at `00:03.11` as the mob dies, and carry `SW:D` + full 3-tick Mind Flays through every pack (`431.3` trash DPS should easily clear `600+`).