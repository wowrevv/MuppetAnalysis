# Doubt Cleanfuse — Arcane Mage Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** Classic+ Forever Hyjal Summit (Zone `3002`, 13/13 Clear) | **Player:** Doubt Cleanfuse (Gnome Arcane Mage, `32/16/3`, `ilvl 64`)  
**Totals:** `713.3` Boss DPS (`1,411,999` dmg over `32m 59.54s` | `5.97%` of `23,660,838` raid boss damage | `71.3` avg WCL parse, `92` best) · `347.2` Trash DPS (`407,032` dmg over `19m 32.42s`) · `577.0` Overall DPS (`1,819,031` total dmg) · `1` Death (`F44 Nythus`) · `8` Dispels (`0` Interrupts)  
**Benchmarks Used (All Three `#1` Zone 3002 Arcane Mages — Same `32/16/3` Tree Split):**
- **Bandalar (`F1`):** `Yurii Mage` (`Z1nmcLzp7RhGybjv`, F1, `173.21s`) — **`1,822.0` DPS** (`45.0` CPM, `ilvl 62`)
- **Council of Thorns (`F43`):** `Texas Holdems` (`bfw4dGPyMYa3Rz92`, F48, `330.54s`) — **`2,666.4` DPS** (`31.2` CPM, `ilvl 63`)
- **The Wild King (`F46`):** `Shio Brandrisk` (`B3XZYDHRdwtb8jf2`, F46, `200.27s`) — **`995.9` DPS** (`56.3` CPM, `ilvl 62`)

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

> **Forensic Methodology Note on Dead Gaps (`>2.5s`):** Raw combat-log timestamp deltas (`668.78s` across all 13 bosses) count every `2.95s` `Arcane Wrath [1326082]` hardcast (`B -> C`), every `2.95s` `Flamestrike [10216]` hardcast, and every `Evocation [12051]` channel as a `>2.5s` event gap. Subtracting active completed cast times and channels reveals **`270.01s` of TRUE Boss Dead-GCD Gaps** (`189.61s` while alive + `80.40s` dead on F44 Nythus) and **`491.36s` of TRUE Dead Time across the 22 real combat trash pulls** (`632.04s` including the `3` friendly NPC aura/RP logs `F15/F16/F28`). Both numbers are audited below so nothing is exaggerated or hidden.

| Fight | Encounter | Dur | Doubt DPS | WCL Parse | Raid Share | `#1` Zone 3002 DPS | Active % | GCD Eff. (`Busy / Dur`) | True Dead Gaps (`>2.5s`) | Deaths | Fight-Specific Forensic Headline |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **F1** | Bandalar, Summit Guardian | `116.50s` | `885.9` | **58** | `5.4%` | `1,822.0` | `94.73%` | `89.2%` | `0.00s` *(Raw `27.89s`)* | `0` | **`0%` Mage Armor**; `18.5s` late to Treant Wave 1 AoE; Evocated mid-Wave 2 Treants (`01:37.70`); `3` overwritten MB procs |
| **F7** | Ancient of Decay | `73.74s` | `786.4` | **86** | `5.6%` | — | `94.16%` | `84.4%` | `0.00s` *(Raw `17.66s`)* | `0` | Sharp `0.20s` opener & `55.3` CPM, but **forgot `Weakness Analyzer`** (off CD `2m45s`!) + `4` cancelled ABs + `2` dropped MB procs |
| **F9** | Time-Lost Battalion | `149.28s` | `678.9` | **90** | `6.3%` | — | `97.18%` | `75.7%` | `14.97s` *(Raw `41.45s`)* | `0` | Strong `90` parse despite **`11` cancelled casts** (triple-cancelled `Arcane Wrath` `01:15.86–01:17.63`, `1.42s` AB panic-cancel at `00:09.43`) |
| **F14** | Sylvestris and Stormwraith | `148.34s` | `652.8` | **72** | `4.9%` | — | `97.68%` | `84.9%` | `4.19s` *(Raw `36.59s`)* | `0` | **Tied #1 raid curse dispeller (`6` `Ruination`)**, but `3` sniped decurses, PoM `30.6s` outside AP, **`4` overwritten MB procs** |
| **F20** | Priestess of the Eclipse | `95.70s` | `624.4` | **71** | `5.2%` | — | `89.09%` | `66.9%` | `18.39s` *(Raw `36.07s`)* | `0` | Worst boss opener delay (`5.58s`), `33.9` CPM, `4` cancelled ABs, `1` clipped AM (`3w` at `01:07.83`) |
| **F24** | The Restoration of Ala'ro | `224.05s` | `553.4` | **71** | `6.5%` | — | `82.34%` | `69.9%` | `45.32s` *(Raw `83.62s`)* | `0` | Wave intermission gaps (`01:13–02:05`), **held AP/Eureka!/WA until `02:52.06`** (lost 2nd full CD cycle!), **`13` Rank 2 Fireballs** |
| **F27** | Tracker Stillwind | `130.87s` | `755.7` | **90** | `6.1%` | — | `96.28%` | `84.0%` | `8.32s` *(Raw `37.75s`)* | `0` | Strong `90` parse (`30%` AW crit, `41.7%` FB crit), though `6` Rank 2 Fireballs, `3` dropped MB procs, `1` clipped AM (`3w`) |
| **F30** | Old Gloomlurker | `123.24s` | `763.1` | **92** | `5.5%` | — | `98.09%` | `86.9%` | `3.75s` *(Raw `33.23s`)* | `0` | **Best parse of the night (`92`, `52.1` CPM)**; clean `100%` Mage Armor, only `3.75s` true gaps & `2` dropped MB procs |
| **F36** | Gharalis the Abyssal | `89.71s` | `623.0` | **65** | `5.6%` | — | `82.47%` | `69.9%` | `20.92s` *(Raw `38.59s`)* | `0` | **Applied `Imbue Greater Flame` (`00:01.10`) + `Wizard Oil` (`00:02.39–00:05.35`) MID-FIGHT!** Held AP until `00:57.31`; `8s` `Piercing Wail` at `01:20.03` |
| **F41** | Kathris the Haunted | `133.81s` | `705.9` | **83** | `6.6%` | — | `97.23%` | `81.8%` | `11.86s` *(Raw `35.44s`)* | `0` | **`0%` Mage Armor**; `2` clutch tank `Tortured Mind` dispels (`00:18.27/00:19.75`); PoM cast `77.1s` outside AP; `5` Rank 2 Fireballs |
| **F43** | Council of Thorns | `251.94s` | `1,107.9` | **79** | `9.2%` | `2,666.4` | `97.60%` | `80.7%` | `18.86s` *(Raw `71.46s`)* | `0` | **Pulled `0%` Mage Armor (`81.25s` bare, recast `01:21.25`)**; **never pressed 2nd AP/PoM** (`42s` unused!); `7.0` vs `#1` `14.0` AE targets/cast; `0` Cryoblast |
| **F44** | Nythus the Dreambound | `222.24s` | `540.8` | **16** | `4.6%` | — | `61.09%` | `53.4%` | `84.04s` *(Raw `114.49s`)* | **1** | **Preventable death at `02:22.77` (`7` ticks `Crushing Brambles`, `9.00s`, `0` Pot/HS/Mana Shield, `844` ovk)**; `80.40s` dead; held AP to `01:30.91` |
| **F46** | The Wild King | `220.13s` | `573.6` | **54** | `4.7%` | `995.9` | `98.28%` | `76.9%` | `39.38s` *(Raw `94.48s`)* | `0` | **`0%` Mage Armor, `0%` Cat Familiar, `0` Mana Pots/Gems/Runes**; held AP to `01:20.85` (lost 2nd AP/PoM!), desynced `Eureka!` `10s` early, **`0` AW in AP**, `9` cancels |
| **ALL BOSS** | **13 Hyjal Bosses Combined** | **`1,979.54s`** | **`713.3`** | **`71.3` avg** | **`5.97%`** | — | **`91.4%` avg** | **`76.1%`** | **`270.01s`** *(Raw `668.78s`)* | **`1`** | **`1,017.8 / 1,337.5` GCD-eq**; `58` cancelled casts; `23/124` MB procs dropped; `45` boss Rank 2 Fireballs; `0%` Mage Armor on 3 bosses |
| **ALL TRASH** | **25 Hyjal Trash Segments** | **`1,172.42s`** | **`347.2`** | — | — | — | `~47%` | — | **`632.04s`** *(`491.36s` real)* | `0` | **`394.5` DPS on 22 real combat pulls (`1,031.74s`)**; `5` real 0-dmg pulls (`78.42s`); `11.46s` avg opener delay (`F22` `01:16.53` AFK!); `60` Rank 2 Fireballs; `0` CDs |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2A. Complete 13-Boss GCD Cadence, Cancellation, Proc Waste & Cooldown Table

