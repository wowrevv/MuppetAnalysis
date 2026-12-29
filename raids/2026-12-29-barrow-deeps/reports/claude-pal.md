# Claude Pal — Retribution Paladin Deep-Dive Raid Review
**Report:** `GDajkbXBRAv4wfgd` — *The Barrow Deeps (Zone 3003, 10-Man)* | **Server:** Classic+ Forever  
**Player:** **Claude Pal** (Source ID `3`, Retribution Paladin, Item Level `61`, Talents `12 / 8 / 31`)  
**Scope:** All 8 Boss Kills (`22:42` boss combat; Umbrinoth not attempted) + All 34 Trash Pulls (`29:13` trash combat)

---

## 1. Executive Scorecard: Full Raid & Boss-by-Boss vs. Zone 3003 `#1` Parses

### Full-Raid Output Summary
| Segment | Damage Done | Raid Share | DPS | WCL Parse % | Ilvl % | Active Time % | Raw Casts (CPM) | Raid Rank |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **All Bosses Combined (8/8 Kills)** | **821,935** | **13.59%** | **603.3** | **79** | **79** | **83.49%** | 665 (29.3) | #5 DPS (behind Hunter, Rogue, Enh, Fury) |
| **All Trash Combined (34 Pulls)** | **967,599** | **13.79%** | **552.3** | — | — | **78.23%** | 826 (28.3) | **#2 Overall** (ahead of Fury, Enh & Rogue!) |
| **Full Raid Total (Bosses + Trash)** | **1,789,534** | **13.70%** | **574.5** | — | — | **80.53%** | 1,491 (28.7) | **#4 Overall Raid Damage** |

### Boss-by-Boss Scorecard vs. Zone 3003 `#1` Retribution Paladins
*(Note: **True Cast CPM** strips passive `Seal of Command [sp=20424]`, `Shahram`, and `Chained Essence` proc rows that WCL counts in raw Cast tables so player button-press tempo is compared apples-to-apples.)*

| Fight & Boss | Kill Time (vs `#1`) | Parse % (Ilvl %) | Claude DPS (Total Dmg) | `#1` Ret DPS & Player | Active % | True Cast CPM (Claude vs `#1`) | Judge CPM (Claude vs `#1`) | Holy Strike CPM (Claude vs `#1`) | Consecrate Buff % (Claude vs `#1`) | JoC : JoR Hits (Claude vs `#1`) |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **F4 Well of Sorrow** | `2:07.7` (`1:38.3`) | **79** (79) | **786.8** (`100.5k`) | **1,330.8** — *Geléhallon Qt* | ~95% | `30.5` vs `34.2` | `7.5` vs `7.9` | `5.6` vs `6.1` | `85.9%` vs `73.3%` | `9 : 6` vs **`10 : 2`** |
| **F10 Khalith** | `3:46.0` (`1:59.4`) | **51** (51) | **469.5** (`106.1k`) | **1,116.5** — *Jimos Ret* | **67.19%** *(died 2:56.87)* | `18.3` vs `35.2` | `5.0` vs `7.0` | `3.7` vs `5.5` | `46.1%` vs `85.8%` | `14 : 3` vs **`10 : 3`** |
| **F18 Amethrax** | `2:11.4` (`1:40.9`) | **90** (90) | **701.6** (`92.2k`) | **1,015.4** — *Jk Lee* | ~95% | `29.2` vs `32.1` | `7.8` vs `7.7` | `5.9` vs `5.9` | `79.1%` vs `71.4%` | `10 : 6` vs **`9 : 3`** |
| **F21 Elder Tangleclaw** | `2:28.2` (`2:00.7`) | **95** (95) | **826.9** (`122.5k`) | **1,428.1** — *Aa Oo (23/0/28)* | ~97% | `28.3` vs `32.3` | `7.3` vs `7.5` | `5.7` vs `6.0` | `87.4%` vs `89.6%` | `14 : 3` vs `0 : 14`* |
| **F26 Chillhowl** | `2:43.6` (`1:06.9`) | **45** (45) | **471.6** (`77.1k`)* | **1,077.3** — *Verdictz Suzuki* | **90.44%** | `25.3` vs `32.3` | `6.6` vs `8.1` | `5.1` vs `6.3` | `77.1%` vs `83.7%` | **`6 : 6`** vs **`7 : 1`** |
| **F34 Del'lynar** | `2:39.5` (`1:49.7`) | **95** (95) | **543.3** (`86.6k`) | **864.2** — *Heam Xz* | **74.33%** | `21.1` vs `23.5` | `6.0` vs `6.0` | `4.9` vs `4.4` | `55.2%` vs `43.8%` | `10 : 5` vs **`9 : 1`** |
| **F37 Torment** | `2:13.9` (`1:15.9`) | **95** (95) | **689.6** (`92.3k`) | **1,067.1** — *Slight Bb* | ~93% | `28.7` vs `37.1` | `7.2` vs `7.1` | `5.8` vs `6.3` | `68.1%` vs `73.8%` | `8 : 4` vs **`5 : 2`** |
| **F41 Sonya Darkhallow** | `4:32.2` (`4:18.0`) | **82** (82) | **530.9** (`144.5k`) | **772.5** — *Varna Vyn* | **71.33%** | `20.5` vs `26.3` | `5.3` vs `6.7` | `4.2` vs `5.3` | `53.0%` vs `46.6%` | `15 : 7` vs **`23 : 4`** |

