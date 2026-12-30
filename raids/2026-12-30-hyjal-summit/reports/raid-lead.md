# Raid Leader — Hyjal Summit (13/13) Full Pace, Route, Mechanics & Roster Forensic Review

> **Report Audited:** `zaw8bdDGL9qJThPH` — Hyjal Summit (Zone 3002, 20-Man, Classic+ Forever, 2026-12-30)  
> **Clear Summary:** `1:33:34` (`5,613.86s`) | `13/13` Bosses (`0` Wipes) | `25` Trash Pulls (`>=2s`) | `18` Deaths | `62.4` Avg iLvl (`F1`) → `62.6` (`F46`)  
> **Benchmarks:** `#1 not a good look` (`ngd74CDyvwWbJZfF`, `46:24`) | `#2 Ashes` (`xq34jJBF7dfR9tTr`, `47:04`) | `#3 RATS` (`xHaLQ87YZVWPqRBJ`, `49:53`) | `#10 Hoagie Haven Heroes - A` (`c7hHG3XBkMtmDNyW`, `1:01:46`)

---

## Section 1: Executive Scorecard — Clock Decomposition & All 13 Hyjal Bosses + All Trash

### 1A. Exact Hyjal Clock Decomposition vs Top-10 & World `#1–#3` Speed Benchmarks

| Metric | **Our Raid** (`zaw8bdDGL9qJThPH`) | **`#10` Hoagie Haven Heroes - A** (`c7hHG3XBkMtmDNyW`) | **Gap vs `#10`** (% of Gap) | **`#3` RATS** (`xHaLQ87YZVWPqRBJ`) | **`#2` Ashes** (`xq34jJBF7dfR9tTr`) | **`#1` not a good look** (`ngd74CDyvwWbJZfF`) | **Gap vs `#1`** (% of Gap) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Route Type** | Normal (Bandalar start) | Normal (Bandalar start) | Same route | Partial Pre-Clear | Full Pre-Clear | Full Pre-Clear | Pre-Clear diff |
| **Composition (T/H/M/R)** | `2/2–3/7–8/7–8` (`3/4` on F43!) | `2 / 4 / 6 / 8` | — | `2 / 3 / 8 / 7` | `2 / 4 / 11 / 3` | `2 / 4 / 9 / 5` | — |
| **Avg Item Level** | **`62.4`** (`62.6` F46) | `63` | `-0.6` | `62` | `62` | `62` | `+0.4` |
| **Total Wall Clock** | **`1:33:34`** (`5,613.86s`) | **`1:01:46`** (`3,706.25s`) | **`+31:48`** (`+1,907.61s`) | `49:53` (`2,993.34s`) | `47:04` (`2,823.89s`) | `46:24` (`2,783.71s`) | **`+47:10`** (`+2,830.15s`) |
| **Boss Combat (13 Kills)** | **`33:00`** (`1,979.54s` / `35.3%`) | `28:24` (`1,703.89s` / `46.0%`) | `+4:36` (`+275.65s` / `14.5%`) | `27:25` (`1,644.78s` / `54.9%`) | `30:22` (`1,821.52s` / `64.5%`) | `29:29` (`1,769.48s` / `63.6%`) | `+3:30` (`+210.06s` / `7.4%`) |
| **Trash Combat (`>=2s`)** | **`19:32`** (`1,172.42s` / `20.9%`) | `17:47` (`1,067.11s` / `28.8%`) | `+1:45` (`+105.31s` / `5.5%`) | `7:24` (`443.95s` / `14.8%`) | `3:48` (`228.04s` / `8.1%`) | `3:32` (`212.35s` / `7.6%`) | `+16:00` (`+960.07s` / `33.9%`) |
| **Trash Pulls (`>=2s`)** | **`25` pulls** | `14` pulls (`24` total) | `+11` extra micro-pulls | `10` pulls | `1` pull (`Stone Giant`) | `2` pulls (`Stone Giant`, `Huntress`) | `+23` pulls |
| **IDLE Downtime** | **`41:02`** (`2,461.90s` / **`43.9%`**) | **`15:35`** (`935.25s` / `25.2%`) | **`+25:27` (`+1,526.65s` / `80.0%`!)** | `15:05` (`904.61s` / `30.2%`) | `12:54` (`774.32s` / `27.4%`) | `13:22` (`801.87s` / `28.8%`) | **`+27:40` (`+1,660.02s` / `58.7%`!)** |
| **Total Enemy Damage Taken** | `34.21m` (`10,852` DTPS) | `33.36m` (`12,037` DTPS) | `+0.85m` (`+2.5%`) | `26.98m` (`12,915` DTPS) | `24.51m` (`11,958` DTPS) | `25.30m` (`12,764` DTPS) | `+8.91m` (`+35.2%`) |
| **Raid Deaths** | **`18`** (`0` wipes) | `8` (`0` wipes) | `+10` deaths | `15` (`0` wipes) | `10` (`0` wipes) | `11` (`0` wipes) | `+7` deaths |

**Headline Forensic Truth:**
1. **80.0% of our entire Top-10 gap is PURE OUT-OF-COMBAT IDLE.** `#10 Hoagie Haven Heroes - A` (`1:01:46`) ran the **same normal Bandalar-first route** and killed almost identical total enemy HP (`33.36m` vs our `34.21m`). Cutting ONLY our idle time from `41:02` down to `#10`'s `15:35` (`-25:27`) drops our clear to **`1:08:07`** (immediately passing `#22–#25` on the server with **zero** extra DPS!).
2. **Pre-Boss-1 Trash Pre-Clear Route Exposed (`#1` / `#2` / `#3`):** `#1 not a good look` (`ngd74CDyvwWbJZfF`) started their WCL speedrun timer **61.9 minutes into the raid log** (`start=3,715,093ms`), and `#2 Ashes` (`xq34jJBF7dfR9tTr`) started **38.3 minutes into their log** (`start=2,300,310ms`). Both guilds pre-cleared almost all Hyjal trash BEFORE engaging Boss #1 (`Old Gloomlurker`), then ran an identical pre-clear boss circuit:
   - **`#1 not a good look` (`46:24`):** `Old Gloomlurker` → `Gharalis` → single `Stone Giant` pack (`198.2s`) → `Kathris` → `Bandalar` → `Priestess` → `Ala'ro` → `Tracker` → `Decay` → `Battalion` → `Huntress` (`13.5s`) → `Sylvestris` → `Council` → `Nythus` → `Wild King`.
   - **`#2 Ashes` (`47:04`):** `Old Gloomlurker` → `Gharalis` → single `Stone Giant` pack (`227.6s`) → `Kathris` → `Bandalar` → `Decay` → `Battalion` → `Sylvestris` → `Priestess` → `Ala'ro` → `Tracker` → `Council` → `Nythus` → `Wild King`.
   - That pre-clear deletes **`8.9m–9.7m`** of trash HP (`15:44–16:00` of trash combat!) from the official WCL speedrun clock. Even `#3 RATS` (`49:53`, starting on `Bandalar`) trimmed `7.23m` of trash (`7:24` trash combat vs our `19:32`).

---

### 1B. All 13 Hyjal Bosses + ALL_TRASH_COMBINED Executive Scorecard

| Fight | Encounter | Our Time | Raid DPS | Raid HPS | Deaths | `#10` Time (Delta) | `#3` Time | `#2` Time | `#1` Time (Delta) | Forensic Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar, Summit Guardian | **`116.5s`** | `16,357` | `2,031` | `0` | `114.3s` (`+2.2s`) | `104.6s` | `125.1s` | `119.9s` (**`-3.4s`**) | **BEAT `#1` & `#2`!** Elite opener despite 0 CoR & missing Battle Shout |
| **F7** | Ancient of Decay | **`73.7s`** | `13,937` | `2,212` | `0` | `70.8s` (`+2.9s`) | `64.3s` | `77.3s` | `75.0s` (**`-1.2s`**) | **BEAT `#1` & `#2`!** Even after triple-overlapping BB in first `13.6s` |
| **F9** | Time-Lost Battalion | **`149.3s`** | `10,698` | `1,597` | **`3`** | `162.3s` (**`-13.0s`**) | `219.5s` | `154.7s` | `143.8s` (`+5.4s`) | **BEAT `#10`, `#3`, `#2`!** Survived Orianna SoR double-death + Mass Totems melee death |
| **F14** | Sylvestris and Stormwraith | **`148.3s`** | `13,351` | `2,334` | `0` | `141.7s` (`+6.6s`) | `150.9s` | `160.8s` | `149.1s` (**`-0.7s`**) | **BEAT `#1`, `#2`, `#3`!** Clean 0-death kill (`15` Ruination dispels) |
| **F20** | Priestess of the Eclipse | **`95.7s`** | `12,111` | `2,480` | **`1`** | `91.5s` (`+4.2s`) | `87.2s` | `100.6s` | `90.1s` (`+5.6s`) | Fast kill, but Gondor died to un-dispelled `Lunar Mark` (`+1:13.67`) |
| **F24** | The Restoration of Ala'ro | **`224.1s`** | **`8,462`** | `2,281` | **`2`** | `157.3s` (**`+66.7s`**) | `133.0s` | `199.6s` | `155.3s` (**`+68.7s`**) | **DISASTER #2:** Double `Lunar Rage` melee deaths (`+0:59`/`+1:01`) forced 2nd `Crystallize` |
| **F27** | Tracker Stillwind | **`130.9s`** | `12,330` | `2,663` | `0` | `121.2s` (`+9.7s`) | `124.1s` | `126.4s` | `139.1s` (**`-8.2s`**) | **BEAT `#1` by `8.2s`!** Clean 0-death execution |
| **F30** | Old Gloomlurker | **`123.2s`** | `13,840` | `2,002` | `0` | `121.0s` (`+2.2s`) | `110.2s` | `120.7s` | `133.9s` (**`-10.7s`**) | **BEAT `#1` by `10.7s`!** (But wasted `95.2s` beforehand on F29 reset!) |
| **F36** | Gharalis the Abyssal | **`89.7s`** | `11,070` | `2,578` | `0` | `88.9s` (`+0.8s`) | `83.3s` | `94.1s` | `88.6s` (`+1.1s`) | Tied `#1` & `#10` (`+0.8s`); only 1 BB cast (`22.3%`) |
| **F41** | Kathris the Haunted | **`133.8s`** | `10,770` | `1,757` | `0` | `122.7s` (`+11.1s`) | `106.9s` | `132.6s` | `125.3s` (`+8.5s`) | Solid 0-death kill (`2` Shriek interrupts), `14.95%` BB, `22.4%` TClap |
| **F43** | Council of Thorns | **`251.9s`** | `11,985` | `2,994` | **`1`** | `151.4s` (**`+100.6s`**) | `120.9s` | `143.4s` | `169.3s` (**`+82.6s`**) | **DISASTER #1:** `3T/4H/13 DPS` comp! `898.1k` Treants, `2/13` Rejuv purges, `7.9%` BB, MT death |
| **F44** | Nythus the Dreambound | **`222.2s`** | `11,868` | `2,828` | **`7`** | `161.3s` (**`+60.9s`**) | `154.0s` | `172.8s` | `167.8s` (**`+54.4s`**) | **DISASTER #3:** 7-death collapse (4 Brambles, 2x `6,431` Breath MT deaths, 1 aggro 1-shot, 1 SoR) |
| **F46** | The Wild King | **`220.1s`** | `12,196` | `2,440` | **`1`** | `199.4s` (`+20.7s`) | `185.9s` | `213.3s` | `212.2s` (`+8.0s`) | Competitive pace (`12.2k` vs `#1 12.2k`!); Bam stuck in Guardian spec (`568` DPS); Oz `5,814` CL 1-shot |
| **SUM** | **ALL 13 BOSSES** | **`33:00`** (`1,979.5s`) | **`11,953`** | **`2,381`** | **`15`** | `28:24` (`+4:36`) | `27:25` | `30:22` | `29:29` (`+3:30`) | **Other 10 bosses combined = ONLY `+4.4s` behind World `#1`!!** |
| **TRASH** | **ALL_TRASH_COMBINED (25 Pulls)** | **`19:32`** (`1,172.4s`) | **`8,999`** | — | **`3`** | `17:47` (`+1:45`, 14 pulls) | `7:24` | `3:48` | `3:32` (`+16:00`) | 11 excess micro-pulls, `F22` `7.3k` DPS crawl, optional `F28` pulls, `F29` reset, `F33/34` fish deaths |