Doubt Cleanfuse has `20` Haste on gear, yielding a **`1.48s` hasted GCD** (verified directly from `casts_events`: `Arcane Blast [1239700]` median `1.48s`, `Pyroblast [18809]` median `1.48s`, `Fireball [143]` median `1.48s`, `Arcane Wrath [1326082]` & `Flamestrike [10216]` median `2.95s` = `2` GCDs, `Missile Barrage` `Arcane Missiles [10274]` = `5 × 0.50s = 2.50s` = `1.69` GCDs). Theoretical GCD-equivalents = `Dur / 1.48s`.

| Fight | Theo / Actual GCD-Eq | WCL CPM | Opener Delay | True Gaps `>2.5s` (Worst Timestamps & Verified Cause) | Cancelled Casts | Clipped AM | MB Dropped | AW Casts (`6.0s` CD) | FB Casts (`6.0s` CD) | Major CDs & Mana Tools (`MM:SS.ss`) |
| :--- | :---: | ---: | ---: | :--- | ---: | ---: | :---: | :---: | :---: | :--- |
| **F1 Bandalar** | `78.7 / 70.2` (`89.2%`) | `46.9` | `2.19s` | `0.00s` *(Clean continuous casting; `01:37.70–01:42.02` was `4.32s` clipped Evocation mid-Treants)* | `2` | `0` | `3/8` | `7` (`10.92s` med) | `8` (`13.63s` med) | `00:06.09` AP+Eur+WA; `00:20.38` PoM->Pyro (in AP); `00:59.80` Mana Ruby; `01:37.70` Evocation |
| **F7 Decay** | `49.8 / 42.0` (`84.4%`) | `55.3` | `0.20s` | `0.00s` *(Zero true gaps >2.5s)* | `4` | `0` | `2/8` | `7` (`9.96s` med) | `8` (`9.22s` med) | `00:13.11` Eur; `00:13.22` AP; `00:21.27` PoM->AW (in AP); **WA UNUSED!** |
| **F9 Battalion** | `100.9 / 76.3` (`75.7%`) | `42.2` | `2.06s` | `14.97s` (`01:57.45–02:02.59` `5.14s` post-FB idle; `01:23.28–01:26.90` `3.62s` AB->FS abort; `02:13.32–02:16.57` `3.25s`; `02:23.63–02:26.60` `2.97s`) | **`11`** | `1` (`4w`) | `1/8` | `9` (`15.02s` med) | `16` (`8.48s` med) | `00:13.65` AP+Eur+WA; `00:17.74` PoM->AW (in AP); `01:13.81` Mana Ruby; `01:14.26` Major Mana Pot |
| **F14 Sylvestris** | `100.2 / 85.1` (`84.9%`) | `48.1` | `0.35s` | `4.19s` (`02:04.98–02:09.17` `4.19s` between two `Remove Lesser Curse` casts while repositioning) | `4` | `1` (`1w`) | **`4/13`** | `12` (`12.24s` med) | `13` (`14.29s` med) | `00:13.23` AP+Eur+WA; **`00:43.84` PoM->AW (`30.6s` OUTSIDE AP)** |
| **F20 Eclipse** | `64.7 / 43.3` (`66.9%`) | `33.9` | **`5.58s`** | `18.39s` (`00:00.00–00:05.58` `5.58s` late opener; `00:19.51–00:23.07` `3.56s`; `01:08.83–01:12.24` `3.41s`; `01:12.24–01:15.28` `3.04s`; `01:30.43–01:33.24` `2.81s` — `Umbral Collapse` movement) | `4` | `1` (`3w`) | `0/3` | `7` (`13.12s` med) | `11` (`8.85s` med) | `00:11.69` AP+Eur+WA; `00:19.28` PoM->AW (in AP) |
| **F24 Ala'ro** | `151.4 / 105.7` (`69.9%`) | `41.2` | `2.02s` | `45.32s` (`01:47.32–02:04.92` `17.60s`, `01:26.66–01:34.38` `7.72s`, `01:13.34–01:20.44` `7.11s`, `01:38.81–01:45.04` `6.23s` — wave transition/RP pauses verified in `enemy_casts`) | `5` | `1` | `1/14` | `14` (`13.16s` med) | `19` (`10.54s` med) | `02:46.90` Mana Ruby; **`02:52.06` AP+Eur+WA (HELD `172s` — lost 2nd full CD cycle!)**; `02:57.31` PoM->AW |
| **F27 Stillwind** | `88.4 / 74.3` (`84.0%`) | `44.9` | `2.61s` | `8.32s` (`01:03.12–01:06.22` `3.09s` `Freezing Trap` / Blink; `01:42.03–01:44.64` `2.62s`; `00:00.00–00:02.61` `2.61s` opener) | `2` | `1` (`3w`) | `3/9` | `10` (`12.20s` med) | `13` (`9.80s` med) | `00:27.68` Eur; `00:27.73` AP+WA; `00:38.46` PoM->Pyro (in AP); `01:56.06` Mana Ruby |
| **F30 Gloomlurker** | `83.3 / 72.4` (`86.9%`) | `52.1` | `2.10s` | `3.75s` (`00:42.00–00:45.75` `3.75s` single rotational gap) | `3` | `1` (`4w`) | `2/11` | `11` (`10.31s` med) | `12` (`8.49s` med) | `00:28.64` AP+Eur+WA; `00:33.82` PoM->AW (in AP) |
| **F36 Gharalis** | `60.6 / 42.3` (`69.9%`) | `42.8` | `1.10s` | `20.92s` (`01:18.84–01:29.71` `10.87s` tail during `8.01s` `Piercing Wail [1287735]` CC at `01:20.03`; `00:46.39–00:51.10` `4.71s` + `00:51.10–00:53.84` `2.73s` `Blessed Water` transition; PLUS `00:01.10–00:05.35` wasted on **mid-fight `Imbue Greater Flame` + `Wizard Oil`**!) | `2` | `0` | `1/6` | `6` (`11.98s` med) | `5` (`18.10s` med) | **`00:01.10` Imbue Greater Flame; `00:05.35` Wizard Oil**; `00:23.74/00:51.10` Blessed Water; `00:57.31` AP+Eur+WA; `01:09.02` PoM->AW |
| **F41 Kathris** | `90.4 / 73.9` (`81.8%`) | `46.2` | `1.28s` | `11.86s` (`00:35.95–00:41.94` `5.99s` post-Blink/`Soul Rip` movement; `00:51.67–00:54.92` `3.25s`; `01:22.12–01:24.75` `2.62s`) | `3` | `0` | `1/8` | `9` (`13.10s` med) | `11` (`12.66s` med) | `00:42.94` AP+Eur+WA; `01:11.74` Mana Ruby; `01:29.18` Major Mana Pot; **`02:00.06` PoM->AW (`77.1s` OUTSIDE AP)** |
| **F43 Council** | `170.2 / 137.4` (`80.7%`) | `41.7` | `4.09s` | `18.86s` (`01:21.25–01:25.85` `4.60s` mid-fight **Mage Armor recast** + idle; `03:53.56–03:58.13` `4.58s` post-FS idle; `00:00.00–00:04.09` `4.09s` opener; `01:36.31–01:39.14` `2.83s`) | `6` | `0` | `1/10` | `9` (`27.01s` med — AoE fight) | `12` (`19.23s` med) | `00:29.70` AP+Eur+WA (**NEVER pressed 2nd AP at `03:29.70`!**); `00:41.62` Mana Citrine; `00:45.06` & `03:05.56` **Superior** Mana Pot; **`01:02.91` PoM->FS (`33s` OUTSIDE AP)**; `01:21.25` Mage Armor; `02:01.53` Evo; `02:45.50` Eur #2 |
| **F44 Nythus** | `150.2 / 80.2` (`53.4%`) | `33.7` | `1.64s` | **`84.04s`** (`02:21.84–03:42.24` **`80.40s` DEAD ON FLOOR**; `02:12.04–02:15.69` `3.65s` clipped AM -> `Escape Artist` while trapped in `Crushing Brambles`) | `3` | `1` (`3w`) | `2/13` | `10` (`12.03s` med) | `11` (`8.52s` med) | **`00:33.71` PoM->FS (`57s` OUTSIDE AP)**; **`01:30.89–01:30.91` AP+Eur+WA (held `91s`!)**; `0` Pots/Gems/HS |
| **F46 Wild King** | `148.7 / 114.4` (`76.9%`) | `39.8` | `0.53s` | `39.38s` (`02:12.06–02:18.09` `6.02s` `Dreadful Screech` + `Fixate` on Doubt at `02:15.76`; `00:41.44–00:46.76` `5.32s` post-`Escape Artist` movement; `02:28.38–02:32.88` `4.50s` idle; `01:32.36–01:36.70` `4.34s` cancelled AW inside AP; `01:46.20–01:50.23` `4.03s`) | **`9`** | **`2`** (`4w`, `2w`) | `2/13` | `16` (`12.99s` med) | `25` (`8.40s` med) | **`01:10.81` Eur (expired `2.04s` BEFORE AP!)**; **`01:20.85` AP+WA (held `81s` — lost 2nd AP/PoM; `0` AW landed inside AP!)**; `01:22.95` PoM->Pyro; `02:00.38` Evo; **`0` Pots/Gems/Runes!** |

