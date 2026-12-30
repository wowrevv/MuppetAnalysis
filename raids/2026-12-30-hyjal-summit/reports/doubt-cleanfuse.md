# Doubt Cleanfuse — Arcane Mage Hyjal Summit Review

**Verdict:** You proved real orange-parse hands on clean single-target kills (**92 Gloomlurker, 90 Battalion, 90 Stillwind, 86 Decay**), held 100% alive Flask, Stat Food, and Greater Arcane uptime, completed **91.7% (111/121)** of Arcane Missiles channels cleanly, and logged **8 clutch curse dispels**. What dragged you to **713.3 Boss DPS (71.3 avg)** were entirely fixable prep and execution leaks: 6 bare enchant slots plus +2 Stamina on ilvl 65 bracers, 0% Mongoose on 12/13 bosses, 105 Level-6 Rank 2 Fireballs instead of Scorch under 5/5 Incineration, 0% Mage Armor on three bosses plus mid-pull weapon oiling on Gharalis, and a preventable Crushing Brambles death on Nythus.

## Priority Fixes

1. **Respec 5/5 Accelerant / 2/5 Incineration → 2/5 / 5/5 and delete Rank 2 Fireball (+60–110 Boss DPS):** **Proof:** You cast Level-6 Rank 2 Fireball (`sp=143`) 105 times (45 boss, 60 trash) for 399.2 avg direct (1.2 DoT tick) at 9.3% crit with 0 Scorches (`sp=10207`), leaving F46 Ignite at 7.3 DPS vs. #1 Shio Brandrisk's 47.1 DPS (14 Scorches @ 889.5, 64.3% crit). **Fix:** Move 3 points from Accelerant (`sp=11069`) to Incineration (`sp=18459`, +10% crit on Fire Blast, Arcane Blast, and Scorch—98.9% Top-20 & `arcaneFireFill.apl.json`) and replace every R2 Fireball bind with max-rank Scorch R7 (`sp=10207`, native 1.48s cast).
2. **Enchant all 6 bare gear slots and replace +2 Stamina on ilvl 65 Bracers (+48–56 SP & +1% Haste):** **Proof:** Head (Spellweaver's Turban), Neck (Nacreous Shell), Chest (Vest of Unshackled Beasts), Hands (Sorcerer's Gauntlets), Feet (Sorcerer's Sandals), and Back (Arcanoweave Cloak) were unenchanted while Sorcerer's Bindings had Stamina +2 (`ench=41`). **Fix:** Apply Head Arcanum of Rapidity (`item=18329`, `ench=2543`, +1% All Haste; upgrade Legs from Focus `ench=2544` too), Neck +6 SP (`ench=8218`), Chest +10 Int (`ench=1893`), Wrist +16 SP (`ench=7665`), Hands +20 Arcane (`ench=7647`, or +1% Haste `ench=931`), Feet Speed +8% (`ench=8737`, never nerfed +4% `ench=911`; or +6 SP Kit `ench=8492`), Back +5 All Res (`ench=1888`), and optional Shoulder Nature/Chromatic Mantle (`ench=2486`/`ench=2488`).
3. **Standardize -3.3s Arcane Wrath pre-casts and ban mid-pull weapon oiling & bare pulls (+30–55 Boss DPS):** **Proof:** You logged 0/13 clean -3.3s AW pre-casts, froze F20's first hit to `00:05.58` via a late 6s Pyroblast, spent `00:01.10–00:05.35` on F36 applying Fire's Imbue Greater Flame (`sp=1302311`) + Wizard Oil (`sp=25121`, 1st hit `00:08.29`), opened F24 with 4× R2 Fireballs (`00:02.02–00:06.63`), and pulled F1/F41/F46 with 0% Mage Armor (`sp=22783`, 81.24s bare F43) and 11/13 bosses without Cat Familiar (`sp=1302303`). **Fix:** Refresh Mage Armor, Cat Familiar (+12 stacking Int), Wizard Oil (`ench=2627`), and Arcane's Scroll of Imbue Precision (`item=277502`, `sp=1302310`, `eff=8718`, +14 Crit) out of combat, then pre-cast Arcane Wrath R4 (`sp=1326082`) at -3.3s into instant Fire Blast (`sp=10199`) at `00:00.01`.
4. **Pop AP + Eureka! + WA + PoM (AW) at `00:06–00:14` on 3m+ bosses and hit Dreamless Waking on time (+45–80 Boss DPS):** **Proof:** Holding AP (`sp=12042`) deleted 3 full burst cycles (F24 `02:52.06` clipping Crystallize #2 at `03:06.84`, F43 2nd AP unused 42.2s, F46 `01:20.85` with 0 AW in AP and Eureka! `01:10.82` expiring 2.03s pre-AP), skipped WA (`sp=1291101`) on F7, desynced PoM (`sp=12043`) on F14/F41/F43/F44, and fired F44 AP 5.07s late into Dreamless Waking (`01:30.91` vs. `01:25.84`) after burning PoM on Flamestrike (`00:33.71`). **Fix:** Stack all four CDs + `PoM → Arcane Wrath` at `00:06–00:14` on every >190s boss for a guaranteed 2nd cycle—or on F44 trigger at `01:25.85` with 3–4 AB stacks already built during Unstable Dream.
5. **Stop panic-cancelling Arcane Blast (25 cancels) and overwriting Missile Barrage (33/154 dropped) (+40–60 Boss DPS):** **Proof:** You aborted 22 boss + 3 trash AB casts (30.13s dead) 1.0–1.4s into a 1.48s cast (F9 `00:09.43` @ 1.42s, F7 `00:30.16` @ 1.28s, F43 `00:50.23` @ 1.38s, F46 `03:18.00` @ 1.48s) and overwrote/dropped 23/124 boss MB procs (`sp=400589`, ~70k free dmg—2 inside opener AP on F1 and F14). **Fix:** Never cancel a cast past 0.3s; finish the cast, immediately channel all 5 waves of MB Arcane Missiles (`sp=10212`/`sp=10274`, which preserves Clearcasting `sp=12536`), and stop double-queuing AB/AW over live MB procs.
6. **Drink Elixir of the Mongoose on all 13 bosses and complete your mana/combat potion kit (+40–65 Boss DPS):** **Proof:** You ran 0% Mongoose (`sp=17538`, +2% All Crit = double your 14 gear Crit) on F1–F44 before finally drinking it on F46, 0% Elixir of Fire Power (`sp=7844`), 0% Cerebral Cortex (`sp=10692`)/Kreeg's Stout (`sp=22790`), Mageblood (`sp=1250948`) only on F44, 0 Spellblasting (`sp=1251932`)/Elemental Purging (`sp=1252558`)/Runes (`item=27869`/`item=16666`), 2 downgraded Superior Mana Pots (`sp=11903`) on F43, and 0 pots/gems/runes on F46 (forcing an 8s Evocation). **Fix:** Run Supreme Power (`sp=17628`) + Greater Arcane (`sp=17539`) + Mongoose + Fire Power + Mageblood + Cerebral/Kreeg's every boss, pre-pot Elemental Purging (`-2:00`, +105 SP) on F7/F30, pop Spellblasting on short burns, and chain Major Mana (`sp=17531`) + Mana Ruby (`sp=10058`) + Runes at ~60% mana (skip melee-only Dragonbreath Chili).
7. **Fix your 6.79% Arcane Blast miss deficit (110 Hit cap) and Hyjal trinket swaps (+35–60 Boss DPS):** **Proof:** Forever removed the 1% spell miss floor (110 gear Hit after 3/3 Precision `sp=29438` = 100% hit), yet AB missed 6.79% (15/221—20% F41, 16.7% F1); you lacked Cleansed Vilebranch Icon (`item=270276`, +24 SP/+0.5% Crit, 60.8% Top-20) and Eye of the Beast (`item=13968`, 30.8%), and Draconic Infused Emblem (`item=22268`/`sp=1318930`) stayed dark on F36–F44 (smart swap for Rune of the Dawn `item=19812` on F36/F41, costly mistake leaving it off F43 AoE & F44 Dragonkin +70 SP, 95% Top-20). **Fix:** Run Vilebranch Icon + Draconic (swap Rune of the Dawn strictly for F36/F41, then re-equip Draconic before F43), use Eye of the Beast/Imbue Accuracy (`item=277494`) until 110 Hit (100 w/ 2pc T1), and break awkward 5pc Sorcerer's with Robe (`item=14152`) + Belt (`item=18405`) of the Archmage (or 6pc).
8. **Never die to Crushing Brambles (F44 `02:22.77`, 16 parse → 80+):** **Proof:** You ate 7 Crushing Brambles ticks (`sp=1271000`, 8,421 dmg over 9.00s) despite 3,354 direct healing, burned Escape Artist (`sp=20589` at `02:15.69`—cannot break destructible vine NPC), waited 3.42s to hit Bramble (`02:17.19`), started a 2.95s AW at 866 HP (`02:18.66`), and died to 844 overkill with 0 Healing Pot, 0 Healthstone, and 0 Mana Shield. **Fix:** Snap-target Crushing Bramble on Tick 1 with Fire Blast + AB and press any one panic bind (Major Healing Pot, Healthstone, or Mana Shield) below 40% HP.
9. **Tighten Fire Blast (6.0s), Arcane Wrath (6.0s), and Arcane Blast (80%+ buff) cadence (+30–50 Boss DPS):** **Proof:** Fire Blast drifted to 9.15s median (11.50s avg; 25/34 on F46 vs. #1 Shio's 28 in 20s less), AW drifted to 9.36s median C→B (16/25 F46), and AB buff (`sp=1337226`, +48% Int→SP) sagged to 65.4% on F46 (vs. #1's 83.6%) and 53.8% on F41. **Fix:** Press Fire Blast every 6.0s to feed 3-stack Heating Up Pyroblasts + Ignite, fire AW on CD when MB isn't active, and refresh AB at <3 stacks or <1.5s left (save 5th-stack burn for `Mana% >= 20% + 1.3% × RemSec`).
10. **Bring Greater Cryoblast + Sapper to F1/F43 AoE and fix 347.2 Trash DPS (+100+ AoE DPS & 45–60s pace):** **Proof:** On F1 you landed Flamestrike 18.46s after Wave 1 Treants (`00:39.26` vs. `00:20.80`) and Evocated mid-Wave 2 (`01:37.70`); on F43 you tunneled Barkskinned Sendariel for 13s with 0 Cryoblast (`sp=1302309`, 105.2 DPS on #1 Council) or Sapper (`sp=13241`); and on 22 real trash pulls (394.5 DPS) you had 5 zero-dmg pulls (F17/F18/F29/F33/F35), 11.46s avg delay (F22 `01:16.53` AFK, F3 30.86s late), 60 R2 Fireballs vs. 6 Flamestrikes, mid-pull Conjure Mana Ruby (F4 `01:51.73`), and 0 CDs. **Fix:** Drink-walk behind tanks, open packs and Treant waves with Flamestrike R6 (`sp=10216`) → Arcane Explosion R6 (`sp=10202`) + Greater Cryoblast + Sapper inside AP/Eureka!, and conjure/buff strictly out of combat.

## What You Nailed

- **Proven 90–92 Single-Target Ceiling:** Posted 92 Gloomlurker (763.1 DPS, 52.1 CPM, 85.8% AB buff), 90 Battalion, 90 Stillwind, 86 Decay (55.3 CPM, 0.00s true gaps), and 83 Kathris—all without Mongoose, 6 enchants, or 5/5 Incineration.
- **100% Baseline Flask, Food & Core Elixir Uptime:** Maintained Supreme Power (`sp=17628`), stat Well Fed (`sp=1249520`), Greater Arcane (`sp=17539`), and Phalanx (`sp=1250920`) across 100% of every alive boss second.
- **Clutch Curse-Dispel Utility (8 Verified Clears):** Tied #1 raid dispeller on F14 Sylvestris (6 Ruination `sp=1272973` clears) and cleared Tortured Mind (`sp=1289435`) off both tanks back-to-back on F41 (`00:18.27`/`00:19.75`).
- **91.7% Clean Arcane Missiles Channels & Strong Boss Activity:** Completed 111/121 AM channels cleanly to all 5 waves (zero clips on F1, F7, F36, F41, F43) and held 94.2–98.3% active time across 9/13 bosses.

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **885.9** | 58 | 1,822.0 | 94.7% | 0% Mage Armor; 18.5s late to Wave 1; Evocated Wave 2; 3 MB drops |
| **F7** | Ancient of Decay | 1:13.7 | **786.4** | 86 | 1,290.9 | 94.2% | Crisp 0.20s pull & 55.3 CPM; forgot WA; 0 Purging pot; 4 AB cancels |
| **F9** | Time-Lost Battalion | 2:29.3 | **678.9** | 90 | 970.3 | 97.2% | Strong 90 despite 11 cancels (triple AW `01:15.86`, 1.42s AB abort) |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **652.8** | 72 | 1,048.9 | 97.7% | Tied #1 decurser (6 Ruinations); PoM 30.6s outside AP; 4 MB drops |
| **F20** | Priestess of the Eclipse | 1:35.7 | **624.4** | 71 | 1,095.4 | 89.1% | Late 6s Pyro froze 1st hit to `00:05.58`; 33.9 CPM; 0 Spellblasting pot |
| **F24** | Restoration of Ala'ro | 3:44.1 | **553.4** | 71 | 1,038.6 | 82.3% | Opened w/ 4× R2 Fireballs; held AP/Eur/WA to `02:52.06` (clipped Cryst #2) |
| **F27** | Tracker Stillwind | 2:10.9 | **755.7** | 90 | 1,089.7 | 96.3% | Clean 90 (41.7% FB crit); late Pyro, 6 R2 FBs, 3 MB drops |
| **F30** | Old Gloomlurker | 2:03.2 | **763.1** | 92 | 1,221.1 | 98.1% | Best parse (52.1 CPM, 85.8% AB, 3.75s gaps) despite 28.6s-late AP |
| **F36** | Gharalis the Abyssal | 1:29.7 | **623.0** | 65 | 956.0 | 82.5% | Mid-pull Fire Imbue + Wizard Oil (00:01–05s); AP at `00:57.31`; 8s Wail |
| **F41** | Kathris the Haunted | 2:13.8 | **705.9** | 83 | 1,234.2 | 97.2% | 0% Mage Armor; clutch double tank decurses; 20% AB miss; PoM 77s late |
| **F43** | Council of Thorns | 4:11.9 | **1,107.9** | 79 | 2,666.4 | 97.6% | 81s bare Mage Armor; tunneled Sendariel; skipped 2nd AP; 0 Cryoblast |
| **F44** | Nythus the Dreambound | 3:42.2 | **540.8** | 16 | 1,284.0 | 61.1% | Died `02:22.77` (7 Bramble ticks, 0 defensives); AP 5.07s late; 0% Draconic |
| **F46** | The Wild King | 3:40.1 | **573.6** | 54 | 995.9 | 98.3% | 0% Mage Armor/Cat/Pots/Gems; AP at `01:20.85` (0 AW in AP); 9 cancels |
| **BOSS** | **All 13 Bosses** | **33:00** | **713.3** | **71.3** | — | **91.4%** | **1.41M dmg (5.97% share), 1 death, 58 cancels, 23 MB drops, 45 R2 FBs** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **347.2** | — | — | **47.0%** | **394.5 DPS (22 real pulls); 5 zero-dmg pulls; F22 76.5s AFK; 60 R2 FBs** |

## Opener & Prep Checklist

**Sim APL Opener (`arcaneFireFill.apl.json`, 2/5 Accelerant + 5/5 Incineration):** `-2:00` Pre-pot Elemental Purging on F7/F30 → -4.8s Headmaster's Charge (`item=13937`/`sp=18264`) swap → -3.3s pre-cast Arcane Wrath R4 (`sp=1326082`) → 0.0s instant Fire Blast (`sp=10199`) → 2–3× Arcane Blast (`sp=1239700`) → stack `AP + Eureka! + WA + Spellblasting + PoM → Arcane Wrath` → full 5-wave MB Arcane Missiles / 6s Fire Blast / 3-stack Pyroblast / Scorch R7 filler (never R2 Fireball!). *AoE pulls (F1 Wave 1, F43):* `Flamestrike R6 → AP + Eureka! + Sapper + Greater Cryoblast → Arcane Explosion R6`.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:02.19` C AW | `00:06.09` AP+Eur+WA · 20.38 PoM→Pyro · 0 Pot | C+ | 0% Mage Armor; 2 MB overwrites (08.09, 17.06); R2 FB in AP; pre-Wave 1 AP |
| **F7** Decay | `00:00.20` B AW | `00:13.11` Eur+AP · 21.27 PoM→AW · **0 WA/Pot** | B- | No pre-cast; AB cancel (06.09); AP after AW at 1 AB; forgot WA & Purging pot |
| **F9** Battalion | `00:02.06` C Pyro | `00:13.65` AP+Eur+WA · 17.74 PoM→AW · 0 Pot | B- | Late 6s Pyro pre-cast; aborted 1.48s AB at 1.42s (09.43) for MB |
| **F14** Sylvestris | `00:00.35` B AW | `00:13.23` AP+Eur+WA · PoM 43.84 (late!) · 0 Pot | C | No pre-cast; AB cancel (06.30); 2 MB overwrites in AP (13.02, 16.68); PoM outside AP |
| **F20** Priestess | `00:05.58` C Pyro | `00:11.69` AP+Eur+WA · 19.28 PoM→AW · 0 Pot | D+ | Botched 6s Pyro froze 1st hit to 05.58s; 1.03s & 3.56s gaps inside AP |
| **F24** Ala'ro | `00:02.02` B R2 FB | Held AP+Eur+WA to `02:52.06` (172s!) | F | Opened w/ 4× R2 Fireballs (4th cancelled), AW at 19.64s, deleted 1st CD cycle |
| **F27** Stillwind | `00:02.61` C Pyro | Held AP+Eur+WA to `00:27.68` · PoM→Pyro 38.46 | C- | Late Pyro; MB overwrite (08.50→10.00); R2 FB cancel + 3w AM clip (23.89) |
| **F30** Gloomlurker | `00:02.10` C FB | Held AP+Eur+WA to `00:28.64` · PoM→AW 33.82 | C+ | Late pull + 1.71s lag into AW; AB cancel (20.88); still parsed 92 off C+ pull |
| **F36** Gharalis | `00:01.10` Imbue | Held AP+Eur+WA to `00:57.31` · PoM `01:09.02` | F | Mid-pull Fire Imbue (01.10) + Wizard Oil (02.39–05.35, 1st hit 08.29); R2 FB cancel |
| **F41** Kathris | `00:01.28` C Pyro | Held AP+Eur+WA to `00:42.94` · PoM `02:00.05` | C | 0% Mage Armor; Pyro delayed FB to 08.94s; lost 2nd Eureka!; R2 FB (elite tank decurses!) |
| **F43** Council | `00:04.09` C FB | Held AP+Eur+WA to `00:29.69` · PoM→FS `01:02.91` | D | 0% Mage Armor (81.2s); 4.09s late; tunneled Barkskinned Sendariel 13s; FS at 23.09s |
| **F44** Nythus | `00:01.64` B AW | AP+Eur+WA `01:30.91` (**5.07s late**!) · PoM 33.71 | C- | No pre-cast; 1.05s lag post-AW; blew PoM on FS (33.71); missed half of Dreamless Waking |
| **F46** Wild King | `00:00.53` B AW | Eur `01:10.82` (expired pre-AP!) · AP `01:20.85` | D+ | 0% Mage Armor & Cat; AB cancel (06.40); held AP 81s (lost 2nd AP/PoM, 0 AW in AP) |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Self-Buffs** | Supreme Power (`sp=17628`) 13/13 · Mage Armor 9/13 · Cat 2/13 | Keep **Mage Armor** (`sp=22783`) & **Cat Familiar** (`sp=1302303`, +12 stacking Int) up 13/13 |
| **Weapon & Imbues** | Parallax (+65 SP `ench=7662`) · Wizard Oil · **Fire Imbue** F36 | Run BOTH 2H slots: **Wizard Oil** (`ench=2627`) + **Scroll of Imbue Precision** (`item=277502`/`sp=1302310`, +14 Crit; or Accuracy `item=277494` under Hit cap) |
| **Food & Elixirs** | Well Fed (`sp=1249520`) + Greater Arcane + Phalanx · Mongoose 1/13 | Add **Mongoose** (`sp=17538`, +2% All Crit) 13/13 + **Fire Power** (`sp=7844`) + **Greater Mageblood** (`sp=1250948`) + **Cerebral Cortex** (`sp=10692`) / **Kreeg's Stout** (`sp=22790`); skip melee-only Chili |
| **Pots & AoE Tools** | 2 Major Mana · 2 Superior Mana (F43) · 0 Spellblasting/Runes/AoE | Pre-pot **Elemental Purging** (`sp=1252558`, -2:00 F7/F30), **Major Spellblasting** (`sp=1251932`) on short burns, **Major Mana** (`sp=17531`) + **Dark/Demonic Runes**, **Greater Cryoblast** (`sp=1302309`) + **Sapper** (`sp=13241`) |
| **Swap Trinkets** | Weakness Analyzer + Draconic Emblem (dark F36–F44) | Add **Cleansed Vilebranch Icon** (`item=270276`, 60.8% Top-20) & **Eye of the Beast** (`item=13968`, 30.8%); swap **Rune of the Dawn** (`item=19812`) strictly on F36/F41 and re-equip **Draconic** for F43/F44 (+70 SP!) |
| **Enchants** | 6 bare slots + Bracer Stamina +2 (`ench=41`) · Legs Focus (`ench=2544`) | Head/Legs **Rapidity** (`ench=2543`), Neck **+6 SP** (`ench=8218`), Chest **+10 Int** (`ench=1893`), Wrist **+16 SP** (`ench=7665`), Hands **+20 Arcane** (`ench=7647`), Feet **Speed +8%** (`ench=8737`), Back **+5 Res** (`ench=1888`) |
| **Gear & Talents** | 32/16/3 (5/5 Accel / 2/5 Incin) · 5pc Sorcerer's · Crit 14 | Respec **2/5 Accelerant / 5/5 Incineration**; push **110 gear Hit** (100 w/ 2pc T1); break 5pc w/ **Robe** (`item=14152`) + **Belt** (`item=18405`) of the Archmage or 6pc |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (347.2 Overall · 394.5 Real Pulls · 491.4s Real Dead Time)</summary>

Of 25 WCL trash segments (1,172.42s), 3 segments (F15, F16, F28: Lady Starsong / Elder Sendariel, 140.68s) are friendly NPC aura/RP logs (excluded from blame). Across the 22 real combat pulls (1,031.74s), Doubt averaged **394.5 DPS** (427.0 on 17 touched pulls) with 5 real zero-dmg pulls (78.42s), 11.46s avg opener delay (5.25s median), 60 Rank 2 Fireballs (295.1 dmg/cast) vs. 6 Flamestrikes (5,325 dmg/cast) and 75 Arcane Explosions (1,914 dmg/cast), 0 CDs/Evocations, and mid-pull housekeeping casts (F4, F19, F23, F25).

| Pull | Pack | Dur | DPS | Active | 1st Cast | True Gaps | Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 57.6 | 36.5% | **30.86s** | 30.9s | AFK 31s, then 10× R2 Fireball (`sp=143`); 2 cancels |
| **F4** | Druid of the Claw | 115.9s | 519.7 | 68.8% | 3.56s | 31.6s | 21 AE, 16 R2 FB, 2 FS; mid-pull Mage Armor (`01:44.36`) + Conjure Ruby (`01:51.73`) |
| **F5** | Druid of the Claw | 25.7s | 270.8 | 29.0% | **12.36s** | 12.4s | Missed half the pull; 2 cancels |
| **F6** | Druid of the Claw | 71.4s | 328.6 | 74.9% | 2.70s | 12.5s | 17× R2 Fireball, 0 AE, 1 FS |
| **F10** | Huntress | 3.2s | 376.2 | 45.7% | 0.28s | 0.0s | 2 AE; clean quick kill |
| **F11** | Blackthorne Sentinel | 39.4s | 410.0 | 57.0% | **12.85s** | 19.7s | Late opener + 4.25s tail idle |
| **F12** | Druid of the Claw | 38.9s | 405.2 | 62.7% | **13.21s** | 20.4s | 5 AE; late entry |
| **F13** | Druid of the Claw | 56.8s | 604.8 | 49.9% | 5.25s | 26.2s | 9 AE, 10 AM ticks; 1 cancel |
| *F15* | *Starsong / Sendariel* | *11.7s* | *0.0* | *0%* | *—* | *11.7s* | *Friendly NPC aura/RP segment* |
| *F16* | *Starsong / Sendariel* | *17.1s* | *0.0* | *0%* | *—* | *17.1s* | *Friendly NPC aura/RP segment* |
| **F17** | Blackthorne Sentinel | 28.9s | **0.0** | 0% | **28.86s** | 28.9s | Zero casts — completely missed real pack |
| **F18** | Ancient Protector | 30.4s | **0.0** | 0% | **30.36s** | 30.4s | Zero casts — missed consecutive real pack |
| **F19** | Elder Frostsaber | 83.8s | 576.6 | 36.4% | 8.46s | **48.3s** | 9 AE, 2 FS, 3 R2 FB; mid-pull Arcane Intellect (`00:56.80`) |
| **F22** | Snow Giant | 159.4s | **200.9** | 23.6% | **76.53s** | **113.7s** | **AFK first `01:16.53` of a 2m39s pull**; 2 cancels |
| **F23** | Stone Giant | 44.6s | 786.9 | 93.4% | 1.93s | 5.0s | Best trash pull; mid-pull Mage Armor (`00:34.53`) |
| **F25** | Blackthorne Ranger | 34.5s | 739.6 | 53.3% | 6.74s | 17.1s | 11 AE; mid-pull AI (`00:06.74`), whiffed Counterspell (`00:10.51`) |
| **F26** | Snow Giant | 16.7s | 200.2 | 35.4% | 9.61s | 9.6s | Late opener; 1 cancel |
| *F28* | *Starsong / Sendariel* | *111.9s* | *0.0* | *0%* | *—* | *111.9s* | *Friendly NPC aura/RP segment* |
| **F29** | Gloomlurker (pack) | 8.7s | **0.0** | 0% | 2.53s | 8.7s | Cast Blink (`00:02.53`) only — 0 dmg |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0% | 5.43s | 5.4s | Zero casts |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0% | 5.05s | 5.1s | Zero casts |
| **F37** | Ancient Protector | 95.7s | 394.2 | 76.8% | 5.04s | 38.3s | 7 R2 FB, 0 AE/FS; 13.21s gap (`00:51.81–01:05.02`) |
| **F38** | Stone Giant | 26.2s | 564.6 | 80.8% | 2.64s | 5.4s | 2 R2 FB; 1 cancel |
| **F39** | Druid of the Claw | 52.8s | 428.8 | 69.1% | 1.01s | 14.9s | 1 AM clip; cancelled AW (`00:19.61–00:29.52` 9.91s gap) |
| **F40** | Druid of the Claw | 33.9s | 774.3 | 93.2% | 1.75s | 7.0s | Clean opener (5 FB, 5 AE, 2 AW) |

</details>

<details>
<summary>Boss GCD Cadence, Cast Cancels, MB Drops, Miss Rates & Cooldown Audit (All 13 Bosses)</summary>

Calibrated at 20 gear Haste Rating (+2.0% Spell Haste → 1.48s hasted GCD; AW/FS 2.95s = 2 GCDs; 5-wave MB AM 2.50s = 1.69 GCDs). Subtracting active casts/channels from 668.78s raw >2.5s deltas yields **270.01s true boss dead-GCD time** (189.61s alive + 80.40s dead on F44). Note: Arcane Missiles R7 (`sp=10212`/`sp=10274`) is Phase 1 cap (zero downrank penalty). Raid-wide spell resists: **AB 6.79%** (15/221—20% F41, 16.7% F1, 10–11% F7/F20/F27/F30/F36/F43), **AM 3.48%** (12.2% F14, 8% F1), **FB 2.79%** (12.5% F1), **Pyro 2.78%** (20% F20, 16.7% F9). Total cancelled casts: **79** (58 boss + 21 trash, incl. 25 AB→MB panic-aborts = 30.13s).

| Fight | GCD Eff (CPM) | AB Up | True Gaps | Canc / Clip | MB Drop | AW / FB (Med) | CDs & Key Drift Receipt |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | 89.2% (46.9) | 61.9% | 0.00s | 2 / 0 | 3/8 | 7 (10.9s) / 8 (13.6s) | `00:06.09` AP+Eur+WA; 20.38 PoM→Pyro; 59.80 Ruby; `01:37.70` clipped Evo (4.32s) |
| **F7** | 84.4% (55.3) | 84.6% | 0.00s | 4 / 0 | 2/8 | 7 (10.0s) / 8 (9.2s) | `00:13.11` Eur; 13.22 AP; 21.27 PoM→AW; **WA unused** (8m45s after F1!) |
| **F9** | 75.7% (42.2) | 71.0% | 14.97s | **11** / 1 | 1/8 | 9 (15.0s) / 16 (8.5s) | `00:13.65` AP+Eur+WA; 17.74 PoM→AW; `01:13.81` Ruby; `01:14.26` Major Mana; 5.14s gap (`01:57.45`) |
| **F14** | 84.9% (48.1) | 78.6% | 4.19s | 4 / 1 | **4/13** | 12 (12.2s) / 13 (14.3s) | `00:13.23` AP+Eur+WA; PoM `00:43.84` (**30.6s outside AP**); 4.19s decurse move (`02:04.98`) |
| **F20** | 66.9% (33.9) | 69.7% | 18.39s | 4 / 1 | 0/3 | 7 (13.1s) / 11 (8.9s) | `00:11.69` AP+Eur+WA; 19.28 PoM→AW; 5.58s Pyro pull; 3.56s (19.51), 3.41s/3.04s Umbral moves |
| **F24** | 69.9% (41.2) | 56.3% | 45.32s | 5 / 1 | 1/14 | 14 (13.2s) / 19 (10.5s) | `02:46.90` Ruby; `02:52.06` AP+Eur+WA (**172s late!**); `02:57.31` PoM→AW; wave RP lulls (17.6s, 7.7s, 7.1s) |
| **F27** | 84.0% (44.9) | 78.9% | 8.32s | 2 / 1 | 3/9 | 10 (12.2s) / 13 (9.8s) | `00:27.68` Eur; 27.73 AP+WA; 38.46 PoM→Pyro; `01:56.06` Ruby; 3.09s Trap (`01:03.12`) |
| **F30** | 86.9% (52.1) | **85.8%** | 3.75s | 3 / 1 | 2/11 | 11 (10.3s) / 12 (8.5s) | `00:28.64` AP+Eur+WA; 33.82 PoM→AW; lone 3.75s gap (`00:42.00`) |
| **F36** | 69.9% (42.8) | 60.2% | 20.92s | 2 / 0 | 1/6 | 6 (12.0s) / 5 (18.1s) | `00:01.10` Fire Imbue + 05.35 Oil; 23.74/51.10 Blessed Water; 57.31 AP+Eur+WA; 10.87s tail (8s Wail) |
| **F41** | 81.8% (46.2) | 53.8% | 11.86s | 3 / 0 | 1/8 | 9 (13.1s) / 11 (12.7s) | `00:42.94` AP+Eur+WA; `01:11.74` Ruby; `01:29.18` Major Mana; PoM `02:00.05` (**77.1s outside AP**); 5.99s Soul Rip |
| **F43** | 80.7% (41.7) | 42.9% | 18.86s | 6 / 0 | 1/10 | 9 (27.0s) / 12 (19.2s) | `00:29.69` AP+Eur+WA (**no 2nd AP!**); `01:02.91` PoM→FS; `01:21.24` Mage Armor; 2 Superior Mana; `02:01.53` Evo; `02:45.49` Eur #2 |
| **F44** | 53.4% (33.7) | 48.6% | **84.04s** | 3 / 1 | 2/13 | 10 (12.0s) / 11 (8.5s) | `00:33.71` PoM→FS; `01:30.91` AP+Eur+WA (**5.07s late**); 80.40s dead (`02:21.84–03:42.24`); 0 Pots/Gems |
| **F46** | 76.9% (39.8) | 65.4% | 39.38s | **9** / **2** | 2/13 | 16 (13.0s) / 25 (8.4s) | `01:10.82` Eur (expired pre-AP!); `01:20.85` AP+WA; `01:22.95` PoM→Pyro; `02:00.38` Evo; 6.02s Fixate; **0 Pots/Gems/Runes** |

</details>

<details>
<summary>#1 Benchmark Decomposition (Bandalar, Council & Wild King) + F44 Death Forensics</summary>

Doubt was the raid's sole Arcane Mage (Barn Pew ran Fire 17/31/3). On **F1 Bandalar** and **F43 Council**, our faster kills (116.5s vs. 173.2s and 251.9s vs. 330.5s) naturally limited stacked Treant pad (7.0 vs. 14.0 avg AE targets on Council)—yet self-inflicted leaks (0% Mage Armor, late AoE start, skipped 2nd AP, 0 Greater Cryoblast/Sapper) still cost hundreds of DPS. On pure ST **F46 Wild King** (longer kill than #1!), the -422.3 DPS gap is 100% execution + prep + crit scaling.

| Metric | F1: Doubt vs. #1 Yurii Mage (i62) | F43: Doubt vs. #1 Texas Holdems (i63) | F46: Doubt vs. #1 Shio Brandrisk (i65) |
| :--- | :--- | :--- | :--- |
| **DPS / CPM** | 885.9 (46.9) vs. **1,822.0** (45.0) | 1,107.9 (41.7) vs. **2,666.4** (31.2) | 573.6 (39.8) vs. **995.9** (56.3) |
| **Gear Crit / Int** | Crit 14 / Int 470 vs. **Crit 70 / Int 454** | Crit 14 / Int 470 vs. **Crit 56 / Int 467** | Crit 14 / Int 470 vs. **Crit 56 / Int 473** |
| **Weapon Setup** | Parallax (+65 SP, 0 Scroll) vs. Sageblade (Revelation) + OH | Parallax (+65 SP, 0 Scroll) vs. Sageblade (Revelation) + OH | Parallax (+65 SP, 0 Scroll) vs. Sageblade (Revelation) + OH |
| **Primary Damage** | AE 319.5 (15c) vs. **1,266.2** (61c); Sapper/Cryo 0 vs. **53.6** | AE 702.2 (61c) vs. **1,894.4** (101c); FS 195.8 vs. **478.7**; Cryo 0 vs. **105.2** (4c) | AM 137.4 vs. **201.4**; AB 71.5 (65.4%) vs. **145.7** (83.6%); AW 148.3 vs. **180.2**; Scorch 0/R2 FB 10.0 vs. **62.2** (64.3% crit); Ignite 7.3 vs. **47.1** |
| **CDs / Mana** | 0% Mage Armor, Wave 2 Evo vs. 100% MA, 2 Major Mana, 1 Rune, 2 Gems | 1 AP/PoM, 67.8% MA, 2 Sup Mana vs. **2 AP/PoM**, 94.7% MA, 3 Major Mana, 2 Runes, 2 Gems, Robe | 1 AP/PoM, 0% MA, 0 Pots/Gems/Runes, 8s Evo vs. **2 AP/PoM**, 100% MA, Spellblasting + Major Mana + Rune + Ruby + Robe + Kreeg's + Innervate |

#### F44 Nythus Death Receipt (`02:22.77`, 16 Parse — 844 Overkill, 100% Survivable)

| Time | Event | HP (5,645 max) | Forensic Note |
| :---: | :--- | :---: | :--- |
| `02:08.79` | C Arcane Blast → procs MB (`sp=400589`) | 5,343 | Queued AB (`02:08.81`) and **overwrote MB** at `02:10.31` |
| 02:11.04–12.04 | C Arcane Missiles (clipped 3/5 waves) | 5,059 | Bramble grips Doubt; 3.65s cast freeze |
| 02:13.77–15.26 | Crushing Brambles (`sp=1271000`) Ticks 1–2 (1,203 ×2) + Rootbound (180) | 2,473 | Zero defensives pressed |
| 02:15.69–16.76 | C Escape Artist (`sp=20589`) + Tick 3 (1,203) + Flash Heal (+1,099) | 2,209 | Escape Artist fails vs. destructible NPC; 1st hit on Bramble at `02:17.19` (FB) |
| 02:18.26–19.77 | Tick 4 (1,203 → **866 HP**) → starts 2.95s AW (`02:18.66`) → Regrowth (+2,027) + Tick 5 | 1,690 | Healers poured 3,354 direct healing over 5.0s; still 0 Pot/HS/Mana Shield |
| 02:21.27–22.77 | Tick 6 (1,203 → **307 HP**) → AB start (`02:21.84`) → Tick 7 (359 + **844 overkill**) | **0 (DEAD)** | 7 ticks (8,421 dmg) over 9.00s; any 1 Healing Pot, Healthstone, or Mana Shield saves |

</details>

<details>
<summary>Talent Tree Comparison vs. Live #1 Meta (32/16/3 Fire Tier 1 Split)</summary>

| Talent / Spell | Doubt (32/16/3) | #1 Arcane Meta (32/16/3, 98.9% Top-20) | Verified Classic+ Forever Impact |
| :--- | :---: | :---: | :--- |
| **Accelerant** (`sp=11069`) | 5/5 (-0.5s) | **2/5 (-0.2s → 3.3s AW)** | Only needed 5/5 to force Level-6 R2 Fireball to 1.48s; unnecessary for native 1.48s Scorch |
| **Incineration** (`sp=18459`) | 2/5 (+4% crit) | **5/5 (+10% crit)** | Gives +6% extra flat crit to 215 Fire Blasts, 221 Arcane Blasts (200% crit!), & Scorch |
| **Conserve Filler** | R2 Fireball (`sp=143`, 105×) | **Scorch R7** (`sp=10207`) | 889.5 avg @ 64.3% crit (Shio) vs. 399.2 @ 9.3% crit; fuels 3-stack Pyro & Ignite |
| **Precision** (`sp=29438`) | 3/3 (+6% Hit) | **3/3 (+6% Hit)** | Correct; pair w/ 110 gear Hit Rating (100 w/ 2pc T1) for true 100.0% zero-miss cap |

</details>
