# Syntak Arrow — Marksmanship Hunter Hyjal Summit Review

**Verdict:** You led the entire 20-man raid with a **95.5 avg parse** (eleven 95–99s, two 99s, 0 deaths across 38 fights, 888.1 Boss DPS), fixed your Barrow Deeps prep leaks, and logged 0.00s true idle on 6/13 bosses. Closing the 10–37% gap to Zone 3002 #1 benchmarks comes down to four self-inflicted leaks: F43 Council's 79-parse collapse (0 CDs, 3/7 Treant Traps, Barkskin tunneling), F24/F44 cooldown blunders (CDs at `3:41.11` with 2.94s left; BHB on a 5.07s Bramble + Volley in Rapid Fire + 0 CDs in Dreamless Waking), zero trash CDs/Sappers across 25 pulls, and missing stackable Forever consumables, Hyjal swap trinkets, and Gift of the Wild on F1–F24.

## Priority Fixes

1. **Fix F43 Council of Thorns (79 → 95+, +300–450 DPS on Council):** **Proof:** Against #1 Miescha White (1,441.1 DPS in identical ilvl 63 pre-BiS), you cast 0 Rapid Fire / 0 Elune's Light / 0 BHB, tunneled 153 casts (108 Mave, 45 Sendariel) through 12× Barkskin (`sp=1289128`, 95.66% up, every 20.6s) outside Emerald Weakness (`sp=1289126`, 3 procs vs 85.3%—crashing Auto avg to 404.0, Multi to 500.9, Arcane to 477.6), trapped only 3/7 Treant waves (`1:06.34`, `3:26.68`, `4:00.61`—a 140.3s drought, 67.5 vs 314.6 DPS = -247.1 DPS), skipped Wave 5 (`2:36.60`) with Volley, and snapped Tranq Shot (`sp=19801`) on Tiger's Fury (`sp=1289238`) +20.78s (`1:32.22→1:53.00`) and +18.17s (`2:42.66→3:00.83`) late. **Fix:** Stand on Sendariel's Treant stack for Emerald Weakness, swap off Barkskin, drop Explosive Trap (`sp=14317`, 30s CD) on all 7 waves (35.2s cycle), bind `/cast [@focus] Tranquilizing Shot`, swap in Chained Essence of Eranikus (`item=10455`, +37.6 DPS on #1, +15% Lone Wolf), and consider Flask of Distilled Wisdom (`sp=17627`) if AoE mana runs dry.
2. **Run the -24s `turret.apl.siml` Pull Checklist on Every Boss (+20–45 DPS on 6 Bosses):** **Proof:** Six bosses missed pre-cast Sniper Shot (`sp=1310786`), four burned pull GCDs on Hunter's Mark (`sp=14325`, F30/F36/F44/F46) or Track (F36 `0:03.86`, F46 `0:02.39`), F36 Gharalis engaged in Aspect of the Cheetah (`sp=5118`, 0.55%), F43 double-cast Hunter's Mark in 1.66s (`5.63s→7.29s`), applied 4 Stings (APL caps at 3), and delayed 1st Multi-Shot (`sp=2643`) to `0:13.08`, and F24 Ala'ro started with a 6.27s pull nap (5.32s Glaive already out), `0:07.83` Aimed cancel, and `0:16.17` HMark (56.8% uptime). **Fix:** At -24s toggle exact boss Track (`sp=24293`), -22s Hunter's Mark, -20s verify Aspect of the Hawk (`sp=14322`), -3.48s pre-cast Sniper Shot on ST pulls, and press Multi-Shot on GCD #1 on instant ≥2-target pulls (F43, F24).
3. **Stop Deleting 3-Minute Burst Cycles & Hit F44 Dreamless Waking (+60–130 DPS on F24/F43/F44/F46):** **Proof:** Holding Rapid Fire (`sp=3045`) + Elune's Light (`sp=1259799`) past `0:20` on 10/13 bosses deleted full 2nd cycles on F43 (0/2 in 4:12), F46 (held to `1:49.57`), and F24 (popped at `3:41.11` with 2.94s left, 1.31% up!), while F44's `0:32.15` dump left 0 CDs for `1:25.84–1:35.84` Dreamless Waking (`sp=1270648`, +100% dmg after `0:55.83` Unstable Dream `sp=1270643`—where Volley `1:22.67–1:28.58` ate 2.74s of double damage!) and clipped 2nd RF at `3:35.81` (6.4s left). **Fix:** Pop RF+Elune at `0:05` & `3:05` on all >3:20 fights (F43 `0:15`/`3:15` outside Volley; F24 `0:05`/`3:05` post-Crystallize `sp=1293889`), and align Major Frenzy + staggered BHB directly into F44 `1:25.84` Dreamless Waking (or stack all 4 on <3:00 kills)—never Volley during double damage.
4. **Unbind Blackhand's Breadth (`sp=1318944`) From Your Burst Macro (+25–50 DPS + Raid Crit):** **Proof:** Because BHB (5m CD, 20s +5% Crit / +10% Orcs & Ogres) is a shared single-instance enemy debuff, macroing it onto RF+Elune wasted it on a 5.07s Crushing Bramble (F44 `0:32.15`, 2.28% up), overwrote teammates on F7 (4 raid casts = 32.51s up), F20 (25.36s), and F46 (50.82s), and went dark for 29.28 straight minutes (1,756.9s: 0 casts on F36, F41, F43—7.94% raid Council BHB). **Fix:** Move BHB to a boss-only key on a staggered 20s raid call and cast it every 5 minutes.
5. **Never Channel Volley (`sp=14295`) Inside Rapid Fire (`sp=3045`) (+20–40 DPS on F1 & F44):** **Proof:** Volley (6.0s channel, 30s CD) pauses Auto Shot (`sp=75`) and scales with spell haste only, yet you burned 6.35–8.5s of Rapid Fire firing zero Auto Shots on F1 (`0:29.21` RF → melee Sapper/Trap + `0:38.18` Volley) and F44 (`0:32.15` RF → `0:32.85` Volley). **Fix:** Finish Volley first, then pop Rapid Fire on clean ranged uptime.
6. **Rip Cooldowns & Sappers on Long Trash Gauntlets (+120–200 Trash DPS, Saves 30–60s Pace):** **Proof:** You fired 0 RF, 0 Elune's Light, 0 BHB, and 0 Goblin Sappers (`sp=13241`) across all 25 trash pulls (19:32), averaging 7.6m between 3m CDs (6.51–15.91m gaps: `F41→F44` 15.91m, `F20→F24` 10.29m, `F1→F7` 8.60m, `F14→F20` 8.42m, `F36→F41` 7.59m, `F9→F14` 7.53m, `F27→F30` 6.51m), with 0 Volleys on 112s F28 (3 Cheetah→Hawk swaps = 17.1s gaps) and 0 casts on F15. **Fix:** Rip RF+Elune+BHB+Sapper at pull start on every ≥45s gauntlet (F3, F4, F6, F13, F19, F22, F23, F28, F37, F39 = 847.2s / 72% of trash)—they still reset before the next boss—and Volley F28 / Multi-Shot F15.
7. **Stack Forever's 4 Missing Free Consumables, Dark Runes & Dynamite to Unlock Major Frenzy (+40–65 Boss DPS):** **Proof:** Missing Greater Mageblood Elixir (`item=250341`, `sp=1250948`, +20 MP5 = +240 mana/min), Strike of the Scorpok (`item=8412`, `sp=10669`, +25 Agi), Elixir of Minor Force (`item=247755`, `sp=1245249`, +1 Phys Dmg), and Rumsey Rum Black Label (`item=21151`, `sp=25804`, +15 Stam) on 0/13 bosses forced 10/13 Restore Mana (`sp=17531`, 2× on F46) vs only 4/13 Major Frenzy (`sp=1251940`—and 2.36–2.62s late on F7/F20!), 0 Dark Runes (`sp=27869`) on F1/F9/F30, and only 3 boss Dense Dynamites (`sp=23063`; 0 on F1 vs #1 +17.2 DPS, 0 on F46 vs #1 2× SAF-T Clever Dynamite `sp=1269282`). **Fix:** Keep P1 BiS Lesser Mana Oil (`item=20747`, `sp=25120`, `ench=2625`, +10 MP5; Brilliant Mana Oil `item=20748` is P2 ZG-locked) + Swiftfeather Arrows (`item=274387`, 24.5 DPS vs Thorium `item=18042` 17.5 DPS), stack all 4 missing elixirs + Dark Runes so Major Frenzy syncs at 0.0s with RF+Elune, throw Dynamite every 60s, and pre-pot 5m Potion of Beast Slaying (`item=250955`, `sp=1252559`, +180 RAP) at `-1:30` to `-1:55` on F14/F30.
8. **Respect `turret.apl.siml` ST Priority (`SrS → Arcane → Aimed → Sniper`) & Tighten Aimed/Sniper Cadence (+25–45 Boss DPS):** **Proof:** Arcane Shot R8 (`sp=14287`, 4.5s CD, 196+10.5% RAP) outranks shared-6s Aimed Shot R6 (`sp=20904`) and 15s Sniper Shot R3 (`sp=1310786`) is bottom filler, yet you inverted Aimed ahead of SrS (`sp=13555`, +3.22s late Rapid Recuperation `sp=1242512`) and Arcane (+1.74–3.24s) on F27/F41, hardcast Sniper blocking Arcane on F36 (8.40–11.07s, +1.20s) and F44 (6.99–10.48s, +2.24s), drifted ST Aimed averages to 9.1–9.7s (F20 9.7s, F44/F46 9.6s, F27 9.2s, F36 9.1s), and left 40.9s/42.8s Sniper gaps on F46 (1.9 CPM). **Fix:** Always cast `SrS → Arcane → Aimed` before Sniper Shot, tighten Aimed to 7.7–8.1s (+3–5 casts/boss), and only downrank to Aimed R1 (`sp=19434`, 75 mana) + SrS R4 (`sp=13551`, 80 mana) if truly going dry (`mana% < remaining_time% - 20%`).
9. **Cut 60 Mid-Fight Cancels (42 Boss / 18 Trash) & Clean Up F24 Ala'ro (+15–35 DPS):** **Proof:** Forever has zero stationary Auto-Shot clipping (500ms / RangedHaste = 0.435s Quiver, 0.335s Quick Shots, 0.239s RF+QS), yet movement cancelled 27 Auto wind-ups, 9 Aimed, 4 Sniper, and 2 Multi-Shots on bosses—worst on F44 (8: Aimed `0:30.48`, `1:21.79`, `3:02.33` + 5 Auto), F24 (6 + 15.35s P1 swap gaps `1:14–1:44`, 0 Traps, Sniper into `2:25.49` Crystallize), F46 (6: `0:38.55` Sniper, `1:43.20` Aimed, `3:25.54` Multi + 3 Auto), F20 (4 incl. `0:12.56` Auto in RF), and F9 (consecutive Sniper cancels `0:52.48`/`0:54.95` + 4.86s tail idle `2:24.41–2:29.28` with Archers alive). **Fix:** Move strictly during the 1.47–1.91s reload after Auto Shot releases, keep F24 HMark ≥95%, trap P2 waves, and Multi-Shot adds during Crystallize (`2:25.49`, `3:06.84`).
10. **Bag All 4 Hyjal Swap Trinkets, Call Out Gift of the Wild & Target T1 / 16/32/3 Ceiling (+40–90 DPS):** **Proof:** Zero swaps logged on F1/F24/F46 while Flame Lash (`sp=27655`) still procced 7× (14.3 DPS) on F36 and 6× (8.6 DPS) on F41 with 0 BHB (keeping Wyrmthalak instead of Seal of the Dawn + BHB, run by 85%/80% of Top-20!); Gift of the Wild (`sp=21850`, +16 All Stats = +52.8 RAP / +0.33% Crit / +264 Mana w/ Careful Aim+Kings) sat at 0% on F1–F24; and #1 Wild King Tree Ranger beat Lone Wolf by +342.1 DPS in 16/32/3 Pet+Hawk with just 2pc T1. **Fix:** Swap Seal of the Dawn (`item=13209`, +78 AP vs Undead) + BHB on F36/F41, Cleansed Vilebranch Medallion (`item=270275`, +42 AP + 7 Hit, 25.8% Top-20, 4 #1s), Wild God's Favor (`item=278487`, +90 AP vs Beasts, #1 F14), and Eranikus (`item=10455`, F1/F43); demand GotW before pull 1 (Moonkin `sp=24907` / LotP `sp=24932` already share +3% raid-wide Ranged Crit, and Battle Shout `sp=11551` gives 0 RAP); chase Wildstalker T1 (2P `sp=1300945`, 3P `sp=1301012`, 4P `sp=1301078`/`sp=1335843`, 5P `sp=1301252` 5.0s Aimed/Multi CD); and bookmark 16/32/3 Cat + Summon Hawk (`sp=1293241`, HHA cycle) for pure-ST #1 runs.