### 2B. Rotational Leaks Quantified Across All 38 Fights

1. **The `Arcane Blast -> Missile Barrage` Double-Sided Hemorrhage (`25` Panic-Cancels + `33` Overwritten/Dropped Procs):**
   - Across all 38 fights, Doubt procced `Missile Barrage [400589]` **`154` times** (`124` on bosses, `30` on trash). Only **`121` (`78.6%`)** were consumed (`101` boss channels + `20` trash channels). **`29` procs were overwritten** by casting another `Arcane Blast` / `Arcane Wrath` immediately (`1.47s–3.03s` later — e.g., `F1 00:08.09`, `00:17.06`, `01:23.89`; `F14 00:13.02`, `00:16.68`, `00:54.08`, `01:49.66`; `F44 02:08.79 -> 02:10.31`; `F46 00:55.62`, `03:05.92`) and **`4` expired/dropped**. On bosses alone, **`23` wasted `Missile Barrage` procs** at `~3,050` free dmg per 5-wave channel = **`~70,000` free boss damage** (and `~15,000+` saved mana) deleted.
   - Simultaneously, **`22` of his `58` boss cancelled casts** (`26.33s` of dead cast time; plus `3` on trash = `30.13s` total) followed the exact same muscle-memory bug: `Arcane Blast` completed and procced `Missile Barrage` (`dt=0.00s`), Doubt reflexively queued a second `Arcane Blast` (`dt=0.00s`), then noticed the proc `1.0–1.4s` into the `1.48s` cast and **aborted the almost-finished `Arcane Blast`** to channel `Arcane Missiles` (worst offenders: `F9 00:09.43` aborted at **`1.42s`**, `F7 00:30.16` at **`1.28s`**, `F43 00:50.23` at **`1.38s`**, `F43 00:58.81` at **`1.32s`**, `F46 03:18.00` at **`1.48s`**!).
   - Another **`30` boss rotational aborts** (`50.47s` wasted — including a triple-cancelled `Arcane Wrath` on `F9` at `01:15.86 -> 01:17.03 -> 01:17.63` and `2` cancelled `Arcane Wraths` + `3` cancelled `Fireballs` on `F46`) brought total cancelled casts to **`79` (`58` boss + `21` trash)**.
2. **Core Cooldown Drift (`Fire Blast [10199]` & `Arcane Wrath [1326082]`):**
   - Verified floor CD from Doubt's own `casts_events`: `Fire Blast` (with `2/2 Improved Fire Blast`) = **`6.0s`** (`min = 5.98s`), `Arcane Wrath` = **`6.0s`** after cast completion (`min C->B = 5.99s`).
   - Actual boss cadence: `Fire Blast` median interval **`9.15s`** (`11.50s` avg across `151` intervals — drifting `3.15s`–`5.50s` per cast!). On `F46 Wild King` (`220.13s`), Doubt got only `25/34` possible `Fire Blasts` (`6.8` CPM) vs `#1` Shio Brandrisk's **`28` `Fire Blasts` (`8.4` CPM)** in a `20s` shorter fight (`200.27s`)!
   - `Arcane Wrath` C->B median interval was **`9.36s`** (`11.20s` avg across `114` intervals), leaving `5–9` `Arcane Wraths` on the table on long single-target bosses (`F46`: `16/25`).
3. **Catastrophic Major Cooldown Holding & Desyncing (`AP`, `PoM`, `Eureka!`, `Weakness Analyzer`):**
   - **`Arcane Power [12042]` (`180s` CD) & `Presence of Mind [12043]` (`180s` CD):** Held past `00:40` on `F24` (`02:52.06`!), `F44` (`01:30.91`), and `F46` (`01:20.85`), AND never re-cast on `F43 Council` (`251.94s`, popped `00:29.70`, back off CD at `03:29.70` with `42.24s` left!). **Result: `3` full missed `Arcane Power + PoM` windows on the three longest bosses (`F24`, `F43`, `F46`)!**
   - **`Presence of Mind` desynced from `Arcane Power` on 4 bosses:** `F14` (`+30.6s` after AP), `F41` (`+77.1s` after AP), `F43` (`+33.2s` after AP), `F44` (`57.2s` before AP).
   - **`Eureka! [1259817]` (Gnome racial, `120s` CD, `+10%` spell dmg / reduced mana cost for `8s`):** Only cast **twice on ONE boss all night** (`F43`: `00:29.70` & `02:45.50`). Missed a free 2nd cast on `F9` (`149s`), `F14` (`148s`), `F24` (`224s`), `F41` (`134s`), and `F46` (`220s`) — and on `F46` popped it at `01:10.81` so it **expired `2.04s` before `Arcane Power` (`01:20.85`) even began!**
   - **`Weakness Analyzer [1291101]` (`6m` CD):** Completely **unused on `F7 Ancient of Decay`** (`8m45s` after `F1` activation!).

### 2C. Complete All 25 Hyjal Trash Pulls Audit (`F3..F40` — Why Trash DPS Was Only `347.2`)

**Fair Distinction First:** Of the 25 WCL trash segments (`1,172.42s`), **`3` segments (`F15`, `F16`, `F28`: `Lady Starsong / Elder Sendariel`, `140.68s`)** are friendly Druid NPC buff/RP events (`Savage Guidance` / `Lunar Guidance` aura ticks verified in `enemy_casts['28']`) — NOT enemy trash pulls. Even excluding those 3 NPC RP segments, Doubt produced only **`394.5` DPS across the `22` real combat trash pulls (`1,031.74s`)** (`427.0` DPS on the `17` pulls he actually touched), because of:
1. **`5` real combat pulls with `0.0` DPS (`78.42s`):** `F17 Blackthorne Sentinel` (`28.86s`, `0` casts), `F18 Ancient Protector` (`30.36s`, `0` casts), `F29 Old Gloomlurker` (`8.72s`, cast `Blink` at `00:02.53` and nothing else), `F33` (`5.43s`, `0` casts), `F35` (`5.05s`, `0` casts).
2. **Chronic late pull entry (`11.46s` avg / `5.25s` median opener delay on active pulls):** `F22 Snow Giant` **`01:16.53` AFK at pull start** (`23.62%` active, `200.9` DPS!), `F3 Steelbark Ancient` **`00:30.86` late** (`57.6` DPS!), `F12` `13.21s` late, `F11` `12.85s` late, `F5` `12.36s` late, `F26` `9.61s` late, `F19` `8.46s` late + `48.34s` dead gaps.
3. **`60` casts of Rank 2 `Fireball [143]` on trash (`17,115` dmg = `295.1` avg dmg/cast!)** vs only `6` `Flamestrikes [10216]` (`5,325` combined direct+DoT dmg/cast — **18× higher damage per cast!**) and `75` `Arcane Explosions [10202]` (`1,914` dmg/cast — **6.5× higher!**).
4. **ZERO major cooldowns (`0` AP, `0` PoM, `0` Eureka!, `0` Weakness Analyzer, `0` Evocation) across `19.5` minutes of trash**, PLUS mid-combat housekeeping casts (`F4 01:44.36` `Mage Armor`, `F4 01:51.73` `2.95s` `Conjure Mana Ruby [10054]`, `F19 00:56.80` `Arcane Intellect`, `F23 00:34.53` `Mage Armor`, `F25 00:06.74` `Arcane Intellect`).

