# Pikz Xo — Subtlety Rogue Full Hyjal Summit GCD-by-GCD Forensic Review

**Report Scope:** Full 13/13 Hyjal Summit Bosses (`32:59.55` total boss combat, `1,249` casts) + All 25 Hyjal Trash Pulls (`19:32.42` total trash combat, `564` casts) — `1,813` completed combat casts (`1,822` total cast/begincast events).
**Build & Gear:** Subtlety Rogue `12/8/31` (ilvl `62` F1 → `61` F24/F46 after swapping `Heart of Wyrmthalak` to `Cleansed Vilebranch Medallion`), Gnome (`Eureka! [sp=1259812]`).
**Headline Verdict:** Pikz Xo finished **#1 overall Boss DPS in the raid (`950.2 DPS`, `1,880,869` boss dmg, `85.5` avg parse, seven `90–96` parses, `0` deaths)** and decisively out-played same-raid mirror Mega Pìnt on 11 of 13 bosses (`+188.4 Boss DPS`). **However**, forensic log analysis exposes a glaring split personality: he was literally the **only player in the 20-man raid without a flask on all 13/13 bosses (`19/20` teammates flasked)**, ran flat `+8` weapon stones instead of `#1`-standard dual `Critical +2%`, sat glued to `Barkskin`-shielded targets on Council of Thorns (`45` parse) while logging **`0` Tranquility kicks**, whiffed **all `8/8` `Kick` casts (`0` interrupts)** including breaking his own `Preparation → Vanish` on Bandalar, and **completely coasted on trash (`412.5 DPS`, `#15` in raid — `-72.1 DPS` behind Mega Pìnt)** with 4 zero-cast pulls, a 15-second mid-combat poison/stone reapplication (`F11`), a **10-second mid-combat Savory Deviate Delight break (`F28`)**, and **zero** Dynamites, Sappers, Sprints, or `Eureka!` casts across `19:32` of trash.

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

> **Rogue Cadence Context:** Subtlety Rogue operates on a `1.0s` GCD gated by `20 Energy / 2.0s` passive regen (`10 Energy/s`) plus `Shank [sp=1329549]` refunds and `Boot Knife [sp=1329285]` (`-10 Energy` on finishers). Sustainable boss output is ~`38–42 CPM` (`~34–37` on-GCD casts/min). In the table below, `>2.5s` gaps are reported verbatim alongside **`≥4.0s` gaps** (separating normal `2.5–3.9s` Energy regen ticks from intentional `5.5–6.5s` Death Mark pooling, forced boss mechanics, and true downtime).

| Fight | Encounter | Dur | Pikz DPS | WCL Parse | Raid Dmg % | `#1` Zone 3002 Sub DPS (Dur) | Active % | Casts (CPM / GCDs) | Gaps `>2.5s` (`≥4.0s`) | Deaths | Fight-Specific Forensic Headline |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar, Summit Guardian | `1:56.5` | **1,164.3** | **96** | `7.1%` | `1,419.3` (`1:51`) | `97.06%` | `80` (`41.2` / `71`) | `27.4s` (`12.2s`) | `0` | Matched `#1` cast-for-cast (`11` DM, `35` Hemo), yet broke Prep-Vanish w/ whiffed `Kick` (`00:56.91`); `0%` BS/LotP & no Flask/Crit stones (`-255 DPS` vs `#1`). |
| **F7** | Ancient of Decay | `1:13.7` | **1,053.6** | **94** | `7.6%` | `1,404.8` (`0:55`) | `96.22%` | `51` (`41.5` / `46`) | `23.4s` (`6.0s`) | `0` | Crisp `41.5 CPM`, `93.3%` Garrote; missed 7th DM (`tail=12.83s`), dodged Rupture recast cleanly (`00:08.29→00:09.30`); `16.7%` Hemo crit & `-18.8` behind Mega Pìnt. |
| **F9** | Time-Lost Battalion | `2:29.3` | **764.1** | **84** | `7.1%` | `1,022.6` (`2:26`) | `98.32%` | `97` (`39.0` / `88`) | `61.1s` (`19.8s`) | `0` | **3 major leaks:** Prep `0.13s` *before* Vanish (`00:33.34`), `Major Frenzy` held to `01:13.36` (`1/2`), unexploded `Death Mark` on dying Basaltus (`02:08.83`); `27.7%` Melee / `9.1%` Hemo miss. |
| **F14** | Sylvestris & Stormwraith | `2:28.3` | **1,012.2** | **94** | `7.6%` | `1,282.5` (`1:51`) | `98.89%` | `96` (`38.8` / `88`) | `50.6s` (`5.9s`) | `0` | Elite `98.9%` Active, `97.1%` Hemo, `94.1%` Garrote, `2/2` Eureka & Frenzy aligned (`00:02` & `02:03`), `11.3` WF/min (`90.6 DPS`); `17.48s` mid-fight DM gap (`01:20→01:37`). |
| **F20** | Priestess of the Eclipse | `1:35.7` | **1,050.0** | **94** | `8.7%` | `1,416.2` (`1:04`) | `98.28%` | `66` (`41.4` / `59`) | `32.4s` (`15.0s`) | `0` | `98.6%` Garrote, `41.4 CPM`; popped `Preparation` (`01:03.20`) with **`0` Vanishes all fight**; `10.34%` Hemo miss (3/29) suggests frontal clips. |
| **F24** | Restoration of Ala'ro | `3:44.1` | **641.7** | **66** | `7.6%` | `1,094.1` (`2:33`) | `82.70%` | `118` (`31.6` / `110`) | `116.0s` (`69.4s`) | `0` | **Held `Eureka!` (`02:27.04`) & `Major Frenzy` (`02:25.03`) for 2m25s** — threw away a full opener cycle! Blank `Kick` opener (`00:07.23`), `104.0s` DM drought (`00:40→02:24`) across waves. |
| **F27** | Tracker Stillwind | `2:10.9` | **1,062.3** | **95** | `8.6%` | `1,293.6` (`1:56`) | `97.44%` | `89` (`40.8` / `79`) | `43.7s` (`10.2s`) | `0` | Strongest single-target efficiency (`12/13` DM, `316.0` DM DPS, `97.1%` Garrote, `2` Vanishes + Prep); missed 2nd `Eureka!` (`1/2` in `2:11`) & popped 2nd Pot with `5.75s` left (`02:05.12`). |
| **F30** | Old Gloomlurker | `2:03.2` | **1,029.8** | **94** | `7.4%` | `1,332.6` (`1:45`) | `97.70%` | `78` (`38.0` / `73`) | `44.1s` (`23.4s`) | `0` | Crushed Mega Pìnt by `+322.4 DPS`; `96.8%` Garrote, `11/12` DM; `6.85s` gap (`00:17.21→00:24.06`) right after Shank energy refund & `22.05%` Melee miss. |
| **F36** | Gharalis the Abyssal | `1:29.7` | **827.7** | **82** | `7.5%` | `1,159.6` (`1:21`) | `97.05%` | `59` (`39.5` / `50`) | `28.7s` (`16.6s`) | `0` | **Only `6` Death Marks (`211.1 DPS`)**, Pot held to `00:58.79`, **`12.0%` Hemo & `50%` GS miss** (forced Vanish at `00:26.03`), WF collapsed to `5` hits (`22.7 DPS`); `11.61s` tail = `Piercing Wail` fear (`01:20.03`). |
| **F41** | Kathris the Haunted | `2:13.8` | **959.7** | **95** | `8.9%` | `1,339.6` (`1:41`) | `99.22%` | `78` (`35.0` / `73`) | `61.3s` (`32.4s`) | `0` | `99.3%` Garrote, `92.6%` Rupture (`+313.5` vs Mega Pìnt); missed 2nd `Eureka!` & `Major Frenzy` (`1/2` in `2:14`), `0` Shriek Kicks, WF collapsed to `5` hits (`15.4 DPS`), `6.07s` stall after Soul Tether (`02:06→02:12`). |
| **F43** | Council of Thorns | `4:11.9` | **772.5** | **45** | `6.4%` | `1,267.0` (`3:19`) | `98.89%` | `163` (`38.8` / `149`) | `80.9s` (`28.4s`) | `0` | **Worst parse of raid (`45`).** Glued to `Mave Whisperwind` (`180s`) & `Elder Sendariel` (`65s`) straight into 12 `Barkskin`s (75% DR, `95.7%` up) — Hemo avg halved (`358`), DM collapsed to `2.3k`! **`0` Tranquility kicks** (Mega Pìnt landed 4), Pot held `44s` (`00:43.95`, `03:10.70`). |
| **F44** | Nythus the Dreambound | `3:42.2` | **1,156.6** | **83** | `9.7%` | `1,458.6` (`2:37`) | `99.35%` | `136` (`36.7` / `127`) | `94.4s` (`30.9s`) | `0` | Highest raid share (`9.7%`, `257,041` dmg), `99.35%` Active, `98.2%` Hemo, `2/2` Eureka & Pot; `19/22` DM (`tail=18.18s`), `0` Dynamites, `0%` LotP. |
| **F46** | The Wild King | `3:40.1` | **1,084.8** | **90** | `8.9%` | `1,362.9` (`2:56`) | `99.07%` | `138` (`37.6` / `125`) | `92.6s` (`26.4s`) | `0` | Clean `3` Premeds + Prep + `2` Vanishes + `2/2` Eureka/Pot + `92.8%` Rup / `93.1%` Gar; `20.0%` Hemo crit vs `#1` Noddle Xd's `38.8%` (no Flask, no Crit stones, `Lethality 1/2`, no Battle Chicken/Sapper). |
| **BOSS** | **ALL 13 BOSSES** | **`32:59.6`** | **950.2** | **85.5 avg** | **#1 Raid** | — | **`96.62%`** | **`1,249` (`37.9` / `1,144`)** | **`756.5s` (`296.5s`)** | **`0`** | **`1,880,869` Boss Dmg (#1 in raid), `0` deaths, `13/13` Thistle Tea, `0/13` Flasks, `0` Interrupts, `5` Dynamites.** |
| **TRASH** | **ALL 25 TRASH PULLS** | **`19:32.4`** | **412.5** | **#15 DPS** | **Collapsed** | Mega Pìnt: `484.6` | **`~70%`** | **`564` (`28.9` CPM)** | **`605.0s` (`329.7s ≥5s`)** | **`0`** | **`483,631` Trash Dmg (`-84.6k` behind Mega Pìnt!). 4 zero-cast pulls, 5 late openers (`9.4–15.7s`), `15s` mid-pull poison recast (`F11`), `10s` Savory Deviate break (`F28`), `20.8s` AFK (`F39`), `0` Dynamite/Eureka/Sprint.** |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit

