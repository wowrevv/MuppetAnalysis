# Mass Totems — Enhancement Shaman Hyjal Summit Review

**Verdict:** You posted **95–99 parses on 7 of 13 bosses** (back-to-back 99s on Decay and Gloomlurker, 881.6 Boss DPS, 0.00% spell misses across 510 shocks/bolts, 110/110 instant Maelstrom conversions)—clearly Top-1% Enhancement hands. Turning an 85.6 average into an effortless 95+ comes down to four self-inflicted leaks: 0/13 pre-pull totems (hand-dropping 4 totems `00:07.57–00:10.57` on Gloomlurker!), coating Rotcleaver in post-nerf Shadow Oil on F36–F46 while wearing a Beast trinket on Elves/Undead, two avoidable deaths (Nythus by 83 overkill without Rumsey Rum) + a 49.62s Council OOM blackout without Greater Mageblood, and holding 5-stack Maelstrom procs / arriving 141.65s late across 7 trash pulls.

## Priority Fixes

1. **Pre-Drop All 4 Totems at -4s..-1s & Fix F43/F24 Openers (+40–90 Pull DPS + Raid Melee WF):** **Proof:** Zero pre-pull totems across 13/13 bosses forced 2 setup GCDs (Totemic Call `sp=437009` + Magma `sp=10587`) on 8 pulls, left melee without Windfury (`sp=10614`) for 9.57s on F30 (`00:07.57–00:10.57` manual drops) and 8.24s on F43 (Grade F: 7 GCDs in 20s, FS onto Barkskinned Sendariel `00:03.38`, 1st Fire Nova at `00:13.16`!), delayed Stormstrike (`sp=17364`) to 6.36–8.98s on 9/13 pulls, and opened F24 4.33s late (2.73s gap to `00:07.06` FS). **Fix:** Stagger `-4s Windfury → -3s Mana Spring (sp=10497) → -2s Strength of Earth (sp=10442) → -1s Magma Totem` (or Call of the Elements `sp=66842` + -1s Magma) so `00:00.00` opens straight into `Flame Shock → Stormstrike → Fire Nova` (Fire Nova first on cleave, never Barkskinned Sendariel).
2. **Survive F44 Nythus (29 Parse → 85+, +350–450 DPS on F44):** **Proof:** Panicking Restore Mana (`sp=17531`) at `00:27.83` (28s before `00:55.83` Unstable Dream `sp=1270643` +1000% mana regen!) wasted the pot, locked out `01:25.84` Dreamless Waking (`sp=1270648` +100% dmg) Spellblasting AND Major Healing Potion until `02:27.83`—then inside `02:13.76` Crushing Bramble (`sp=1271000`, 1,203 every 1.50s) you tunneled Nythus (`02:16.92` SS, `02:18.42` ES; 1 Bramble cast vs 46 boss) with 0 Lesser Healing Wave (`sp=10468`, ~985 heal), 0 Healthstone, and 0 Rumsey Rum (`sp=25804`, +165 HP w/ Kings), dying at `02:21.29` by 83 overkill (83.82s floor time!). **Fix:** Keep Rumsey Rum Black Label up 100%, hold Mana Pot past `00:55.83` Unstable Dream, swap SS+ES onto your own Bramble, and press LHW/Healthstone below 2,500 HP.
3. **Bin Post-Nerf Shadow Oil Forever—Lock +65 SP + Elemental Sharpening Stone (+50–100+ DPS on F36–F46):** **Proof:** Wiping off Elemental Sharpening Stone (`item=18262`, +2% Crit—stacks with Windfury Weapon `sp=16362` AND WF Totem!) for post-nerf Shadow Oil (`item=3824`, `sp=350026`, 10s ICD, 0% SP scaling) on F36–F46 yielded just 3.1–4.3 DPS (48 hits, 78.6 avg) and dragged Flurry down from 88.8% (F30) to 72.94% (F46 vs #1 Kübi's 85.05%). **Fix:** Keep Sim BiS Enchant 2H Weapon - Spellblasting (`ench=7662`, +65 SP, beats Crusader `ench=1900` on Rotcleaver!) paired 100% of the raid with Elemental Sharpening Stone (`item=18262`).
4. **Fix F43 Council Mana Sustain—Greater Mageblood + Early Pot/Rune Cycle (+140–200 DPS on Council):** **Proof:** You skipped Greater Mageblood Elixir (`sp=1250948`, +20 MP5) on 11/13 bosses (only F9 68.4%, F44 63.6%), leaving 1,008 free mana in bags on 4:12 Council, and held 1st Restore Mana (`01:44.47`) + Dark Rune (`01:43.90`)—triggering a 49.62s OOM blackout (`02:56.76–03:46.38`, 0 Fire Novas = ~8 lost AoE Novas / ~18k+ dmg + 2 missed Tranquility kicks `03:13.02`/`03:34.87`!). **Fix:** Keep Greater Mageblood active on every >2:30 fight and pop Pot+Rune #1 at `~00:50` so cycle #2 lands cleanly at `02:50`.
5. **Spend 5-Stack Maelstrom Ready! (`sp=408501`) on the Very Next GCD (+35–55 Boss DPS):** **Proof:** Across 110 boss procs you averaged 2.11s hold (48/110 delayed ≥1 GCD, 12 delayed ≥2 GCDs; worst on F1 3.68s avg / `01:15.20` 7.68s through 4 GCDs = 6 vs #1 9 LBs, F7 3.23s / `00:18.05` 5.67s, F24 `02:13.17` 10.53s, F14 `01:53.34` 5.49s, F30 `01:52.30` 5.49s, F44 `01:43.51` 5.26s, F20 `00:26.65` 4.63s) vs #1 Kübi's 1.51s, plus 2 cancelled <5-stack LB hardcasts (F9 `00:38.83`/`02:13.35`). **Fix:** Fire instant Lightning Bolt (`sp=15208`) immediately at 5 stacks—it NEVER consumes Clearcasting (`sp=16246`) in Forever and lets Totem of the Maelstrom (`item=272432`) roll stack #1 right away.
6. **Pop Rage of the Farseer (`sp=425336`) at `0:00` & Unmacro Blackhand's Breadth (`sp=1318944`) (+40–70 DPS + Raid Crit):** **Proof:** Holding 3m Rage past pull deleted cast #2 on F24 (`02:26.92`), wasted 58% of cast #2 on F43 (`01:01.54` → `04:01.53` w/ 10.4s left), and ran F36 (`00:54.35`) into `01:20.03` Piercing Wail (`sp=1287735`), while blind-macroing shared single-instance BHB at 0.00s delta overwrote teammates for 86.23s wasted (F7 47.49s, F44 14.92s, F20 14.64s, F46 9.18s). **Fix:** Pop Rage at `0:00` on every 3:05+ fight (or into Nythus Dreamless Waking on <3:00 kills), and unmacro BHB onto a staggered 20s raid call.
7. **Tighten Stormstrike/Fire Nova Drift & Stop Clipping Flame Shock / Double-Dropping Magma (+55–85 Boss DPS):** **Proof:** Median Stormstrike drifted to 9.47s (F1 11.94s/10c vs #1 12c, F14 13.11s/11c, F43 10.52s/24c vs #1 31c); you clipped 21s Flame Shock (`sp=10448`) 8 times on bosses—4× on F46 Valdrus (`01:32.48`, `02:13.20`, `02:22.76`, `02:28.75` at 5.99s = 5 ticks!), F41 `00:38.14` (5.40s), F44 `00:09.35` (6.77s), F43 `00:15.64`/`01:41.86`—while low uptimes sat at 46.8–51.1% (F36/F30); and you double-tapped/overwrote 40s Magma (`F27 01:41.67→01:42.89` 1.22s, `F37 01:05.58→01:06.58` 1.00s, F9 7.47s, F1 12.01s, F30 13.93s) yet let it expire >40s on 6 bosses. **Fix:** Prioritize 8s Stormstrike + 6s Fire Nova (plant Magma on Bandalar Treants: 52 FN / 130 Magma vs #1 83/235), respect `max_overlap=0ms` on 21s Flame Shock (press Earth Shock `sp=10414` instead), and refresh Magma once at 38–40s.
8. **Fix F9 Threat + Stoneform & Never Re-Elixir Mid-Fight After Reincarnation (+100+ DPS on F9):** **Proof:** Ripping Vaelorian Melee (`01:40.79` 2,824 → `01:42.03` 2,689, 279 overkill) happened with Dwarf Stoneform (`sp=20594`, -10% Phys DR = -297 off that swing alone; pressed ONCE all raid on F41!) unpressed—then after `01:45.41` Reincarnation you spent 32.2s (`01:49.70–02:21.92`) clicking 7 elixirs with 0 Magma/Fire Nova for the final 48.5s! **Fix:** Watch Vaelorian threat, press Stoneform proactively (F9 melee, F27 bleeds, F43 poisons, F46 Malignancy), and after late Reincarnation drop Magma + WF immediately and pump.
9. **Roll With Tanks on Trash, Press Totemic Recall & Fix Swap Trinkets/Enchants (+150–200 Trash DPS, +40–65 Boss DPS):** **Proof:** Seven late trash pulls (F3 41.02s, F18 21.41s, F37 20.96s, F11 18.98s, F6 16.50s, F13 11.42s, F5 11.36s) burned 141.65s + F22 32.42s stall (expired MS!) + 0 Totemic Recall (`sp=36936`); you wore Beast trinket Wild God's Favor (`item=278487`) on Elves/Undead (F20, F24, F36, F41 = 0 AP!) instead of Wyrmthalak (`item=22321`, `sp=27655`) / Seal of the Dawn (`item=13209`); Shoulder was bare and Chest had +6 Int (`ench=857`). **Fix:** Engage on 0s + press Totemic Recall between packs (25% mana refund); swap Seal of the Dawn (`item=13209`, or Rune `item=19812`) + Totem of The Undergrove (`item=278440`) on F36/F41, grab DMC: Maelstrom (`item=19289`), Eranikus (`item=10455`), Battle Chicken (`item=10725`), 4pc Five Thunders (`sp=27775`) → 5pc Spiritcaller T1 (`sp=1300957` 2P), and enchant Shoulder (`ench=2486` +5 NR), Chest (`ench=1891` +4 Stats), Boots (`ench=8737` +8% Speed; never nerfed `ench=911` +4%).
10. **Deploy Full Sole-Shaman Utility & Close Consumable/Explosive Leaks (+35–55 Boss DPS + Raid Survival):** **Proof:** You cast 0 Poison Cleansing Totem (`sp=8166`, F43 had 23 Mass Insect Swarms vs #1 3 casts), 0 Grounding Totem (`sp=8177`, F46 Chain Lightning `sp=1269904` vs #1 2 casts), 1 Tremor Totem (`sp=8143`, skipped F36 Boiling Scream `sp=1263086` fears → 6.22s gap), let Lightning Shield (`sp=10432`) drop to 0% F20 / 32.5% F43 / 37.1% F9, ate 5 Freezing Traps (`sp=1294444`) on F27, lost R.O.I.D.S. (`sp=10667`, -55 AP w/ Kings) on F9 (0% F14–F46), missed Chili (`sp=15851`) on 5/13 bosses, drank 9/9 Major Frenzy over Spellblasting (`sp=1251932`)/5m pre-pots, and threw 0 explosives. **Fix:** Drop PCT (F43), Tremor (F36), Grounding (F46), keep Lightning Shield ≥95%, re-pop R.O.I.D.S. post-death, keep Chili 13/13, upgrade Strength (`sp=11405`)/Firewater (`sp=17038`) → Juju Power (`sp=16323`) + Juju Might (`sp=16329`) + Minor Force (`sp=1245249`), switch to Major Spellblasting + 5m Elemental Purging (`sp=1252558` F7) / Beast Slaying (`sp=1252559` F14/F30/F46) pre-pots, and weave non-Eng SAF-T Clever Dynamite (`sp=1269282`, 19.5 DPS on #1 Wild King) after 2H swings.

## What You Nailed

- **Legitimate Top-1% ST Ceiling (95–99 on 7/13 Bosses):** Back-to-back 99s on Old Gloomlurker (1,148.8 DPS, 8.3% share, 88.8% Flurry, 74.9% GCD eff) and Ancient of Decay (1,008.7 DPS, 9.0 FN CPM, 83.8% Flurry), plus 98 Gharalis, 97 Tracker/Kathris, 96 Sylvestris/Priestess, and 95 Wild King (98.9% active).
- **Locked-In Hit Cap & 100% Boss Maelstrom Conversion:** Zero spell misses (0.00%) across 510 shocks/bolts, 110/110 boss Maelstrom procs converted into 0.00–0.01s instant LBs, and 100% T1 2P Haste (`sp=1300957`) uptime.
- **Zero-Freeloading Hybrid Elixir Baseline:** 100% Supreme Power (`sp=17628`), Nature/Fire/Arcane/Mongoose/Firewater/Greater Strength/Phalanx, and +1% Crit Well Fed (`sp=1249523`) across all 11 non-death bosses.
- **Proactive Trash Purges & Key Boss Kicks:** 6 Purges (`sp=8012`: 4 trash Renews on F17/F18/F25 + 2 F43 Rejuvenations `sp=1280564`) and 3 clutch Earth Shock kicks (F4 Wrath, F41 Shriek `sp=1269546` at `00:08.35`, F43 Tranquility `sp=1280634` at `02:29.52`).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **1,061.6** | 81 | 1,611.5 | 96.2% | 52 vs 83 FN hits; 3.68s avg MS hold; 10 SS; Frenzy over Spellblasting |
| **F7** | Ancient of Decay | 1:13.7 | **1,008.7** | 99 | 1,319.7 | 92.4% | 9.0 FN CPM, 83.8% Flurry; 3.23s MS hold; 47.5s raid BB overlap |
| **F9** | Time-Lost Battalion | 2:29.3 | **668.0** | 80 | 1,059.2 | 89.0% | Ripped Vaelorian (`01:42.03`, no Stoneform); 32.2s 7-elixir post-Ankh stall |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **949.5** | 96 | 1,190.9 | 97.0% | 88.7% FS, 8.1 FN CPM (valid Beast trinket); 13.1s SS drift; RF 49.4s |
| **F20** | Priestess of the Eclipse | 1:35.7 | **888.2** | 96 | 1,197.5 | 95.8% | Snappy 1.56s pull & 8.2 FN CPM; 0% LShield; Beast trinket on Elf |
| **F24** | Restoration of Ala'ro | 3:44.1 | **653.4** | 81 | 1,061.0 | 76.4% | 4.33s late (F opener); Rage held to `02:26.92` (lost #2); 10.5s MS hold |
| **F27** | Tracker Stillwind | 2:10.9 | **883.2** | 97 | 1,096.4 | 95.7% | 65.3% Elem Dev; ate 5 Freezing Traps; double Magma (1.22s apart) |
| **F30** | Old Gloomlurker | 2:03.2 | **1,148.8** | 99 | 1,536.8 | 97.0% | Peak fight (8.3% share, 88.8% Flurry) despite 4.24s pull & 9.57s no WF |
| **F36** | Gharalis the Abyssal | 1:29.7 | **864.6** | 98 | 1,026.8 | 91.1% | 98 despite post-nerf Shadow Oil (4.3 DPS) & Beast trinket on Undead |
| **F41** | Kathris the Haunted | 2:13.8 | **821.8** | 97 | 1,109.8 | 97.0% | Clutch `00:08.35` Shriek kick & Stoneform; Shadow Oil + Beast trinket |
| **F43** | Council of Thorns | 4:11.9 | **968.6** | 65 | 2,644.1 | 98.5% | F opener (13.16s 1st FN); 49.6s OOM blackout (0% Mageblood); 0 PCT |
| **F44** | Nythus the Dreambound | 3:42.2 | **801.1** | 29 | 1,471.7 | 65.2% | Died `02:21.29` (83 overkill, no Rum/LHW/swap); wasted 27.8s Mana Pot |
| **F46** | The Wild King | 3:40.1 | **946.4** | 95 | 1,187.1 | 98.9% | Best opener (B+, 98.9% active); Shadow Oil (72.9% Flurry); 4 FS clips |
| **BOSS** | **All 13 Bosses** | **33:00** | **881.6** | **85.6** | 1,341.0 | **90.8%** | **7.3% share, 2 deaths, 0/13 pre-totems, 832.3s gaps, 510/510 spell hits** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **581.0** | — | — | **60.5%** | **681.2k dmg; 141.7s late on 7 pulls, F22 32.4s stall, 0 Totemic Recall** |

## Opener & Prep Checklist

**Sim APL Opener (`defaults.siml`):** `-1:45 Pre-pot` *(Elemental Purging F7 / Beast Slaying F14, F30, F46)* → -4s Windfury → -3s Mana Spring → -2s SoE → -1s Magma Totem → `0:00 Rage of the Farseer + Major Spellblasting` *(stagger BHB)* + Flame Shock → 1.43s Stormstrike → 2.93s Fire Nova → 5-stack Maelstrom LB (instant!) → 5.40s Earth Shock. *Cleave/AoE (F1/F14/F43):* `0:00 Fire Nova` → Flame Shock (≤3 unshielded targets) → Stormstrike → 6.00s Fire Nova.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | 1.68s TC | Frenzy 8.96s · RF+BB 9.81s | C | 2 pull totem GCDs; SS 7.01s; RF late; Frenzy over Spellblasting on AoE |
| **F7** Decay | 1.45s TC | Frenzy 6.13s · RF+BB 6.63s | C+ | 2 setup GCDs; SS 6.79s; no Purging pre-pot; 47.5s BB overlap; 5.67s MS hold |
| **F9** Battalion | 2.47s TC | Held to 50.90s RF+BB / 51.40s Pot | D+ | Late pull; re-dropped Magma 7.47s in (`3.92→11.39s`); SS 8.02s; 0 pull CDs |
| **F14** Sylvestris | 2.12s TC | MP 40.78s · RF+BB 49.36s | C- | 2 setup GCDs; SS `7.43s→21.20s` (13.8s drift); 0 Stormwraith FS; 0 pull CDs |
| **F20** Priestess | 1.56s TC | Frenzy 5.26s · RF+BB 5.67s | C+ | Crisp tempo, but 0% LShield, ES before FS (11.89s), SS 7.93s, 14.6s BB overlap |
| **F24** Ala'ro | **4.33s TC** | **Held to `02:26.92` (lost 2nd RF!)** | F | 4.33s late + 2.73s gap to FS; MT 10.57s, 1st FN 11.57s; only 8 GCDs in 20s |
| **F27** Stillwind | 2.72s TC | Frenzy 17.68s · RF+BB 18.05s | C- | 2 setup GCDs; SS 8.04s; held CDs 18s; capped MS 3.78s behind FN |
| **F30** Gloomlurker | **4.24s FS** | RF+BB 15.31s · Frenzy 15.75s | D | 4.24s late + 4 manual totems (7.57–10.57s = 9.57s no WF!); early 22.5s MT |
| **F36** Gharalis | 3.54s TC | Held to 53.78s Pot / 54.35s RF+BB | D+ | 3.54s late + 2 setup GCDs; latest pull SS (8.98s); RF ran into Wail stun |
| **F41** Kathris | 2.45s FS | Frenzy 11.06s · RF+BB 11.65s | B- | Sharp FS→SS + clutch 08.35s Shriek kick + crisp MS snaps; late pull/MT/RF |
| **F43** Council | 3.38s FS | **Held to 61.54s (wasted 58% of #2)** | F | **7 GCDs in 20s!** FS into Barkskin Sendariel (clipped 15.64s), TC 8.24s, FN 13.16s |
| **F44** Nythus | 1.38s MT | BB 5.83s · RF 8.44s (desync) | C- | Fast start, then **clipped FS at 9.35s** (6.77s = 5 ticks!); 14.9s BB overlap |
| **F46** Wild King | **1.23s MT** | RF+BB 6.61s (2nd RF `03:11.30`!) | B+ | **Best opener:** `FS→SS→FN→ES`, 0.99s MS snap, nailed 2nd RF; pull MT & 9.2s BB overlap |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | 11/11 alive Supreme Power (`sp=17628`) | 100% locked in |
| **Weapon & Imbues** | Rotcleaver (`ench=7662` +65 SP) + Crit Stone F1–F30 / **Shadow Oil F36–F46** | **KEEP +65 SP** (Sim BiS on Rotcleaver!) + **Elemental Sharpening Stone** (`item=18262`, +2% Crit, stacks w/ WF) 100%—ban Shadow Oil (`item=3824`) |
| **Food & Elixirs** | +1% Crit (`sp=1249523`), Nat/Fire/Arc/Mong/FW/GStr/Phal; Mageblood 2/13; ROIDS dead F9; 0 Rum | Add **Greater Mageblood** (`sp=1250948`, +20 MP5), **Rumsey Rum** (`sp=25804`, +165 HP), **Minor Force** (`sp=1245249`), 13/13 **Chili** (`sp=15851`), re-pop **R.O.I.D.S.** (`sp=10667`), upgrade → **Juju Power/Might** (`sp=16323`/`sp=16329`) |
| **Pots & Explosives** | 9/9 Major Frenzy, 0 Explosives | Swap → **Major Spellblasting** (`sp=1251932`, +47 SP) + 5m **Purging** (F7) / **Beast Slaying** (F14/F30/F46) pre-pots; weave non-Eng **SAF-T Dynamite** (`sp=1269282`) after 2H swings |
| **Swap Trinkets & Relics** | Wyrmthalak / BHB / **Wild God's Favor on Elves & Undead!** | **Seal of the Dawn** (`item=13209`) or **Rune** (`item=19812`) + **Totem of The Undergrove** (`item=278440`) on F36/F41; **DMC: Maelstrom** (`item=19289`), **Eranikus** (`item=10455`), **Battle Chicken** (`item=10725`) |
| **Enchants & Set** | **Shoulder BARE** · Chest +6 Int (`ench=857`) · Boots +7 Agi (`ench=1887`) · 2pc T1 / 2pc 5T | Shoulder **+5 NR** (`ench=2486`), Chest **+4 Stats** (`ench=1891`), Boots **Speed +8%** (`ench=8737` Sim BiS); finish **4pc Five Thunders** (`sp=27775`) → **5pc Spiritcaller T1** (-0.5s SS CD); keep Head/Legs Rapidity (`ench=2543`), Wrist +16 SP (`ench=7665`), Hands Haste (`ench=931`)/+15 Str (`ench=2563`) |
| **Talents** | 17/32/2 (2/5 Tidal Focus, 2/2 Imp SS) | **Keep 2/2 Imp SS!** (Tidal Focus `sp=16179` is Hit + healing mana ONLY, not shocks/totems; Dwarf `sp=1259719` + 2/5 TF = 0% spell misses). Trim TF to 1/5→0/5 w/ T1 Hit gear for **Imp Ghost Wolf 2/2** (`sp=16262`) |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (581.0 DPS · 681,196 Dmg · 141.65s Late on 7 Pulls · 0 Totemic Recall)</summary>

403 trash GCDs (20.6 CPM), 669.20s cast-cadence dead gaps (710.68s GCD-only), 0 Totemic Recall (`sp=36936`), and 141.65s spent jogging late on 7 packs (stripping melee of WF/SoE!).

| Fight | Trash Pack | Dur | DPS | Active | 1st Cast | TC/MT/FN | Forensic Callout |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 68.4 | 20.7% | **41.02s** | 0/0/0 | Missed 75% of pull (44.15s dead); 0 totems, 0 FN |
| **F4** | Druid of the Claw | 115.9s | 726.2 | 84.7% | 3.39s | 3/3/12 | Solid cleave + `00:46` Wrath ES kick |
| **F5** | Druid of the Claw | 25.7s | 483.5 | 45.3% | **11.36s** | 1/1/2 | Missed first 44% of pull |
| **F6** | Druid of the Claw | 71.4s | 539.3 | 59.4% | **16.50s** | 2/2/6 | 16.50s late; 2× LHW (`00:42–00:43`) |
| **F10** | Huntress | 3.2s | 999.7 | 41.8% | 1.36s | 0/0/0 | 3.2s micro-pull |
| **F11** | Blackthorne Sentinel | 39.4s | 403.4 | 44.1% | **18.98s** | 0/2/2 | 18.98s late; early 10.82s Magma recast |
| **F12** | Druid of the Claw | 38.9s | 817.8 | 85.7% | 2.10s | 2/1/5 | Crisp arrival & pace (818 DPS) |
| **F13** | Druid of the Claw | 56.8s | 723.9 | 72.1% | **11.42s** | 1/2/5 | 11.42s late; unspent MS proc `00:52.60` (4.2s left) |
| **F15** | Starsong / Sendariel | 11.7s | **0.0** | 0% | — | 0/0/0 | Zero participation on 11.7s skirmish |
| **F16** | Starsong / Sendariel | 17.1s | 435.6 | 73.3% | 3.54s | 0/1/1 | Decent short pack |
| **F17** | Blackthorne Sentinel | 28.9s | 846.4 | 74.5% | 4.41s | 0/1/3 | Good burst + **2 Renew Purges** (`00:08, 00:11`) |
| **F18** | Ancient Protector | 30.4s | 196.0 | 16.5% | **21.41s** | 1/1/1 | 21.41s late (missed 71% of pull); 1 Renew Purge |
| **F19** | Elder Frostsaber | 83.8s | 823.5 | 68.0% | **8.88s** | 1/2/10 | Slow arrival; strong 10-FN cleave once engaged |
| **F22** | Snow Giant | 159.4s | 476.1 | 61.4% | 5.65s | 3/5/13 | **32.42s stall (`01:53.48–02:25.90`)**, expired 5-stack MS! |
| **F23** | Stone Giant | 44.6s | **915.8** | 87.0% | 5.62s | 1/1/6 | Best sustained trash pull (916 DPS) |
| **F25** | Blackthorne Ranger | 34.5s | 825.5 | 90.4% | 3.12s | 0/1/4 | Sharp (90.4% active + 1 Renew Purge) |
| **F26** | Snow Giant | 16.7s | 503.8 | 42.0% | 6.79s | 1/1/1 | 6.79s late on 16.7s pack |
| **F28** | Starsong / Sendariel | 111.9s | 550.0 | 77.9% | 3.54s | 1/2/8 | 16.77s (`00:46.96–01:03.72`) + 8.65s + 8.08s gaps |
| **F29** | Gloomlurker Trash | 8.7s | **0.0** | 0% | — | 0/0/0 | 0 casts on 8.7s pull |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0% | — | 0/0/0 | 0 casts on 5.4s pack |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0% | — | 0/0/0 | 0 casts on 5.1s pack |
| **F37** | Ancient Protector | 95.7s | 448.3 | 50.3% | **20.96s** | 2/3/6 | 20.96s late, 15.0s/11.5s gaps, **1.00s Magma double (`01:05.58`)** |
| **F38** | Stone Giant | 26.2s | 575.3 | 77.2% | 4.23s | 1/1/3 | Average short pack |
| **F39** | Druid of the Claw | 52.8s | 782.2 | 82.1% | 6.00s | 1/2/6 | Solid cleave; 9.94s gap @ `00:20.81` |
| **F40** | Druid of the Claw | 33.9s | 851.1 | 71.5% | 6.22s | 1/1/3 | Strong burst (851 DPS); late 6.22s start |

</details>

<details>
<summary>Boss GCD Cadence, Core CD Drift, Maelstrom Holds & Death Forensics (All 13 Bosses)</summary>

Enhancement is CD-limited (~34–39 total CPM at #1 pace; 1.00s totems, 1.50s SS, 1.43s hasted spells w/ T1 2P). Total cancelled hardcasts across all 38 fights = 3 (`F9 00:38.83/02:13.35` LB; F41 `01:28.98` LHW). Expired Magma >40s gaps: F9 (72.25s), F24 (57.83s), F27 (52.54s), F41 (52.26s), F43 (51.38s), F36 (46.05s).

| Fight | GCDs (Eff) | Dead >2.5s | SS / FN / Shocks | FS Up (Clips) | MS Avg/Max | CDs / Pots / DR | Key Drift / Gap Receipt |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **F1** | 57 (69.1%) | 40.6s (51.9) | 10 (11.9s) / 17 (6.6s) / 19 | 66.9% (0) | **3.68 / 7.68s** | RF+BB 9.8s, Fr 9.0s, DR 55.3s | `00:47.98–52.52` (4.5s), `01:15.20` 7.68s MS hold (4 GCDs) |
| **F7** | 38 (73.3%) | 23.2s (23.4) | 8 (9.1s) / 11 (6.4s) / 11 | 57.0% (0) | **3.23 / 5.67s** | RF+BB 6.6s, Fr 6.1s | `00:18.05` 5.67s & `00:59.94` 4.50s MS holds (21.9% MS up) |
| **F9** | 66 (62.0%) | 60.7s (73.7) | 11 (14.0s) / 13 (8.0s) / 17 | 70.2% (0) | 1.29 / 2.53s | RF+BB 50.9s, Fr 51.4s, DR 53.1s | Death `01:42.03`; 32.2s 7-elixir spree (`01:49.70–02:21.92`), 0 FN tail |
| **F14** | 71 (67.8%) | 60.3s (62.5) | 11 (13.1s) / 20 (7.4s) / 24 | 88.7% (0) | 1.95 / 5.49s | RF+BB 49.4s, MP 40.8s, DR 89.8s | Storm Leap swaps (5.41s, 5.35s, 5.18s); SS neglected |
| **F20** | 46 (68.0%) | 40.8s (43.3) | 9 (10.0s) / 13 (7.4s) / 15 | 65.7% (0) | 1.85 / 4.63s | RF+BB 5.7s, Fr 5.3s | Collapsing Star gaps (4.55s, 4.18s, 4.00s); 0% LShield |
| **F24** | 85 (53.0%) | 130.1s (135.5) | 16 (13.9s) / 21 (10.5s) / 24 | 42.3% (0) | 2.52 / **10.53s** | **RF+BB 146.9s**, MP 37/166s, DR 78s | Wave downtime (`01:16–02:04`); `02:13.17` 10.53s MS hold |
| **F27** | 62 (67.1%) | 43.6s (52.4) | 12 (10.5s) / 15 (8.5s) / 20 | 75.0% (0) | 2.69 / 8.00s* | RF+BB 18.1s, Fr 17.7s, DR 54.4s | `01:06.00` Freezing Trap (7.58s gap / 8.0s MS); 5 traps eaten |
| **F30** | 66 (74.9%) | 25.9s (39.4) | 13 (9.8s) / 16 (7.1s) / 20 | 51.1% (0) | 2.55 / 5.49s | RF+BB 15.3s, Fr 15.8s, DR 55.8s | 4.24s pull + manual totems; `01:52.30` (5.49s) & `01:11.21` (4.59s) MS |
| **F36** | 39 (61.8%) | 38.8s (43.3) | 7 (11.4s) / 10 (7.2s) / 12 | 46.8% (0) | 2.15 / 3.72s | RF+BB 54.4s, Fr 53.8s, DR 66.9s | `00:46.36–52.58` Boiling Scream fear (0 Tremor); `01:20.03` Wail 8s stun |
| **F41** | 58 (61.3%) | 56.8s (65.7) | 12 (11.0s) / 14 (9.3s) / 19 | 70.7% (**1**) | 1.35 / 2.15s | RF+BB 11.7s, Fr 11.1s | Soul Tether swaps (9.59s, 8.73s); `02:08.62–END` 5.19s idle; `00:38.14` FS clip |
| **F43** | 107 (60.4%) | 96.3s (122.4) | 24 (10.5s) / 28 (8.7s) / 32 | 90.8% (**2**) | 1.90 / 3.65s | RF 61.5/241.5s, MP 104/225s, DR 104/226s | OOM blackout `03:01.27–03:45.18` (49.6s w/ 0 FN); 2 FS clips (`00:15.64/01:41.86`) |
| **F44** | 71 (45.2%) | 128.1s (139.4) | 14 (10.1s) / 20 (6.9s) / 23 | 50.3% (**1**) | 2.13 / 5.26s | BB 5.8s, RF 8.4s, **MP 27.8s!** | `02:18.42–END` **83.82s dead floor time**; `00:09.35` FS clip |
| **F46** | 107 (68.7%) | 87.2s (95.0) | 24 (9.1s) / 25 (8.5s) / 34 | 78.6% (**4**) | 1.30 / 2.81s | RF 6.6/191.3s, MP 55.3s, DR 123.3s, Fr 198.2s | 4 Valdrus FS clips (`01:32/02:13/02:23/02:29`); `03:37.7` wasted Magma (2.4s left) |

**Death Forensics (Both 100% Preventable):**
- **F9 Battalion (`01:42.03`, Vaelorian Melee — 279 Overkill):** `01:39.82` Phasic Rend (`sp=1294938` 1,230 → 5,075 HP) → `01:40.79` Fire Nova + same-ms Melee (2,824 → 2,251 HP) → Regrowth+VE (`01:40.90–41.26` → 2,689 HP) → `01:42.03` Melee (2,689 + 279 overkill = DEAD, Stoneform -297 DR unpressed!). Post-Ankh (`01:45.41`): 7 elixirs (`01:49.70` GStr, `01:57.90` FW, `01:58.48` Phal, `02:04.19` Fire, `02:10.61` Nat, `02:15.10` Mong, `02:21.92` GArc), 0 FN for 48.5s.
- **F44 Nythus (`02:21.29`, Crushing Brambles `sp=1271000` — 83 Overkill):** Rooted `02:13.76` (1,203 every 1.50s: `02:13.76 → 4,913`, `02:15.26 → 3,648`, `02:16.76 → 2,352`, `02:17.28` Flash Heal 1,304 → 3,771, `02:18.26 → 2,411`, `02:19.77 → 1,208`, `02:21.27` 1,120 + 83 overkill = DEAD). Cast `02:15.48` FN, `02:16.92` SS→Nythus, `02:18.42` ES→Nythus (0 Bramble swap, 0 LHW, 0 HS, 0 Rumsey Rum).

</details>

<details>
<summary>#1 Forever Benchmark Decomposition (F1 Bandalar, F43 Council & F46 Wild King)</summary>

| Ability (`sp=`) | F1 Mass (1,061.6) vs #1 Maze (1,611.5) | F43 Mass (968.6) vs #1 Crosis (2,644.1) | F46 Mass (946.4) vs #1 Kübi (1,187.1) |
| :--- | :---: | :---: | :---: |
| **Fire Nova** (`sp=408428`) | 221.6 (52h) vs **384.4** (83h) | 252.9 (148h) vs **993.1** (648h stacked) | 78.1 (33h/25c) vs **96.9** (33h/21c) |
| **Magma Totem** (`sp=10581`) | 129.1 (130h) vs **259.4** (235h) | 205.6 (454h) vs **753.0** (2,035h stacked) | 68.9 (124h) vs **78.0** (106h) |
| **Melee** (`sp=1`) | 203.1 vs 206.2 | 121.5 (408) vs **149.9** (502) | 185.7 (619) vs **240.3** (678) |
| **Windfury Wpn / Totem** (`sp=439440`/`sp=10610`) | 98.5/49.3 vs **209.0/96.1** | 71.7/46.2 vs **123.9**/54.1 | 151.1/72.3 vs **208.3/103.6** |
| **Lightning Bolt** (`sp=15208`) | 92.1 (6c) vs **138.6** (9c) | 66.6 (13c) vs **89.0** (15c) | 117.4 (13c) vs 123.9 (11c) |
| **Earth Shock / Stormstrike** (`sp=10414`/`sp=17364`) | 121.2/56.7 vs 144.1/**70.2** | 56.6/38.0 vs 58.6/**56.3** (31c) | 105.6/71.0 vs **121.0/88.8** |
| **Flame Shock** (`sp=10448`) | 48.4 (66.9%) vs **74.8** (88.4%) | 66.6 (90.8%) vs 68.0 (89.6%) | 62.6 (78.6%, 4 clips) vs 63.6 (87.6%) |
| **Procs / Bombs / Chili / Oil** | Rot 25.6, Wyrm 13.2, Chili 0 vs Wyrm 14.9 | Rot 15.9, Wyrm 11.7, Chili 9.1, ShOil 3.4 vs Pre-nerf Chili 252.1, ShOil 18.1, Wyrm 13.2, DMC 9.0 | Rot 10.7, Wyrm 14.4, ShOil 3.8, Chili 3.5, Dyn 0 vs **SAF-T 19.5**, Light in Dark 18.5, Wyrm 13.9, Chili 4.6 |

**Honest Strat vs. Personal Split:** On F1 (~293 DPS was stacked Treant cleave, ~257 DPS personal: 10 vs 12 SS, 3.68s MS hold, 66.9% FS, late RF, 0 Chili, Frenzy over Spellblasting, 12.5% vs 53.8% WF crit, 2pc vs 4pc Five Thunders). On F43, our split strat (5.3 vs 19.1 targets/FN) + pre-nerf Chili/Shadow Oil 0%-SP scaling explains the mega-gap, while ~200–250+ DPS was Mass's own OOM blackout, F opener, late RF, 24 vs 31 SS, 2 FS clips, and Shadow Oil.

</details>

<details>
<summary>Talent Tree Comparison vs. Live #1 Meta (17/32/2 · n=260 Hyjal Top-20)</summary>

| Talent (`sp=`) | Mass (17/32/2) | #1 F1 (18/31/2) | #1 F43 (17/34/0) | #1 F46 (17/31/3) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Tidal Focus** (`sp=16179`) | 2/5 (+2% Hit) | 2/5 | 0/5 | 3/5 | Unified Hit + healing mana ONLY (not shocks/totems); Dwarf `sp=1259719` + 2/5 = 0% spell misses & 2.87% SS miss/dodge |
| **Imp Stormstrike** (`sp=1223031`) | **2/2 (100%)** | 1/2 | **2/2** | 1/2 | **Keep 2/2!** Gave 93.0% Council & 98.3% Wild King casting-regen uptime |
| **Reverberation** (`sp=16040`) | 3/5 (5.4s) | 4/5 (5.2s) | 3/5 | 3/5 | Meta standard |
| **Ancestral Knowledge** (`sp=17485`) | 3/5 | **5/5** (Sim) | 3/5 | 3/5 | Sim edges 5/5 AK + 1/3 EW (1 Int = 2.21 EP > 1 Str = 2.20) |
| **Elemental Weapons** (`sp=16266`) | **3/3** | 1/3 | **3/3** | **3/3** | Live #1 favorite (+466 AP on 2× WF strikes) |
| **Imp Ghost Wolf** (`sp=16262`) | 0/2 | 0/2 | **2/2** | 0/2 | Take when raid Hit (Songwood Grasps 19, Destructive Bindings 11, Astral Veil 11) lets you trim TF (17/33/1 = 34.2% meta) |

*P1 Spell Ranks verified: Flame Shock R5 (`sp=10448`) & Strength of Earth R4 (`sp=10442`) are P1 BiS (AQ20 `sp=29228`/`sp=25361` locked).*

</details>