| Pull | Pack Name | Dur | DPS | Active % | Opener | True Dead Gaps | Canc / Clip | Top Casts (`C`) & Forensic Note |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :--- |
| **F3** | Steelbark Ancient | `54.41s` | `57.6` | `36.54%` | **`30.86s`** | `30.86s` | `2 / 0` | `Fireball[143]:10`, `AM:10` — AFK 31s, then Rank 2 Fireball spam |
| **F4** | Druid of the Claw | `115.94s` | `519.7` | `68.78%` | `3.56s` | `31.63s` | `4 / 0` | `AE:21`, **`Fireball[143]:16`**, `FB:4`, `FS:2`; mid-fight `Mage Armor` (`01:44.36`) + `Conjure Mana Ruby` (`01:51.73`) |
| **F5** | Druid of the Claw | `25.70s` | `270.8` | `29.04%` | **`12.36s`** | `12.36s` | `2 / 0` | `AM:5`, `AB:2`, `AW:1`, `FB:1` — missed half the pull |
| **F6** | Druid of the Claw | `71.42s` | `328.6` | `74.93%` | `2.70s` | `12.49s` | `1 / 0` | `AM:20`, **`Fireball[143]:17`**, `FB:6`, `FS:1`, **`AE:0`** — spammed Rank 2 Fireball instead of AoE |
| **F10** | Huntress | `3.21s` | `376.2` | `45.72%` | `0.28s` | `0.00s` | `0 / 0` | `AE:2` — clean quick kill |
| **F11** | Blackthorne Sentinel | `39.37s` | `410.0` | `56.99%` | **`12.85s`** | `19.68s` | `1 / 0` | `AM:10`, `FB:2`, `AW:2`, `AE:1`, `Pyro:1` — late opener + `4.25s` tail |
| **F12** | Druid of the Claw | `38.93s` | `405.2` | `62.70%` | **`13.21s`** | `20.38s` | `0 / 0` | `AE:5`, `FB:3`, `Pyro:1`, `AW:1`, `AB:1` — late opener |
| **F13** | Druid of the Claw | `56.79s` | `604.8` | `49.89%` | `5.25s` | `26.16s` | `1 / 0` | `AM:10`, `AE:9`, `FB:3`, `AW:2`, `AB:2` |
| *F15* | *Lady Starsong / Sendariel* | *`11.65s`* | *`0.0`* | *`0%`* | *—* | *`11.65s`* | *`0 / 0`* | *Friendly NPC aura/RP segment (excluded from combat blame)* |
| *F16* | *Lady Starsong / Sendariel* | *`17.14s`* | *`0.0`* | *`0%`* | *—* | *`17.14s`* | *`0 / 0`* | *Friendly NPC aura/RP segment (excluded from combat blame)* |
| **F17** | Blackthorne Sentinel | `28.86s` | **`0.0`** | **`0%`** | **`28.86s`** | `28.86s` | `0 / 0` | **0 casts — completely missed real trash pack** |
| **F18** | Ancient Protector | `30.36s` | **`0.0`** | **`0%`** | **`30.36s`** | `30.36s` | `0 / 0` | **0 casts — completely missed consecutive real trash pack** |
| **F19** | Elder Frostsaber | `83.84s` | `576.6` | `36.35%` | `8.46s` | **`48.34s`** | `2 / 0` | `AE:9`, `AB:3`, `Fireball[143]:3`, `FS:2`; mid-fight `Arcane Intellect` (`00:56.80`) |
| **F22** | Snow Giant | `159.36s` | **`200.9`** | **`23.62%`** | **`76.53s`** | **`113.74s`** | `2 / 0` | **AFK first `01:16.53` of a `2m39s` pull!** (`AM:10`, `AE:5`, `AB:5`, `AW:4`, `FB:4`) |
| **F23** | Stone Giant | `44.60s` | `786.9` | `93.41%` | `1.93s` | `5.02s` | `0 / 0` | Best trash pull (`AM:5`, `AE:5`, `FB:4`, `AW:3`, `Mage Armor` `00:34.53`) |
| **F25** | Blackthorne Ranger | `34.54s` | `739.6` | `53.26%` | `6.74s` | `17.12s` | `1 / 0` | `AE:11`, mid-pull `Arcane Intellect` (`00:06.74`), `Counterspell` (`00:10.51` — `0` interrupt landed) |
| **F26** | Snow Giant | `16.66s` | `200.2` | `35.36%` | `9.61s` | `9.61s` | `1 / 0` | `FB:1`, `AW:1`, `AB:1` — late opener |
| *F28* | *Lady Starsong / Sendariel* | *`111.89s`* | *`0.0`* | *`0%`* | *—* | *`111.89s`* | *`0 / 0`* | *Friendly NPC aura/RP segment (excluded from combat blame)* |
| **F29** | Old Gloomlurker (trash) | `8.72s` | **`0.0`** | **`0%`** | `2.53s` | `8.72s` | `0 / 0` | Cast `Blink` (`00:02.53`) only — `0` damage |
| **F33** | Underdusk Frenzy | `5.43s` | **`0.0`** | **`0%`** | `5.43s` | `5.43s` | `0 / 0` | `0` casts |
| **F35** | Underdusk Frenzy | `5.05s` | **`0.0`** | **`0%`** | `5.05s` | `5.05s` | `0 / 0` | `0` casts |
| **F37** | Ancient Protector | `95.65s` | `394.2` | `76.79%` | `5.04s` | `38.27s` | `1 / 0` | `AM:15`, `FB:7`, **`Fireball[143]:7`**, `AW:5`, `AB:5`, **`AE:0`, `FS:0`**; `13.21s` mid-pull gap (`00:51.81–01:05.02`) |
| **F38** | Stone Giant | `26.19s` | `564.6` | `80.77%` | `2.64s` | `5.44s` | `1 / 0` | `AM:5`, `FB:3`, `AW:2`, `AB:2`, `Fireball[143]:2` |
| **F39** | Druid of the Claw | `52.78s` | `428.8` | `69.09%` | `1.01s` | `14.87s` | `2 / 1` | `AM:9` (`1` clip), `FB:5`, `AW:4`, `AB:2`, `AE:2`; cancelled `AW` (`00:19.61–00:29.52` `9.91s` gap) |
| **F40** | Druid of the Claw | `33.93s` | `774.3` | `93.20%` | `1.75s` | `6.96s` | `0 / 0` | Clean opener (`FB:5`, `AE:5`, `AW:2`, `Fireball[143]:1`, `Pyro:1`) |

---

## Section 3: Spec-Specific Deep Forensic Audits & `#1` Forever Benchmark Diff

> **Same-Raid Mirror Note:** Doubt Cleanfuse was the **only Arcane Mage** in the raid (`Barn Pew` ran Fire `17/31/3`). Accordingly, every rotational, talent, gear, enchant, and consumable comparison below is benchmarked directly against **all three `#1` Classic+ Forever Zone 3002 Arcane Mages** (`Yurii Mage`, `Texas Holdems`, `Shio Brandrisk`), all of whom run Doubt's exact `32/16/3` tree split.

### 3A. Talent Diff & The Rank 2 `Fireball [143]` Trap (`105` Casts vs `#1` `Scorch [10207]`)

All three `#1` Arcane Mages run `32/16/3` with the **EXACT SAME 2-talent divergence** from Doubt Cleanfuse:

| Talent (Fire Tier 1) | Doubt Cleanfuse | All Three `#1` Arcane Mages (`Yurii` / `Texas` / `Shio`) | Verified Classic+ Forever Effect & DPS Impact |
| :--- | :---: | :---: | :--- |
| **`Accelerant [11069]`** | **`5/5`** | **`2/5`** | Reduces cast time of `Fireball`, `Frostfire Bolt`, and `Arcane Wrath` by `0.1s/rank` (`-0.5s` vs `-0.2s`). |
| **`Incineration [18459]`** | **`2/5`** | **`5/5`** | Increases crit chance of **`Fire Blast`, `Ice Lance`, `Arcane Blast`, AND `Scorch`** by `2%/rank` (`+4%` vs **`+10%`**!). |