## What You Nailed

- **#1 Raid Parse Average (95.5) & 0 Deaths Across 38 Fights:** Eleven 95–99 parses (99 Battalion/Sylvestris, 98 Bandalar/Priestess, 97 Decay/Stillwind/Gloomlurker/Gharalis, 96 Kathris/Wild King, 95 Nythus) while solo-carrying Hunter's Mark (95.4–100% on 12/13), Trueshot Aura, and Tranq Shot.
- **Elite True-Idle & Prep Turnaround:** 0.00s true idle on 6/13 bosses (72.58s total across 33m after stripping 86.64s Volley + 3.48s F46 Sniper), 100% Flask (`sp=1293741`) / +20 Agi Food (`sp=1248420`) / Mongoose / Juju Might / Phalanx / P1 BiS Lesser Mana Oil, 0 missing permanent enchants, and 81.2–96.4% Rapid Recuperation (`sp=1242512`).
- **Dynamic Mid-Fight Tracking Swaps (`sp=24293`):** Flawless live swaps on F9 Battalion (`Hum 23.3% → Giants 24.8% @ 0:34.73 → Drag 51.9% @ 1:11.77`) and F14 Sylvestris (`Hum 32.8% → Beasts 67.2% @ 0:48.64`) plus 7/13 crisp pre-pull Sniper Shot openers.
- **High-IQ Trash Shadowmeld (`sp=20580`) Drink-Tech:** 14 combat-drops on chain-pulled gauntlets (F4, F19, F22, F37) powered 763.8 Trash DPS (895.5k dmg) with 1,019–1,262 DPS peaks (F17, F25, F40).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **1,109.2** | 98 | 1,425.8 | 97.8% | 0.36s idle; RF (`0:29.21`) hit melee/Volley; 0 Frenzy/Dyn/GotW |
| **F7** | Ancient of Decay | 1:13.7 | **904.5** | 97 | 1,200.1 | 97.7% | Cleanest ST (0 gaps/cancels, A opener); BHB overlap; 0% GotW |
| **F9** | Time-Lost Battalion | 2:29.3 | **845.8** | 99 | 949.1 | 95.3% | Elite 3-way Track swaps; 2 Sniper cancels (`0:52–0:55`); 4.86s tail |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **986.8** | 99 | 1,186.7 | 98.5% | 0 gaps, clean Hum→Beast Track (`0:48.64`), 13 Multi; 0 Frenzy/GotW |
| **F20** | Priestess of the Eclipse | 1:35.7 | **935.8** | 98 | 1,312.7 | 97.4% | 0 gaps, `0:11.01` CD+Frenzy stack; 4 cancels (`0:12.56` RF Auto) |
| **F24** | Restoration of Ala'ro | 3:44.1 | **679.6** | 93 | 1,000.4 | 89.4% | Grade F opener (6.27s nap); CDs at `3:41.11` (2.94s left!); 56.8% HM |
| **F27** | Tracker Stillwind | 2:10.9 | **834.1** | 97 | 1,038.5 | 98.5% | 7 Sniper/13 Aimed (9.2s avg); Freezing Trap `1:06.00`; CDs `1:37.25` |
| **F30** | Old Gloomlurker | 2:03.2 | **853.6** | 97 | 1,228.0 | 96.8% | 0 gaps, 10 Multi + Sapper; pull HMark GCD; 0 Frenzy/DR/Traps |
| **F36** | Gharalis the Abyssal | 1:29.7 | **798.0** | 97 | 996.6 | 89.7% | Pulled in Cheetah (0.55%) + Track GCD; 0 BHB; `1:20.03` Wail stun |
| **F41** | Kathris the Haunted | 2:13.8 | **832.1** | 96 | 1,086.4 | 98.0% | 0 gaps, `0:08.54` RF+Elune; 0 BHB (Wyrmthalak on Undead!); 0 Frenzy |
| **F43** | Council of Thorns | 4:11.9 | **909.1** | 79 | 1,441.1 | 98.7% | 0 RF/Elune/BHB; 153 Barkskin casts; 3/7 Treant Traps (-247 DPS) |
| **F44** | Nythus the Dreambound | 3:42.2 | **1,012.0** | 95 | 1,272.0 | 98.4% | BHB on 5.07s Bramble; Volley in RF & `1:25.84` Dreamless; clipped 2nd RF |
| **F46** | The Wild King | 3:40.1 | **892.9** | 96 | 1,235.0 | 98.6% | 0 true idle; pull HMark+Track; RF held to `1:49.57` (lost #2); 2× MP |
| **BOSS** | **All 13 Bosses** | **33:00** | **888.1** | **95.5** | 1,182.5 | **96.2%** | **#1 raid parse (1.76M), 0 deaths, 72.58s true idle, 42 cancels** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **763.8** | — | — | **82.8%** | **895.5k dmg, 14 Shadowmeld drinks; 0 RF/Elune/BHB/Sapper all night** |

## Opener & Prep Checklist

**Sim APL Opener (`turret.apl.siml`):** -24s Track <Type> → -22s Hunter's Mark → -20s Aspect of the Hawk → -3.48s Pre-cast Sniper Shot → `0:00.00 SrS` → `0:01.50 Arcane` → `0:03.00 Aimed` → `0:05.00 RF + Elune's Light + Major Frenzy` *(stagger BHB)* → `Arcane → Aimed → Sniper` *(lowest ST filler)*. *Multi-target (≥2, F43/F24):* `0:00 Multi-Shot` → SrS (≤3 targets) → Explosive Trap + Sapper → Multi-Shot on 6s CD → Volley (≥4 stacked, never inside RF).

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | 1.48s SS+SrS | Held to `0:29.21` · 0 Frenzy | B+ | Clean ST order; Arcane drifted 2.0s; `0:29.21` RF hit melee+Volley |
| **F7** Decay | 0.54s Auto (2.54s SS) | RF+Elune+BHB `0:13.58` · Frenzy `0:16.20` | A | Cleanest pull (0 cancels); 0.9s late SS; Frenzy 2.62s late + BHB overlap |
| **F9** Battalion | 1.56s SS+SrS | Held to `1:37.98` · 0 Frenzy | B+ | Sharp pre-cast; 1.12s pause before Aimed (5.66s); 0 Frenzy |
| **F14** Sylvestris | 1.12s Auto (2.60s SS) | Held to `1:11.78` · 0 Frenzy | B+ | ST pull right (Stormwraith phased to `0:40.84`); late SS; 2.92s Arcane drift |
| **F20** Priestess | 0.77s Auto (2.13s SS) | RF+Elune+BHB `0:11.01` · Frenzy `0:13.38` | A- | Strong `0:11` stack; cancelled Auto (`0:12.56`) inside RF; Frenzy 2.36s late |
| **F24** Ala'ro | **6.27s SrS** | RF+Elune+BHB **`3:41.11` (2.94s left!)** | F | 6.27s nap; Aimed cancel (7.83s); Aimed over Multi; HMark 16.17s |
| **F27** Stillwind | 0.82s Auto (1.23s SS) | Held to `1:37.25` · 0 Frenzy | B | Crisp SS, then inverted Aimed before SrS (+3.22s) & Arcane (+1.74s) |
| **F30** Gloomlurker | 1.00s HMark | Held to `0:56.54` · 0 Frenzy | C+ | Pull HMark GCD; skipped SS; Auto cancel (4.91s); crisp 14.03s Multi add |
| **F36** Gharalis | 0.85s HMark | RF+Elune `1:01.34` · Frenzy `1:01.58` · **0 BHB** | C- | Started in Cheetah; pull HMark + Track (3.86s); Sniper blocked Arcane 1.2s |
| **F41** Kathris | 1.16s Auto (1.74s SS) | RF+Elune `0:08.54` · **0 BHB** · 0 Frenzy | B | Crisp `0:08.54` RF+Elune; inverted Aimed ahead of SrS & Arcane (+3.24s) |
| **F43** Council | 1.38s Auto (1.90s SrS) | **0 RF · 0 Elune · 0 BHB · 0 Wave-1 Trap** | D | Double HMark (`5.63→7.29s`), 4 Stings, 1st Multi at 13.08s (2 lost CDs) |
| **F44** Nythus | 0.74s HMark | Held to `0:32.15` (5s Bramble + Volley!) | C- | Pull HMark; skipped SS; Sniper blocked Arcane (+2.24s); Bramble disaster |
| **F46** Wild King | 0.74s HMark | Held to **`1:49.57` (lost 2nd cycle!)** · 2× MP | C | Pull HMark + Track (2.39s); no pre-SS (14.88s); deleted 2nd 3m CD cycle |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | 13/13 Natural Aggression (`sp=1293741`) | Keep (+2% Crit); optional **Natural Accuracy** (`sp=1293740`, +2% Hit) or **Distilled Wisdom** (`sp=17627`) on F43 |
| **Weapon Oil & Ammo** | Lesser Mana Oil (`ench=2625`) · Check arrows | **KEEP Lesser Mana Oil** (`item=20747`, +10 MP5 = P1 BiS; Brilliant `item=20748` is P2 ZG); confirm **Swiftfeather Arrow** (`item=274387`, 24.5 DPS) in `item=18714` |
| **Food & Elixirs** | +20 Agi (`sp=1248420`), Mongoose, Juju Might, Phalanx | Add 4 free stackables: **Greater Mageblood** (`sp=1250948`, +20 MP5), **Scorpok** (`sp=10669`, +25 Agi), **Minor Force** (`sp=1245249`), **Rumsey Rum** (`sp=25804`); skip melee Chili (`sp=15851`) |
| **Pots & Explosives** | 4/13 Frenzy, 10/13 Mana Pot, 3 boss Dyn, 0 trash Sapper | Stack Mageblood + **Dark Rune** (`sp=27869`) to run **Major Frenzy** (`sp=1251940`), **Beast Slaying** (`sp=1252559`) pre-pot F14/F30, **Dense/SAF-T Dynamite** (`sp=23063`/`sp=1269282`) on 1m CD + trash Sappers |
| **Swap Trinkets** | Static Wyrmthalak + BHB (0 swaps logged) | Bag **Seal of the Dawn** (`item=13209`, F36/F41 w/ BHB), **Vilebranch Medallion** (`item=270275`), **Wild God's Favor** (`item=278487`, F14), **Eranikus** (`item=10455`, F1/F43) |
| **Enchants & Set** | 0 missing perm enchants (BiS Agi/Stats/+2% Scope); 0pc T1 | Optional **Nature Mantle** (`item=18172`/`ench=2486`, +5 NR) on shoulders & **Boots Speed +8%** (`ench=8737`; never nerfed `ench=911` +4%); target **Wildstalker 5pc T1** (`sp=1301252`) |
| **Talents** | 5/41/5 Lone Wolf (`sp=415370`) | **Exact P1 Raid BiS** (73.8% Hyjal Top-20, 86.4% #1 wins); bookmark 16/32/3 Cat + **Summon Hawk** (`sp=1293241`) for pure-ST #1 ceilings |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (763.8 DPS · 895,528 Dmg · 0 RF/Elune/BHB/Sapper · 14 Shadowmelds)</summary>

Strong cleave mix (Serpent Sting 231.6k / 142c, Multi-Shot 203.7k / 116c, Auto Shot 194.8k / 361s, Volley 147.3k / 17c, Arcane 55.6k, Explosive Trap 31.2k / 8c, Dense Dynamite 6.8k / 2c) and 14 Shadowmeld (`sp=20580`) drink-drops (F4, F19, F22, F37), undercut by 0 trash CDs/Sappers and 159.05s true idle (263.89s raw >2.5s gaps).

| Trash Bucket | Pulls (Fight IDs) | Dur | DPS Range | Forensic Findings |
| :--- | :--- | :---: | :---: | :--- |
| **10 Long Pulls (≥40s, 0 CDs)** | F3 (54s), F4 (116s), F6 (71s), F13 (57s), F19 (84s), F22 (159s), F23 (45s), F28 (112s), F37 (96s), F39 (53s) | 847.2s | 484–1,064 | **72% of trash time** with 0 RF/Elune/BHB/Sapper. F22 (159.4s, 640 DPS), F4 (115.9s, 657 DPS), F28 (111.9s, 655 DPS, **0 Volleys**, 3 Cheetah→Hawk = 17.1s gaps), F37 (95.7s, 741 DPS) were free burst windows (F13/F19 hit 1,000+ DPS). |
| **11 Active Short/Mid Pulls (3–39s)** | F5, F10, F11, F12, F16, F17, F18, F25, F26, F38, F40 | 294.4s | 275–1,262 | Elite bursts: F40 Claw (**1,262.3 DPS**, 95.6% active, ET+Vol+Dyn), F17 Sentinel (**1,071.6 DPS**), F25 Ranger (**1,018.8 DPS**), F11 Sentinel (**905.5 DPS**); F10 (3.21s stray Huntress) trivial. |
| **4 Zero-Damage Pulls (0 Casts)** | F15 (11.65s), F29 (8.72s reset), F33 (5.43s), F35 (5.05s) | 30.9s | 0.0 | Sub-12s resets/micro-packs (2.6% of trash time; F15 15s pre-F16, F29 87s pre-F30); tagging F15 with 1 Multi-Shot adds free cleave. |

</details>

<details>
<summary>Boss GCD Cadence, Cancels, Core CD Drift & True Idle Audit (All 13 Bosses)</summary>

Raw boss >2.5s gaps = 162.70s = **86.64s** active Volley channels (14 across 6 bosses) + **3.48s** F46 Sniper Shot cast (`3:12.48–3:15.96`) + **72.58s True Idle**. Theoretical ST MM GCD ceiling sits at ~80–85% (no 0-CD filler).

| Fight | GCD Eff | True Idle | Cancels | Sniper / Aim+Mul / Arc | Auto CPM | CDs / Pots / Utility | Key Drift / Gap Receipt |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **F1** | 80.1% | 0.36s | 1 (`0:47.48` SS) | 5 / 4+11 (7.4s) / 17 (7.0s) | 22.7 | RF+El+BHB `0:29.21`; 1 MP, 1 Sap, 2 ET, 2 Vol | RF overlapped melee Sap/ET (`0:29.51/29.89`) + Volley (`0:38.18`); 98.1/89.7% HM/SrS |
| **F7** | 80.3% | 0.00s | 0 | 4 / 8+1 (8.1s) / 15 (5.0s) | 31.7 | RF+El+BHB `0:13.58`; **Frenzy `0:16.20`** | Cleanest ST fight; raid BHB overlapped (32.51s / 4 casts); 100/89.7% HM/SrS |
| **F9** | 75.8% | 7.55s | 5 (`0:52.48/54.95` SS, 3 Auto) | 4 / 8+10 (7.9s) / 23 (6.4s) | 25.7 | RF+El+BHB `1:37.98`; 1 MP, 1 Sap (`2:24.22`), 1 Vol | `2:13.03–2:15.72` (2.69s swap) + `2:24.41–2:29.28` (**4.86s tail idle**); 95.4/100% HM/SrS |
| **F14** | 79.0% | 0.00s | 1 (`0:41.39` AS) | 7 / 6+13 (7.7s) / 25 (6.0s) | 29.9 | RF+El+BHB `1:11.78`; 1 MP (`0:59`), 1 DR (`2:16`) | 0 gaps; clean Hum→Beast Track (`0:48.64`); 100/96.4% HM/SrS |
| **F20** | 75.2% | 0.00s | 4 (`0:12.56/22.39` Auto, AS, MS) | 5 / 9+1 (**9.7s**) / 19 (5.1s) | 27.6 | RF+El+BHB `0:11.01`; **Frenzy `0:13.38`** | Cancelled Auto (`0:12.56`) inside RF; Aimed drifted 9.7s; 100/90.5% HM/SrS |
| **F24** | 57.5% | **34.35s** | 6 (`0:07.83` AS, 5 Auto) | 1 / 10+14 (9.0s) / 26 (8.4s) | 22.2 | **`3:41.11` (2.94s left!)**; 1 MP, 2 DR, 1 Sap, 1 Vol, **0 ET** | `0:00–6.27` nap, `1:14–1:44` (15.35s swaps), `1:49.76–2:02.48` (12.73s P1→P2); **56.8% HM** |
| **F27** | 78.2% | 3.82s | 1 (`1:56.55` AS) | 7 / 13+1 (**9.2s**) / 26 (5.1s) | 28.9 | RF+El+BHB `1:37.25`; 1 MP (`1:35.35`), 1 DR (`0:52.26`) | `1:04.55–1:08.37` (3.82s Freezing Trap CC @ `1:06.00`); 98.5/89.9% HM/SrS |
| **F30** | 73.1% | 0.00s | 2 (`0:04.91/44.74` Auto) | 4 / 5+10 (7.7s) / 21 (5.9s) | 27.8 | RF+El+BHB `0:56.54`; 1 MP (`1:29.46`), 1 Sap (`0:36.45`), 0 ET | 0 gaps; pull HMark + 4.91s Auto cancel; 99.2/86.1% HM/SrS |
| **F36** | 67.2% | 12.39s | 2 (`0:45.53` AS, `0:47.24` Auto) | 3 / 8+0 (**9.1s**) / 15 (5.2s) | 27.4 | RF+El `1:01.34`, **Frenzy `1:01.58`**, **0 BHB**; pre-Immo | `0:47.24–0:50.01` (2.76s phase) + `1:19.59–1:29.22` (9.63s, `1:20.03` Piercing Wail `sp=1287735` 8s stun) |
| **F41** | 73.7% | 0.00s | 1 (`0:49.48` Auto) | 6 / 12+4 (8.2s) / 24 (5.6s) | 27.4 | RF+El `0:08.54`, **0 BHB**; 1 MP, 1 DR, 1 Sap, 1 ET | 0 gaps; Wyrmthalak stayed on Undead (6 Flame Lash); 100/87.2% HM/SrS |
| **F43** | 65.1% | 9.09s | 5 (5 Auto) | 0 / 0+32 (7.4s) / 10 (25.5s) | 21.7 | **0 RF/El/BHB**; 1 MP, 2 DR, 1 Sap, 2 Dyn, **3/7 ET**, 6 Vol, 4 Tranq | `1:50.33–1:53.00` (2.67s) & `2:58.03–3:00.83` (2.80s) Tranq pauses + `3:19.35–3:22.07` (2.72s); 35.21s Volley |
| **F44** | 80.8% | 5.02s | **8** (`0:30.48/1:21.79/3:02.33` AS, 5 Auto) | 10 / 19+4 (**9.6s**) / 37 (5.9s) | 24.6 | `0:32.15` (5s Bramble + Volley) & `3:35.81` (clipped); Frenzy + MP + DR + Dyn + 4 Vol | `3:02.33–3:06.66` (4.32s, `3:03.34` Crushing Embrace stun) + 0.70s Volley tails; 23.69s Volley |
| **F46** | 72.6% | 0.00s | 6 (`0:38.55` SS, `1:43.20` AS, `3:25.54` MS, 3 Auto) | 7 / 15+8 (**9.6s**) / 38 (5.7s) | 26.7 | **`1:49.57` (1 cycle!)**; **2× MP** (`0:49.85, 2:51.20`), 0 Frenzy, 1 DR, 1 Sap, 1 ET, 1 Vol | 0 true idle (4.95s Volley + 3.48s Sniper); 40.9s & 42.8s Sniper gaps; 98.8/91.7% HM/SrS |

</details>

<details>
<summary>#1 Zone 3002 Benchmark Decomposition (Bandalar, Council & Wild King) + Verified Gear Snapshot</summary>

Solo Hunter in raid (no mirror); calibrated directly against all three #1 Zone 3002 MM deep-dives (n=260 Hyjal Top-20 parses).

| Metric / Ability | F1 Syntak (116.5s) | F1 #1 Jennifer (121.7s) | F43 Syntak (251.9s) | F43 #1 Miescha (192.6s) | F46 Syntak (220.1s) | F46 #1 Tree Ranger (157.8s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Total DPS (Parse)** | 1,109.2 (98) | **1,425.8** (+316.6) | 909.1 (79) | **1,441.1** (+532.0) | 892.9 (96) | **1,235.0** (+342.1) |
| **Spec / iLvl / Agi / T1** | 5/41/5 · 63 · 517 · 0pc | 5/41/5 · 65 · 663 · **4pc** | 5/41/5 · **63** · 517 · 0pc | 5/41/5 · **63** · 579 · 0pc | 5/41/5 · 63 · 517 · 0pc | **16/32/3** · 65 · 678 · **2pc** |
| **Flask** | Nat. Aggression | Nat. Accuracy | Nat. Aggression | **Distilled Wisdom** | Nat. Aggression | Nat. Aggression |
| **Auto Shot (Avg)** | 271.0 (717.7) | **359.2** (950.5) | 145.9 (**404.0**) | **184.0** (610.9) | 341.4 (785.8) | **449.6** (788.1) |
| **Volley / Exp. Trap** | 206.7 (2) / 69.5 (2) | **239.6** (2) / **117.3** (2) | 263.8 (6) / **67.5 (3)** | **289.7** (4) / **314.6 (5)** | 27.1 (1) / 15.1 (1) | 0.0 / 0.0 |
| **Multi / SrS** | 171.3 / 119.7 (7c) | **181.2** / **194.3** (12c) | 172.8 (501) / 178.1 (31c) | **207.0 (906)** / **234.6** (30c) | 64.1 / 138.5 (19c) | 68.4 / 123.2 (11c) |
| **Aimed / Sniper / Arc** | 46.9 / 61.3 / 102.8 | 82.9 / 54.1 / 104.0 | 0 / 0 / 19.0 (10c) | 0 / 0 / **49.9** (16c) | 94.9 / 52.8 / **141.6** | **150.3** / 44.9 / 66.4 |
| **Pet+Hawk / Bombs+Trk** | 0 / 19.0 (1 Sap) | 0 / **70.3** (Sap+Dyn) | 0 / 45.1 (Sap+2 Dyn) | 0 / **142.9** (Sap+2 Dyn+Eran 37.6) | 0 / 7.6 (1 Sap) | **309.6** (Cat+Hawk) / 8.6 (2 SAF-T) |

**Verified Gear Snapshot (F1 = F24 = F46, 0 missing perm enchants):** Black Dragonscale Helm (+8 Agi `ench=1508`), Mark of Fordring (+5 Agi `ench=904`), Bone Golem Shoulders, Dawn Armor (+4 Stats `ench=1891`), Ranger's Belt, Devilsaur Leggings (+8 Agi `ench=1508`), Boots of Emerald Lightning (+7 Agi `ench=1887`), Beastmaster's Bindings (+9 Agi `ench=7656`), Devilsaur Gauntlets (+10 Agi `ench=8206`), Cutthroat's Signet, Don Julio's Band, Heart of Wyrmthalak, Blackhand's Breadth, Shadow Prowler's Cloak (+5 Agi `ench=7667`), Blackmaw Chopper (+25 Agi `ench=2646` + Lesser Mana Oil `ench=2625`), Crystalstring Hornbow (SAF-T +2% Crit `ench=8720`).

</details>

<details>
<summary>Talent Tree Calibration (5/41/5 Lone Wolf vs. 16/32/3 Hawk) & Verified Forever MM Rules</summary>

| Node / Mechanic | Syntak (5/41/5 Lone Wolf) | ST Ceiling (16/32/3 Pet+Hawk) | Forever Meta Verdict |
| :--- | :---: | :---: | :--- |
| **Core Meta Share** | 73.8% Hyjal Top-20 (192/260, 86.4% #1 wins) | 10.4% Hyjal Top-20 (#1 Priestess 1,312.7 & Wild King 1,235.0) | 5/41/5 is exact P1 raid BiS (point-for-point match to #1 F1 & F43) |
| **Key Differentiators** | Lone Wolf 1/1 (`sp=415370` +15% all dmg incl. Traps/Volley/Eranikus), Imp Arcane 5/5, Efficiency 3/5, Imp Tracking 5/5 | Cat (206.2 DPS) + Summon Hawk (`sp=1293241`, 103.4 DPS, HHA 18s cycle), Unleashed Fury 5/5, Focused Fire 2/2 | Never summon a pet while talented Lone Wolf (strips +15% AND divides pet dmg by 1.15); 16/32/3 works with just 2pc T1! |
| **Core Engine Rules** | Deadly Aspects 5/5, Lethal Attacks 5/5, Imp Stings 3/3, Careful Aim 5/5, Rapid Killing 2/2 (`sp=415407`), Trueshot 1/1, Mortal Shots 5/5, Rapid Recup 2/2, Barrage 3/3, Ranged Wpn Spec 5/5, Sniper Shot 1/1 | Drops Lone Wolf / Imp Arcane / Efficiency / 2/5 Tracking | Zero stationary Auto clipping; SrS R8 (`sp=13555`) is P1 max (R9 `sp=25295` is AQ20) and ticks crit; Dragonbreath Chili is melee-only |
| **Raid Buff Reality** | Gift of the Wild (`sp=21850`) 0% on F1–F24 | — | Real leak: GotW (+16 Stats = +52.8 RAP); Busted myths: Moonkin (`sp=24907`) & LotP (`sp=24932`) give identical raid-wide +3% Ranged Crit (F44 81.98%+18.02%=100%), Battle Shout gives 0 RAP |

</details>
