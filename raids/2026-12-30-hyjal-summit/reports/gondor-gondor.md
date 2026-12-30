# Gondor Gondor — Arms Warrior Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` (2026-12-30) | **Zone:** Hyjal Summit (Zone 3002, 13/13, 93m 34s clear) | **Spec:** Arms (`32/18/1`) | **Equipped ilvl:** 61 (`Destiny`, ilvl 57)  
**Raid Totals:** `647.6` Boss DPS (`1,282,029` dmg / `1,979.54s`) | `57.0` Avg Parse (`95` Best / `9` Worst) | `469.1` Trash DPS (`549,947` dmg / `1,172.42s`) | `1,856` Total Casts (`35.3` CPM) | `12/26` Raid Interrupts (`46.2%`) | `1` Death (`F20`)

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

> **Benchmark Note:** `#1` Zone 3002 Forever deep-dive DPS benchmarks are available directly for **Bandalar** (`1,710.9` Arms `32/18/1` — Ahl Aundoh; `1,808.5` Fury — Imlomu Warr), **Council of Thorns** (`1,280.1` Arms `32/18/1` — Shoop Shanghai, *using the exact same `Destiny` sword*), and **The Wild King** (`1,223.6` Arms `32/18/1` — Dax Xo). All other bosses show `—` where no `#1` deep dive was harvested.