*\*Notes: On F21 Tangleclaw, Rank `#1` Aa Oo ran a niche `23/0/28` Holy-Shock/Spell-Power AoE Consecration cheese build (`656.2 DPS` from Consecration alone); Rank `#2` (`Retired Hero`, `1,275.3 DPS`) through `#5` all ran Claude's standard `12/8/31` build. On F26 Chillhowl, WCL excludes all damage dealt to the pulled `Deepscar Seer` trash healer during `0:00–0:40.3`.*

### Ability Damage Share Breakdown: Bosses vs. Trash
| Ability | Boss Damage (8 Kills) | Boss Share % | Trash Damage (34 Pulls) | Trash Share % | Combined Raid Damage |
|---|---:|---:|---:|---:|---:|
| **Melee (White Swings)** | `179,631` | `21.85%` | `210,154` | `21.72%` | `389,785` |
| **Seal of Command `[sp=20424]`** | `173,126` | `21.06%` | `147,759` | `15.27%` | `320,885` |
| **Consecration `[sp=1280349]`** | `93,264` | `11.35%` | `185,598` | `19.18%` | `278,862` |
| **Holy Strike `[sp=10333]`** | `90,221` | `10.98%` | `107,469` | `11.11%` | `197,690` |
| **Judgement of Command `[sp=20966]`** | `67,855` | `8.26%` | `101,088` | `10.45%` | `168,943` |
| **Windfury Totem `[sp=10610]`** | `82,264` | `10.01%` | `64,933` | `6.71%` | `147,197` |
| **Seal of Righteousness `[sp=25713]`** | `54,966` | `6.69%` | `39,849` | `4.12%` | `94,815` |
| **Hammer of Wrath `[sp=24239]`** | `28,489` | `3.47%` | `53,740` | `5.55%` | `82,229` |
| **Judgement of Righteousness `[sp=20286]`** | `32,385` | `3.94%` | `20,354` | `2.10%` | `52,739` |
| **Flame Lash `[sp=27655]` *(Heart of Wyrmthalak)*** | `14,669` | `1.78%` | `21,260` | `2.20%` | `35,929` |
| **Exorcism `[sp=10314]`** | `4,868` *(Torment only)* | `0.59%` | `5,685` *(7 casts)* | `0.59%` | `10,553` |
| **Holy Wrath `[sp=10318]`** | `0` | `0.00%` | `8,330` *(2 casts)* | `0.86%` | `8,330` |

---

## 2. What Claude Pal Does Exceptionally Well

1. **Three 95th-Percentile Boss Parses (`Tangleclaw`, `Del'lynar`, `Torment`) + a 90 on `Amethrax`:**
   - **Elder Tangleclaw (95 parse, `826.9 DPS`):** Kept `Consecration` rolling at `87.40%` buff uptime (`95.14%` enemy debuff uptime, `26,506` damage / `178.9 DPS`), swapped cleanly across `Water`, `Wind`, `Earth`, and `Fire Totems` (`52.2%` boss / `47.8%` totems on `Seal of Command`), popped `Demonic Rune [sp=16666]` at `1:36.46` to sustain mana without burning his potion cooldown, and finished `#3` overall on the meter behind only `Vro Vro` (`99`) and `Mass Totems` (`94`).
   - **Del'lynar Songwood (95 parse, `543.3 DPS`) & Torment of the Sayaad (95 parse, `689.6 DPS`):** Hitting `95` on both fights *without* popping a combat potion (and with `Winterfall Firewater` already expired!) proves his baseline rotational ceiling and hybrid gear scaling are legitimate 98–99 parse caliber once uptime and consumable gaps are cleaned up.
2. **Raid-Leading Trash Cleave & Dispel/CC Workhorse:**
   - **#2 Overall Trash Damage in the Raid (`967,599` damage, `552.3 DPS`):** Beat Fury Warrior `Vro Vro` (`967.1k`), Enhancement Shaman `Mass Totems` (`954.5k`), and Rogue `Mega Pìnt` (`929.3k`), taking `#1` overall DPS on **F1 Fungal Abomination (`773.2 DPS`)**, **F16 Frost Elemental (`676.0 DPS`)**, and **F36 Vor'danaar Jailer (`695.4 DPS`)**.
   - **52 `Cleanse [sp=4987]` Casts & 7 `Hammer of Justice [sp=10308]` Stuns:** Actively cleansed `Poisoned Knife` off tanks `Dingyy Il` and `Eg Bert` across the Vor'danaar pulls (`F28`, `F32`, `F35`, `F38`, `F39`, `F40`), stripped `Poison Charge` across `F8`/`F12`/`F14`, stunned `Deepscar Seer` on `F26` (`0:14.68`), and reacted in **instantaneous PvP fashion on F37 Torment of the Sayaad** by stunning charmed Resto Druid `Jet Lagg` with `Hammer of Justice` (`0:29.13`) and cleansing `Serpent Sting` off `Mass Totems` (`0:38.72`).