**The Boss-Time Smoking Gun:** Just **THREE bosses** (`F24 Ala'ro +66.7s`, `F43 Council +100.6s`, `F44 Nythus +60.9s`) account for **`+228.2s` (`3:48`) = 82.8%** of our entire boss deficit vs `#10`, and **`+205.7s` (`3:26`) = 97.9%** of our entire boss deficit vs World `#1`! On the other 10 bosses combined, our kill speed is literally **world-class** (`+4.4s` behind `#1 not a good look`).

---

## Section 2: Segment-by-Segment Pace, Top-15 Idle Downtime & Full 25-Pull Trash Audit

### 2A. Segment-by-Segment Hyjal Pace Table (All 13 Boss Segments)

| Seg | Segment Route | Boss Time | Trash Time | Trash Pulls | Idle Time | Segment Wall | Root-Cause Pace Diagnostic |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | `F1` Bandalar, Summit Guardian | `1:56.5` | `0:00` | `0` | `0:00` | `1:56.5` | Faster than `#1` (`-3.4s`) |
| **2** | `F1` Bandalar → `F7` Ancient of Decay | `1:13.7` | `4:27.5` | `4` (`F3–F6`) | `2:27.7` | `8:08.9` | `#10` did this in `2` pulls (`3:26.3`); our `F4` (`1:55.9`) + `F6` (`1:11.4`) bled on `Steelbark Skin` |
| **3** | `F7` Decay → `F9` Time-Lost Battalion | `2:29.3` | `0:00` | `0` | **`2:17.5`** | `4:46.8` | **RESPEC PAUSE #1:** Orianna Shadow → Holy (`137.5s` dead wait vs `#10`'s `62s`!) |
| **4** | `F9` Battalion → `F14` Sylvestris | `2:28.3` | `2:18.3` | `4` (`F10–F13`) | **`3:10.3`** | `7:56.9` | `#10` did this in **1 chained pull** (`F12`, `2:58.0`); we broke into 4 pulls + `1:33.6` pause before F14 |
| **5** | `F14` Sylvestris → `F20` Priestess | `1:35.7` | `2:51.9` | `5` (`F15–F19`) | **`4:05.6`** | `8:33.2` | `5` fragmented pulls + `Shakin Bacøn` F19 death (`0:12`) + `1:18` post-F14 & `1:20` pre-F20 idle |
| **6** | `F20` Priestess → `F24` Ala'ro | `3:44.0` | `3:24.0` | `2` (`F22–F23`) | `1:47.9` | `8:55.9` | `F22 Snow Giant` `2:39.4` trickle-pull (`7.3k` DPS!) + `F24` double `Lunar Rage` collapse (`+66.7s`) |
| **7** | `F24` Ala'ro → `F27` Tracker Stillwind | `2:10.9` | `0:51.2` | `2` (`F25–F26`) | **`3:32.4`** | `6:34.5` | **#3 WORST IDLE GAP:** `2:46.0` (`166.0s`) standing outside Tracker after `F26` (`#10` took `23.5s`!) |
| **8** | `F27` Tracker → `F30` Old Gloomlurker | `2:03.2` | `2:00.6` | `2` (`F28–F29`) | **`3:00.1`** | `7:03.9` | Optional dark-forest `F28` (`1:51.9`) + **botched `F29` pull (`8.7s`) + `1:26.5` reset wait** + Orianna respec! |
| **9** | `F30` Gloomlurker → `F36` Gharalis | `1:29.7` | `0:10.5` | `2` (`F33, F35`) | **`3:28.6`** | `5:08.8` | Swim skip failed: `Jet Lagg` + `id=0` died to `Underdusk Frenzy` (`F33`/`F34`) → `3:00.7` recovery idle! |
| **10** | `F36` Gharalis → `F41` Kathris | `2:13.8` | `3:28.6` | `4` (`F37–F40`) | **`3:30.0`** | `9:12.3` | `#10` did this in `2` pulls (`3:14.0`); we split into 4 pulls (`F37 1:35.7`) + `1:39.3` pre-Kathris idle |
| **11** | `F41` Kathris → `F43` Council of Thorns | **`4:11.9`** | `0:00` | `0` | **`6:23.9`** | **`10:35.8`** | **WORST SEGMENT IN RAID:** `6:24` respec pause (Orianna + Bam + Sammish) + `4:12` `3T/4H` Council slog! |
| **12** | `F43` Council → `F44` Nythus | **`3:42.2`** | `0:00` | `0` | **`2:41.2`** | `6:23.4` | **RESPEC PAUSE #3:** Bam Guardian→Cat + Dingyy recovery (`#10` pulled Nythus `34.3s` after Council!) |
| **13** | `F44` Nythus → `F46` The Wild King | `3:40.1` | `0:00` | `0` | **`4:36.9`** | `8:17.1` | **#2 WORST IDLE GAP:** 7-death Nythus recovery + Bam respec Cat→Guardian AGAIN (`#10` took `80.1s`!) |
| **ALL** | **Full 13/13 Hyjal Summit** | **`33:00`** | **`19:32`** | **`25`** | **`41:02`** | **`1:33:34`** | **Top 4 respec transitions alone = `16:00` (`39.0%` of all idle!)** |

---

### 2B. Top 15 Worst Out-of-Combat Idle Pauses (`32:29` = `79.2%` of All `41:02` Downtime!)

| Rank | Gap Duration | Raid Clock Window | After Fight → Before Fight | Verified Forensic Cause | Benchmark Target (`#10` / `#1`) |
| :-: | :---: | :---: | :--- | :--- | :---: |
| **#1** | **`6:23.9`** (`383.9s`) | `1:08:18 → 1:14:42` | `F41` Kathris → `F43` Council of Thorns | **Triple role shuffle:** `Orianna` Shadow→Holy, `Archdruid Bam` Cat (`8/33/10`)→Guardian (`0/41/10`), `Sammish` gear/healing assignment + travel & loot | `#10` `1:49` (`109.6s`) |
| **#2** | **`4:36.9`** (`276.9s`) | `1:25:17 → 1:29:54` | `F44` Nythus → `F46` The Wild King | **7-death Nythus mass-rez + rebuff + Bam respec #2** (Cat→Guardian `0/41/10` AGAIN!) | `#10` `1:20` (`80.1s`) / `#1` `1:30` |
| **#3** | **`2:46.0`** (`166.0s`) | `0:41:56 → 0:44:42` | `F26` Snow Giant → `F27` Tracker Stillwind | Pure pre-boss loitering / loot / buff stall right outside Tracker's camp (0 deaths in F25–F26!) | `#10` `0:24` (`23.5s`) |
| **#4** | **`2:41.2`** (`161.2s`) | `1:18:53 → 1:21:35` | `F43` Council → `F44` Nythus | **Bam respec #3** (Guardian→Cat `8/33/10`) + `Dingyy Il` F43 death rez/rebuff + loot | `#10` `0:34` (`34.3s`) / `#1` `0:33` |
| **#5** | **`2:17.5`** (`137.5s`) | `0:10:05 → 0:12:23` | `F7` Ancient of Decay → `F9` Battalion | **Orianna respec #1** (Shadow `15/3/33` → Holy `20/31/0`) + gear swap + drink/rebuff | `#10` `1:02` (`62.3s`) / `#1` `1:06` |
| **#6** | **`1:45.5`** (`105.5s`) | `0:55:17 → 0:57:03` | `F33` Underdusk Frenzy → `F35` Underdusk Frenzy | Failed water swim skip: `Jet Lagg` (`F33`) & `id=0` (`F34`) chewed by fish → rez/corpse wait | `#10` killed fish in `48.2s`, `0` deaths |
| **#7** | **`1:39.3`** (`99.3s`) | `1:04:24 → 1:06:04` | `F40` Druid of the Claw → `F41` Kathris | Pre-boss stall / loot / mana break after clean 0-death trash | `#10` `0:29` (`29.0s`) |
| **#8** | **`1:33.6`** (`93.6s`) | `0:18:47 → 0:20:21` | `F13` Druid of the Claw → `F14` Sylvestris | Pre-boss stall / positioning talk after clean 0-death trash | `#10` `0:19` (`19.3s`) |
| **#9** | **`1:26.5`** (`86.5s`) | `0:50:27 → 0:51:53` | `F29` Old Gloomlurker → `F30` Old Gloomlurker | **Botched `F29` `8.72s` reset recovery** (`Eg Bert`, `Dis Enchanting`, `Lockbron`, `Dingyy` engaged while raid/Orianna still transitioning!) | `0:00` (avoidable reset) |
| **#10** | **`1:19.8`** (`79.8s`) | `0:28:27 → 0:29:46` | `F19` Elder Frostsaber → `F20` Priestess | Rez + rebuff `Shakin Bacøn` (died `+0:12.08` in F19) + positioning wait | `#10` `0:18` (`18.5s`) |
| **#11** | **`1:18.1`** (`78.1s`) | `0:22:49 → 0:24:07` | `F14` Sylvestris → `F15` Starsong/Sendariel | Post-boss loot & travel stall (0 deaths on Sylvestris) | `#10` `0:59` (`59.3s`) |
| **#12** | **`1:15.2`** (`75.2s`) | `0:53:56 → 0:55:12` | `F30` Old Gloomlurker → `F33` Underdusk Frenzy | Post-Gloomlurker loot & hesitation before water jump | `#10` `0:31` (`30.7s`) |
| **#13** | **`1:14.9`** (`74.9s`) | `0:46:53 → 0:48:07` | `F27` Tracker Stillwind → `F28` Trash | **Orianna respec #2** (Holy → Shadow `15/3/33`) + post-Tracker loot | `#10` `0:35` |
| **#14** | **`1:06.9`** (`66.9s`) | `0:07:45 → 0:08:52` | `F6` Druid of the Claw → `F7` Decay | Pre-boss stall / mana break outside Decay (0 deaths) | `#10` `0:10` (`10.3s`) |
| **#15** | **`1:04.1`** (`64.1s`) | `0:35:30 → 0:36:34` | `F23` Stone Giant → `F24` Ala'ro | Pre-boss stall / Ala'ro setup (0 deaths on F22–F23) | `#10` `0:40` (`40.4s`) |

