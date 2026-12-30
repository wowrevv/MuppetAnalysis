# Archdruid Bam — Feral & Guardian Druid Hyjal Summit Review

**Verdict:** You have genuine **94–99 Cat DPS hands (99 Battalion, 98 Priestess, 96 Sylvestris, 94 Decay, 80.6 avg parse, 0 deaths in 52m 32s)**, #1–#3 trash carry output (553.1 DPS), a **98.2% Bear GCD metronome on Council**, and a raid-saving 3.84s-reaction Rebirth on our MT during Nythus. Four self-inflicted wounds dragged your average down: bringing **0/41/10 Bear talents in Cat gear to F46 Wild King** (36 Claws, 22 parse, -344 DPS vs. F44), casting **0 Rips on F27 Stillwind** (-85–95 DPS), pressing **Blackhand's Breadth only 1/10 bosses + leaving Dreampiercer unenchanted across F24–F46**, and running under-hit **8/33/10 (8.94% Miss+Dodge)** with desynced openers/pots.

## Priority Fixes

1. **Stop dual-speccing 0/41/10 Bear talents in Cat gear on F46 Wild King (+300–350 DPS / 22 → 90+ Parse):** **Proof:** Spending 74.6% of F46 in Cat gear with 0/41/10 Bear talents (1.2% Hyjal Guardian meta!) stripped Shredding Attacks 3/3 (60-Energy Shred), Genesis 5/5, Nature's Majesty 2/2, Nature's Reach 2/2, and 2 ranks of Furor—forcing 36 Claws (`sp=9850`, 760 avg) vs 3 Shreds (`sp=9830`), breaking Idol of Primal Attraction (`item=278969`), spiking Miss+Dodge (80% Maul, 33.3% Primal Bite, 12.6% Melee), and crashing to 567.9 DPS (-344.3 vs own identical-gear F44; -417.6 vs #1 Guardian Mo Pawz 985.5 in 9/32/10). **Fix:** Stay in 9/32/10 Cat-Weave OT on F46, shift Dire Bear + Barkskin (`sp=22812`) + Frenzied Regen (`sp=22842`) only for Dire Laceration (`sp=1269603`) taunts, and request Fear Ward (`sp=6346`) before P3 Wild Form (`02:14.00`, 10s Dreadful Screech `sp=1269585` at `02:14.75`).
2. **Move 1 point to 9/32/10 (2/2 Nature's Reach) until gear clears 6.0% Hit (+25–40 Boss DPS):** **Proof:** Across your 11 8/33/10 Cat bosses, 1,691/1,857 hits logged 8.94% combined Miss+Dodge (Melee 8.78%, Shred 7.95%, Rake 10.45%, Bite 15.79%) vs the 6.50% Dodge-only floor (~2.4% raw miss!), directly causing 1.00s opener miss-retries on F1, F14, F20, F24, F27, and F36. **Fix:** Shift 1 point from Rend and Tear (`sp=1223246`, 5→4, only -3% melee ability dmg) into Nature's Reach (`sp=16819`, 1→2, +2% Melee & Spell Hit—60.8% / 158/260 of Hyjal Top-20 Ferals!) until looting Vest of the Lightless Sky / Godhunter Grips / Gloomrunner's Ring / Cloak of the Unerring.
3. **Standardize Cat openers (-0.01s Dash, pre-Prowl Ravage, synced burst) and stop clipping Faerie Fire (+35–55 Boss DPS):** **Proof:** You had Dash (`sp=9821`) up on only 4/12 Cat pulls (stealth-crawling 2.35–3.80s on F9/F30/F46, 6.09s idle F24), cast post-pull Prowl (`00:00.43`) into 0-dmg Pounce (`sp=9827`, `00:02.32`) on F1, opened Rake out of Prowl on F46 (`00:02.65`), delayed Elune's Light (`sp=1259799`) past `00:08` on 7/13 bosses (losing a 2nd cast on F24 `02:23.41`, F43 `00:31.60`, F46 `00:14.99`), and clipped 40s Faerie Fire (`sp=9907`) every 14–22s (0 Omen of Clarity procs since Oct-15 hotfix!). **Fix:** Pop `-00:00.01 Dash` + `Prowl → Ravage → Rake → Elune + Mighty Rage Pot` by `00:03` (optional -15s..-5s humanoid Clearcasting `sp=16870` fish = +9.3–15.2 sim DPS), refresh FF ONLY at <=2s, and have Balance Miz Xx or Resto Jet Lagg tag `00:00` FF (FF & CoR don't stack and our raid runs 0% CoR—never delay to `F7 00:15.24`!).
4. **Never skip Rip on ST bosses (F27 +85–95 DPS) and pool >=65 Energy for Predatory Discipline Bites (+25–35 DPS):** **Proof:** On F27 Stillwind you cast 0 Rips (`sp=9896`, your 2,682.0 avg/cast at 30 Energy) and 13 Ferocious Bites (`sp=22829`, 1,438.6 avg/cast at 35 Energy, throwing away +1,032 dmg/finisher!), while mid-fight Bites averaged 1.7–2.5k vs #1 Java's 3.1k. **Fix:** Hold 75–85% Rip uptime on every >15s boss (dynamic AP, zero snapshotting; AP coeff caps at 4 CP, so cast 4-CP Rip if <72 Energy), and pool >=65 Energy (>=60 at 5 CP, >=45 w/ Clearcasting) with Rip >=4.0s left before firing Predatory Discipline (`sp=1328613`) Bites.
5. **Put Blackhand's Breadth on a 20.0s raid stagger (1/10 → 10/10 uses) (+20–35 Raid/Self DPS):** **Proof:** You wore Blackhand's Breadth (`item=13965`/`sp=1318944`, +5% crit mark, 20s) on 10 bosses and pressed it ONCE (`F44 02:37.61`), while raid uptime sat at just 19.2–33.8% on F1, F9, F20, F24, and F46. **Fix:** Because `[sp=1318944]` is a shared single-instance enemy debuff (overlaps overwrite!), claim a fixed 20.0s stagger slot (`0:02→0:22→0:42`) with raid melee/hunters and press it every boss.
6. **Enchant Dreampiercer (+9 Weapon Damage) and both Shoulders immediately (+15–25 Boss DPS):** **Proof:** After looting ilvl 70 Dreampiercer (`item=278202`) off Bandalar, you left its permanent enchant slot BLANK across all 8 final bosses (F24–F46), left Feralheart Epaulets & Grovekeeper Spaulders unenchanted, and ran +3 Stats (`ench=928`) Chest / +60 Armor (`ench=884`) Bear Cloak. **Fix:** Carry spare Enchant 2H Weapon - Superior Impact (`sp=20030`/`ench=1896`, +9 Weapon Dmg—adds +9 flat paw dmg / +18 Shred base, beats Crusader by +14 sim DPS and +25 Agi; keep Dense Sharpening Stone `item=12404`/`ench=1643` stacked w/ WF!), apply Argent Dawn mantles (`ench=2486`/`ench=2483`/`ench=2488`) to Shoulders, +4 Stats (`ench=1891`) to Chest, and +70 Armor (`ench=1889`) to Bear Cloak (plus +8 Stam `ench=1507` on Bear Helm).
7. **Upgrade to Mighty Rage Potion (+145.2 AP) + Elixir of Minor Force + Boss Explosives and stop skipping Tea (+50–85 Boss DPS):** **Proof:** Major Frenzy (`sp=1251940`, +80 AP) trailed Mighty Rage Potion (`item=13442`/`sp=17528`, +60 Str × 2.42 w/ 5/5 HotW + Kings = +145.2 AP / 20s, usable in Cat!), you skipped pots on F7/F36/F43, skipped Thistle Tea (`sp=9512`) on F9/F41/F46, ran Elixir of Minor Force (`sp=1245249`, +1 paw dmg) on only 21.6% of F36 (0% on 12 bosses), dropped Dragonbreath Chili (`sp=15851`) on 5 bosses (F7/F9/F36/F43/F44), and threw 0 Goblin Sappers (`sp=13241`, usable in Form!) / SAF-T Dynamite (`sp=1269282`) / Scorpok (`sp=10669`) / R.O.I.D.S. (`sp=10667`). **Fix:** Pop Mighty Rage Potion synced with Elune + Tea every pull (pre-pot 5m Beast Slaying `sp=1252559` +180 AP at `-01:45` on Gloomlurker/Sylvestris!), drink Minor Force + Juju Might (`sp=16329`, +40 AP) + Scorpok + 13/13 Chili, and weave Sapper + SAF-T Dynamite (never stun bombs!).
8. **Tighten Shifting Power (158/207), sync F44 into Dreamless Waking, and stop mid-pull elixir unshifts (+40–65 Boss DPS):** **Proof:** You missed 49 Shifting Powers (`sp=1322605`, 8.0s CD = 1,960 Energy / ~47 Shreds; F24 15/26, F46 11/21, F41 11/17, F9 15/19), saved 0 CDs for F44 Dreamless Waking (`sp=1270648`, `01:25.84–01:35.84`, +100% dmg—pressing a 325-dmg front Claw at `01:27.98`!), pulled F36 with 0 food (-22 Agi) before refreshing Mongoose (`00:21.68`) + Firewater (`00:25.07`) mid-fight (breaking Cat Form until `00:25.41`, crashing Rip to 40.1%), and ate +20 Stam tank food (`sp=1248406`) on Cat DPS F41 (-22 Agi). **Fix:** Press Shifting Power on CD at <=53 Energy, check >10m buff timers & Agi food (`sp=1248420`) pre-pull, align F44 Tea + Breadth + Mighty Rage inside `01:25.84–01:35.84`, and stay glued to Mass Totems for WF (crashed to 16.7 F41 / 25.6 F44 / 32.0 F36 vs 83.2 F14).
9. **Upgrade F43 Council Guardian spec (9/32/10), -10s Enrage, Swipe cleave & tank defensives (+150–250 Tank DPS + EHP):** **Proof:** Running 0/41/10 on F43 burned points on unused Shifting Power (0 casts) while losing +4% Crit & +4% Melee/Growl Hit (12.7% Maul / 12.1% Primal Bite miss), skipped -10s Enrage (`sp=5229`, 1st Maul waited until `00:10.85`), 0:00 Feral Charge (`sp=16979`), Greater Stoneshield (`sp=17540`), Oil of Immolation (`sp=11350`), Chili (54.8 DPS on #1 Spyder!), Sapper (68.2 DPS), Barkskin, and Frenzied Regen (while MT Dingyy Il died at `03:26.87`!), over-cast Lacerate (`sp=1235827`, 68 vs 53 Swipes `sp=9908` on 2.75 targets), and left Demo Roar (`sp=9898`) at 38.0% (1m59s gap `00:47.38–02:46.97`). **Fix:** Run #1 Spyder's 9/32/10 Bear, pre-cast `-00:10.00 Enrage` + Stoneshield + `00:00` Charge, spam Swipe once 5-stack Lacerate is up on 3+ mobs, lift Maul (71.7%→85%+) & Demo Roar (100%), press Barkskin/FR, and bring Chili + Sapper + Oil of Immolation.
10. **Cut F24 non-healing dead air and F22/trash AFK gaps (+40–60 F24 / +50 Trash DPS):** **Proof:** Outside your heroic 12.41s Healing Touch window on F24 (`01:53.38–02:05.79`), you bled 6.09s on pull, 26.98s across four non-heal gaps, and waited 35s to Rebirth Claude Pal (`00:59.38→01:34.27`); on trash you had a 35.88s stall on F22 Snow Giant (`01:51.46–02:27.34`), pulled F28 (`00:08.19 Cat Form`) & F40 (`00:06.94`) late/unshifted, and posted 4 zero-DPS pulls (F15 Travel Form `00:01.56`, F29, F33, F35 Pearl of Elune `sp=1262321` `00:03.78`). **Fix:** Enter every pull in Cat Form, Rebirth dead DPS inside 5s, tag short fish packs, and hunt top Slot-2 swaps: Battle Chicken (`item=10725`), Flamebreak Talisman (`item=280071`), Wild God's Favor (`item=278487`), Golden Banana (`item=270226`), and Behemoth Bones (`item=280065` for Barrow Deeps).

## What You Nailed

- **Legitimate 94–99 Cat Ceiling & Mid-Fight Bite Weaving:** Posted 99 Battalion (852.8 DPS, 89.6% of #1, 0 stalls >4.2s), 98 Priestess (975.6 DPS, #2 raid, 0.02s tail), 96 Sylvestris (94.5% Rake / 79.2% Rip, A- opener), 94 Decay (9/9 SP, 0 stalls), and 91 Gloomlurker—already weaving mid-fight Predatory Discipline Bites.
- **0 Deaths & Clutch Raid-Saving Hybrid Utility:** Zero deaths across 52m 32s (18 raid deaths total), instant 3.84s-reaction Rebirth (`sp=20748`, `00:40.04–00:42.05`) + Regrowth (`sp=9858`) + MotW (`sp=9885`) on MT Dingyy Il on F44, 98 heal parse on F24 (9,967 across 4 zero-overheal HTs + Rebirth + Innervate `sp=29166`), 2 clean Innervates to Arabella (`F24 01:36.38`, `F46 03:11.32`), 1 F9 Prismatic Aegis dispel (`sp=16908`), and 0 cancelled casts all raid.
- **98.2% Bear GCD Metronome on Council & #1–#3 Trash Carry:** Delivered 165/168 Bear GCDs (243 casts, 99.34% active, 96.5% Lacerate, 0.09s tail, 1 gap in 4m12s) on F43, and finished #1–#3 raid DPS on 20/21 active trash pulls (553.1 DPS; #1 F16 at 752.5 DPS, 185 multi-Rakes, 7 Hurricanes `sp=17402`).
- **100% Flask Discipline & 90% Forever-Literate Gear Sheet:** 13/13 Flask of Natural Aggression (`sp=1293741`), 13/13 Sharpened +8, 100% Mongoose/Juju Power/Firewater + Phalanx (`sp=1250920`, F24–F46) + Gift of Arthas (`sp=11371`, F43–F46) + Rumsey Rum (12/13), 4pc Feralheart (`sp=27784`) + Idol of Primal Attraction + Vilebranch Medallion (`item=270275`) + correct Seal of the Dawn swaps (`item=13209`, F36/F41), and modern Forever enchants (Neck `+5 Agi ench=904`/`+5 Str ench=856`, Gloves `+10 Agi ench=8206`, Wrist `+9 Agi ench=7656`, Cloak `+5 Agi ench=7667`, Bear Boots Speed `+8% ench=8737` & Wild Leather Kit `ench=8719`).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **874.7** | 89 | 1,233.7 | 95.7% | Post-pull Prowl→0-dmg Pounce, 2× Claw, Shred `00:10.59`, 0 Breadth |
| **F7** | Ancient of Decay | 1:13.7 | **871.1** | 94 | 1,254.2 | 96.4% | 9/9 SP, 0 stalls >4.2s; 0 Pot, 0 Chili, 0 Breadth, FF `00:15.24` |
| **F9** | Time-Lost Battalion | 2:29.3 | **852.8** | 99 | 951.8 | 98.1% | **Peak parse** (89.6% of #1, 0 stalls); skipped Tea, Chili, Breadth |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **892.9** | 96 | 1,133.3 | 98.3% | Best opener (A-) & bleeds (94.5% Rake / 79.2% Rip, 83.2 WF); 0 Breadth |
| **F20** | Priestess of the Eclipse | 1:35.7 | **975.6** | 98 | 1,243.2 | 97.1% | **#2 raid** (0.02s tail); late Tea `00:32.27` missed Elune; 0 Breadth |
| **F24** | Restoration of Ala'ro | 3:44.1 | **559.3** | 77 | 897.2 | 79.5% | **98 heal parse** (4× HT, Rebirth, Inn); 6.09s pull, Elune `02:23`, 27s dead |
| **F27** | Tracker Stillwind | 2:10.9 | **763.1** | 81 | 1,122.6 | 97.8% | **0 Rip casts** (13 Bites @ 1,439 avg = -85–95 DPS); 14× Freezing Trap |
| **F30** | Old Gloomlurker | 2:03.2 | **820.5** | 91 | 1,199.6 | 96.2% | 0 mid stalls; 3.80s Dash-less stealth crawl, 3.13s tail, bare Dreampiercer |
| **F36** | Gharalis the Abyssal | 1:29.7 | **631.2** | 67 | 1,039.7 | 84.4% | 0 food (-22 Agi), 0 pot, mid-pull Mongoose/Firewater unshift; 8s fear |
| **F41** | Kathris the Haunted | 2:13.8 | **603.2** | 80 | 1,117.5 | 98.1% | Stam tank food (-22 Agi), 11/17 SP, 6 Claws, 0 Tea, 16.7 WF DPS |
| **F43** | Council of Thorns *(Bear)* | 4:11.9 | **466.6** | 78 | 1,241.3* | 99.3% | **98.2% Bear GCD** (1 gap); 0 Enrage/Stoneshield/Barkskin/FR, 38% Demo |
| **F44** | Nythus the Dreambound | 3:42.2 | **912.2** | 76 | 1,362.2 | 99.4% | Heroic 3.84s MT Rebirth & ONLY Breadth; 0 CDs in Dreamless Waking |
| **F46** | The Wild King *(0/41/10!)* | 3:40.1 | **567.9** | 22 | 1,215.4† | 98.6% | **Spec catastrophe:** 0/41/10 Bear in Cat gear → 36 Claws / 3 Shreds |
| **BOSS** | **All 13 Bosses** | **33:00** | **721.5** | **80.6** | — | **94.8%** | **0 deaths, 17.5 HPS, 158/207 SP, 1/10 Breadth, 8.94% Miss+Dodge** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **553.1** | — | — | **82.4%** | **#1–#3 on 20/21 active pulls (185 Rakes, 7 Hurr); 4 AFK, 35.9s F22 stall** |

*\*F43 #1 Guardian Spyder Xyz (1,241.3; #1 Feral Bro Bear 1,122.1). †F46 #1 Feral Java Pspspspsps (1,215.4; #1 Guardian Mo Pawz 985.5 in 9/32/10 Cat-Weave).*

## Opener & Prep Checklist

**Sim APL Cat Opener (`feralcat/adaptive.apl.siml`, Poised `sp=1328827` -10 Energy on GCD #1):** Optional -15s..-5s humanoid Clearcasting (`sp=16870`) fish → `-00:01.00 Prowl` (drop Prowl if >10 yd sprint without Dash!) → `-00:00.01 Dash → 00:00.50 Ravage → 00:01.50 Rake → 00:02.00 Elune's Light + Mighty Rage Potion + staggered Breadth → 00:02.50 Shifting Power → Shred to 5 CP (4 CP if <72 E) → 00:05.50 Rip` → Thistle Tea inside Elune → pooled >=65 E Ferocious Bite → `00:10.50 SP #2`. *Bear Opener (`feralbear/adaptive.apl.siml`):* `-00:10.00 Enrage → -00:00.15 Maul + Stoneshield → 00:00.00 Feral Charge → FF/Demo → Primal Bite + Elune + Sapper → 5× Lacerate → Swipe cleave`.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:00.43` Prowl (2.32s Pounce!) | Elune 7.17s · Frenzy 11.14s · Tea 13.36s | D- | Post-pull Prowl→0-dmg Pounce, 2× Claw, Shred `00:10.59`, desynced Pot |
| **F7** Decay | `00:01.87` Ravage | Elune 4.55s · Tea 17.48s · **0 Pot** | B- | Crisp Ravage→Rake→SP→Rip; FF delayed to `00:15.24`; 0 Pot; late Tea |
| **F9** Battalion | `00:02.35` Ravage | Elune 8.82s · Frenzy 10.91s · **0 Tea** | B | Clean core + `00:15.09` FB; no Dash crawl; late Elune/Pot; 0 Tea |
| **F14** Sylvestris | `00:02.04` Ravage | **Elune 4.56s + Tea 8.56s** · Frenzy 11.77s | A- | **Best Cat opener:** Dash + synced Elune/Tea; Rip miss retry (`00:07.04`/`00:08.04`) |
| **F20** Priestess | `00:01.83` Ravage | **Elune 3.62s + Frenzy 5.90s** · Tea 32.27s | B+ | Fast 2.4k Ravage crit & Elune+Pot sync; Rip retry; Tea missed Elune |
| **F24** Ala'ro | **`00:06.09`** FF | **Elune `02:23.41` · Tea `02:30.00` · 0 Pot** | F | 6.09s opener nap, Rip retry, holding Elune deleted 2nd 3m cast |
| **F27** Stillwind | `00:01.47` FF | Elune 8.09s · Frenzy 9.18s · Tea 18.85s | D | Fast FF derailed at `00:09.55` by firing Bite instead of Rip (0-Rip fight!) |
| **F30** Gloomlurker | **`00:03.80`** Ravage | Frenzy 12.17s · Elune 12.65s · Tea 14.99s | C | 3.80s Dash-less stealth crawl pushed Rip `00:10.80` & CDs past 12s |
| **F36** Gharalis | `00:01.76` FF | Elune 8.53s · Tea 14.74s · **0 Pot** | D- | No food/pot, 1.90s pause, Rake retry, **mid-opener elixir unshift (`00:21.68`)** |
| **F41** Kathris | `00:02.18` Ravage | Elune 12.35s · Frenzy 15.51s · **0 Tea** | C- | Stam food (-22 Agi); 5.78s gap (`00:08.61–00:14.39`); late CDs; 0 Tea |
| **F43** Council *(Bear)* | `00:00.57` FF | Elune 31.60s · ACA 51.36s · **0 Enrage/Stone** | C | No -10s Enrage (1st Maul `00:10.85`), no Charge (3.50s walk), missed 2nd Elune |
| **F44** Nythus | **`00:01.26`** Ravage | Elune 6.95s/`03:07` · Pot 11.53s/`03:04` · Tea 20.28s | B | Fastest Ravage; 4.20s stall (`00:07.33–00:11.53`); 0 CDs saved for Dreamless |
| **F46** Wild King *(Bear!)* | `00:02.65` **Rake!** | Elune 14.99s · Frenzy 20.95s · **0 Tea** | F- | Pre-Prowled then pressed Rake, 60-E Shred, 4 Claws in 20s, lost 2nd Elune |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Elixirs** | 100% Natural Aggression, Mongoose, Juju Power, Firewater, Phalanx (F24+) | Add **Elixir of Minor Force** (`sp=1245249`, +1 paw dmg—0% on 12/13 bosses!), **Juju Might** (`sp=16329`), **Scorpok** (`sp=10669`)/R.O.I.D.S. (`sp=10667`); Bear **Stoneshield** (`sp=17540`) + **Oil of Immolation** (`sp=11350`) |
| **Weapon & Imbues** | Bare **Dreampiercer** (`item=278202`, F24–F46) + Dense Sharp +8 (`ench=1643`) | Enchant **Superior Impact +9 Weapon Dmg** (`sp=20030`/`ench=1896` — beats Crusader +14 DPS & +25 Agi!); keep Dense +8 stacked w/ WF |
| **Food & Pots** | +20 Agi (`sp=1248420`, 10/13), 0 food F36, Stam F41; Major Frenzy (`sp=1251940`) | 13/13 **+20 Agi** + **Dragonbreath Chili** (`sp=15851`, dropped on 5 bosses!); swap Frenzy → **Mighty Rage Potion** (`sp=17528`, +145.2 AP!) + `-01:45` **Beast Slaying** (`sp=1252559`) + 12/12 **Thistle Tea** (`sp=9512`) |
| **Explosives** | 0 Sapper, 0 SAF-T Dynamite all raid | Add **Goblin Sapper Charge** (`sp=13241`, usable in Form!) + **SAF-T Clever Dynamite** (`sp=1269282`, 0 Eng); never stun bombs |
| **Swap Trinkets** | Vilebranch Medallion + Seal of Dawn (F36/F41) + Breadth (**1/10 pressed!**) | Press **Blackhand's Breadth** (`sp=1318944`) on 20s raid stagger; hunt **Battle Chicken** (`item=10725`), **Flamebreak** (`item=280071`), **Wild God's Favor** (`item=278487`), **Golden Banana** (`item=270226`), **Behemoth Bones** (`item=280065` Barrow) |
| **Enchants** | Bare Dreampiercer & both Shoulders; Chest +3 Stats; Bear Cloak +60 Armor | Polearm **+9 Wep Dmg** (`ench=1896`), Shoulders **Argent Dawn** (`ench=2486`/`ench=2488`), Chest **+4 Stats** (`ench=1891`), Bear Cloak **+70 Armor** (`ench=1889`) & Helm **+8 Stam** (`ench=1507`) |
| **Talents** | 8/33/10 Cat (under-hit) · **0/41/10 Bear** (1.2% meta — broke F46!) | Swap both Cat & Bear/OT to **9/32/10** (2/2 Nature's Reach `sp=16819` +4% Hit, Genesis 5/5, Nature's Majesty 2/2); return to 8/33/10 only at >=6% gear hit |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (553.1 DPS · #1–#3 on 20/21 Active Pulls · 4 Zero-DPS Pulls)</summary>

593 casts (30.3 CPM, 82.4% active, 82 non-Hurricane mid gaps = 386.3s): 185 multi-target Rakes (197.6k = 30.5%), 175 Shreds (123.0k), 78 Shifting Powers, 7 Hurricanes (51.8k = 8.0%).

| Fight | Trash Pull | Dur | DPS (Rk) | Active | CPM | 1st Cast | Forensic Cause |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 488.2 (#2) | 95.2% | 37.5 | 1.40s | 5 SP, 8 Rake, 14 Shred; max gap 4.01s |
| **F4** | Druid of the Claw | 115.9s | 553.7 (#3) | 98.0% | 32.6 | 0.71s | 25 multi-Rakes; gaps 7.18s, 6.54s, 6.11s |
| **F5** | Druid of the Claw | 25.7s | 717.5 (#3) | 83.2% | 35.0 | 4.19s | 4.19s late opener |
| **F6** | Druid of the Claw | 71.4s | 569.5 (#2) | 95.7% | 26.9 | 1.91s | Double Hurricane (`00:10.46`, `00:20.58`); 9.52s gap (`00:41.13`) |
| **F10** | Huntress | 3.2s | 293.1 (#2) | 62.1% | 18.7 | 0.71s | 3.2s micro-pull |
| **F11** | Blackthorne Sentinel | 39.4s | 671.8 (#2) | 91.6% | 36.6 | 1.52s | Clean pull; 10 Rakes, max gap 4.00s |
| **F12** | Druid of the Claw | 38.9s | 674.3 (#2) | 94.5% | 38.5 | 2.05s | Clean pull; 1 gap (3.6s) |
| **F13** | Druid of the Claw | 56.8s | **753.5 (#2)** | 95.1% | 32.8 | 2.58s | 11 Rakes; 7.54s gap (`00:26.45`) |
| **F15** | Starsong / Sendariel | 11.7s | **0.0** | 0% | 5.2 | 1.56s | Only cast Travel Form (`sp=783`, `00:01.56`) |
| **F16** | Starsong / Sendariel | 17.1s | **752.5 (#1)** | 87.9% | 42.0 | 0.56s | **#1 raid DPS**, 42.0 CPM |
| **F17** | Blackthorne Sentinel | 28.9s | 570.6 (#2) | 91.8% | 31.2 | 2.07s | Barkskin + Hurricane (`00:16.04`) + 8 Rakes, 0 gaps |
| **F18** | Ancient Protector | 30.4s | 577.4 (#2) | 78.0% | 31.6 | 3.66s | Feral Charge (`00:05.86`); max gap 4.32s |
| **F19** | Elder Frostsaber | 83.8s | 565.7 (#2) | 83.7% | 25.8 | 3.12s | Hurricane (`00:15.27`), 9.08s gap (`00:29.71`), 6.81s tail |
| **F22** | Snow Giant | 159.4s | 487.6 (#2) | **61.8%** | 27.5 | 2.01s | **35.88s stall (`01:51.46→02:27.34`)** + 10.20s + 9.13s gaps |
| **F23** | Stone Giant | 44.6s | 665.5 (#3) | 95.2% | 36.3 | 0.22s | Instant 0.22s opener; 3.99s tail |
| **F25** | Blackthorne Ranger | 34.5s | 530.7 (#2) | 82.4% | 31.3 | 1.22s | Clutch Bear Growl peel (`00:03.76`), 6.16s before Cat Form |
| **F26** | Snow Giant | 16.7s | 691.1 (#3) | 84.9% | 36.0 | 0.56s | 2 gaps (8.6s) |
| **F28** | Starsong / Sendariel | 111.9s | 461.7 (#4) | 81.0% | 26.3 | **8.19s** | Pulled out of Cat (`00:08.19 Cat Form`); 11.36s & 7.14s gaps |
| **F29** | Gloomlurker (pack) | 8.7s | **0.0** | 0% | 0.0 | — | Zero casts |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0% | 0.0 | — | Zero casts (Jet Lagg died here) |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0% | 11.9 | 3.78s | Only cast Pearl of Elune (`sp=1262321`, `00:03.78`) |
| **F37** | Ancient Protector | 95.7s | 504.5 (#3) | 95.0% | 29.5 | 2.78s | Hurricane (`00:15.40`); 7 gaps (9.09s @ `00:28.09`) |
| **F38** | Stone Giant | 26.2s | 636.7 (#2) | 89.4% | 41.2 | 1.07s | 41.2 CPM, 2 minor gaps |
| **F39** | Druid of the Claw | 52.8s | 646.9 (#2) | 93.2% | 34.1 | 1.85s | 10 Rakes; 5 gaps (5.69s @ `00:20.98`) |
| **F40** | Druid of the Claw | 33.9s | 581.0 (#3) | 78.6% | 26.5 | **6.94s** | 6.94s late opener, 8 Rakes → Hurricane (`00:15.98`) |

</details>

<details>
<summary>Boss GCD Cadence, Shifting Power Drift & Cooldown Matrix (All 13 Bosses)</summary>

Zero cancelled casts (0) across all 38 fights. Cat base GCD = 1.00s (Energy-gated: 2.5–4.0s pooling is normal; gaps >4.5s are true stalls); Bear base GCD = 1.50s. Total boss gaps >2.5s = 655.59s (174.39s across 28 true >4.5s stalls).

| Fight | GCD (CPM) | >2.5s (>4.5s) | SP (Act/Th) | Rake / Rip / FF | CDs / Pots / Tea | Breadth | Worst Gaps & Verified Cause |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: | :--- |
| **F1** | 72 (37.1) | 49.8s (14.9s) | 13/15 (+0.8s) | 87 / 72 / 95% | Elune 7.17s · Pot 11.14s · Tea 13.36s | 0 | 4.86s, 4.67s, 5.36s (Entangling Roots `sp=1250381` + drift) |
| **F7** | 47 (38.2) | 25.4s (**0.0s**) | **9/9** (+0.3s) | 91 / 64 / **79%** | Elune 4.55s · Tea 17.48s · **0 Pot** | 0 | Max 4.13s; 1st FF delayed to `00:15.24` (20.7% of fight!) |
| **F9** | 93 (37.4) | 45.2s (**0.0s**) | 15/19 (+2.0s) | 80 / 48 / 89% | Elune 8.82s · Pot 10.91s · **0 Tea** | 0 | Max 4.03s; multi-target swaps cut Rip & 4 SPs; 1 Dispel |
| **F14** | 92 (37.2) | 36.6s (4.6s) | 16/19 (+1.0s) | **95 / 79** / 93% | Elune 4.56s · Tea 8.56s · Pot 11.77s | 0 | Only 1 stall (4.55s @ `02:19.49` Stormwraith swap) |
| **F20** | 59 (37.0) | 29.7s (15.0s) | 10/12 (+1.7s) | 91 / 75 / 91% | Elune 3.62s · Pot 5.90s · Tea 32.27s | 0 | 4.94s, 5.47s, 4.56s Collapsing Star (`sp=1271414`); 0.02s tail |
| **F24** | 112 (30.0) | 96.9s (52.6s) | **15/26** (+6.8s) | 63 / 38 / **100%** | Rebirth `01:36` · Inn `01:36` · Elune `02:23` | 0 | 6.09s pull + 26.98s non-heal dead air outside 12.41s 4× HT |
| **F27** | 79 (36.2) | 38.9s (10.1s) | 13/16 (+2.0s) | 91 / **0%** / 87% | Elune 8.09s · Pot 9.18s · Tea 18.85s | 0 | **0 Rips / 13 Bites**; 5.35s & 4.72s Freezing Trap (14× / 30s) |
| **F30** | 74 (36.0) | 46.2s (**0.0s**) | 13/15 (+0.9s) | 90 / 58 / 94% | Pot 12.17s · Elune 12.65s · Tea 14.99s | 0 | 3.80s Dash-less crawl + 3.13s tail; 0 mid stalls >4.5s |
| **F36** | 48 (32.1) | 34.5s (12.2s) | 8/11 (+1.5s) | 79 / **40%** / 98% | Elune 8.53s · Tea 14.74s · **0 Pot** | — | Mid-fight Mongoose (`00:21.68`)+Firewater (`00:25.07`) unshift; 8s tail fear |
| **F41** | 65 (29.1) | 69.5s (32.3s) | **11/17** (+4.7s) | 79 / 63 / 92% | Elune 12.35s · Pot 15.51s · **0 Tea** | — | 5.78s opener stall; 10.8s/8.2s/8.4s Soul Tether phases; 6 Claws |
| **F43** | **165** (39.3) | **3.5s (0.0s)** | Bear (PB 33/41) | Lac 97 / Demo 38% | Elune 31.60s · ACA 51.36s · **0 Stone** | — | **98.2% Bear GCD**; only 3.50s walk gap (`00:02.06–00:05.56`) |
| **F44** | 133 (35.9) | 85.9s (10.5s) | 24/27 (+1.4s) | 86 / 70 / **99%** | 2× Elune/Pot · Tea 20.28s · **Rebirth `00:42.05`** | **1** | 4.20s stall, 4.52s MT Rebirth, 5.99s 2nd MT death; 0 CDs in Dreamless |
| **F46** | 114 (31.1) | 93.7s (22.3s) | **11/21** (4.1 P1) | **54 / 54** / 96% | Elune 14.99s · Pot 20.95s · **0 Tea** | 0 | 0/41/10 Bear spec → 36 Claws; 12.67s Dreadful Screech fear (`02:14.75`) |

</details>

<details>
<summary>F46 Spec Blunder + F43 Guardian Audit (vs. #1 Spyder) + F1/F27/F36/F44 Recaps</summary>

#### F46 Wild King Spec Blunder (0/41/10 in Cat Gear) vs. Identical-Gear F44 & #1 Benchmarks

Bam's F24–F46 Cat gear is **14/16 slots identical** to World #1 Feral Java Pspspspsps (only Sorlandris, Godhunter Grips, and +9 Wep Dmg differ):

| Metric | Bam F44 (8/33/10) | Bam F46 (**0/41/10**) | #1 Mo Pawz (9/32/10, 18.5% Bear) | #1 Java (8/33/10 Feral) |
| :--- | :---: | :---: | :---: | :---: |
| **Total DPS (Parse)** | **912.2** (76) | **567.9** (**22**) | **985.5** (#1 Guard) | **1,215.4** (#1 Feral) |
| **Shred / Claw DPS** | 57c (275.7) / 1c (1.5) | **3c (9.3) / 36c (110.5)** | 36c (246.0) / 0c | 53c (361.8) / 0c |
| **Rip / Rake / Bite** | 192.7 / 121.5 / 54.3 | **114.4 / 71.3 / 9.9** | 128.7 / 115.4 / 78.5 | 193.9 / 161.5 / 118.2 |
| **Melee + WF / Bear** | 236.3 + 25.6 / 0 | 159.8 + 35.9 / 53.1 | 219.9 + 84.0 / 54.8 | 261.8 + 88.1 / 0 |
| **SP CPM · Pots/Tea/Sap** | 6.5 · 2× Frenzy, 1 Tea | **3.0 (4.1 P1)** · 1 Frenzy, **0 Tea** | 5.6 · **2× Mighty Rage**, 1 Tea, 1 Sap | 6.8 · **1× Mighty Rage**, 1 Tea, 1 Sap |

#### F43 Council of Thorns Guardian Audit: Bam (466.6) vs. #1 Spyder Xyz (1,241.3)

| Guardian Metric | Bam (0/41/10, 3rd-Tank Mave) | #1 Spyder (9/32/10, MT Treants) | Verdict |
| :--- | :--- | :--- | :--- |
| **Active / GCD / Gaps** | **99.34% / 98.2% Bear GCD / 1 gap** | ~99.5% | Raw Bear GCD metronome was elite |
| **Thorns + Ret Reflect** | 17.1 + 10.7 = 27.8 DPS (ext. Thorns!) | 294.4 + 267.4 = 561.8 DPS | 534 DPS of gap is purely Treant tanking assignment |
| **Maul Coverage / Miss** | 71.7% (71/99, 12.7% miss) | **86.6%** (58/67, 5.2% miss) | 28 un-Mauled swings + 2.5× miss from 0/2 Nature's Reach |
| **Swipe vs. Lacerate** | 53 Swipes (75.6) / **68 Lacerates** (90.7) | **102 Swipes (247.4)** / 3 Lacerates | Over-pressed Lacerate on 2.75-target cleave windows |
| **Demo / Defs / Cons.** | 38% Demo · 0 Bark/FR/Enrage/Stone/Chili/Sap | 100% Demo · 2 Bark, 1 FR, **93.6% Stone, 54.8 Chili, 68.2 Sap, 12 Oil** | ~130+ DPS free consumables + major EHP left in bags |

- **F1 Bandalar vs. #1 Benus Benus (874.7 vs 1,233.7, -359.0):** Opener sabotage (`00:00.43` Prowl → `00:02.32` Pounce, 2× Claw, Shred `00:10.59`, Pot 4s behind Elune); Benus also carried +93 Agi/+7% Crit, Mighty Rage, Scorpok, Juju Might, Battle Chicken (90.9% Squawk + 15.0 DPS), Sapper (41.8), SAF-T (21.5), and Breadth.
- **F27 Zero-Rip Math:** Replacing 7 of 13 F27 Bites (1,438.6 avg) with Rip (~3,000 avg vs 2,682.0 10-boss avg) adds +10.9k–12.5k dmg = **+84–95 DPS (81 → 95+ parse)**.
- **F36 & F44 Receipts:** F36 pulled without food (-22 Agi) and shifted out of Cat at `00:21.68`/`00:25.07` to drink elixirs (`00:25.41` Cat Form, Rip 40.1%); F44 spent 0 CDs inside Dreamless Waking (`01:25.84–01:35.84`, +100% dmg) and pressed a 325-dmg Claw at `01:27.98`.

</details>

<details>
<summary>Talent Tree & Enchant Audit vs. Live #1 Meta (8/33/10 vs. 9/32/10 vs. 0/41/10)</summary>

| Build | Hyjal Top-20 Share | Key Differences | Verdict for Archdruid Bam |
| :--- | :---: | :--- | :--- |
| **9/32/10** (Feral / Bear-OT) | **60.8% Cat / 73.8% Guard** | 2/2 Nature's Reach (+4% Hit), 4/5 Rend & Tear, Genesis 5/5, Nature's Majesty 2/2 | **Switch BOTH Cat & Bear specs here NOW** until gear clears 6.0% Hit (cuts 8.94% → ~6.5% Miss+Dodge & fixes F43/F46!) |
| **8/33/10** (BiS-Hit Cat) | 38.8% Cat / 23.1% Guard | 1/2 Nature's Reach (+2% Hit), 5/5 Rend & Tear (+3% melee ability dmg) | Return to 8/33/10 Cat only once gear reaches >=6.0% Hit |
| **0/41/10** (Pure Bear) | **1.2% Guard (3/260)** | Drops Genesis 5/5, Majesty 2/2, Reach 2/2, Shredding 3/3; takes unused Shifting Power | **Retire permanently** — destroyed F46 (-344 DPS) and starved F43 Hit/Crit |

| Slot & Item | Current | #1 Forever Standard | Impact |
| :--- | :--- | :--- | :--- |
| **Weapon F24–F46** (Dreampiercer) | **NONE** (+ Dense +8) | **Superior Impact +9 Wep Dmg** (`sp=20030`/`ench=1896`) | +9 flat dmg/1.0s paw swing (+18 Shred base); beats Crusader +14 DPS |
| **Shoulders** (Feralheart & Grovekeeper) | **NONE** | **Argent Dawn Mantle** (`ench=2486`/`ench=2483`/`ench=2488`) | Only P1 shoulder enchants (+5 NR/FR/All Res) |
| **Cat Chest** (Timbermaw Tunic) | +3 Stats (`ench=928`) | **Greater Stats +4** (`ench=1891`) | Easy BiS stat upgrade |
| **Bear Cloak / Helm** (Stalwart / Feralheart) | +60 Armor / +100 HP | **+70 Armor** (`ench=1889`, +322 Bear Armor) / **+8 Stam** (`ench=1507`, +158 HP) | Free Bear EHP polish |

</details>