3. **Meta-Exact `12/8/31` Build, 100% Max-Rank Spell Hygiene & Hybrid Scaling Foundation:**
   - His exact `12/8/31` talent allocation (`Benediction 5/5`, `Improved Judgement 2/2`, `Improved Seals 5/5`, `Conviction 3/3`, `Seal of Command 1/1`, `Pursuit of Justice 2/2`, `Two-Handed Weapon Spec 3/3`, `Sanctified Judgement 3/3`, `Vengeance 3/3`, `Repentance 1/1`, `Sacred Arbiter 1/1`, `Champion of the Light 5/5`, `Unsealed Wrath 1/1`, `Divine Strength 5/5`, `Divine Intellect 5/5`, `Holy Conduit 2/2`, `Precision 3/3`, `Unyielding Faith 1/2`) is used word-for-word by **36 out of 40 Top-5 Retribution parses** in Barrow Deeps.
   - Zero downranked spells anywhere in `1,491` casts, **100% raid-wide `Greater Blessing of Might` + `Greater Blessing of Wisdom` uptime** across all 8 kills, smart `+1% Attack Speed` / `+1% Haste` / `+16 Spell Power` hybrid enchants, and `Flask of Supreme Power` + `Greater Arcane Elixir` running 100% of the raid.

---

## 3. Ten Ultra-Specific, Numbers-Backed Coaching Upgrades to Reach 99 Parses

### Tip 1: Fix the `Unsealed Wrath` Seal-Twist Loop — Stop Lingering in `Seal of Righteousness` and Firing `Judgement of Righteousness` (`32%` JoR Share vs. `#1` Rets' `18%`)
On Forever server, `Judgement [sp=20271]` (8.0s CD with `2/2 Improved Judgement`) **does not consume your active seal** (`uptime(SoC) + uptime(SoR) + uptime(SotC) = 100.0%` on every clean fight), and your 31-point capstone `Unsealed Wrath` leaves a lingering **`Echo of Command [sp=1311703]`** or **`Echo of Righteousness [sp=1311704]`** (~3.5–4.5s) whenever you overwrite one seal with another so both seals proc simultaneously on melee swings, `Holy Strike`, and `Windfury Totem`.