**Why Doubt's `5/5 Accelerant / 2/5 Incineration` + Rank 2 `Fireball [143]` is a massive self-nerf:**
- Doubt took `5/5 Accelerant` solely to bring **Rank 2 `Fireball [143]`** (`2.0s` base cast -> `1.48s` hasted) down to GCD speed to fish for `Heating Up [400625]` procs — casting it **`105` times** (`45` boss / `60` trash, `0` `Scorch [10207]` casts all raid!).
- Because Rank 2 `Fireball [143]` gets **zero crit bonus from `Incineration`** and has level-6 base damage, his `103` damaging hits averaged **`399.2` direct + `1.4` DoT (`1.2` per tick!)** at an abysmal **`9.3%` crit rate** (`12.9` DPS overall).
- Meanwhile, **`Scorch [10207]` (Max Rank)** is *natively* `1.5s` (`1.48s` hasted — needs ZERO `Accelerant` points!), scales massively with Spell Power, AND gets **`+10%` flat crit from `5/5 Incineration`** — which ALSO adds **`+6%` flat crit** to Doubt's **`215` `Fire Blast [10199]` casts** and **`221` `Arcane Blast [1239700]` casts**!
- **Proof on `F46 The Wild King`:** `#1` `Shio Brandrisk` cast **`14` max-rank `Scorches`** for **`889.5` avg hit at `64.3%` crit (`62.2` DPS)**, fueling **`11` `Pyroblasts` (`153.3` DPS)** and **`47.1` DPS `Ignite`**. Doubt cast `4` Rank 2 `Fireballs` (`546.8` avg, `10.0` DPS), hit only **`12.5%` crit on `25` `Fire Blasts`**, and got a pathetic **`7.3` DPS `Ignite`** (**6.45× lower Ignite DPS!**).

### 3B. Direct Head-to-Head Diffs vs `#1` Zone 3002 Arcane Mages

| Metric | **F1 Bandalar:** Doubt (`116.50s`) vs `#1` `Yurii Mage` (`173.21s`) | **F43 Council:** Doubt (`251.94s`) vs `#1` `Texas Holdems` (`330.54s`) | **F46 Wild King:** Doubt (`220.13s`) vs `#1` `Shio Brandrisk` (`200.27s`) |
| :--- | :--- | :--- | :--- |
| **DPS / CPM / ilvl** | **`885.9`** (`46.9` CPM, `i64`) vs **`1,822.0`** (`45.0` CPM, `i62`) | **`1,107.9`** (`41.7` CPM, `i64`) vs **`2,666.4`** (`31.2` CPM, `i63`) | **`573.6`** (`39.8` CPM, `i64`) vs **`995.9`** (`56.3` CPM, `i62`) |
| **Gear Crit Rating / Int** | `Crit: 14 / Int: 470` vs `Crit: 70 / Int: 454` | `Crit: 14 / Int: 470` vs `Crit: 56 / Int: 467` | `Crit: 14 / Int: 470` vs `Crit: 56 / Int: 473` |
| **Weapon & Enchant** | `Parallax` (`+65 SP`) vs `Sageblade` (`Revelation`) + OH (`+6 Int/+5 Spi`) | `Parallax` (`+65 SP`) vs `Sageblade` (`Revelation`) + OH (`+9 Int`) | `Parallax` (`+65 SP`) vs `Sageblade` (`Revelation`) + OH (`+6 Int/+5 Spi`) |
| **Key DPS Drivers** | **AE:** `15` casts / `81` hits (`5.4` tgt/c, `319.5` DPS) vs **`61` casts / `434` hits (`7.1` tgt/c, `1,266.2` DPS)**; **FS:** `2` (`76.1` DPS) vs `3` (`89.4` DPS); **Sapper/Cryoblast:** `0 / 0` vs `1 / 1` (`53.6` DPS) | **AE:** `61` casts / `427` hits (`7.0` tgt/c, `702.2` DPS) vs **`101` casts / `1,411` hits (`14.0` tgt/c, `1,894.4` DPS)**; **FS:** `7` (`195.8` DPS) vs **`13` (`478.7` DPS)**; **Cryoblast:** `0` vs **`4` (`105.2` DPS)** | **AM:** `51` (`137.4` DPS) vs `61` (`201.4`); **AW:** `16` (`148.3`, `21.4%` crit) vs `11` (`180.2`, `45.5%` crit); **AB:** `19` (`71.5`) vs `31` (`145.7`); **FB:** `25` (`106.4`, `12.5%` crit) vs `28` (`140.1`); **Pyro:** `9` (`83.5`) vs `11` (`153.3`); **Scorch/FB143:** `4` R2 FB (`10.0`) vs `14` Scorch (`62.2`, `64.3%` crit); **Ignite:** `7.3` vs `47.1` |
| **AP / PoM / Mana / Armor** | `1 AP / 1 PoM` · **`0%` Mage Armor** · Evocated mid-Wave-2 Treants (`01:37.70`) vs `100%` Mage Armor + `2` Major Mana + `1` Dark Rune + `2` Gems | **`1 AP / 1 PoM` (missed 2nd!)** · **`67.75%` Mage Armor** · `2` **Superior** Mana Pots + `1` Citrine vs **`2 AP / 2 PoM`** + `94.7%` Mage Armor + `3` Major Mana + `2` Dark Runes + `2` Gems | **`1 AP / 1 PoM` (held `81s`!)** · **`0%` Mage Armor** · **`0` Pots/Gems/Runes** · `1` Evo (`8s` lost) vs **`2 AP / 2 PoM`** + `100%` Mage Armor + `Major Spellblasting Pot` + `1` Major Mana + `1` Demonic Rune + `2` Gems + `Innervate` |

**Honest Context on `F1 Bandalar` & `F43 Council`:** Our raid killed Bandalar `56.7s` faster (`116.5s` vs `173.2s`, `403.2k` total raid Treant dmg = fewer add waves) and killed Council `78.6s` faster (`251.9s` vs `330.5s`, cleaner Treant kills = `7.0` avg AE targets vs `14.0`). Doubt cannot replicate a 14-target stacked Treant pad on a cleaner raid kill — **but** his own mistakes still cost him hundreds of DPS on both fights:
- **Bandalar (`58` parse):** Pulling with `0%` `Mage Armor` directly caused him to OOM and channel `Evocation` (`01:37.70–01:42.02`) right through Treant Wave 2; he didn't finish `Flamestrike` until `00:39.26` (`18.46s` after `Force of Nature` began at `00:20.80`), interrupted his Wave 1 AE spam to single-target `Pyroblast` Bandalar (`00:44.27`), dropped `3` MB procs, and used `0` `Goblin Sapper Charge` / `0` `Greater Cryoblast`.
- **Council (`79` parse):** Pulling with `0%` `Mage Armor` for `81.25s`, never casting his 2nd `Arcane Power` (`03:29.70`) or 2nd `Presence of Mind`, using `Superior Mana Potions [11903]` instead of `Major [17531]`, casting `0` `Greater Cryoblast [1302309]` (`#1` got `105.2` DPS from 4 casts!), and casting `0` `Flamestrikes` inside AP.
- **Wild King (`54` parse — Pure Single-Target Execution Gap!):** No AoE pad excuse exists here — our kill (`220.13s`) was *longer* than Shio's (`200.27s`), yet Doubt trailed by **`-422.3` DPS** (`573.6` vs `995.9`) because of `0%` `Mage Armor`, `0%` `Cat Familiar`, `1` AP/PoM instead of `2`, `Eureka!` expiring `2.04s` before AP, `0` `Arcane Wraths` inside AP, `0` mana/combat potions/gems/runes (forcing an `8s` `Evocation`), `Crit: 14` + `2/5 Incineration` + `0` Scorch + `9` cancelled casts + `2` clipped AM channels!

### 3C. Gear, Enchants, Weapon Oil, `Cat Familiar` & Consumables Exact-`sp=` Audit

