# Barn Pew — Fire Mage Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` (2026-12-30) | **Zone:** Hyjal Summit (Zone 3002, 13/13) | **Spec:** Fire `17/31/3` | **ilvl:** `63` (F1/F24) → `64` (F46)  
**Overall Boss Performance:** `771.5 DPS` (`1,527,138` dmg over `1,979.54s` / `32m 59.54s`) | **Avg Parse:** `85.6` (Best: `95` on F30) | **6× 90+ Bosses**  
**Overall Trash Performance:** `458.3 DPS` (`537,327` dmg over `1,172.42s` / `19m 32.42s` across 25 pulls)  
**Utility & Survival:** `0 Deaths` | `7 Dispels` (`6× Ruination` F14, `1× Tortured Mind` F41) | `1 Interrupt` (`Wrath` F4) | **Boss Dead Gaps (`>2.5s`):** `185.41s` (2nd tightest caster boss cadence in raid)

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

| Fight | Encounter | Duration | DPS | WCL Parse | Raid Rank | `#1` Zone 3002 Fire DPS | Active % | GCD Eff. (`GCD / Theo`) | Dead Gaps `>2.5s` | Deaths | Fight-Specific Forensic Headline |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **F1** | Bandalar, Summit Guardian | `01:56.50` | **1,025.6** | **91** | `#10` | **1,362.9** *(Klixz)* | `95.93%` | `94.0%` (`73 / 77.7`) | `2.54s` (`1`) | `0` | Elite cadence (`2.54s` total gap); loses `-337 DPS` vs `#1` from **R1 Blast Wave** (`-48.5 DPS`), 0 Sapper/Cryoblast (`-51 DPS`), 0 Spellblast Pot, late `01:48.82` Evocation, & no `+65 SP` staff. |
| **F7** | Ancient of Decay | `01:13.74` | **820.3** | **92** | `#15` | `—` | `94.66%` | `95.6%` (`47 / 49.2`) | `5.69s` (`2`) | `0` | Tight `39.9 CPM`, but **Eye of the Beast held to `00:59.83`** (wastes 6.1s / 30% of 20s buff), Mana Pot at `00:22.42` instead of Spellblasting Pot, `14.29%` Pyro miss (1/7). |
| **F9** | Time-Lost Battalion | `02:29.28` | **675.0** | **93** | `#7` | `—` | `97.67%` | `89.4%` (`89 / 99.5`) | `11.10s` (`3`) | `0` | Strong multi-boss uptime, **ZERO potions used** (neither Mana nor Spellblasting!), `5` cancelled casts (`~7.3s`), `40 HU → 9` in-fight Pyros (`4.44 HU/Pyro` overcap), `6.56%` Scorch miss. |
| **F14** | Sylvestris and Stormwraith | `02:28.34` | **634.6** | **70** | `#7` | `—` | `98.37%` | `96.1%` (`95 / 98.9`) | **`0.00s` (`0`)** | `0` | **Zero dead gaps**, yet worst parse (`70`): **6× `Remove Lesser Curse`** (`9.0s` GCD tax), **8.99% miss rate** (`8/89`: 5 Scorch, 2 FB, 1 Pyro), `20.0%` FB crit, `14.9%` Draconic Emblem uptime, 0 Spellblast Pot, pure Scorch filler. |
| **F20** | Priestess of the Eclipse | `01:35.70` | **731.3** | **90** | `#9` | `—` | `94.72%` | `76.8%` (`49 / 63.8`) | `15.67s` (`4`) | `0` | High crit luck (`61.5%` FB crit) carried a messy fight: **7 cancelled casts (`~10.5s`)**, `3.39s` late opener, `6.53s` Collapsing Star gap (`01:08.42→01:14.95`), **0 potions**, `7.69%` Scorch miss. |
| **F24** | The Restoration of Ala'ro | `03:44.05` | **547.6** | **73** | `#9` | `—` | `77.33%` | `70.3%` (`105 / 149.4`) | **`56.87s` (`8`)** | `0` | **30.7% of all boss dead time**, `10` cancelled casts (`~15.4s`), `7.01s` opener delay, **`73.33%` Fire Vuln**, Eye held to `02:27.23` (1 use in `3:44`), `48 HU → 10` Pyros (`4.80 HU/Pyro`), only 9 AE / 0 Flamestrike. |
| **F27** | Tracker Stillwind | `02:10.87` | **665.6** | **75** | `#8` | `—` | `96.97%` | `89.4%` (`78 / 87.2`) | `3.38s` (`1`) | `0` | Only 1 gap (`3.38s` post-Freezing Trap), but **9.21% spell miss rate (`20.0%` Pyro = 2/10 missed, `11.1%` FB = 2/18 missed, `6.25%` Scorch)** + `5` cancels + 0 Spellblast Pot + pure Scorch on 100% ST boss. |
| **F30** | Old Gloomlurker | `02:03.24` | **795.2** | **95** | `#10` | `—` | `95.97%` | `88.9%` (`73 / 82.2`) | `6.54s` (`2`) | `0` | **Best parse of raid (`95`)** — 1 of only 2 bosses with **`Major Spellblasting Potion [1251932]`** (`00:54.01`, `24.36%` uptime)! `55.6%` Pyro crit → `509.8` Ignite avg (`107.5 DPS`), despite `9.59%` miss rate. |
| **F36** | Gharalis the Abyssal | `01:29.71` | **722.9** | **91** | `#9` | `—` | `97.13%` | `83.6%` (`50 / 59.8`) | `14.55s` (`2`) | `0` | 2nd boss with **`Major Spellblasting Potion`** (`01:00.45`, `32.62%`), both gaps mechanic-forced (`Boiling Scream` + `8s Piercing Wail` fear). **Skipped Eye of the Beast (`0` uses)** & worst HU overcap (**`27 HU → 5` Pyros = `5.40 HU/Pyro`**). |
| **F41** | Kathris the Haunted | `02:13.81` | **680.4** | **84** | `#7` | `—` | `92.66%` | `81.8%` (`73 / 89.2`) | `19.48s` (`5`) | `0` | **ZERO Combustion AND ZERO Eye of the Beast AND ZERO Spellblast Pot!** `10.77s` near-blackout (`01:53.39→02:04.17`) across `Soul Tether` / `Fragmented Soul`, `8.11%` Scorch miss, `1× Tortured Mind` dispel. |
| **F43** | Council of Thorns | `04:11.94` | **1,053.7** | **87** | `#8` | **2,054.8** *(Don Don)* | `93.92%` | `87.5%` (`147 / 168.0`) | `16.14s` (`4`) | `0` | **ZERO Combustion (2 lost), ZERO Eye (2 lost), ZERO Spellblast Pot (2 lost), ZERO Flamestrike (`-309 DPS` vs Don Don), ZERO Cone of Cold (`-126 DPS`), R1 Blast Wave**, unenchanted `Soulrip Staff`, `4.33s` dead tail (`04:07.61→END`). |
| **F44** | Nythus the Dreambound | `03:42.24` | **908.1** | **87** | `#8` | `—` | `99.07%` | `94.5%` (`140 / 148.2`) | `6.14s` (`2`) | `0` | **99.07% active** on a `3:42` boss (only `Unstable Dream` & `Crushing Bramble` micro-gaps), but unenchanted `Soulrip Staff`, Eye held to `02:03.16` (1/2 uses), 1/2 Combustion, 4× R1 Blast Wave, 2× Mana Pots. |
| **F46** | The Wild King | `03:40.13` | **687.5** | **85** | `#17` | **1,036.8** *(Bas Blue)* | `94.28%` | `79.0%` (`116 / 146.8`) | `27.31s` (`5`) | `0` | **`-349.3 DPS` vs `#1` Bas Blue** (same ilvl `64`!): unenchanted `Soulrip Staff`, 0 Fireball/AB/Missile Barrage (`-373 DPS` toolkit), 1/2 Eye (`00:14.64`), 1/2 Combustion (`2.25%`), 0 Spellblast Pot, `8` cancels (`~12.8s`), `14.38s` gap (`10s` Dreadful Screech fear + `4.4s` slow recovery). |
| **BOSS TOTAL** | **All 13 Bosses Combined** | **`32:59.54`** | **771.5** | **85.6** | — | — | — | **`86.0%` (`1,135 / 1,319.7`)** | **`185.41s` (`35`)** | **`0`** | **`55` cancelled boss begincasts (`~80.8s`), `5.12%` ST spell miss rate (`50/977`), `11/17` Combustion uses, `10/17` Eye uses, `2` Spellblast Pots, `14×` R1 Blast Wave.** |
| **ALL_TRASH** | **All 25 Trash Pulls Combined** | **`19:32.42`** | **458.3** | — | `#9–#11` | — | `~60%` | **`57.8%` (`452 / 781.6`)** | **`471.17s`** *(incl. 0-ev)* | **`0`** | **40.2% of ALL trash combat spent idle (`140.93s` late openers + `330.24s` mid-pull gaps)**, **4 zero-DPS pulls (`F15, F29, F33, F35`)**, `40` cancels, `0` Flamestrike/CoC/Sapper, `15×` R1 Blast Wave, mid-pull `Wizard Oil` / `Conjure Ruby` / `Cat Familiar`. |