### 2A. Boss-by-Boss Millisecond Cadence, Core CD Drift & Major CD Alignment (All 13 Bosses)

| Fight | Dur | CPM (GCD/m) | 1st Cast (`PULL→1st`) | Opener `DM` vs `Rupture` Lag | `Death Mark` Casts/Theo (`Avg Δ`) | `Shank` (`Avg Δ`) | `Rupture` % / `Garrote` % / `Hemo` % | `Eureka!` / `Frenzy Pot` / `Tea` | `Vanish` / `Prep` / `Premed` (+Pre) | `>2.5s` (`≥4.0s`) Gaps & Exact Forensics |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** Bandalar | `116.5s` | `41.2` (`36.6`) | `00:00.29` (`Sprint`) | `+4.99s` (`2.32` vs `7.30`) | `11/11` (`10.74s`) | `11` (`10.44s`) | `91.8%` / `91.9%` / `97.2%` | `1/1` / `1/1` / `1` | `2` / `1` / `1` (`+1`) | `27.4s` (`12.2s`): `00:16.31→00:22.80` (`6.49s` DM pool), `01:42.94→01:48.68` (`5.74s` Shank pool). Broke 2nd Vanish w/ Kick (`00:56.91`). |
| **F7** Ancient of Decay | `73.7s` | `41.5` (`37.4`) | `00:00.49` (`Sprint`) | `+5.01s` (`3.29` vs `8.29`) | `6/7` (`11.52s`) | `6` (`11.12s`) | `86.2%` / `93.3%` / `92.8%` | `1/1` / `1/1` / `1` | `1` / `0*` / `0` (`+1`) | `23.4s` (`6.0s`): `00:19.33→00:25.30` (`5.97s` DM pool). Dodged Rupture recast cleanly (`00:08.29→00:09.30`). `tail=12.83s` missed 7th DM. |
| **F9** Time-Lost | `149.3s` | `39.0` (`35.4`) | `00:01.90` (`Garrote`) | `+4.00s` (`2.90` vs `6.90`) | `10/15` (`13.99s`, **`9` hits**) | `14` (`10.59s`) | `82.8%` / `88.5%` / `91.3%` | `2/2` / `1/2` / `1` | `1` / `1` / `1` (`+1`) | `61.1s` (`19.8s`): `00:18.31→00:24.18` (`5.88s` DM pool), `02:12.61→02:17.67` (`5.06s` Basaltus→Astraea), `00:51.81→00:56.28` (`4.47s`), `01:54.59→01:58.97` (`4.38s` swap). Prep wasted `0.13s` pre-Vanish (`00:33.34`). |
| **F14** Sylvestris | `148.3s` | `38.8` (`35.6`) | `00:00.45` (`Sprint`) | `+4.01s` (`2.37` vs `6.38`) | `12/15` (`11.93s`) | `14` (`10.63s`) | `91.2%` / `94.1%` / `97.0%` | `2/2` / `2/2` / `1` | `1` / `0*` / `1` (`+1`) | `50.6s` (`5.9s`): Single `≥4s` gap `00:18.53→00:24.43` (`5.90s` DM pool). Elite `2/2` Eureka+Pot sync (`00:01.85/02.65` & `02:03.40/03.11`). |
| **F20** Priestess | `95.7s` | `41.4` (`37.0`) | `00:00.46` (`Sprint`) | `+3.99s` (`2.37` vs `6.36`) | `8/9` (`11.17s`) | `9` (`11.02s`) | `89.9%` / `98.6%` / `95.4%` | `1/1` / `1/1` / `1` | **`0`** / `1` / `1` (`+1`) | `32.4s` (`15.0s`): `00:19.24→00:25.21` (`5.97s`), `01:03.20→01:08.21` (`5.01s` Prep→DM), `00:54.21→00:58.23` (`4.02s`). Popped Prep w/ `0` Vanishes. |
| **F24** Ala'ro | `224.1s` | `31.6` (`29.5`) | `00:04.05` (`Sprint`) | `+5.09s` (`9.23` vs `14.32`) | `10/22` (`22.47s`) | `17` (`13.27s`) | `54.6%` / `45.8%` / `78.1%` | **`1/2`** / **`1/2`** / `1` | `1` / `0*` / `2` (`0`) | `116.0s` (`69.4s`): `01:48.58→02:05.28` (`16.70s`) & `01:29.93→01:45.09` (`15.17s`) wave intermissions; `00:00→00:04.05` (`4.05s` late pull), blank Kick (`00:07.23`), held Eureka/Pot to `02:25–02:27`. |
| **F27** Stillwind | `130.9s` | `40.8` (`36.2`) | `00:00.39` (`Sprint`) | `+4.99s` (`3.78` vs `8.77`) | `12/13` (`10.90s`) | `12` (`10.90s`) | `80.7%` / `97.1%` / `95.6%` | **`1/2`** / `2/2` / `1` | `2` / `1` / `1` (`+1`) | `43.7s` (`10.2s`): `01:03.95→01:09.78` (`5.82s` DM pool), `01:48.50→01:52.84` (`4.33s` DM pool). Missed 2nd `Eureka!` (`2:11` fight), 2nd Pot only got `5.75s`. |
| **F30** Gloomlurker | `123.2s` | `38.0` (`35.5`) | `00:01.99` (`Premed`) | `+4.00s` (`3.73` vs `7.73`) | `11/12` (`11.06s`) | `11` (`10.86s`) | `84.9%` / `96.8%` / `96.2%` | `1/1` / `1/1` / `1` | `1` / `0*` / `1` (`0`) | `44.1s` (`23.4s`): `00:17.21→00:24.06` (`6.85s` **Shank→DM overcap!**), `00:58.10→01:04.34` (`6.23s`), `01:48.08→01:54.30` (`6.22s`), `00:37.69→00:41.75` (`4.07s`). Dodged Rupture recast (`01:35.34→01:36.32`). |
| **F36** Gharalis | `89.7s` | `39.5` (`33.4`) | `00:00.47` (`Sprint`) | `+3.99s` (`2.87` vs `6.87`) | `6/9` (`13.02s`) | `7` (`11.35s`) | `87.8%` / `97.8%` / `94.6%` | `1/1` / `1/1` / `1` | `2` / `1` / `2` (`0`) | `28.7s` (`16.6s`): `01:18.11→01:29.71` (`11.61s` tail = `Piercing Wail` fear at `01:20.03`), `01:02.96→01:07.95` (`4.99s` DM pool). `GS` missed (`00:24.86`) → forced Vanish. Pot held to `00:58.79`. |
| **F41** Kathris | `133.8s` | `35.0` (`32.7`) | `00:00.96` (`Garrote`) | `+4.00s` (`1.95` vs `5.95`) | `11/13` (`10.78s`) | `11` (`10.78s`) | `92.6%` / `99.3%` / `97.0%` | **`1/2`** / **`1/2`** / `1` | `1` / `0*` / `0` (`+1`) | `61.3s` (`32.4s`): `01:54.94→02:06.74` (`11.80s` `Soul Tether` phase), `02:06.74→02:12.81` (`6.07s` stall — missed final DM/Shank!), `00:58.92→01:04.51` (`5.59s`), `00:38.61→00:43.37` (`4.76s`). |
| **F43** Council | `251.9s` | `38.8` (`35.5`) | `00:00.70` (`Em.Weak`) | `+6.43s` (`3.14` vs `9.57`) | `22/25` (`11.07s`) | `24` (`10.54s`) | `93.4%` / `97.5%` / `97.9%` | `2/3` / `2/3` / `1` | `2` / `1` / `2` (`+1`) | `80.9s` (`28.4s`): `02:11.00→02:17.57` (`6.57s`), `03:39.03→03:44.99` (`5.97s`), `03:15.99→03:21.90` (`5.90s` Shank→DM), `02:56.09→03:01.91` (`5.82s`). Pot desynced (`00:43.95`, `03:10.70`). |
| **F44** Nythus | `222.2s` | `36.7` (`34.3`) | `00:00.50` (`Premed`) | `+5.00s` (`2.07` vs `7.07`) | `19/22` (`11.22s`) | `20` (`11.16s`) | `90.0%` / `91.6%` / `98.2%` | `2/2` / `2/2` / `1` | `1` / `0*` / `2` (`0`) | `94.4s` (`30.9s`): `01:44.24→01:50.27` (`6.03s`), `03:14.54→03:20.06` (`5.51s`), `00:39.74→00:45.24` (`5.50s`), `01:00.38→01:05.35` (`4.97s`), `01:19.45→01:24.34` (`4.89s`). `tail=18.18s` missed 20th DM. |
| **F46** Wild King | `220.1s` | `37.6` (`34.1`) | `00:00.83` (`Premed`) | `+4.01s` (`2.18` vs `6.18`) | `19/22` (`11.62s`) | `19` (`11.50s`) | `92.8%` / `93.1%` / `98.1%` | `2/2` / `2/2` / `1` | `2` / `1` / `3` (`0`) | `92.6s` (`26.4s`): `00:18.30→00:24.32` (`6.02s`), `01:03.35→01:09.35` (`6.00s`), `00:41.84→00:47.75` (`5.91s`), `02:46.69→02:51.03` (`4.35s`), `02:13.64→02:17.78` (`4.13s`). Cleanest 3-Premed/Prep sequence. |