- **Zero Gear Swaps (`F1 -> F24 -> F46`):** Identical 18 items across all three snapshots (`ilvl 64`).
- **6 Completely Unenchanted Slots + 1 Grieving Level-5 Bracer Enchant (Verified Against All Three `#1` Arcane Mages):**
  1. **`Head` — `Spellweaver's Turban` (`ilvl 63`):** **NONE** -> All 3 `#1`s run **`Healing and Spell Damage +8` (`id=2544`)**.
  2. **`Neck` — `Nacreous Shell Necklace` (`ilvl 61`):** **NONE** -> All 3 `#1`s run **`+6 Spell Power` (`id=8218`)** on the *exact same neck*.
  3. **`Chest` — `Vest of Unshackled Beasts` (`ilvl 68`):** **NONE** -> All 3 `#1`s run **`Intellect +10` (`id=1893`)** (`+150` max mana = `+7.5` free `Arcane Wrath` SP + crit!). *(Also note all 3 `#1`s wear `Robe of the Archmage` for the free `Replenish Mana [18385]` on-use.)*
  4. **`Feet` — `Sorcerer's Sandals` (`ilvl 60`):** **NONE** -> `#1`s run **`Spell Power +6 and Armor +40` (`id=8492`)** or **`Speed Increase` (`id=8737`)** on the *exact same boots*.
  5. **`Hands` — `Sorcerer's Gauntlets` (`ilvl 55`):** **NONE** -> `#1`s run **`Arcane Damage +20` (`id=7647`)**, **`Haste +1%` (`id=931`)**, or **`Spell Power +6 and Armor +40` (`id=8492`)** on the *exact same gloves*.
  6. **`Back` — `Arcanoweave Cloak` (`ilvl 65`):** **NONE** -> `#1`s run **`+5 All Resistances` (`id=1888`)** on the *exact same cloak*.
  7. **`Wrist` — `Sorcerer's Bindings` (`ilvl 65`):** **`Stamina +2` (`id=41`)!!** -> All 3 `#1`s run **`+16 Spell Power` (`id=7665`)** on the *exact same bracers*! Replacing `+2 Stamina` + enchanting the 6 bare slots yields **`+56` Spell Power (or `+36 SP / +1% Haste`), `+10` Intellect (`+150` mana), `+5` All Res** immediately!
  - *(Note: `Shoulder` [`Sorcerer's Mantle`] is unenchanted on all three `#1` Arcane Mages too — no Hyjal-phase shoulder enchant exists; `Legs` [`Moonscribe Trousers`] already has `+8 SP [2544]` — good!)*