**Key Idle Math:** Even if we NEVER pre-clear trash, simply **eliminating the 4 mid-raid respec pauses (`16:00` → `~3:00` normal travel = `-13:00`)**, **eliminating the `F29` reset (`-1:35`)**, **killing `Underdusk Frenzy` cleanly instead of dying (`-1:45`)**, and **trimming the remaining 10 clean pre-boss stalls to `#10`'s 25–35s cadence (`-9:00`)** immediately cuts **`25:20` of pure idle time**!

---

### 2C. Enemy HP Diff by Enemy Type (`Ours` vs `#10`, `#3`, `#2`, `#1`) & Slow Trash Pull Forensics

| Enemy Type | Class | **Ours** | **`#10` HHH-A** (Diff vs Ours) | **`#3` RATS** | **`#2` Ashes** | **`#1` nagl** | Routing / Execution Finding |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Treant** (Bandalar + Council) | Add | **`1,301,271`** | `403,487` (**`+897,784`**) | `257,085` | `339,416` | `899,705` | **`898.1k` wasted on `F43` Council Treants alone** (`7` Force of Nature waves!) |
| **Druid of the Claw** | Trash | `1,811,208` | `1,789,047` (`+22,161`) | `527,300` | `517,387` | `511,571` | Normal route parity (`#1/#2` pre-cleared `~1.3m`!) |
| **Blackthorne Ranger** | Trash | `1,329,415` | `1,564,225` (`-234,810`) | `545,954` | `157,213` | `155,986` | We skipped 1 Ranger pack (`#1/#2` pre-cleared `~1.2m`) |
| **Rotting Keeper** | Trash | **`1,080,353`** | `925,151` (**`+155,202`**) | `0` | `0` | `0` | Extra keeper pulled in `F4`/`F6`; `100%` pre-cleared by `#1–#3` |
| **Mistborn Ravager** | Trash | **`457,882`** | `297,441` (**`+160,441`**) | `0` | `0` | `0` | Over-pulled `~50%` extra dark-forest pack in `F28` |
| **Spectral Mauler** | Trash | **`209,219`** | `11,971` (**`+197,248`**) | `0` | `0` | `0` | **SKIPPABLE PACK!** Pulled in `F28` (`4x` AoE fear `Terrifying Howl [8715]`) |
| **Sunless Atrocity** | Trash | **`127,704`** | **`0`** (**`+127,704`**) | `0` | `0` | `0` | **100% SKIPPABLE PACK!** Pulled in `F28`, killed by ZERO Top-10 guilds! |
| **Druid of the Talon** | Trash/Add | `409,307` | `336,353` (`+72,954`) | `236,562` | `376,706` | `336,545` | Extra Talon spawns on slow `F24 Ala'ro` + `F37` |
| **Frostsaber + Elder Frostsaber** | Trash | `995,515` | `936,069` (`+59,446`) | `644,493` | `0` | `0` | `100%` pre-cleared by `#1/#2` |
| **Stone Giant** | Trash | `764,878` | `764,169` (`+709`) | `509,896` | `254,358` | `254,956` | `#1/#2` kill ONLY the 1 mandatory Undergrove pack (`255k`) inside the timer |
| **Snow Giant / Steelbark / Shardtooth / Matriarch** | Trash | `896,363` | `895,148` (`+1,215`) | `419,947` | `0` | `0` | `100%` pre-cleared by `#1/#2` |
| **Underdusk Frenzy** | Trash | **`0`** | `389,999` (`-389,999`) | `0` | `0` | `0` | `#10` AoE'd them in `48.2s` (`0` deaths); we ran past & fed **2 deaths + `3:01` recovery**! |
| **TOTAL NON-BOSS (TRASH + ADDS)** | All | **`13,695,861`** | `12,571,239` (**`+1,124,622`**) | `6,460,424` | `3,994,139` | `4,804,422` | **`+1.12m` extra HP vs `#10`** (`898k` Council Treants + `~485k` optional F28 packs!) |

#### Deep Forensics on Our 7 Slowest / Sloppiest Trash Pulls

| Pull | Name | Dur | Raid DPS | Enemy HP | Forensic Root Cause & Exact Cast / Buff Evidence |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`F22`** | Snow Giant | **`2:39.4`** (`159.4s`) | **`7,278`** | `1.16m` | **Worst trickle-pull of the night.** Every mob type was only active `10%–20%` of the pull (`Snow Giant 9.95%`, `Stone Giant 17.29%`, `Frostsaber 19.34%`, `Ranger 20.21%`) with **5 massive dead gaps** inside combat (`22.63s`, `15.36s`, `12.55s`, `11.64s`, `20.25s` = **`82.4s`** of low-density dragging!). `Blackthorne Rangers` fired `32` `Rain of Arrows [1323243]` and `22` `Shoot` casts; `Priestess of the Moon` got `2` `Renew [1289450]` casts off (`911` heal). |
| **`F4`** | Druid of the Claw | **`1:55.9`** (`115.9s`) | `9,307` | `1.08m` | **Heavy mitigation + weak interrupts.** `Steelbark Ancient` held `Steelbark Skin` for **`68.88%`** (`79.85s`), mitigating **`63.42%`** of all incoming damage (`19.42%` pull-wide mitigation!). `Rotting Keepers` began `17` `Wrath [1289530]` casts and completed **`14`** (only 3 interrupted: `Mass Totems`, `Barn Pew`, `Gondor`), while `Druids of the Claw` stacked `5x` `Bear Form [1289546]` + `5x` `Roar [1289610]` (`43.8%` / `40.7%` uptime). |
| **`F28`** | Starsong / Sendariel (Dark Forest) | **`1:51.9`** (`111.9s`) | **`7,692`** | `860.7k` | **100% avoidable route error + AoE fear chaos.** Pulled optional `Sunless Atrocity` (`127.7k`, `2x` `Ferocious Rush [1293940]`), `Spectral Mauler` (`209.2k`, **`4x` `Terrifying Howl [8715]` AoE fears** with `0` Tremor Totems!), and extra `Mistborn Ravager` (`457.9k`, `10x` `Mistrot [1293928]`). Worse: **`Doubt Cleanfuse` dealt `0` damage for the entire `1:52` pull!** |
| **`F37`** | Ancient Protector | **`1:35.7`** (`95.7s`) | `8,378` | `801.4k` | **Low cleave density + 17s tail cleanup.** Last enemy cast was at `+78.78s`, followed by `16.9s` chasing a stray mob. `Druids of the Talon` completed **`8/9` `Wrath [1331071]`** casts, `Priestess` cast `3x` `Renew [1289450]` (`2,278` heal, `11.0%` uptime), and `Rangers` cast `15x` `Rain of Arrows`. |
| **`F19`** | Elder Frostsaber | **`1:23.8`** (`83.8s`) | `10,269` | `861.0k` | **Lethal aggro/burst death.** `Shakin Bacøn` died at `+0:12.08` (`Cleave 1,572` + `3x Glaive 1,701` + `2x Melee 3,765` = `7,038` dmg in `2.34s`, `0` heals!). `Huntresses` threw `22x` `Glaive [1289449]` + `Rangers` fired `13x` `Rain of Arrows`, forcing a `79.8s` post-pull rez pause. |
| **`F6`** | Druid of the Claw | **`1:11.4`** (`71.4s`) | `9,318` | `665.4k` | Repeat of `F4`: `Steelbark Skin` up **`61.68%`** (`50.57%` damage mitigated on Ancient), `Rotting Keepers` completed **`8/11` `Wrath`** casts (`2` interrupted), `Druids` popped `3x` `Bear Form` + `3x` `Roar`. |
| **`F29`** | Old Gloomlurker | **`0:08.7`** (`8.72s`) | `112` | `972` | **Botched reset costing `95.2s` (`1:35`)!** `Dis Enchanting` (`+0.40s`), `Eg Bert` (`+1.07s`), `Lockbron` (`+1.90s`), `Dingyy` (`+2.08s`), `Pikz`/`Mega Pìnt` engaged `18.7s` after `F28` while `Orianna` was still transitioning (`+7.20s` PW:S). Boss evaded after `8.72s` (`972` dmg), wasting `Amplify Curse` CDs and an **`86.51s`** idle reset wait. |