However, your 0.01s cast log reveals **two systematic seal-twisting errors** compared to `#1` Ret Paladins:
1. **You cast `Seal of Righteousness`, sit in it for 4–15 seconds, and press `Judgement` *before* swapping back to `Seal of Command`:**
   - Look at your **F4 Well of Sorrow** 0.01s sequence:
     - `0:16.37 Seal of Righteousness -> 0:17.82 Consecration -> 0:18.90 Judgement (JoR!) -> 0:20.33 Seal of Command` (`3.96s` in SoR)
     - `0:32.25 Seal of Righteousness -> 0:34.83 Holy Strike -> 0:34.96 Judgement (JoR!) -> 0:37.79 Seal of Command` (`5.54s` in SoR)
     - `0:49.42 Seal of Righteousness -> 0:50.95 Judgement (JoR!) -> 0:53.98 Seal of Command` (`4.56s` in SoR)
     - `1:04.76 Seal of Righteousness -> 1:05.97 Holy Strike -> 1:06.96 Judgement (JoR!) -> 1:10.56 Seal of Command` (`5.80s` in SoR)
   - Worse, on **F26 Chillhowl**, you sat in `Seal of Righteousness` for **`69.2s` (`42.32%` of the entire fight!)** — including `0:12.93 -> 0:23.83` (`10.90s`), `0:38.35 -> 0:54.29` (`15.94s`), and `1:32.31 -> 1:47.23` (`14.92s`) — dropping `Seal of Command` uptime to `54.87%` and splitting your damaging Judgements `6 JoC : 6 JoR`.
   - **Why `#1` Rets avoid `Judgement of Righteousness`:** Across all seven `12/8/31` Rank `#1` parses, top Rets fired **`73` `Judgement of Command` vs. only `16` `Judgement of Righteousness` (`82.0% JoC`)**, whereas you fired **`82` `JoC` hits vs. `40` `JoR` hits (`67.2% JoC`)**. `Judgement of Command [sp=20966]` rolls melee/physical crit (`26.7%–47.8%` crit on top parses; `#1` Sonya *Varna Vyn* crit `47.8%` of his 23 `JoC` casts for `1,014.5` avg vs `0%` crit and `682.0` avg on `JoR`!), while `Judgement of Righteousness [sp=20286]` rolls base spell crit (`0%` crit for you on Well, Amethrax, Del'lynar, and Torment!).
2. **You under-twist on longer fights (`2.0 CPM` SoR on Sonya vs `#1` Varna Vyn's `3.7 CPM`):**
   - Look at `#1` Well *Geléhallon Qt* (`98.3s`): he cast `Seal of Righteousness` **9 times**, kept it active for a total of only **`20.6s` (`2.29s` average per cast!)**, and immediately overwrote it back into `Seal of Command` — triggering `Echo of Righteousness` 9 times (`22.4s` bonus echo) while still firing **`10 JoC : 2 JoR`**.
   - On **F41 Sonya (`272.2s`)**, you only twisted `Seal of Righteousness` **9 times (`2.0 CPM`)**, whereas `#1` *Varna Vyn* (`258.0s`) twisted `SoR -> SoC` **16 times (`3.7 CPM`)**, landing **45 `Seal of Command` hits (`49.0k` dmg)** and **23 `JoC` hits (`23.3k` dmg)** to your **28 `SoC` hits (`31.7k`)** and **15 `JoC` hits (`12.9k`)**.
   - **The Exact Fix:** Treat `Seal of Righteousness` strictly as a **1-GCD (`1.5s–2.5s`) bridge** *between* Judgements: fire `Judgement` while in `Seal of Command` (locking in `Judgement of Command`), tap `Seal of Righteousness` (`Echo of Command` stays active), and swap right back to `Seal of Command` on your next free GCD (`Echo of Righteousness` stays active for ~4s while you are already back in `Seal of Command` before your next 8.0s `Judgement` comes up).

---

### Tip 2: Reclaim `81.0 Seconds` of Darkness Downtime on Sonya Darkhallow (`71.33%` Active vs. Rogue `94.58%` & Progress Paladin `92.91%`)
You parsed an **82 (`530.9 DPS`)** on **F41 Sonya Darkhallow** despite doing **zero actions for `81.01 seconds`** across her three `Enveloping Shadows` -> `Deepening Shadows` (`22.0s` darkness + `Traps of Night` + 3x `Shadow Barrage`) phases:
- **Darkness Phase 1 (`0:41.03 -> 1:04.90` = `23.87s` with 0 casts/swings):** `Deepening Shadows` ran `0:42.32–1:04.32`; `Shadow Barrage #3` finished at `1:01.07`.
- **Darkness Phase 2 (`1:41.43 -> 2:10.51` = `29.08s` with 0 casts/swings):** You got `Mark of the Raven` at `1:42.73` (`Guardian Effigy` LoS check), `Deepening Shadows` ran `1:45.50–2:07.50` (`Shadow Barrage #3` ended `2:04.28`), and you still didn't reconnect until `2:10.51` (`3.0s` after darkness ended).
- **Darkness Phase 3 (`2:45.26 -> 3:13.32` = `28.06s` with 0 casts/swings):** You disengaged **4.65s early** when `Enveloping Shadows` began casting (`2:46.23`), and stayed off boss until `3:13.32`.
- **Avatar Transition Gap (`3:19.38 -> 3:25.13` = `5.75s`):** Put up `Seal of the Crusader` at `3:19.38` (`2.79s` after `Avatar of Vengeance` spawned at `3:16.59`) and waited `5.75s` before landing `Judgement` at `3:25.13`.

**Proof Sonya Is Hittable During `Deepening Shadows`:** In your *own* raid, Subtlety Rogue `Mega Pìnt` maintained **`94.58%` active time** and Enhancement Shaman `Mass Totems` maintained **`88.44%` active time** on the exact same pull; in `#1` speed-clear guild *Progress*'s log (`3` `Enveloping Shadows` phases), their Paladin `Goesting Judge` maintained **`92.91%` active time** and Fury Warrior `Shindig Ww` hit **`99.16%`**; and Rank `#1` Ret *Varna Vyn* (`258.0s`) landed **63 2H melee swings** (vs your `53` in a 14s *longer* fight) and popped **`Divine Shield` for `1.5s`** (immediately cancelling it) to power straight through `Traps of Night` / `Mark of the Raven` without dropping melee contact. Staying on Sonya with `Pursuit of Justice` (+15% speed) + a `1.5s` `Divine Shield` clear during darkness recovers **~55–65 seconds of uptime (~`+190–220 DPS`, jumping `530.9` straight past `730+ DPS` into Top-5 territory)**.

---

### Tip 3: Shave `26.3 Seconds` of Non-Immunity Dead Air & Stop Casting Into `Immune` on Del'lynar Songwood (`74.33%` Active on a 95 Parse!)
Del'lynar's two `Inexorable Advance` phases (`0:47.64–0:57.85` and `1:49.69–1:59.95`, `10.2s` each) and final `Time Stop` stun (`2:29.83–2:39.43`, `9.6s`) create `30.0s` of unavoidable boss immunity/stun (`#1` *Heam Xz* killed Del'lynar in `1:49.7`, skipping the second `Inexorable Advance` at `1:49.69` entirely!). Even accounting for those `30.0s`, your 0.01s cast log exposes **four fixable leaks** that separated your `543.3 DPS` (95 parse) from a 99:
1. **Late Re-Engagement After Both `Inexorable Advance` Phases (`9.14s` lost):** Your dead zones ran `0:48.19 -> 1:02.94` (**`14.75s`**) and `1:49.78 -> 2:04.54` (**`14.76s`**) — meaning after the final `Inexorable Advance` wave ended at `0:57.85` and `1:59.95`, it took you **`4.55s` and `4.59s`** to fire even a 10-yard `Judgement`. Pre-position behind Del'lynar's landing spot with `Pursuit of Justice` during the final wave so `Judgement + Holy Strike` land at `0:58.0` and `2:00.1`.
2. **Three Unforced Mid-Phase Gaps While Del'lynar Was 100% Vulnerable (`17.21s` lost):**
   - `0:30.50 (Judgement) -> 0:36.54 (Holy Strike)` = **`6.04s` gap** after `0:26.98 Runic Tempest`.
   - `1:06.72 (SoC proc) -> 1:12.95 (Holy Strike)` = **`6.23s` gap** during pure tank-and-spank (`Judgement` came off CD at `1:10.94` and sat unused for `3.73s` until `1:14.67`!).
   - `1:17.73 (SoR) -> 1:22.67 (Judgement)` = **`4.94s` gap** before `Arcane Orb #3` even finished casting (`1:25.19`).
3. **Dumping `Consecration` (`0:48.19`) Into `Inexorable Advance` Immunity:** You cast `Consecration` `0.55s` *after* `Inexorable Advance` started at `0:47.64`, resulting in **`12 Immune` ticks** (`25.64%` miss/immune rate on Consecration).
4. **Popping `Damage Sigmoid` (`0:41.70`) 6 Seconds Before Immunity:** You activated your `Adaptive Combat Assistant` trinket (`15s` buff) at `0:41.70`, losing `9.7s` of its duration into the `0:47.64` immunity phase (`uptime = 5.3s`). Pop it on pull (`0:02`) so all 15 seconds land on a vulnerable boss and its cooldown resets for the sub-20% `Hammer of Wrath` execute burn!

---

### Tip 4: Unpack the Chillhowl `45` Parse — `Deepscar Seer` WCL Exclusion, `83.8s` Missing `Judgement of the Crusader`, and an Uncancelled `12.0s` `Divine Shield`
Chillhowl (`F26`, `471.6 DPS`, 45 parse) was your only healthy sub-79 parse of the entire raid, caused by four compounding issues:
1. **First `40.3 Seconds` Excluded by Warcraft Logs (`F25 -> F26` Add Pull):** The raid engaged `Deepscar Seer` `2.6s` before pulling Chillhowl (`149,293` add HP). From `0:05.74` to `0:39.82`, **100% of your single-target casts** (`5 Judgements`, `3 Holy Strikes`, `2 Hammers of Wrath`, `1 Hammer of Justice`, plus ~36s of Melee/Windfury/Seals) targeted `Deepscar Seer` — **0% of which counts on WCL's Chillhowl damage meter** (compare *Progress* F22: `0` `Deepscar Seer` HP in boss combat). During your actual `121.5s` on Chillhowl (`0:42.05–2:43.6`), you averaged **`635.0 DPS` on-boss**.
2. **You Left Chillhowl Without `Judgement of the Crusader [sp=20303]` for the First `83.8 Seconds` (`48.78%` Uptime!):** Across all 8 bosses, *you* were the Paladin applying `Judgement of the Crusader` while `Eg Bert` maintained `Judgement of Wisdom`. Because `Deepscar Seer` ate your opener, **Chillhowl had ZERO `Judgement of the Crusader` (+Holy damage taken) until you finally cast `1:19.63 Seal of the Crusader -> 1:23.78 Judgement`** (`163.6s - 83.8s = 79.8s` exact debuff uptime!). *(You made the exact same target-swap oversight on **F10 Khalith**: you judged Crusader onto `Broodweaver Arrax` at `0:01.06`, swapped to `Khalith` at `1:09.15`, and attacked Khalith for **`64.8s` without `Judgement of the Crusader`** until `2:12.84 -> 2:13.94`!)* Always re-apply `Seal of the Crusader -> Judgement` on your **very first GCD** when switching to a primary boss!
3. **Riding Out the Full `12.0s` `Divine Shield` (`0:47.16 -> 0:59.16`):** At `0:47.16`, you popped `Divine Shield [sp=1020]` to immune `Blizzard` / `Stalagmite Upheaval` (`3 Immune` hits) — a smart defensive press — **but you left `Divine Shield` active for all `12.0 seconds` (`uptime=12.0s`)**, eating its severe melee attack-speed penalty (and a `4.37s` cast gap `0:47.16->0:51.53`, dropping your Crusader `Holy Strength` proc uptime to a raid-low **`18.35%`**!). Cancel `Divine Shield` (`1.0–1.5s` uptime, like `#1` Sonya *Varna Vyn*'s `1.5s` bubble) the instant the lethal hit passes.
4. **An `11.63s` Mid-Fight Dead Zone (`1:32.31 -> 1:43.94`):** Right after casting `Seal of Righteousness` at `1:32.31`, you went `11.63s` without a single cast or melee proc (and opened `5.74s` late on pull `0:00.00 -> 0:05.74`). When dodging `Blizzard` / `Stalagmite Upheaval`, still fire 10-yard `Judgement` on cooldown (`1:39.78`).

---

### Tip 5: Survive Khalith's `Coiled Gallows` (`2:56.87` Death) & Unlock Zero-Cast Paladin Saves (`Divine Shield`, `BoP`, `Freedom`, `Lay on Hands`)
On **F10 Khalith (`51` parse, `469.5 DPS`)**, you were actually dealing **`707.2 DPS`** (`106,080` damage in `150.0s`) up until your final cast at `2:29.93` — on pace for an **85–90 parse** — before a chain of four melee `Coiled Gallows` captures wiped out half the raid:
- **Exact `0.01s` Death Forensics:**
  - At `2:31.65`, Khalith began her **1.00-second `Fixate [sp=1308207]` cast**, completing it on you at `2:32.65`. Because you were standing directly on top of Khalith in melee range trying to cleave `Vro Vro`'s cocoon (`2:28.20 Holy Strike->Coiled Gallows | 2:29.93 Judgement->Coiled Gallows`), `Fixate` lasted only **`0.21 seconds`** before Khalith caught you at `2:32.86` and wrapped you in `Coiled Gallows [sp=1308194]` (`2:36.85`).
  - With all four melee (`Vro Vro @ 2:24.69`, `Mass Totems @ 2:30.78`, `Claude Pal @ 2:36.85`, `Mega Pìnt @ 2:42.94`) cocooned inside an 18-second window, nobody remained to kill the ~`11.6k` HP cocoons. `Coiled Gallows [sp=1292098]` drained **`471 HP/sec`** of unlogged environmental damage for 20 seconds; when `Broodweaver Arrax`'s `Ruinous Blight` hit you for `1,730` at `2:56.43` (dropping you to `4 / 6,226 HP`), two HoT ticks brought you to `351 HP` at `2:56.77` and the next `471` drain tick killed you at **`2:56.87`**.
- **Three High-Impact Paladin Plays That Save F10 (and F27):**
  1. **Pre-Move on the `1.0s` `Fixate` Cast Bar + Pop Unused `Divine Shield`:** Your `Divine Shield [sp=1020]` was **100% off cooldown** on Khalith. Step out with `2/2 Pursuit of Justice` (+15% run speed) whenever Khalith begins casting `Fixate`, and if `Fixate` targets you in melee (`2:32.65`), **hit `Divine Shield` immediately** before `Coiled Gallows` wraps you — shedding `Fixate`, immuning `Ruinous Blight` (`12.7k` damage taken), and giving you `49.1` extra seconds of combat (`+~34.7k` damage).
  2. **Keep Helping Cleanse `Ruinous Blight` Past Wave 1:** You cleansed 4 teammates on Wave 1 (`0:23.53–0:27.87`), then cast **0 `Cleanse` for the next `2:09`** across 4 more Blight waves (`143.2k` raid damage, `54.5%` of total damage taken), forcing main tank `Eg Bert` to spend **18 GCDs Cleansing** while tanking `Dreadful Pierce`. Toss 1–2 priority Cleanses per wave (`#1` Khalith Ret *Jimos Ret* also cast 4 Cleanses in `1:59`!).
  3. **Use `Blessing of Protection`, `Blessing of Freedom`, & `Lay on Hands` (`0` Casts Across All 42 Fights):** Once tank `Eg Bert` died at `3:21.93` on Khalith, `Broodweaver Arrax` ran loose and melee-killed `Dis Enchanting` (`3:25.56`, `4,874` hit), Priest `Maes Tro` (`3:29.56`, `3,384` + `77`), and Druid `Jet Lagg` (`3:37.51`, three `2,419` hits). Had you survived via `Divine Shield`, one **`Blessing of Protection`** on `Maes Tro` or `Jet Lagg` (or **`Lay on Hands`** on `Eg Bert` before `3:21.93`, or on Warrior tank `Dingyy Il` during trash pull **F27 Vor'danaar Huntress** where he bled out over `12.12s` with `0` heals received!) saves multiple lives. Likewise, **`Blessing of Freedom`** breaks slows/roots on yourself or melee (`Chillhowl` Blizzard/Snowdrift, `Tangleclaw` Crushing Waters) to preserve melee uptime.

---

### Tip 6: Fix Raid-Wide Paladin Aura Coordination — `0%` Raid-Wide `Retribution Aura` Coverage on Tangleclaw & Post-Death Aura Dropouts
Death buff-removal logs (`F10`, `F27`, `F34`) prove two critical Forever-server facts: **(a) Paladin Auras are 10-man raid-wide**, and **(b) your aura assignment was inverted and broke after your F10 death**:
- On F4–F10, Prot Paladin `Eg Bert` ran `Retribution Aura [sp=10301]` while you ran `Devotion Aura [sp=10293]`.
- When you died on F10 Khalith (`2:56.87`), **your active aura turned off**. Across the entire 1h21m raid, you only cast `Devotion Aura` **1 time** (`ALL_REPORT_CAST_COUNTS_BY_SPELL_ID: Devotion Aura=1`) and cast **0 `Retribution Aura` / `Shadow Resistance Aura` / `Frost Resistance Aura`**.
- **Consequence #1 (Elder Tangleclaw F21):** When `Eg Bert` switched to `Devotion Aura` for Tangleclaw's Raging Rumblers, raid-wide `Retribution Aura` dropped out (you only logged 2 stray reflect hits for `85` total damage, whereas `#1` Tangleclaw Paladin *Aa Oo* dealt **`3,080` damage / `25.5 DPS` [38 hits]** from `Retribution Aura` alone against the Rumblers!). **As the Retribution Paladin (`5/5 Improved Seals` / `5/5 Champion of the Light`), `Retribution Aura` should permanently belong to YOU** so tank aura swaps never drop it!
- **Consequence #2 (Final Wing — `Del'lynar`, `Torment`, `Sonya`):** `Devotion Aura` was completely absent on the final 3 bosses (`0%`), and neither Paladin turned on **`Shadow Resistance Aura [sp=19896]`** on `Torment of the Sayaad` (`Passion Nova` Shadow AoE — `#1` *Slight Bb* swapped to `Shadow Resistance Aura` for `44.7%` of Torment!) or `Sonya Darkhallow` (`232k+` raid Shadow damage taken across `Deepening Shadows`, `Shadow Strike`, `Mark of the Raven`, and `Shadow Sphere`!). Have `Eg Bert` flex `Devotion` / `Shadow Resistance` / `Frost Resistance` while you lock in 100% `Retribution Aura`.

---

### Tip 7: Stand Behind Stationary Bosses — `10 Parries` & `5 Blocks` on Well of Sorrow Cost `~75 DPS` (`79` -> `92+` Parse)
Compare your **F4 Well of Sorrow** hit table against Rank `#1` *Geléhallon Qt* on the exact same boss:
- **Claude Pal (Front Arc):** `7` Melee Parries + `2` Melee Dodges (`9/46 = 19.57%` avoidance!) + `2` Melee Blocks, `2` Windfury Parries (`12.50%`) + `1` Windfury Block, `1` Holy Strike Parry (`8.33%`) + `1` Holy Strike Block, and `3` `Seal of Command` Dodges + `1` Block = **`10 Parried attacks` and `5 Blocked hits`**!
- **Rank `#1` *Geléhallon Qt* (Rear Arc):** `39/39` Melee (`0%` miss/dodge/parry/block), `10/10` Holy Strike, `17/17` Windfury, `29/29` Seal of Command = **`0 Parries, 0 Dodges, 0 Blocks`!**
- Those 10 parried attacks alone erased `7 * 602.6 (Melee) + 2 * 730.5 (WF) + 1 * 847.5 (HS) + ~3,000 (lost SoC/SoR/Crusader/Destiny proc opportunities)` = **`~9,500` damage (`~75 DPS`)** on a 127.7s fight — the difference between `786.8 DPS` (79 parse) and **`~862 DPS` (~92+ parse)** from positioning alone! Check rear-arc positioning on `Well of Sorrow`, `Amethrax` (`1` Melee Parry + `2` Blocks), and `Sonya` (`2` Holy Strike Parries) at all times.

---

### Tip 8: Abuse `Exorcism` (15s CD, 30yd) & `Holy Wrath` (60s CD AoE) on `Torment of the Sayaad` & Undead/Demon Trash — and Stop Cleaving Charmed Teammates
Paladins have an unfair kit advantage against **Demons and Undead** in Barrow Deeps that you barely tapped:
1. **Torment of the Sayaad (`Darlissa` & `Ravus` = Demons!):**
   - **Zero `Exorcism` for the First `53.09 Seconds`:** In a `133.9s` fight (9 possible casts on a 15s CD), you only cast `Exorcism [sp=10314]` **4 times** (`0:53.09`, `1:21.37`, `1:36.38`, `2:04.80`), leaving 5 casts on the table! Every `Exorcism` averaged **`1,217.0` damage** (`1,091` hit / `1,595` crit — hitting **nearly twice as hard per cast as `Holy Strike` [`626.5`]** and **more than twice `Consecration` [`592.7`]**!), and its 30-yard range lets you fire it while dodging `Out With a Bang` / `Passion Nova`.
   - **Zero `Holy Wrath` on Two Stacked Demons:** Rank `#1` *Slight Bb* (`75.9s`) cast **4 `Exorcisms` (`3.2 CPM`) + 1 `Holy Wrath [sp=10318]` (`1,755` instant 2-target Demon AoE damage)** in almost half your fight time!
   - **Friendly-Fire Target Discipline on Charmed Allies:** While your `0:29.13 Hammer of Justice -> Jet Lagg` was clutch, you also dumped **4 `Judgements` and 2 `Holy Strikes`** directly into mind-controlled teammates (`0:34.66 J->Mass Totems`, `1:06.77 J + 1:07.69 HS->Mega Pìnt`, `1:14.77 J->Dis Enchanting`, `1:47.27 J + 1:47.83 HS->Mass Totems`), dealing **`7,428` friendly-fire damage** (`4,602` to `Dis Enchanting`, `1,797` to `Jet Lagg`, plus `Mega Pìnt` & `Mass Totems` — None of which counts toward boss parse damage!). Keep your offensive target locked on `Darlissa`/`Ravus` and use mouseover/target-swap *only* for `Hammer of Justice`, `Repentance`, or `Cleanse`!
2. **Undead & Demon Trash (`29:13` of Trash Combat):**
   - Across 34 trash pulls containing `Hungering Felhound`, `Fel Pollutant`, `Forlorn Sentinel`, `Spectral Wildkin`, `Doomed Naturalist`, and `Phantom Druid`, you cast **`Holy Wrath` only 2 times** — and those 2 casts averaged a massive **`4,165.0` damage per cast (`8,330` total across 10 hits)**! Pressing `Holy Wrath` once per Undead/Demon pack (`8–10x/raid`) and `Exorcism` on CD (`7` casts -> `35+` casts) adds **`+50,000–65,000` free trash damage** and shaves minutes off clear speed.

---

### Tip 9: Track `Adaptive Combat Assistant` (`Damage Sigmoid`) — Completely Forgotten on 3 Bosses & Under-Used on Sonya
You wore `Adaptive Combat Assistant` (`id=272437`, on-use `Damage Sigmoid [sp=1291097]`, `15s` buff) for all 42 fights, yet pressed it on **only 5 of 8 bosses — and cleanly on only 2**:
- **F18 Amethrax (`2:11`):** **`0` casts** (unused).
- **F21 Elder Tangleclaw (`2:28`, 95 parse):** **`0` casts** (unused).
- **F26 Chillhowl (`2:44`):** **`0` casts** (unused).
- **F34 Del'lynar (`2:39`):** Cast at `0:41.70`, clipped `5.94s` later by `Inexorable Advance` immunity (`3.29%` uptime).
- **F10 Khalith (`2:56` alive):** Cast once at `0:16.27` (`1.92%` uptime); never pressed again two minutes later.
- **F41 Sonya (`4:32`):** Cast **only once** on pull (`0:02.52`), missing a second activation synced with your `2:20.54 Major Spellblasting Potion` or `3:25 Avatar of Vengeance` burn!
- **Alternative Trinket Upgrade:** Notice **19 out of 40 Top-5 Ret Paladins** run **`Blackhand's Breadth [id=13965]`** (compared to `11/40` running `Adaptive Combat Assistant`), because on Forever server `Blackhand's Breadth` provides passive `+2% Crit` **plus** an active `20s` `Blackhand's Breadth [sp=1318944]` combat window! Either bind `Adaptive Combat Assistant` into your opener + 2-minute burst (`Major Spellblasting Potion`) on every boss, or pair `Heart of Wyrmthalak` (`30/40` Top-5 usage) with `Blackhand's Breadth` (`19/40`).

---

### Tip 10: Adopt the `#1` Ret Hybrid Consumable, `Shadow Oil`, & Gear/Enchant Package (`+90–130 DPS` Upside)
Your flask/elixir foundation is already strong, which makes the exact delta between your bag setup and the Zone 3003 Rank `#1` Rets crystal clear:

| Slot / Category | Claude Pal (`GDajkbXBRAv4wfgd`) | Zone 3003 `#1` Retribution Standard | Exact Gain & Dossier Proof |
|---|---|---|---|
| **AP Consumable** | `Winterfall Firewater` (**`0%` on F34, F37, F41!**) | `Winterfall Firewater` (`100%` all 8 bosses) or `Juju Might` (+40 AP) | Refresh your 20m Firewater before Del'lynar! Cost you `+35 AP` across the entire final 3 bosses. |
| **Agility / Crit Elixir** | `Elixir of Greater Agility` (`+25 Agi`) | **`Elixir of the Mongoose` (`+25 Agi, +2% Crit`)** | Used by **7/7 `12/8/31` `#1` Rets**. `+2%` physical crit boosts Melee, Holy Strike, WF, SoC, JoC & Vengeance! |
| **Strength Buffs** | `Elixir of the Grizzly` | `Elixir of Giants` (`+25 Str`) **+ `Juju Power` (`+30 Str`)** | `#1` *Heam Xz* & `#1` *Slight Bb* stack `Juju Power [16323]` *with* `Winterfall Firewater [17038]`. |
| **Bonus Proc Food** | `Well Fed` only (`0` Chili procs) | **`Well Fed` + `Dragonbreath Chili [sp=15851]`** *(stacks!)* | Used by **7/8 `#1` Rets** alongside `Well Fed`! Scales with your Spell Power (`4,111` dmg / **`34.4 DPS`** for `#1` *Jimos Ret*). |
| **Weapon Temp Buff** | `Elemental Sharpening Stone` (`+2% Crit`, `18/40` Top-5) | **`Shadow Oil [temp=25]`** (`15/40` Top-5, **3/8 `#1` Rets**) + `Shadow/Fire Power Elixirs` | Procs `Shadow Bolt [sp=350026]` scaling with Supreme Power + CoE (`3,909` dmg / **`32.7 DPS`** on `#1` Khalith!). `#1` *Heam Xz* adds `Elixir of Firepower` + `Elixir of Shadow Power`! |
| **Combat & Pre-Pull Potions** | `Major Spellblasting Potion` on **3/8 bosses only** (`F4, F18, F41`) | **`Major Spellblasting Potion` on 8/8 bosses** + **2m Pre-Pull Slaying Potions** | `#1` Torment *Slight Bb* pre-popped **`Potion of Demon Slaying [11406]`** (`+265 AP` vs Demons, 5m) 2m pre-pull *plus* `Major Spellblasting` mid-fight! Do the same with `Potion of Elemental Purging` (already used on trash!) before Elemental bosses. |
| **Explosives** | `0` Sappers / Dynamite / Grenades | **`Goblin Sapper Charge` + `Dense Dynamite` / `Holy Hand Grenade`** | Used by **6/8 `#1` Rets** (scales with Spell Power/Crit on Forever: `27–85 DPS` on multi-target bosses like Khalith & Tangleclaw). |
| **Enchants & Gear Upgrades** | `Destiny` (`16/40` Top-5!), `Soulforge` 5pc, **Unenchanted Shoulders**, `+1% Haste` Gloves | Add **Shoulder Enchant** (`+5 Res` / AP), test **`+10 Str [8207]`** (`15/40`) or **`+20 Holy Dmg [7646]`** (`9/40`) Gloves | `Destiny` (`33–48%` uptime on `+200 Str`) is still top-tier (`#1` on Well, Del'lynar & Torment all used `Destiny`!); next upgrades are `Abysswalker Greathammer` / `Hexcalibur` / `Strataspike`, `Mark of Fordring`, `Channeler's Ring`, and `Justice` (T1 Ret) **2-Piece Haste Bonus `[sp=1300951]`**. |

---

## 4. Quick Pre-Raid Checklist for Next Reset
1. **Claim `Retribution Aura` permanently** (re-toggle immediately after any death); let Prot Paladin `Eg Bert` flex `Devotion` / `Shadow Resistance` (`Torment`, `Sonya`) / `Frost Resistance` (`Chillhowl`).
2. **Enforce the 1-GCD `SoR -> SoC` twist rule:** Never leave `Seal of Righteousness` up for more than `1.5–2.5s`, and fire `85%+` of your damaging Judgements as **`Judgement of Command`**.
3. **Re-apply `Seal of the Crusader -> Judgement` immediately** whenever switching from an opener add (`Deepscar Seer`, `Broodweaver Arrax`) onto the main boss (`Chillhowl`, `Khalith`).
4. **Stay glued to Sonya during `Deepening Shadows`** (use `Pursuit of Justice` + a `1.5s` cancelled `Divine Shield` through `Traps of Night`) and pre-kite Khalith's `1.0s` `Fixate` cast bar (with `Divine Shield` ready as an emergency Fixate/Gallows breaker).
5. **Spam `Exorcism` on its 15s CD from `0:00` + `Holy Wrath` on `Torment of the Sayaad`** and every Undead/Demon trash pack, while keeping your primary target off charmed teammates.
6. **Upgrade consumables:** Refresh `Winterfall Firewater` for the final wing, swap `Greater Agility` -> `Elixir of the Mongoose`, eat `Dragonbreath Chili` on top of `Well Fed`, press `Adaptive Combat Assistant` + `Major Spellblasting Potion` on **every** boss, and pre-pop `Potion of Demon Slaying` 2 minutes before `Torment of the Sayaad`.
