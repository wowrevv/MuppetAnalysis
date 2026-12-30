# Arabella Ivanovic — Holy Priest Hyjal Summit Review

**Verdict:** You posted **0 deaths across 52:32 of live combat**, carried the raid as **#1 dispeller (53 dispels—soloing F1 8/8, F9 18/25, F20 9/12)**, and dropped two filthy **99 parses** (F7 Decay 831.3 HPS; F36 Gharalis 1,095.9 HPS / 42.5% raid share). Your 72.5 avg parse (629.3 Boss HPS vs. 1,062.8 Top-20 median and -94.5 HPS behind mirror Orianna) stems from four self-inflicted leaks: running 17/34/0 without Soul Warding, casting 102 penalized 55%-SP Heal R4s (`sp=6064`) + 0 Flash Heal R7s, 0/13 pre-pulls with 45.4% PoM efficiency (plus 0 Fear Wards), and a F44 Nythus meltdown (0 Pots/Runes, 0 PoH through 30s Unstable Dream, Inner Focus on Fortitude, and MT Dingyy dying by 8 HP).

## Priority Fixes

1. **Respec 17/34/0 → 20/31/0 Soul Warding (+120–200 HPS & death prevention):** **Proof:** 20/31/0 (`sp=402000`) leads live Hyjal Top-20 at 55.8% (11/13 #1s; 85% Kathris, 80% Battalion, 65% Gharalis/Council), and mirror Orianna (20/31/0) beat you by +94.5 HPS across 8 shared bosses with 157 PW:S (`sp=10901`, 188.4k) vs. your 3 casts (6.9k) while we have no Disc Priest claiming Weakened Soul. **Fix:** Run Dark Dawns's General 20/31/0 (Imp. PW:S 3/3 `sp=14748`, Soul Warding 1/1, Mental Agility 3/3 `sp=14520`, Twilight Focus 3/3 `sp=14913`, Divine Fury 5/5 `sp=18530`, Holy Spec 2/5, Litany 1/2 `sp=1317006`—dropping Inner Focus `sp=14751`, since Litany is only 5%/10% in 1.60.1 and Mental Agility 3/3 dwarfs one free spell/3m) or Megsy's Throughput 20/31/0 (dropping Divine Fury for Holy Spec 5/5 + Holy Reach 1/2 + Holy Nova 1/1).
2. **Delete 55%-SP Heal R4 from your bars and swap to Greater Heal R2 (+45–80 HPS):** **Proof:** You completed 102 Heal R4 (`sp=6064`, 71 boss / 31 trash, 122 starts)—including 19 on Ala'ro, 13 on Council, 10 on Bandalar, 8 on Wild King, and openers on 7 bosses (F1/F7/F14/F24/F36/F43/F46)—accidentally mirroring the broken `holy_testing.apl.json` sim bug where MaxLevel 39 strips 45% of your +Healing (4.46 HPM, 462 raw HPS/cast). **Fix:** Replace every Heal R4 with Greater Heal R2 (`sp=10963`, MaxLevel 51, 100% SP share) for +73% higher HPS (798 vs. 462) and +15.7% higher HPM (5.16 vs. 4.46) in the exact same 2.5s cast.
3. **Promote Renew R9 and Flash Heal R7 to primary keys (+90–160 HPS):** **Proof:** You cast Renew R7 (`sp=10927`, MaxLevel 49, 100% SP—valid only for >4m marathons) on 90.5% of Renews (474/524) across 74–150s sprints while still overhealing 44.4% (76.6% Battalion, 60.6% Nythus, 50.6% Wild King), and cast 0 max-rank Flash Heal R7 (`sp=10917`, 47/47 were FH R5 `sp=10915`, losing +350 raw HP and +175 Holy Binding `sp=1328569` self-heal every cast vs. Orianna's 199 FH R7s for 252.2k). **Fix:** Bind Renew R9 (`sp=10929`, 1,302 raw HPS/cast + 18% crits) and Flash Heal R7 (`sp=10917`) as defaults, stop blanketing full-HP frames, and keep Renew R7 strictly for >4m OOM endurance.
4. **Fix 0/13 pre-pulls and hit Prayer of Mending on its 10s CD (+100–130 HPS):** **Proof:** Zero pre-pull casts (`-10s..0s`) across all 13 bosses, 8/13 bosses missed PoM #2 before `00:25`, and you pressed only 93/205 boss PoMs (`sp=1240827`, 45.4%, 2.82 CPM vs. #1s at 5.0–5.8 CPM)—with droughts of 81.71s on F41 (`00:03.67–01:25.38`), 44.8s on F14, and 40.7s/54.5s/72.5s on F44. **Fix:** Pre-cast PoM on MT at `-3.0s` (putting PoM #2 online at `+00:07.0s`) and Renew R9 at `-1.0s` every pull, and fire your 14.93 HPM #1 spell every 10s.
5. **Stop hard-casting 2.48s Greater Heal into fast bursts and fix direct tank triage (5 preventable deaths):** **Proof:** You logged 85 cancels (50 boss / 90.3s, 35 trash / 59.7s)—including 3 straight cancelled GHs on F44 (`00:34.73`, `00:37.02`, `00:38.96` = 6.57s zero healing while Dingyy Il `00:36.20` and Claude Pal `00:40.68` died)—sent only 25.8% (54/209) of direct heals to tanks (0 on F20/F30, 6 on F44—and Renew crits do NOT proc Inspiration `sp=14893` +25% Armor!), dropped 7 straight Renew R7s as Dingyy died by 8 HP (`02:02.01`, Renew landed `-1.78s`), sent 0 heals to Mass Totems (83 overkill `02:21.29`) & Gondor (F20 `01:13.67` 9s Lunar Mark), and cast Renew on Eg Bert (`03:25.88`) while half-HP Dingyy died on F43 (`03:26.87`). **Fix:** On fast rot/spikes (Brambles, Lunar Mark, Wild King P3), drop 2.5s GH for instant PW:S/PoM + 1.5s FH R7 + Divine Grace (`sp=1277378`), and weave direct FH R7/GH R2 onto active tanks to keep Inspiration rolling.
6. **Exploit 40-yd target-party Prayer of Healing R4—especially in Unstable Dream (+80–150 HPS on F43/F44):** **Proof:** Forever PoH R4 (`sp=10961`) targets any raid party within 40 yds and heals party pets uncapped (#1 Megsy 6.29 hits/cast Wild King, #1 Dark Dawns 5.64 Council), yet you capped at 4.97 hits/cast, cast only 2 PoH on F43 (Ori 8 / #1 11), and cast 0 PoH on F44—even through 29.98s of +1000% mana regen + 20% haste Unstable Dream (`sp=1270810`, `00:55.86–01:25.84`), where you rolled 12× Renew R9 into 66.8% OH. **Fix:** Aim PoH R4 at injured Hunter/Warlock pet parties (6–7 hits/cast) and treat Unstable Dream as an all-out PoH R4 + PoM + FH R7 sprint.
7. **Stack Forever's uncapped elixir suite and pop Major Mana Pot + Rune early (+70–100 HPS):** **Proof:** Forever has zero Battle/Guardian elixir cap, yet you ran 0% uptime on Greater Cleric's (`item=250333`, `sp=1250926`, +40 Heal), Greater Mageblood (`item=250341`, `sp=1250948`, +20 MP5), Phalanx (`item=250329`, `sp=1250920`, +400 HP/+500 Armor), Kreeg's (`item=18284`, `sp=22790`, +25 Spi), and Zanza (`sp=10692`/`sp=10693`), and popped only 2 Major Mana Pots (`sp=17531`) + 2 Demonic Runes (`sp=16666`) all raid (vs. Orianna's 9/6; 0 on F44 forced your `01:34.08` R9→R7 collapse). **Fix:** Stack all five alongside Distilled Wisdom (`sp=17627`), Mongoose (`sp=17538`), Sage's Tea (`sp=1249927`), and Lesser Mana Oil (`ench=2625`), and pop Pot + Rune at 65%–70% mana (`~00:45–01:15`) for 2 cycles on 3m+ fights.
8. **Press Serenity Field, Divine Grace, and baseline Fear Ward—and retire Lesser Heal chains & wand openers:** **Proof:** Serenity Field (`item=272439`, `sp=1291103`) sat unused on 8/13 bosses (28.6m & 39.8m droughts, incl. 95%-meta F20); Human Divine Grace (`sp=1277378`, strips Weakened Soul `sp=6788`) sat idle 50m (1 cast all raid, F44 `03:12.52`); trainable Fear Ward (`sp=6346`) had 0 casts on all 3 Fear bosses (F36/F41/F46); IF hit Prayer of Fortitude (`sp=21564`, F44 `02:45.98`) and Ruination (`F14 00:55.14`); and you started 59 Lesser Heal R1 (`sp=2050`, 24 cancels, 3–4 cast chains in AoE on F9/F43) + 90 wand shots (`sp=5019`, 7 + 1 cancel in first 17s of F9/F27/F41). **Fix:** Pre-ward tanks on F36/F41/F46, fire Serenity on opening burst & Divine Grace on <50% double-PW:S rescues, limit LH R1 to a single stuck-PoM nudge, and weave Holy Fire (`sp=15261`) / SW:P (`sp=10894`) / Smite (`sp=10934`) during zero-damage lulls.
9. **Erase ~345s of unforced boss gaps and wake up on trash (4 zero-heal pulls, 444.5s gaps):** **Proof:** F1 opened with 14.29s dead air in 16s (+4.37s pull + 5.43s + 4.49s gaps), F20 froze 9.21s (`00:08.41–00:17.62`), F27 hit 60.9% busy (46.3s gaps), F41 cast 0 instants across two 7.3s Soul Tethers, F43 leaked 60.4s across 17 gaps, and trash had 4 zero-heal pulls (F15, F29, F33 when Jet Lagg died, F35 chugging Mongoose at `00:00.42`) + 84.8s gaps on F22. **Fix:** Pre-roll PoM + PW:S as tanks charge trash and spam instant PW:S/Renew R9/PoM through every movement mechanic.
10. **Enchant bare Head & Shoulders, swap Hyjal Forest trinket, and target 1H Insight + OH (+40–70 HPS):** **Proof:** Head (Bad Hat → ilvl 68 Headdress of Enduring Faith) and Shoulders (Mantle of the Scarlet Crusade) were bare all night; Chest (+3 Stats `ench=928`), Legs (+5 Sta/+40 Armor `ench=8490`), and Boots (+5 Spi `ench=851`) trail Phase 1 BiS; and Royal Seal (`item=18469`) loses its +16 Cavernous Spirit (`sp=1318480`) in Hyjal Summit. **Fix:** Enchant Head/Legs Arcanum of Focus (`ench=2544`, +8 Heal/SP), Shoulders Chromatic/Nature Mantle (`ench=2488`/`ench=2486`), Chest Mystic Rugged (`ench=8492`, +6 SP/+40 Armor), Boots Speed +8% (`ench=8737`, never nerfed +4% `ench=911`); swap Royal Seal for Hyjal Forest Cleansed Vilebranch Icon (`item=270276`, +24 Heal/+0.5% Crit — 4 Hyjal #1s) or Blue Dragon (`item=19288`) on 3m+ fights; and target 1H (Matron's Call `item=278551` / Fang `item=278223`) w/ Insight (`ench=8216`, doubling Serenity to +144 Spi!) + OH (Penelope's Rose `item=15805` / Despair's End `item=278405` / Lei `item=19312`) w/ Excellent Spirit (`ench=7660`, +12 Spi) or Wisdom (`ench=7661`).

## What You Nailed

- **Zero Deaths Across 52:32 of Combat:** Survived 18 raid deaths (including 7 on Nythus while both co-healers fell), posting 0.1 boss DTPS and 0 self-inflicted mistakes.
- **#1 Raid Dispeller (53 Total Dispels):** Cleansed 43 Magic + 10 Disease debuffs (+51% over #2 Jet Lagg's 35 and 10.6× Orianna's 5), virtually soloing Bandalar (8/8), Battalion (18/25), and Priestess (9/12).
- **Dual 99 Ceiling + Elite Ala'ro Efficiency:** Posted 99 on F7 Decay (831.3 HPS, 37.6% share, 0 cancels) and 99 on F36 Gharalis (1,095.9 HPS, 42.5% raid share, 17.95% OH, 7/9 PoM, 0 cancels), plus 95 on F14 (24.35% OH) and 94 on F24 Ala'ro (12.70% OH, +103.2 HPS over Orianna with 0.00s inter-cast chaining).
- **100% Core Pre-Pull Hygiene & Sharp PoM Bounces:** Held 100% uptime on Distilled Wisdom (`sp=17627`), Mongoose (`sp=17538`), Sage's Tea (`sp=1249927`), Inner Fire (`sp=10952`), and Lesser Mana Oil (`ench=2625`) across 13/13 bosses, averaging 3,716 eff/cast on PoM (4.2 bounces, 4.02% OH on F43, 6.57% OH on F36).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | HPS (% Raid) | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **510.7** (25.1%) | 51 | 1,548.6 | 98.6% | 8/8 dispels; F opener (14.29s void in 16s), 10× Heal R4, 5/12 PoM |
| **F7** | Ancient of Decay | 1:13.7 | **831.3** (37.6%) | 99 | 1,023.5 | 98.3% | Elite 99 parse (29.3 CPM, 0 cancels) despite Heal R4 pull & `00:15.31` PoM |
| **F9** | Time-Lost Battalion | 2:29.3 | **321.4** (20.1%) | 16 | 1,327.3 | 90.5% | 18/25 dispels; 51.8% OH, 49.7s gaps, 3 wands, 4× LH R1, -191.3 vs Ori |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **685.0** (29.4%) | 95 | 1,102.4 | 93.0% | Strong 95 tying Ori; Ruination broke IF+PoH (10.43s gap), 44.8s PoM drought |
| **F20** | Priestess of the Eclipse | 1:35.7 | **507.8** (20.5%) | 68 | 1,120.3 | 95.2% | 9/12 dispels; `00:08.41–00:17.62` freeze, 0 CDs, 3/10 PoM, -311.7 vs Ori |
| **F24** | Restoration of Ala'ro | 3:44.1 | **724.2** (31.7%) | 94 | 1,264.7 | 93.0% | Best busy (81.3%) & OH (12.7%), beat Ori +103.2; 19× penalized Heal R4 |
| **F27** | Tracker Stillwind | 2:10.9 | **629.3** (23.6%) | 69 | 1,255.8 | 96.0% | Worst busy (60.9%); 46.3s gaps, cancelled opener wand, 6/14 PoM, -149.1 vs Ori |
| **F30** | Old Gloomlurker | 2:03.2 | **721.2** (36.0%) | 81 | 1,414.3 | 95.5% | 36% raid share (7 PoH, 7 PoM), but 0 direct MT heals (0% Inspiration) |
| **F36** | Gharalis the Abyssal | 1:29.7 | **1,095.9** (42.5%) | 99 | 1,401.4 | 95.8% | Peak raid performance (99, 42.5% share, 7/9 PoM, 0 cancels); 0 Fear Ward |
| **F41** | Kathris the Haunted | 2:13.8 | **511.9** (29.1%) | 77 | 1,231.0 | 95.5% | 81.7s PoM drought (`00:03.67–01:25.38`), 3 opener wands, 0 Fear Ward |
| **F43** | Council of Thorns | 4:11.9 | **668.4** (22.3%) | 79 | 1,117.3 | 97.7% | 14.4% OH; 60.4s gaps, 13× Heal R4, 2 PoH, Renewed OT as MT died |
| **F44** | Nythus the Dreambound | 3:42.2 | **554.3** (19.6%) | 36 | 1,415.9 | 98.1% | 0 PoH (30s Dream), 0 Pots/Runes, IF→Fort, 3 GH cancels, MT died (8 HP) |
| **F46** | The Wild King | 3:40.1 | **613.0** (25.1%) | 79 | 1,413.3 | 98.0% | 61 Renew R7 (50.6% OH), 8× Heal R4, 0 Fear Ward, -139.9 vs Ori |
| **BOSS** | **All 13 Bosses** | **33:00** | **629.3** (26.6%) | **72.5** | **1,284.4** | **95.7%** | **0 deaths, 53 dispels, 0/13 pre-pulls, 93/205 PoM, 71 Heal R4, 0 FH R7/FW** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **512.3** (600.6k) | — | — | **56.9%** | **4 zero-heal pulls (F15/F29/F33/F35), 55 wands, 31 Heal R4, 20 LH R1** |

## Opener & Prep Checklist

**Live-Calibrated Forever Opener** *(Do NOT copy `holy_testing.apl.json`—it calls removed Binding Heal `sp=1240772` and 55%-SP Heal R4 `sp=6064` while omitting Soul Warding PW:S & PoH):* `-10s` verify 1h buffs + Inner Fire (`sp=10952`) + pre-stage baseline Fear Ward (`sp=6346`) on MT on F36/F41/F46 → `-3.0s` pre-cast PoM R3 (`sp=1240827`, putting PoM #2 online at `+00:07.0s`; pre-shield Paladins only, never Rage Warriors) → `-1.0s` Renew R9 (`sp=10929`) on MT → `0:00–0:20` blanket Renew R9 / 150-mana PW:S R10 (`sp=10901`), weave FH R7 (`sp=10917`) or GH R2 (`sp=10963`) for tank Inspiration (`sp=14893`), fire PoM #2 (`+00:07–00:10`), aim PoH R4 (`sp=10961`) at pet parties, pop Serenity (`sp=1291103`) on burst, and fire PoM #3 by `00:20` (weave Holy Fire `sp=15261` / SW:P `sp=10894` if zero damage—never wand).

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:04.37` Renew R9 | IF `00:59.65` · Fade `01:26.10` · 0 Ser/Pot/Rune | F | 14.29s dead air in first 16s (4.37s pull + 5.43s + 4.49s gaps); PoM #1 `00:09.79` (#2 `00:25.61`); `00:22.17` Heal R4 |
| **F7** Decay | `00:02.36` Heal R4 | Ser `00:52.27` · IF `01:07.58` · 0 Pot/Rune | D+ | Opened with 55%-SP Heal R4 (`sp=6064`), idled 3.77s (`00:09.96–00:13.73`), PoM #1 `00:15.31` (#2 `00:31.48`), Renew R7 |
| **F9** Battalion | `00:01.72` PoM | IF `00:54.17` · 0 Ser/Pot/Rune/Fade | C- | Clean `00:01.72` PoM + 4× dispel streak (`00:14.03–00:18.49`), but 3 wand shots (`00:04.69`, `00:06.58`, `00:10.39`) |
| **F14** Sylvestris | `00:02.75` PoM | IF `00:55.14` (canc in Ruination) · 0 Ser/Pot/Rune | C | 2.75s late + 3.41s gap (`00:11.35–00:14.76`); PoM #2 vanished to `00:47.57` (+44.8s); `00:20.36` Heal R4 + `00:23.82` LH canc |
| **F20** Priestess | `00:00.47` Renew R7 | **0 CDs all fight** (Ser is 95% meta!) | D | Fastest pull torched by `00:08.41–00:17.62` (9.21s freeze) with 0 instants; PoM `00:05.11`/`00:20.61`; all Renew R7 |
| **F24** Ala'ro | `00:01.89` Renew R9 | Fade `00:24.80` · IF `00:37.93` · Ser `01:44.84` · 0 Pot/Rune | B- | Best 0.00s chaining + Renew R9 + proactive Fade, docked for 3× 55%-SP Heal R4 (`00:05.85`/`00:11.81`/`00:22.28`) & `00:31.29` PoM #1 |
| **F27** Stillwind | `00:01.61` Renew R7 | IF `01:06.14` · 0 Ser/Pot/Rune | D+ | 3.23s gap + 6.28s void (`00:08.62–00:14.90`) w/ cancelled wand (`00:10.95`) + wand (`00:16.50`) + `00:23.03` Heal R4 cancel |
| **F30** Gloomlurker | `00:02.68` Renew R7 | IF `00:38.25` · 0 Ser/Pot/Rune | D | 11.86s dead/wasted in 16s (2.68s late + 4.51s gap + untalented PW:S + `00:10.96` GH4 cancel); 0 direct MT heals all boss |
| **F36** Gharalis | `00:00.99` Renew R7 | IF `00:26.62`→PoH · 0 Ser/Pot/Rune/FW | C+ | Crisp pull & 0 cancels (99 parse), but 6.94s move gap (`00:07.49–00:14.43`), `00:05.02` Heal R4, Renew R7, 0 pre-Fear Ward |
| **F41** Kathris | `00:02.19` Renew R7 | IF `00:25.36`→PoH · 0 Ser/Pot/Rune/FW | C- | 3 wand shots ≤15s (`00:05.50`, `00:11.82`, `00:14.30`), 0 Fear Ward, and **81.71s PoM drought (`00:03.67–01:25.38`)** |
| **F43** Council | `00:01.13` Renew R7 | Fade `01:00` · IF `01:24` · Pot `02:08` · Rune `02:38` · Ser `03:25` | C- | Early GH4 anchor, but PoM #1 `00:07.58` (#2 `00:28.49`), 2× Heal R4 (`00:12.30`, `00:22.66`), 0 early PoH, late CDs |
| **F44** Nythus | `00:03.10` PoM | IF `02:45.98` (→Fort!) · Ser `02:53` · DG `03:13` · 0 Pot/Rune | D- | 3.10s late, 13 straight Renews (`00:05.33–00:24.27`, 0 direct MT heals / 0% Inspiration), skipped PoM #2 (`00:43.77`) through MT death |
| **F46** Wild King | `00:01.57` Renew R7 | IF `00:57` · Pot `01:33` · Ser `02:59` · Rune `03:01` · 0 FW | D | Live `holy_testing.apl.json` bug trap: 3× Heal R4 + 2× FH R5 in 22s, 2 cancels (`00:11.05`, `00:22.61`), `00:28.46` PoM #2, 0 FW |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | Distilled Wisdom (`sp=17627`, 13/13) | Keep 100% — BiS Phase 1 healing flask |
| **Weapon & Oil** | Gallowsbough (ilvl 70 2H) · Mighty Healing +100 (`ench=8212`) + Lesser Mana Oil (`ench=2625`, 13/13) | Solid staff now; P1 BiS upgrade is **1H (Matron's Call `item=278551` / Fang `item=278223`) w/ Insight (`ench=8216`, +100% Spi 10s — doubles Serenity to +144 Spi!) + OH (Penelope's Rose `item=15805` / Despair's End `item=278405` / Lei `item=19312`) w/ Excellent Spirit (`ench=7660`, +12 Spi)** or Wisdom (`ench=7661`) to close 381 vs 419–445 Spi gap |
| **Food & Elixirs** | Sage's Tea (`sp=1249927`, 13/13) + Mongoose (`sp=17538`, 13/13) + Inner Fire (`sp=10952`, 13/13); 0% Cleric/Mageblood/Phalanx/Kreeg/Zanza | Forever has NO elixir cap—stack Greater Cleric's (`item=250333`, `sp=1250926`, +40 Heal) + Greater Mageblood (`item=250341`, `sp=1250948`, +20 MP5) + Phalanx (`item=250329`, `sp=1250920`, +400 HP/+500 Armor) + Kreeg's (`item=18284`, `sp=22790`, +25 Spi) + Zanza (`sp=10692`/`sp=10693`); keep Shadow Prot (`sp=27683`, missed F24/F27/F30) |
| **Pots / Runes / CDs** | 2 Major Pots (`sp=17531`), 2 Runes (`sp=16666`), 5 Serenity, 1 Divine Grace, 0 Fear Ward | Pop Pot + Rune at 65%–70% mana (`~00:45–01:15`) for 2 cycles (0 on F44!); press Serenity on every boss CD, Divine Grace (`sp=1277378`) on <50% HP saves, and pre-stage Fear Ward (`sp=6346`) on F36/F41/F46 |
| **Trinkets** | Serenity Field (`item=272439`, 78.5% BiS) + Royal Seal (`item=18469`, +16 Spi INACTIVE in Hyjal) | Keep Serenity (press it!); swap Royal Seal in Hyjal Forest for **Cleansed Vilebranch Icon (`item=270276`, +24 Heal/+0.5% Crit — 4 Hyjal #1s)** or **Blue Dragon (`item=19288`)** on 3m+ fights (save Royal Seal for Barrow Deeps 69.4% BiS) |
| **Armor Enchants** | Bare Head (Headdress ilvl 68) & Shoulders (Scarlet Mantle); Truefaith +3 Stats (`ench=928`), Legs +5 Sta (`ench=8490`), Boots +5 Spi (`ench=851`) | Head & Legs Focus (`ench=2544`, +8 Heal/SP); Shoulders Chromatic/Nature Mantle (`ench=2488`/`ench=2486`); Chest Mystic Rugged (`ench=8492`, +6 SP/+40 Armor); Hands keep +1% Haste (`ench=931`, ALL Haste in Forever) or `ench=8492`; Boots Speed +8% (`ench=8737`, never nerfed +4% `ench=911`); keep BiS Neck (`ench=8219`), Wrist (`ench=2566`), Cloak (`ench=1888`) |
| **Talents** | 17/34/0 (Inner Focus 1/1, Litany 2/2, Twilight Focus 2/3, 0/1 Soul Warding) | Respec **20/31/0** (Soul Warding 1/1 `sp=402000` + Imp. PW:S 3/3 + Mental Agility 3/3 + Twilight Focus 3/3 + Litany 1/2, dropping Inner Focus; keep Divine Fury 5/5 w/ Holy Spec 2/5 OR drop DF for Holy Spec 5/5 + Reach 1/2 + Nova 1/1) |

## Deep-Dive Forensic Receipts

<details>
<summary>Spell Mix, Downranking Math & Tank Inspiration Audit (All Raid · 1,846,444 Total Healing)</summary>

Forever's `HealCoefficientShare = max(0.10, min(1.00, (MaxLevel + 32 - 60) / 20))` keeps 100% +Healing at MaxLevel ≥ 48 and cuts 5%/level below 48 (10% floor).

| Spell & Exact ID | MaxLevel / SP Share | Arabella (All Raid) | Eff Avg & OH % | #1 Forever Standard | Forensic Verdict |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Heal R4** (`sp=6064`) | 39 (**55% SP!**) | **102** (71B / 31T; 122 starts) | 1,246 (7.5% OH) | **0 casts** | Hidden killer (4.46 HPM, 462 raw HPS); swap to GH R2 (`sp=10963`, MaxLevel 51, 100% SP, +73% HPS, +15.7% HPM) |
| **Renew R7** (`sp=10927`) | 49 (100% SP) | **474** (90.5% of Renews) | 223.8/tick (44.4% OH) | 0 (>4m OOM only) | Valid endurance downrank (6.91 HPM, -103 Mana) misused on sprints w/ 51%–77% OH |
| **Renew R9** (`sp=10929`) | 61 (100% SP) | 50 (36 on F44) | 214.5/tick (56.5% OH) | 100% (321–464/tick) | #1 HPS engine (1,302 raw HPS + 18% crits); over-blanketed F44 (66.8% OH) then ran OOM |
| **Flash Heal R5 / R7** | 49 / 61 (100% SP) | **47** R5 (`sp=10915`) / **0** R7 (`sp=10917`) | 1,097 (8.0% OH) | 100% R7 (1.3k–1.6k) | Missed +350 raw HP & +175 Holy Binding (`sp=1328569`) self-heal on every save (Ori: 199 R7 = 252.2k) |
| **PW:S R10** (`sp=10901`) | 65 (100% SP) | **3 casts** (6,908 total) | 0.37% of heal | 3.5–7.0 CPM (76–246 HPS) | Locked behind 20/31/0 Soul Warding (150 Mana, 0s CD, 8.24 HPM) |
| **Prayer of Healing R4** (`sp=10961`) | 69 (100% SP) | 37B / 17T (4.97 hits/cast) | 3.6k (31.8% OH) | 5.0–6.29 hits/cast | Never broke 5.0 hits (missed pet parties); 0 on F44 (even in Unstable Dream), only 2 on F43 |
| **Prayer of Mending** (`sp=1240827`) | 100% SP | 93B / 67T (2.82 boss CPM) | 3,716 (19.6% OH) | 5.0–5.8 CPM (<11% OH) | 14.93 HPM #1 spell (594.6k, 32.2% raid heal); 112 missed boss casts |
| **Greater Heal R4** (`sp=10965`) | 63 (100% SP) | 116 done + **30 cancelled** | 2.8k (13.0% OH) | 0–2 casts (NPC/MT) | Great on F24 Ala'ro NPC; disastrous into fast raid burst (F44 3× cancelled GHs) |
| **Lesser Heal R1** (`sp=2050`) | 3 (10% SP) | **59 starts** (35 done / 24 canc) | 103.8 (3,633 total) | 1-cast PoM nudge only | Chained 3–4 straight in AoE (`F9 02:14–02:20`, `F43 03:08–03:11`, `03:56–03:58`) at 40.7% cancel rate |
| **Shoot (Wand)** (`sp=5019`) | — | **90 casts** (35B / 55T) | 107.8 (9,706 dmg) | 0 wand openers | 7+1 cancelled wands in first 17s of F9/F27/F41; cast Holy Fire (`sp=15261`) / SW:P (`sp=10894`) / Smite (`sp=10934`) |

- **Tank Direct-Heal / Inspiration (`sp=14893`, +25% Armor) Audit:** Renew crits and PW:S NEVER proc Inspiration. Only 54/209 (25.8%) completed ST direct heals targeted tanks across 13 bosses: **0** on F20/F24(NPC)/F30, **1** on F27, **2** on F41, **3** on F7/F36, **6** on F44 (1 every 37s while MT died twice), and **10** on F43 (1 every 25s).

</details>

<details>
<summary>Boss Cadence, Cooldown & 15-Death Triage Audit (All 13 Bosses · 425.4s Gaps · 50 Cancels)</summary>

| Fight | Busy (GCDs) | OH % | PoM (Avg) | Canc (Lost) | Gaps >2.5s (Worst Timestamps) | CDs / Pots / Runes | Mechanic vs. Unforced Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **F1** | 73.1% (46/77.7) | 36.5% | 5/12 (22.4s) | 1 (1.7s) | 6 (26.7s): `00:00–04.37`, `00:04.37–00:09.79`, `00:11.44–00:15.94`, `01:26.10–01:31.14` | IF `00:59.65`, Fade `01:26`, 0 Ser/Pot/Rune | First 3 gaps pure unforced opener drift; `01:26` FoN move |
| **F7** | 78.5% (34/49.2) | 30.8% | 5/8 (13.9s) | 0 (0.0s) | 4 (13.1s): `00:09.96–00:13.73` (3.77s), `00:25.00–00:28.52` (3.52s) | IF `01:07.58`, Ser `00:52.27`, 0 Pot/Rune | Cleanest cadence; 2 unforced pauses |
| **F9** | 68.5% (60/99.5) | 51.8% | 10/15 (15.9s) | 3 (5.8s) | 15 (49.7s): `01:18.95–01:23.53` (4.58s), `01:07.38–01:11.89` (4.51s) | IF `00:54.17`, 0 Ser/Pot/Rune | Unforced hesitation between dispels & heals |
| **F14** | 63.1% (49/98.9) | 24.4% | 8/15 (19.2s) | 5 (12.1s) | 9 (39.1s): `00:55.37–01:05.80` (10.43s Ruination), `01:28.03–01:33.33` | IF `00:55.14` (canc PoH), 0 Ser/Pot/Rune | Ruination (`sp=1272973`) shattered IF+PoH; 0 instants while moving |
| **F20** | 69.9% (41/63.8) | 32.5% | 3/10 (36.1s) | 2 (1.8s) | 7 (28.4s): `00:08.41–00:17.62` (9.21s), `00:20.61–00:24.26` | **ZERO CDs all fight** | Froze through Lunar Fire/Mark w/ 0 instants |
| **F24** | 81.3% (92/149.4) | 12.7% | 9/23 (22.8s) | 8 (12.1s) | 4 (12.1s): `02:20.85–02:24.45` (3.60s), `02:36.63–02:39.69` | Fade `00:24.80`, IF `00:37.93`, Ser `01:44.84`, 0 Pot/Rune | Best GCD efficiency; 7 GH/Heal stop-casts on NPC |
| **F27** | 60.9% (45/87.2) | 32.4% | 6/14 (22.2s) | 5 (9.6s) | 11 (46.3s): `00:26.87–00:33.83` (6.96s), `00:57.05–01:03.84` (6.80s Wind) | IF `01:06.14`, 0 Ser/Pot/Rune | Worst boss busy; unforced voids + 0 instants in Howling Wind |
| **F30** | 73.3% (52/82.2) | 34.7% | 7/13 (17.9s) | 2 (3.8s) | 5 (20.6s): `00:10.96–00:15.63`, `00:04.30–00:08.81`, `01:21.27–01:30.00` | IF `00:38.25`, 0 Ser/Pot/Rune | All 4 gaps unforced (0 debuffs on Arabella all boss) |
| **F36** | 77.8% (41/59.8) | 18.0% | 7/9 (12.4s) | 0 (0.0s) | 3 (19.6s): `01:19.58–01:29.71` (10.12s Wail CC), `00:07.49–00:14.43` | IF `00:26.62`→PoH, 0 Ser/Pot/Rune/FW | Tail = verified 8.01s Piercing Wail (`sp=1287735`); 6.94s move gap |
| **F41** | 64.5% (50/89.2) | 35.0% | 4/14 (41.1s) | 3 (4.3s) | 8 (36.8s): `01:10.70–01:17.97` & `01:56.62–02:03.95` (Soul Tether), 3× unforced | IF `00:25.36`→PoH, 0 Ser/Pot/Rune/FW | 0 instants during two 7.3s Soul Tethers (`sp=1270498`) + 81.7s PoM drought |
| **F43** | 67.7% (96/168) | 14.4% | 13/26 (19.7s) | 6 (10.3s) | 17 (60.4s): `00:30.63–00:35.91` (5.28s), `02:43.45–02:48.60` (5.15s) | Fade `01:00`, IF `01:24`, Pot `02:08`, Rune `02:38`, Ser `03:25` | Chronic 3–5s unforced drift (Hurricane only 2.67% up) |
| **F44** | 76.2% (105/148.2) | 48.0% | 6/23 (40.7s) | 9 (17.9s) | 9 (34.1s): 3× Embrace (~5s CC), `02:43.24–02:50.72` (7.48s IF→Fort disaster) | IF `02:45.98` (→Fort!), Ser `02:53`, DG `03:13`, **0 Pot/Rune** | 3 straight cancelled GHs (`00:34–00:39`) + 0 PoH in 30s Unstable Dream |
| **F46** | 75.9% (96/146.8) | 37.7% | 10/23 (23.5s) | 6 (10.9s) | 11 (38.5s): `01:15.19–01:21.40` (6.22s Slam/Fixate), `01:02.16–01:07.08` | IF `00:57`, Pot `01:33`, Ser `02:59`, Rune `03:01`, 0 FW | 4× GH cancels + 6.22s zero-instant movement gap |

#### Forensic Audit of All 15 Boss Deaths (SoR Double-Rows Deduplicated)

*(Trash deaths: F19 `00:12.08` Shakin Bacøn 6,726 burst in 2.3s; F33 `00:05.43` Jet Lagg died while Arabella logged 0 casts; F34 `ID:0` unmapped.)*

| Death # | Fight & Time | Victim | Lethal Burst | Arabella Casts (`-10s..+1s`) & Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **#1–#2** | **F9** `00:27.94` *(+SoR #2)* | Orianna Heals | Basaltus Melee 4,843 (+710 ok) from 4,843/6,017 HP | `-1.39s` (`00:26.55`) Renew R7 (never ticked). Loose-add burst, though 20/31/0 PW:S (~1.2k) saves Ori by ~490 HP. |
| **#3** | **F9** `01:42.03` | Mass Totems | Vaelorian 2,824 (`-1.24s`) + 2,689 (+279 ok) post-Rend | Solo-dispelling (`-6.60s` Claude, `-3.25s` Doubt, `-0.12s` Miz) + Renew Oz. Unpreventable 2.2s aggro melt. |
| **#5** | **F20** `01:13.67` | Gondor Gondor | Lunar Mark (~700/s × 9s+) + Lunar Cascade 1,415 & 1,504 | **Preventable:** Cast Renew R7 on 4 other players (`01:06.26–01:12.48`) + Dispel Barn (`01:07.86`), sending **0 heals/dispels** to Gondor over 7s. |
| **#6–#7** | **F24** `00:59–01:01` | Claude & Mega | Huntress Sylandris Lunar Rage (~2,400/s × 3 in 2.04s) | Locked on Ala'ro NPC (`ID:102`, `00:49.88–01:02.25`). Melee disengage failure, not NPC healer's fault. |
| **#10** | **F43** `03:26.87` | **Dingyy Il (MT)** | Sat at 5,529–6,495/10,689 HP for 3.47s → Maul 4,514 + Melee 1,714 (+2,013 ok) | **Partially Preventable:** Finished Heal R4→Doubt (`03:23.54`), PoM→Eg Bert (`03:23.91`), Serenity (`03:25.20`), and **Renew R7→Eg Bert (`03:25.88`)** instead of direct-healing MT. |
| **#11** | **F44** `00:36.20` | **Dingyy Il (#1)** | Brambles 1,733 ×3 + Breath 6,431 + Brambles (1,306 ok) | **Preventable:** 5× Renew R9 on others (`00:27.24–00:33.18`), then `00:34.73` GH **cancelled** 0.19s short; FH R7 / PW:S / PoM (unused since `00:03.10`) saves MT. |
| **#12** | **F44** `00:40.68` | Claude Pal | Crushing Brambles (1,203/1.5s for 9.0s) | **Preventable:** Cancelled **3 straight GHs** (`00:34.73`, `00:37.02`, `00:38.96` = 6.57s zero healing); 0 FH R7 / PW:S / PoM / DG. |
| **#13** | **F44** `00:57.37` | Mega Pìnt | Nythus Melee 5,775 (+895 ok) 1-shot | Unhealable loose boss melee 1-shot. |
| **#14** | **F44** `02:02.01` | **Dingyy Il (#2)** | Sat at 6,032–6,672/8,679 HP for 4.2s → Breath 6,431 + Agony 241 (**8 ok!**) | **100% Preventable (8 HP!):** Cast **7 straight Renew R7** (`01:52.39–02:01.72`), dropping Renew R7 on Dingyy at `02:00.23` (`-1.78s`). Any direct heal, PW:S, or DG saves MT. |
| **#15** | **F44** `02:21.29` | Mass Totems | Brambles (1,203/1.5s for 7.5s; **83 ok!**) | **Preventable (83 HP!):** FH R5→Doubt (`02:17.18`), then 2.48s GH→Sammish (`02:18.23–02:20.71`); **0 heals** on Mass Totems across 7.5s. |
| **#16** | **F44** `02:22.77` | Doubt Cleanfuse | Brambles (1,203/1.5s for 9.0s) | **Partially Preventable:** 1 downranked FH R5 (1,099 at `-5.59s`), swapped to Sammish, then cancelled 55%-SP Heal R4 (`-0.68s`); FH R7 + PW:S + DG saves Doubt. |
| **#17** | **F44** `03:31.27` | Orianna Heals | `KB: None` (SoR expiry 15.0s after `~03:16` execute) | Late-fight Crushing Embrace execute (DPS break failure). |
| **#18** | **F46** `03:20.36` | Shadowform Oz | Chain Lightning 4,804 (+1,010 ok) from 97.5% HP | Unhealable ranged stack 1-shot (Arabella finished PoH at `-0.32s`). |

</details>

<details>
<summary>Healer Mirror Diff (Arabella 17/34/0 vs. Orianna 20/31/0) + Talent & Gear Audit</summary>

#### 8 Shared Holy Bosses: Arabella (ilvl 63) vs. Orianna (ilvl 64)

| Shared Boss | Dur | Arabella HPS (OH%) | Parse | Orianna HPS (OH%) | Delta | Key Driver |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F9** Battalion | 149.3s | 321.4 (51.8%) | 16 | **512.7** (38.5%) | -191.3 | Arabella 18 dispels vs Ori 0, yet Ori still won despite dying at `00:27.94` |
| **F14** Sylvestris | 148.3s | 685.0 (24.4%) | 95 | **687.0** (39.1%) | -2.0 | Virtual tie (-293 heal); Arabella much cleaner OH |
| **F20** Priestess | 95.7s | 507.8 (32.5%) | 68 | **819.5** (32.1%) | -311.7 | Arabella 9 dispels vs Ori 0; 9.21s freeze, 0 CDs, 3 PoMs |
| **F24** Ala'ro | 224.1s | **724.2** (12.7%) | 94 | 621.0 (33.8%) | **+103.2** | Lone win: Divine Fury NPC chaining (800+ w/ GH R2 over Heal R4) |
| **F27** Stillwind | 130.9s | 629.3 (32.4%) | 69 | **778.4** (36.3%) | -149.1 | Arabella 60.9% busy, 46.3s gaps, 5 cancels, 6 PoMs |
| **F43** Council | 251.9s | 668.4 (14.4%) | 79 | **771.0** (19.5%) | -102.6 | Ori 8 PoH + 22 FH R7 + 10 PW:S + 15 PoM vs Arab 2 PoH + 1 FH R5 + 13 Heal R4 |
| **F44** Nythus | 222.2s | 554.3 (48.0%) | 36 | **665.2** (37.5%) | -110.9 | Ori died `03:31` & still won; Arab 0 PoH, 0 Pots/Runes, 9 cancels, 6 PoMs |
| **F46** Wild King | 220.1s | 613.0 (37.7%) | 79 | **752.9** (33.1%) | -139.9 | Ori 38 FH R7 (192.9 HPS) + 14 PW:S + 11 PoM vs Arab 61 Renew R7 + 8 Heal R4 |
| **8-BOSS TOTAL** | **1,442.6s** | **602.6** (869.3k) | **67.0** | **697.2** (1,005.7k) | **-94.5** | **Orianna +15.7% via 20/31/0 PW:S (188.4k), FH R7 (252.2k), & 9 Pots / 6 Runes** |

#### Talent Tree Diff vs. Live #1 Meta (20/31/0 55.8% vs. 17/34/0 27.3%)

| Talent | Arabella (17/34/0) | #1 Megsy (20/31/0 Thru) | #1 Dark Dawns (20/31/0 Gen) | Classic+ Forever Impact |
| :--- | :---: | :---: | :---: | :--- |
| **Soul Warding** (`sp=402000`) & **Imp. PW:S** (`sp=14748`) | 0/1 · 0/3 | **1/1 · 3/3** | **1/1 · 3/3** | 0s CD, 150-mana PW:S (8.24 HPM, ~1,236 absorb); 3 casts (6.9k) vs Ori 157 (188.4k) |
| **Mental Agility** (`sp=14520`) / **Inner Focus** (`sp=14751`) | 3/3 · 1/1 | **3/3 · 0/1** | **3/3 · 0/1** | All 3 #1 deep dives skip IF to keep MA 3/3 (-10% instant mana) |
| **Divine Fury** (`sp=18530`) / **Holy Spec** | 5/5 · 5/5 | 0/5 · 5/5 (+Nova/Reach) | 5/5 · 2/5 | Keep DF 5/5 if anchoring Ala'ro/MT; drop DF for pure raid throughput |
| **Litany** (`sp=1317006`) / **Twilight Focus** (`sp=14913`) | 2/2 · 2/3 | **1/2 · 3/3** | **1/2 · 3/3** | Litany is only 5%/10% base refund in 1.60.1; max Twilight Focus 3/3 (70% pushback) |

</details>

<details>
<summary>Trash Activity & Dispel Breakdown (All 25 Pulls · 512.3 HPS · 56.9% Busy · 53 Dispels)</summary>

**Dispel Audit (53 Total — #1 Raid):** 43 Magic (Arcane Bloom 10, Entangling Roots 8, Fel Kindling 8, Lunar Mark 6, Umbral Mark 3, Faerie Fire 3, Mistrot 2, Lucent Beam 1) + 10 Disease (Blooming Rot 10, Wither 2). **Trash Totals:** 600,647 eff healing (512.3 HPS, 25.2% OH; PoM 249.9k/67, Renew R7 126.6k/133, GH 85.9k/30, PoH 72.7k/17), 388/781.6 GCDs (56.9% busy), 444.5s dead gaps, 35 cancels (59.7s), 55 wands, 31 Heal R4, 20/37 LH R1, 4 zero-heal pulls.

| Pull | Mob Group | Dur | Busy (GCDs) | Opener | Gaps >2.5s | Canc / PoM | Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 68.6% (19) | `00:05.72` | 2 (11.6s) | 1 / 4 | 5.72s late pull |
| **F4** | Druid of the Claw | 115.9s | 67.8% (40) | `00:09.80` | 7 (32.7s) | 3 / 6 | 9.80s late opener; IF:1; 5 Abolish Disease |
| **F5** | Druid of the Claw | 25.7s | 66.0% (10) | `00:01.75` | 1 (4.7s) | 0 / 1 | Stopped 4.67s early |
| **F6** | Druid of the Claw | 71.4s | 55.1% (21) | `00:02.35` | 5 (23.3s) | 4 / 4 | 3 straight LH R1 starts (`00:34.88–00:38.69`) |
| **F10** | Huntress | 3.2s | 46.7% (1) | `00:02.97` | 1 (3.0s) | 0 / 0 | Quick stray mob |
| **F11** | Blackthorne Sentinel | 39.4s | 60.8% (14) | `00:11.16` | 1 (11.2s) | 1 / 3 | 11.16s AFK at pull |
| **F12** | Druid of the Claw | 38.9s | 44.8% (10) | `00:09.87` | 2 (15.0s) | 1 / 1 | 9.87s late opener; IF:1 |
| **F13** | Druid of the Claw | 56.8s | 51.9% (18) | `00:01.33` | 8 (26.2s) | 3 / 4 | 3× LH R1 chain (`00:07.41–00:11.93`) |
| **F15** | Starsong / Elder | 11.7s | 0.0% (0) | `00:11.65` | 1 (11.7s) | 0 / 0 | **ZERO-CAST PULL** |
| **F16** | Starsong / Elder | 17.1s | 52.5% (6) | `00:01.60` | 2 (8.4s) | 1 / 2 | Cancelled LH at pull end |
| **F17** | Blackthorne Sentinel | 28.9s | 78.0% (15) | `00:03.87` | 1 (3.9s) | 0 / 2 | Solid cadence after pull |
| **F18** | Ancient Protector | 30.4s | 75.4% (12) | `00:06.68` | 1 (6.7s) | 0 / 2 | 6.68s late pull |
| **F19** | Elder Frostsaber | 83.8s | 65.4% (31) | `00:04.39` | 7 (25.4s) | 3 / 5 | Shakin died (`00:12.08` 6.7k burst); 3× LH R1 |
| **F22** | Snow Giant | 159.4s | 45.8% (48) | `00:14.62` | **11 (84.8s)** | 4 / 7 | Worst pull: 14.62s late + 5 gaps of 6.3–10.0s |
| **F23** | Stone Giant | 44.6s | 51.4% (13) | `00:02.39` | 5 (18.3s) | 3 / 3 | 3 cancels + 4.87s tail idle |
| **F25** | Blackthorne Ranger | 34.5s | 63.6% (13) | `00:06.71` | 2 (10.7s) | 2 / 1 | 6.71s late opener; IF:1 |
| **F26** | Snow Giant | 16.7s | 63.0% (7) | `00:06.58` | 1 (6.6s) | 0 / 1 | 6.58s late pull |
| **F28** | Starsong / Elder | 111.9s | 55.7% (35) | `00:04.06` | **10 (55.9s)** | 1 / 7 | 15.09s (`01:30.74`) + 10.08s (`00:07.41`) + 7.06s Levitate |
| **F29** | Gloomlurker pull | 8.7s | 0.0% (0) | `00:08.72` | 1 (8.7s) | 0 / 0 | **ZERO-CAST PULL** |
| **F33** | Underdusk Frenzy | 5.4s | 0.0% (0) | `00:05.43` | 1 (5.4s) | 0 / 0 | **ZERO-CAST PULL** (Jet Lagg died `00:05.43`) |
| **F35** | Underdusk Frenzy | 5.1s | 0.0% (0) | `00:05.05` | 1 (5.1s) | 0 / 0 | **ZERO-HEAL PULL** (only drank Mongoose `00:00.42`) |
| **F37** | Ancient Protector | 95.7s | 55.3% (33) | `00:08.62` | 7 (32.9s) | 3 / 7 | 8.62s late pull + two 5.2s+ gaps |
| **F38** | Stone Giant | 26.2s | 68.7% (12) | `00:02.05` | 1 (4.4s) | 0 / 1 | High wand activity (70.1% dmg active) |
| **F39** | Druid of the Claw | 52.8s | 59.7% (21) | `00:01.27` | 5 (19.3s) | 3 / 4 | 3 cancels, 2 dispels |
| **F40** | Druid of the Claw | 33.9s | 58.7% (9) | `00:04.04` | 2 (8.8s) | 2 / 2 | 2 cancels |

</details>