**Trash Participation Call-Outs (25 Pulls):**
- **`Doubt Cleanfuse` (Arcane Mage):** **`347` trash DPS** — **DEAD LAST among all 15 DPS** (even below both tanks: `Eg Bert 384`, `Dingyy Il 376`!), logging **`0` damage on 4 live trash pulls** (`F16 17.1s`, `F17 28.9s`, `F18 30.4s`, and the entire **`F28 111.9s`** pull = **`3:08` of live trash AFK!**).
- **`Shakin Bacøn` (Ret Paladin):** **`0` damage on 4 live trash pulls** (`F5 25.7s`, `F10 3.2s`, `F17 28.9s`, `F18 30.4s` = `88.2s` missed trash; `464` trash DPS vs mirror `Claude Pal`'s `586`!).
- **`Pikz Xo` (Subtlety Rogue):** #1 Boss DPS (`950`), yet only **`412` trash DPS** (`13th/15` DPS, below `Sammish Goodtouch` `431`!) and `0` damage on `F16` (`17.1s`).

---

## Section 3: Complete 18-Death Forensics, Slow-Boss Autopsies, Raid Accountability & Roster Strategy

### 3A. Complete 18-Death Root-Cause Forensics Table

| # | Fight | Fight Time | Player | Killing Blow (`sp=`) & Killer | Exact Pre-Death Recap Evidence (`WCL Recap`) | Root Cause & Avoidable Verdict |
| :-: | :--- | :---: | :--- | :--- | :--- | :--- |
| **1** | `F9` Battalion | `+0:27.94` | **Orianna Heals** | `Melee [1]` (`Basaltus`) | `5x Fel Kindling` (`-15.5s..-11.5s`), `Huntress Glaive 958` (`-4.80s`), `Huntress Melee 865` (`-3.11s`, `1,198` abs), then **`Basaltus Melee 4,843`** (`710` ok) at `4,267/6,017` HP (`0` direct heals!). | **Tank pickup / healer positioning (AVOIDABLE):** Basaltus loose on healer at `0:27` + zero self-heal/Fade/Inner Focus. |
| **2** | `F9` Battalion | `+0:42.95` *(logged `+0:27.94`)* | **Orianna Heals** | `Spirit of Redemption` expiry | Logged duplicate death `15.01s` (`ts 1,254,551` vs `1,239,537`) after Death #1 when **Spirit of Redemption** expired (`Prayer of Spirit` uptime `18.70%` = `27.92s`). | **Mechanical artifact of Death #1** (counts as 1 real death, logged as 2 by WCL). |
| **3** | `F9` Battalion | `+1:42.03` | **Mass Totems** | `Melee [1]` (`Vaelorian`) | `Phasic Rend [1294938] 1,230` (`-2.20s`), `Vaelorian Melee 2,824` (`-1.24s`), `Vaelorian Melee 2,689` (`279` ok, `-0.00s`). Only `342` `Regrowth` + `96` VE ticks in `2.2s`. | **Aggro / cleave pickup fail (AVOIDABLE):** Enh Shaman tanked 2 straight boss swings (`5,792` melee dmg) after Orianna was dead. |
| **4** | `F19` Elder Frostsaber | `+0:12.08` | **Shakin Bacøn** | `Melee [1]` (`Elder Frostsaber`) | `Cleave [19632] 1,572` (`-2.34s`), `3x Huntress Glaive` (`593+600+508=1,701`, `-0.94s..-0.85s`), `2x Melee` (`2,634 + 819 [312 ok]`, `-0.01s`). **ZERO heals in `2.34s`.** | **Frontal cleave + early threat (AVOIDABLE):** Stood in front of Elder Frostsaber (`Cleave`) & ripped aggro 12s into pull without Bubble/BoP. |
| **5** | `F20` Priestess | `+1:13.67` | **Gondor Gondor** | `Lunar Mark [1271351]` (`Anara Chillwind`) | Ate **22 damage ticks in 20s** including **8 consecutive `Lunar Mark` ticks (`~700/s`)** + `2x Lunar Cascade` (`1,415` at `-4.46s`, `1,504` at `-1.47s`). **ZERO dispels** on Gondor (`Arabella 9`, `Eg Bert 2`, `Shakin 1` dispelled others, `Orianna 0`!). | **Dispel failure (100% AVOIDABLE):** `Lunar Mark` ticked un-dispelled for `>7s` (`>5,600` dmg) while `Orianna` cast `0` dispels on `F20`! |
| **6** | `F24` Ala'ro | `+0:59.38` | **Claude Pal** | `Lunar Rage [1306811]` (`Huntress Sylandris`) | Full HP `6,226/6,226` at `-2.05s` → **`2,454` (`-2.04s`) → `2,387` (`-1.04s`) → `1,385 [1,085 ok]` (`-0.04s`)** = `7,311` dmg in `2.00s` (`0` heals, **no Divine Shield!**). | **Mechanic greed (100% AVOIDABLE):** Stayed in melee on `Huntress Sylandris` during `Lunar Rage` (`+46.34s..+61.34s`) with Bubble unused! |
| **7** | `F24` Ala'ro | `+1:01.38` | **Mega Pìnt** | `Lunar Rage [1306811]` (`Huntress Sylandris`) | `6,357/6,448` HP at `-2.05s` → **`2,393` (`-2.04s`) → `2,392` (`-1.02s`) → `1,572 [817 ok]` (`-0.02s`)** = `7,174` dmg in `2.02s` (`0` heals, no Vanish/Evasion/disengage!). | **Mechanic greed (100% AVOIDABLE):** Identical death `2.00s` after Claude on the final tick of `Lunar Rage`; cost us `2` melee DPS for `2:44`! |
| **8** | `F33` Underdusk Frenzy | `+0:05.43` | **Jet Lagg** | `Melee [1]` (`Underdusk Frenzy`) | Swam into Frenzy pack: **12 melee hits (`619–1,332` each)** in `5.43s` (`NS + Regrowth 1,890` at `-1.30s` wasn't enough). | **Sloppy swim skip (100% AVOIDABLE):** Raid tried to run past instead of stacking & AoEing the fish cleanly (`#10` killed them in `48.2s`, `0` deaths). |
| **9** | `F34` Underdusk Frenzy | `+55:27.91` *(raid clock)* | **Unattributed actor (`id=0`, `3,948` max HP)** | `Melee [1]` (`Underdusk Frenzy`) | `10.83s` after `F33` (`378ms` after `Archdruid Bam` cast `Aquatic Form`), ate `3x Melee` (`771 + 774 + 658 [63 ok]`) in `0.53s` from `1,432/3,948` HP. | **Same sloppy swim skip (100% AVOIDABLE):** Follow-up fish death in water; `F33`+`F34` triggered `1:45.5` dead recovery idle. |
| **10** | `F43` Council | `+3:26.87` | **Dingyy Il** *(MT)* | `Melee [1]` (`Baelin Ashleaf`) | Took `Baelin Melee 2,815` (`-3.95s`) dropping to `5,529/10,689`; only `Rejuv 344` + `PoM 843` in `3.95s` (zero direct heals from 4 healers!); then **`Maul [1289144] 4,514` (`-0.48s`) + `Melee 1,714 [2,013 ok]` (`-0.02s`)** = **`8,241` burst in `0.46s`!** | **4-healer tunnel vision + slow kill (AVOIDABLE):** MT sat at `52–60%` HP for `3.5s` with **4 healers** (`Arabella`, `Jet Lagg`, `Orianna`, `Sammish`) and zero direct tank heal landed! |
| **11** | `F44` Nythus | `+0:36.20` | **Dingyy Il** *(MT)* | `Crushing Brambles [1271000]` (`Nythus`) | `9,120/10,689` → `Crushing Brambles 1,733` (`-1.53s`) → `Renew 475` (`-1.18s`, `7,862` HP) → **`Breath of Decay [1315237] 6,431`** (`-0.59s`, `1,431` HP) → `Rootbound Agony 355` (`-0.20s`) → `Crushing Brambles 1,076 [1,306 ok]` (`-0.01s`). | **MT spike + zero Shield Wall/top-off (AVOIDABLE):** `8,815` burst inside `1.52s` (`Breath` + `Brambles`) while MT wasn't topped to `10.7k` or covered by defensive CD. |
| **12** | `F44` Nythus | `+0:40.68` | **Claude Pal** | `Crushing Brambles [1271000]` (`Nythus`) | Ate **4+ consecutive `Crushing Brambles` ticks (`1,203` every `1.5s`)** (`-4.50s, -3.01s, -1.50s, +0.00s`) + `2x Rootbound Agony` with only HoTs (`Renew`/`Wild Growth`), **0 direct heals & no Divine Shield!** | **Bramble swap fail + healer neglect (100% AVOIDABLE):** Raid failed to kill the `Crushing Bramble` add fast AND no direct heal / Bubble used. |
| **13** | `F44` Nythus | `+0:57.37` | **Mega Pìnt** | `Melee [1]` (`Nythus`) | `5,775/6,448` HP → **1-shot by `Nythus Melee 5,775 [895 ok]` (`6,670` hit)** `21.2s` after MT Death #11! | **Post-MT-death threat chaos (AVOIDABLE):** Rogue pulled aggro / stood in cleave zone while tanks recovered from Death #11 (no Vanish/Feint!). |
| **14** | `F44` Nythus | `+2:02.01` | **Dingyy Il** *(MT, #2)* | `Rootbound Agony [1270260]` (`Nythus`) | Post-battle-rez unbuffed max HP (`8,679` vs `10,689`), sitting at **`6,672/8,679` HP** (`0` direct heals in `5.3s`, only `Regrowth`/`Rejuv` HoTs!) → **`Breath of Decay 6,431`** (`-0.11s`, `241` HP) → `Rootbound Agony 241 [8 ok]` (`-0.01s`). | **Tank healing fail (100% AVOIDABLE):** Letting an `8.7k` HP MT sit at `6,672` HP into a `6,431` `Breath of Decay` is an instant math death! |
| **15** | `F44` Nythus | `+2:21.29` | **Mass Totems** | `Crushing Brambles [1271000]` (`Nythus`) | Ate **4+ `Crushing Brambles` ticks (`1,203` every `1.5s`)**; received only 1 `Flash Heal 1,304` (`-4.01s`) then died at `-0.02s` (`1,120 [83 ok]`). | **Bramble swap fail (100% AVOIDABLE):** `Crushing Bramble` stayed alive `>6s` killing Enh Shaman. |
| **16** | `F44` Nythus | `+2:22.77` | **Doubt Cleanfuse** | `Crushing Brambles [1271000]` (`Nythus`) | Ate **SIX consecutive `Crushing Brambles` ticks (`1,203` every `1.5s` over `7.51s` = `7,218` dmg!!)** (`-7.51s, -6.00s, -4.50s, -3.00s, -1.50s, 0.00s`); only 1 `Regrowth 2,027` (`-3.58s`), **no Ice Block!** | **Catastrophic Bramble DPS swap fail (100% AVOIDABLE):** A rooted caster sat in Brambles for **`7.51` full seconds** — DPS never swapped to kill the add! |
| **17** | `F44` Nythus | `+3:31.27` | **Orianna Heals** | `None` *(Spirit of Redemption expiry)* | Last cast `+194.86s`, `Emerald Lightning [1296416]` hit at `+195.00s`, `Prayer of Spirit` dropped at **`+196.23s`** (`88.30%` of `222.24s`), logged `death` **`15.04s` later** at `+211.27s` (`+3:31.27`) with `KB: None`. | **Spirit of Redemption expiry** `15.0s` after lethal hit during `+3:15` `Emerald Lightning` + `Breath` overlap. |
| **18** | `F46` The Wild King | `+3:20.36` | **Shadowform Oz** | `Chain Lightning [1269904]` (`Valdrus`) | `4,804/4,927` HP (97.5% full HP!) → **100-to-0 1-SHOT by `Chain Lightning 4,804 [1,010 ok]` (`5,814` total dmg!!)** at `+200.34s` during Wild Form (`6th` CL cast). | **Ranged stacking fail (100% AVOIDABLE):** Stacked ranged let `Chain Lightning` bounce-scale to `5,814` and delete a 97.5%-HP caster! |

---

### 3B. Deep Autopsies of Our 3 Slowest Bosses (`+3:48` vs `#10`, `+3:26` vs `#1`)

1. **`F43 Council of Thorns` — `251.9s` vs `#10` `151.4s` (`+100.6s`) / `#2` `143.4s` (`+108.5s`) / `#3` `120.9s` (`+131.0s`):**
   - **Self-Inflicted `3T / 4H / 13 DPS` Comp Disaster:** We pulled Council with **3 Tanks** (`Dingyy Il` + `Eg Bert` + `Archdruid Bam` respecced Guardian Bear `0/41/10`, dropping from `850–975` Cat DPS to `466.6` DPS!) **AND 4 Healers** (`Arabella`, `Jet Lagg`, `Orianna` respecced Holy, AND **`Sammish Goodtouch` healing in Shadow `14/3/34` spec** for `0.0` DPS, `433.9` HPS, `8` cancelled casts, and `120.94s` of dead gaps `>2.5s`!). **ZERO Top-25 guilds run `3T/4H`!**
   - **Compounding Mechanical Snowball:** With only 13 DPS, we dealt **`3.02m` total damage** (`11,985` DPS) vs `#2 Ashes`'s **`2.13m`** (`14,865` DPS) — dumping **`898,068` damage (`29.70%` of the entire fight!) into `Treant`s** across **7 `Force of Nature [1281765]` waves**! Worse, `Elder Sendariel` kept **`Barkskin [1289128]` up `95.66%`** (`241.0s`, mitigating `20.4%–27.7%` across all 4 bosses!), `Mave Whisperwind` cast **`Rejuvenation [1280564]` 13 times (`62.98%` uptime)** and our raid ONLY **purged `2/13` (`15.4%`)**, `Blackhand's Breadth [1318944]` sat at **`7.94%`** (1 cast in `4:12`!), and despite **4 healers**, MT `Dingyy Il` still died at `+3:26.87` with zero direct heals for `3.95s`! (Credit: our interrupt team went **`11/11` on `Tranquility [1280634]`**!)
2. **`F24 The Restoration of Ala'ro` — `224.1s` vs `#10` `157.3s` (`+66.7s`) / `#1` `155.3s` (`+68.7s`) / `#3` `133.0s` (`+91.1s`):**
   - `Huntress Sylandris` triggered `Lunar Rage [1306794]` at `+46.34s` (15s duration). `Claude Pal` (`+59.38s`) and `Mega Pìnt` (`+61.38s`) both stayed in melee without Bubble/defensives and got deleted in `2.0s` (`7.3k` / `7.2k` dmg). Losing 2 melee DPS at `1:00` cratered raid DPS to **`8,462`** (vs `#1` `11,188`) and pushed `Elder Minderel` through **TWO `Crystallize [1293889]` phases** (`+145.49s` and `+186.84s` — `#3 RATS` killed Ala'ro in `133.0s` before even the *first* Crystallize, and `#1` killed it before the *second*!). Meanwhile `Demoralizing Shout` collapsed to **`2.35%`**, `Sunder Armor` to `79.6%`, `Fire Vulnerability` to `73.3%`, `Judgement of Wisdom` to `67.0%`, and `Druids of the Talon` landed `8` `Debilitate [1307882]` casts (`26.9%` uptime).
3. **`F44 Nythus the Dreambound` — `222.2s` vs `#10` `161.3s` (`+60.9s`) / `#1` `167.8s` (`+54.4s`):**
   - Total HP required was virtually identical (`2.64m` vs `#1` `2.58m`). The entire `+54s–61s` loss came from our **7-death collapse** dropping raid DPS to `11,868` vs `#1` `15,392` (`-3,524` DPS!). Root causes: (a) **slow `Crushing Bramble` target swaps** (`241.6k` dmg vs `#1` `185.9k` -> killed `Claude`, `Mass Totems`, `Doubt Cleanfuse` after `6–7.5s` of unanswered `1,203` ticks!), and (b) **MT `Dingyy Il` dying twice** to `6,431` `Breath of Decay [1315237]` hits while below safe HP (`7,862` into Bramble+Breath at `+0:36.20`; `6,672/8,679` unbuffed at `+2:02.01`).

---

### 3C. Raid-Wide Buff, Debuff, Interrupt, Dispel, Consumable & Enchant Accountability Audit

#### 1. Raid Debuffs vs World `#1` & `#2` (13-Boss Averages)

| Raid Debuff (`sp=`) | **Our Raid (`n/13` avg)** | **`#1` not a good look** | **`#2` Ashes** | Brutally Honest Raid Lead Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **`Curse of Recklessness`** | **`0/13 (0.00%)`** | **`13/13 (94.91%)`** | `0/13 (0.00%)` | **UNACCEPTABLE MISS!** We brought **2 Affliction Warlocks** (`Lockbron` + `Dis Enchanting`) and left `-640` armor off ALL 13 bosses (`~4–6%` free physical DPS for 9 players!). |
| **`Blackhand's Breadth [1318944]`** | `13/13 (29.13%)` | `13/13 (33.40%)` | **`13/13 (45.60%)`** | **9 direct overlaps (`<20s`) wasted `98.44s`** + **2 late clips (`34.7s`) = `133.1s` wasted!** Only `7.94%` on `F43` (1 cast in `4:12`!) & `14.95%` on `F41`. |
| **`Demoralizing Shout [11556]`** | **`13/13 (46.13%)`** | **`12/13 (72.00%)`** | `1/13 (2.24%)` | **Terrible tank mitigation uptime:** `2.35%` F24, `27.48%` F36, `30.34%` F14/F46, `33.63%` F41, `63.29%` F44 (2 MT deaths!). |
| **`Thunder Clap [11581]`** | `13/13 (61.83%)` | `11/13 (56.45%)` | `0/13 (0.00%)` | Good overall, but sagged to `22.4%` F41, `39.3%` F24, `40.7%` F7, `59.8%` F44. |
| **`Sunder Armor [11597]`** | `13/13 (95.13%)` | `13/13 (97.09%)` | `13/13 (92.40%)` | Strong (`95–99%` everywhere except `F9 85.8%` and `F24 79.6%`). |
| **`Faerie Fire [9907]`** | `13/13 (92.47%)` | `13/13 (96.26%)` | `13/13 (96.01%)` | Solid, lagged on `F7` (`79.3%`) and `F27` (`87.2%`). |
| **`Curse of the Elements [1311680]`** | **`13/13 (97.22%)`** | `13/13 (97.40%)` | `13/13 (98.39%)` | Elite (`95–100%` on all 13 bosses). |
| **`Judgement of Wisdom / Crusader`** | **`95.84%` / `95.25%`** | `94.33%` / `75.09%` | `87.01%` / `87.54%` | Elite (`>95%`), but **`Judgement of Light [20346]`** was only up on **`5/13`** bosses (`0%` on `F43 Council` & `F46 Wild King` with 3 Paladins!). |
| **`Shadow Weaving` / `Fire Vuln`** | **`97.06%` / `95.37%`** | `94.87%` / `0%` | `0%` / `92.91%` | Elite (`>95%` avg; only `F24` dipped to `83.3%` / `73.3%`). |
| **`Stormstrike [17364]`** | `13/13 (31.33%)` | **`13/13 (59.04%)`** | `13/13 (35.50%)` | Reflects our `1` Shaman vs `#1`'s `3` Shamans (and `Mass Totems` dying twice). |

#### 2. `Blackhand's Breadth [1318944]` Exact Overlap Audit (`35` Casts, `9` Overlaps = `98.44s` Direct Waste + `2` Late Clips = `133.1s` Total Waste!)
- **`F7` Decay (`73.7s`):** Triple-stacked in `13.6s` — `Mega Pìnt (3.49s)` → `Mass Totems (6.63s, dt=3.14s, 16.86s wasted)` → `Syntak Arrow (13.59s, dt=6.96s, 13.04s wasted)` — then `Gondor Gondor` popped at `71.31s` (`2.4s` before boss died!).
- **`F9` Battalion:** `Syntak (97.99s)` → `Gondor (101.81s, dt=3.82s, 16.18s wasted)`.
- **`F20` Priestess:** `Mass Totems (5.67s)` → `Syntak (11.02s, dt=5.35s, 14.65s wasted)` (`26.5%` uptime).
- **`F30` Gloomlurker:** `Mega Pìnt (9.80s)` → `Mass Totems (15.31s, dt=5.51s, 14.49s wasted)`.
- **`F46` Wild King:** `Gondor (98.75s)` → `Syntak (109.57s, dt=10.82s, 9.18s wasted)`.
- **Other overlaps/clips:** `F27` (`Syntak 97.25s → Gondor 110.21s`, `7.04s`), `F14` (`Gondor 35.76s → Mass 49.36s`, `6.40s`), `F1` (`Mass 9.81s → Syntak 29.21s`, `0.60s`), `F24` late clip (`Syntak 221.11s`, `2.9s` left!).
- **Missing rotations:** Only `1` cast (`Mass Totems`) on **`F36` (`22.3%`)**, **`F41` (`14.95%`)**, and **`F43` (`7.94%` across `251.9s`!)**.

#### 3. Raid Buffs, Auras, Interrupts (`26`) & Dispels (`180`)
- **`Battle Shout [11551]`:** Only **6 total boss casts** across 2 Warriors all night (`Gondor 5`: F9/F24/F36/F44/F46; `Dingyy 1`: F44) — **completely absent on `6/13` bosses** (`F1, F7, F14, F27, F30, F41`)!
- **Paladin Auras & Blessings:** `Greater Blessing of Kings/Might/Wisdom` coverage was strong (`95–100%` on core roles; note `Mega Pìnt` missed Kings on half the bosses `48%`, `Dingyy` `65%`, `Jet Lagg` `62%`), BUT a Paladin ran **`Fire Resistance Aura [19900]` at `100%` uptime on `11/13` bosses** — including Nature/Arcane/Shadow bosses (`F20, F24, F41, F44, F46`) — while **`Devotion Aura` (`0%`) and `Sanctity Aura` (`0%`) were NEVER USED** and **`Concentration Aura [19746]`** was only up on `6/13` bosses (`18%` on `F44` Nythus)!
- **Classic+ Forever Crit Aura Interaction Verified:** On `F46`, `Leader of the Pack [24932]` + `Moonkin Aura [24907]` summed to **exact `100.00%`** on individual players (`Syntak 95.07%+4.93%`, `Pikz 81.32%+18.68%`, `Mega Pìnt 12.36%+87.64%`, `Dingyy 12.36%+87.64%`) — confirming positioning/swap proximity between `Archdruid Bam` and `Miz Xx` flipped melee players onto Spell Crit (`Moonkin Aura`) instead of `Leader of the Pack`! Keep melee stacked near Bam's aura radius.
- **Interrupts (`26` total):** `Gondor Gondor` carried (`12`: `11 Pummel + 1 Charge Stun`), `Dingyy Il` (`5 Shield Bash`), `Mega Pìnt` (`4 Kick`), `Mass Totems` (`3 Earth Shock`), `Barn Pew` (`1 Counterspell`), `Orianna` (`1`). **ZERO interrupts** from `Pikz Xo` (Subtlety Rogue — `0` Kicks all night!), `Doubt Cleanfuse` (Arcane Mage — `0` Counterspells!), `Shadowform Oz` / `Sammish Goodtouch` (`0` Silences!). While `F43 Tranquility` was `11/11`, trash casters (`Rotting Keeper` `22/28` `Wrath`s in F4/F6, `Druid of the Talon` `8/9` `Wrath`s in F37) free-cast all night.
- **Dispels (`180` total):** `Arabella Ivanovic` (`53`), `Jet Lagg` (`35`), `Dis Enchanting` (`19` = `4` player + **`15` Felhunter `Zhaadrom`**!), `Eg Bert` (`15`), `Claude Pal` (`11`), `Doubt Cleanfuse` (`8`), `Shakin Bacøn` (`8`), `Barn Pew` (`7`), `Miz Xx` (`7`), `Mass Totems` (`6`), **`Orianna Heals` (ONLY `5` all night despite healing 8 bosses — `0` on `F20` where Gondor died to `Lunar Mark`!)**, `Syntak Arrow` (`4`), `Archdruid Bam` (`1`), `Dingyy Il` (`1`). And **ONLY `2/13` `Rejuvenation` purges** on `F43 Council`!

#### 4. Consumables & Enchant Audit (All 20 Players — Exact `sp=` Verified)
- **Flasks (`19/20` compliant):** **`Pikz Xo` ran `0/13` Flasks** (no `Flask of Natural Aggression [1293741]` or `Natural Accuracy [1293740]` — costing our #1 DPS `~35–50` boss DPS all night!). The other 19/20 ran `13/13` exact flasks (`Supreme Power [17628]` x10, `Distilled Wisdom [17627]` x3, `Natural Aggression [1293741]` x3, `Natural Accuracy [1293740]` x1, `Titans [17626]` x2).
- **Stat Food (`Well Fed` `1248406–1249927`) & `Dragonbreath Chili [15851]`:**
  - **`0/20` raiders used `Dragonbreath Chili [15851]`** — in Classic+ Forever it **stacks ON TOP of `Well Fed`** for free proc DPS!
  - Stat `Well Fed` missed on: `Orianna Heals` (`8/13` — dropped on respecs!), `Sammish Goodtouch` (`11/13`), `Archdruid Bam` (`12/13`), `Gondor Gondor` (`12/13`), `Dis Enchanting` (`12/13`), `Dingyy Il` (`12/13`).
- **48 Unenchanted Slots Across `14/20` Players (`F1` snapshot — Neck enchants verified active in Forever, e.g. `Agility +5 [904]` / `Healing +11 / Spell +4 [8219]`!):**
  - **Clean (`0` missing — 6 players):** `Pikz Xo`, `Syntak Arrow`, `Claude Pal`, `Mass Totems`, `Archdruid Bam`, `Dingyy Il`.
  - **Worst Offenders (`48` total = `12 Head, 10 Back, 6 Neck, 4 Chest, 4 Wrist, 4 Hands, 4 Legs, 4 Feet`):**
    - **`Dis Enchanting` (`8` empty):** Head, Neck, Chest, Legs, Feet, Wrist, Hands, Back (literally an unenchanted raid alt at `57` ilvl!).
    - **`Sammish Goodtouch` (`7` empty):** Head (`ilvl 49 Magister Cowl`), Neck, Chest, Legs, Feet, Wrist, Back.
    - **`Doubt Cleanfuse` (`6` empty):** Head, Neck, Chest (`ilvl 68`), Feet, Hands, Back (`ilvl 65`).
    - **`Orianna Heals` (`6` empty in Shadow F1):** Head (`ilvl 65`), Neck, Chest (`ilvl 65`), Wrist (`ilvl 65`), Hands, Back (`ilvl 62`).
    - **`Shakin Bacøn` (`4` empty):** Head (`ilvl 68`), Neck (`ilvl 65`), Legs (`ilvl 70`), Hands (`ilvl 70`) — leaving 4 epics naked!
    - **`Shadowform Oz` (`3`):** Head, Wrist, Back | **`Gondor Gondor` (`3`):** Head, Legs, Feet (`ilvl 70`) | **`Eg Bert` (`3`):** Head, Neck, Back | **`Jet Lagg` (`2`):** Head (`ilvl 70`), Back | **`Miz Xx` (`2`):** Head, Back | **`Arabella` (`1`):** Head | **`Lockbron` (`1`):** Back | **`Mega Pìnt` (`1`):** Head | **`Barn Pew` (`1`):** Back.

---

### 3D. Full 20-Player Accountability Matrix & Roster / Comp Strategy

| Player | Class | Spec (`F1 → F46`) | iLvl | Boss DPS | Boss HPS | Trash DPS | Avg Parse | Deaths | Int / Dsp | Flask / Food | Empty Ench | Boss Dead-GCDs |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **Pikz Xo** | Rogue | Subtlety (`12/8/31`) | `62/61` | **`950`** | `12` | `412` | `85.5` | `0` | `0 / 0` | **`0/13`** / `13/13` | `0` | `756.5s` |
| **Syntak Arrow** | Hunter | Marks (`5/41/5`) | `63` | **`888`** | `0` | `764` | **`95.5`** | `0` | `0 / 4` | `13/13` / `13/13` | `0` | **`162.7s`** |
| **Lockbron James** | Warlock | Affliction (`35/11/5`) | `62` | **`886`** | `30` | **`792`** | **`89.3`** | `0` | `0 / 0` | `13/13` / `13/13` | `1` | `1,015.0s` |
| **Mass Totems** | Shaman | Enhance (`17/32/2`) | `64` | **`882`** | `4` | `581` | `85.6` | `2` | `3 / 6` | `13/13` / `13/13` | `0` | `832.2s` |
| **Miz Xx** | Druid | Balance (`36/0/15`) | `65` | `774` | `0` | `551` | `86.0` | `0` | `0 / 7` | `13/13` / `13/13` | `2` | `357.7s` |
| **Barn Pew** | Mage | Fire (`17/31/3`) | `63/64` | `772` | `1` | `458` | `85.6` | `0` | `1 / 7` | `13/13` / `13/13` | `1` | `185.4s` |
| **Mega Pìnt** | Rogue | Subtlety (`12/8/31`) | `62/63` | `762` | `9` | `485` | `64.1` | `2` | `4 / 0` | `13/13` / `13/13` | `1` | `1,017.4s` |
| **Shakin Bacøn** | Paladin | Ret (`12/8/31`) | `64/65` | `735` | `10` | `464` | `74.8` | `1` | `0 / 8` | `13/13` / `13/13` | **`4`** | `1,054.0s` |
| **Archdruid Bam** | Druid | Feral `8/33/10 → 0/41/10` | `61/62` | `722` | `18` | `553` | `80.6` | `0` | `0 / 1` | `13/13` / `12/13` | `0` | `667.6s` |
| **Doubt Cleanfuse** | Mage | Arcane (`32/16/3`) | `64` | `713` | `0` | **`347`** | `71.3` | `1` | `0 / 8` | `13/13` / `13/13` | **`6`** | `665.5s` |
| **Claude Pal** | Paladin | Ret (`12/8/31`) | `61` | `662` | `6` | `586` | `70.1` | `2` | `0 / 11` | `13/13` / `13/13` | `0` | `1,044.7s` |
| **Gondor Gondor** | Warrior | Arms (`32/18/1`) | `61` | `648` | `9` | `469` | `57.0` | `1` | **`12` / `0`** | `13/13` / `12/13` | `3` | `607.5s` |
| **Shadowform Oz** | Priest | Shadow (`14/3/34`) | `62` | `644` | `95` | `555` | `64.7` | `1` | `0 / 0` | `13/13` / `13/13` | `3` | `1,006.3s` |
| **Dis Enchanting** | Warlock | Affliction (`35/11/5`) | `57/56` | `606` | `25` | `428` | `56.2` | `0` | `0 / 19*` | `13/13` / `12/13` | **`8`** | `797.5s` |
| **Dingyy Il** | Warrior | Prot (`1/18/32`) | `66` | `450` | `9` | `376` | **`91.1`** | **`3`** | `5 / 1` | `13/13` / `12/13` | `0` | `467.2s` |
| **Sammish Goodtouch** | Priest | Shadow (`14/3/34`) | `61/60` | **`406`** | `113` | `431` | **`23.9`** | `0` | `0 / 0` | `13/13` / `11/13` | **`7`** | **`1,085.9s`** |
| **Eg Bert** | Paladin | Prot (`0/35/16`) | `61` | `344` | `30` | `384` | `76.9` | `0` | `0 / 15` | `13/13` / `13/13` | `3` | `948.0s` |
| **Orianna Heals** | Priest | Shadow `15/3/33 →` Holy `20/31/0` | `63/64` | `108` | `535` | `147` | `67.7` | **`3`** | `1 / 5` | `13/13` / **`8/13`** | **`6`** | `583.0s` |
| **Arabella Ivanovic** | Priest | Holy (`17/34/0`) | `63/64` | `2` | `629` | `5` | `72.5` | `0` | `0 / 53` | `13/13` / `13/13` | `1` | `531.8s` |
| **Jet Lagg** | Druid | Resto (`11/0/40`) | `63` | `0` | **`845`** | `2` | **`93.8`** | `1` | `0 / 35` | `13/13` / `13/13` | `2` | `341.3s` |

*\*`Dis Enchanting`: `4` player + `15` Felhunter `Zhaadrom` (`id=132`) dispels.*

#### Brutally Honest Roster & Comp Strategy
1. **`2T / 3H` Permanent Lock (Zero Respecs!) vs `2T / 4H`:** Across the Top-10 Hyjal speed leaderboard, **8/10 run `2T/4H`** (`#1, #2, #4, #6–#10`) and **2/10 run `2T/3H`** (`#3 RATS 49:53`, `#5 BLOCKBUSTER 53:02`). **ZERO Top-25 guilds run `3T/4H`**, and none burn `16:00` swapping specs mid-raid! With our current 20 players, **permanent `2T / 3H`** (`Dingyy Il` + `Eg Bert`; `Jet Lagg` + `Arabella Ivanovic` + **`Orianna Heals` PERMANENT HOLY**) gives us the exact comp `#3 RATS` used for a `49:53` clear while immediately deleting `16:00` of respec idle!
2. **Orianna Heals Permanent Holy ROI Proof:** Orianna swapped to Shadow for 5 bosses (`F1 451.3`, `F7 442.1`, `F30 452.2`, `F36 369.4`, `F41 299.0` = `214,050` total damage). At our `~13,000` raid DPS on those 5 fights, Orianna's Shadow swap saved **`16.5 seconds`** of boss combat all night — while manufacturing **`10+ minutes` of respec downtime** (`F7→F9 2:18`, `F27→F30 2:41 + F29 reset`, `F41→F43 6:24`) and causing `8/13` food uptime + `6` empty Shadow enchants. **Never swap Orianna to Shadow again.**
3. **Archdruid Bam Permanent Feral Cat (`8/33/10`):** Bam is an **`850–975` DPS Feral Cat** (`975.6` on Priestess, `912.2` on Nythus, `892.9` on Sylvestris!). Respeccing to Guardian Bear (`0/41/10`) for `F43` (making us 3-tank!) and AGAIN for `F46` (where Bam then spent 72% of casts in Cat form spamming `Claw` `36x` for `567.9` DPS!) burned **`13:42`** across three transition pauses (`F41→F43`, `F43→F44`, `F44→F46`) for **negative** value! Keep Bam permanent `8/33/10` Cat — he can off-tank in Bear form for 10 seconds in emergencies without ever touching his talent tree.
4. **`Sammish Goodtouch` (`23.9` Avg Parse) Coaching Plan:** `Sammish` (`406` boss DPS — `238` DPS behind mirror `Shadowform Oz`'s `644`!), `1,085.9s` dead boss GCDs (**worst in the entire 20-man raid!**), `7` empty enchant slots (wearing an `ilvl 49` Head!), `11/13` food, and forced to heal `F43` in Shadow spec (`120.9s` dead gaps!). Action plan: (a) stop making Sammish heal `F43`, (b) mandatory 7 enchants + Head upgrade before next reset, (c) assign a Shadow mentor (`Oz`) to drill Mind Flay/Mind Blast/DoT ABC uptime to cut dead-GCD time in half (`406 → 620+` DPS = `+215` free raid DPS).
5. **Shaman Bottleneck (`1` vs `2–3`) & Melee Party Lock:** Look at class counts: `#1/#3/#10` run **3 Shamans** (`#2` runs `2`), **`3–5` Warriors**, **`1` Mage**, and **`1–2` Priests**. We run **4 Priests**, **`2` Mages**, **`2` Warriors**, and **ONLY `1` Shaman (`Mass Totems`)**! Step 1 (immediate): **Hard-lock `Mass Totems` in Party 1** with our 4 highest melee DPS (`Pikz Xo`, `Mega Pìnt`, `Gondor Gondor`, `Shakin Bacøn` or `Claude Pal`) so Windfury + Strength of Earth never sit on casters/tanks. Step 2 (recruiting/alts): Convert 1 of our 4 Priests (or 2nd Mage) into a **2nd Shaman** (Resto or Enh) so BOTH melee groups get Windfury + 2x Tremor/Purge coverage!

---

## Section 4: Legitimate Data-Backed Strengths

1. **Zero-Wipe 13/13 Clear Matching World `#1` Pace on 10 of 13 Bosses:** At `62.4` avg ilvl (on par with `#1/#2/#3`'s `62`), we cleared all 13 bosses with `0` wipes and **beat `#1 not a good look` (`46:24`) outright on FIVE bosses** (`F1 Bandalar -3.4s`, `F7 Decay -1.2s`, `F14 Sylvestris -0.7s`, `F27 Tracker -8.2s`, `F30 Gloomlurker -10.7s`) and beat `#10` on `F9 Battalion (-13.0s)`. Across the 10 non-disaster bosses combined, our boss kill pace is only **`+4.4s`** behind World `#1`!
2. **Elite 9-Player Core Carrying 80+ Average Parses:** Nearly half our raid played at Top-10 individual caliber: `Syntak Arrow` (`95.5` avg, `888` bDPS, `764` tDPS, **`162.7s` dead GCDs — best in raid**), `Jet Lagg` (`93.8` avg, `845` bHPS, `35` dispels), `Dingyy Il` (`91.1` avg, `450` bDPS), `Lockbron James` (`89.3` avg, `886` bDPS, **`792` tDPS — #1 trash**), `Miz Xx` (`86.0` avg), `Mass Totems` (`85.6` avg, `882` bDPS), `Barn Pew` (`85.6` avg, `185.4s` dead GCDs), `Pikz Xo` (`85.5` avg, **`950` bDPS — #1 boss**), and `Archdruid Bam` (`80.6` avg, up to `976` DPS in Cat).
3. **`11/11` `Tranquility` Interrupt Discipline on `F43 Council of Thorns`:** Despite the fight stretching to `4:12`, `Gondor Gondor` (`12` raid interrupts), `Dingyy Il` (`5`), `Mega Pìnt` (`4`), and `Mass Totems` (`3`) went **100% (`11/11`) on `Mave Whisperwind`'s `Tranquility [1280634]`**, preventing a full boss reset/wipe.
4. **Rock-Solid Core Caster/Tank Debuff Coverage & `19/20` Flask Discipline:** `19/20` players held `13/13` flasks at `100%` uptime, and our raid maintained `97.2%` `Curse of the Elements [1311680]`, `97.1%` `Shadow Weaving [15258]`, `95.8%` `Judgement of Wisdom [20355]`, `95.4%` `Fire Vulnerability [22959]`, `95.3%` `Judgement of the Crusader [20303]`, and `95.1%` `Sunder Armor [11597]` — matching or beating `#1/#2` across all six!
5. **High-Throughput Core Dispel Duo (`Arabella` + `Jet Lagg` + `Zhaadrom`):** `Arabella Ivanovic` (`53` dispels), `Jet Lagg` (`35`), `Dis Enchanting` + Felhunter `Zhaadrom` (`19`), and `Eg Bert` (`15`) handled `122/180` (`67.8%`) of raid dispels cleanly (`15` `Ruination` on Sylvestris, `29` `Malignancy` on Wild King, `23` `Mass Insect Swarm` on Council).

---

## Section 5: Brutally Honest Priority Action Plan (13 Ranked Raid Lead Fixes — Roadmap to Top-10 `<1:01:46` & Top-3 `<49:53`)

### Phase 1: Break Top-10 (`<1:01:46`, Projected `~58:30`) Next Reset on Normal Route (`-35:00` Verified Savings)

1. **Ban All Mid-Raid Respecs & Lock Permanent `2T / 3H` (`~13:00` Saved Immediately):**
   - Lock `Orianna Heals` permanent Holy (`20/31/0` — stops burning `10+` min idle to save `16.5s` of Shadow DPS!), lock `Archdruid Bam` permanent Feral Cat (`8/33/10` — never Guardian on `F43`/`F46`!), and never put Shadow-specced `Sammish Goodtouch` on heals. Eliminates the root driver of our `#1` (`6:24`), `#2` (`4:37`), `#4` (`2:41`), `#5` (`2:18`), and `#13` (`1:15`) idle stalls.
2. **Enforce a Hard 30-Second Boss-to-Trash Pull Clock & Loot-While-Moving (`~10:00` Saved):**
   - Top 15 idle pauses burned `32:29` (`79.2%` of all `41:02` downtime). Assign a dedicated Loot Master to roll gear during trash pulls; tanks pull the next pack within `20–30s` of every boss death while healers drink-walk (`F26→F27 2:46`, `F40→F41 1:39`, `F13→F14 1:34`, `F14→F15 1:18`, `F30→F33 1:15`, `F6→F7 1:07`, `F23→F24 1:04` all drop to `<30s`).
3. **Fix `F43 Council of Thorns` Comp, Purges & Target Focus (`-1:40` Boss Time, `251.9s → ~150s`):**
   - Run `2T / 3H / 15 DPS` (`Bam` Cat + `Sammish` Shadow). Assign `Mass Totems` (`Purge`) + `Orianna`/`Arabella` (`Dispel Magic`) to strip **`Rejuvenation [1280564]`** immediately (currently `2/13` purged, `63.0%` uptime!), keep `11/11` `Tranquility` interrupts, stack cleave cleanly without burning `898.1k` on 7 Treant waves, and assign 1 dedicated tank healer on `Dingyy Il` during `Baelin Ashleaf` `Maul [1289144]` windows (`+3:26.87` death).
4. **Fix `F24 The Restoration of Ala'ro` `Lunar Rage` Discipline (`-1:07` Boss Time, `224.1s → ~157s`):**
   - Call `Lunar Rage [1306794]` loudly at `+26.9s` (`Aelandra`) and `+46.3s` (`Sylandris`): melee step out or pop Divine Shield / BoP / Evasion / Vanish instead of eating `7.3k` in `2.0s` (`Claude +0:59.38`, `Mega Pìnt +1:01.38`). Keeping all 15 DPS alive pushes `Elder Minderel` past the `+186.8s` 2nd `Crystallize [1293889]` (or even sub-`145s` to skip the 1st like `#3 RATS` `133.0s`!).
5. **Fix `F44 Nythus the Dreambound` Bramble Swaps & Tank Breath Protocol (`-1:01` Boss Time, `222.2s → ~161s`, `-7` Deaths):**
   - **Rule A:** The instant `Crushing Bramble` spawns, ALL ranged + nearby melee hard-swap until dead (`<3s` TTK) — zero excuses for `Doubt Cleanfuse` taking **6 consecutive `1,203` ticks over `7.51s`** (`+2:22.77`), `Claude Pal` (`+0:40.68`), or `Mass Totems` (`+2:21.29`)!
   - **Rule B:** Keep MT `Dingyy Il` topped `>9,500` HP before every **`Breath of Decay [1315237]`** (`6,431` hit) with `Shield Wall`/`Last Stand`/PW:S/Inspiration (fixes BOTH MT deaths at `+0:36.20` & `+2:02.01`, which also prevents `Mega Pìnt`'s `+0:57.37` aggro 1-shot!).
6. **Compress 25 Micro-Trash Pulls into 14–16 High-Density Cleave Pulls & Skip Optional `F28` Packs (`-3:30` Trash + Idle):**
   - Match `#10`'s 14-pull structure: chain `F10–F13` into 1–2 pulls (`#10` did 1 pull), stop trickle-pulling **`F22 Snow Giant`** (`2:39`, `7,278` DPS, `82.4s` of internal dead gaps!), **skip `Sunless Atrocity` (`127.7k`) & `Spectral Mauler` (`209.2k`, 4x AoE fear)** in `F28` (pulled by `0` Top-10 guilds!), and **stop botching `F29 Old Gloomlurker`** (`-1:35` wasted on `8.72s` reset + `86.5s` wait!).
   - On `F33/F35 Underdusk Frenzy`, **stack and AoE the fish in one 40s pull** like `#10` (`0` deaths) instead of feeding 2 deaths + `1:46` recovery idle.
   - Call out trash AFKs live: `Doubt Cleanfuse` (`347` tDPS, 0 dmg on 4 pulls incl. `F28`), `Shakin Bacøn` (0 dmg on 4 pulls), and `Pikz Xo` (`412` tDPS).
7. **Assign Mandatory `Curse of Recklessness` (`0/13 → 13/13`, `~20–30s` Boss Savings):**
   - `Dis Enchanting` casts `Curse of Recklessness` (`-640` armor, `#1` runs `94.91%` on `13/13`!) while `Lockbron James` maintains `Curse of the Elements [1311680]` (`97.2%`). Both keep `Bane of Agony` (`97.5%`). Free `4–6%` DPS for 9 physical players on every boss.
8. **Enforce a Strict 4-Man `Blackhand's Breadth [1318944]` Rotation (`29.1% → 50%+`, `~15–20s` Boss Savings):**
   - Eliminate all `9` overlaps (`98.44s` waste) + `2` late clips (`34.7s` waste) with a fixed call order (`0:02` `Mass Totems` → `0:22` `Syntak Arrow` → `0:42` `Gondor Gondor` → `1:02` `Mega Pìnt` → `1:22` `Archdruid Bam`). Never again leave `F43 Council` at `7.94%` (`1` cast in `4:12`) or triple-stack within `13.6s` on `F7`!
9. **Fix Raid-Wide Mitigation & Buff Leaks (`Battle Shout`, `Demo Shout`, Paladin Auras & `Judgement of Light`):**
   - Assign `Gondor Gondor` `Battle Shout [11551]` pre-pull + every `90s` (`0` casts on `8/13` bosses!) and `Demoralizing Shout [11556]` (`46.1% → 85%+`, matching `#1`'s `72%`+ — fixes `2.35%` on F24 & `30%` on F46!).
   - **Ban `Fire Resistance Aura [19900]`** on Nature/Arcane/Shadow bosses (`F20, F24, F41, F44, F46`): lock our 3 Paladins on **`Devotion Aura` + `Concentration Aura` + `Retribution/Sanctity Aura`** (plus `Judgement of Light [20346]` on `13/13` bosses instead of `5/13`!).
   - Keep melee inside `Archdruid Bam`'s `Leader of the Pack [24932]` radius so `Moonkin Aura [24907]` doesn't overwrite melee crit (`F46` verified!).
10. **Enforce Zero-Tolerance Pre-Raid Consumable & Enchant Check (`48` Empty Enchants, `Pikz 0/13` Flask, `0/20` Chili):**
    - Pre-pull check before `F1`: **`Pikz Xo` MUST flask** (`Natural Aggression [1293741]` / `Natural Accuracy [1293740]`, `0/13 → 13/13`), **all 20 raiders bring `Dragonbreath Chili [15851]`** (stacks with `Well Fed`!), re-eat stat food after every death (`Orianna 8/13`, `Sammish 11/13`), and clear all **48 empty enchant slots** (priority: `Dis Enchanting 8`, `Sammish 7`, `Doubt 6`, `Orianna 6`, `Shakin 4` — including Forever Neck enchants!).
11. **Assign Explicit Interrupt & Dispel Ownership (`26` Interrupts → `60+`; Fix `F20` & `F46` Mechanics):**
    - Add `Pikz Xo` (`0` Kicks!) and `Doubt Cleanfuse` (`0` Counterspells!) to interrupt rotation on `Rotting Keeper` (`F4`/`F6` `22/28` un-interrupted `Wrath`s) and `Druid of the Talon` (`F37` `8/9` `Wrath`s).
    - Assign `Orianna Heals` (`5` dispels all night, `0` on `F20`!) to melee dispel duty on `F20 Priestess` (`Lunar Mark [1271351]` killed `Gondor` after `>7s` un-dispelled!).
    - Enforce `10+` yard ranged spread during `F46 The Wild King` `Wild Form [1269150]` (`+2:14` onward) so `Chain Lightning [1269904]` never bounce-scales to `5,814` and 1-shots a full-HP caster (`Shadowform Oz +3:20.36`).
12. **Lock `Mass Totems` in Melee Party 1 & Execute `Sammish Goodtouch` Coaching Plan (`+300–450` Raid DPS):**
    - Keep our ONLY Shaman (`Mass Totems`) permanently with our top 4 melee (`Pikz`, `Mega Pìnt`, `Gondor`, `Shakin`/`Claude`) and use `Tremor Totem [8143]` (`1` cast all night!) on fear packs/bosses (`F28`, `F46`).
    - Put `Sammish Goodtouch` (`23.9` avg parse, `406` DPS, `1,085.9s` dead GCDs) on a 1-week gear/enchant + ABC-casting review (`+215` DPS) and aim long-term to convert 1 of our 4 Priests (or 2nd Mage) into a **2nd Shaman** (`#1/#3/#10` all run `3` Shamans).

### Phase 2: Push World Top-3 (`<49:53`) Once Sub-`1:00:00` Normal Route Is Locked

13. **Adopt `#1 not a good look` / `#2 Ashes`'s Pre-Boss-1 Trash Pre-Clear Route (`-13:00` to `-15:45` Off Official WCL Timer):**
    - Clear Hyjal's optional/corridor trash (`Rotting Keepers`, `Steelbark Ancients`, `Frostsabers`, `Snow Giants`, `Druids of the Claw`, `Blackthorne` packs) **BEFORE engaging Boss #1**, then start the official speedrun timer on **`Old Gloomlurker` → `Gharalis` → single Undergrove `Stone Giant` pack (`~3:15`) → `Kathris` → `Bandalar` → `Priestess` → `Ala'ro` → `Tracker` → `Decay` → `Battalion` → `Sylvestris` → `Council` → `Nythus` → `The Wild King`**.
    - **Projected Clock Math:** `28:00` bosses (fixed `F24`/`F43`/`F44` + CoR + BB + Pikz flask) + `3:30` in-timer trash (`Stone Giant` pack) + `14:00` zero-respec idle = **`~45:30–48:30` (Top-3 / World `#1` contention!)**.
