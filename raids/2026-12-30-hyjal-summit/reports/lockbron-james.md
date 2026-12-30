# Lockbron James — Affliction Warlock Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` (Classic+ Forever — Hyjal Summit, Zone 3002, 13/13 Cleared)  
**Spec & Gear:** Affliction `35/11/5` | `ilvl 62` | `0` Gear/Talent Swaps (`F1 → F24 → F46`) | `1` Unenchanted Slot (`Back: Arcanoweave Cloak`)  
**Overall Output:** **89.3 Avg Boss Parse** | **885.7 Boss DPS (#2 Raid Boss DPS; 7.41% of raid boss damage)** | **792.0 Trash DPS (#1 Raid Trash DPS; 928,544 dmg)** | **0 Deaths**

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

> **Critical Forensic Clarification on Dead Gaps:** The raw inter-cast gap pre-audit flags **`1,014.95s`** of `>2.5s` gaps across the 13 bosses (`1,643.55s` including trash). Millisecond decomposition of `casts_events` proves **`920.46s` (90.7%)** of that boss total was Lockbron **actively channeling `Wrack [1316697]` (6.0s channel) and `Hellfire [11684]` (15.0s channel)**. True non-channel dead-GCD gaps (`>2.5s`) across all 13 bosses totaled **`94.49s`** (20 gaps) — and `44.9s` of that came from boss mechanics/CC (`Dreadful Screech`, `Piercing Wail`, `Soul Rip`, `Freezing Trap`, wave spawn downtime).

| Fight | Encounter | Dur | DPS | Parse | Raid Dmg % (vs Mirror) | #1 Forever (Z3002) | WCL Active | True Busy % | Naive Gap (`>2.5s`) | **TRUE Dead Gap (`>2.5s`)** | Deaths | Fight-Specific Forensic Headline |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| **F1** | Bandalar, Summit Guardian | 116.50s | **1,353.3** | **99** | 8.27% (`+377.3`) | 1,471.6 (Gaudi Ftd) | 96.44% | 95.2% | 68.99s | **2.72s** (1) | 0 | Pre-summoned Infernal (`147.3 DPS`) + 99 parse; beat by #1 via 6 Hellfires (`561.7`) vs 2 (`286.3`), late Pot (`00:50.05`), 3/4 Nightfall expired |
| **F7** | Ancient of Decay | 73.74s | **981.6** | **97** | 7.04% (`+201.3`) | — | 95.87% | 95.1% | 47.29s | **0.00s** (0) | 0 | Zero true dead gaps & pre-cast SB (`00:01.73`); Pot delayed to `01:01.33` (17.6s wasted), 3 Wrack resists (`3.13 h/c`), AW clipped at `12.12s` |
| **F9** | Time-Lost Battalion | 149.28s | **687.4** | **86** | 6.43% (`+173.0`) | — | 94.60% | 95.9% | 56.74s | **2.76s** (1) | 0 | 2/2 Pots (`35.75%`), 100% Corr; worst Wrack avg (`2.78 h/c`, `00:14.62` clipped at `0.89s` by Demonic Rune), 2 Nightfalls expired, 8 Life Taps |
| **F14** | Sylvestris & Stormwraith | 148.34s | **956.9** | **99** | 7.17% (`+221.0`) | — | 96.63% | 96.6% | 74.76s | **0.00s** (0) | 0 | Elite 99 parse, 0.00s true gaps, 95%+ on all 3 DoTs, 2/2 Pots; **SB crit killed `Analyzing Weaknesses` at `1.53s/20.0s` (92.4% wasted!)** |
| **F20** | Priestess of the Eclipse | 95.70s | **769.8** | **88** | 6.36% (`+181.2`) | — | 94.84% | 91.5% | 59.79s | **10.35s** (3) | 0 | Three `3.37–3.58s` gaps dodging `Collapsing Star`/`Lunar Mark`; late post-pull hard-cast SB (`00:00.05–00:02.99`), 9/14 Wracks clipped |
| **F24** | The Restoration of Ala'ro | 224.05s | **575.3** | **69** | 6.80% (`+214.6`) | — | **82.79%** | **84.2%** | 96.84s | **36.96s** (8) | 0 | **`00:00–00:05.78` pull AFK**, held Pot/AW/Amp to `02:29` (missed opener Pot + Rune #2), **17 Life Taps**, SB killed AW at `6.97s`, 3 short Hellfires |
| **F27** | Tracker Stillwind | 130.87s | **812.9** | **91** | 6.59% (`+157.9`) | — | 97.49% | 93.8% | 75.66s | **3.93s** (1) | 0 | Clean pre-cast SB (`00:01.58`) & `3/3` Nightfall; `Freezing Trap` gap (`01:06.13`), SB killed AW at `6.91s`, `Siphon Life` clipped w/ `22.47s` left |
| **F30** | Old Gloomlurker | 123.24s | **1,002.4** | **99** | 7.24% (`+271.0`) | — | 95.25% | 94.7% | 69.03s | **2.83s** (1) | 0 | Third 99 parse, best Wrack efficiency (`3.93 h/c`), `4/4` Nightfall, `Bane of Doom` (`7.0k`); `2.83s` opener lag, `Amp Curse` on CD from `F29` reset |
| **F36** | Gharalis the Abyssal | 89.71s | **664.8** | **60** | 6.01% (`+92.1`) | — | 95.12% | **83.3%** | 53.24s | **10.23s** (1) | 0 | Worst parse: raid-wide `01:20.03` `Piercing Wail` (8s CC) ate held `00:57.30` Pot, `8.6%` Wrack crit, 3 resists, `SL` clipped (`22.7s` left), `Infallible Mind` died |
| **F41** | Kathris the Haunted | 133.81s | **772.8** | **90** | 7.18% (`+117.2`) | — | 96.83% | 90.1% | 83.26s | **10.83s** (2) | 0 | Both gaps (`5.19s`, `5.64s`) are `Soul Tether`/`Soul Rip` (5.0s CC x2); `0% Infallible Mind`, 2/7 Nightfalls expired, 1/2 Pots |
| **F43** | Council of Thorns | 251.94s | **1,138.9** | **93** | **9.50%** (`+895.6*`) | 1,814.0 (Pao Omega) | **99.03%** | 95.8% | 111.56s | **2.60s** (1) | 0 | Monster 286.9k dmg (`584.1 DPS` Hellfire, 3 `BoD` = `21.6k`); **0 `Amplify Curse`**, Pot #1 delayed to `01:00.12` (2/3), 1 Rune (`03:56.86`) → **23 Life Taps** |
| **F44** | Nythus the Dreambound | 222.24s | **983.4** | **98** | 8.29% (`+236.3`) | — | 98.19% | **97.5%** | 139.45s | **0.00s** (0) | 0 | Peak mechanical execution (`97.5%` busy, 0 true gaps, 2/2 Pots, 2/2 Runes, 4 Hellfires); SB killed AW at `7.25s`, 3 Wrack resists, `0% Infallible Mind` |
| **F46** | The Wild King | 220.13s | **807.0** | **92** | 6.62% (`+70.3`) | 1,085.6 (Toxicfluid) | **99.03%** | 92.3% | 78.34s | **11.29s** (1) | 0 | `11.29s` gap = `10.0s` `Dreadful Screech` Fear (`0.07s` recovery!); **-175 DPS on Wrack vs #1** from wasting 38 GCDs on Wild Spirits, hard-cast Inferno, 1/2 Pots, **16 Life Taps** |
| **ALL** | **13 Bosses Combined** | **1,979.54s** | **885.7** | **89.3** | **7.41%** (`+280.1`) | — | **95.5%** | **93.2%** | **1,014.95s** | **94.49s** (20) | **0** | **#2 Raid Boss DPS**; `214c/702h` Wrack (`3.28 h/c`), `58/71` Nightfall (`81.7%`), `97` Boss Life Taps (`12.0%` of on-GCD casts), **0 Raid CoR** |
| **TRASH** | **ALL_TRASH_COMBINED (25 pulls)** | **1,172.42s** | **792.0** | **#1 Raid** | **#1 Trash DPS** | — | **84.4%** | **90.1%** | **628.60s** | **85.36s** (16) | **0** | **#1 Raid Trash DPS (928,544 dmg)**: `31` Hellfires (`320.3k`), `158` Corruptions (`308.8k`), `26` Oils (`15.6k`); 0 true gaps on 14/25 pulls |

*\*On `F43 Council of Thorns`, Dis Enchanting was assigned Caster-Tank duty (`56` Searing Pain + Felhunter `Zhaadrom` = `243.3 DPS`), which explains the `+895.6 DPS` gap.*

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2.1 Boss-by-Boss GCD Cadence, Opener, Wrack, Nightfall & Cooldown Matrix (All 13 Bosses)

*Theoretical GCD-equivalents = `floor(Duration / 1.50s)`. Actual Busy Time sums exact channel durations (capped at `6.0s` Wrack / `15.0s` Hellfire), exact hard-cast durations (`2.94s` Shadow Bolt / `1.97s` Inferno), and `1.50s` per instant GCD cast (excluding `8` boss-mechanic self-triggers: `7` `Emerald Weakness [1289126]` + `1` `Unstable Dream [1270810]`).*

| Fight | Dur | Theor GCD-eq | Actual Casts (`GCD+Off`) | True Busy (`%`) | Opener (First Action & `0–8s` Pattern) | TRUE Dead Gaps (`>2.5s`) w/ Verified Cause | Wrack (`C/H`, `h/c`, `<5.5s`) | Nightfall (`NF/ST`, Exp) | Pot (`2m`) / Rune (`2m`) / AW (`20s` Act) / Amp (`3m`) / LT |
|---|---:|---:|---:|---:|---|---|---|---|---|
| **F1** | 116.5s | 77 | `44+7` | 110.9s (95.2%) | `00:00.18` **Late Hard-SB** → `03.12` Corr → `04.33` Amp+BoA → `06.51` SL → `07.82` AW → `08.09` Wrack | `00:25.15–00:27.86` (**2.72s**, Treant multi-DoT target switch) | `11/41` (**3.73**, `7` clips) | `1/4` (**3 exp**) | Pot `1/1` (`00:50.05` late) · Rune `1` (`01:00.30`) · AW **`20.00s`** · Amp `1` · LT `3` |
| **F7** | 73.7s | 49 | `27+4` | 70.1s (95.1%) | `00:01.73` **Pre-SB** → `02.07` Corr → `03.22` Amp+BoA → `05.00` SL → `05.39` AW → `06.47` Wrack | **None (0.00s)** | `15/47` (**3.13**, `11` `<5.5s`, `3` res) | `1/1` (`0` exp) | Pot `1/1` (`01:01.33` wasted 17.6s!) · Rune `1` (`00:17.48`) · AW **`12.12s`** · Amp `1` · LT `0` |
| **F9** | 149.3s | 99 | `74+5` | 143.2s (95.9%) | `00:01.24` **Pre-SB** → `01.39` Corr → `02.59` Amp+BoA → `04.34` SL → `05.13` AW+Pot → `05.81` Wrack | `02:14.73–02:17.49` (**2.76s**, LT → Corr target swap/move) | `18/50` (**2.78**, `13` `<5.5s`, `2` res) | `6/8` (**2 exp**) | Pot `2/2` (`00:05.13`, `02:05.90`) · Rune `1` (`00:15.51`) · AW **`20.00s`** · Amp `1` · LT `8` |
| **F14** | 148.3s | 98 | `62+5` | 143.2s (96.6%) | `00:02.21` **Pre-SB** → `02.35` Corr → `03.47` Amp+BoA → `05.28` SL → `05.94` AW+Pot → `06.75` **SB!** | **None (0.00s)** | `19/71` (**3.74**, `11` `<5.5s`, `2` res) | `6/7` (**1 exp**) | Pot `2/2` (`00:05.94`, `02:08.69`) · Rune `1` (`00:13.31`) · AW **`1.53s`!** · Amp `1` · LT `5` |
| **F20** | 95.7s | 63 | `36+4` | 87.6s (91.5%) | `00:00.05` **Late Hard-SB** → `03.07` Corr → `04.21` Amp+BoA → `06.01` SL → `07.02` AW+Pot → `07.47` Wrack | `00:19.64–23.22` (`3.58s`), `00:37.80–41.17` (`3.37s`), `01:13.72–17.12` (`3.40s`) — **Collapsing Star / Lunar Mark dodging** | `14/45` (**3.21**, `9` `<5.5s`) | `4/5` (**1 exp**) | Pot `1/1` (`00:07.02`) · Rune `1` (`00:13.29`) · AW **`20.01s`** · Amp `1` · LT `4` |
| **F24** | 224.1s | 149 | `99+5` | 188.7s (**84.2%**) | **`00:05.78` AFK PULL** → Corr → `07.25` BoA → `08.72` CoE → `11.08` BoD → `12.55` Corr | **8 gaps (36.96s):** `00:00–05.78` (**5.78s AFK**), `01:49.82–02:04.42` (**14.61s** wave transition), + six `2.52–3.29s` target/move gaps | `16/48` (**3.00**, `10` `<5.5s`) | `6/6` (`0` exp) | Pot **`1/2`** (`02:29.04` ONLY!) · Rune **`1/2`** (`00:21.37`) · AW **`6.97s`!** · Amp `1` (`02:24.65`) · **LT `17`** |
| **F27** | 130.9s | 87 | `50+4` | 122.8s (93.8%) | `00:01.58` **Pre-SB** → `02.00` Corr → `03.30` Amp+BoA → `04.94` SL → `05.94` AW+Pot → `06.40` Wrack | `01:04.95–01:08.89` (**3.93s**, hit by `Freezing Trap [1294444]` @ `01:06.13`) | `20/63` (**3.15**, `9` `<5.5s`, `2` res) | `3/3` (`0` exp) | Pot `1/2` (`00:05.95`, tight tail) · Rune `1` (`00:21.64`) · AW **`6.91s`!** · Amp `1` · LT `6` |
| **F30** | 123.2s | 82 | `49+4` | 116.7s (94.7%) | `00:02.83` Corr → `04.29` CoE → `05.76` BoA → `07.22` SL → `11.93` Wrack → `14.61` AW+Pot | `00:00.00–00:02.83` (**2.83s** opener delay; no pre-cast) | `15/59` (**3.93**, `10` `<5.5s`) | `4/4` (`0` exp) | Pot `1/1` (`00:14.61`) · Rune `1` (`00:29.24`) · AW **`20.00s`** · Amp `1` (`01:39.22`, CD from `F29`) · LT `2` |
| **F36** | 89.7s | 59 | `30+4` | 74.7s (**83.3%**) | `00:01.15` Corr → `02.39` Amp+BoA **(resisted!)** → `04.08` BoA → `05.56` SL → `07.52` Wrack | `01:19.48–01:29.71` (**10.23s**, raid-wide `Piercing Wail [1287735]` 8.01s CC @ `01:20.03`) | `12/35` (**2.92**, `7` `<5.5s`, `2` res) | `3/3` (`0` exp) | Pot `1/1` (`00:57.30` late → eaten by Wail!) · Rune **`0`** · AW **`20.00s`** (`00:57.30`) · Amp `1` (resisted!) · LT `0` |
| **F41** | 133.8s | 89 | `49+5` | 120.6s (90.1%) | `00:01.76` **Pre-SB** → `01.86` Corr → `03.19` Amp+BoA → `04.80` SL → `06.26` SB → `07.27` AW+Pot | `00:35.37–40.56` (**5.19s**) & `01:12.64–18.29` (**5.64s**) — **`Soul Tether`/`Soul Rip` (5.0s CC x2)** | `16/60` (**3.75**, `9` `<5.5s`, `1` res) | `5/7` (**2 exp**) | Pot `1/2` (`00:07.27`, 6.5s tail left) · Rune `1` (`00:24.97`) · AW **`20.00s`** · Amp `1` · LT `3` |
| **F43** | 251.9s | 167 | `103+8` | 241.5s (95.8%) | `00:01.00` **Pre-SB** → `01.53` BoA → `03.08` BoD → `04.54` Corr → multi-DoT → `11.29/12.77` CoE x2 | `00:12.77–00:15.36` (**2.60s**, CoE → Corr positioning) | `7/20` (**2.86**, `5` `<5.5s`) | `6/8` (**2 exp**) | Pot **`2/3`** (`01:00.12` late!, `03:22.60`) · Rune **`1/2`** (`03:56.86`!) · AW **`20.00s`** (`00:26.28`) · **Amp `0`!** · **LT `23`** |
| **F44** | 222.2s | 148 | `80+9` | 216.6s (**97.5%**) | `00:00.76` Corr → `02.02` Amp+BoA → `03.70` SL → `05.05` AW+Pot → `05.33` Wrack → `11.16` **SB!** | **None (0.00s)** | `30/103` (**3.43**, `17` `<5.5s`, `3` res) | `8/9` (**1 exp**) | Pot `2/2` (`00:05.05`, `02:34.37`) · Rune `2/2` (`00:28.71`, `02:56.05`) · AW **`7.25s`!** · Amp `1` · LT `10` |
| **F46** | 220.1s | 146 | `104+6` | 203.2s (92.3%) | `00:00.10` **Hard-Cast `Inferno` (1.97s + full mana!)** → `02.28` Corr → `03.66` Amp+BoA → `05.34` SL → `06.34` AW+Pot | `02:13.53–02:24.82` (**11.29s**, `Dreadful Screech [1269585]` **10.00s Fear** @ `02:14.75`; `0.07s` recovery!) | `21/60` (**2.86**, `12` `<5.5s`, `2` res) | `5/6` (**1 exp**) | Pot **`1/2`** (`00:06.34`, **93.8s left!**) · Rune **`1/2`** (`00:25.77`, 74.4s left) · AW **`20.01s`** · Amp `1` · **LT `16`** |
| **TOT** | **1,979.5s** | **1,313** | **807+70** | **1,845.8s (93.2%)** | **6/13 Pre-SB**, **2 Late Hard-SB**, **5 No Pre-Cast** | **20 true gaps = 94.49s** (`0` cancelled boss casts!) | **214/702 (`3.28 h/c`)** | **58/71 (`81.7%`, 13 exp)** | **17/22 Pots · 13 Runes · AW `194.8/260s` (`74.9%`) · 12 Amp · 97 Boss LT (`145.5s`)** |

---

### 2.2 Wrack Channel Clipping vs. Spell Resist Forensics (All 214 Boss Casts)

`Wrack [1316697]` is a 6.0-second channel ticking every `1.0s` (`~1.08s/tick` effective in WCL uptime) that simultaneously amplifies your active Shadow DoTs by `+10%`. Lockbron's boss `Wrack` averaged **`3.28 hits/cast`** (`702 hits / 214 casts`, `513.1` avg hit, `182.0 DPS`) — **nearly a full tick per cast below `#1` Forever benchmarks** (`Toxicfluid Forever`: **`4.21 hits/cast`** on Wild King; `Gaudi Ftd`: **`4.50 hits/cast`** on Bandalar).

Crucially, cross-referencing `casts_events` with WCL's per-boss `Miss %` column separates **two completely different root causes** behind those short channels:

1. **17 Likely Spell Resists (`7.9%` of boss Wracks):** Every single `1.45s–1.53s` same-target `Wrack → Wrack` re-cast (`17` total across `F7, F9, F14, F27, F36, F41, F44, F46`) occurred **exclusively on fights where WCL logged `Wrack` misses (`Miss % = 100.00%` indicator for periodic spells)**, with **zero** occurrences on zero-resist bosses (`F1, F24, F30, F43`). This confirms Lockbron is below the 16% Affliction boss spell hit cap (corroborated by his **`12.12%` boss `Shadow Bolt` miss rate** — `8/66` missed!).
2. **113 True Non-Resist Clips (`52.8%` of all boss Wracks!):**
   - **91 clipped by other GCD spells (`<5.5s`):** `Corruption` (`41`), `Bane of Agony` (`21`), `Life Tap` (`17`), `Shadow Bolt` (`6`), `Curse of the Elements` (`2`), `Death Coil` (`2`), `Hellfire` (`2`).
   - **14 broken mid-channel by OFF-GCD items/consumables/trinkets** — using an item/consumable cancels a channeled spell in Classic, immediately forcing a Wrack re-cast `0.2–0.9s` later:
     - `F9 00:14.62` clipped at **`0.89s`** by `Demonic Rune` (re-cast Wrack at `00:16.10`)
     - `F7 01:00.16` clipped at **`1.16s`** by `Major Spellblasting Potion`
     - `F14 02:07.21` clipped at **`1.48s`** by `Major Spellblasting Potion`
     - `F44 00:30.85` clipped at **`1.95s`** by `Fire Shield` (Oil of Immolation) & `02:09.22` clipped at **`4.40s`** by `Fire Shield`
     - `F30 00:11.93` clipped at **`2.68s`** by `Analyzing Weaknesses` & `00:24.38` clipped at **`4.85s`** by `Dark Rune`
     - `F46 02:50.00` clipped at **`3.05s`** by `Major Healthstone`; `F36 00:46.86` clipped at **`3.22s`** by `Major Healthstone`
     - `F1 00:13.81` clipped at **`3.25s`** by `Summon Mechanical Greench` (mid-trinket!) & `00:56.68` clipped at **`3.62s`** by `Demonic Rune`
     - `F41 00:21.44` clipped at **`3.53s`** by `Dark Rune`; `F7 00:12.41` & `F14 00:08.23` clipped at **`5.08s`** by `Demonic Rune`
   - **8 genuine `Wrack → Wrack` mid-channel self/swap clips (`2.11s–4.50s`):** `F46 01:12.60` (`2.11s`), `F27 00:30.85` (`3.03s`), `F24 02:36.72` (`3.28s`), `F46 03:33.95` (`4.12s` swap), `F30 01:09.15` (`4.38s`), `F7 00:30.33` (`4.49s`), `F30 00:14.87` (`4.50s`), `F36 00:20.06` (`4.50s`).
3. **Only 76 full channels (`>=5.5s`) + 8 fight-end channels (`39.3%` full completion rate).**

---

### 2.3 All 25 Hyjal Trash Pulls Forensic Audit (`F3–F40`)

Lockbron was **#1 Trash DPS in the entire raid (`792.0 DPS`, `928,544` damage over `1,172.42s`)**, driven by **`31` `Hellfire [11684]` channels (`320,327` dmg)**, **`158` `Corruption [11672]` multi-DoTs (`308,833` dmg)**, **`67` `Bane of Agony` (`142,568` dmg)**, **`52` `Wrack` (`73,342` dmg)**, **`35.8k` `Shadow Bolt`**, and **`26` `Oil of Immolation / Fire Shield [11350]` procs (`15,630` free off-GCD AoE dmg)**.

| Fight | Trash Pack | Dur | DPS | WCL Act | True Busy (`%`) | 1st Cast | Casts (`HF/Wr/LT/Oil`) | TRUE Dead Gap (`>2.5s`) | Forensic Notes |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| F3 | Steelbark Ancient | 54.41s | 586.0 | 93.38% | 53.6s (98.5%) | 0.50s | 22 (`2/2/1/0`) | **0.00s** | Clean 98.5% busy |
| F4 | Druid of the Claw | 115.94s | 790.8 | 87.24% | 108.9s (93.9%) | 0.24s | 43 (`4/5/8/4`) | 5.07s | 1 post-LT movement gap; 4x Oil+Hellfire |
| F5 | Druid of the Claw | 25.70s | **1,015.4** | 81.22% | 25.4s (98.6%) | 0.31s | 12 (`0/2/0/0`) | **0.00s** | 1k+ multi-DoT cleave |
| F6 | Druid of the Claw | 71.42s | 949.8 | 80.40% | 68.6s (96.0%) | 0.45s | 31 (`3/1/4/3`) | 3.38s | 3x Oil+Hellfire; 3.38s LT→LT move |
| F10 | Huntress | 3.21s | 100.0 | 0.00% | 2.3s (72.0%) | 0.90s | 1 (`0/1/0/0`) | **0.00s** | 3.2s stray mob; 1 Wrack @ `0.90s` |
| F11 | Blackthorne Sentinel | 39.37s | 950.3 | 80.48% | 38.2s (97.0%) | 0.65s | 14 (`2/1/1/1`) | **0.00s** | Flawless 2x Hellfire + Oil |
| F12 | Druid of the Claw | 38.93s | 907.6 | 92.17% | 36.4s (93.6%) | 1.41s | 14 (`1/2/1/1`) | **0.00s** | Clean |
| F13 | Druid of the Claw | 56.79s | 981.7 | 90.89% | 55.5s (97.7%) | 0.08s | 22 (`3/1/4/3`) | **0.00s** | Instant `0.08s` pull, 3x Oil+Hellfire |
| F15 | Lady Starsong / Council RP | 11.65s | **0.0** | 0% | 4.5s (38.3%) | 5.63s | 2 (`0/0/1/0`) | 5.63s | Brief transit aggro (`5.63s` LT → `7.33s` Dreadsteed) |
| F16 | Lady Starsong / Sendariel | 17.14s | 661.0 | 78.62% | 16.5s (96.2%) | 0.60s | 6 (`0/2/0/0`) | **0.00s** | Clean |
| F17 | Blackthorne Sentinel | 28.86s | **1,015.7** | 85.43% | 27.8s (96.2%) | 0.53s | 10 (`1/1/0/1`) | **0.00s** | 1k+ DPS, Oil+Hellfire |
| F18 | Ancient Protector | 30.36s | 936.1 | 84.11% | 29.0s (95.4%) | 0.70s | 13 (`0/3/0/0`) | **0.00s** | Clean |
| F19 | Elder Frostsaber | 83.84s | 904.5 | 72.30% | 71.3s (85.0%) | 1.78s | 31 (`3/1/4/3`) | 11.92s | `3.93s` LT→LT + `7.99s` tail idle after LT |
| F22 | Snow Giant | 159.36s | 684.8 | 71.54% | 142.5s (89.4%) | 2.65s | 65 (`3/10/12/3`) | 9.64s | Chain-pull transit: `Summon Dreadsteed` (`22.05s`) + 1 cancelled Dreadsteed (`59.19s`) |
| F23 | Stone Giant | 44.60s | 852.1 | 87.46% | 42.8s (96.0%) | 1.60s | 19 (`1/1/1/1`) | **0.00s** | Clean |
| F25 | Blackthorne Ranger | 34.54s | **1,019.5** | 86.72% | 33.6s (97.2%) | 0.90s | 10 (`2/0/0/1`) | **0.00s** | 1k+ DPS, 2x Hellfire + Oil |
| F26 | Snow Giant | 16.66s | 758.3 | 81.03% | 15.7s (94.4%) | 0.93s | 7 (`0/4/0/0`) | **0.00s** | Clean |
| F28 | Council Trash Pack | 111.89s | 691.1 | 73.49% | 88.8s (79.4%) | 4.59s | 48 (`0/7/6/0`) | **23.85s** | `4.59s` late start + `5.82s` (`11.94–17.76s`) + **`13.44s`** (`47.38–60.82s`) between sub-packs |
| F29 | Old Gloomlurker (Reset) | 8.72s | **0.0** | 0% | 4.4s (50.4%) | 1.90s | 4 (`0/0/0/0`) | 3.88s | **Boss reset pre-pull** (`3.32s` `Amplify Curse` put Amp on 3m CD for `F30`!) |
| F33 | Underdusk Frenzy | 5.43s | **0.0** | 0% | 0.0s (0.0%) | 5.43s | **0** | 5.43s | 5.4s micro-pack melted before cast |
| F35 | Underdusk Frenzy | 5.05s | **0.0** | 0% | 0.0s (0.0%) | 5.05s | **0** | 5.05s | 5.1s micro-pack melted before cast |
| F37 | Ancient Protector | 95.65s | 674.8 | 96.59% | 88.1s (92.1%) | 0.22s | 35 (`3/3/6/2`) | 7.98s | `4.50s` SB→BoA + `3.48s` LT→SB gaps |
| F38 | Stone Giant | 26.19s | 843.8 | 87.41% | 26.1s (99.6%) | 0.02s | 11 (`0/4/0/0`) | **0.00s** | Instant `0.02s` engagement, 99.6% busy |
| F39 | Druid of the Claw | 52.78s | 808.5 | 91.78% | 45.7s (86.7%) | 0.73s | 19 (`1/2/1/1`) | 3.53s | `3.53s` gap after Wrack |
| F40 | Druid of the Claw | 33.93s | **1,052.3** | 90.03% | 30.8s (90.9%) | 1.40s | 13 (`2/1/0/2`) | **0.00s** | Peak trash pull (`1,052.3 DPS`), 2x Oil+Hellfire |
| **SUM** | **25 Trash Pulls** | **1,172.42s** | **792.0** | **84.4%** | **1,056.3s (90.1%)** | — | **452 (`31/54/50/26`)** | **85.36s** | **Only 1 cancelled cast all raid (`F22 00:59.19` Dreadsteed); 14/25 pulls zero true gaps** |

---

## Section 3: Spec-Specific Deep Forensic Audits & Mirror / `#1` Forever Benchmark Diff

### 3.1 Talent Tree Comparison vs. `#1` Classic+ Forever Benchmarks

| Build Metric | Lockbron James | Dis Enchanting (Mirror) | #1 Bandalar (`Gaudi Ftd`) | #1 Wild King (`Toxicfluid Forever`) | #1 Council (`Pao Omega`) |
|---|---|---|---|---|---|
| **Split** | `35/11/5` | `35/11/5` | `35/11/5` | `35/11/5` | **`40/11/0`** |
| **Key Affliction** | Suppression 5/5, Imp Corr 5/5, Malevolence 5/5, Imp LT 2/2, Imp BoA 2/2, Amp Curse 1/1, Nightfall 2/2, Pandemic 3/3, Siphon Life 1/1, Soul Siphon 3/3, Shadow Mastery 5/5, Wrack 1/1 | Identical `35/11/5` | Identical `35/11/5` | Identical `35/11/5` | Drops `Imp Shadow Bolt 5/5` for **`Fel Concentration 3/3` + `Grim Reach 2/2`** |
| **Key Demo / Destro** | Demonic Embrace 5/5, Fel Vitality 3/3, Demonic Aegis 2/2, **Demonic Sacrifice 1/1** + **Imp Shadow Bolt 5/5** | Identical | Identical | Identical | Keeps `11` Demo (`Demonic Sacrifice`), `0` Destro |
| **Verdict** | **BiS Standard Raid Spec (`35/11/5`)** — exact match to #1 Bandalar & #1 Wild King! | Identical | `1,471.6 DPS` | `1,085.6 DPS` | `1,814.0 DPS` (`40/11/0` specifically prevents pushback on `17` Hellfires on Council!) |

- **Takeaway:** Lockbron's `35/11/5` spec is 100% optimal for Hyjal overall (identical export code `CkQAAAAAAAAAAAAAAAAAAAAAAAAgBAGzgxMzYmxYYmB` to `#1` Bandalar `Gaudi Ftd` and `#1` Wild King `Toxicfluid Forever`). Note that `Pao Omega`'s `40/11/0` Council respec (swapping `Imp Shadow Bolt 5/5` for `Fel Concentration 3/3` + `Grim Reach 2/2`) explains part of how he maintained `44.13%` Hellfire uptime (`1,516.7 DPS`) under Council AoE damage without pushback.

---

### 3.2 Gear, Enchants, Spell Hit & Exact-`sp=` Consumable Audit (`F1 → F24 → F46`)

- **Gear Swaps (`F1 → F24 → F46`):** **0 gear swaps** across the entire raid (`ilvl 62` static).
- **1 Unenchanted Slot:**
  - **`Back: Arcanoweave Cloak (ilvl 65)` — COMPLETELY UNENCHANTED (`enchantId: None`) on all 13 bosses.** Both `#1` Council (`Pao Omega`) and `#1` Wild King (`Toxicfluid Forever`) wear the exact same `Arcanoweave Cloak` enchanted with **`+5 All Resistances [id=1888]`** (or run `Enchant Cloak - Subtlety` for `-2%` threat on Hellfire/multi-DoT pulls).
- **Sub-Optimal Enchant Tiers vs. `#1` Benchmarks:**
  - **`Legs: Leggings of Torment` (`+5 SP / +32 Armor [8489]`):** `#1` Wild King & `#1` Council both use **`Healing and Spell Damage +8 [2544]`** (`+3 SP` upgrade); `#1` Bandalar uses `+6 SP / +40 Armor [8492]`.
  - **`Hands: Felcloth Gloves` (`+5 SP / +32 Armor [8489]`):** `#1` Bandalar & `#1` Wild King use **`+6 SP / +40 Armor [8492]`** (`+1 SP`).
  - **`Feet: Footpads of Final Judgment` (`Speed Increase [8737]`):** Great mobility choice (matches Pao Omega); `#1` Bandalar runs `+6 SP / +40 Armor [8492]`.
  - **`Weapon: Rod of the Ogre Magi` (`+65 Spell Power Wizard Oil [7662]`):** Correct Forever BiS caster weapon oil (matches all three `#1` parses).
- **Spell Hit Deficiency (`12.12%` Boss Shadow Bolt Miss Rate):**
  - Lockbron's gear includes `+1%` Spell Hit on `Spellweaver's Turban`, `+1%` on `Arcanoweave Cloak`, and `+1%` on `Channeler's Ring` (~3–4% gear hit total). That leaves `Shadow Bolt` (no `Suppression`) missing **`8/66` (`12.12%`)** on bosses — and even WITH `Suppression (5/5 = +10%)`, Affliction spells sit ~2–3% under the 16% boss cap, triggering **`17` likely `Wrack` resists across 10/13 bosses** and **`11` instant `1.47s` DoT re-casts** (including two `Amplify Curse`-buffed `Bane of Agony` resists on `F24 02:24.65` and `F36 00:02.62`). Compare `#1` Bandalar (`Gaudi Ftd`), who ran **Tier 1 Warlock 2P Hit Bonus (`sp=1300966`)** to eliminate Affliction resists.
- **Exact-`sp=` Consumable & Buff Audit (All 13 Bosses):**
  - **100% Elite Baseline (all 13 bosses):** `Supreme Power [17628]` (Flask of Supreme Power), `Well Fed [1249520]` (Stat Food), `Well Fed XP Boost [1243969]`, `Shadow Power [11474]`, `Greater Arcane Elixir [17539]`, `Fire Power [7844]` (huge boost to Hellfire + Oil of Immolation!), `Elixir of the Mongoose [17538]`, `Elixir of the Phalanx [1250920]`.
  - **Dropped Mid-Raid:** **`Infallible Mind [10692]`** (Cerebral Cortex Compound, `+25 Int` = `+28 Int` with Kings) was `100%` on `F1–F30`, **expired at `25.89%` (`00:23.22`) on `F36 Gharalis`**, and was **`0%` across `F41 Kathris`, `F43 Council`, `F44 Nythus`, and `F46 Wild King`** (verified by Lockbron's character sheet Intellect dropping from `364` on `F1/F24` to `336` on `F46`!).
  - **Off-GCD AoE Bonus:** **`37` `Oil of Immolation / Fire Shield [11350]`** uses (`26` trash, `11` boss) = `24,367` free Fire damage (`15,630` trash, `8,737` boss). `Dragonbreath Chili [15851]` was `0%` (unused by all three `#1` Warlocks as well, since Affliction doesn't melee).
  - **Party Crit Aura Tax (`Moonkin Aura [24907]` / `Leader of the Pack [24932]`):** In Classic+ Forever, both `Moonkin Aura` and `Leader of the Pack` grant `+3%` universal (spell + physical) crit and do not stack. Lockbron had **100% `+3%` crit aura coverage on ONLY 4 bosses** (`F24` 55.1%/44.9%, `F36` 1.7%/98.3%, `F44` 3.1%/96.9%, `F46` 0.7%/99.3%) and **0% crit aura coverage on 9 of 13 bosses (`F1, F7, F9, F14, F20, F27, F30, F41, F43`)** despite the raid fielding BOTH a Balance Druid (`Miz Xx`) and Feral Druid (`Archdruid Bam`)!

---

### 3.3 Deep Forensic Audits: Low Parses (`F36 Gharalis` & `F24 Ala'ro`) + `#1` Benchmark Diffs (`F1`, `F43`, `F46`)

#### A. Why `F36 Gharalis the Abyssal` Dropped to a `60` Parse (`664.8 DPS`, `89.71s`)
1. **Raid-Wide `Piercing Wail [1287735]` at `01:20.03` (`8.01s` CC hitting all 20 raiders):** Lockbron's final cast was `01:19.48` (`Bane of Agony`), leaving `10.23s` (11.4% of the fight) dead at the tail — hurting kill-time DPS for both Warlocks (`Dis Enchanting` also dropped to a `32` parse).
2. **Self-Inflicted Burst Timing Disaster:** Lockbron held BOTH `Major Spellblasting Potion [1251932]` and `Analyzing Weaknesses [1291101]` until **`00:57.30`**, meaning **a full third (`10.23s`) of his 30s potion was completely wasted inside `Piercing Wail`**! Popping at `00:05` would have given 100% clean uptime BEFORE `Infallible Mind` fell off at `00:23.22`.
3. **Triple-Resist & Execution Meltdown:** `00:02.62` `Amplify Curse` → `Bane of Agony` **resisted** (`00:04.08` re-cast); back-to-back **`Wrack` resists at `00:13.44` and `00:14.91`** followed by a `1.48s` clip into `Death Coil` (`00:17.92`); **`Major Healthstone` (`00:50.08`) broke Wrack at `3.22s`**; and on the Kathris phase (`00:52.27`), Lockbron **clipped `Siphon Life` at `01:03.99` just `7.33s` after applying it (`00:56.66`) — throwing away `22.67s` of Siphon Life mid-potion!** Add `8.6%` Wrack crit RNG (`3/35` ticks) and `1/3` Shadow Bolt misses, and a 90+ parse collapsed to `60`.

#### B. Why `F24 The Restoration of Ala'ro` Dropped to a `69` Parse (`575.3 DPS`, `224.05s`)
1. **`5.78s` Pull AFK (`00:00.00–00:05.78`):** Zero casts for nearly 6 full seconds while the raid opened on `Huntress Aelandra` and `Huntress Sylandris`.
2. **Held ALL Major CDs for `2m 29s` (`02:29.04`):** Waiting for `Elder Minderel` threw away an **entire free opener `Major Spellblasting Potion`** (`00:05` → off CD at `02:05`, 24 seconds *before* Minderel arrived!), a **2nd `Dark/Demonic Rune`** (`00:21.37` → off CD `02:21.37`), and an opener `Amplify Curse`. Then, once he finally popped `Analyzing Weaknesses` at `02:29.04`, he cast `Shadow Bolt` at `02:35.26` and **killed his own trinket at `6.97s / 20.0s`!**
3. **Mana Collapse (`17` Life Taps = `25.5s` of GCDs):** Including **4 consecutive Life Taps** (`01:29.40, 01:30.91, 01:32.40, 01:33.86`) and 2 more at `01:40.55–01:42.03` — plus 3 hyper-clipped `Hellfire` casts (`02:54.91` `4.94s`, `03:16.53` `3.16s`, `03:27.98` `2.21s` = only `23` hits / `26.1 DPS`), `24.50%` Wrack uptime (`3.00 h/c`), and `Siphon Life` clipped with `24.77s` left (`00:52.47 → 00:57.70`).

#### C. Head-to-Head vs. `#1` Classic+ Forever Benchmarks (`F1`, `F43`, `F46`)

| Boss | Lockbron vs. #1 Forever | Exact Spell-by-Spell DPS Gap (Verified Child-Row Deduplicated) | Root Cause of Gap |
|---|---|---|---|
| **F1 Bandalar** | `1,353.3` vs **`1,471.6`** (`Gaudi Ftd`, `35/11/5`, `-118.3 DPS`) | `Hellfire`: **-275.4** (`286.3` vs `561.7`); `Bane of Agony`: **-166.7** (`223.2` vs `389.9`); `Inferno Meteor [22699]`: **-64.7** (`0` vs `64.7`). Lockbron **BEAT** #1 on `Corruption` (**+224.1**), `Wrack` (**+83.2**), `Siphon Life` (**+19.2**), `Inferno Pet [1122]` (**+7.0**), `Greench` (**+21.9**), `Fire Shield` (**+21.0**). | Gaudi cast **`6` Hellfires (`35.28%` up, `269` hits)** vs Lockbron's **`2` (`15.78%` up, `135` hits)** and dropped `Inferno [22699]` meteor directly onto 8 Treants (`7,654` dmg). Lockbron also missed syncing his `00:50.05` Pot with either Hellfire (`00:35.44`, `01:39.18`) and let `3/4` Nightfalls expire. |
| **F43 Council** | `1,138.9` vs **`1,814.0`** (`Pao Omega`, `40/11/0`, `-675.1 DPS`) | `Hellfire`: **-932.6** (`584.1`, `661` hits vs `1,516.7`, `1,828` hits). Lockbron **BEAT** #1 on `Bane of Agony` (**+94.3**), `Corruption` (**+86.4**), `Bane of Doom` (**+47.1**), `Shadow Bolt` (**+24.4**), `Fire Shield` (**+13.2**). | Pure AoE Hellfire scaling & raid strat: Pao Omega ran `40/11/0` (`Fel Concentration 3/3` + `Grim Reach 2/2`) and stacked **17 Hellfires (`44.13%` up, `1,828` hits)** onto piled Treants/Council vs Lockbron's 7 Hellfires (`34.01%`, `661` hits). Lockbron also missed **`Amplify Curse` (0 casts)**, delayed Pot #1 to `01:00.12` (missing Pot #3), and delayed Rune #1 to `03:56.86` (23 Life Taps). |
| **F46 Wild King** | `807.0` vs **`1,085.6`** (`Toxicfluid Forever`, `35/11/5`, `-278.6 DPS`) | **`Wrack`: -175.0** (`130.3`, `21c/60h`, `30.45%` vs `305.3`, `24c/101h`, `58.02%`!!); `Corruption`: **-68.6** (`198.2` vs `266.8`); `Bane of Agony`: **-27.6**; `Shadow Bolt`: **-26.5**; `Siphon Life`: **-24.2**. Lockbron gained `+37.4` Hellfire and `+7.1` Inferno total (`125.6` vs `118.5`). | **Massive target-selection error:** Lockbron burned **`38` GCDs (`12` BoA, `6` SL, `2` CoE, `5` Wrack, `13` Corr)** on short-lived `Wild Spirit` adds (`8.09` BoA h/c vs #1's `13.17`; `6.58` SL h/c vs #1's `15.17`), gutting boss Wrack uptime (`30.45%` vs `58.02%`). Plus hard-cast `Inferno` (`00:00.10–02.07`), **1/2 Pots** (`93.8s` unused), **1/2 Runes** → **16 Life Taps vs #1's 6**, `10s` Dreadful Screech Fear, and `0% Infallible Mind`. |

---

### 3.4 Direct Same-Raid Mirror Diff: Lockbron James vs. Dis Enchanting (`35/11/5`)

| Metric | Lockbron James (`ilvl 62`) | Dis Enchanting (`ilvl 57`) | Delta / Forensic Verdict |
|---|---|---|---|
| **Overall Boss DPS (13 bosses)** | **885.7 DPS** (`89.3` avg parse) | `605.6 DPS` (`56.2` avg parse) | **Lockbron `+280.1 DPS` (`+33.1` avg parse)** — won 13/13 bosses (`+70.3` to `+895.6*`) |
| **Raid-Wide `Curse of the Elements [1311680]`** | `20` casts (`26.62%` up; 5 bosses overlapped) | **`168` casts (`85.99%` up; covered 8 bosses solo)** | Dis Enchanting carried trash/boss CoE duty — **yet BOTH Warlocks cast `0` `Curse of Recklessness [11717]` across all 13 bosses!** |
| **`Major Spellblasting Potion` / `Dark+Demo Rune`** | **`17` Pots / `13` Runes** (100% `Fire Power` + `Phalanx` + `37` Oils) | `7` Pots / `3` Runes (`0` Fire Power, `0` Oils, `0` Infallible Mind) | Lockbron vastly out-consumed his mirror |
| **Raid-Wide `Life Tap` Casts** | **`147` casts** (`97` boss, `50` trash) | `202` casts (`14.36%` of all casts) | Lockbron saved 55 Life Tap GCDs via runes, though still bloated on `F24/F43/F46` |
| **4 Things Dis Enchanting Did Cleaner on `F46 Wild King`:** | Hard-cast `Inferno` (`00:00.10`), `1` `Amp Curse`, `2.86` Wrack h/c (`21c/60h`), ate full `10s` `Dreadful Screech` Fear | **Pre-summoned `Inferno`** (`casts=-`), **`2` `Amp Curse`**, **`3.69` Wrack h/c (`16c/59h`, 0 resists!)**, broke Fear with **`Will to Survive [1259718]`** + `6` `Shadow Ward` | Dis closed the gap on Wild King to just `-70.3 DPS` despite `-5 ilvl` purely via cleaner single-target discipline, pre-summoned Infernal, and Fear break! |

---

### 3.5 Death Forensics

- **0 Deaths across all 13 bosses and all 25 trash pulls.** Lockbron kept himself alive cleanly with `3` `Major Healthstone [11732]` uses (`6,795` healing), `3` `Death Coil [17926]` uses (`2,277` healing), and `54,842` self-healing from `Siphon Life [18881]` (`0.1` boss DTPS logged outside periodic mechanics). Note only that `2` of his `3` Healthstones (`F36 00:50.08`, `F46 02:50.00`) and `2` of his `3` Death Coils (`F36 00:17.92`, `F43`) cut active `Wrack` channels early.

---

## Section 4: Legitimate Data-Backed Strengths

1. **#1 Raid Trash DPS (`792.0 DPS`, `928,544` damage) & #2 Raid Boss DPS (`885.7 DPS`, `7.41%` of raid boss damage):** Dominated every multi-target pull with `31` trash `Hellfire` channels (`320.3k` dmg), `158` `Corruption` casts (`308.8k`), and **`26` off-GCD `Oil of Immolation / Fire Shield [11350]` uses (`15.6k` free trash damage; `37` total / `24.4k` raid-wide)** — posting `0.00s` true dead gaps on 14/25 trash pulls and eclipsing `1,000+ DPS` on 4 separate trash packs (`F5, F17, F25, F40`).
2. **Three `99` Parses + `98` Nythus with Elite True Uptime (`93.2%` Boss True Busy, `0` Cancelled Boss Casts):** Once channeled spells (`Wrack` + `Hellfire`) are properly separated from naive gaps, Lockbron posted **`0.00s` true dead gaps (`>2.5s`)** on `F7 Ancient of Decay` (`97` parse), `F14 Sylvestris` (`99` parse, `96.6%` busy), and `F44 Nythus` (`98` parse, `97.5%` busy), and **`0.07s` instant reaction** coming out of the `10.00s` `Dreadful Screech` Fear on `F46 Wild King` (`02:24.75 → 02:24.82`).
3. **Top-Tier Pre-Raid/Raid Consumable Commitment (F1–F30) & Pre-Summoned Infernal Tech:** Maintained `100%` uptime on `Supreme Power [17628]`, `Shadow Power [11474]`, `Greater Arcane Elixir [17539]`, `Fire Power [7844]` (amplifying Hellfire & Fire Shield), `Elixir of the Mongoose [17538]`, `Elixir of the Phalanx [1250920]`, and `Well Fed [1249520]` on all 13 bosses — and executed a textbook pre-summoned `Inferno [1122]` (`147.3 DPS`, `17.2k` dmg, 0 in-combat cast time) on `F1 Bandalar` that actually outperformed `#1` Gaudi Ftd's Infernal pet DPS (`140.3`).
4. **High Core DoT Maintenance on Single/Dual-Target Bosses:** Averaged `93.5%–100%` `Corruption` uptime and `86%–96%` `Bane of Agony` uptime across 11/13 bosses (`95.9%` Corr / `96.1%` BoA / `95.0%` SL on `F14 Sylvestris`; `91.9%` Corr / `95.6%` BoA on `F44 Nythus`), plus strong `Bane of Doom [603]` usage on `F43 Council` (`3/3` hits = `21,604` dmg, `7.1k` avg hit) and `F14`/`F30` (`7.1k`/`7.0k`).
5. **Zero Deaths Across All 38 Fights:** Zero wipes/deaths across 13 bosses and 25 trash packs while channeling `49` self-damaging `Hellfire` casts.

---

## Section 5: Brutally Honest Priority Action Plan (11 Ultra-Specific, Timestamp-Backed Fixes)

1. **Eliminate Non-Resist `Wrack [1316697]` Clipping (`113` True Clips → `3.28 h/c` vs. `#1`'s `4.21–4.50 h/c` | Est. `+45 to +90 DPS`):**
   - **Evidence:** Only `76/206` (`36.9%`) non-fight-end boss `Wrack` channels reached `>=5.5s`. You clipped `91` Wracks with DoTs/Life Tap/SB, `8` with mid-channel Wrack re-casts (`2.11s–4.50s`), and **`14` by pressing off-GCD items mid-channel** (`F9 00:14.62` cut at `0.89s` by `Demonic Rune`; `F7 01:00.16` cut at `1.16s` by `Major Spellblasting Potion`; `F14 02:07.21` cut at `1.48s` by Potion; `F44 00:30.85` cut at `1.95s` by `Fire Shield`; `F1 00:13.81` cut at `3.25s` by `Mechanical Greench`).
   - **Fix:** Treat `Wrack` as a strict 6-tick commitment: refresh any DoT with `<4.5s` remaining *before* starting `Wrack`, never press off-GCD runes/potions/oils/trinkets/Greench during a channel (weave them immediately *after* the 6th tick or between instant DoTs), and wrap `Wrack` in a `[nochanneling:Wrack]` macro so button-mashing never restarts ticks 3–5.

2. **Stop Casting `Shadow Bolt [11661]` During `Analyzing Weaknesses [1291101]` (`65.21s` of `+5%` Crit Destroyed | Est. `+25 to +45 DPS`):**
   - **Evidence:** `Weakness Analyzer` grants `+5%` spell crit for `20.0s` to ALL periodic DoTs/Wrack *until your next non-periodic crit*. You cast Nightfall `Shadow Bolt` mid-buff and immediately deleted your own trinket on **4 bosses**: `F14 Sylvestris` (`00:05.94` → `SB @ 00:06.75` → dead at **`1.53s/20.0s`**, 92.4% wasted!), `F27 Stillwind` (`00:05.94` → `SB @ 00:12.29` → **`6.91s`**), `F24 Ala'ro` (`02:29.04` → `SB @ 02:35.26` → **`6.97s`**), and `F44 Nythus` (`00:05.05` → `SB @ 00:11.16` → **`7.25s`**) — plus `F7 Decay` ending at `12.12s` on your `00:17.48` Demonic Rune timestamp.
   - **Fix:** Hold `Shadow Trance` procs (10s buff) until the final 2–3 seconds of `Analyzing Weaknesses` — or let a single early proc expire rather than throwing away 13–18 seconds of `+5%` crit across `Corruption + BoA + Siphon Life + Wrack`.

3. **Fix `F46 The Wild King` Target Selection — Stop Burning `38` GCDs on `Wild Spirit` Adds (`-175.0 DPS` on Wrack Alone vs. `#1`):**
   - **Evidence:** You cast **`12` `Bane of Agony`, `6` `Siphon Life`, `2` `Curse of the Elements`, `5` `Wrack`, and `13` `Corruption`** on short-lived `Wild Spirits`, collapsing your `BoA` to `8.09 h/c` (vs `#1` Toxicfluid Forever's `13.17 h/c`), `Siphon Life` to `6.58 h/c` (vs `#1`'s `15.17 h/c`), and `Wrack` uptime to **`30.45%` (`130.3 DPS`)** vs `#1`'s **`58.02%` (`305.3 DPS`)**.
   - **Fix:** On `The Wild King`, only throw fast instant `Corruption` on `Wild Spirits` for Nightfall procs — never waste 24s back-loaded `Bane of Agony`, 30s `Siphon Life`, or `CoE` on dying adds. Keep all 3 DoTs + continuous 6-tick `Wrack` camped on `Valdrus Blackthorne`.

4. **Pre-Summon `Inferno [1122]` for Single-Target Bosses; Save In-Combat Meteor (`[22699]`) for AoE Waves (`+40 to +80 DPS` on F1/F46):**
   - **Evidence:** Your pre-summoned `Inferno` on `F1 Bandalar` dealt `147.3 DPS` for `0` in-combat GCDs. On `F46 Wild King`, you **hard-cast `Inferno` at `00:00.10–00:02.07`** (burning `2.0s` + 100% base mana for a `909` dmg single-target meteor, directly triggering **16 Life Taps** vs `#1`'s `6`). Meanwhile, on `F1 Bandalar`, `#1` `Gaudi Ftd` gained `+64.7 DPS` (`7,654` dmg across 8 targets) by dropping the `Inferno [22699]` meteor directly onto the Treant wave.
   - **Fix:** Pre-summon `Inferno` pre-pull on `The Wild King` (zero combat cast, full mana bar!); drop `Inferno` mid-combat *only* when the meteor impact hits 5+ stacked adds (like Bandalar Treants).

5. **Enforce Strict 2-Minute `Major Spellblasting Potion [1251932]` & `Dark/Demonic Rune [27869]/[16666]` Cadence (`5` Missed Pots, `3+` Missed Runes, `97` Boss Life Taps | Est. `+35 to +60 DPS` on Long Bosses):**
   - **Evidence:** You left massive 2-minute CD uses unused on every 2.5–4m boss and delayed opener pots on short bosses:
     - `F46 Wild King` (`220.1s`): `1/2` Pots (`00:06.34`, **`93.8s` unused!**), `1/2` Runes (`00:25.77`) → **`16` Life Taps (`24.0s`)**.
     - `F24 Ala'ro` (`224.1s`): `1/2` Pots (held to `02:29.04`, **0 opener pot!**), `1/2` Runes (`00:21.37`) → **`17` Life Taps (`25.5s`)**, including 4 straight at `01:29.40–01:33.86`.
     - `F43 Council` (`251.9s`): `2/3` Pots (pot #1 delayed to **`01:00.12`**), `1/2` Runes (delayed to **`03:56.86`**!) → **`23` Life Taps (`34.5s`)**, PLUS **0 `Amplify Curse` casts** across 4m12s!
     - `F7 Decay` (`73.7s`): Pot delayed to **`01:01.33`** (`17.6s` wasted). `F36 Gharalis` (`89.7s`): Pot delayed to **`00:57.30`** (`10.2s` eaten by `Piercing Wail`). `F1 Bandalar`: Pot delayed to **`00:50.05`** (missed both `00:35.44` and `01:39.18` Hellfires!).
   - **Fix:** Drink Pot #1 at `00:05` (or sync with first Hellfire wave on Bandalar/Council) and Pot #2 immediately on CD at `02:05` (`04:05` on Council). Pop `Dark/Demonic Rune` at `~00:20–00:30` and again at `~02:25` to cut boss `Life Taps` in half (`~6–8` instead of `16–23`). Never skip `Amplify Curse` on Council (`F43`).

6. **Coordinate `Curse of Recklessness [11717]` with Dis Enchanting (`0/13` Bosses Had CoR | Massive Raid DPS Gain):**
   - **Evidence:** Dis Enchanting cast `Curse of the Elements [1311680]` `168` times (`85.99%` uptime) and Lockbron overlapped it `20` times (`F9, F24, F30, F43, F46`), while **NEITHER Warlock cast `Curse of Recklessness [11717]` (`-505` armor) on a single boss**. Our raid has **8 physical DPS + 2 tanks** (`Syntak Arrow`, `Claude Pal`, `Shakin Bacøn`, `Pikz Xo`, `Mega Pìnt`, `Mass Totems`, `Archdruid Bam`, `Gondor Gondor`, `Dingyy Il`, `Eg Bert`). `#1` Bandalar (`Gaudi Ftd`) maintained `97.11%` CoR uptime.
   - **Fix:** Assign **Dis Enchanting = `Curse of the Elements` (`[1311680]`)** and **Lockbron James = `Curse of Recklessness` (`[11717]`)** on every single boss pull (1 instant GCD every 2 minutes; Banes remain completely separate!).

7. **Close the Spell Hit Cap Gap (`12.12%` Boss Shadow Bolt Miss Rate & `28` Likely Affliction Resists | Est. `+25 to +40 DPS`):**
   - **Evidence:** `Shadow Bolt` missed `8/66` (`12.12%`) on bosses, and `Wrack`/`Bane of Agony`/`Corruption`/`Siphon Life` suffered `~28` likely resists across the 13 bosses — including **`Amplify Curse`-buffed `Bane of Agony` resists on `F24 02:24.65` and `F36 00:02.62`** and consecutive `Wrack` resists on `F36 00:13.44/00:14.91`.
   - **Fix:** Gear up from `~3–4%` to **`6%` gear Spell Hit** (e.g., Warlock **Tier 1 2P Bonus — Hit `[1300966]`** used by `#1` `Gaudi Ftd`) so `Suppression (5/5 = +10%)` hits the exact `16%` Affliction boss cap and cuts Shadow Bolt misses in half.

8. **Eliminate the `F24 Ala'ro` (`69` Parse) Opener AFK & `F20`/`F24`/`F36` Sloppy DoT Clips (`+80 to +140 DPS` on F24/F36):**
   - **Evidence:** `00:00.00–00:05.78` dead opener on `F24 Ala'ro`; `3` micro-Hellfires (`4.94s`, `3.16s`, `2.21s` = `23` hits total) on `F24`; `3` avoidable `3.37–3.58s` zero-cast dodge gaps on `F20 Priestess` (`00:19.64`, `00:37.80`, `01:13.72`) where instant DoTs/Life Tap could be pressed while moving; and **5 severe DoT clips** (`F24 00:52.47→00:57.70` Siphon Life clipped w/ `24.77s` left; `F36 00:56.66→01:03.99` Siphon Life clipped w/ `22.67s` left during burst; `F27 00:40.84→00:48.38` Siphon Life clipped w/ `22.47s` left; `F46 01:18.86→01:28.57` Corruption clipped w/ `8.29s` left).
   - **Fix:** Be in range and pre-casting on `Ala'ro` pull; always press instant DoTs / `Life Tap` while sidestepping `Collapsing Star` on `F20`; never commit a `Hellfire` on Ala'ro adds unless mobs will live `>=8s`; and track `Siphon Life` (30s) cleanly so you never overwrite `22–25s` remaining.

9. **Convert `Shadow Trance [17941]` Procs (`13/71` Boss Procs Expired = `18.3%`) & Pre-Cast `Shadow Bolt` on Every Pull (`+15 to +30 DPS`):**
   - **Evidence:** Expired Nightfalls: `F1 Bandalar` (`3/4` expired, `5.98s` avg hold!), `F9` (`2/8`), `F41` (`2/7`), `F43` (`2/8`, `5.42s` avg hold), `F14/F20/F44/F46` (`1` each). Pre-casting: Lockbron cleanly pre-cast `Shadow Bolt` on `6` bosses (`F7, F9, F14, F27, F41, F43`), started late post-pull hard-casts on `F1 (00:00.18)` and `F20 (00:00.05)`, and skipped pre-casting entirely on `F24, F30 (2.83s delay), F36, F44, F46`.
   - **Fix:** Start your `3.0s` `Shadow Bolt` pre-cast at `-2.5s` on every pull timer (only stop casting if `Analyzing Weaknesses` is active — otherwise dump Nightfall procs right after the current Wrack tick finishes!).

10. **Commit Full `Hellfire [11684]` Cycles on Bandalar (`F1`) & Council (`F43`) (`+100 to +300 DPS` on AoE Bosses):**
    - **Evidence:** On `F1 Bandalar`, `#1` `Gaudi Ftd` channeled `6` Hellfires (`35.28%` up = `561.7 DPS`) vs Lockbron's `2` (`15.78%` up = `286.3 DPS`), syncing with `Major Spellblasting Potion`. On `F43 Council`, Lockbron's `7` Hellfires (`34.01%`, `584.1 DPS`) beat `#1` on every DoT (`+228 DPS` combined on BoA/Corr/BoD!) but trailed `#1` `Pao Omega`'s `17` Hellfires (`44.13%`, `1,516.7 DPS`).
    - **Fix:** On `F1 Bandalar`, stay in melee for every Treant spawn wave and chain `Oil of Immolation` + `Major Spellblasting Potion` + `Hellfire` (and `Inferno` meteor!). On `F43 Council`, pop `Pot #1` on the very first Treant/Council stack (`~00:26`) with `Analyzing Weaknesses` + `Oil` + `Hellfire`, and if chasing `#1` parses, consider the `40/11/0` (`Fel Concentration 3/3` + `Grim Reach 2/2`) Council build.

11. **Refresh `Infallible Mind [10692]`, Enchant `Arcanoweave Cloak`, and Request a `+3%` Crit Aura Group (`+30 to +50 Passive DPS`):**
    - **Evidence:** `Infallible Mind [10692]` (`+28 Int` with Kings) expired at `00:23.22` on `F36 Gharalis` and stayed **`0%`** across the final 4 bosses (`F41, F43, F44, F46`). `Back: Arcanoweave Cloak (ilvl 65)` had **no enchant** all night (upgrade to `Subtlety` or `+5 All Resistances [1888]`, plus upgrade Legs/Hands `+5 SP [8489]` → `+8 SP [2544]` / `+6 SP [8492]`). And you received **0% `+3%` crit aura (`Moonkin Aura [24907]` or `Leader of the Pack [24932]`) on 9 of 13 bosses** (`F1, F7, F9, F14, F20, F27, F30, F41, F43`).
    - **Fix:** Re-pop `Infallible Mind` on the 60-minute mark before `F36 Gharalis`, enchant your cloak before next lockout, and ask Raid Lead to keep Lockbron permanently in `Miz Xx`'s (Moonkin) or `Archdruid Bam`'s (Feral) group for `100%` `+3%` universal crit aura across all 13 bosses.