*(Note: Theoretical GCDs computed at base `1.50s` GCD; actual GCD casts exclude empirically verified off-GCD actions `[1287840, 1251932, 17531, 17530, 10058, 18385, 10057, 10052, 2139, 11732, 17628, 1250948, 1289126, 1269532, 1270810]`. All `#1` Zone 3002 benchmarks are verified Classic+ Forever Fire Mage parses.)*

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2A. Boss-by-Boss GCD Cadence, Opener, Fire Blast Drift, Heating Up Conversion & Cooldown Alignment

| Fight | Dur | Theo / Act GCDs | Opener 1st Event & Pattern | Tail Idle | Canc. `B` (~s) | Dead Gaps `>2.5s` (`MM:SS.ss` & Enemy-Cast Verified Cause) | Fire Blast Casts (Theo `@6.0s` / Avg Gap) | `HU [400625]` → In-Fight Pyro (`HU/Pyro`) | Combustion `[28682]` / Eye `[1287840]` / Potions |
| :--- | ---: | ---: | :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **F1** | `116.5s` | `77.7 / 73` | `00:01.91` Pre-Pyro → 5× Scorch → `00:09.53` FB | `1.45s` | `1` (`1.4s`) | `01:48.82→01:51.36` (`2.54s`, **Evocation** 7.7s before death during `Entangling Roots`) | `12` (`19` / `9.39s`) | `26 → 7` (`3.71`) | Comb: `1` (`6.01%`) / Eye: `00:27.43` / ManaPot `00:36.88`, Ruby `00:41.20`, Citrine `00:43.28` |
| **F7** | `73.7s` | `49.2 / 47` | `00:02.74` Pre-Pyro → 5× Scorch → `00:10.11` FB | `0.11s` | `2` (`2.4s`) | `00:00.00→00:02.74` (`2.74s` late pull); `00:37.55→00:40.50` (`2.95s` canc. Pyro after `00:33.78 Spore Explosion`) | `10` (`13` / `7.06s`) | `22 → 6` (`3.67`) | Comb: `1` (`14.25%`) / **Eye: `00:59.83` (13.9s left!)** / ManaPot `00:22.42` |
| **F9** | `149.3s` | `99.5 / 89` | `00:01.90` Pre-Pyro → 5× Scorch → `00:09.65` FB | `0.45s` | `5` (`7.3s`) | `01:57.89→02:02.19` (`4.30s`, `Vaelorian: Fel Kindling`); `02:13.19→02:16.68` (`3.49s` canc. Scorch, **no mechanic**); `02:24.06→02:27.37` (`3.31s`, `Astraea: Arcane Bloom`) | `16` (`25` / `8.96s`) | `40 → 9` (**`4.44`**) | Comb: `1` (`4.10%`) / Eye: `00:44.17` / **0 Potions**, Ruby `01:24.78` |
| **F14** | `148.3s` | `98.9 / 95` | `00:00.75` B:Scorch ×5 → `00:08.12` FB *(no pre-Pyro)* | `0.62s` | `2` (`1.2s`) | **NONE (`0.00s`)** — 6× `Remove Lesser Curse` (`00:59.46`, `01:30.80`, `01:33.96`, `02:05.59`, `02:09.07`, `02:10.54`) ate 9.0s GCDs | `22` (`25` / `6.51s`) | `43 → 11` (`3.91`) | Comb: `1` (`6.43%`) / Eye: `00:09.01` / Ruby `00:26.65`, ManaPot `01:28.91` |
| **F20** | `95.7s` | `63.8 / 49` | `00:03.39` Pre-Pyro → 5× Scorch → `00:10.77` FB | `1.32s` | **`7`** (`10.5s`) | `00:00.00→00:03.39` (`3.39s` late); `00:21.04→00:24.09` (`3.06s`, `Starfall`); `01:08.42→01:14.95` (**`6.53s`**, `01:07.89 Collapsing Star` → late Blink); `01:28.74→01:31.42` (`2.69s`, `Umbral Collapse`) | `13` (`16` / `6.97s`) | `28 → 8` (`3.50`) | Comb: `1` (`6.56%`) / Eye: `00:11.87` / **0 Potions, 0 Gems** |
| **F24** | `224.1s` | `149.4 / 105` | `00:07.01` B:Scorch ×5 → `00:14.38` FB *(late!)* | `0.04s` | **`10`** (`15.4s`) | **8 gaps (`56.87s`):** `00:00.00→00:07.01` (`7.01s`, `Aelandra` active `00:05.32`), `00:33.49→00:37.61` (`4.12s`), `00:48.69→00:53.30` (`4.61s`), `00:54.78→01:07.50` (`12.72s`, wave swap), `01:17.36→01:25.26` (`7.90s`), `01:31.16→01:34.62` (`3.46s`), `01:40.53→01:43.04` (`2.51s`), `01:49.93→02:04.46` (`14.54s`, pre-Minderel) | `16` (`38` / **`13.81s`**) | `48 → 10` (**`4.80`**) | Comb: `1/2` (`3.36%`) / **Eye: `02:27.23` (1/2 uses!)** / Ruby `02:37.47`, ManaPot `02:55.51` |
| **F27** | `130.9s` | `87.2 / 78` | `00:01.70` Pre-Pyro → 5× Scorch → `00:09.40` FB | `0.15s` | `5` (`7.4s`) | `01:35.41→01:38.80` (`3.38s`, canc. Pyro after `01:32.20 Freezing Trap` hit Barn Pew) | `18` (`22` / `6.97s`) | `37 → 9` (**`4.11`**) | Comb: `1` (`6.50%`) / Eye: `00:41.77` / ManaPot `01:24.72` |
| **F30** | `123.2s` | `82.2 / 73` | `00:02.54` B:Scorch ×5 → `00:09.93` FB | `0.85s` | `2` (`3.0s`) | `00:00.00→00:02.54` (`2.54s` late opener); `00:39.38→00:43.39` (`4.00s`, `00:36.37 Gruesome Wail`) | `17` (`21` / `6.75s`) | `33 → 9` (`3.67`) | Comb: `1` (`8.27%`) / Eye: `00:24.68` / **SpellblastPot `00:54.01` (`24.36%`)**, Ruby `01:08.96` |
| **F36** | `89.7s` | `59.8 / 50` | `00:00.16` B:Scorch ×5 → `00:07.51` FB *(snappy!)* | `0.54s` | `1` (`2.0s`) | `00:47.20→00:52.50` (`5.29s`, `00:46.49 Boiling Scream`); `01:19.91→01:29.17` (`9.26s`, `01:20.03 Piercing Wail` `8.0s` fear + `1.3s` recovery) | `11` (`15` / `7.24s`) | **`27 → 5` (`5.40`!!)** | Comb: `1` (`8.05%`) / **Eye: `0` (SKIPPED!)** / Ruby `00:42.55`, **SpellblastPot `01:00.45` (`32.62%`)** |
| **F41** | `133.8s` | `89.2 / 73` | `00:02.08` Pre-Pyro → 5× Scorch → `00:09.44` B:Pyro | `0.68s` | `4` (`6.7s`) | `00:39.24→00:42.09` (`2.85s`) & `00:45.47→00:48.49` (`3.02s`, `Fragmented Soul`/`Shadow Vent`); `01:53.39→01:56.17` (`2.77s`) + **`01:56.17→02:04.17` (`8.00s`**, `Soul Tether`); `02:10.28→02:13.13` (`2.84s`, `Shadow Vent`) | `15` (`23` / `8.09s`) | `29 → 8` (`3.62`) | **Comb: `0` (SKIPPED!) / Eye: `0` (SKIPPED!)** / Ruby `01:02.60`, ManaPot `01:28.07` |
| **F43** | `251.9s` | `168.0 / 147` | `00:01.01` Emerald Weakness → `00:01.16` Scorch ×5 → `00:08.89` FB | **`4.33s`** | `5` (`7.8s`) | `01:54.98→02:00.83` (`5.85s`, **Evocation** after `01:54.02 Read Leyline`); `03:19.96→03:22.71` (`2.75s`); `03:46.62→03:49.83` (`3.21s`, `Hurricane`); **`04:07.61→04:11.94` (`4.33s` dead tail!)** | `20` (`42` / **`12.02s`**) | `43 → 12` (`3.58`) | **Comb: `0/2` (SKIPPED!) / Eye: `0/2` (SKIPPED!)** / 3× Gems + 2× ManaPots + Evocation |
| **F44** | `222.2s` | `148.2 / 140` | `00:00.57` B:Scorch ×5 → `00:08.52` FB | `0.03s` | `3` (`2.9s`) | `00:55.86→00:58.57` (`2.71s`, `Unstable Dream` haste phase — next 12 casts `1.23s`!); `01:20.92→01:24.35` (`3.43s`, `Crushing Embrace` brambles) | `29` (`37` / `7.53s`) | `62 → 17` (`3.65`) | Comb: `1/2` (`5.29%`) / **Eye: `02:03.16` (1/2 uses!)** / 2× ManaPots (`00:51.87`, `02:52.69`) + 2× Gems |
| **F46** | `220.1s` | `146.8 / 116` | `00:00.33` B:Scorch ×5 → `00:07.71` FB | `0.22s` | **`8`** (`12.8s`) | `01:12.03→01:15.08` (`3.05s`, `Savage Slam`); **`02:14.52→02:28.90` (`14.38s`**, `02:14.75 Dreadful Screech` `10.0s` fear + **`4.38s` slow recovery**); `03:07.50→03:11.34` (`3.84s`); `03:14.29→03:17.30` (`3.01s`); `03:32.46→03:35.49` (`3.03s`, `Fixate` → Blink) | `29` (`37` / `7.47s`) | `55 → 16` (`3.44`) | Comb: `1/2` (`2.25%`) / **Eye: `00:14.64` (1/2 uses — ready at `03:14.64`!)** / 2× ManaPots (`00:42.63`, `02:45.84`) + Ruby `00:48.31` |

