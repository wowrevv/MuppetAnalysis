# Shadowform Oz — Shadow Priest Hyjal Summit Review

**Verdict:** You cleanly owned our Shadow room, sweeping mirror Sammish Goodtouch **12–0 across shared Shadow bosses (+182.2 DPS / +39.1%)**, posting a **92 Gloomlurker** (even 3.64s late) and **87 Decay** (3.00 Mind Flay ticks/cast), pumping **236.1 VE HPS** on Nythus, and nailing Forever's Elixir of the Mongoose + 4/5 Imp MB setup. Sitting **380–600 DPS below #1 Forever Shadow Priests** (including same-ilvl 62 #1 Jake Pr on Wild King) at **644.1 Boss DPS (64.7 avg)** comes down to fixable execution and gear gaps: a 0/5 CD + 189.8s Baelin blackout on Council (25 parse), 35 clipped Mind Flays (15 `MF→MF` self-mashes), only 2 Inner Focus casts in 93.6m, 5 bare enchants + 0 Hyjal trinket swaps, and a preventable Wild King 1-shot.

## Priority Fixes

1. **End the F43 Council multi-DoT and 0/5 cooldown blackout (25 parse → +350–500 DPS):** **Proof:** You ignored Baelin Ashleaf for 189.8s (`00:04.4→03:14.2`, ~55 missed SW:P ticks ≈ 24.1k dmg), delayed Lady Starsong to `00:33.9`, fired your only pre-cast into Barkskinned Sendariel (`00:01.11`), used 0/5 CDs/pots/VE, cast only 4/14 SW:D (78.8s avg), missed 13% MBs, and stood 98.7s in Astral Weakness (`sp=1289131`)—logging 332.8 SW:P DPS vs. #1 Jroo Xd's 749.8. **Fix:** Roll SW:P (`sp=10894`) on all 4 shared-HP bosses every 24s, funnel MB/MF/SW:D into unshielded Mave/Baelin, pop all CDs on pull + `02:02–03:00`, stay >20 yd from Starsong, and press SW:D every 18s.
2. **Put `/cast [nochanneling:Mind Flay] Mind Flay` on your bar today (+30–40 Boss DPS / +40+ on F36):** **Proof:** Improved Mind Flay 2/2 (`sp=1225139`) ramps 1.00× / 1.20× / 1.44× (Tick 3 = 39.6% of dmg & refreshes Dark Inspiration `sp=1326168`), yet you clipped 35 boss MFs (2.44 t/c)—including 15 `MF→MF` self-mashes at 1.44–1.88s (-72.5% dmg), 3 straight inside your F36 burn (01:04.97→01:06.47→01:07.96 & `01:13.00→01:14.52`), 9 clips on F44, and a 1.84s opener clip on F24 (`00:19.16→00:21.00`). **Fix:** Macro `[nochanneling:Mind Flay]` onto Mind Flay (`sp=18807`) so every channel finishes all 3 ramped ticks (2.90–3.00 t/c like F7).
3. **Cut 434.2s true boss dead-GCD time (21.9%), late pulls, and 10 cancelled Mind Blasts (+65–85 Boss DPS):** **Proof:** Even excluding 572.1s of legitimate 3.0s MF channels, you lost 7m 14s across 13 bosses via avoidable stalls (F43 `01:00.14` +5.98s & `00:38.43` +3.69s, F9 `01:53.89` +4.14s, F44 `00:08.87` +3.48s, F46 `00:59.01` +3.26s), late pulls (F24 +6.86s, F30 +3.64s), and 10 cancelled MBs (F20 `01:08.15`/`01:12.12`, F27 `00:11.06`). **Fix:** Pre-cast MB at -1.5s on every pull and weave instant SW:P/SW:D/DP/PW:S during movement instead of aborting Mind Blasts.
4. **Rebuild your opener & decouple Spellblasting Potion from Weakness Analyzer (+20–30 Boss DPS):** **Proof:** Macroing WA (`sp=1291101`) + Pot (`sp=1251932`) post-MB preserved WA's full 20.0s periodic uptime on 8/12 bosses (smart!), **but** made Pot miss opening MB/SW:P/DP (F1 04.28s, F14 05.73s, F30 06.00s) and drifted F44 Pot #2 (`02:57.10`) past Dreamless Waking (`sp=1270648`), while Eye (`sp=1287840`) sat 0/13 in openers (causing F20 `00:03.01` SW:P resist) and you skipped -120s Elemental Purging (`sp=1252558`, +105 SP) on F7/F30. **Fix:** Pre-pot Elemental Purging at -120s (F7/F30), pre-cast -1.5s MB → `00:00` Spellblasting Pot (+ Eye if worn) → SW:P → DP → SW:D → MB #2 → `WA + Inner Focus → 3-tick MF`, and sync F44 Pot #2 with Dreamless Waking.
5. **Tighten Mind Blast (6.0s), SW:D (18.0s), Devouring Plague (24.0s), and multi-DoT timers (+30–40 Boss DPS):** **Proof:** MB (`sp=10947`) drifted to 8.98s avg (200/268 casts), SW:D (`sp=1309636`) to 24.01s median (72/117—3/13 F24, 4/14 F43, 7/13 F46), DP (`sp=19280`) sagged to 52.4% F24 / 58.5% F43 / 76.3% F46 (vs. #1 Jake Pr's 93.9%), Stormwraith waited 45.3s for SW:P on F14, and 7 SW:Ps were clipped 7.4–19.1s early (F36 `00:02.08→00:21.15`). **Fix:** Lock `MB → 2× full MF` (7.5s cycle), press SW:D on CD when safe from 30% recoil, multi-DoT boss #2 on GCD 2 (F14), and never clip active SW:P early.
6. **Keybind Inner Focus (2 casts vs. mirror's 24!) and pair ONLY with Mind Flay (+15–20 Boss DPS + Mana):** **Proof:** You pressed free 3m Inner Focus (`sp=14751`) twice in 93.6m (F7 `00:19.43`, F36 `01:03.03`)—both on single-hit MB instead of 3-tick ramped MF (`defaults.siml` `strict_sequence`), leaving 15–20 free +25%-crit (200% crit dmg), 0-mana channels unused. **Fix:** Cast `Inner Focus → full 3-tick Mind Flay` on every boss (twice on 3:30+ fights F24/F43/F44/F46); never waste IF on DP, SW:P, or SW:D (0% DBC crit bonus).
7. **Fix Hyjal zone/Undead trinket swaps (0 swaps!) and enchant all 5 bare slots (+50–80 Boss DPS):** **Proof:** You left Eye of the Beast (`item=13968`, unclicked on F20/F24/F36/F41/F43!) on all night while skipping Hyjal's Forest biome Cleansed Vilebranch Icon (`item=270276`, +24 SP/+7 Crit, 74.6% Top-20) and Undead Rune of the Dawn (`item=19812`, +46 SP, 80% F36 / 95% F41 Top-20), left 5 slots bare (Felcloth Hood, Dreadmist Bracers, Arcanoweave Cloak, Felcloth Shoulders, Tome of Shadow Force), and resisted 6.50% of boss MBs (13/200) under Forever's 17.0% zero-miss-floor cap (120 gear Hit after 5/5 Shadow Focus +5%). **Fix:** Run Vilebranch Icon (plus Rune of the Dawn F36/F41, Draconic `item=22268` F44, Chained Essence `item=10455` F1/F43, Old Gloomlurker Eye `item=278419` F7/F30, Wild God's Blessing `item=291869` F14, Rune of Perfection `item=21565` +10 Pierce), enchant Head (`ench=2544`), Wrist (`ench=7665`), Back (`sp=13522`/`ench=1888`), Shoulder (`ench=2486`/`ench=2488`/`item=18173`), and Off-Hand (`ench=7661`/`ench=7659`), and chase Hit + 2.49 EP Pierce + 2H Staff (`ench=7662` +65 SP).
8. **Prevent your F46 Wild King 5,814 Chain Lightning 1-shot (`03:20.36`, +60–70 DPS on F46):** **Proof:** Stepping in to DoT a Wild Spirit (`03:19.09`), bounce-amplified Chain Lightning (`sp=1269904`, ~14s timer) hit for 5,814 (1,010 overkill on 4,804/4,927 HP) while PW:S (`sp=10901`, 952 absorb, usable in Shadowform) sat off CD 22.54s after `02:57.81`, and you skipped Phalanx (`sp=1250920`, +400 HP) + Rumsey (`sp=25804`, +150 HP). **Fix:** Spread 10+ yd at 36-yd Shadow Reach in Wild Form, pop PW:S before every ~14s Chain Lightning (`02:38`/`02:51`/`03:07`/`03:20`), and run Phalanx + Rumsey (6,306 EHP survives with +492 HP).
9. **Fill missing consumables (Cerebral Cortex, Mageblood, Runes, SAF-T Dynamite) and swap dead Silence (+30–50 Boss DPS):** **Proof:** You had 0/13 Cerebral Cortex (`sp=10692`, +25 Int), 0/12 Greater Mageblood (`sp=1250948`) pre-F46, only 2 Demonic Runes (`sp=16666`, forcing a Mana Pot over 2nd Spellblasting on F46), 0 explosives (+60–74 DPS on #1 Bandalar/Council), 0/13 party Headmaster's Charge (`sp=18264`), and Silence 1/1 (`sp=15487`) was cast 0 times in 38 fights. **Fix:** Run Cerebral Cortex + Mageblood + Phalanx + Rumsey + Runes, throw SAF-T Clever Dynamite (`item=260814`, `sp=1269282`, 0 Eng req) on F1/F43, and move Silence → Early Demise 1/2 (`sp=1310076`, #1 Jake Pr) or Mental Strength 3/5 (`sp=18551`, 15/3/33 +9% total Int; note LotP/Moonkin share identical +3% raid-wide crit, and skip melee-only Chili).
10. **Kill 377.1s trash dead time (4 skipped pulls, 13.3k Rain of Arrows DT) and use Shadowform-safe utility (+100+ Trash DPS):** **Proof:** You logged 32.2% true trash dead time (59.1s on F22, 4 skipped pulls F15/F29/F33 mid-pull elixirs/F35, F10 2 cancelled MBs = 0 hits, F23 11.9s & F3 9.7s late), soaked 13,344 Rain of Arrows (`sp=1323243`), and cast 0 Dispels/Fear Wards (Dispel Magic `sp=988`, Abolish Disease `sp=552`, PW:S, and Fear Ward `sp=6346` all work inside Shadowform). **Fix:** Open short mobs with instant SW:P/SW:D, drop DP on dying stacked mobs for Devouring Contagion (`sp=1309950`) cleave, step out of Rain of Arrows, and purge Council Rejuvenation / pre-ward fears (F36/F41/F46).

## What You Nailed

- **Undisputed Same-Raid Shadow Leader (12–0 vs. Mirror):** Swept Sammish Goodtouch on 12/12 shared Shadow bosses by **+182.2 DPS (+39.1%, 68.0 vs. 23.9 avg)** with cleaner Mind Flay discipline (2.43 vs. 2.02 t/c).
- **Upper-Echelon Ceiling Proof (92 Gloomlurker & 87 Decay):** Hit 3.00 MF ticks/cast (36/12, 0 clips, 8.1s true dead) on F7 and 95.6% SW:P / 91.4% DP / 0% MB miss on F30 despite starting 3.64s late.
- **Sharp Forever Consumables & Mechanics Literacy:** Held 100% uptime on Supreme Power (`sp=17628`), Shadow Power (`sp=11474`), Greater Arcane (`sp=17539`), Elixir of the Mongoose (`sp=17538`), Well Fed (`sp=1249520`), and Wizard Oil, plus 4/5 Imp MB, 0 Haste, and 8 Spell Pierce (above the 6 breakpoint).
- **High-Impact Vampiric Embrace Healing & Zero Early DP Clips:** Pumped **95.3 boss HPS (188.6k total)**—including **236.1 HPS on Nythus**, **158.2 on Decay** (95 heal parse), and **133.4 on Kathris** (94)—with 0 early <22s DP recasts and 8/12 full 20.0s WA windows.

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **822.4** | 75 | 1,217.4 | 97.6% | Clean MF (2.93 t/c, 0 clips), 112.9 HPS; late Pot (04.28s), Eye 74s |
| **F7** | Ancient of Decay | 1:13.7 | **739.6** | 87 | 1,065.2 | 96.5% | Flawless 3.00 MF t/c, 158.2 HPS; IF on MB; 0 Purging; 12.5% MB miss |
| **F9** | Time-Lost Battalion | 2:29.3 | **577.8** | 64 | 882.1 | 95.1% | MF fell to 2.16 t/c; 39.3s SW:P drop on Basaltus; 6/9 SW:D |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **757.0** | 80 | 1,004.9 | 98.7% | Strong 2.82 MF t/c; ignored Stormwraith 45.3s; Pot 05.73s late |
| **F20** | Priestess of the Eclipse | 1:35.7 | **625.0** | 77 | 914.3 | 97.3% | Unclicked Eye → `00:03.01` SW:P resist; 2× cancelled MBs; 2.18 MF t/c |
| **F24** | Restoration of Ala'ro | 3:44.1 | **506.6** | 50 | 950.9 | 83.5% | 6.86s late pull (F); 16.59s gap; 3/13 SW:D; 52.4% DP; WA at `02:26.24` |
| **F27** | Tracker Stillwind | 2:10.9 | **605.8** | 57 | 931.0 | 97.9% | Worst MF 2.10 t/c (4 clips); cancelled MB #2 (11.06s); 15.4% MB miss |
| **F30** | Old Gloomlurker | 2:03.2 | **780.0** | 92 | 1,215.2 | 95.7% | Best parse (95.6% SW:P, 91.4% DP, 0% MB miss) despite 3.64s late pull |
| **F36** | Gharalis the Abyssal | 1:29.7 | **575.0** | 47 | 878.5 | 87.9% | 3 straight `MF→MF` self-clips inside IF+Pot burn; no Rune of the Dawn |
| **F41** | Kathris the Haunted | 2:13.8 | **635.7** | 76 | 1,006.8 | 98.8% | Sharpest +0.10s opener, 7/8 SW:D, 133.4 HPS; unclicked Eye over Dawn |
| **F43** | Council of Thorns | 4:11.9 | **619.4** | 25 | 1,218.6 | 99.4% | Ignored Baelin 189.8s; 0/5 CDs/pots/VE; 4/14 SW:D; 98.7s Astral Weakness |
| **F44** | Nythus the Dreambound | 3:42.2 | **705.2** | 63 | 1,019.3 | 98.7% | Best 236.1 VE HPS & 2× Pot; 9 MF clips; Pot #2 missed Dreamless |
| **F46** | The Wild King | 3:40.1 | **581.1** | 48 | 961.7 | 98.5% | Died `03:20.36` (5,814 Chain Lightning, PW:S off CD 22.5s); 9.5% MB miss |
| **BOSS** | **All 13 Bosses** | **33:00** | **644.1** | **64.7** | **1,020.5** | **95.8%** | **1.27M dmg, 95.3 HPS, 1 death, 10 MB cancels, 35 MF clips, 6.5% miss** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **554.7** | — | — | **75.0%** | **4 zero-dmg pulls (F15/29/33/35), 377.1s dead, 13.3k Rain of Arrows DT** |

## Opener & Prep Checklist

**Sim APL Opener (`priest/dps/defaults.siml`):** -120s Pre-pot Elemental Purging (`sp=1252558`, F7/F30) → -3s Headmaster's Charge (`sp=18264`) / Fear Ward (`sp=6346`) → -1.5s pre-cast Mind Blast (`sp=10947`) → `00:00` off-GCD Major Spellblasting Potion (`sp=1251932`) + Eye (if worn) + SW:P (`sp=10894`, multi-DoT 2–4 bosses!) → 01.5s Devouring Plague (`sp=19280`) → 03.0s SW:D (`sp=1309636`) → 04.5s VE (or MF) → 06.0s Mind Blast #2 → 07.5s Weakness Analyzer (`sp=1291101`) + Inner Focus (`sp=14751`) → **2× full 3-tick Mind Flay** → 13.5s Mind Blast #3.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:00.54` B MB | WA+Pot 04.27 (late) · Eye `01:13.95` · 0 IF | B- | No -1.5s pre-cast; Pot missed MB/SW:P/DP; SW:D behind MF; Eye 74s late |
| **F7** Decay | `00:00.58` B MB | WA+Pot 02.52 · IF 19.43 (→MB!) · 0 Purging | B | Missed -120s Elemental Purging (+105 SP); 1.26s lag post-MB; IF on MB not MF |
| **F9** Battalion | `00:00.72` B MB | WA+Pot 03.22 · Eye 55.19 · 0 IF | B- | No pre-cast; Pot missed MB+SW:P; 1.36s stall (11.62→12.98); Eye 55s late |
| **F14** Sylvestris | `00:00.35` B MB | WA+Pot 05.73 (missed 4 casts!) · Eye 59.93 | C | Ignored Stormwraith 45.3s (multi-DoT GCD 2!); Pot 5.73s late; +1.18s post-MF stall |
| **F20** Priestess | `00:00.68` B MB | WA+Pot 02.54 · **0 Eye all fight** · 0 IF | C | Unclicked Eye → `00:03.01` SW:P resist (shoved SW:D to 13.25s); +3.50s Starfall gap |
| **F24** Ala'ro | `00:06.86` B MB | **0 Pot/Eye/IF** · WA held to `02:26.24`! | F | 6.86s AFK pull (7 casts in 20s), 1.84s `MF→MF` self-clip (19.16→21.00), 0 CDs |
| **F27** Stillwind | `00:00.42` B MB | WA+Pot 03.04 · Eye 37.26 · 0 IF | C- | Cancelled MB #2 (11.06s, +3.09s dead); Pot late; VE ahead of SW:D; no pet SW:P |
| **F30** Gloomlurker | `00:03.64` B MB | WA+Pot 06.00 · Eye 28.75 · 0 Purging | C+ | 3.64s late pull, 0 Elemental Purging, late Pot, +1.33s post-MF stall (still parsed 92!) |
| **F36** Gharalis | `00:00.53` B MB | Held WA+Pot to 53.26 · IF `01:03.03` · 0 Eye | D | Only 8 casts in 20s; +3.23s stall (13.39→19.62); clipped SW:P 4.9s early; no Dawn |
| **F41** Kathris | `00:00.10` B MB | WA+Pot 01.79 (tight, 20s WA!) · 0 Eye/IF | B+ | Sharpest pull (0.10s, 0 clips, clean loop); missing pre-cast, IF, & Rune of the Dawn |
| **F43** Council | ~-0.39 B MB | **0 WA / 0 Eye / 0 Pot / 0 IF / 0 VE** | D- | Lone pre-cast went into Sendariel Barkskin; skipped Starsong 33.9s; 0/5 CDs on 4m12s kill |
| **F44** Nythus | `00:00.82` B MB | WA+Pot 02.52 · Eye 31.49 · Pot #2 `02:57.10` | C | +3.48s unexplained stall post-MB (10.37→13.85); VE pre-SW:D; Pot #2 missed Dreamless |
| **F46** Wild King | `00:00.28` B MB | WA+Pot 02.51 (20s WA!) · Eye 58.74 · 0 IF | B | Crisp mechanical pull (0 clips/gaps); no pre-cast, late Pot/Eye (9.5% MB miss), 0 IF |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Core Buffs** | Supreme Power (`sp=17628`) + Shadow Power + Greater Arcane + **Mongoose** (`sp=17538`) + Well Fed (`sp=1249520`) 13/13 | Keep exact core—add **Cerebral Cortex** (`item=8423`, `sp=10692`, +25 Int), **Greater Mageblood** (`sp=1250948`, +20 MP5), **Phalanx** (`sp=1250920`, +400 HP), **Rumsey** (`sp=25804`, +15 Sta), & party **Headmaster's Charge** (`sp=18264`) |
| **Weapon & Imbue** | 1H (+30 SP + Wizard Oil) + bare Tome of Shadow Force | Enchant Off-Hand **Wisdom** (`ench=7661`, +6 Int/+5 Spi) or **Sup Int** (`ench=7659`, +9 Int); chase 2H Staff (Key to the Kingdom `item=228166` / Soulrip Staff `item=278229`) w/ **+65 SP** (`ench=7662`) |
| **Pots & Explosives** | Spellblasting 11/13 (0 on F24/F43) · 2 Demonic Runes · 0 explosives | Pre-pot **Elemental Purging** (`item=250954`, `sp=1252558`, -120s F7/F30), pop **Spellblasting** (`sp=1251932`) at `00:00` + `02:05` (use **Demonic/Dark Runes** for mana!), throw **SAF-T Clever Dynamite** (`item=260814`, `sp=1269282`) / **Sapper** (`sp=13241`) |
| **Swap Trinkets** | Weakness Analyzer + Eye of the Beast (0 swaps, 5× unclicked!) | Run **Cleansed Vilebranch Icon** (`item=270276`, +24 SP/+7 Crit, 74.6% Top-20) in Hyjal; **Rune of the Dawn** (`item=19812`, 80–95% Top-20) F36/F41; **Draconic** (`item=22268`) F44; **Chained Essence** (`item=10455`) F1/F43; **Gloomlurker Eye** (`item=278419`) F7/F30; **Wild God's** (`item=291869`) F14; **Rune of Perfection** (`item=21565`, +10 Pierce) |
| **Enchants** | 5 bare slots (Head, Wrist, Back, Shoulder, OH); Neck +6 SP, Kits on Chest/Hands/Legs/Feet | Head **Focus** (`ench=2544`, +8 SP; upgrade Legs too), Wrist **+16 SP** (`ench=7665`), Back **+10 Shadow Res** (`sp=13522`) / **+5 Res** (`ench=1888`), Shoulder **Mantle +5** (`ench=2486`/2488), OH **Wisdom/Int**, opt Boots **Speed +8%** (`ench=8737`) |
| **Hit & Spell Pierce** | 8 Spell Pierce (past 6 breakpoint!) · 6.50% boss MB miss | Push **120 gear Hit** (110 Dwarf) for 17.0% zero-miss cap (2pc T1 `sp=1300955`) + stack 2.49 EP Pierce (Decayer's Drape, Crown of the Hollow Queen, Bracers of the Unmade King, Prism of Duality `item=278304`) |
| **Talents** | 14/3/34 (4/5 Imp MB, 1/1 Silence 0 casts, 2/5 Mental Str) | Keep 4/5 Imp MB; drop dead Silence (`sp=15487`) → **Early Demise 1/2** (`sp=1310076`) or **Mental Strength 3/5** (`sp=18551`, 15/3/33); test 16/0/35 / 14/0/37 on farm |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (554.7 DPS · 377.1s True Dead · 13,344 Rain of Arrows DT)</summary>

429 casts, 8 cancelled Mind Blasts, 8 clipped Mind Flays, 4 zero-damage pulls (F15, F29, F33, F35) + F10 (0 hits), 377.14s (32.2%) channel-adjusted true dead time (618.61s raw >2.5s), and heavy avoidable damage taken: 13,344 Rain of Arrows (`sp=1323243`), 4,952 Starfall (`sp=1300361`), 4,668 Frost Aura (`sp=1284377`), 3,160 Cleave (`sp=19632`), 3,085 Falling.

| Pull | Pack | Dur | DPS | Active | 1st Cast | True Dead | Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 209.2 | 78.9% | **9.7s** | 16.2s (30%) | Nearly 10s late; 16th in raid |
| **F4** | Druid of the Claw | 115.9s | 549.2 | 85.6% | 3.3s | 32.2s (28%) | 1 canc MB, 1 MF clip; 17th in raid |
| **F5** | Druid of the Claw | 25.7s | 714.6 | 78.1% | 3.6s | 7.2s (28%) | Solid burst once engaged |
| **F6** | Druid of the Claw | 71.4s | 553.1 | 69.2% | **5.5s** | 24.1s (34%) | 0 SW:D, 1 canc MB, 0 Silence on Wrath |
| **F10** | Huntress | 3.2s | 228.6 | 46.8% | 1.5s | 3.2s (100%) | **2 cancelled MBs, 0 completed casts** (use SW:P/SW:D!) |
| **F11** | Blackthorne Sentinel | 39.4s | 589.4 | 74.1% | **6.4s** | 14.1s (36%) | 6.4s late, 1 canc MB, 0 SW:D |
| **F12** | Druid of the Claw | 38.9s | 732.0 | 91.1% | 1.1s | 5.4s (14%) | Clean pull |
| **F13** | Druid of the Claw | 56.8s | **777.6** | 74.7% | 0.9s | 15.3s (27%) | Peak trash DPS, crisp 0.9s opener |
| **F15** | Starsong / Elder | 11.7s | **0.0** | 0% | **11.7s** | 11.7s (100%) | AFK / 0 casts |
| **F16** | Starsong / Elder | 17.1s | 546.1 | 76.0% | 2.5s | 3.6s (21%) | Only 1 SW:P on multi-mob pack |
| **F17** | Blackthorne Sentinel | 28.9s | 721.3 | 80.1% | 2.3s | 3.8s (13%) | Clean 6× SW:P multi-DoT |
| **F18** | Ancient Protector | 30.4s | 614.9 | 86.7% | 2.5s | 6.3s (21%) | Solid cadence |
| **F19** | Elder Frostsaber | 83.8s | 713.0 | 68.6% | 2.8s | 26.8s (32%) | Strong 14× SW:P spread, 32% dead |
| **F22** | Snow Giant | 159.4s | **439.7** | 61.3% | 2.3s | **59.1s (37%)** | Nearly 1 full minute dead on longest chain |
| **F23** | Stone Giant | 44.6s | 645.8 | 64.3% | **11.9s** | 15.6s (35%) | 11.9s late to first cast |
| **F25** | Blackthorne Ranger | 34.5s | 530.3 | 72.9% | **6.0s** | 13.6s (39%) | 6.0s late, 1 canc MB; soaked Rain of Arrows |
| **F26** | Snow Giant | 16.7s | 481.0 | 81.0% | 1.0s | **1.2s (7%)** | Cleanest trash cadence |
| **F28** | Starsong / Elder | 111.9s | 507.8 | 75.3% | **4.9s** | 35.5s (32%) | Only 2 DP & 2 SW:D in 112s; 2 MF clips |
| **F29** | Gloomlurker (pack) | 8.7s | **0.0** | 0% | **8.7s** | 8.7s (100%) | AFK / 0 casts |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0% | **5.4s** | 5.4s (100%) | **Mid-combat elixir break** (Greater Arcane + Mageblood) |
| **F35** | Underdusk Frenzy | 5.0s | **0.0** | 0% | **5.0s** | 5.0s (100%) | AFK / 0 casts |
| **F37** | Ancient Protector | 95.7s | 610.8 | 81.3% | 3.6s | 26.8s (28%) | Three 9–10s raw gaps; only 2 SW:D in 96s |
| **F38** | Stone Giant | 26.2s | 694.9 | 88.0% | 1.4s | 3.7s (14%) | Clean short pull |
| **F39** | Druid of the Claw | 52.8s | 520.6 | 93.1% | 1.1s | 22.8s (43%) | Canc MB (`00:18.59`) → 8.69s gap; 0 SW:D |
| **F40** | Druid of the Claw | 33.9s | 769.0 | 79.9% | 3.1s | 9.7s (29%) | Good 6× SW:P spread; 5.5s gap post-VE |

</details>

<details>
<summary>Boss GCD Cadence, Mind Flay Clips, CD Drift & Early SW:P Recasts (All 13 Bosses)</summary>

Channel-adjusted methodology removes legitimate 3.00s Mind Flay channels (572.1s) from 1,006.3s raw >2.5s gaps, isolating **434.2s (21.9%) true boss dead-GCD time**. Boss damage split (1,274,956): SW:P 32.4% (413.3k, 180c/941t), MF 28.9% (367.9k, 248c/604t = 2.44 t/c), MB 19.0% (242.2k, 200c/187h = 6.50% miss), DP 12.2% (156.1k, 73c/505t), SW:D 7.5% (95.4k, 72c/71h). Of 35 boss MF clips: 18 died <2.00s (-72.5% dmg, incl. 15 `MF→MF` self-clips at 1.44–1.88s), 17 died 2.00–2.90s (-39.6%). Early <22s SW:P recasts: 7 resisted re-casts (F20 `00:03.01`, F14, F24, F43 ×3, F44) + 7 genuine clips 7.4–19.1s early (F43 Mave `02:59.71`, F27 `01:39.75`, F41 ×2, F43 Baelin `03:14.22`, F24 Sylandris `00:11.37`, F36 `00:02.08`).

| Fight | MF-Adj Eff (True Dead) | Canc MB | MF Clips (Self) / t/c | MB (6s) | SW:D (18s) | DP / SW:P Up | Major CDs & Worst True Dead Gaps |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | 88.8% (13.2s) | 0 | 0 (0) / 2.93 | 12/16 (8.5s) | 5/7 (26.0s) | 69.5% / 93.4% | WA+Pot 04.28, Eye `01:13.95`, 0 IF; +1.80s (`01:35.75`) |
| **F7** | 89.5% (8.1s) | 0 | 0 (0) / **3.00** | 8/10 (8.0s) | 4/5 (22.1s) | 88.2% / 90.2% | WA+Pot 02.52, IF 19.43→MB, Eye 48.14; cleanest cadence |
| **F9** | 85.4% (26.1s) | 1 | 3 (1) / 2.16 | 15/20 (7.7s) | 6/9 (27.5s) | 84.7% / 85.9% | WA+Pot 03.22, Eye 55.19; +4.14s canc MB (`01:53.89`), +3.48s |
| **F14** | 88.0% (20.7s) | 0 | 1 (1) / 2.82 | 18/20 (7.1s) | 7/9 (23.9s) | 67.1% / 92.9% | WA+Pot 05.73, Eye 59.93; +2.07s (`01:55.19`), +1.92s |
| **F20** | 73.7% (27.1s) | **2** | 1 (0) / 2.18 | 10/13 (7.1s) | 4/6 (22.9s) | 92.9% / 95.6% | WA+Pot 02.54, 0 Eye/IF; +3.97s 2× canc MB (`01:08.15`), +3.50s |
| **F24** | 65.6% (**79.4s**) | **2** | 2 (2) / 2.26 | 18/30 (9.5s) | **3/13** (24.2s) | **52.4%** / 73.7% | WA `02:26.24`, ManaPot `02:57.42`, 0 Pot/Eye/IF; +16.59s (`01:49.40`) |
| **F27** | 84.8% (26.7s) | 1 | 4 (2) / **2.10** | 13/18 (8.8s) | 6/8 (21.4s) | 87.8% / 93.7% | WA+Pot 03.04, Eye 37.26; +5.33s Trap, +4.08s Wind, +3.09s canc MB |
| **F30** | 85.2% (21.2s) | 0 | 3 (1) / 2.50 | 14/17 (7.5s) | 5/7 (26.5s) | **91.4% / 95.6%** | WA+Pot 06.00, Eye 28.75; +3.64s pull, +3.41s (`01:35.64`) |
| **F36** | 71.9% (29.7s) | 1 | 3 (**3**) / 2.18 | 9/12 (7.2s) | 4/5 (24.2s) | 80.3% / 86.8% | WA+Pot 53.26, IF `01:03.03`→MB; +10.62s (8s Wail), +6.32s P2 |
| **F41** | 77.3% (35.5s) | 0 | 3 (1) / 2.38 | 13/18 (9.2s) | 7/8 (20.8s) | 85.2% / 94.5% | WA+Pot 01.79, 0 Eye/IF; +8.13s Soul Rip, +7.36s Tether |
| **F43** | 81.0% (53.9s) | 1 | 4 (2) / 2.47 | 23/34 (9.3s) | **4/14** (78.8s) | **58.5%** / 99.5% | **0/5 CDs**; 2 Runes, ManaPot `01:55.59`; +5.98s (`01:00.14`), +3.69s |
| **F44** | 89.1% (32.8s) | 1 | **9** (2) / 2.32 | 26/30 (7.0s) | 10/13 (22.7s) | 91.7% / 93.1% | WA+Pot 02.52, Eye 31.49, Pot#2 `02:57.10`; +3.48s (`00:08.87`) |
| **F46** | 72.9% (59.9s) | 1 | 2 (0) / 2.50 | 21/30 (7.9s) | **7/13** (29.2s) | **76.3%** / 95.1% | WA+Pot 02.51, Eye 58.74, ManaPot `02:50.58`; +19.54s DEAD (`03:20.36`) |

</details>

<details>
<summary>#1 Benchmark Decomposition, Mirror Diff vs. Sammish Goodtouch, F43 Autopsy & F46 Death Forensics</summary>

#### Same-Raid Mirror (Sammish Goodtouch, 14/3/34, i61 — swapped Holy on F43) & #1 Forever Benchmarks

| Fight / Metric | Shadowform Oz (i62) | Mirror Sammish (i61) | #1 Forever Benchmark | Primary Gap vs. #1 |
| :--- | :---: | :---: | :---: | :--- |
| **F1 Bandalar** | 822.4 (30.4 CPM) | 586.0 (25.2) | **1,217.4** (33.0, Jroo Xd 16/0/35, i63) | SW:P 325.3 vs. 529.6 (85 vs. 131t), MF 222 vs. 302 (3.00 t/c), Engi 0 vs. 74.3 |
| **F43 Council** | 619.4 (26.7 CPM) | *Holy: 433.9 HPS* | **1,218.6** (38.9, Jroo Xd 14/0/37, i63) | SW:P 332.8 vs. 749.8 (240 vs. 356t), 0/5 CDs, 13% vs. 0% MB miss, AoE+Eranikus 0 vs. 106.7 |
| **F46 Wild King** | 581.1 (23.7 CPM) | 423.8 (21.5) | **961.7** (30.9, Jake Pr 14/3/34, **i62!**) | Identical i62: died -19.8s, SW:P 174 vs. 315, MF 151 vs. 281, DP 76% vs. 94%, 9.5% vs. 0% MB miss |
| **All-Raid MF / IF** | **2.43 t/c** · **2 IF** | 2.02 t/c · **24 IF** | **2.86–3.00 t/c · 1–2 IF/boss (on MF)** | Beat mirror 12–0 (+182.2 DPS), but Sammish used 12× more Inner Focuses! |

#### F43 Council Multi-DoT Audit & F46 Wild King Death Receipt (`03:20.36`)

- **F43 Council (25 Parse):** Baelin cast times: `00:04.4`, `03:14.2`, `03:27.7`, `03:58.0` (**189.8s dry** ≈ 55 ticks / 24.1k lost). Starsong waited to `00:33.9` and dropped 22.1s (`00:57.9→01:20.0`). Mave dropped 16.4s (`00:56.4→01:12.8`) and clipped at `02:59.7→03:07.1`. #1 Jroo Xd also added Chained Essence (+47.2 DPS) + 2× Dense Dynamite + Sapper (+106.7 AoE DPS total).
- **F46 Death (`03:20.36`, -19.76s before kill):** Wild Form's Chain Lightning (`sp=1269904`) fired on a clockwork ~14s timer (`02:37.84`, `02:51.19`, `03:06.97`, **`03:20.34`**, `03:34.89`). At `03:19.09` Oz cast SW:P on a Wild Spirit; `03:19.17` Dreamfall (123 → 4,804/4,927 HP); `03:20.35` Chain Lightning bounced off tank Eg Bert for **5,814 Nature (1,010 overkill)**—Fade wouldn't stop a proximity bounce, whereas 10+ yd spread + PW:S (off CD 22.54s since `02:57.81`, 952 absorb) + Phalanx (+400) + Rumsey (+150) gives **6,306 EHP** (vs. #1 Jake Pr's 335 Stam + Phalanx + 2× PW:S at the exact same ilvl 62!).

</details>

<details>
<summary>Talent Tree Comparison vs. Live Top-20 Meta (n=260 Hyjal Parses)</summary>

| Talent | Oz (14/3/34) | #1 Jake Pr (14/3/34, i62) | #1 Jroo Xd (16/0/35 / 14/0/37) | Forever Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Silence** (`sp=15487`) | 1/1 (0 casts!) | **0/1** | **0/1** | 100% dead point across 38 fights — move immediately |
| **Early Demise** (`sp=1310076`) | 0/2 | **1/2** | **2/2** / 0/2 | +15%/30% SW:D execute crit (≤20% HP) × 200% Shadowform crit dmg |
| **Mental Strength** (`sp=18551`) | 2/5 (+6% Int) | 2/5 | **5/5 (+15% Int)** | Forever scales **total Int** → Spell Crit + Mana (15/3/33 = 17.3% Top-20 takes 3/5) |
| **Twilight Focus** (`sp=14913`) | 3/3 | 3/3 | 0/3 | 70% pushback resist (keep for prog; drop for 16/0/35 / 14/0/37 w/ Spirit Tap on farm) |
| **Imp Mind Blast** (`sp=15273`) | **4/5** | **4/5** | **4/5** | Mandatory 4/5 (never 5/5!) = exact 6.0s CD = 2× full MF |
| **Inner Focus** (`sp=14751`) | 1/1 (2× MB) | 1/1 (MF) | 1/1 (MF) | Pair strictly with full 3-tick Mind Flay every 3m |

</details>