*\*`Preparation [sp=14185]` has a 10-minute cooldown that does not reset between Hyjal boss pulls. Wall-clock verification proves Pikz Xo cast `Preparation` on **all 7/7 bosses where it was off cooldown** (`F1, F9, F20, F27, F36, F43, F46`) — however, **3 of those 7 uses were mechanically botched** (`F1` broke stealth with Kick, `F9` cast `0.13s` before Vanish, `F20` never cast Vanish!).*

**Cancelled Casts / Cast-Bar Forensics (All 38 Fights):** Zero cancelled `begincast` events (`0/9`). All 9 cast-bar events completed: `5` `SAF-T Clever Dynamite [sp=1269282]` (`F1` x1, `F24` x1, `F43` x3) and **`4` mid-combat weapon coatings on `F11` trash** (`Instant Poison VI`, `Deadly Poison IV`, `Enhance Blunt Weapon V`, `Sharpen Blade V` from `00:24.39` to `00:38.61`).

**Boss Energy Pooling vs. True Energy-Capping Audit:**
- **Credit where due:** Many of Pikz Xo's `5.5–6.0s` `Hemorrhage → Death Mark` gaps (e.g., `F1` `00:16.31→00:22.80` after draining to ~0 Energy on `DM → Shank → Hemo → Hemo`, followed by 7 consecutive 1.0s GCDs inside the next `Death Mark`!) are **intentional Subtlety Energy pooling** to enter the 6-second `Death Mark` window at ~70–85 Energy.
- **Where it crossed into overcapping:** Gaps exceeding `6.0s` **immediately after `Shank`** (which refunds Energy!) — specifically **`F30` `00:17.21→00:24.06` (`6.85s` `Shank → Death Mark`)**, **`F43` `03:15.99→03:21.90` (`5.90s` `Shank → Death Mark`)**, and **`F43` `02:11.00→02:17.57` (`6.57s`)** — bleed wasted Energy ticks (>100 Energy cap) and inflate average `Death Mark` spacing from `10.0s` to `11.1–11.6s`, costing `1–3` full `Death Mark` casts on every 2–4 minute fight (`157` cast vs `195` theoretical across 13 bosses; even excluding Ala'ro waves, `147/173` = **`~15–20` missed boss Death Marks**!).

---

### 2B. All 25 Hyjal Trash Pulls Forensic Audit (`F3..F40` — Why #1 Boss DPS Collapsed to `#15` Trash DPS)

Across `1,172.42s` (`19:32.42`) of Hyjal trash, Pikz Xo produced only **`483,631` damage (`412.5 DPS`, `28.9 CPM`)** — losing by **`-84,581` damage (`-72.1 DPS`)** to his own mirror Mega Pìnt (`568,212` dmg, `484.6 DPS`) despite crushing Mega Pìnt by `+372,918` damage on bosses. Every single one of the 25 trash pulls is audited below:

| Fight | Trash Pull | Dur | DPS | Active % | Casts (`CPM`) | `PULL→1st` | Tail Idle | `>2.5s` Gaps | Worst Gap(s) & Brutally Honest Forensic Cause |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | `54.41s` | `392.8` | `93.99%` | `34` (`37.5`) | `1.62s` | `0.55s` | `22.1s` | `00:45.85→00:52.63` (`6.78s` Hemo→Hemo); decent pull, `0` Dynamite. |
| **F4** | Druid of the Claw | `115.94s` | `454.6` | `88.51%` | `63` (`32.6`) | `2.48s` | `0.77s` | `58.6s` | `2m` trash pack w/ `0` Eureka!, `0` Dynamite, `0` Vanish; multiple `3–5s` stalls. |
| **F5** | Druid of the Claw | `25.70s` | `642.2` | `81.45%` | `15` (`35.0`) | `0.51s` | `0.85s` | `10.4s` | Fast opener (`0.51s`), best trash DPS pull. |
| **F6** | Druid of the Claw | `71.42s` | `524.5` | `78.85%` | `37` (`31.1`) | `3.70s` | `0.84s` | `34.9s` | `00:43.27→00:51.89` (`8.62s` Hemo→Stealth), `00:30.24→00:37.63` (`7.40s` Hemo→SnD), `01:01.35→01:07.57` (`6.22s`). |
| **F10** | Huntress | `3.21s` | `345.7` | `31.14%` | `2` (`37.4`) | `0.20s` | `2.01s` | `0.0s` | Micro 3s mob (`2` Hemos). |
| **F11** | Blackthorne Sentinel | `39.37s` | `337.6` | **`60.88%`** | `17` (`25.9`) | `4.58s` | `0.77s` | `22.7s` | **SMOKING GUN:** Stopped DPS at `00:24.39` and spent the final **`15.0s`** (`00:24.39→00:38.61`) recasting `Instant Poison VI`, `Deadly Poison IV`, `Enhance Blunt Weapon V`, and `Sharpen Blade V` mid-combat! |
| **F12** | Druid of the Claw | `38.93s` | `618.3` | `91.48%` | `27` (`41.6`) | `0.66s` | `1.04s` | `10.7s` | High effort (`41.6 CPM`, `91.5%` active) — proves what he *can* do on trash when awake. |
| **F13** | Druid of the Claw | `56.79s` | `382.6` | `71.50%` | `22` (`23.2`) | **`15.72s`** | `0.70s` | `30.6s` | **Arrived `15.72s` late** (`00:00→00:15.72` Cheap Shot) + another **`11.98s` AFK gap** (`00:24.07→00:36.05`). |
| **F15** | Lady Starsong / Sendariel | `11.65s` | **`0.0`** | **`0%`** | **`0`** (`0.0`) | — | — | **`11.7s`** | **100% AFK / zero participation** for entire pull. |
| **F16** | Lady Starsong / Sendariel | `17.14s` | **`0.0`** | **`0%`** | **`0`** (`0.0`) | — | — | **`17.1s`** | **100% AFK / zero participation** for entire pull. |
| **F17** | Blackthorne Sentinel | `28.86s` | `398.5` | `66.11%` | `14` (`29.1`) | **`9.43s`** | `1.25s` | `9.4s` | Arrived **`9.43s` late** (`33%` of pull already over) + wasted `Slice and Dice`. |
| **F18** | Ancient Protector | `30.36s` | `455.0` | `83.05%` | `16` (`31.6`) | `2.64s` | `0.15s` | `15.9s` | Normal single-target pace, `0` AoE/Dynamite. |
| **F19** | Elder Frostsaber | `83.84s` | `459.6` | `74.20%` | `44` (`31.5`) | `3.09s` | **`7.90s`** | `44.2s` | Stopped attacking **`7.90s` before pull ended** (`01:15.95→01:23.84`) + `6.51s` Stealth-crawling (`00:34.52→00:41.04`). |
| **F22** | Snow Giant | `159.36s` | **`372.1`** | **`62.79%`** | `69` (`26.0`) | **`11.43s`** | `0.04s` | **`89.1s`** | **Longest trash pull in Hyjal = disaster:** **SIX gaps `>10s`** (`14.52s`, `11.79s`, `11.49s`, `11.43s` late arrival w/ whiffed Kick, `10.31s`, `10.03s` = `69.6s` dead!), `4` mid-pull Stealth re-enters, `0` Sprints, `0` Dynamites, `0` Eureka! |
| **F23** | Stone Giant | `44.60s` | `463.2` | `66.29%` | `20` (`26.9`) | **`14.30s`** | `2.03s` | `20.4s` | **Arrived `14.30s` late** (`32%` of pull missed!). |
| **F25** | Blackthorne Ranger | `34.54s` | `433.6` | `86.11%` | `20` (`34.7`) | `2.99s` | `2.60s` | `15.8s` | Whiffed blank `Kick` (`00:03.66`) on Huntress. |
| **F26** | Snow Giant | `16.66s` | `570.3` | `84.19%` | `13` (`46.8`) | `1.46s` | `1.05s` | `0.0s` | High `46.8 CPM`, `0` dead gaps; blank `Kick` (`00:02.61`). |
| **F28** | Lady Starsong / Sendariel | `111.89s` | `438.1` | `71.54%` | `53` (`28.4`) | `3.24s` | `2.01s` | `57.1s` | **HALL OF SHAME:** **`10.00s` mid-combat break (`00:45.32→00:55.32`) to eat a `Savory Deviate Delight [sp=8213]`** + `14.90s` dead gap (`01:32.97→01:47.87`) + `7.70s` gap (`00:13.72→00:21.42`)! |
| **F29** | Old Gloomlurker (trash) | `8.72s` | `0.0` | `0%` | `3` (`20.6`) | `2.78s` | `3.62s` | `6.4s` | Short RP/pull reset (`Shank`, `GS`, `Hemo`; `0` dmg registered). |
| **F33** | Underdusk Frenzy | `5.43s` | **`0.0`** | **`0%`** | **`0`** (`0.0`) | — | — | **`5.4s`** | **Zero casts / zero damage.** |
| **F35** | Underdusk Frenzy | `5.05s` | **`0.0`** | **`0%`** | **`0`** (`0.0`) | — | — | **`5.1s`** | **Zero casts / zero damage.** |
| **F37** | Ancient Protector | `95.65s` | **`343.7`** | **`64.75%`** | `43` (`27.0`) | **`10.39s`** | `2.02s` | **`54.7s`** | **THREE gaps `>10s`:** `10.39s` late arrival (whiffed late Kick `0.88s` after Wrath finished), `11.23s` (`00:27.02→00:38.26`), `11.90s` (`00:51.29→01:03.20` blank Kick on Sentinel), plus `5.87s` Stealth-crawling (`01:21.76→01:27.62`). |
| **F38** | Stone Giant | `26.19s` | `455.5` | `80.75%` | `15` (`34.4`) | `2.02s` | `1.89s` | `11.5s` | Cast **`Sinister Strike [sp=11294]`** (`00:04.64`) once by accident. |
| **F39** | Druid of the Claw | `52.78s` | **`273.4`** | **`66.23%`** | `21` (`23.9`) | `2.10s` | `2.65s` | `29.5s` | **Worst single AFK gap of the entire raid:** **`20.80s` completely idle (`00:07.89→00:28.69`, Hemo→Stealth)** — stood around for `39.4%` of the pull! |
| **F40** | Druid of the Claw | `33.93s` | `556.0` | `81.82%` | `16` (`28.3`) | `4.99s` | `0.88s` | `21.4s` | `4.99s` late arrival + `7.28s` gap (`00:15.88→00:23.16`). |

**Why His Trash Collapsed (5 Quantified Root Causes):**
1. **Zero Cooldowns / Zero Engineering AoE on Trash:** Across `19:32` of trash, Pikz Xo cast **`0` `SAF-T Clever Dynamite`**, **`0` `Goblin Sapper Charge`**, **`0` `Eureka!`** (free 2-min racial — up to `9` uses skipped!), **`0` `Sprint`** (walked slowly in Stealth between mobs!), **`0` `Vanish`**, **`0` `Premeditation`**, and only **`1` `Ghostly Strike`** (vs `47` on bosses). By contrast, Mega Pìnt threw `16` Dense Dynamites (`25,204` dmg) + `10` Goblin Sapper Charges (`18,809` dmg) = **`44,013` AoE engineering damage** plus `4` Blade Flurries (`30,423` dmg)!
2. **Chronic Late Arrivals & Mid-Pull AFK:** **`329.74s` (`5m 30s`, `28.1%` of all trash time!)** was spent inside `≥5.0s` dead gaps or zero-cast pulls — including `4` zero-cast pulls (`39.3s`), `5` pulls started `9.4–15.7s` late (`61.3s`), `15.0s` recasting poisons/stones mid-fight (`F11`), `10.0s` eating Savory Deviate Delight (`F28`), and `20.8s` AFK (`F39`).
3. **23 Mid-Trash `Stealth` Re-enters:** Repeatedly dropping combat to slow-walk in `Stealth` for `3–11s` (`F6`, `F19`, `F22` x4, `F37` x2, `F39` x2) just to open with Garrote on dying mobs bled far more melee + Hemo + Eviscerate damage than Garrote returned.
4. **4 Unexploded `Death Mark` Casts on Trash:** `24` trash `Death Mark` casts produced only `20` hits — **`4` casts (`16.7%`) failed to detonate** because the mob died in `<6s`. Use `Eviscerate` on sub-6s targets!
5. **No Flask / No Chili / Suboptimal Stones:** Missing `+2% Crit` (`Flask of Natural Aggression`) and `+4% Crit` (dual `Critical +2%` stones) penalized all 25 trash pulls too.

---

## Section 3: Spec-Specific Deep Forensic Audits & Mirror / `#1` Forever Benchmark Diff

### 3A. Talent Tree Audit: Pikz Xo (`12/8/31`) vs. `#1` Sub Rogues (`13/7/31`)

Both `#1` Zone 3002 Subtlety Rogues — **Murray Bladethorn** (`#1` Bandalar `1,419.3 DPS`, `13/7/31`) and **Noddle Xd** (`#1` Wild King `1,362.9 DPS`, `13/7/31`) — run **`13/7/31`**, NOT `12/8/31`:

| Talent Node | Pikz Xo (`12/8/31`) | `#1` Murray (`13/7/31`) | `#1` Noddle (`13/7/31`) | Forensic Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Lethality `[sp=14128]`** | **`1/2`** | **`2/2`** | **`2/2`** | **Direct DPS loss.** Missing `2/2` drops critical strike damage bonus on Hemorrhage & Ghostly Strike (which also cascades into `Death Mark`!). |
| **Precision `[sp=13705]`** | **`3/3`** | **`2/3`** | **`2/3`** | **1 over-invested point.** Move 1 point from `Precision 3→2` straight into `Lethality 1→2` (`13/7/31`). |
| **Elusiveness `[sp=13981]`** | **`1/2`** | **`2/2`** | **`2/2`** | **Longer Vanish CD.** Both `#1`s max `Elusiveness 2/2` for shorter Vanish recovery across bosses and extra Vanish-Garrote weaves on 3:30+ fights (`F24, F43, F44, F46`). |
| **Quick Getaway `[sp=1310728]`** | **`2/2`** | **`1/2`** | **`1/2`** | **1 wasted PvE raid point** (Sap utility!). Move `Quick Getaway 2→1` into `Elusiveness 1→2`. |
| **Improved Slice & Dice `[sp=14165]`** | **`2/3`** | `0/3` (`Imp EA 2/2`) | `2/3` | **Dead points on 9/13 bosses!** Neither `#1` cast SnD once, and Pikz himself cast **`0` SnD on 9/13 bosses** (`7` casts total across 13 bosses, only as CP dumps before target swaps on `F9, F14, F24, F36`). If filling Assassination Tier 2, `Improved Expose Armor 2/2` (Murray) provides optional raid utility; otherwise `Lethality 2/2` is mandatory. |

### 3B. Gear, Enchants, Weapon Stones & Consumables Exact-`sp=` Audit

- **Gear Swap Verified (`F1 → F24 → F46`):** Identical 18 slots across all three snapshots except Trinket 2: swapped **`Heart of Wyrmthalak` (ilvl `61`) on `F1`** → **`Cleansed Vilebranch Medallion` (ilvl `51`, `+14 AP` tripled to `+42 AP` in forest/grassland biomes like Hyjal Summit!) on `F24` and `F46`**. Good biome-aware swap (though `#1` Murray kept `Heart of Wyrmthalak` on Bandalar and `#1` Noddle ran `Gnomish Battle Chicken` for `94.49%` `Battle Squawk [sp=23060]` + `14.1 DPS` pet melee on Wild King!).
- **Unenchanted / Sub-Max Enchant Slots:**
  - **`Darkmantle Spaulders` (Shoulder): COMPLETELY UNENCHANTED (`enchantId=None`)** across `F1, F24, F46` (vs `#1` Murray's `+5 Nature Resistance [2486]` or shoulder enchant).
  - **`Dawn Armor` (Chest): `All Stats +3 [928]`** instead of **`All Stats +4 [1891]`** (both `#1`s run `+4 All Stats`).
  - **`Devilsaur Leggings` (Legs): `Attack Power +10 and Armor +40 [8491]`** instead of **`Agility +8 [1508]`** (both `#1`s run `+8 Agi` on legs — scales with Kings + Crit!).
  - **`Bloodseeker` (Ranged):** No scope (`enchantId=None` — melee ranged stat-stick only, acceptable).
- **Weapon Temporary Enchants — MASSIVE `-4%` Crit Leak:**
  - Pikz Xo applied **`Weighted +8` (`Enhance Blunt Weapon V [sp=16622]`)** on `Persuader` and **`Sharpened +8` (`Sharpen Blade V [sp=16138]`)** on `Bonescraper` across `F1, F24, F46`.
  - **BOTH `#1` Sub Rogues ran `Crusader Critical +2%` on BOTH Main-Hand AND Off-Hand (`+4% Crit`!)** — including Murray Bladethorn on a **One-Hand Mace (`Deepscar Knucklebreaker`)**! In Classic+ Forever Subtlety, where Melee, Hemorrhage, Rupture, Garrote, Poisons, and Windfury ALL crit and feed `Death Mark`'s 60% damage amplification, **`+4% Crit` crushes `+8` flat weapon damage by ~25–35 DPS**.
- **Exact-`sp=` Consumables Audit (All 13 Bosses):**
  - **Flasks: `0/13` BOSSES — THE SOLE UNFLASKED RAIDER IN THE ENTIRE 20-MAN RAID!** Raid-wide `raid_buffs_summary` verifies **`19/20` raiders had an active flask on EVERY SINGLE ONE of the 13 bosses** (`10` `Supreme Power [17628]`, `3` `Flask of Natural Aggression [1293741]`, `3` `Distilled Wisdom [17627]`, `2` `Flask of the Titans [17626]`, `1` `Flask of Natural Accuracy [1293740]` on Mega Pìnt). Pikz Xo was literally `1/20` holdout. Drinking **`Flask of Natural Aggression [sp=1293741]`** (`+30 Stamina`, `+2% Crit` inside Hyjal Summit for 2 hrs, persists through death) adds **`~20–28 Boss DPS`** (compounded through bleeds/crits into Death Mark) + `300 HP` safety cushion.
  - **Stat Food (`Well Fed`):** `13/13` uptime on **`Well Fed [sp=1249519]`** (Attack Power food) + `Well Fed XP Boost [sp=1243969]`. Note that **both `#1` Sub Rogues AND Mega Pìnt** ate **`Well Fed [sp=1248420]`** (Agility food — scales with `Greater Blessing of Kings` + grants Crit!).
  - **`Dragonbreath Chili [sp=15851]`:** **`0/13` bosses (`0` procs all raid!)** despite stacking ON TOP of `Well Fed`! Both `#1`s and Mega Pìnt (`11,137` dmg) ran it.
  - **Elixirs & Pots (Strong Baseline!):** `100%` `Elixir of the Mongoose [sp=17538]`, `100%` `Greater Strength [sp=11405]`, `100%` `Winterfall Firewater [sp=17038]`, **`13/13` `Restore Energy [sp=9512]` (Thistle Tea)**, and **`18/22` `Major Frenzy Potion [sp=1251940]`** (`+80 AP / 30s`).
  - **Engineering (`SAF-T Clever Dynamite [sp=1269282]` / `Goblin Sapper Charge [sp=13241]`):** Only **`5` casts all raid** (`F1` x1 = `27.3 DPS`, `F24` x1 = `7.8 DPS`, `F43` x3 = `40.8 DPS`) — **`0` casts on the other 10 bosses and `0` on all 25 trash pulls!**

### 3C. Subtlety Spec Deep Forensic Audits

1. **Council of Thorns (`F43` — `45` Parse, `772.5 DPS` vs `#1` `1,267.0`) — Barkskin Tunneling Forensics:**
   - On `F43`, `Elder Sendariel` cast **`Barkskin [sp=1289128]`** (`-75%` damage taken for `30s`) **`12` times** (`00:10.92`, `00:33.97`, `00:54.59`, `01:15.22`, `01:35.88`, `01:56.53`, `02:17.14`, `02:37.81`, `02:59.66`, `03:20.32`, `03:40.95`, `04:01.54` — **`95.66%` total uptime**).
   - Because all four druids share a single health pool, DPS must swap immediately off any Barkskinned druid. Instead, Pikz Xo stayed glued to **`Mave Whisperwind` for `179.9s` straight (`00:01.98–03:01.91`, `107` casts)** and **`Elder Sendariel` for `65.4s` (`03:04.68–04:10.13`, `41` casts)** — `0` casts on Baelin Ashleaf or Lady Starsong!
   - The damage collapse is unmistakable even on armor-ignoring bleeds: `Rupture` avg tick dropped from `285.0` (`F1`) → **`198.4`** (`-30.4%`), `Garrote` avg tick `332.8` (`F46`) → **`232.7`** (`-30.1%`), `Hemorrhage` avg `668.5` → **`358.4`** (`-46.4%`), `Melee` avg `260.4` → **`127.0`** (`-51.2%`), and `Death Mark` avg explosion `3.5k` → **`2.3k`** (`-34.3%`)! Add `Major Frenzy Potion` held until `00:43.95` & `03:10.70` (desynced from `Eureka!` at `00:02.90` & `02:04.34`) and `0%` BS/LotP, and a 90+ Rogue tanked to `45`.
2. **Opener `Death Mark`-Before-`Rupture` Sequencing (`13/13` Bosses):**
   - On **all 13/13 boss openers**, Pikz Xo cast `Garrote` (`~1.3s`) → `Death Mark` (`~2.3s`) → `Shank` → `Hemo` x2–3 → **`Rupture` (`6.0–9.6s`, `+3.99s` to `+6.43s` AFTER `Death Mark`!)**.
   - Because `Death Mark [sp=1325758]` stores damage for **`6.0s`** and **Bleeds store at `2×` rate**, delaying `Rupture` until `4.0–6.4s` into the opener `Death Mark` (his *strongest* window stacked with `Eureka!` + `Major Frenzy Potion`!) forfeits `2–3` doubled Rupture ticks inside the very first explosion on every boss.
3. **`Kick [sp=1769]` & Interrupt Audit (`0` Interrupts on `8` Casts):**
   - Every single one of Pikz Xo's `8` `Kick` casts completely whiffed or hit non-interruptible casts:
     - **`F1` `00:56.91`:** Kicked Bandalar's uninterruptible `Wild Slash` (finished `0.11s` later) — **AND broke his own `Preparation → Vanish` stealth (`00:55.49`)**, forcing an immediate `Ghostly Strike` (`00:59.29`) just to recover `Garrote`!
     - **`F24` `00:07.23`:** Opened Ala'ro with a blank `Kick` on `Huntress Aelandra` (zero cast active — wasted `25 Energy` on pull!).
     - **`F22` `00:11.43` & `02:26.22`:** Kicked `Blackthorne Huntress` (`3s` before `Priestess` cast `Starfall`) and `Snow Giant` (`2.04s` before `Frostbolt Volley`).
     - **`F25` `00:03.66` & `F26` `00:02.61`:** Blank Kicks with zero enemy casts.
     - **`F37` `00:10.39` & `01:03.20`:** Kicked `Druid of the Talon` **`0.88s` AFTER `Wrath` finished** (`00:09.51`), then kicked melee `Blackthorne Sentinel`.
   - Meanwhile, on the two fights requiring interrupts: **`0` Kicks on `F41` Kathris (`Shriek`)** and **`0` Kicks on `F43` Council (`11` Tranquility casts by Mave Whisperwind while Pikz stood on her for 3 minutes — Mega Pìnt landed `4`, Gondor Gondor `6`, Mass Totems `1`)**.
4. **Rupture Dodges, Frontal Positioning & Raid Buff Deficits:**
   - **Clean Dodge Reactions (Not Clips!):** All three `~1.0s` back-to-back `Rupture` pairs (`F1` `01:10.26→01:11.25`, `F7` `00:08.29→00:09.30`, `F30` `01:35.34→01:36.32`) were **dodged/parried Ruptures immediately recast 1 GCD later** (confirmed by WCL DoT `miss=100%` direct-application flag). Zero wasteful same-target bleed clipping!
   - **Frontal Parry/Dodge Spikes:** Normal behind-boss `Hemorrhage` miss rate is `0–3%` (`F1` `0%`, `F14` `0%`, `F41` `0%`, `F44` `1.6%`). Yet `Hemorrhage` miss spiked to **`9.09%` on `F9`** (`Melee` miss `27.70%`!), **`10.34%` on `F20`**, and **`12.00%` on `F36`** (where `Ghostly Strike` also missed at `00:24.86`, forcing an emergency `Vanish` at `00:26.03`). Tighten back-arc positioning on mobile/multi-mob fights!
   - **Raid Group Buff Deficits (Flag for Raid Lead):** Pikz Xo received **`Battle Shout [sp=11551]` on only `4/13` bosses** (`F9, F36, F44, F46` — `0%` on Bandalar, Decay, Sylvestris, Priestess, Ala'ro, Stillwind, Gloomlurker, Kathris, Council!) and **`Leader of the Pack [sp=24932]` on only `4/13` bosses** (`F24, F36, F41, F46`), while **`Windfury Totem`** plummeted from `7.5–11.7 procs/min` (`63–91 DPS`) to **`3.3/min` (`22.7 DPS`) on `F36`** and **`2.2/min` (`15.4 DPS`) on `F41`**. Putting the raid's `#1` Boss DPS in a permanent Warrior + Feral + Shaman melee group is free `+100+ DPS`.
5. **Death Forensics:** **`0` deaths across all 38 fights** (`13` bosses + `25` trash). Only `156` boss damage taken total on the scoreboard summary (`0.1 DTPS`), smart `Evasion [sp=5277]` usage (`F9` `02:02.06`, `F43` `00:06.51` & `03:29.60`, plus trash `F3` x1).

---

### 3D. Exact `#1` Classic+ Forever Decomposition (`F1` Bandalar & `F46` Wild King)

#### Bandalar (`F1`): Pikz Xo (`1,164.3 DPS`, `96%`, `116.5s`) vs. `#1` Murray Bladethorn (`1,419.3 DPS`, `111.3s`) — Gap = `-255.0 DPS`
**Their cast counts were literally identical** (`11` DM, `35` Hemo, `11` Shank, `6` Rupture, `4` Garrote, `2` GS, `2` Vanish, `1` Prep, `2` Premed). The entire **`-255.0 DPS`** gap came from stat/crit/buff/gear scaling:

| Ability | Pikz Xo (`1,164.3 DPS`) | `#1` Murray Bladethorn (`1,419.3 DPS`) | DPS Diff | Forensic Driver |
| :--- | :--- | :--- | :---: | :--- |
| **Melee** | `193.4 DPS` (`99` hits, `227.5` avg, **`38.4%` crit**) | `268.5 DPS` (`97` hits, `308.1` avg, **`54.6%` crit**) | **`-75.1`** | `+16.2%` crit diff (No Flask `-2%`, `+8` stones vs Dual `Crit +2%` `-4%`, Agi gear), `0%` BS vs `99.1%` BS, `Deepscar` + `Flurry Axe`. |
| **Death Mark** | `305.5 DPS` (`11` hits, `3.2k` avg, `56.7%` up) | `376.7 DPS` (`11` hits, `3.8k` avg, `59.3%` up) | **`-71.2`** | Multiplicative echo of every missing crit/AP/5P T1 (`+Evisc/DM`) bonus inside the 6s window! |
| **Windfury Totem** | `77.2 DPS` (`17` hits, `529` avg, `35.3%` crit) | `123.1 DPS` (`22` hits, `623` avg, `50.0%` crit) | **`-45.9`** | `Flurry Axe` OH procs + `Battle Shout` + `Deepscar` weapon dmg + `+14.7%` crit. |
| **Hemorrhage** | `200.8 DPS` (`35` hits, `669` avg, **`37.1%` crit**) | `235.7 DPS` (`33` hits, `795` avg, **`48.5%` crit**) | **`-34.9`** | **`Lethality 1/2` vs `2/2`** + `-6%` self-controlled Crit (Flask/Stones) + `0%` BS + 4P T1 AP vs Humanoids. |
| **Garrote + Rupture** | `236.5 DPS` (`91.9%` / `91.8%` up) | `248.6 DPS` (`97.0%` / `93.4%` up) | **`-12.1`** | Broke 2nd Vanish w/ Kick (`00:56.91`) → lost `5.2%` Garrote uptime (`2` ticks). |
| **Poisons + Flame Lash + GS + Chili** | `106.7 DPS` (`0` Chili, `10.4%` avg poison crit) | `138.0 DPS` (`1.9` Chili, `31.5%` avg poison crit) | **`-31.3`** | Crit gap + missing `Dragonbreath Chili` + `4P T1`. |

#### Wild King (`F46`): Pikz Xo (`1,084.8 DPS`, `90%`, `220.1s`) vs. `#1` Noddle Xd (`1,362.9 DPS`, `176.3s`) — Gap = `-278.1 DPS`
- Pikz Xo actually held **higher bleed uptimes** (`92.8%` Rupture / `93.1%` Garrote vs Noddle's `82.8%` / `87.4%`) and matched `Death Mark` uptime (`51.8%` vs `51.1%`).
- Noddle Xd won on: **weapons & dual `Critical +2%` stones** (`Yjn'raathma` + `Rumination` + `49.6%` player Melee crit & `38.8%` Hemo crit vs Pikz's `39.1%` Melee & `20.0%` Hemo crit), **`Lethality 2/2`**, **`Gnomish Battle Chicken`** (`94.49%` `Battle Squawk` `+5%` haste + `14.1 DPS` pet melee), **Windfury procs** (`111.2` vs `71.5 DPS`), **Engineering AoE** (`Goblin Sapper` + `Dense Dynamite` = `10.8 DPS`), and **`Dragonbreath Chili`** (`3.3 DPS`).

---

### 3E. Same-Raid Mirror Diff: Pikz Xo vs. Mega Pìnt (Both `12/8/31`, ilvl `62`)

| Metric | Pikz Xo (`12/8/31`) | Mega Pìnt (`12/8/31`) | Delta | Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Overall Boss DPS (13 Bosses)** | **`950.2 DPS`** (`1,880,869`) | `761.8 DPS` (`1,507,951`) | **`+188.4 DPS`** | **Pikz dominates 11/13 bosses** (lost only `F7` `-18.8` & `F36` `-4.2`; beat Mega by `+322` Gloomlurker, `+314` Kathris, `+896` Nythus where Mega died/dropped to `32%` active). |
| **Average Boss WCL Parse** | **`85.5`** (`96` best) | `64.1` (`95` best) | **`+21.4`** | Elite boss rotational discipline vs Mega's inconsistent uptime. |
| **Overall Trash DPS (25 Pulls)** | `412.5 DPS` (`483,631`) | **`484.6 DPS`** (`568,212`) | **`-72.1 DPS`** | **Mega crushed Pikz on trash** via `16` Dense Dynamites (`25.2k`), `10` Sappers (`18.8k`), `4` Blade Flurry swaps (`30.4k`), and showing up on pulls! |
| **All-Raid `Death Mark`** | **`528,685`** (`177` dmg-tbl casts, `33.8%` up) | `332,287` (`122` casts, `23.1%` up) | **`+196,398`** | **Biggest boss differentiator:** Pikz cast `+55` more Death Marks (`11` vs `8` on F1, `19` vs `13` on F46). |
| **All-Raid `Rupture` + `Garrote`** | **`443,655`** (`59.4%` / `67.4%` up) | `346,113` (`47.2%` / `55.2%` up) | **`+97,542`** | Pikz maintains `+12%` higher bleed uptimes raid-wide (`92–99%` on bosses). |
| **Flasks / Food / Chili** | **`0/13` Flask** / AP `1249519` / `0` Chili | **`13/13` `Natural Accuracy`** / Agi `1248420` / `11.1k` Chili | **Mega wins prep** | Mega spent the gold on 13/13 flasks, Agi food, Chili, and 26 bombs! |
| **Interrupts (`Kick`)** | **`0`** (`0/8` Kicks landed) | **`4`** (`4` Tranquility kicks on `F43`) | **`-4` kicks** | Mega carried Rogue interrupt duty on Council while Pikz ignored Tranquility. |

---

## Section 4: Legitimate Data-Backed Strengths

1. **#1 Overall Boss DPS in Raid (`950.2 DPS`, `1,880,869` Damage, `85.5` Avg Parse):** Delivered seven `90–96` parses (`F1` `96`, `F27` `95`, `F41` `95`, `F7` `94`, `F14` `94`, `F20` `94`, `F30` `94`, `F46` `90`) and posted a `9.7%` raid damage share on Nythus (`1,156.6 DPS`) without a single flask or full melee buff group.
2. **True Forever No-SnD Death Mark Mastery on Single-Target Bosses:** Matched `#1` Bandalar **Murray Bladethorn** cast-for-cast (`11` Death Marks, `35` Hemos, `11` Shanks, `6` Ruptures, `4` Garrotes, `41.2 CPM`), held **`94.33%` weighted Hemorrhage**, **`89.19%` Garrote** (`97–99.3%` on `F20, F27, F30, F36, F41, F43`), and **`85.38%` Rupture** (`90–93.4%` on `F1, F14, F41, F43, F44, F46`), and intentionally pooled Energy into Death Mark burst windows.
3. **100% Pre-Pull `Premeditation` & `13/13` Boss `Thistle Tea` Discipline:** Verified via `auras` buff counts that he pre-cast `Premeditation [sp=14183]` before pull on all `8` bosses where it wasn't cast post-pull (`13/13` total), popped `Restore Energy [sp=9512]` (Thistle Tea) on **all 13/13 bosses**, and immediately reacted in `1.0s` (`0.98–1.01s`) to all three dodged Ruptures (`F1, F7, F30`).
4. **Flawless Boss Survivability (`0` Deaths Across All 38 Fights):** Zero deaths across 13 bosses and 25 trash pulls (`0.1` boss DTPS), combining `96.62%` weighted boss activity with smart defensive `Evasion` timing (`F9`, `F43`).
5. **Dominant Single-Target Boss Execution Over Same-Raid Mirror:** Out-damaged identically geared `12/8/31` mirror Mega Pìnt by **`+188.4 Boss DPS`** (`+372,918` boss damage) via `+55` more Death Marks (`+196.4k`) and `+12%` higher Rupture/Garrote uptimes (`+97.5k`).

---

## Section 5: Brutally Honest Priority Action Plan (12 Ultra-Specific, Timestamp-Backed Fixes)

1. **Drink `Flask of Natural Aggression [sp=1293741]` Before Pull 1 — End the `0/13` Holdout (`~20–28 Boss DPS` + `300 HP`):**
   You were literally the **only player in the 20-man raid without a flask (`19/20` flasked on all 13/13 bosses)**. `+2% Crit` in Hyjal Summit scales Melee, Hemorrhage, Rupture, Garrote, Poisons, and Windfury, then multiplies a second time inside `Death Mark` (`~40k–55k` free boss damage + trash gain).
2. **Swap Off `+8` Flat Stones to Dual `Critical +2%` Stones + `Dragonbreath Chili [sp=15851]` + Agility `Well Fed [sp=1248420]` (`~30–40 Boss DPS`):**
   Both `#1` Sub Rogues run dual `Critical +2%` (`+4% Crit` total — including on Murray's 1H Mace!) vs your `Weighted +8` / `Sharpened +8`. That `-4%` Crit + `-2%` missing Flask is why your Bandalar Melee crit was `38.4%` vs `#1`'s `54.6%` on identical cast counts. Add `Dragonbreath Chili` (stacks on top of `Well Fed` — Mega Pìnt got `11.1k` dmg free) and swap AP food `[1249519]` to Agility food `[1248420]` for Kings + Crit scaling.
3. **Respec `12/8/31` → `13/7/31` (`Lethality 2/2`, `Elusiveness 2/2`) & Finish Missing Enchants (`~18–25 Boss DPS`):**
   Move 1 point from `Precision 3→2` into **`Lethality 2/2 [sp=14128]`** (`+15%` crit damage bonus on Hemo/GS, matching both `#1`s) and 1 point from `Quick Getaway 2→1` into **`Elusiveness 2/2 [sp=13981]`** (faster Vanish CD for extra Vanish-Garrote cycles on `3:30+` fights). Also enchant your completely bare **`Darkmantle Spaulders`**, upgrade `Dawn Armor` `+3 → +4 All Stats [1891]`, and swap `Devilsaur Leggings` `+10 AP` → `+8 Agility [1508]`.
4. **Stop Coasting on Trash — Add Engineering Bombs, `Eureka!`, `Sprint`, and Eliminate AFK Pulls (`+200–250 Trash DPS`, Saves `~45–60s` Clear Pace):**
   Your `412.5` Trash DPS (`#15` in raid) is inexcusable for our `#1` Boss DPS:
   - Never sit `0`-cast on `4` pulls (`F15, F16, F33, F35`) or arrive `9.4–15.7s` late (`F13` `15.72s`, `F23` `14.30s`, `F22` `11.43s`, `F37` `10.39s`, `F17` `9.43s`). Pop `Sprint` (`0` trash uses!) between packs instead of slow-walking in Stealth (`23` mid-trash Stealth re-enters).
   - **Never re-coat poisons/stones mid-pull** (`F11` `00:24.39–00:38.61`, `15.0s` dead) and **never take a `10.00s` mid-combat break for `Savory Deviate Delight`** (`F28` `00:45.32–00:55.32`) or go `20.80s` AFK (`F39` `00:07.89–00:28.69`).
   - Use `Eureka!` on CD (`0` trash uses in `19:32`!), drop `SAF-T Clever Dynamite` + `Goblin Sapper Charge` on every 3+ mob pack (Mega Pìnt gained `44.0k` AoE dmg!), and stop casting `Death Mark` on mobs with `<6s` HP (`4/24` trash marks failed to pop — use `Eviscerate`).
5. **Fix Council of Thorns (`F43`, `45` Parse) — Swap Off `Barkskin [sp=1289128]` Immediately (`+300–400 DPS` on `F43`):**
   Stop tunneling `Mave Whisperwind` (`00:01.98–03:01.91`) and `Elder Sendariel` (`03:04.68–04:10.13`) through `12` casts of `Barkskin` (`-75%` damage taken, `95.66%` uptime) — it literally halved your Melee (`127`), Hemo (`358`), and Death Mark (`2.3k`) output. Swap instantly to any unshielded druid whenever Barkskin lands!
6. **Join the Interrupt Rotation & Stop Whiffing `Kick [sp=1769]` (`0/8` Interrupts → Target `6+` Critical Kicks):**
   On `F43` Council you stood on `Mave Whisperwind` for `180s` while she cast **`11` `Tranquility`s** and cast **`0` Kicks** (Mega Pìnt kicked `4`, tanks kicked `6`). On `F41` Kathris you logged **`0` Shriek kicks**. Meanwhile all `8` Kicks you *did* press hit uninterruptible/empty targets (`F1` `00:56.91` `Wild Slash`, `F24` `00:07.23` blank opener, `F37` `00:10.39` `0.88s` late). Bind a clean focus/target cast-bar Kick only on interruptible spells.
7. **Throw `SAF-T Clever Dynamite [sp=1269282]` on Every Boss 1-Minute CD (`+20–30 Boss DPS` Across Raid):**
   When you actually threw it, it delivered `27.3 DPS` (`F1` x1) and `40.8 DPS` (`F43` x3 = `10,280` dmg). Yet you threw **`0` on 10 of 13 bosses** (`F7, F9, F14, F20, F27, F30, F36, F41, F44, F46`) — leaving `~25+` boss casts (`~35k–50k` boss dmg) unused in your bags!
8. **Fix `Major Frenzy Potion [sp=1251940]` & `Eureka! [sp=1259812]` Pull Alignment & Missed 2nd Cycles (`+15–25 DPS` on `F9, F24, F27, F36, F41, F43`):**
   - `F24` Ala'ro (`3:44`): Pop both at `00:08` on Huntresses so they come back off `2:00` CD for `Elder Minderel` at `02:18` — holding to `02:25.03 / 02:27.04` threw away a complete opener cycle!
   - `F43` Council: Pop Pot with opener `Eureka!` (`00:02.90`) and 2nd `Eureka!` (`02:04.34`), NOT `44s` late at `00:43.95` and `03:10.70` (which also cost a 3rd Pot in a `4:12` fight!).
   - `F9` (`01:13.36`) & `F36` (`00:58.79`): Don't hold Pot off pull! `F27` (`2:11`) & `F41` (`2:14`): Hit your 2nd `Eureka!` at `02:02` (and 2nd Pot on `F41`)!
9. **Stop Scuffing `Preparation [sp=14185]` (3 of 7 Uses Botched):**
   Always execute **`Vanish → Garrote → Preparation → (next cycle) Vanish → Garrote`**:
   - `F1` (`00:55.15 Prep → 00:55.49 Vanish → 00:56.91 Kick`): Never hit Kick out of Vanish — cost you `5.2%` Garrote uptime on your best boss!
   - `F9` (`00:33.34 Prep → 00:33.47 Vanish`): Cast Vanish *before* Preparation, never `0.13s` after!
   - `F20` (`01:03.20 Prep` with `0` Vanishes): Always burn Vanish before hitting Prep!
10. **Stop Delaying Opener `Rupture` Behind `Death Mark` (`13/13` Bosses) & Never Mark `<6s` Targets (`+10–18 Boss DPS`):**
    On all `13/13` bosses your opener `Rupture` landed `4.0–6.4s` *after* `Death Mark`, starving your `Eureka! + Major Frenzy` opener explosion of `2×` bleed storage. Sequence `Premed → Garrote → Rupture` (or `Shank → Rupture`) into `Eureka! + Frenzy + Death Mark` so **both Garrote AND Rupture tick for the full 6s window**. And on multi-target deaths (`F9` Basaltus `02:08.83` — 10 casts / 9 hits!), never drop `Death Mark` with `<6s` to live.
11. **Tighten `Death Mark` CD Drift & Cut Post-`Shank` Overcap Pauses (`+15–25 Boss DPS`):**
    Pooling to ~75–85 Energy before `Death Mark` is great, but waiting **`6.85s` after `Shank` (`F30` `00:17.21→00:24.06`)**, `6.57s` (`F43` `02:11.00→02:17.57`), or `6.07s` after `Soul Tether` (`F41` `02:06.74→02:12.81` with `Death Mark` and `Shank` both ready!) caps Energy and inflates your Death Mark interval to `11.1–11.6s` (`157` cast vs `195` theoretical).
12. **Fix Frontal Positioning (`F9, F20, F36`) & Request Permanent Melee Group Assignment (BS/LotP/WF):**
    Eliminate frontal `Hemorrhage` parry/dodge spikes (`9.1%` `F9`, `10.3%` `F20`, `12.0%` `F36` + missed `Ghostly Strike` at `00:24.86`). Finally, coordinate with Raid Lead so our `#1` Boss DPS isn't stuck with **`0%` Battle Shout (`9/13` bosses)**, **`0%` Leader of the Pack (`9/13` bosses)**, and `2–3` Windfury procs/min on `F36/F41` — proper group placement alone closes over half the gap to `#1` Zone 3002 parses.