#### Key Boss Rotation & Cadence Forensics
1. **The Opener Fire Blast Delay Tax:** On **all 13 bosses**, Barn Pew hard-sequences **5 consecutive Scorches (`7.5s`) before casting his first `Fire Blast [10199]`** (`00:07.51` to `00:14.38`). Empirical cast deltas prove `Improved Fire Blast 2/2 [11078]` gives a **`6.00s` cooldown** (`min=5.963s`, `p10=5.996s`). Holding Fire Blast past `00:09` sacrifices **1.5 full Fire Blast cooldowns right off every single pull** (~1,200 damage + 1–2 `Heating Up` stacks sacrificed to save ~10% Fire Vulnerability scaling = ~120 damage on FB #1 — a **10:1 losing trade**).
2. **Pyroblast Cast-Time Check (Credited) vs `Heating Up` Overcap (Bleeding DPS):** Measuring every `B→C` millisecond delta across all `146` in-fight Pyroblasts confirms Barn Pew almost exclusively casts Pyroblast at 3 stacks of `Heating Up [400625]` (`144/146` casts completed in `1.23s–1.80s`, median `1.476s`; only 2 slow casts all raid: `F9 @00:22.91` `2.15s` and `F41 @01:45.73` `2.48s`). **However**, his stack conversion is massively leaky: **`493` boss `Heating Up` applications yielded only `127` in-fight Pyroblasts (`3.88 HU/Pyro`)**, versus `#1` Fire Mages at **`3.29–3.43 HU/Pyro`** (`Klixz 3.43`, `Don Don 3.29`, `Bas Blue 3.38`). Even at `#1`'s realistic `3.38` ratio, Barn Pew **munched ~19 full `1.5s` Pyroblasts** (`~50,000+` raw damage + Ignite!) by blindly queuing Scorch or pressing Fire Blast (1 stack on hit / 2 on crit) when sitting at 2–3 stacks — peaking on **F36 Gharalis (`27 HU → 5 Pyros = 5.40 HU/Pyro`, 4 lost Pyroblasts = `+129 DPS` left on the table!)**.
3. **Cooldown Blackout — 31 Minutes Without Pressing `Eye of the Beast` + 6 Missed `Combustion` Windows:** Empirical inter-fight timestamps (`F7 @00:59.83 → F9 @00:44.17 = 195.6s`) prove `Eye of the Beast [1287840]` has a **3-minute cooldown** (`20s` duration, `+7%` Spell Hit on use), and `Combustion [11129/28682]` has a **3-minute cooldown**. Yet:
   - Between `F30 @00:24.68` and `F44 @02:03.16` (**`1,879.8s` = 31 minutes 20 seconds**), Barn Pew pressed `Eye of the Beast` **ZERO times** — skipping it on **F36 Gharalis**, **F41 Kathris**, and **F43 Council of Thorns**!
   - He skipped `Combustion` completely on **F41 Kathris (`02:14`)** and **F43 Council (`04:12`)**, and failed to get a 2nd `Combustion` OR 2nd `Eye of the Beast` on ANY of the four `>220s` bosses (**F24 `224s`, F43 `252s`, F44 `222s`, F46 `220s`**).
   - On **F7 Ancient of Decay (`73.7s`)**, he popped `Eye of the Beast` at `00:59.83`, throwing away `6.09s` (`30.5%`) of the 20s buff to boss death.
4. **`55` Cancelled Boss Begincasts (`~80.8s` lost):** Worst movement/anticipation leaks were **F24** (`10` cancels, `~15.4s`), **F46** (`8` cancels, `~12.8s`), and **F20** (`7` cancels, `~10.5s` — including back-to-back cancelled Pyroblasts at `00:46.07` & `00:47.82`!).

---

### 2B. All 25 Trash Pulls Audit (`F3..F40` — Why Trash DPS Was Only `458.3`)

Across **`1,172.42s` (`19m 32.42s`)** of trash combat, Barn Pew averaged **`458.3 DPS`** (`537,327` dmg, `469` total casts = **`24.0 CPM`** vs `35.8 CPM` on bosses) with **`471.17s` of dead gaps `>2.5s`** (including `16.70s` on zero-event pulls `F15` + `F35`) — meaning **40.2% of all trash combat was spent completely idle** (`140.93s` late openers/zero-cast pulls + `330.24s` mid-pull gaps)!

| Pull | Trash Pack | Dur | DPS | Active | Raid Rk | Casts (`CPM`) | 1st Cast | Dead Gaps `>2.5s` | Canc. | Cast Composition & Forensic Notes |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **F3** | Steelbark Ancient | `54.41s` | `143.2` | `59.49%` | `#10` | `23` (`25.4`) | **`20.15s`** | `20.15s` | `1` | `15 Scorch, 4 FB, 4 Pyro` — **20.15s AFK on pull!** |
| **F4** | Druid of the Claw | `115.94s` | `470.8` | `67.36%` | `#11` | `53` (`27.4`) | `1.89s` | **`38.03s`** | `4` | `25 AE, 16 Scorch, 5 FB, 2 R1 BW, 2 Blink` — gaps `00:22.77→00:36.55` (`13.77s`), `01:22.27→01:35.58` (`13.32s`); 1× `Counterspell` (`Wrath`) |
| **F5** | Druid of the Claw | `25.70s` | `173.7` | **`22.85%`** | `#9` | `6` (`14.0`) | **`11.48s`** | `17.24s` | `1` | `4 Scorch, 1 FB, 1 Blink` — **11.48s late opener** |
| **F6** | Druid of the Claw | `71.42s` | `231.0` | `65.00%` | `#10` | `33` (`27.7`) | `5.41s` | `19.43s` | `3` | `25 Scorch, 5 FB, 3 Pyro` — `00:43.01→00:57.02` (`14.02s` gap), 0 AoE |
| **F10** | Huntress | `3.21s` | `413.3` | `72.25%` | `#8` | `2` (`37.4`) | `0.87s` | `0.00s` | `0` | `1 R1 BW, 1 FB` — snappy finish |
| **F11** | Blackthorne Sentinel | `39.37s` | `743.7` | `80.78%` | `#8` | `21` (`32.0`) | `4.70s` | `4.70s` | `3` | `16 AE, 1 CS, 1 Read Leyline (00:23.83), 1 Gem, 1 Pot` |
| **F12** | Druid of the Claw | `38.93s` | `700.3` | `92.01%` | `#9` | `21` (`32.4`) | `3.03s` | `7.65s` | `1` | `12 AE, 6 Scorch, 2 FB, 1 R1 BW` — good uptime |
| **F13** | Druid of the Claw | `56.79s` | `621.4` | `56.73%` | `#9` | `23` (`24.3`) | `3.71s` | **`23.24s`** | `0` | `21 AE, 1 R1 BW, 1 FB` — **`00:25.75→00:45.27` (`19.53s` blackout!)** |
| **F15** | Lady Starsong / Sendariel | `11.65s` | **`0.0`** | **`0%`** | `—` | **`0` (`0.0`)** | **`11.65s`** | **`11.65s`** | `0` | **ZERO CASTS — completely AFK/out of range** |
| **F16** | Lady Starsong / Sendariel | `17.14s` | `356.2` | `68.51%` | `#7` | `8` (`28.0`) | `1.50s` | `2.90s` | `1` | `5 Scorch, 2 FB, 1 Pyro` |
| **F17** | Blackthorne Sentinel | `28.86s` | `530.8` | `55.18%` | `#8` | `12` (`24.9`) | `0.25s` | `13.00s` | `1` | `7 AE, 1 R1 BW, 1 FB, 1 Blink` + **`Conjure Mana Ruby` mid-pull `@00:03.21` (`2.95s` cast + `7.36s` gap!)** |
| **F18** | Ancient Protector | `30.36s` | `422.2` | `66.54%` | `#8` | `14` (`27.7`) | `7.76s` | `7.76s` | `2` | `11 Scorch, 2 FB, 1 Pyro` — `7.76s` late opener |
| **F19** | Elder Frostsaber | `83.84s` | `620.0` | `51.46%` | `#9` | `27` (`19.3`) | **`11.39s`** | **`44.07s`** | `3` | `21 AE, 3 FB, 1 R1 BW` + **`Wizard Oil` mid-combat `@00:45.28` (`12.77s` gap before + `8.47s` after!)** |
| **F22** | Snow Giant | `159.36s` | `410.5` | **`45.84%`** | `#10` | `57` (`21.5`) | `4.23s` | **`79.57s`** | `3` | `27 AE, 16 Scorch, 5 FB, 3 R1 BW, 4 Blink` + **`Cat Familiar` mid-combat `@01:22.17` (`12.94s` gap after!)**; 4 gaps `>12s` |
| **F23** | Stone Giant | `44.60s` | `630.7` | `86.05%` | `#10` | `22` (`29.6`) | `5.51s` | `11.04s` | `2` | `10 AE, 7 Scorch, 3 FB, 1 Pyro, 1 R1 BW` |
| **F25** | Blackthorne Ranger | `34.54s` | `721.4` | `76.75%` | `#9` | `17` (`29.5`) | `5.94s` | `9.89s` | `2` | `12 AE, 2 Scorch, 1 R1 BW, 1 FB, 1 Blink` |
| **F26** | Snow Giant | `16.66s` | `397.9` | `52.93%` | `#8` | `6` (`21.6`) | `5.72s` | `5.72s` | `1` | `5 Scorch, 1 FB` — `5.72s` late opener |
| **F28** | Lady Starsong / Sendariel | `111.89s` | `334.0` | `70.83%` | `#11` | `40` (`21.5`) | **`11.90s`** | **`47.95s`** | **`7`** | `26 Scorch, 6 FB, 3 Pyro, 3 Mana Shield` + **`Supreme Power` mid-pull `@01:40.45`**, `15.22s` gap (`00:46.45→01:01.67`), 7 cancels |
| **F29** | Old Gloomlurker *(pull)* | `8.72s` | **`0.0`** | **`0%`** | `—` | **`0` (`0.0`)** | `2.44s` | `6.28s` | `1` | **1 cancelled Scorch at `00:02.44`, 0 dmg** |
| **F33** | Underdusk Frenzy | `5.43s` | **`0.0`** | **`0%`** | `—` | `1` (`11.1`) | `3.12s` | `3.12s` | `0` | **Only cast `Greater Mageblood Elixir` at `00:03.12` — 0 dmg** |
| **F35** | Underdusk Frenzy | `5.05s` | **`0.0`** | **`0%`** | `—` | **`0` (`0.0`)** | **`5.05s`** | **`5.05s`** | `0` | **ZERO EVENTS — 0 dmg** |
| **F37** | Ancient Protector | `95.65s` | `373.8` | **`39.79%`** | `#11` | `31` (`19.4`) | **`9.67s`** | **`54.55s`** | `1` | `17 AE, 10 Scorch, 2 FB, 1 R1 BW, 1 Blink` — **3 massive gaps: `00:00→00:09.67`, `00:30.13→00:45.46` (`15.33s`), `00:51.14→01:05.39` (`14.24s`)** |
| **F38** | Stone Giant | `26.19s` | `716.2` | `86.52%` | `#10` | `15` (`34.4`) | `1.45s` | `2.78s` | `1` | `10 Scorch, 2 FB, 2 Pyro` + **`Cat Familiar` `@00:01.45`** |
| **F39** | Druid of the Claw | `52.78s` | `547.8` | `61.71%` | `#10` | `21` (`23.9`) | `3.05s` | **`21.87s`** | `1` | `12 AE, 4 Scorch, 2 R1 BW, 2 FB, 1 Pyro` — `00:21.48→00:35.94` (`14.46s` gap) |
| **F40** | Druid of the Claw | `33.93s` | `846.0` | `77.63%` | `#10` | `16` (`28.3`) | `7.46s` | `13.53s` | `1` | `11 AE, 4 Scorch, 1 FB` — `7.46s` late opener |
| **TRASH TOTAL** | **25 Pulls** | **`1,172.42s`** | **`458.3`** | `~60%` | — | **`469` (`24.0`)** | `avg 6.1s` | **`471.17s`** (`40.2%`) | **`40`** | **Trash Damage:** `AE 318.0k (191)`, `Scorch 98.3k (168)`, `FB 51.5k (51)`, `Pyro 28.4k (18)`, `Ignite 21.3k`, `R1 BW 19.8k (15)` — **`0` Flamestrike, `0` Cone of Cold, `0` Sapper, `0` Cryoblast!** |

**Why Trash DPS Is Only `458.3` for a Fire Mage (4 Root Causes):**
1. **40.2% Dead Time (`471.17s` / `1,172.42s`):** Late openers (`F3 20.15s`, `F28 11.90s`, `F5 11.48s`, `F19 11.39s`, `F37 9.67s`, `F18 7.76s`, `F40 7.46s`) plus multi-pull chain downtime where Barn Pew stops to drink instead of drinking *while* tanks run between packs and cancelling drinks on pull.
2. **Non-Combat Maintenance Cast Mid-Pull:** `Conjure Mana Ruby` (`F17 @00:03.21`), `Wizard Oil` (`F19 @00:45.28`), `Cat Familiar` (`F22 @01:22.17`, `F38 @00:01.45`), `Supreme Power` (`F28 @01:40.45`), `Greater Mageblood Elixir` (`F33 @00:03.12`) — all burned combat GCDs during active pulls.
3. **Zero `Flamestrike [10216]` / `Cone of Cold [10161]` / `Goblin Sapper Charge [13241]` / `Greater Cryoblast [1302309]`:** Relying purely on `Arcane Explosion` (`191` casts) + **Rank 1 `Blast Wave [11113]`** (`15` casts = `19.8k`, vs `~47k` at Rank 5!) and **168 single-target Scorches** on multi-mob pulls (`F4, F6, F22, F28, F37`) forfeits massive AoE throughput.
4. **4 Zero-Damage Pulls (`F15, F29, F33, F35`):** `30.85s` of combat with zero damage contributed.

---

## Section 3: Spec-Specific Deep Forensic Audits & `#1` Forever Benchmark Diff

### 3A. Classic+ Forever Fire Mage Meta & Talent Tree Diff vs `#1` Benchmarks

Every single `#1` Zone 3002 Fire Mage in Classic+ Forever plays a **Hybrid Fire/Arcane build** built around **`Heating Up [400624]`** (3 stacks = `1.5s` Pyroblast) + **`Arcane Blast [400574]` + `Missile Barrage [400588]`** (free, 2×-speed hasted `Arcane Missiles` channels that solve Fire's mana bottleneck AND spike DPS), and on pure/heavy ST fights swaps `Burning Soul` for **`Accelerant [11069] 5/5`** (reduced `Fireball` cast time). Barn Pew's `17/31/3` build is stuck in a **pure Scorch-spam template with 8 wasted/suboptimal talent points**:

| Talent Slot / Tree | Barn Pew (`17/31/3`) | `#1` Klixz Mage (`17/31/3`, Bandalar `1,362.9`) | `#1` Don Don (`17/31/3`, Council `2,054.8`) | `#1` Bas Blue (`15/33/3`, Wild King `1,036.8`) | Impact Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`Wand Specialization [6057]`** *(Arc)* | **`2/2` (DEAD!)** | `0/2` | `0/2` | `0/2` | **LITERAL 0.00% VALUE — Barn Pew cast `0` wand shots across all 38 fights!** |
| **`Arcane Resilience [28574]`** *(Arc)* | **`3/3`** | `0/3` | `3/3` | `0/3` | Armor-only defensive filler; steals points from `Improved Channeling`. |
| **`Arcane Impact [11242]`** *(Arc)* | **`3/3`** | `0/3` | `0/3` | `0/3` | Buffs Arcane spell crit damage, yet Barn Pew never took `Arcane Blast` or `Missile Barrage`! |
| **`Arcane Blast [400574]`** *(Arc)* | **`0/1` (MISSING!)** | **`1/1`** | **`1/1`** | **`1/1`** | Core hybrid mana-dump + 2× `Missile Barrage` proc engine (`17` casts on Wild King!). |
| **`Missile Barrage [400588]`** *(Arc)* | **`0/2` (MISSING!)** | **`2/2`** | **`2/2`** | **`2/2`** | **MASSIVE LOSS:** `0`-mana, 2×-speed `Arcane Missiles` (`10` procs / `37` missiles = `96.5 DPS` free on Wild King!). |
| **`Improved Channeling [11237]`** *(Arc)* | **`0/5` (MISSING!)** | **`5/5`** | `2/5` | **`5/5`** | Directly scales `Missile Barrage` `Arcane Missiles` throughput. |
| **`Accelerant [11069]`** *(Fire)* | **`0/5` (MISSING!)** | `0/5` | `0/5` | **`5/5`** | Enables **`Fireball [10151]` (`2,319` avg hit = `209.8 DPS` on Wild King)** vs Barn Pew's `776` avg Scorch spam! |
| **`Burning Soul [11083]`** *(Fire)* | `3/3` | `3/3` | `3/3` | `0/3` | Dropped by Bas Blue on ST (`15/33/3`) to unlock `Accelerant 5/5` + `Arcane Blast`/`Missile Barrage`. |
| **`Precision [29438]`** *(Frost)* | `3/3` (`+6%` all hit) | `3/3` | `3/3` | `3/3` | Correct mandatory 3 points in Forever (`+6%` all-school Spell Hit). |

### 3B. The Rank 1 `Blast Wave [sp=11113]` Action-Bar Disaster

Across the entire raid (**14 boss casts + 15 trash casts = `29` casts, `150` total hits**), Barn Pew cast **Rank 1 `Blast Wave [sp=11113]`** instead of **Rank 5 `Blast Wave [sp=13021]`**:
- **Barn Pew (`sp=11113`, Rank 1):** `29` casts, `150` hits, **`313.1` avg hit** (`46,967` total damage: `27,179` bosses / `19,788` trash).
  - F1 Bandalar: `2` casts, `12` hits, **`365.8` avg** (`4,390` dmg / `37.7 DPS`).
  - F43 Council: `4` casts, `33` hits, **`289.9` avg** (`9,567` dmg / `38.0 DPS`).
  - F46 Wild King: `1` cast, `6` hits, **`276.3` avg** (`1,658` dmg / `7.5 DPS`).
- **`#1` Forever Benchmarks (`sp=13021`, Rank 5):**
  - Klixz Mage (Bandalar): `2` casts, `13` hits, **`753.2` avg** (`9,791` dmg / `86.2 DPS`) — **2.06× harder per hit (+48.5 DPS on F1 alone!)**.
  - Don Don (Council): `1` cast, `12` hits, **`698.4` avg** (`8,381` dmg) — **2.41× harder per hit (+54 DPS on F43 across Barn Pew's 33 hits!)**.
  - Bas Blue (Wild King): `3` casts, `12` hits, **`786.0` avg** (`9,432` dmg / `50.2 DPS`) — **2.84× harder per hit!**
- **Total Free Damage Deleted by One Downranked Button:** `150 hits × ~420 lost dmg/hit ≈ ~63,000+ raw damage` thrown directly in the bin (plus massive Ignite scaling from `~30%` crit!).

### 3C. Direct Apples-to-Apples `#1` Forever Benchmark Diffs (F1, F43, F46)

| Metric | **F1 Bandalar:** Barn Pew vs `#1` Klixz Mage | **F43 Council:** Barn Pew vs `#1` Don Don | **F46 Wild King:** Barn Pew vs `#1` Bas Blue |
| :--- | :--- | :--- | :--- |
| **Duration / ilvl / Spec** | `116.50s` / `63` / `17/31/3` vs `113.61s` / **`62`** / `17/31/3` | `251.94s` / `64` / `17/31/3` vs `226.52s` / **`61`** / `17/31/3` | `220.13s` / `64` / `17/31/3` vs `187.95s` / `64` / **`15/33/3`** |
| **Total DPS (Gap)** | `1,025.6` vs **`1,362.9`** (**`-337.3 DPS`**) | `1,053.7` vs **`2,054.8`** (**`-1,001.1 DPS`**) | `687.5` vs **`1,036.8`** (**`-349.3 DPS`**) |
| **Total Casts (`CPM`)** | `77` (`39.7`) vs **`85` (`44.9`)** | `156` (`37.2`) vs `154` (`40.8`) | `122` (`33.3`) vs **`147` (`46.9`)** |
| **Weapon + Permanent Enchant** | `Witchblade` (`Revelation`) vs **`Soulrip Staff` (`+65 SP`)** | **`Soulrip Staff` (UNENCHANTED!)** vs `Elemental Mage Staff` (`+65 SP`) | **`Soulrip Staff` (UNENCHANTED!)** vs `Elemental Mage Staff` (`+65 SP`) |
| **Single-Target Filler DPS** | `31` Scorch (`782` avg, `201 DPS`) vs `25` Scorch (**`911` avg**, `201 DPS`) + `5 AB` + `5 AM` (`59 DPS`) | `48` Scorch (`589` avg, `108 DPS`) vs `21` Scorch (`739` avg) + `3 AB` + `10 AM` | `64` Scorch (`776` avg, `212 DPS`) vs **`17 Fireball` (`2.3k` avg, `210 DPS`) + `17 AB` (`67 DPS`) + `37 AM` (`97 DPS`) + `12` Scorch (`52 DPS`) = `425 DPS`!** |
| **Fire Blast CPM & DPS** | `12` (`6.2`, `115 DPS`, `8.3%` miss) vs `11` (`5.8`, `135 DPS`, `0%` miss) | `20` (`4.8`, `71 DPS`) vs `12` (`3.2`, `56 DPS`) | `29` (`7.9`, `144 DPS`, `6.9%` miss) vs **`29` (`9.3`, `220 DPS`, `0%` miss)** |
| **AoE Suite** | `19 AE` (`6.0` tgts, `397 DPS`) + `2 R1 BW` (`38 DPS`) vs `22 AE` (`6.4` tgts, `502 DPS`) + **`2 R5 BW` (`86 DPS`)** | `61 AE` (`7.4` tgts, `669 DPS`) + `4 R1 BW` (`38 DPS`) + **`0` FS / `0` CoC** vs `48 AE` (`15.5` tgts*, `1,177 DPS`) + **`7 Flamestrike` (`309 DPS`) + `4 CoC` (`126 DPS`) + `1 R5 BW` (`37 DPS`)** | `5 AE` (`40 DPS`) + `1 R1 BW` (`7.5 DPS`) vs **`3 R5 BW` (`50 DPS`) + `1 CoC` (`12 DPS`)** |
| **Engineering / Scrolls** | `0` vs **`Sapper` (`31.6 DPS`) + `Cryoblast` (`19.3 DPS`)** | `0` vs **`Sapper` (`50.4 DPS`) + `Cryoblast` (`30.0 DPS`)** | `0` vs **`Cryoblast` (`20.1 DPS`) + `Sapper` (`8.6 DPS`)** |
| **CDs / Potions / Innervate** | `0` Spellblast Pot, `1` Evocation, `0` Innervate vs **`1` Spellblast Pot (`26.4%`)**, `0` Evoc, `1` Innervate | **`0` Comb, `0` Eye**, `0` Spellblast, `1` Evoc vs **`1` Comb, `1` Analyzing Weaknesses**, `1` Evoc, `98.6%` Mageblood | `1` Comb (`2.3%`), `1` Eye, `0` Spellblast, `0` Innervate vs `1` Comb (`5.9%`), **`2` Spellblast Pots (`31.9%`)**, `2` Innervates |

*(\*Honest raid-strat note on F43 Council: Don Don's raid stacked `15.5` targets/AE vs our raid's `7.4` targets/AE, which accounts for ~half of the 1,001 DPS raw gap; the other **`+400–480 DPS`** is 100% Barn Pew's own missing Flamestrike, Cone of Cold, Rank 5 Blast Wave, Combustion, Eye of the Beast, Spellblasting Potions, Sapper/Cryoblast, and `+65 SP` weapon enchant!)*

### 3D. Spell Hit (`5.12%` Boss Miss Rate) & Why F14 (`70`), F24 (`73`), F27 (`75`) Dipped

In Classic+ Forever, raid bosses (`+3` level) require **`17%` Spell Hit** (`Precision 3/3 [29438]` = `+6%` all-school hit → **`11%` needed from gear**). Barn Pew does **not** have 2-piece Tier 1 (`Manaflare` `[1300947]` Hit bonus like `#1` Bas Blue) and wears **6-piece `Sorcerer's`** + `Eye of the Beast` (`+7%` hit only during 20s active window):
- **Aggregated Boss ST Fire Spells (`Scorch + Fire Blast + Pyroblast`):** `977` casts → `927` hits → **`50` MISSED SPELLS (`5.12%` miss rate!)** (`34` Scorch `5.52%`, `11` Fire Blast `4.82%`, `5` Pyroblast `3.76%`).
- **Why F14 Sylvestris dipped to `70` (despite `0.00s` dead gaps & `98.37%` active!):**
  1. **6× `Remove Lesser Curse [475]`** (`9.0s` of GCDs — matching Arcane Mage `Doubt Cleanfuse`'s 6 dispels; necessary team utility, ~6% direct DPS cost).
  2. **`8.99%` Spell Miss Rate (`8/89` casts missed: `5` Scorch, `2` FB, `1` Pyro)** + low crit RNG (`20.0%` FB crit) + `14.90%` Draconic Emblem uptime (only 4 procs) crushed Ignite to `263.4` avg (`53.3 DPS`).
  3. **No pre-cast Pyroblast, `0` Spellblasting Potion** (drank Mana Pot at `01:28.91`), and Scorch-only filler.
- **Why F24 Ala'ro dipped to `73`:** `56.87s` dead gaps (`77.33%` active, `7.01s` opener delay), `10` cancelled casts (`~15.4s`), `73.33%` Fire Vulnerability uptime, `Eye of the Beast` held to `02:27.23` (1/2 uses), `48 HU → 10` Pyros (`4.80 HU/Pyro` — 6 lost Pyros!), and only `9` AE / `2` R1 BW / `0` Flamestrike on multi-mob waves.
- **Why F27 Tracker Stillwind dipped to `75` (despite only `3.38s` dead gaps!):** Catastrophic **`9.21%` spell miss rate (`20.00%` Pyro miss = 2/10 missed, `11.11%` FB miss = 2/18 missed, `6.25%` Scorch miss = 3/48 missed)** deleting `~8,500+` raw damage (`~65 DPS`) + `5` cancelled casts (`~7.4s`) + `37 HU → 9` Pyros (`4.11 HU/Pyro`) + `0` Spellblast Pot + pure Scorch filler on a 100% single-target boss.

*(Same-Raid Mage Note: Barn Pew was our raid's sole Fire Mage — `Doubt Cleanfuse` ran Arcane `32/16/3`, so there is no same-spec mirror; both Mages shared curse dispel duty evenly on F14 (`6` each) and F41 (`2` vs `1`).)*

### 3E. Gear, Enchants, Swaps (`F1 → F24 → F46`), Exact-`sp=` Consumables & Raid Buffs Audit

- **Mid-Raid Gear Swaps (`F1/F24` → `F46`):**
  1. **Weapon / Off-Hand:** Swapped `Witchblade` (ilvl 62, `Revelation` + `Wizard Oil`, `enchantId 8217`) + `Tome of the Lost` (ilvl 63) → newly looted **`Soulrip Staff` (ilvl 70, `id=278229`)** BEFORE **F43 Council** (proven by `Soulrip [1307288]` procs on F43, F44, F46!). **CRITICAL LEAK:** Equipped `Soulrip Staff` with **ONLY temp `Wizard Oil (2627)` — ZERO permanent `+65 Spell Power` (`enchantId 7662`)** across F43, F44, and F46 (`694.31s` = 11m34s of late-raid bosses)! Every `#1` Fire Mage runs **`+65 Spell Power` + `Wizard Oil` (`7662`)** on their 2H staff.
  2. **Wand:** Upgraded `Bonecreeper Stylus` (ilvl 62) → `Wand of Forgotten Wails` (ilvl 70, `id=278226`).
- **Missing / Suboptimal Enchants:**
  - **`Weapon (F43/F44/F46): Soulrip Staff`** — **MISSING `+65 Spell Power` (`7662`)!** (Biggest single gear leak in the entire audit.)
  - **`Back: Astral Veil (ilvl 68)`** — **UNENCHANTED** across all 3 snapshots (`F1/F24/F46`; Bas Blue runs `+5 All Resistances [1888]`).
  - **`Legs: Sorcerer's Leggings (ilvl 66)`** — `Spell Power +6 and Armor +40 (8492)` instead of **`Healing and Spell Damage +8 (2544)`** (used by all 3 `#1` Fire Mages: `-2 SP`).
  - **`Feet: Sorcerer's Sandals (ilvl 60)`** — `Spell Power +6 and Armor +40 (8492)` instead of **`Speed Increase (8737)`** (used by `#1` Klixz & Don Don — directly reduces cancelled casts on movement bosses like F20, F24, F41, F46).
- **Exact-`sp=` Consumables Audit (All 13 Bosses):**
  - **100.00% Uptime on ALL 13 Bosses (Elite!):** `Supreme Power [17628]` (Flask), `Well Fed [1249520]` (Stat Food), `Well Fed XP Boost [1243969]`, `Greater Arcane Elixir [17539]`, `Fire Power [7844]` (Elixir of Firepower), `Elixir of the Mongoose [17538]` (blanket crit in Forever), `Elixir of Greater Fortitude [1250931]`, `Mage Armor [22783]`.
  - **CRITICAL CONSUMABLE GAPS:**
    * **`Major Spellblasting Potion [1251932]`:** Only **`2` uses across 13 bosses** (`F30 @00:54.01` = **95 parse**, `F36 @01:00.45` = **91 parse**) vs **`12` Major Mana Potions `[17531]`** (and `0` potions on F9 & F20!).
    * **`Dragonbreath Chili [15851]`:** **`0%` all raid** (stacks ON TOP of `Well Fed [1249520]` in Classic+ Forever — free fire procs!).
    * **`Greater Mageblood Elixir [1250948]`:** **`0.00%` on bosses** (only drank 1 on `F33` trash; Don Don had `98.58%` on Council to curb mana burn!).
    * **`Goblin Sapper Charge [13241]` & `Greater Cryoblast [1302309]`:** **`0` uses** across the entire raid (every `#1` Fire Mage uses both!).
- **Raid Buff Gaps (Coordinate with Officers/Party Assignment!):**
  - **`Moonkin Aura [24907]` / `Leader of the Pack [24932]`** (blanket crit in Forever, mutually exclusive): **`0%` on 8 of 13 bosses** (`F1, F7, F9, F14, F27, F30, F41, F43`)! Getting into a Druid crit group every boss is free `+3%` Spell Crit (more `Heating Up` + bigger `Ignite`!).
  - **`Prayer of Fortitude [21564]` & `Prayer of Spirit [27681]`:** **`0%` on the first 8 bosses (`F1..F30`)**; **`Gift of the Wild [21850]`:** **`0%` on the first 6 bosses (`F1..F24`)**! Speak up pre-pull when missing raid buffs.
  - **`Innervate [29166]`:** `0` received all night (vs 1 on Klixz Bandalar, 2 on Bas Blue Wild King).
- **Death Forensics:** **`0 Deaths`** across all 38 fights (`119` boss DTPS = `0.1`, cleanly used `Major Healthstone [11732]` on `F44 @01:29.51` and `Blink` defensively on `F46 Fixate`). Zero survival complaints.

---

## Section 4: Legitimate Data-Backed Strengths

1. **Elite Boss Cadence — 2nd Tightest Caster in the Raid (`185.41s` Total Boss Dead Gaps):** Across `32m 59.54s` of boss combat, Barn Pew posted **`0.00s` dead gaps on F14 (`96.1%` GCD eff.)**, **`2.54s` on F1 (`94.0%`)**, **`3.38s` on F27 (`89.4%`)**, **`6.14s` on F44 (`99.07%` active / `94.5%` GCD eff.)**, and **`86.0%` overall GCD efficiency (`1,135 / 1,319.7`)**.
2. **6 Bosses at 90–95 Parse & `0` Deaths Across All 38 Fights:** `95` (F30), `93` (F9), `92` (F7), `91` (F1, F36), `90` (F20), with zero wipes/deaths and smart survival timing (`Major Healthstone` on F44, `Blink` on F46 `Fixate`).
3. **100.00% Core Flask, Elixir & Stat-Food Discipline:** Perfect `100.00%` uptime across all 13 bosses on `Supreme Power [17628]`, `Well Fed [1249520]`, `Greater Arcane Elixir [17539]`, `Fire Power [7844]`, `Mongoose [17538]`, and `Mage Armor [22783]`.
4. **Reliable `Fire Vulnerability [22959]` Uptime (`94.3%–99.2%` on 12/13 Bosses) & Clean 3-Stack Pyroblast Discipline:** Maintained `97.1%–99.2%` Scorch debuff on 9 bosses (`F1, F14, F27, F30, F36, F41, F43, F44, F46`), pre-cast Pyroblast cleanly on 6 boss pulls (`F1, F7, F9, F20, F27, F41`), and executed `144/146` in-fight Pyroblasts at true 3-stack `Heating Up` speed (`1.476s` median).
5. **Selfless Raid Utility on F14 & F41:** Absorbed **`6× Remove Lesser Curse` (`Ruination`)** on F14 (matching `Doubt Cleanfuse`'s 6) and `1× Tortured Mind` on F41 without dying or dropping boss cadence, plus landed `1× Counterspell` (`Wrath`) on F4 trash.

---

## Section 5: Brutally Honest Priority Action Plan (11 Ultra-Specific, Timestamp-Backed Fixes)

1. **Replace Rank 1 `Blast Wave [sp=11113]` with Rank 5 `Blast Wave [sp=13021]` on Your Action Bars Immediately (`+45 to +55 DPS` on Every AoE Boss & Trash Pack):**
   - Every single one of your `29` Blast Waves (`150` hits) was **Rank 1 (`313.1` avg)** vs `#1` Fire Mages' **Rank 5 (`698–786` avg)**. On F1 Bandalar (`2` casts) this single bar typo cost **`-48.5 DPS`** vs Klixz Mage; on F43 Council (`4` casts / `33` hits) it cost **`-54 DPS`**; across the raid it deleted `~63,000+` raw damage. Check every spell rank in your spellbook before next lockout.
2. **Respec Out of Pure Scorch (`2/2 Wand Spec` = `0` Wand Shots!) into the `#1` Classic+ Forever Hybrid Fire/Arcane Build (`+120 to +220 ST DPS` + Solves Mana):**
   - Drop dead **`Wand Specialization 2/2 [6057]`**, **`Arcane Resilience 3/3 [28574]`**, and **`Arcane Impact 3/3 [11242]`** immediately. Pick up **`Arcane Blast 1/1 [400574]` + `Missile Barrage 2/2 [400588]` + `Improved Channeling 5/5 [11237]`** (used by 3/3 `#1` Fire Mages). For single-target progression/parsing like F46 Wild King, run Bas Blue's **`15/33/3`** with **`Accelerant 5/5 [11069]`** (dropping `Burning Soul 3/3` / `Arcane Meditation 2/3`) to replace `776`-avg Scorch spam with **`2,319`-avg `Fireball [10151]`** + **`0`-mana hasted `Missile Barrage` `Arcane Missiles`** (`373 DPS` on Wild King alone!).
3. **Enchant `Soulrip Staff` with `+65 Spell Power` (`enchantId 7662`) + Fix Remaining Gear Enchants (`+45 to +60 Boss DPS`):**
   - You played F43 Council, F44 Nythus, and F46 Wild King (`11m 34s` of boss combat) with **0 permanent enchant** on `Soulrip Staff` (`Wizard Oil` only). Put **`+65 Spell Power`** on `Soulrip Staff` right now (matching 3/3 `#1` Mages), enchant **`Back: Astral Veil`** (`+5 All Resistances [1888]` or threat/cloak enchant), upgrade **`Legs: Sorcerer's Leggings`** from `+6 SP [8492]` to **`+8 SP [2544]`**, and strongly consider **`Speed Increase [8737]`** on Boots to cut movement-induced cast cancels.
4. **Never Skip `Combustion [28682]` or `Eye of the Beast [1287840]` — Enforce a Strict 3-Minute Opener + Re-Use Rule (`+35 to +70 DPS` on F24/F36/F41/F43/F44/F46):**
   - You went **31m 20s** (`F30 @00:24.68` → `F44 @02:03.16`) without pressing `Eye of the Beast` (0 uses on F36, F41, F43), skipped `Combustion` completely on **F41 (`02:14`)** and **F43 (`04:12`)**, wasted `6.1s` of Eye on **F7 (`00:59.83/01:13.74`)**, and never got a 2nd activation of either 3-min CD on ANY `>220s` boss (**F24, F43, F44, F46**). Rule: pop both inside `00:08–00:15` after Fire Vuln stacks so every `3m30s+` fight guarantees **2 full bursts** (e.g., `00:10` & `03:10`).
5. **Flip Your Potion Economy from `12× Major Mana` / `2× Spellblasting` to `Major Spellblasting Potion [1251932]` on Every Boss (`+40 to +80 DPS`):**
   - Your ONLY two Spellblasting Potion bosses were **`F30` (95 parse)** and **`F36` (91 parse)** — proof inside your own log! Drinking a Mana Potion at `00:22.42` on a `73.7s` boss (`F7`) or drinking **0 potions** on `F9` (`149s`) and `F20` (`96s`) is massive free DPS left in your bags. Stack **`Greater Mageblood Elixir [1250948]`** (`0%` boss uptime vs Don Don's `98.6%`), add **`Missile Barrage`** free casts, use your Skyborne racial **`Read Leyline [1259705]`** more than once on bosses, and ask `Jet Lagg`/`Miz Xx` for an Innervate on 3.5–4 min bosses so you pop **1–2 `Major Spellblasting Potions`** every fight (matching Bas Blue's `2×` on Wild King).
6. **Close Your `5.12%` Boss Spell Miss Rate (`50 / 977` ST Misses) Toward the `17%` Forever Cap (`+35 to +55 Boss DPS`):**
   - Missing `9.0%` on F14 (`70` parse), `9.2%` on F27 (`75` parse — `20%` Pyro miss!), and `9.6%` on F30 kills both direct damage and `Heating Up`/`Ignite` chains. Target `11%` gear hit (+`6%` `Precision 3/3`), prioritize **2-piece Tier 1 `Manaflare` Hit bonus (`[1300947]`)** and hit pieces (all 3 `#1` Mages wear `Jewel of the Guard Captain`), and use `Eye of the Beast` (`+7%` hit) on CD.
7. **Stop Overcapping `Heating Up [400625]` Stacks (`3.88 HU/Pyro` → `#1` Standard `3.30–3.43`) (`+25 to +45 Boss DPS`):**
   - You wasted **`~19` full `1.5s` Pyroblasts** across 13 bosses (`493 HU → 127` in-fight Pyros), worst on **F36 Gharalis (`27 HU → 5 Pyros`, 4 lost Pyros = `-129 DPS`!)**, **F24 Ala'ro (`48 → 10`)**, **F9 (`40 → 9`)**, and **F27 (`37 → 9`)**. Track `Heating Up` stacks dead-center on your HUD: never cast `Fire Blast` (which grants 1–2 stacks) or queue an extra filler when sitting at 2–3 stacks — dump `Pyroblast` immediately at 3 stacks.
8. **Stop Holding `Fire Blast [10199]` (`6.0s` CD) Past `00:09` on Openers & Tighten Mid-Fight Drift (`+20 to +35 Boss DPS`):**
   - Weave `Fire Blast` after Scorch #1–#2 (`~00:03.0s`) instead of after Scorch #5 (`00:08–00:14`) to gain `+1` to `+2` extra Fire Blasts per boss and accelerate your first 3-stack `Pyroblast`. Tighten mid-fight drift from `7.47s–13.81s` avg gaps down toward `#1` Bas Blue's `6.48s` (`9.3 CPM` on Wild King vs your `7.9 CPM`).
9. **Add Full Forever AoE Kit (`Flamestrike [10216]`, `Cone of Cold [10161]`, `Goblin Sapper Charge [13241]`, `Greater Cryoblast [1302309]`) for F43 Council, F1 Bandalar & Trash (`+200 to +350 DPS` on Council & Trash):**
   - You cast **`0` Flamestrikes, `0` Cone of Colds, `0` Sappers, and `0` Greater Cryoblasts** all night. On F43 Council, Don Don pulled **`309 DPS` from `7` Flamestrikes**, **`126 DPS` from `4` Cone of Colds**, **`50 DPS` from `1` Sapper**, and **`30 DPS` from `1` Cryoblast**. Pre-place `Flamestrike` on Treant/add clumps before weaving `Rank 5 Blast Wave → Cone of Cold → Sapper/Cryoblast → AE`.
10. **Eliminate the `40.2%` Trash AFK Tax (`471.17s` Idle) & Mid-Pull Maintenance Casts (`+200 to +300 Trash DPS`):**
    - Stop losing `140.93s` to late openers (`F3 20.15s`, `F28 11.90s`, `F5 11.48s`, `F19 11.39s`, `F37 9.67s`) and stop missing pulls entirely (**F15, F29, F33, F35 = `0` damage**). Drink while walking/between packs and cancel drink on pull. Never cast `Conjure Mana Ruby` (`F17 @00:03.21`), `Wizard Oil` (`F19 @00:45.28`), `Cat Familiar` (`F22 @01:22.17`, `F38 @00:01.45`), or flasks/elixirs (`F28`, `F33`) during active pulls.
11. **Slash `55` Cancelled Boss Casts (`~80.8s`), Fix Post-Mechanic Re-Engagement & Claim Missing Raid Buffs + `Dragonbreath Chili [15851]` (`+25 to +45 Boss DPS`):**
    - Clean up movement stutter-cancels on **F24** (`10` cancels, `7.01s` opener delay), **F46** (`8` cancels + `4.38s` dead time after `02:14.75` Dreadful Screech fear ended), **F20** (`7` cancels + `6.53s` late Blink at `01:14.95`), and **F43** (never stop casting `4.33s` before death at `04:07.61`). Also stop Evocating `7.7s` before boss death (`F1 @01:48.82`). Finally, pop **`Dragonbreath Chili [15851]`** (stacks with `Well Fed`), and call out pre-pull whenever you're missing **`Moonkin/LotP`** (`0%` on 8 bosses!), **`Fort/Spirit`** (`0%` on F1–F30), or **`GotW`** (`0%` on F1–F24).