- **Weapon & Crit Deficit (`Crit: 14` vs `#1` `56–70`):** Doubt runs 2H staff `Parallax` (`ilvl 70`, `+65 Spell Power` permanent enchant `id=7662` + `Wizard Oil`), giving strong flat SP but leaving him at **`Crit: 14`**. All three `#1` Arcane Mages run 1H `Sageblade` enchanted with **`Revelation` (`id=8217`, procs `Revelation [1248808]` = `100%` crit on next non-periodic spell whenever a spell fails to crit)** + Off-Hand (`+6 Int/+5 Spi [7661]` or `+9 Int [7659]`) + **`Crit: 56–70`**. That crit gap is why Doubt's raid-wide `Arcane Wrath` crit was `14.9%` (vs Shio's `45.5%`) and `Pyroblast` direct crit was `11.4%` (vs Shio's `27.3%`).
- **Mid-Fight Oil Negligence (`F36 Gharalis`):** Doubt pulled Gharalis with expired weapon buffs and spent **`00:01.10`** casting **`Imbue Greater Flame [1302311]`** (only cast ONCE all raid!) and **`00:02.39 -> 00:05.35`** hardcasting **`Wizard Oil [25121]`** (`2.96s`), delaying his first boss hit to `00:08.29`!
- **`Mage Armor [22783]` & `Cat Familiar [1302303]` Uptime Audit:**
  - **`Mage Armor [22783]`:** **`0.00%`** on `F1 Bandalar`, **`0.00%`** on `F41 Kathris`, **`67.75%`** on `F43 Council` (recast mid-fight at `01:21.25`), and **`0.00%`** on `F46 The Wild King` (dropped on F44 death and never recast!).
  - **`Scroll of Cat Familiar [1302303]`** (`+12 Intellect` = `+180` max mana -> `+9` flat SP on every `Arcane Wrath`!): **`0%`** on the first 10 bosses (`F1–F41`), summoned for `F43 Council` (`pet` ID `46`, correctly soaking `Lunar Guidance`/`Savage Guidance` encounter auras alongside `Texas Holdems`'s Cat Familiar) and `F44 Nythus` (`64.24%` until death), then **never resummoned for `F46 Wild King` (`0%`)!**
- **`Draconic Infused Emblem [1318930]` Anomaly:** Procced `34.7%–79.5%` on `F1–F30` and `37.9%` on `F46`, but **`0%` across `F36`, `F41`, `F43`, and `F44`** (with no alternate trinket proc logged in those 4 fights — verify it stayed equipped / unbugged between F30 and F46!).
- **Exact-`sp=` Consumables Audit (All 13 Bosses):**
  - **GOOD (100% alive uptime on all 13 bosses):** `Supreme Power [17628]` (Flask), `Well Fed [1249520]` (stat food) + `Well Fed XP Boost [1243969]`, `Greater Arcane Elixir [17539]`, `Elixir of the Phalanx [1250920]`.
  - **MISSING / SUBOPTIMAL vs `#1` Forever:**
    - `Elixir of Firepower [7844]` (`0%` all raid — stacked by both `Yurii` & `Texas` to boost `Fire Blast`/`Pyroblast`/`Scorch`/`Flamestrike`/`Ignite`!).
    - `Dragonbreath Chili [15851]` (`0%` all raid — stacks on top of `Well Fed`!).
    - `Major Spellblasting Potion [1251932]` (`+47` SP for `30s`, `0` casts all raid vs `Shio` on Wild King!).
    - `Greater Mageblood Elixir [1250948]` (`+20` MP5 — ONLY used on `F44 Nythus`, `0%` on the other 12 bosses including `F1`, `F43`, and `F46` where he Evocated!).
    - `Dark Rune [27869]` / `Demonic Rune [16666]` (`0` casts all raid — used by ALL THREE `#1` Mages!).
    - `Restore Mana` Potions: Only `2` `Major Mana Potions [17531]` all raid (`F9`, `F41`), **`2` downgraded `Superior Mana Potions [11903]`** on `F43 Council`, and **`0` mana potions / `0` Mana Gems on `F46 Wild King`**!
    - `Goblin Sapper Charge [13241]` (`0` casts) & `Scroll of Greater Cryoblast [1302309]` (`0` casts — used by ALL THREE `#1` Arcane Mages!).

### 3D. Death Forensics — `F44 Nythus the Dreambound` (`02:22.77`, `16` Parse)

Doubt's lone death of the night was **100% survivable** and cost him **`80.40` seconds (`36.2%` of the encounter)** dead on the floor, cratering an ~80-parse pace straight to **`16` (`540.8` DPS)**:

| Fight Time | Event | HP (`Max 5,645`) | Forensic Breakdown |
| :---: | :--- | :---: | :--- |
| `02:08.79` | `C Arcane Blast` -> procs `Missile Barrage [400589]` | `5,343` | Blindly queues `Arcane Blast` (`02:08.81`) and **overwrites** `Missile Barrage` at `02:10.31` |
| `02:11.04–02:12.04` | `C Arcane Missiles` (`3` waves, **clipped** at `3/5`) | `5,059` | `Crushing Bramble` grips Doubt; stops casting for **`3.65s`** |
| `02:13.77` | `Crushing Brambles [1271000]` **Tick 1** (`1,203`, `0%` mit) | `3,856` | `Rootbound Agony` (`180`) ticks at `02:14.00` (`3,676`) |
| `02:15.26` | `Crushing Brambles` **Tick 2** (`1,203`) | `2,473` | **No Potion / No Healthstone / No Mana Shield pressed** |
| `02:15.69` | `C Escape Artist [20589]` | `2,473` | **Fails to break** destructible `Crushing Bramble` vine prison; `Rootbound` (`160`) at `02:16.00` (`2,313`) |
| `02:16.76` | `Crushing Brambles` **Tick 3** (`1,203`) | `1,110` | `Arabella Ivanovic` lands `Flash Heal` (`+1,099` -> `2,209` at `02:17.18`) |
| `02:17.19` | `C Fire Blast` -> `Crushing Bramble (139)` | `2,209` | **First damage onto `Crushing Bramble` is `3.42s` AFTER Tick 1!** |
| `02:18.26` | `Crushing Brambles` **Tick 4** (`1,203`) | **`866`** | **15% HP!** Still **`0` Healing Potion, `0` Healthstone, `0` Mana Shield** — starts **`2.95s` hardcast `Arcane Wrath`** (`02:18.66`)! |
| `02:19.19` | `Jet Lagg` lands clutch `Regrowth` (`+2,027`) | `2,893` | Healers poured **`3,354` direct healing** into Doubt over `5.0s` |
| `02:19.77` | `Crushing Brambles` **Tick 5** (`1,203`) | `1,690` | `Rootbound` (`180`) at `02:20.00` (`1,510`) |
| `02:21.27` | `Crushing Brambles` **Tick 6** (`1,203`) | **`307`** | `Arcane Wrath` lands (`02:21.61`); starts `Arcane Blast` at `02:21.84` at `307` HP with **ZERO defensives**! |
| **`02:22.77`** | `Crushing Brambles` **Tick 7** (`359` hit + **`844` overkill**) | **`0` (DEAD)** | **`7` consecutive ticks (`8,421` dmg) over `9.00s`!** A single `Major Healing Potion` (`1,050–1,750`), `Major Healthstone` (`1,200+`), or `Mana Shield` easily absorbs the `844` overkill! |

---

## Section 4: Legitimate Data-Backed Strengths

1. **Proven `90–92` Single-Target Parse Ceiling (`F9`, `F27`, `F30`) & `83–86` Floor (`F7`, `F41`):** Doubt cleared `92` on `F30 Old Gloomlurker` (`763.1` DPS, `52.1` CPM, `98.09%` active, only `3.75s` true gaps), `90` on `F9 Time-Lost Battalion` (`678.9` DPS), `90` on `F27 Tracker Stillwind` (`755.7` DPS), `86` on `F7 Ancient of Decay` (`786.4` DPS, `55.3` CPM, `0.20s` opener, `0.00s` true gaps), and `83` on `F41 Kathris` (`705.9` DPS). His core single-target rhythm when focused is legitimately orange-capable.
2. **100% Baseline Flask, Stat-Food & Greater Arcane Elixir Discipline:** Across all 13 bosses (`100%` of every alive second), Doubt maintained `Supreme Power [17628]`, stat `Well Fed [1249520]` (+ `Well Fed XP Boost [1243969]`), `Greater Arcane Elixir [17539]`, and `Elixir of the Phalanx [1250920]` without letting his flask or food drop once.
3. **Strong Curse-Dispel Team Utility (`8` Verified Dispels):** Tied for **#1 in the entire raid on `F14 Sylvestris`** with `6` `Ruination [1272973]` dispels (matching Barn Pew's `6` and beating Jet Lagg's `3`), and instantly cleared `Tortured Mind [1289435]` off **both tanks** (`Dingyy Il` at `00:18.27`, `Eg Bert` at `00:19.75`) on `F41 Kathris`.
4. **High `Arcane Missiles` Channel Integrity (`91.7%` Clean Completions):** Of `121` total `Arcane Missiles` channels (`101` boss, `20` trash), **`111` (`91.7%`)** fired all 5 waves cleanly at crisp `0.50s` intervals (`91.1%` on bosses, `95.0%` on trash — zero clipped channels on `F1`, `F7`, `F36`, `F41`, and `F43`).
5. **High Boss Active-Time Commitment (`94.2%–98.3%` on 9 of 13 Bosses):** Aside from wave intermissions (`F24`), CC (`F36`), and dying (`F44`), Doubt kept pressing buttons continuously (`98.28%` active on `F46`, `98.09%` on `F30`, `97.68%` on `F14`, `97.60%` on `F43`, `0.00s` true dead gaps on `F1` and `F7`).

---

## Section 5: Brutally Honest Priority Action Plan (12 Ultra-Specific, Timestamp-Backed Fixes)

1. **Respec `5/5 Accelerant / 2/5 Incineration` -> `2/5 Accelerant / 5/5 Incineration` and DELETE Rank 2 `Fireball [143]` from Your Action Bars (Replace with Max-Rank `Scorch [10207]`):**
   - *Evidence:* `105` casts of Rank 2 `Fireball [143]` (`45` boss / `60` trash) averaged `399.2` direct dmg (`1.2` DoT tick) at **`9.3%` crit**; `0` `Scorches` cast all raid. All three `#1` Arcane Mages run `2/5 Accelerant + 5/5 Incineration` (`+10%` crit on `Fire Blast`, `Arcane Blast`, AND `Scorch`). On `F46`, `#1` `Shio Brandrisk`'s `14` Scorches hit for `889.5` avg at `64.3%` crit (`62.2` DPS) and fueled `47.1` DPS `Ignite` vs your `7.3` DPS `Ignite` (`12.5%` `Fire Blast` crit).
   - *Fix:* Move `3` points from `Accelerant` to `Incineration` (`+6%` flat crit to `Fire Blast` [`215` casts], `Arcane Blast` [`221` casts], and `Scorch`) and replace every Rank 2 Fireball keybind with max-rank `Scorch [10207]` (`1.48s` native cast). **Estimated gain: `+60–110` Boss DPS.**

2. **Never Pull Another Boss Without `Mage Armor [22783]` (`0%` on `F1`, `F41`, `F46`; `67.75%` on `F43`):**
   - *Evidence:* Zero armor buff of any kind for `100%` of `F1 Bandalar` (`116.5s`), `F41 Kathris` (`133.8s`), and `F46 Wild King` (`220.1s` — dropped on F44 death and never recast!), plus the first `81.25s` of `F43 Council` (forced a wasted mid-fight GCD at `01:21.25`). Directly caused OOM `Evocations` during `F1` Treant Wave 2 (`01:37.70`) and `F46` (`02:00.38`).
   - *Fix:* Make `Mage Armor` + `Cat Familiar` + `Wizard Oil` a mandatory pre-pull check on every boss and immediately after every battle-rez/death.

3. **Stop Holding `Arcane Power`, `Presence of Mind`, and `Eureka!` Past `00:15` on 3–4 Minute Bosses (And Always Stack Them Together!):**
   - *Evidence:* Held AP/Eureka!/WA until **`02:52.06` on `F24 Ala'ro`** (`224s`), **`01:30.91` on `F44 Nythus`**, and **`01:20.85` on `F46 Wild King`** (`220s`), and **never pressed 2nd AP/PoM on `F43 Council`** (`252s`, AP ready again at `03:29.70` with `42.2s` left!). Desynced `Eureka!` (`01:10.81`) `10.04s` before AP on `F46` so its `8s` buff expired `2.04s` before AP started, landed **`0` `Arcane Wraths`** inside `F46` AP, cast PoM outside AP on `F14/F41/F43/F44`, and forgot `Weakness Analyzer` entirely on `F7` (`8m45s` after F1).
   - *Fix:* On every boss `>190s` (`F24`, `F43`, `F44`, `F46`), pop **`Arcane Power + Eureka! + Weakness Analyzer + PoM (Arcane Wrath or Pyroblast)` within `00:05–00:15`** so you get a guaranteed **2nd full burst cycle at `03:05–03:15`** (matching `#1` Shio's `2 AP / 2 PoM` on Wild King and `#1` Texas's `2 AP / 2 PoM` on Council).

4. **Eliminate the `Arcane Blast -> Missile Barrage` Panic-Cancel (`25` Cancels) AND Proc-Overwrite (`33` Dropped Procs) Habit:**
   - *Evidence:* `22` boss + `3` trash `Arcane Blast` casts (`30.13s` wasted) were aborted `1.0–1.4s` into a `1.48s` cast (`F9 00:09.43` at `1.42s`, `F7 00:30.16` at `1.28s`, `F43 00:50.23` at `1.38s`) to channel `Arcane Missiles`. Meanwhile, reflexively double-queuing `Arcane Blast` **overwrote/dropped `33/154` (`21.4%`) `Missile Barrage` procs** (`23` on bosses = `~70,000` free damage deleted!). Plus `30` more boss rotational aborts (`50.47s` wasted, e.g., triple-cancelled `Arcane Wrath` `F9 01:15.86–01:17.63`).
   - *Fix:* Hard rule — **NEVER cancel a cast past `0.3s` for a proc.** If `Arcane Blast` already began, finish the last `0.4s` and immediately channel `Arcane Missiles` on completion; watch for the `Missile Barrage [400589]` proc right as each `Arcane Blast` / `Arcane Wrath` finishes so you never overwrite it with a 2nd `Arcane Blast`.

5. **Enchant ALL 6 Bare Gear Slots & Replace `Stamina +2` on Your ilvl-65 Bracers Before Next Raid:**
   - *Evidence:* `6` bare slots (`Head: Spellweaver's Turban`, `Neck: Nacreous Shell Necklace`, `Chest: Vest of Unshackled Beasts`, `Feet: Sorcerer's Sandals`, `Hands: Sorcerer's Gauntlets`, `Back: Arcanoweave Cloak`) + **`Stamina +2 [41]`** on `Sorcerer's Bindings` (`ilvl 65`).
   - *Fix:* Apply exact `#1`-verified Forever enchants: Head `+8 SP [2544]`, Neck `+6 SP [8218]`, Chest `+10 Int [1893]`, Wrist **`+16 SP [7665]`**, Hands `+20 Arcane [7647]` (or `+1% Haste [931]`), Feet `+6 SP/+40 Armor [8492]` (or `Speed [8737]`), Back `+5 All Res [1888]`. **Instant `+56` SP, `+10` Int (`+150` mana), `+5` All Res** with zero raid drops needed.

6. **Never Die to `Crushing Brambles` Again (`F44 Nythus`, `02:22.77`, `844` Overkill):**
   - *Evidence:* Ate `7` consecutive `Crushing Brambles [1271000]` ticks (`1,203` every `1.50s` = `8,421` dmg over `9.00s`). `Escape Artist` (`02:15.69`) does not break the destructible `Crushing Bramble` NPC; you waited `3.42s` after Tick 1 to hit it (`02:17.19`), hardcast a `2.95s` `Arcane Wrath` at `866` HP, and pressed **`0` `Major Healing Potion`, `0` `Healthstone`, and `0` `Mana Shield`**.
   - *Fix:* Target `Crushing Bramble` immediately on Tick 1 (`Fire Blast` + `Arcane Blast` — never a `3s` hardcast at 15% HP!) and bind `Major Healing Potion` + `Major Healthstone` to panic keys; using either one during that `9.00s` window saves `80.40s` of DPS (`16` -> `~80+` parse!).

7. **Fix Your `347.2` Trash DPS (`394.5` on Real Pulls) — Move With Tanks, Open With AoE, & Pop `2–3m` CDs on Big Packs:**
   - *Evidence:* `11.46s` avg opener delay across active pulls (`F22 Snow Giant` **`01:16.53` AFK**!, `F3 Steelbark` `00:30.86` late!), `5` real `0.0` DPS pulls (`F17/F18` `59.2s` missed!), `60` casts of Rank 2 `Fireball [143]` (`295` dmg/cast) vs only `6` `Flamestrikes` (`5,325` dmg/cast), `0` AP/PoM/Eureka! in `19.5` min of trash, and mid-pull `Conjure Mana Ruby` (`F4 01:51.73`) / `Arcane Intellect` (`F19/F25`).
   - *Fix:* Drink while walking between pulls (never miss tank pull by 10–76s!), pre-cast `Flamestrike` as packs group -> `Arcane Explosion` spam, weave `Eureka!` (`2m` CD) + `AP`/`PoM Flamestrike` (`3m` CD) on multi-mob trash when >2–3 min from a boss, and conjure Mana Gems out of combat.

8. **Fix `F1 Bandalar` (`58` Parse) & `F43 Council` (`79` Parse) AoE Timing + Bring `Greater Cryoblast` & `Goblin Sapper Charge`:**
   - *Evidence:* On `F1 Bandalar`, Wave 1 Treants started spawning at `00:20.80` (`Force of Nature`), yet your first `Flamestrike` didn't finish until `00:39.26` (`18.46s` late!), you broke AE at `00:44.27` to single-target `Pyroblast` Bandalar, and Evocated mid-Wave-2 Treants (`01:37.70`). You cast `0` `Scroll of Greater Cryoblast [1302309]` and `0` `Goblin Sapper Charge [13241]` all raid (`#1` Texas got `34.8k` / `105.2` DPS from `4` Cryoblasts on Council; `#1` Yurii got `9.3k` / `53.6` DPS from Sapper + Cryoblast on Bandalar).
   - *Fix:* Pre-position and start `Flamestrike` as Treants collapse onto the tank, chain `Arcane Explosion` + `Greater Cryoblast` + `Sapper` with `Arcane Power` active, and never Evocate during an add wave.

9. **Never Oil Your Weapon Mid-Boss Fight (`F36 Gharalis` `00:01.10–00:05.35`) & Keep `Cat Familiar [1302303]` Active All 13 Bosses:**
   - *Evidence:* Burned the opening `5.35s` of `F36 Gharalis` applying `Imbue Greater Flame [1302311]` (`00:01.10`) and `Wizard Oil [25121]` (`00:02.39–00:05.35`) mid-fight (`00:08.29` first nuke!). And `Scroll of Cat Familiar [1302303]` (`+12` Int = `+180` max mana = `+9` free `Arcane Wrath` SP) was `0%` on `F1–F41` and `F46` (only active `F43–F44`).
   - *Fix:* Refresh `Wizard Oil` + `Imbue Greater Flame` whenever `<10m` remaining between trash pulls, and maintain `Cat Familiar` (`1h` duration) for 100% of Hyjal including re-summoning immediately after any death.

10. **Upgrade Your Mana & Combat Consumable Suite to Match `#1` Forever Benchmarks:**
    - *Evidence:* `0` `Major Spellblasting Potions [1251932]` (`+47` SP/30s), `0` `Elixir of Firepower [7844]`, `0` `Dragonbreath Chili [15851]`, `0` `Dark/Demonic Runes`, `Greater Mageblood Elixir [1250948]` (`+20` MP5) ONLY on `F44`, `2` downgraded `Superior Mana Potions [11903]` on `F43`, and **`0` mana potions + `0` Mana Gems on `F46 Wild King`** (forcing an `8.0s` `Evocation`!).
    - *Fix:* Stack `Supreme Power [17628]` + `Greater Arcane Elixir [17539]` + `Elixir of Firepower [7844]` + `Greater Mageblood Elixir [1250948]` + `Well Fed [1249520]` + `Dragonbreath Chili [15851]`. On short/medium bosses (`<150s`), pop `Major Spellblasting Potion` with `AP`; on long fights (`F43`, `F46`), pop `Major Mana Potion [17531]` + `Dark/Demonic Rune` + `Mana Ruby [10058]` early (`~60%` mana) so you **never channel `Evocation` mid-fight** unless completely unavoidable.

11. **Tighten `Fire Blast [10199]` (`6.0s` CD) & `Arcane Wrath [1326082]` (`6.0s` CD) Rotation Drift:**
    - *Evidence:* Boss `Fire Blast` drifted to `9.15s` median (`11.50s` avg; `25/34` on `F46` vs `#1` Shio's `28` in `20s` less time), and `Arcane Wrath` drifted to `9.36s` median C->B (`11.20s` avg; `16/25` on `F46`).
    - *Fix:* Once you switch to `5/5 Incineration`, treat `Fire Blast` as your highest-priority instant on its `6.0s` CD to pump `Heating Up` stacks (`Pyroblast` + `Ignite`), and fire `Arcane Wrath` on its `6.0s` CD whenever you aren't about to overwrite `Missile Barrage`.

12. **Close the `Crit: 14` vs `#1` `Crit: 56–70` Gear Gap & Evaluate `Sageblade + Revelation` + Check `Draconic Infused Emblem` on `F36–F44`:**
    - *Evidence:* At `ilvl 64` (higher than all three `#1`s at `ilvl 62–63`!), your gear has only **`Crit: 14`** vs `#1`s' **`Crit: 56–70`**, and `Parallax (+65 SP)` lacks `Revelation`'s `100%` crit proc (`Revelation [1248808]`). That left your raid-wide `Arcane Wrath` crit at `14.9%` and `Pyroblast` direct crit at `11.4%`. Also check why `Draconic Infused Emblem [1318930]` had **`0%` uptime across `F36`, `F41`, `F43`, and `F44`** despite `35%–79%` uptime on `F1–F30` and `F46`.
    - *Fix:* Prioritize Spell Crit upgrades (e.g., `Eye of the Beast`, `Prism of Duality`, crit rings/head/legs) alongside `5/5 Incineration` and test 1H + `Revelation` + Off-Hand (`+9 Int`) against `Parallax` to supercharge `Heating Up`, `Ignite`, and `Arcane Wrath` crits — and confirm `Draconic Infused Emblem` stays equipped on every boss.