| Fight | Encounter | Dur (s) | Gondor DPS | WCL Parse | Raid Rank | #1 Zone 3002 Arms DPS | Active % | On-GCD Eff % | Dead Gaps >2.5s (Cnt / Sec) | Deaths | Fight-Specific Forensic Headline |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **F1** | Bandalar, Summit Guardian | 116.50 | 857.4 | 74 | 11 | 1,710.9 *(1,808.5 Fury)* | 97.43% | 76.0% | 7 / 20.73s | 0 | **0% Battle Shout**, **0 Sweeping Strikes**, **0 Recklessness/Retaliation/BHB**, 2 WW vs #1's 5 WW + 2 SS |
| **F7** | Ancient of Decay | 73.74 | 780.3 | 89 | 16 | — | 95.67% | 85.4% | 1 / 3.79s | 0 | Cleanest GCD cadence (45.6 CPM, 85.4% eff), but **0% Battle Shout** & `BHB` popped 2.4s before kill (`+01:11.31`) |
| **F9** | Time-Lost Battalion | 149.28 | 532.1 | 48 | 15 | — | 96.26% | 65.3% | 12 / 45.55s | 0 | **40.0% MS miss/avoidance (6/10)**, 10 Sunders, only 1 SS & 1 WW on wave fight, MS avg CD drifted to **14.96s** |
| **F14** | Sylvestris & Stormwraith | 148.34 | 830.1 | 81 | 14 | — | 98.82% | 75.8% | 6 / 24.39s | 0 | Solid cleave (2 SS, `Recklessness` `+01:19.15`), but **0% Battle Shout**, **0 Mighty Rage**, 11 Sunders, 21.1% MS miss |
| **F20** | Priestess of the Eclipse | 95.70 | 445.8 | 29 | 10 | — | 75.05% | 42.3% | 4 / 47.46s | **1** | **Died `+01:13.67` to `Lunar Mark` by 55 HP overkill**; 11.24s zero-cast freeze before death, **potion CD unused** |
| **F24** | The Restoration of Ala'ro | 224.05 | 501.9 | 52 | 10 | — | 74.26% | 49.5% | 20 / 123.39s | 0 | 6.06s late pull + wave downtime (`18.65s`, `15.07s`, `12.37s`); 1 SS at `+03:36.58` (7s left); 9 Sunders |
| **F27** | Tracker Stillwind | 130.87 | 861.8 | **95** | 10 | — | 98.57% | 67.6% | 10 / 41.07s | 0 | **Peak parse (95)**—synced `BHB` (`+01:50.21`) + `Mighty Rage` (`+01:53.29`); still **0% Battle Shout** & 12.46s trap gap |
| **F30** | Old Gloomlurker | 123.24 | 665.0 | 69 | 12 | — | 94.08% | 74.2% | 7 / 32.87s | 0 | **0% Battle Shout**, 4.74s late opener, **0 Berserker Rage** on `Gruesome Wail`, `Mighty Rage` wasted at `95.0%` (6.2s left) |
| **F36** | Gharalis the Abyssal | 89.71 | 689.7 | 84 | 11 | — | 96.18% | 75.2% | 4 / 22.78s | 0 | Strong 84 parse with 91.9% Battle Shout, but **0 Mighty Rage / 0 BHB** & sat **8.01s `Piercing Wail`** (11.13s tail idle, 0 Zerk Rage) |
| **F41** | Kathris the Haunted | 133.81 | 398.2 | **26** | 15 | — | 96.23% | 52.7% | 8 / 52.71s | 0 | **No Well Fed food, no Firewater, 0% Battle Shout, 0 Mighty Rage**, 68.9% Berserker Stance -> **1 OP, 3 Spear, 8 MS** |
| **F43** | Council of Thorns | 251.94 | 468.9 | **9** | 16 | **1,280.1** *(same Destiny!)* | 98.58% | 66.7% | 20 / 69.70s | 0 | **Collapse (9 parse):** Tunneled `Barkskin` (-75% DR), **25 Sunders**, **0% Battle Shout**, **0 Firewater/MRP**, 1 SS vs #1's 5, 65.8% Zerk Pummel-camping (6/11 kicks) |
| **F44** | Nythus the Dreambound | 222.24 | 764.9 | **26** | 10 | — | 98.70% | 72.9% | 14 / 50.11s | 0 | Botched 10s +100% dmg `Dreamless Waking` (`01:25.84`) with **6.62s dead gaps**, `BHB` 3.93s LATE (`+01:39.77`), 0 MRP/Firewater |
| **F46** | The Wild King | 220.13 | 767.3 | 59 | **6** | **1,223.6** | 98.57% | 68.8% | 16 / 73.00s | 0 | Strong 21-Execute finish (`129.1 DPS`), but **Mongoose (59.8%) & Giants (61.4%) expired mid-fight**, 0 Firewater/MRP, 12.80s gap, 17.4% MS miss |
| **BOSS** | **ALL 13 BOSSES COMBINED** | **1,979.54** | **647.6** | **57.0** | — | — | **94.8%** | **66.3%** | **129 / 607.55s** | **1** | **1,204 casts (36.5 CPM), 875/1,319.7 On-GCD; 0% BShout on 7/13 bosses (`46.9%` weighted); 93 Boss Sunders** |
| **TRASH** | **ALL_TRASH_COMBINED (25 pulls)** | **1,172.42** | **469.1** | — | — | — | **72.7%** | **57.7%** | **106 / 457.88s** | **0** | **652 casts (33.4 CPM), 451/781.6 On-GCD; 4 zero-DPS pulls (`F15, F29, F33, F35`); mid-combat elixirs (`F22`) & stone (`F35`)** |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2.1 Empirical Classic+ Forever Warrior Cooldown & GCD Verification
Computed directly from millisecond deltas across Gondor's `1,957` raw cast events (`C` and `B` entries):
- **On-GCD (`1.50s` GCD verified at `1.48s–1.50s` min spacing):** `Mortal Strike [21553]` (**6.0s CD**, min `5.98s`), `Spearing Strike [1310222]` (**15.0s CD**, min `14.99s`, Battle Stance rage generator), `Reckless Swings [1329555]` (**15.0s CD**, min `14.99s`), `Overpower [11585]` (**5.0s CD**, min `4.99s`), `Whirlwind [1680]` (**10.0s CD**, min `9.99s`), `Slam [1310200]` (**1.00s cast time** with `2/2 Improved Slam`, median `1.002s` `B->C`, starts on GCD), `Rend [11574]` (critting bleed that triggers `Bloodthrill [1289681]` Overpower procs), `Execute [20662]`, `Hamstring [7373]`, `Sunder Armor [11597]`, `Battle Shout [11551]`, `Pummel [6552]`, `Berserker Rage [18499]`, `Recklessness [1719]`, `Thunder Clap [11581]`, `Demoralizing Shout [11556]`, `Victory Rush [402927]`.
- **Off-GCD (`0.00s–0.52s` min spacing to next core GCD):** `Heroic Strike [11567]`, `Cleave [20569]`, `Sweeping Strikes [12292]` (**30.0s CD** verified via Shoop's 5 casts in 143s), `Bloodrage [2687]` (**60.0s CD**, min `59.99s`), `Battle/Berserker/Defensive Stance [2457/2458/71]` (stance GCD only), `Blackhand's Breadth [1318944]`, `Mighty Rage [17528]`, `Charge [11578]`, `Intercept [20616]`.

### 2.2 All 13 Bosses: GCD Cadence, Opener, CD Drift & Major Dead Gaps (`>2.5s`)

| Fight | Theo GCDs | Actual On-GCD (Eff%) | Total Casts (CPM) | Opener Delay & Sequence (First 5 Casts) | Tail Idle | MS Casts / Theo (Avg CD vs 6s) | Spear / Theo (Avg vs 15s) | RS / Theo (Avg vs 15s) | Core Utility (BSh / Sun / SS / BR / MRP / BHB / Reck) | Top Dead Gaps >2.5s (`MM:SS.ss`) & Verified Cause |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|---|
| **F1 Bandalar** | 77.7 | 59 (76.0%) | 80 (41.2) | `0.51s`: Charge→Sunder→Rend→OP→Sunder | 2.73s | 14/20 (`7.41s`) | 5/8 (`15.74s`) | 4/8 (`27.81s`) | BSh:`0`(**0%**) Sun:`4` SS:`0` BR:`2` MRP:`1` BHB:`0` Reck:`0` | `00:37.07→00:40.66` (`3.60s` after `Wild Slash`), `00:51.49→00:55.08` (`3.59s` after `Heaven's Wrath`), `01:36.32→01:39.27` (`2.95s` Execute→MRP laziness), `01:53.77→01:56.50` (`2.73s` tail idle) |
| **F7 Decay** | 49.2 | 42 (85.4%) | 56 (45.6) | `0.81s`: Charge→Spear→Sunder→Rend→OP | 2.28s | 8/13 (`6.53s`) | 5/5 (`15.38s`) | 4/5 (`16.74s`) | BSh:`0`(**0%**) Sun:`4` SS:`0` BR:`1` MRP:`1` BHB:`1` Reck:`0` | Only 1 gap: `00:59.39→01:03.17` (`3.79s` OP→Spear during `Mycosis`); `BHB` wasted at `+01:11.31` (2.4s before kill) |
| **F9 Battalion** | 99.5 | 65 (65.3%) | 89 (35.8) | `0.70s`: Zerk→BR→Sunder→HS→Battle | 1.82s | 10/25 (`14.96s`) | 7/10 (`20.63s`) | 5/10 (`24.69s`) | BSh:`1`(`85.8%`) Sun:`10` SS:`1` BR:`3` MRP:`1` BHB:`1` Reck:`0` | `01:56.69→02:04.78` (`8.09s` target swap/Fel Kindling), `00:58.83→01:03.33` (`4.50s` HS→OP), `02:13.09→02:17.09` (`4.00s` NONE), `01:41.81→01:44.99` (`3.17s` NONE after BHB!) |
| **F14 Sylvestris** | 98.9 | 75 (75.8%) | 106 (42.9) | `0.70s`: Battle→Charge→Spear→Rend→Sunder | 0.38s | 19/25 (`7.31s`) | 8/10 (`20.89s`) | 4/10 (`41.34s`) | BSh:`0`(**0%**) Sun:`11` SS:`2` BR:`2` MRP:`0` BHB:`1` Reck:`1` | `01:35.09→01:40.05` (`4.96s` MS→Slam on target swap), `01:42.91→01:47.08` (`4.17s` WW→HS), `02:23.81→02:27.96` (`4.16s` Exec→Spear), `01:23.09→01:27.14` (**`4.05s` DEAD GAP RIGHT INSIDE RECKLESSNESS!**) |
| **F20 Priestess** | 63.8 | 27 (42.3%) | 39 (24.5) | `0.80s`: Charge→Rend→Sunder→Sunder→Spear | **33.26s** | 8/16 (`7.78s`) | 3/7 (`19.15s`) | 3/7 (`24.69s`) | BSh:`0`(`77.0%`) Sun:`3` SS:`0` BR:`1` MRP:`0` BHB:`0` Reck:`0` | `01:02.43→01:35.70` (**`33.26s`**: 11.24s zero-cast freeze while taking `Lunar Mark`, then 22.0s dead!), `00:15.74→00:22.37` (`6.63s` Starfall/Collapsing Star), `00:34.57→00:38.62` (`4.05s`), `00:56.62` cancelled Slam |
| **F24 Ala'ro** | 149.4 | 74 (49.5%) | 107 (28.7) | **`6.06s`**: Zerk→BR→Battle→Spear→Sunder | 0.95s | 16/38 (`12.53s`) | 8/15 (`29.24s`) | 6/15 (`33.42s`) | BSh:`1`(`92.8%`) Sun:`9` SS:`1` BR:`4` MRP:`1` BHB:`1` Reck:`0` | Wave downtime: `01:27.18→01:45.83` (`18.65s`), `01:49.66→02:04.73` (`15.07s`), `00:52.91→01:05.29` (`12.37s`), `00:00.00→00:06.06` (`6.06s` late opener); plus `02:35.31→02:38.51` (`3.20s` right after MRP during Cyclone!) |
| **F27 Tracker** | 87.2 | 59 (67.6%) | 83 (38.1) | `0.57s`: BR→Charge→Rend→Sunder→OP | 0.12s | 13/22 (`9.49s`) | 7/9 (`17.97s`) | 3/9 (`44.63s`) | BSh:`0`(**0%**) Sun:`5` SS:`0` BR:`2` MRP:`1` BHB:`1` Reck:`0` | `01:00.00→01:12.46` (`12.46s` `Howling Wind`+`Freezing Arrow`), `01:26.57→01:30.67` (`4.10s` `Freezing Trap` on Gondor), `00:27.42→00:30.53` (`3.11s` rage/movement), `00:23.09→00:25.92` (`2.83s` NONE) |
| **F30 Gloomlurker** | 82.2 | 61 (74.2%) | 80 (38.9) | **`4.74s`**: BR→Battle→Spear→Sunder→Sunder | 0.01s | 12/21 (`8.08s`) | 7/9 (`17.70s`) | 4/9 (`25.40s`) | BSh:`0`(**0%**) Sun:`3` SS:`0` BR:`2` MRP:`1` BHB:`1` Reck:`0` | `01:35.95→01:43.59` (`7.64s` Exec→RS **NONE**), `00:43.89→00:49.65` (`5.76s` MS→Rend **NONE**), `01:19.36→01:24.22` (`4.86s` `Beseech the Mists`), `00:00.00→00:04.74` (`4.74s` late pull), `01:28.97→01:32.84` (`3.88s` `Gruesome Wail` — 0 Zerk Rage!) |
| **F36 Gharalis** | 59.8 | 45 (75.2%) | 57 (38.1) | `1.84s`: Charge→Rend→Sunder→Sunder→BSh | **11.13s** | 9/15 (`8.16s`) | 4/6 (`16.45s`) | 1/6 (`—`) | BSh:`1`(`91.9%`) Sun:`6` SS:`0` BR:`1` MRP:`0` BHB:`0` Reck:`0` | `01:18.58→01:29.71` (**`11.13s` tail idle**: sat full `8.01s` `Piercing Wail [1287735]` at `+01:20.03` with **0 Berserker Rage**!), `00:45.67→00:51.96` (`6.29s` `Boiling Scream` + target swap to Kathris) |
| **F41 Kathris** | 89.2 | 47 (52.7%) | 65 (29.1) | `0.46s`: Battle→Zerk→Battle→Rend→Spear | 2.15s | 8/23 (`12.30s`) | 3/9 (`22.71s`) | 3/9 (`40.33s`) | BSh:`0`(**0%**) Sun:`6` SS:`0` BR:`3` MRP:`0` BHB:`0` Reck:`0` | 3× `Soul Tether` transitions (`00:28.21→00:40.69` `12.48s`, `01:09.57→01:19.14` `9.57s`, `01:53.75→02:01.64` `7.89s`), `01:25.06→01:32.76` (`7.71s` after `Shadow Vent`), `01:41.46→01:46.53` (`5.07s` Execute gap), `00:12.12` cancelled Slam |
| **F43 Council** | 168.0 | 112 (66.7%) | 165 (39.3) | `0.96s`: Battle→EmeraldWk→Charge→Rend→Sunder | 2.34s | 20/42 (`12.51s`) | 6/17 (`38.20s`) | 9/17 (`24.65s`) | BSh:`0`(**0%**) Sun:**`25`** SS:`1` BR:`3` MRP:`0` BHB:`0` Reck:`0` | **Pummel-camping freezes:** `03:51.90→03:57.13` (`5.23s` Exec→Pummel), `00:38.51→00:42.23` (`3.72s` HS→Pummel), `01:21.75→01:25.45` (`3.70s` HS→wrong-boss Pummel!), `01:44.24→01:47.36` (`3.12s`), `01:00.40→01:03.50` (`3.10s`); `03:23.72→03:27.36` (`3.64s` Defensive→Zerk stance fumble!) |
| **F44 Nythus** | 148.2 | 108 (72.9%) | 147 (39.7) | `1.23s`: BR→**WW (ST!)**→BSh→RS→Battle→Rend | 1.12s | 25/38 (`7.31s`) | 13/15 (`16.74s`) | 11/15 (`21.44s`) | BSh:`1`(`98.3%`) Sun:`3` SS:`1` BR:`4` MRP:`0` BHB:`1` Reck:`0` | `00:29.62→00:39.89` (`4.01s` + `6.26s` = `10.27s` during `Crushing Bramble`/`Breath`), **`01:25.69→01:32.31` (`3.22s` + `3.40s` = `6.62s` dead INSIDE +100% dmg `Dreamless Waking`!)**, `02:48.76→02:52.80` (`4.04s` NONE), `03:02.40→03:06.76` (`4.36s` Brambles) |
| **F46 Wild King** | 146.8 | 101 (68.8%) | 130 (35.4) | `1.06s`: Zerk→BR→Battle→Rend→Sunder | 0.60s | 23/37 (`7.47s`) | 11/15 (`19.16s`) | 8/15 (`27.17s`) | BSh:`1`(`98.7%`) Sun:`4` SS:`2` BR:`3` MRP:`0` BHB:`1` Reck:`1` | `02:08.07→02:20.87` (`12.80s` `Wild Form`/`Fixate` transition), `01:11.08→01:18.11` (`7.03s` **cancelled `Slam`** into `Savage Slam`!), `01:59.53→02:05.54` (`6.00s` MS→MS during Fixate), `02:39.83→02:45.83` (**`6.00s` MS→MS pure rage/laziness!**), `01:21.69→01:27.23` (`5.54s`) |

### 2.3 Cancelled Casts (`B` without completion / recast restarts)
Across the entire raid, Gondor logged **8 begin-cast interrupts/restarts**:
- **Bosses (3):** `F20 +00:56.62` (`Slam` interrupted/recast at `+00:58.93`), `F41 +00:12.12` (`Slam` interrupted/recast at `+00:13.02`), and **`F46 +01:11.08`** (`Slam` cancelled right into a `7.03s` dead gap until `+01:18.11`!).
- **Trash (5):** `Slam` cancels on `F6 +01:07.70`, `F22 +02:10.43`, `F25 +00:13.08`, `F28 +01:51.14`, plus a **`Dense Sharpening Stone [16641]` cancelled mid-combat on `F35 +00:00.66`** (`0.0` DPS on that pull!).

### 2.4 Major Cooldown, Potion & Trinket Alignment Forensics
- **`Recklessness [1719]` (2 casts in 93.6 minutes!):** Cast ONLY at `F14 +01:19.15` (followed immediately by a **`4.05s` dead gap at `+01:23.09→+01:27.14`** right inside the 15s 100%-crit window, with **no Mighty Rage Potion** and **no Battle Shout**) and `F46 +03:03.36` (during Execute, **after both Mongoose and Elixir of Giants had already expired**, with **no Mighty Rage Potion** and `Blackhand's Breadth` burned 85s earlier at `+01:38.75`). Never used on `F1 Bandalar`, `F27`, `F43`, or `F44`!
- **`Retaliation [20230]` (0 casts all night!):** Compare `#1` Arms `Ahl Aundoh` on Bandalar: popped `Retaliation` into `Force of Nature` Treants for **11,889 damage (`123.0 DPS`, 90.9% crit)**—nearly 1/7th of Gondor's entire Bandalar DPS from a single button Gondor never pressed once in Hyjal.
- **`Berserker Rage [18499]` (2 casts all night!):** Only at `F9 +02:22.88` (6.4s before kill) and `F41 +01:35.21`. Never pressed to break **`Piercing Wail [1287735]`** (`8.01s` lockout ending F36 Gharalis!) or **`Gruesome Wail [1271848]`** on F30 Gloomlurker, nor for rage generation during raid AoE (`Bandalar Thorns Aura`, `Decay Mycosis`, `Nythus Rootbound Agony`).
- **`Mighty Rage Potion [17528]` (6 of 13 bosses — 0 on the final 5 bosses!):**
  - Used on `F1 (+01:39.27, 85.2%)`, `F7 (+00:28.73, 39.0%)`, `F9 (+01:19.69, 53.4%)`, `F24 (+02:35.31, 69.3% — immediately ate a 3.20s gap into Cyclone!)`, `F27 (+01:53.29, 86.6% — synced with BHB for his 95 parse!)`, `F30 (+01:57.08, 95.0% — ONLY 6.16s before boss died, wasting 69% of the 20s potion!)`.
  - **Completely skipped** on `F14, F20 (could have been a Major Healing Potion to save his life!), F36, F41, F43, F44, F46`—including all three 3.7–4.2 minute Rootspire end-bosses!
- **`Blackhand's Breadth [1318944]` (Shared 20s Enemy Debuff — 8 boss casts, 3 severely mistimed):**
  - Skipped entirely on `F1, F20, F36, F41, F43` (note F43 Council had only **7.94% raid-wide BHB uptime**—one activation across 4m12s!).
  - **`F7 Ancient of Decay`:** Popped at **`+01:11.31` (96.7%) — 2.43 seconds before boss death**, wasting 17.6s of the debuff!
  - **`F44 Nythus`:** Popped at **`+01:39.77` — 3.93 seconds AFTER the 10s +100% damage `Dreamless Waking [1270648]` (`01:25.84–01:35.84`) expired!**
  - **`F46 Wild King`:** Popped at `+01:38.75`, completely desynced from `Recklessness` (`+03:03.36`).

### 2.5 All 25 Hyjal Trash Pulls Participation & Dead-Time Audit

Gondor logged **457.88s of dead gaps (`>2.5s`)** across `1,172.42s` of trash combat (**39.1% of total trash time** in dead gaps, `57.7%` On-GCD efficiency, `33.4` CPM), including **4 zero-DPS pulls** (`F15, F29, F33, F35`), mid-combat elixir drinking (`F22`), and mid-combat sharpening stone cancellation (`F35`):

| Fight | Trash Pull | Dur (s) | DPS | Active % | Raid Rank | Casts (CPM) | Open (s) | Tail (s) | Gaps >2.5s (Cnt / Sec) | MS / WW / SS / Clv / Exe / Pum / Sun | Forensic Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **F3** | Steelbark Ancient | 54.41 | 208.6 | 93.97% | 11 | 37 (40.8) | 1.42 | 1.32 | 3 / 8.70s | 7 / 1 / 1 / 0 / 2 / 0 / 3 | Solid cadence; low DPS due to high-armor single ancient |
| **F4** | Druid of the Claw | 115.94 | 472.2 | 86.22% | 12 | 73 (37.8) | 2.07 | 1.13 | 10 / 36.93s | 10 / 5 / 1 / 2 / 7 / **2** / 4 | 1 `Wrath` kick (`+01:39.28`); only 1 SS in 116s; `6.10s` & `5.42s` gaps |
| **F5** | Druid of the Claw | 25.70 | 663.5 | 78.63% | 10 | 15 (35.0) | 3.27 | 1.22 | 2 / 6.00s | 2 / 0 / 1 / 2 / 2 / 0 / 0 | 3.27s late opener; good SS+Cleave burst |
| **F6** | Druid of the Claw | 71.42 | 421.1 | 79.51% | 11 | 39 (32.8) | 3.02 | 1.52 | 8 / 30.21s | 5 / 4 / 2 / 2 / 2 / **1** / 3 | `Wrath` kick (`+01:03.20`); 2 SS; cancelled `Slam` `+01:07.70`; `6.26s` gap |
| **F10** | Huntress | 3.21 | 108.4 | 0.00% | 9 | 5 (93.4) | 0.03 | 1.13 | 0 / 0.00s | 0 / 1 / 0 / 0 / 0 / 0 / 0 | Instant snap pull (3s mob); hit Defensive Stance `+00:00.78` |
| **F11** | Blackthorne Sentinel | 39.37 | 470.7 | 93.31% | 10 | 21 (32.0) | 1.88 | 0.06 | 4 / 16.41s | 4 / 0 / 1 / 1 / 3 / 0 / 0 | 0 Whirlwinds; `6.17s` & `4.56s` gaps |
| **F12** | Druid of the Claw | 38.93 | 665.6 | 91.13% | 10 | 29 (44.7) | 1.92 | 1.04 | **0 / 0.00s** | 5 / 3 / 0 / 1 / 2 / 0 / 6 | Cleanest trash pull (0 dead gaps, 44.7 CPM, `Charge Stun` interrupt), but 6 Sunders |
| **F13** | Druid of the Claw | 56.79 | 585.9 | 93.91% | 10 | 32 (33.8) | 0.33 | 2.15 | 4 / 18.11s | 6 / 1 / 2 / 2 / 1 / 0 / 1 | 0.33s snappy pull + 2 SS; `8.32s` dead gap (`00:26.33→00:34.65`) |
| **F15** | Lady Starsong / Elder... | 11.65 | **0.0** | **0%** | — | **0 (0.0)** | NONE | NONE | 0 / 0.00s | 0 / 0 / 0 / 0 / 0 / 0 / 0 | **100% AFK / ZERO PARTICIPATION** |
| **F16** | Lady Starsong / Elder | 17.14 | 494.6 | 89.12% | 9 | 15 (52.5) | 1.03 | 0.03 | 1 / 3.30s | 1 / 0 / 0 / 0 / 1 / 0 / **5** | Spent 5 of 15 casts on Sunder Armor during a 17s pull! |
| **F17** | Blackthorne Sentinel | 28.86 | 535.8 | 79.74% | 9 | 19 (39.5) | 4.51 | 0.40 | 2 / 8.30s | 3 / 2 / 1 / 1 / 2 / 0 / 0 | 4.51s late pull; solid cleave once engaged |
| **F18** | Ancient Protector | 30.36 | 549.5 | 80.97% | 9 | 18 (35.6) | 3.42 | 0.85 | 2 / 7.30s | 1 / 0 / 1 / 0 / 1 / 0 / **5** | 3.42s late; 5 Sunders, 1 MS on 30s pull |
| **F19** | Elder Frostsaber | 83.84 | 614.0 | 82.08% | 10 | 44 (31.5) | **6.53** | **8.11** | 10 / 42.91s | 6 / 2 / 1 / 5 / 3 / 0 / 1 | **6.53s late opener + 8.11s tail AFK + `7.29s` mid-pull gap** (`51.2%` dead!) |
| **F22** | Snow Giant | 159.36 | 358.5 | **67.91%** | 11 | 70 (26.4) | **4.99** | 0.60 | **15 / 88.73s** | 9 / 5 / **0** / 2 / 7 / 0 / 6 | **Worst trash pull:** drank `Mongoose` (`+00:11.10`) & `Giants` (`+00:14.64`) **MID-COMBAT**, 0 SS, `14.59s`, `14.52s`, `12.45s` gaps, cancelled `Slam` |
| **F23** | Stone Giant | 44.60 | 475.5 | 93.30% | 11 | 28 (37.7) | 2.04 | 0.06 | 4 / 14.80s | 4 / 1 / 0 / 2 / 2 / 0 / 3 | 0 SS; moderate cadence |
| **F25** | Blackthorne Ranger | 34.54 | 563.8 | 85.99% | 10 | 17 (29.5) | 3.36 | 0.46 | 4 / 15.81s | 2 / 2 / 0 / 1 / 3 / 0 / 0 | 3.36s late; cancelled `Slam` `+00:13.08`; 0 SS |
| **F26** | Snow Giant | 16.66 | 531.9 | 62.98% | 10 | 12 (43.2) | 2.94 | 1.00 | 1 / 2.90s | 1 / 0 / 0 / 0 / 1 / 0 / 3 | 2.94s late; 3 Sunders in 16.7s |
| **F28** | Lady Starsong / Elder... | 111.89 | 466.3 | 79.21% | 12 | 56 (30.0) | **5.17** | 0.08 | **12 / 56.52s** | 11 / **0** / 1 / **0** / 7 / **1** / 2 | Clutch `Shadow Bolt Volley` kick (`+01:47.60`), but **0 WW & 0 Cleave**, `14.76s` gap (`00:47.06→01:01.83`), `5.17s` late, cancelled `Slam` |
| **F29** | Old Gloomlurker (pack) | 8.72 | **0.0** | **0%** | — | 1 (6.9) | 3.25 | 5.47 | 2 / 8.72s | 0 / 0 / 0 / 0 / 0 / 0 / 0 | **ZERO DAMAGE:** only pressed `Berserker Stance` at `+00:03.25` |
| **F33** | Underdusk Frenzy | 5.43 | **0.0** | **0%** | — | **0 (0.0)** | NONE | NONE | 0 / 0.00s | 0 / 0 / 0 / 0 / 0 / 0 / 0 | **100% AFK / ZERO PARTICIPATION** |
| **F35** | Underdusk Frenzy | 5.05 | **0.0** | **0%** | — | 1 (11.9) | 0.61 | 4.39 | 1 / 4.39s | 0 / 0 / 0 / 0 / 0 / 0 / 0 | **ZERO DAMAGE:** applied/cancelled `Dense Sharpening Stone` mid-pull (`+00:00.61`) |
| **F37** | Ancient Protector | 95.65 | 427.7 | 92.32% | 12 | 50 (31.4) | **4.73** | 0.33 | **10 / 49.06s** | 8 / 1 / 1 / 0 / 1 / **1** / 4 | `Wrath` kick (`+00:07.21`); `8.31s`, `8.13s`, `8.08s` dead gaps (`51.3%` dead!) |
| **F38** | Stone Giant | 26.19 | 494.7 | 86.49% | 11 | 15 (34.4) | 0.94 | 1.45 | 2 / 6.50s | 2 / 0 / 0 / 0 / 1 / 0 / **5** | 5 Sunders in 26s pull! |
| **F39** | Druid of the Claw | 52.78 | 565.8 | 95.08% | 11 | 33 (37.5) | 1.46 | 3.33 | 6 / 20.51s | 6 / 1 / 1 / 3 / 1 / 0 / 2 | `6.40s` Execute→Charge gap (`00:20.04→00:26.44`), `3.33s` tail idle |
| **F40** | Druid of the Claw | 33.93 | **704.6** | 92.36% | 11 | 22 (38.9) | 1.85 | 0.33 | 3 / 11.70s | 4 / 3 / 0 / 4 / 3 / 0 / 1 | Highest trash DPS (`704.6`) thanks to 3 WW + 4 Cleaves; still 0 SS |

---

## Section 3: Spec-Specific Deep Forensic Audits & `#1` Forever Benchmark Diff

> **Raid Mirror Note:** Gondor was the raid's sole DPS Warrior (`Dingyy Il` ran Protection `1/18/32`), so there is no same-raid Arms mirror. Instead, we benchmark Gondor directly against **all three `#1` Zone 3002 Forever Arms Warriors** — who run his **exact same `32/18/1` talent tree** — plus `#1` Fury on Bandalar (`Imlomu Warr`, `18/33/0`, `1,808.5 DPS`).

### 3.1 Talent Tree Audit: 100% Identical `32/18/1` Build vs ALL THREE `#1` Arms Warriors
Every single talent point in Gondor's `32/18/1` build (`F1`, `F24`, `F46` unchanged) is **100% point-for-point identical** to `#1` Bandalar (`Ahl Aundoh`), `#1` Council (`Shoop Shanghai`), and `#1` Wild King (`Dax Xo`):
- **Arms (32):** `3/3 Improved Heroic Strike [12282]`, `3/3 Improved Rend [12286]`, `3/3 Improved Tactical Mastery [12295]`, `2/2 Improved Overpower [12290]`, `1/1 Anger Management [12296]`, `3/3 Deep Wounds [12834]`, `2/2 Impale [16493]`, `3/3 Two-Handed Weapon Specialization [12163]`, `1/1 Spearing Strike [1310222]`, `2/2 Bloodthrill [1289682]`, `2/2 Improved Slam [12862]`, `1/1 Sweeping Strikes [12292]`, `5/5 Weaponmaster [1290261]`, `1/1 Mortal Strike [12294]`.
- **Fury (18):** `5/5 Cruelty [12320]`, `5/5 Unbridled Wrath [12322]`, `2/2 Improved Execute [20502]`, `5/5 Enrage [12317]`, `1/1 Reckless Swings [1329555]`.
- **Protection (1):** `1/2 Improved Bloodrage [12301]`.

**Verdict:** Your spec is **zero percent** of the problem. The entire `456–854 DPS` gap to `#1` Arms comes purely from **rotation/CPM execution, cleave cooldown usage, Barkskin target-selection, Battle Shout uptime, consumables, and enchants/gear**.

### 3.2 Direct `#1` Forever Arms Benchmark Diffs (Exact CPM & DPS Breakdown)

#### A. Why `#1` Arms (`Ahl Aundoh`, `32/18/1`) Hit `1,710.9 DPS` on Bandalar vs Gondor's `857.4 DPS` (`-853.5 DPS`!)
| Metric / Ability | Gondor (`116.5s`, ilvl 61 `Destiny`) | `#1` Arms `Ahl Aundoh` (`96.6s`, ilvl 65 `Temerabor`) | `#1` Fury `Imlomu Warr` (`114.9s`, ilvl 65 DW) | Where the `853.5 DPS` Gap Lives |
|---|---:|---:|---:|---|
| **Total DPS / CPM** | `857.4` / `41.2` | `1,710.9` / `59.6` | `1,808.5` / `59.5` | **-18.4 CPM**; Gondor played Bandalar like pure ST while #1 farmed Treants |
| **Mortal Strike `[21553]`** | 14 (`7.2` CPM) — `152.5 DPS` (`1.4k`, 23.1% crit) | 12 (`7.5` CPM) — `220.4 DPS` (`1.8k`, 41.7% crit) | — | `-67.9 DPS`: weapon/stat diff + `0%` BShout + no Recklessness |
| **Whirlwind `[1680]`** | **2 (`1.0` CPM)** — `25.2 DPS` (6 hits) | **5 (`3.1` CPM)** — `152.5 DPS` (14 hits, 85.7% crit) | **14 (`7.3` CPM)** — `395.1 DPS` (90 hits) | **`-127.3 DPS`**: ignored `Force of Nature` Treants (`+00:20.80` & `+01:21.52`) |
| **Cleave `[20569]`** | 6 (`3.1` CPM) — `51.0 DPS` (9 hits, 11.1% crit) | 8 (`5.0` CPM) — `189.7 DPS` (15 hits, 80.0% crit) | 26 (`13.6` CPM) — `347.8 DPS` (52 hits) | **`-138.7 DPS`**: half the Cleave volume & no Recklessness crit window |
| **Sweeping Strikes `[12292]`** | **0 (`0.0` CPM)** — `0.0 DPS` | **2 (`1.2` CPM)** — `59.7 DPS` (`12723`+`26654`) | — | **`-59.7 DPS`**: zero SS pressed on a 2-wave Treant boss! |
| **Retaliation `[20230]`** | **0 (`0.0` CPM)** — `0.0 DPS` | **1 (`0.6` CPM)** — `123.0 DPS` (11 hits, 90.9% crit) | — | **`-123.0 DPS`**: #1 taunted/challenged Treants into `Retaliation` |
| **Slam `[1310200]`** | 5 (`2.6` CPM) — `41.0 DPS` | 7 (`4.3` CPM) — `79.0 DPS` | — | **`-38.0 DPS`**: -1.7 CPM Slam cadence |
| **Hamstring `[7373]` (WF Fish)** | 5 (`2.6` CPM) — `2.6 DPS` | **9 (`5.6` CPM)** — `5.2 DPS` | — | **-3.0 CPM** WF/Crusader/Enrage fishing filler |
| **Rend `[11574]`** | 4 (`2.1` CPM, 60.8% up) — `19.3 DPS` | 4 (`2.5` CPM, **86.9% up**) — `34.1 DPS` | 3 (`1.6` CPM) — `18.1 DPS` | `-14.8 DPS`: 26% lower Rend uptime = fewer critting ticks + fewer `Bloodthrill` procs |
| **Recklessness / Sapper / Elune's / Chili** | **0 / 0 / 0 / 0** | `1 / 1 (32.8 DPS) / 1 / Chili (3.6 DPS)` | `1 / 1+Dyn (71.2 DPS) / 1` | **`-36.4 DPS` direct** + massive indirect crit amplification from `Recklessness`+`Elune's Light` |
| **Melee + Windfury + Deep Wound** | `134.1 + 131.9 + 28.9 = 294.9 DPS` | `225.3 + 163.1 + 72.2 = 460.6 DPS` | `304.0 + 190.8 + 85.5 = 580.3 DPS` | **`-165.7 DPS`**: weapon (`Temerabor` ilvl 70 vs `Destiny` ilvl 57), `-113 Str / -104 Agi`, `0% BShout`, `2P T1 Haste`, `Elemental Stone (+2% Crit)` vs `+8` |

#### B. The Smoking Gun — Council of Thorns (`F43`, 9 Parse): Gondor (`Destiny`) vs `#1` `Shoop Shanghai` (**EXACT SAME `Destiny` SWORD!**)
This single comparison removes **100% of the weapon excuse**. Both Warriors ran **`32/18/1`** wielding **`Destiny` (ilvl 57)** (`ilvl 61` vs `ilvl 62`):

| Metric / Ability | Gondor (`251.9s`, `Destiny`) | `#1` `Shoop Shanghai` (`143.1s`, `Destiny`) | Forensic Root Cause of the **`-811.2 DPS`** Collapse |
|---|---:|---:|---|
| **Total DPS / CPM** | **`468.9`** (9 Parse) / `39.3` | **`1,280.1`** / `54.9` | `-15.6 CPM` + hitting `-75% DR` `Barkskin` + 25 wasted Sunder GCDs |
| **Battle Shout / LotP / Firewater / MRP** | **`0%` / `0%` / `0%` / `0`** | **`100%` / `99.0%` / `100%` / `1`** | Missing `+232 AP` (BShout), `+3% Crit` (LotP), `+35 AP` (Firewater), `+60 Str` (MRP) |
| **Battle Stance vs Berserker Stance** | **`32.7%` Bat / `65.8%` Zerk** | **`65.4%` Bat / `34.7%` Zerk** | Gondor camped Berserker waiting to Pummel, locking out OP/Spear/Rend/SS! |
| **Mortal Strike `[21553]`** | 20 (`4.8` CPM) — `50.6 DPS` (**`707.8` avg**, 5.6% crit) | 20 (`8.4` CPM) — `151.5 DPS` (**`1,355` avg**, 25.0% crit) | **Same sword, HALF avg hit (`708` vs `1,355`)!** Proves Gondor tunneled into Elder Sendariel's `Barkskin [1289128]` (`95.66%` uptime, `-75%` dmg taken)! |
| **Sweeping Strikes `[12292]`** | **1 (`0.2` CPM)** — **`2.1 DPS`** (`533` dmg) | **5 (`2.1` CPM)** — **`132.2 DPS`** (`18,926` dmg) | **`-130.1 DPS`** thrown away by not pressing SS on 30s CD on a 4-boss + Treant fight! |
| **Whirlwind `[1680]`** | 11 (`2.6` CPM, 36 hits) — `75.8 DPS` | 13 (`5.4` CPM, 47 hits) — `191.7 DPS` | **`-115.9 DPS`**: half the WW CPM (`2.6` vs `5.4`) |
| **Overpower `[11585]`** | 8 (`1.9` CPM) — `18.3 DPS` (`576.9` avg) | 12 (`5.0` CPM) — `98.8 DPS` (`1,179` avg) | **`-80.5 DPS`**: locked out by 65.8% Berserker camping + Barkskin DR |
| **Slam `[1310200]`** | 6 (`1.4` CPM) — `10.6 DPS` (`445.5` avg) | 10 (`4.2` CPM) — `73.0 DPS` (`1,045` avg) | **`-62.4 DPS`**: 1/3rd the Slam CPM + half avg hit into Barkskin |
| **Cleave `[20569]` vs Heroic Strike** | 9 Clv (`29.8 DPS`) + **23 HS** (`52.8 DPS`) | 9 Clv (`91.8 DPS`) + **0 HS** (`0 DPS`) | Gondor dumped rage into single-target `Heroic Strike` (`23` casts!) into Barkskin instead of cleaving! |
| **Sunder Armor `[11597]`** | **25 casts (`6.0` CPM — 37.5s of GCDs!!)** | **2 casts (`0.8` CPM)** | Catastrophic rage/GCD arson: 5 Sunders straight (`02:39.65–02:46.23`), 6 Sunders (`03:04.16–03:21.25`), **8 Sunders during Execute (`03:40.87–04:00.33`)** while boss Sunder uptime was `98.50%`! |
| **Pummel `[6552]` / Tranquility Tax** | **9 casts** (6 interrupts, 3 wasted incl. wrong target Sendariel `+01:25.45`) | 0 casts | Gondor stopped casting for `3.10s–5.23s` before 5 of his 9 Pummels (`03:51.90→03:57.13`, `00:38.51→00:42.23`, `01:21.75→01:25.45`, `01:44.24→01:47.36`, `01:00.40→01:03.50`), totaling **18.87s of pure Pummel-camping dead time**! |
| **Melee + Windfury + Deep Wound** | `85.2 + 75.1 + 19.2 = 179.5 DPS` | `162.2 + 184.3 + 47.9 = 394.4 DPS` | **`-214.9 DPS`** from Barkskin DR, missing BShout/LotP/Firewater, and `+2% Crit` stone |

#### C. Single-Target Benchmark — The Wild King (`F46`, 59 Parse): Gondor vs `#1` `Dax Xo` (`32/18/1`)
| Metric / Ability | Gondor (`220.1s`, `767.3 DPS`) | `#1` `Dax Xo` (`180.6s`, `1,223.6 DPS`) | Key Takeaway |
|---|---:|---:|---|
| **CPM / Battle Stance %** | `35.4` CPM / `84.5%` Battle | `47.8` CPM / `87.8%` Battle | **-12.4 CPM**: Gondor lost `73.00s` to 16 dead gaps (`12.80s` at `02:08.07`, `7.03s` cancelled Slam at `01:11.08`, two `6.00s` MS→MS gaps) |
| **Mortal Strike `[21553]`** | 23 (`6.3` CPM, **17.4% miss**) — `134.7 DPS` | 25 (`8.3` CPM, **0% miss**) — `232.9 DPS` | **`-98.2 DPS`**: `-2.0 CPM` + 4 missed/dodged/parried MS casts! |
| **Hamstring `[7373]` (WF Fish)** | 7 (`1.9` CPM) -> `32` WF hits (`131.8 DPS`) | **22 (`7.3` CPM)** -> `39` WF hits (`225.4 DPS`) | **`-93.6 WF DPS`**: Dax aggressively fishes Windfury/Overpower with Hamstring between MS/Slam CDs |
| **Heroic Strike / Slam / Overpower** | `4.4` HS / `1.9` Slam / `2.7` OP (`148.5 DPS`) | `6.3` HS / `3.7` Slam / `4.0` OP (`279.8 DPS`) | **`-131.3 DPS`**: Slam (`-1.8 CPM`) + OP (`-1.3 CPM`) + HS (`-1.9 CPM`) |
| **Execute `[20647]`** | **21 (`5.7` CPM, 61.1% crit)** — **`129.1 DPS`** | 12 (`4.0` CPM, 75.0% crit) — `132.0 DPS` | **Strength:** Matched #1 Execute DPS despite expired Mongoose/Giants & 0 MRP! |
| **Elixirs / Potions** | **Mongoose expired `59.8%`, Giants expired `61.4%`, 0 Firewater, 0 MRP** | **100% Mongoose, 100% Juju Power (+30 Str), 100% Firewater, 1 MRP, 1 Sapper** | Ran final 85s (including `Recklessness` + 21 Executes!) stripped of `+25 Str, +25 Agi, +2% Crit, +35 AP`! |

### 3.3 Gear, Enchant, Weapon Stone & Exact-`sp=` Consumable Audit (F1 == F24 == F46: Zero Gear Swaps)

**Gear Snapshot (`F1 = F24 = F46`, `ilvl 61`, `Str 399 / Agi 199 / Crit 119` vs `#1` Arms `Str 455–512 / Agi 292–312 / Crit 98–147`):**
- **3 Completely Unenchanted Slots (All 13 Bosses):**
  1. **`Head` — `Eye of Rend` (ilvl 63):** **UNENCHANTED** *(all 3 `#1` Arms run `Attack Speed +1%` or `Strength +8` on `Lionheart Helm`)*.
  2. **`Legs` — `Devilsaur Leggings` (ilvl 60):** **UNENCHANTED** *(all 3 `#1` Arms run `Attack Speed +1%` or `Strength +8`)*.
  3. **`Feet` — `Greaves of Glory` (ilvl 70 BiS!):** **UNENCHANTED** *(missing `Agility +7` or `Minor Speed` — inexcusable on an ilvl 70 Tier piece!)*.
- **3 Suboptimal Enchants / Temp Stones:**
  4. **`Wrist` — `Vambraces of the Sadist` (ilvl 60):** **`Stamina +9`** instead of **`Strength +9`** *(all 4 `#1` Warriors run `Strength +9`)*.
  5. **`Chest` — `Timbermaw Tunic` (ilvl 61):** **`All Stats +3`** instead of **`All Stats +4`**.
  6. **`Weapon Temp` — `Destiny` (ilvl 57, `Crusader`):** **`Sharpened +8` (`Dense Sharpening Stone [16641]`)** instead of **`Critical +2%` (`Elemental Sharpening Stone`)** — **4 out of 4 `#1` Warriors** (including `Shoop Shanghai` on `Destiny`!) run `+2% Crit` because 2% crit feeds `Impale`, `Deep Wounds`, `Enrage`, and `Flurry` far harder than +8 flat damage.
- **Zero Gear Swaps (`F1 -> F24 -> F46`):** Never swapped in `Heart of Wyrmthalak` / proc trinkets or ranged scope (`Riphook` has no scope, vs `Dax Xo`'s `+7 Damage` scope).

**Exact-`sp=` Consumable Audit (All 13 Bosses):**
| Consumable (Exact `sp=`) | Gondor Coverage (13 Bosses) | `#1` Forever Arms Standard | Specific Failures |
|---|---|---|---|
| **Flask of Natural Aggression `[1293741]`** | **13/13 (100%)** | 100% | **Elite** — zero lapses |
| **Well Fed Stat Food `[1248422]`** | **12/13 (92.3%)** | 100% | **MISSING on `F41 Kathris`** (`0%` stat food & `0%` XP food!) |
| **Elixir of the Mongoose `[17538]`** | 12/13 full, **1 mid-fight expire** | 100% | **Expired at `59.76%` on `F46 Wild King`** (`~02:11.5`); drank **mid-combat** on `F22 +00:11.10` |
| **Elixir of Giants / Greater Strength `[11405]`** | 12/13 full, **1 mid-fight expire** | 100% (`Juju Power [16323]` = `+30 Str` vs `+25`) | **Expired at `61.37%` on `F46 Wild King`** (`~02:15.1`); drank **mid-combat** on `F22 +00:14.64` |
| **Winterfall Firewater `[17038]`** | **9/13 (69.2%)** | 100% | **MISSING on ALL 4 final bosses (`F41, F43, F44, F46`)!** |
| **Mighty Rage Potion `[17528]`** | **6/13 (46.2%)** | 100% (1–2/boss) | **0 uses on `F14, F20, F36, F41, F43, F44, F46`**; wasted on `F30` with 6.2s left |
| **Dragonbreath Chili `[15851]`** | **0/13 (0%)** | 100% (stacks ON TOP of `Well Fed`!) | Free passive fire proc skipped all night (`1.2–7.9 DPS`) |
| **Rage of Ages `[10667]` / Phalanx `[1250920]` / Rumsey `[25804]`** | **0/13 (0%)** | Standard on `#1` parses | Missing `+25 Str` Blasted Lands buff (`Ahl Aundoh`) + survival buffs |
| **Goblin Sapper Charge `[13241]` / Dense Dynamite** | **0/13 (0%)** | 100% (`6.4–46.7 DPS` on cleave bosses) | Zero Engineering burst on Bandalar, Battalion, Council, Ala'ro |

### 3.4 Battle Shout Crisis (`46.87%` Boss Uptime) & Avoidance / Frontal Parry Audit
- **Battle Shout `[11551]` Catastrophe:** Weighted boss uptime was **`46.87%` (`927.89s / 1,979.54s`)** with **`0.00%` uptime on 7 of 13 bosses (`F1, F7, F14, F27, F30, F41, F43` = `978.44s` / `49.4%` of all boss combat)**. On `F43 Council`, raid-wide Battle Shout was `82.10%` (from Prot Warrior `Dingyy Il` in the tank group) while Gondor had `0.00%`, proving Gondor was the **sole Warrior in the Windfury melee DPS party** (`Windfury Totem` was his `#2` damage source all night at `245,972` dmg / `13.43%`). Skipping Battle Shout deprived himself and up to 4 melee groupmates of `+232 AP` (`~928–1,160 raid AP`) for half the raid.
- **Sunder Armor `[11597]` Over-Casting:** Gondor spent **`147` GCDs (`93` on bosses, `54` on trash)** casting Sunder Armor—including `25` on `F43 Council` (`98.5%` boss Sunder uptime), `11` on `F14 Sylvestris` (`98.6%`), `10` on `F9 Battalion`, `9` on `F24 Ala'ro`, `6` on `F36 Gharalis`, and `6` on `F41 Kathris`. Compare `#1` Arms Warriors: `2` Sunders on Bandalar, `2` on Council, `3` on Wild King—apply 1–2 on pull to help the tank reach 5 stacks, then **never waste another GCD on Sunder** unless stacks are actually dropping.
- **Miss / Dodge / Parry Audit (Hit & Positioning):** Across all combat, Gondor suffered **`8.16%` Mortal Strike avoidance (`259/282`)**, **`10.00%` Cleave (`81/90`)**, **`7.37%` Hamstring**, **`5.46%` Windfury**, **`5.19%` Execute**, and **`4.77%` Melee**. Spikes on **F9 Battalion (`40.00%` MS miss `6/10`, `14.29%` Melee)**, **F14 Sylvestris (`21.05%` MS `15/19`, `16.67%` WW)**, **F43 Council (`16.67%` Spear, `11.11%` Cleave, `10.00%` MS)**, and **F46 Wild King (`17.39%` MS `19/23`, `14.29%` Execute `18/21`, `11.11%` WF)** reflect a mix of **frontal parries on moving/turning mobs** (Battalion waves, Stormwraith, Wild King forms) and low gear Hit/expertise outside `5/5 Weaponmaster`. Stay glued behind bosses' rear `180°` arc to eliminate the `~14%` boss frontal parry table!

### 3.5 F20 Priestess of the Eclipse Death Forensics (`+01:13.67` — Preventable 55-HP Overkill!)
Gondor's lone death of the night tanked his `F20` parse to **29 (`445.8 DPS`)** and was **100% survivable**:
- **`+00:47.79 → +00:57.79`:** Took 6 ticks of `Collapsing Star [1271414]` (`~500` each; first 3 absorbed by Orianna's `PW:S`), sitting healthy at **`7,197 / 7,364 HP`** at `+00:58.44`.
- **`+00:59.63`:** `Lunar Mark [1271351]` begins ticking every `1.00s` for `~700` Arcane damage (`22` ticks total = `15,406` dmg).
- **`+01:02.43`:** Gondor casts `Mortal Strike` (`HP = 5,075/7,364`) — **HIS FINAL CAST OF THE FIGHT**, **11.24 seconds before dying!** He stood/ran doing ZERO abilities from `+01:02.43` to `+01:13.67`.
- **`+01:06.84`:** Healers top him to **`7,074 / 7,364 HP`** (`96.1%` HP) via Orianna's `Flash Heal` (`2,043`) + Jet Lagg's `Regrowth` (`1,370`).
- **`+01:07.64 → +01:13.64` (Final 6.00s, `0` direct heals):** Eats 7 ticks of `Lunar Mark` (`~700` each = `4,843` dmg) **PLUS two `Lunar Cascade [1294848]` hits** (`+01:09.21` for `1,415` dmg; `+01:12.20` for `1,504` dmg = `2,919` dmg). Only two `344`-HP `Regrowth` HoT ticks land (`+01:09.84`, `+01:12.84`).
- **`+01:13.64` (`+01:13.67` DEATH):** Final `Lunar Mark` hits for **`664` (`55` OVERKILL!)** -> `0 / 7,364 HP`.
- **Two Personal Saves Unused:** (1) Gondor had **NOT popped a potion on F20** (`0` Mighty Rage, `0` Healing Pot) — a single **Major Healing Potion** (`+1,050–1,750 HP`) or **Healthstone** (`+1,200 HP`) anywhere between `+01:09.21` (`4,251 HP`) and `+01:12.84` (`664 HP`) saves him by `1,000+ HP`. (2) Because he wasn't casting anyway after `+01:02.43`, pressing **`Defensive Stance [71]`** (`-10%` all damage taken) would have mitigated `~780+` damage over those 6 seconds alone—easily erasing a **55-HP overkill**!

---

## Section 4: Legitimate Data-Backed Strengths

1. **Carried Raid Interrupt Duty (`12 / 26` = `46.2%` of Entire Raid):** Led the entire 20-man roster in interrupts—more than double Prot Warrior `Dingyy Il` (`5`) and triple `Mega Pìnt` (`4`) / `Mass Totems` (`3`). Landed **6 of 11 `Tranquility [1280634]` interrupts** on Council of Thorns (`F43`), stopped `Shriek [1269546]` on Kathris (`F41 +01:04.49`), and prevented `Shadow Bolt Volley [9081]` (`F28 +01:47.60`) and 3× `Wrath` casts on trash.
2. **Legitimate Top-Bracket Single-Target Execution on Clean Fights:** Delivered **95 parse** on Tracker Stillwind (`F27`, `861.8 DPS`, perfectly stacked `BHB` `+01:50.21` + `Mighty Rage` `+01:53.29`), **89 parse** on Ancient of Decay (`F7`, `780.3 DPS`, `85.4%` On-GCD efficiency, `45.6` CPM, only 1 dead gap), **84 parse** on Gharalis (`F36`, `689.7 DPS`), and **81 parse** on Sylvestris (`F14`, `830.1 DPS`).
3. **Elite Execute Finish on The Wild King (`F46`) & High Overpower Conversion:** Pumped **21 Executes (`129.1 DPS`, `61.1%` crit)** in the final 43s of `F46`—matching `#1` `Dax Xo`'s `132.0` Execute DPS while finishing **Rank 6 in the raid** despite expired elixirs. Across the full raid, landed `97/97` Overpowers at **`81.4%` crit** (`102.4k` dmg) with `100%` hit rate.
4. **Correct Meta `32/18/1` Talent Spec & `100%` Flask Commitment:** Matched all three `#1` Forever Arms Warriors point-for-point on talents (`Weaponmaster`, `Spearing Strike`, `Bloodthrill`, `Improved Slam`, `Reckless Swings`), kept **`Flask of Natural Aggression [1293741]` up 100.00% on all 13 bosses**, and opened within `0.46s–0.96s` of pull on 8 of 13 bosses (`F1, F7, F9, F14, F20, F27, F41, F43`).
5. **Strong Active Time on Core Bosses (`96–99%` on 10 of 13 Bosses):** Stayed engaged cleanly through heavy melee raid damage (`98.82%` Sylvestris, `98.70%` Nythus, `98.58%` Council, `98.57%` Tracker & Wild King) with only 1 death across the full 13/13 clear.

---

## Section 5: Brutally Honest Priority Action Plan (12 Timestamp-Backed Fixes)

1. **Maintain 100% `Battle Shout [11551]` Uptime for Your Windfury Group (Fix `0.00%` on 7/13 Bosses):**
   - **Evidence:** `0.00%` uptime on `F1, F7, F14, F27, F30, F41, F43` (`978.44s` = `49.4%` of all boss combat; `46.87%` overall). On `F43`, `Dingyy Il` kept Battle Shout up `82.1%` for his party while your melee group sat at `0%` for 4m12s.
   - **Fix:** Cast `Battle Shout` at `pull -5s` (with `Bloodrage` pre-pull) and refresh whenever `<10s` remains. Worth `+232 AP` (`~45–60` personal DPS + `~200–250` combined melee party DPS on every boss).
2. **Never Tunnel `Barkskin [1289128]` on Council (`F43` — 9 Parse) & Stop Camping Berserker Stance for Pummels:**
   - **Evidence:** Put `108/125` casts into Mave Whisperwind into Elder Sendariel's `95.66%`-uptime `Barkskin` (`-75%` dmg taken), cutting your `Mortal Strike` avg hit to **`707.8`** (vs `#1` `Shoop Shanghai`'s **`1,355`** with the *exact same `Destiny` sword!*). Camped Berserker Stance **`65.84%`** waiting `3.10s–5.23s` to Pummel (`03:51.90→03:57.13`, `00:38.51→00:42.23`, `01:21.75→01:25.45` — where you Pummeled the wrong boss Sendariel!).
   - **Fix:** Immediately swap off any Council member with `Barkskin` onto an unshielded boss or Treant stack. Stay in **Battle Stance (`65%+`)** running full MS/OP/Spear/Rend/SS rotation, and use a single `/cast [nostance:3] Berserker Stance; Pummel` macro on a `Mave` focus target when `Tranquility` starts (`0.5s` reaction, `0s` dead waiting). ROI: **`+500 to +700 DPS` on F43**.
3. **Press `Sweeping Strikes [12292]` on Cooldown (`30s` CD) + `Whirlwind [1680]` on Every Multi-Target Boss:**
   - **Evidence:** `0` Sweeping Strikes on `F1 Bandalar` (`Force of Nature` waves `+00:20.80` & `+01:21.52`, vs `#1` Ahl's `2 SS = 59.7 DPS` + `5 WW = 152.5 DPS`), `1` SS on `F43 Council` in `251.9s` (`2.1 DPS` vs `#1` Shoop's `5 SS = 132.2 DPS` + `13 WW = 191.7 DPS`), `1` SS on `F9 Battalion`, and `1` SS on `F24 Ala'ro` at `+03:36.58` (7s before kill).
   - **Fix:** Macro `Sweeping Strikes` (off-GCD!) immediately before `Whirlwind` + `Cleave` every time 2+ mobs are in range—first wave on Bandalar (`+00:22`), every `30s` on Council (`7–8` casts in a 4m fight!), and every multi-mob trash pack (`F4, F22, F28, F40`). ROI: **`+120 to +280 DPS` on cleave fights**.
4. **Stop Burning `93` Boss GCDs on `Sunder Armor [11597]` (`25` on Council Alone!):**
   - **Evidence:** `147` total Sunders (`93` boss / `54` trash), including **`25` Sunders on `F43 Council`** (`02:39.65–02:46.23` 5 straight; `03:40.87–04:00.33` 8 Sunders *during Execute phase!*), `11` on `F14`, `10` on `F9`, `9` on `F24`, `6` on `F36` & `F41`—all while boss Sunder uptime was `95–99%`.
   - **Fix:** Help stack `Sunder Armor` **1–2 times max on opener** (like `#1` Arms: `2` Bandalar, `2` Council, `3` Wild King), then remove Sunder from your rotation unless a boss actually drops to 0 stacks. Recovering `23` wasted GCDs on Council alone adds `~150+ DPS`.
5. **Fix Your End-of-Raid Consumable Collapse (`F41–F46`) & Never Pop Elixirs/Stones Mid-Combat:**
   - **Evidence:** `0` `Mighty Rage Potion [17528]` on **7 of 13 bosses** (`F14, F20, F36, F41, F43, F44, F46`); `0` `Winterfall Firewater [17038]` on the final 4 bosses (`F41–F46`); **0 `Well Fed` stat food** on `F41 Kathris`; **both `Mongoose` (`59.76%`) & `Elixir of Giants` (`61.37%`) expired mid-fight on `F46 Wild King`** before Execute; `0` `Dragonbreath Chili [15851]` all raid; drank elixirs mid-pull on `F22` (`+00:11.10`, `+00:14.64`) and sharpened mid-pull on `F35` (`+00:00.61`).
   - **Fix:** Refresh any elixir/food `<10m` remaining *before* pulling Rootspire (`F41–F46`). Bring `15+` `Mighty Rage Potions`, `Juju Power [16323]` (`+30 Str` > Giants `+25`), `Winterfall Firewater`, `Dragonbreath Chili` (stacks with `Well Fed`!), and `Rage of Ages [10667]`. ROI: **`+80 to +140 DPS` across F41–F46**.
6. **Enchant All 3 Bare Gear Slots & Upgrade Your Weapon Stone to `Elemental Sharpening Stone (+2% Crit)`:**
   - **Evidence:** `Head (Eye of Rend)`, `Legs (Devilsaur Leggings)`, and ilvl 70 BiS `Feet (Greaves of Glory)` are **completely unenchanted**; `Wrist` has `Stamina +9` instead of `Strength +9`; `Chest` has `All Stats +3` instead of `+4`; `Destiny` has `Dense Sharpening Stone (+8)` while **4/4 `#1` Warriors** (including `Shoop Shanghai` on `Destiny`) run **`Elemental Sharpening Stone (+2% Crit)`**.
   - **Fix:** Apply `Attack Speed +1%` or `Strength +8` to Head & Legs, `Agility +7` (or `Minor Speed`) to `Greaves of Glory`, `Strength +9` to Wrists, `All Stats +4` to Chest, and swap to `Elemental Sharpening Stone (+2% Crit)`. Instant permanent **`+45 to +65 DPS`** across every fight.
7. **Sync `Blackhand's Breadth [1318944]`, `Mighty Rage`, and `Recklessness [1719]` With Boss Burn Phases:**
   - **Evidence:** Only `2` `Recklessness` casts in 93.6m (`F14 +01:19.15` had a `4.05s` dead gap right inside it; `F46 +03:03.36` had expired elixirs & no MRP); `0` `Retaliation` casts (`#1` Bandalar got `123.0 DPS` from it!); on **`F44 Nythus` (26 parse)** you had **`6.62s` of dead gaps (`01:25.69→01:32.31`) inside the 10s +100% dmg `Dreamless Waking [1270648]`** and popped `BHB` at `+01:39.77` (**3.93s AFTER it ended!**); on `F7` popped `BHB` at `+01:11.31` (2.4s before kill); on `F30` popped `MRP` at `+01:57.08` (6.2s before kill).
   - **Fix:** Map major CDs before raid: **Bandalar** (`Retaliation` on Treant wave + `Recklessness`+`MRP`+`BHB` on Execute), **Sylvestris** (`Recklessness`+`MRP`+`SS` cleave), **Nythus** (bank 60+ rage at `+01:24`, stack `BHB`+`MRP`+`Recklessness` on `Dreamless Waking` `+01:25.84` with zero gaps!), **Wild King** (`BHB`+`MRP`+`Recklessness` at 20% Execute).
8. **Prevent Survivable Deaths With `Defensive Stance [71]` + Health Pot / Healthstone (`F20` 55-HP Overkill):**
   - **Evidence:** Died at `F20 +01:13.67` by **55 HP overkill** (`664` `Lunar Mark` hit) after `11.24s` of zero casts (`+01:02.43` last cast), with your **potion CD completely unused** and `0` `Defensive Stance` swaps (`-10%` DR would have saved `~780+` HP over the last 6s!).
   - **Fix:** Keybind a panic macro (`/cast Defensive Stance` + `/use Major Healing Potion` / `Healthstone`) for any time you drop below `40%` HP under heavy DoTs (`Lunar Mark`, `Mycosis`, `Rootbound Agony`)—staying alive for the final 22s of `F20` (Execute phase!) adds **`+200+ DPS`** to that parse alone.
9. **Default to Battle Stance (`75–88%`) & Fix `F41 Kathris` Stance/Rotation Collapse:**
   - **Evidence:** On `F41 Kathris` (`26` parse, `398.2 DPS`), you sat in **Berserker Stance `68.90%`**, locking yourself out of Battle Stance abilities and producing only **1 Overpower, 3 Spearing Strikes, 3 Rends, and 8 Mortal Strikes** in `133.8s`.
   - **Fix:** Camp **Battle Stance** (`80–88%` like `#1` Ahl `81.4%` & Dax `87.8%`) so `Rend [11574]` (`80%+` uptime -> `Bloodthrill` Overpower procs!), `Overpower [11585]` (5s CD, 81–100% crit!), and `Spearing Strike [1310222]` (15s CD rage generator!) fire on cooldown; dip into Berserker Stance *strictly* for `Whirlwind` (cleave), `Pummel`, `Berserker Rage`, or `Recklessness`, then return immediately.
10. **Raise Core CPM From `36.5` to `48–55+` With `Hamstring [7373]` WF-Fishing & Zero Raw `6.00s` Gaps:**
    - **Evidence:** On `F46 Wild King`, `#1` `Dax Xo` hit `47.8` CPM (`8.3` MS / `3.7` Slam / `7.3` Hamstring -> `39` WF procs = `225.4 DPS`) vs your `35.4` CPM (`6.3` MS / `1.9` Slam / `1.9` Hamstring -> `32` WF procs = `131.8 DPS`), two raw `6.00s` MS→MS gaps (`01:59.53→02:05.54`, `02:39.83→02:45.83`), and a cancelled `Slam` into a `7.03s` gap (`01:11.08→01:18.11`). Overall `Mortal Strike` averaged `7.3s–14.9s` between casts instead of `6.0s`.
    - **Fix:** Hit `Mortal Strike` strictly on `6.0s` CD, weave `Slam` (`1.0s` cast) right after a white swing without cancelling, keep `Rend` `>80%` uptime (not `46.8%` overall!), and fill empty high-rage Battle Stance GCDs with `Hamstring` to fish Windfury/Crusader/Destiny procs.
11. **Press `Berserker Rage [18499]` on Fear/Incapacitate Bosses & AoE Damage (`2` Casts All Night!):**
    - **Evidence:** Only `2` casts in 93.6 minutes (`F9 +02:22.88`, `F41 +01:35.21`). Ate the full `8.01s` `Piercing Wail [1287735]` at `F36 +01:20.03` (`11.13s` tail idle) and `Gruesome Wail` on `F30` without pressing it.
    - **Fix:** Stance-dance `Berserker Rage` immediately on `Piercing Wail` (`F36`) and `Gruesome Wail` (`F30`) to break CC instantly and turn raid AoE damage into free Execute/Heroic Strike rage.
12. **Eliminate Trash AFK & Late Openers (`457.88s` Trash Dead Gaps + `4` Zero-DPS Pulls):**
    - **Evidence:** `0.0 DPS` on `F15, F29, F33, F35`; `88.73s` dead gaps on `F22 Snow Giant` (`67.9%` active, mid-combat elixirs), `56.52s` on `F28` (`0` WW / `0` Cleave), `49.06s` on `F37`, `42.91s` on `F19` (`6.53s` late pull + `8.11s` tail AFK); `4.74s–6.53s` opener delays on `F19, F22, F24, F28, F30, F37`.
    - **Fix:** Pre-pot/re-stone *while running between packs*, stay on the tank's hip, `Charge` within `1.0s` of pull, open with `Sweeping Strikes` + `Whirlwind` + `Cleave` on multi-mob packs, and cut your `6` cancelled `Slam`s (`F6, F22, F25, F28, F46`) by timing `Slam` only when stationary.
