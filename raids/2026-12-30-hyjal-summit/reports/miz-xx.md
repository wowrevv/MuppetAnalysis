# Miz Xx — Balance Druid Hyjal Summit Review

**Verdict:** You posted an **86.0 avg parse** highlighted by a **99 on Old Gloomlurker (889.3 DPS)**, six 92–95s, 97.7% Eclipsed boss Starfires, 100% boss Moonkin Form, 0 deaths across 38 fights, 2 clutch Rebirths, and verified Draconic Emblem / Undead trinket swaps. Pushing cleanly to 94+ comes down to four self-inflicted leaks: giving away -63 Intellect in a 0/5 Heart of the Wild Wowhead build, clipping 15s Moonfire & 16s Insect Swarm on 11/13 openers while shattering Weakness Analyzer in 0.79–2.77s inside Elune's Light, mid-boss meltdowns (F36 triple-elixir expiration, F24 8.62s Thorns break, F46 dumping 20/31 Starfires on Wild Spirits), and leaving 5 Spellblasting Pots, 4 second Elune's Lights, and all trash CDs unused.

## Priority Fixes

1. **Respec to 5/5 Heart of the Wild (`sp=17003`) Immediately (+60+ Int, +3–5% Raid-Wide DPS):** **Proof:** Running a stale Wowhead 0/5 HotW split left you at 302 Int in ilvl 65 vs #1 Flever (364 Int, ilvl 62) and #1 Dobbieofc (365 Int, ilvl 61)—spending 5 points on Nature's Focus (`sp=17063`) even though Starfire already gets 100% pushback immunity from Moon and Stars and Barkskin (`sp=22812`) covers 15s Hurricane pushback every 60s. **Fix:** Respec to live-meta 36/0/15 (55.8% Hyjal Top-20: move 5/5 Nature's Focus → 5/5 HotW) or Sim APL / #1 Council 33/0/18 (2/5 Dreamstate `sp=408258`, 0/3 Subtlety `sp=17118`, 5/5 HotW, 5/5 Nature's Focus).
2. **Double-Pre-Cast Wrath (`sp=9912`), Pop Eye (`sp=1287840`) at `00:00` & Stop Clipping 11/13 Opener DoTs (+25–45 Boss DPS):** **Proof:** Only 4/13 pulls pre-cast Wrath (F9, F20, F27, F41, leaving +2.41s F24 & +2.98s F30 dead air); firing Eye after opening Wraths caused 4 opener misses forcing emergency 3rd Wraths (F1 06.24s, F14 06.70s, F24 08.70s, F46 06.94s); and rigid `4× SF → MF → IS` refreshed 15.0s Moonfire (`sp=9835`, Nature's Splendor `sp=1223083`) and 16.0s Insect Swarm (`sp=24977`, Swarming Idol `item=272430`) at 12.2–14.1s on 11/13 openers (median ST 13.29s MF / 14.86s IS), clipping Tick #5 MF and Ticks #7–8 IS. **Fix:** Pre-cast Wrath #1 at -2.44s + Wrath #2 at -0.95s, pop Eye at `00:00.00` before Wrath #2 resolves, and weave Wrath before DoT refreshes (like your clean F20 15.08s opener) or run `1× Wrath → 2× Starfire` with `max_overlap=none`.
3. **Hit 2nd Elune's Light (`sp=1259799`) on All >3m Bosses & Blast Starfires in F44 Dreamless Waking (+40–80 DPS on F24/F43/F44/F46):** **Proof:** You pressed 3m Elune's Light only once on F24 (3:44), F43 (4:12), F44 (3:42), and F46 (3:40)—leaving 36–48s of +10% crit unused—and on F44 Nythus you channeled Hurricane (`01:22.53–01:30.16`) into `01:25.84–01:35.84` Dreamless Waking (`sp=1270648`, +100% dmg after `00:55.83` Unstable Dream `sp=1270643`) then clipped IS (`01:31.63→01:34.61` 2.98s!), firing ZERO Starfires during double damage. **Fix:** Pop Elune's Light at `00:00.5–00:03` so cast #2 lands at `03:03`, and enter F44 `01:25.84` with 4 Eclipse (`sp=408255`) charges + fresh DoTs to chain nonstop Starfires (`sp=9876`, R6 is P1 BiS; R7 `sp=25298` is AQ20).
4. **Double-Pot Major Spellblasting (`sp=1251932`) & Target Elemental Purging (`sp=1252558`) Properly (+30–55 Boss DPS):** **Proof:** Only F44 got 2 Spellblasting Pots (`00:04.33`, `02:50.69`), while holding Pot #1 to `00:50–03:05` deleted 5 full 30s pots on F9/F14/F24/F43/F46; meanwhile +105 SP Elemental Purging drove your F30 99 parse (norm SF 1,646.9 vs 1,542.1 F27—even drunk late at `00:18.37`!), yet you skipped it on pure-Elemental F7 Decay (21.77s SpellPot) and drank it at `01:27.33` on Humanoid/Plant F1 Bandalar (flat 1,557.8 SF). **Fix:** Pre-pot 5m Elemental Purging at `-1:30` on BOTH Elemental bosses (F7, F30) so Cat 4 resets by `00:30`, and pop Spellblasting at `00:00.5–00:04` on all other bosses to unlock Pot #2 at `02:05`.
5. **Fix F46 Wild King Add Tunneling (77 Parse) & Cleave F14 Stormwraith at Pull (+150–250 DPS on F46):** **Proof:** On F46 you dumped 20/31 Starfires (64.5%), 15/29 Moonfires (51.7%), and 11/24 Insect Swarms (45.8%) onto 15 dying Wild Spirits (leaving 11 SFs on Valdrus, 8.4 SF CPM vs #1 11.5, 2.69 MF / 4.96 IS ticks/cast), clipped Valdrus MF 6× (`01:14.83` 3.09s, `01:19.96` 5.13s) & IS 4× (`02:34.80` 2.96s) while swapping to Idol of the Wild Court (`item=278460`) without Wrath-critting Valdrus; and on F14 you ignored live Stormwraith (`00:00.01`) for 41.31s. **Fix:** Keep Starfires & DoTs focused on Valdrus (keep Swarming Idol `item=272430` unless tunneling Valdrus), and multi-DoT F14 Stormwraith on GCD 3–4.
6. **Decouple Weakness Analyzer (`sp=1291101`) From Elune's Light & Bag Vilebranch Icon + Eranikus (+25–60 Boss DPS):** **Proof:** Macroing Weakness Analyzer into +10% crit Elune's Light shattered it on the first direct crit in 0.79s (F7), 1.27s (F14), and 2.77s (F1) while locking out Eye of the Beast for 25–51s. **Fix:** Open Eye + Elune + SpellPot, then pop Weakness Analyzer 20s later before DoTs/Hurricane (like your 12–16s F9/F20/F43 uptimes); keep swapping Draconic Emblem (`item=22268`, `sp=1318930`) & Rune of the Dawn (`item=19812`), and add Forest-BiS Cleansed Vilebranch Icon (`item=270276`, +24 SP + 0.5% Crit, 68.1% Top-20), Chained Essence of Eranikus (`item=10455`, +101 DPS on #1 F1), Prism of Duality (`item=278304`, Elves), and Old Gloomlurker Eye (`item=278419`, Elementals).
7. **Snap Full Hurricanes (`sp=17402`) on F1/F43 Treant Waves & Never Tunnel Barkskinned Sendariel (+250–350 DPS on F1/F43):** **Proof:** On F1 Bandalar you delayed Hurricane 13.03s (`00:33.83`) and 15.19s (`01:36.71`) on both waves (casting 5 ST Insect Swarms `01:29.24–01:34.97` on Treants = 401.3 vs #1 957.1 Hurricane DPS); on F43 Council you clipped Mave IS at 3.93s (`00:13.71`), pumped 5 casts (`00:15.51–00:21.47`) into Barkskin-shielded (`sp=1289128`) Sendariel after Wave 1 spawned (`00:15.77`), delayed Hurricane 7.8–10.5s across all 7 waves, and clipped 16 Hurricanes to 6.68s avg (4.59s at `04:03.54`) vs #1 7.98s. **Fix:** Pair Barkskin (`sp=22812`, 100% pushback immunity in Moonkin Form!) with immediate full 8–10s Hurricanes the instant Treants gather, and sync Eye + SpellPot #1 (`00:24`) & #2 (`02:36`) into stacked waves.
8. **Fix F24 Ala'ro (60 Parse) & Cut 46 Boss Cancels / Moving IS Spams (+100+ DPS on F24, +20–35 Raid-Wide):** **Proof:** F24 combined +2.41s late pull, 39.57s true dead-GCDs (74.5% True Active), 8 cancels (15.9s), nuking Elder Minderel's Crystallize (`sp=1293889`, norm SF 1,255.5), drinking a `01:01.34` Mana Pot (`sp=17531`) while hoarding Innervate (`sp=29166`) until `02:50.09`, and an 8.62s stall (`01:51.61–02:00.23`) to cast Thorns (`sp=9910`) on Rogue Mega Pìnt; raid-wide, 46 boss cancels cost ~77.3s (F20 6, F46 7) and moving IS spams (F44 9 early IS <11.5s, `00:57.20`/`01:34.61`/`02:26.84`) deal 0 direct damage. **Fix:** Gift Dreamstate Innervate to an active healer at `00:55–01:15` (not Shadow-spec Orianna on F1 or `02:50` on F24), retire mid-boss Thorns, finish dodge steps before queueing Starfire, and cast Moonfire (or Moonfire R1 `sp=8921` for mana) when moving or at <=2.5s boss HP (F7 `01:12.01`, F36 `01:28.04`).
9. **Never Let Elixirs Die Mid-Boss (F36), Stack Free Consumables & Enchant Both Naked Slots (+45–75 Boss DPS):** **Proof:** Nature Power (`sp=1250972` 15.65%), Mongoose (`sp=17538` 19.11%), and Greater Arcane (`sp=17539` 24.40%) all expired `00:14–00:22` into F36 (64 parse); you ran 0/13 Greater Mageblood (`item=250341`, `sp=1250948`), Cerebral Cortex Compound (`item=8423`, `sp=10692`, +25 Int stacking over Arcane Brilliance `sp=23028`), Phalanx (`item=250329`, `sp=1250920`), Rumsey Rum (`item=21151`, `sp=25804`), and Cat 24 explosives; and Head (Spellweaver's Turban `item=22267`) + Back (Arcanoweave Cloak `item=272411`) were completely bare while Gloves (Songwood Grasps `item=278941`) + Legs (Miststalker Leggings `item=278414`) sat on +6 SP (`ench=8492`). **Fix:** Refresh 1h elixirs under 10m, add all 4 stackables + non-Eng SAF-T Clever Dynamite (`item=260814`, `sp=1269282`; plus Sapper `sp=13241` / Oil of Immolation `sp=11350` if Eng), enchant Head & Legs Arcanum of Rapidity (`ench=2543`, +1% Haste) or Focus (`ench=2544`, +8 SP), Back Greater Resistance (`ench=1888`, +5 All Res; Subtlety `ench=2621` is P2), Gloves Arcane Power (`ench=7647`, +20 Arcane SP) or Minor Haste (`ench=931`), Shoulders +5 NR (`ench=2486`), and optional Boots Speed (`ench=8737`, +8%).
10. **Stop Trash AFK, Hurricane 8–11 Mob Packs, Press Trash CDs & Spot-Cover Faerie Fire (`sp=9907`) (+150–200 Trash DPS + Raid Physical DPS):** **Proof:** Across 25 trash pulls (306.61s true dead-GCDs, 66.0% True Active) you pressed 0 Elune's Light / 0 Eye / 0 AW / 0 Innervate, logged 4 zero-dmg pulls (F15, F29, F33, F35), cast 0 Hurricanes on 8–11 mob packs (F6 8, F28 9, F37 11—vs 802–967 DPS when using it on F17/F25/F40), stopped 20.86s early on F3, and paused mid-pull for Thorns/MotW (F6, F22, F25, F37); on bosses you cast 0 Faerie Fire despite gaps (F7 79.3%, F27 87.2%, F9 88.9%, F43 89.0%) where Warlocks run 0% non-stacking CoR (`sp=11717`). **Fix:** Hurricane every 4+ mob pack, rip 3m/5m CDs on long gauntlets, cut mid-pull buffing, and toss 1 instant 36 yd Faerie Fire whenever it drops (worth ~7.8% raid physical DPS).

## What You Nailed

- **Elite Eclipse Discipline (97.7% Boss Starfires) & 99 Gloomlurker:** 303/310 boss Starfires landed Eclipsed (100% on 7 bosses), driving 889.3 DPS (99) on Gloomlurker plus six 92–95 parses (F1 93, F7 92, F14 94, F20 95, F27 94, F41 95).
- **Verified Top-20 Boss-Type Trinket Swaps:** Actively swapped Draconic Infused Emblem (`sp=1318930`, 11 procs, 36.3% up) on F44 Nythus and Undead Rune of the Dawn on F36/F41, plus Sim BiS Soulrip Staff (`item=278229`, 20.3 DPS proc on F41).
- **Zero Deaths (0/38 Fights), 100% Boss Moonkin Form & Proactive Barkskins:** Survived all 38 encounters cleanly (0.1 boss DTPS) with proactive Barkskins on F41 Soul Tethers (`00:36.06`, `01:59.96`), F20, and F43.
- **Clutch Raid Utility & Dreamstate Sharing:** Delivered 2 combat Rebirths (Mega Pìnt F24 `01:33.96`, MT Dingyy Il F43 `03:36.00`), 7 Abolish Poison dispels (`sp=2893`), and 9 Dreamstate-shared Innervates (0 wasted self-casts).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **1,028.2** | 93 | 1,461.0 | 94.7% | 0 dead; Hurricane 13–15s late (4 vs 7); 2.77s AW; wrong `1:27` Purging |
| **F7** | Ancient of Decay | 1:13.7 | **781.7** | 92 | 1,168.0 | 94.9% | 0 dead, 14.6 SF CPM; skipped Purging; 0.79s AW; desynced 21.8s Pot |
| **F9** | Time-Lost Battalion | 2:29.3 | **654.6** | 89 | 856.1 | 96.6% | Pre-Wrath & 16.1s AW; 5 cancels (8.3s), 4.9s swap stall, Pot held `1:15` |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **788.6** | 94 | 980.0 | 97.3% | 96.5% MF, but ignored Stormwraith 41.3s; 1.27s AW; Pot held 50.4s |
| **F20** | Priestess of the Eclipse | 1:35.7 | **713.0** | 95 | 906.9 | 95.1% | Cleanest DoT opener (15.08s MF, 13.0s AW); 6 Collapsing Star cancels |
| **F24** | Restoration of Ala'ro | 3:44.1 | **519.8** | 60 | 868.7 | 89.2% | F opener (+2.41s), 39.6s dead, 8 cancels, Mana Pot `1:01`, Rogue Thorns |
| **F27** | Tracker Stillwind | 2:10.9 | **727.2** | 94 | 942.5 | 98.5% | Best pre-cast (-1.15s), 0 dead, 100% Eclipsed; 12.2s DoT clip; Pot `1:09` |
| **F30** | Old Gloomlurker | 2:03.2 | **889.3** | 99 | 1,145.4 | 95.0% | Raid-best 99 (467.7 SF DPS, 85.1% Purging) despite +2.98s pull & late pot |
| **F36** | Gharalis the Abyssal | 1:29.7 | **609.4** | 64 | 936.8 | 87.5% | All 3 elixirs died at `00:14–00:22`; Undead swap; Pot 53.7s; `1:20` Wail |
| **F41** | Kathris the Haunted | 2:13.8 | **734.1** | 95 | 976.8 | 98.5% | A- opener (-0.99s + 03.47s triple stack + Undead swap); 2× Barkskin |
| **F43** | Council of Thorns | 4:11.9 | **1,077.1** | 77 | 2,081.4 | 98.4% | D opener (Barkskin Sendariel); 16 clipped Hurr (6.68s); Eye `1:59`/Pot `2:40` |
| **F44** | Nythus the Dreambound | 3:42.2 | **831.8** | 89 | 1,049.9 | 97.5% | Draconic swap & only 2× Pot; Hurr ate `1:25.84` Dreamless; 9 IS clips |
| **F46** | The Wild King | 3:40.1 | **642.1** | 77 | 950.1 | 98.0% | 20/31 SFs & 26 DoTs on adds; 7 cancels; 1 Pot; 0 Elune #2 |
| **BOSS** | **All 13 Bosses** | **33:00** | **773.9** | **86.0** | — | **95.2%** | **6.35% share, 88.5% true active, 124.2s true dead, 46 cancels (~77.3s), 0 deaths** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **550.8** | — | — | **72.4%** | **645.7k dmg, 66% active; 4 zero-dmg pulls, 0 Hurr on big packs, 0 CDs** |

## Opener & Prep Checklist

**Sim APL Opener (`balance/defaults.siml`, Night Elf at 20 yd):** `-1:30 Elemental Purging` *(F7/F30)* / optional `-4.0s Headmaster's Charge (item=13937)` → -2.44s Pre-cast Wrath #1 → -0.95s Wrath #2 → `00:00.00 Eye of the Beast` *(before Wrath #2 lands!)* → `00:00.54 Elune's Light + Major Spellblasting + Moonfire (15s)` → Insect Swarm (16s) → 4× Eclipsed Starfire → 1× Wrath → refresh DoTs ONLY after expiry (`max_overlap=none`) → `1× Wrath → 2× Starfire` loop. *Hold Weakness Analyzer for `00:21` post-Eye/Elune!*

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | +0.62s B (2.11s C) | AW+Elune 06.01s (**2.77s AW!**) · Eye 51.2s | C- | Missed W #2 → 3rd W (6.24s); AW shattered; 0 SpellPot; 13.7s MF/IS clips |
| **F7** Decay | +0.48s B (1.97s C) | AW+Elune 03.95s (**0.79s AW!**) · Pot 21.8s | C | Skipped Purging on Elemental; AW died in **0.79s**; Pot desynced; 12.4s clips |
| **F9** Battalion | -0.48s B (1.01s C) | AW+Elune 04.73s (16.1s AW) · Pot `01:15.5` | B- | Clean pre-W & AW, but Pot held 75s (lost #2), Eye 44.6s, 12.9s MF/IS clips |
| **F14** Sylvestris | +0.37s B (1.87s C) | Elune 03.35s · AW 08.29s (**1.27s!**) · Pot 50.4s | C- | Ignored live Stormwraith 41.3s; missed W → 3rd W; 1.27s AW; lost Pot #2 |
| **F20** Priestess | -0.15s B (1.34s C) | AW+Elune 04.31s (13.0s AW) · Eye+Pot 34s | B+ | **Best DoT order:** wove 2× W before 15.08s MF (0 clip!); Pot off Elune |
| **F24** Ala'ro | **+2.41s B (3.90s C)** | **0 CDs/Pots in `0:00–0:25` (39.8s Elune!)** | F | +2.41s asleep; 7 casts in 20s; SF cancel 16.67s; lost 2nd Elune & 1st Pot |
| **F27** Stillwind | **-1.15s B (0.34s C)** | AW+Elune 03.69s (5.6s AW) · Pot `01:09.3` | B | Fastest pre-cast (14 casts in 20s); 12.2s MF/IS clips; Pot held 69s |
| **F30** Gloomlurker | **+2.98s B (4.46s C)** | AW+Elune 08.69s (4.9s) · **Purging 18.37s!** | C+ | 99 parse despite +2.98s nap, drinking Purging *after* 4× SF, & 11.6s IS clip |
| **F36** Gharalis | +1.05s B (2.53s C) | Elune+Eye 04.01/04.13s · Pot 53.7s | C+ | Good Undead swap & sync; all 3 elixirs died 14–22s; Pot held 54s; 12.9s clips |
| **F41** Kathris | -0.99s B (0.50s C) | **Eye+Elune 03.47s + SpellPot 03.92s** | A- | **Best pull:** pre-W + triple stack + Undead swap; Eye post-W & 12.9s clips |
| **F43** Council | +0.52s B (2.01s C) | Elune 23.6s · Eye `01:59` · Pot `02:40` | D | 3.93s Mave IS clip; 5 casts into Barkskin Sendariel; Hurr 9.01s late (24.78s) |
| **F44** Nythus | +0.88s B (2.36s C) | **Eye+Elune 03.88s + Pot 04.33s + Draconic** | B+ | BiS swap + triple stack (unlocked Pot #2); late IS (8.32s) clipped at 10.17s |
| **F46** Wild King | +0.77s B (2.25s C) | Elune+Eye 03.74s · **Pot held `02:43.2`!** | C | Eye 0.00s *after* W miss → 3rd W; lost Pot #2; 6.77s MF clip; SF cancel 23.78s |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | 13/13 Supreme Power (`sp=17628`) | 100% locked in |
| **Weapon & Oil** | Soulrip Staff (`item=278229`, `ench=7662` +65 SP) + Wizard Oil | **Confirmed Sim BiS 2H** (3× Undead proc: 20.3 DPS F41 / 10.2 F36); 1H+OH (`ench=8217`/`ench=7661`/`ench=7659`) optional alt |
| **Food & Elixirs** | +28 SP (`sp=1249520`), Nature/Arcane/Mongoose (died F36!) | Refresh 1h elixirs <10m; add **Greater Mageblood** (`sp=1250948`), **Cerebral Cortex** (`sp=10692`), **Phalanx** (`sp=1250920`), **Rumsey Rum** (`sp=25804`); Mongoose > Owl (Arcane Brilliance overwrites Owl!) |
| **Pots & Explosives** | 1/6 double Spellblasting (`sp=1251932`), 0 Cat 24 | Pre-pot **Elemental Purging** (`sp=1252558`) `-1:30` on F7 & F30; double-pot Spellblasting >2:15; add non-Eng **SAF-T Dynamite** (`sp=1269282`) / Eng Sapper (`sp=13241`) + Oil (`sp=11350`) |
| **Swap Trinkets & Relics** | Eye + AW + **verified F44 Draconic (`item=22268`) & F36/F41 Rune (`item=19812`)** | Add **Cleansed Vilebranch Icon** (`item=270276`, +24 SP/+0.5% Crit, 68.1% Top-20), **Eranikus** (`item=10455`, F1/F43), **Prism of Duality** (`item=278304`, Elves), **Old Gloomlurker Eye** (`item=278419`, Elem); keep Swarming Idol (`item=272430`) on F46 unless tunneling Valdrus |
| **Enchants** | **Head & Back BARE** · Gloves/Legs/Boots +6 SP (`ench=8492`) · Neck/Wrist BiS (`ench=8218`/`ench=7665`) | Head & Legs **Rapidity** (`ench=2543`, +1% Haste) or **Focus** (`ench=2544`, +8 SP); Back **+5 All Res** (`ench=1888`, P1 BiS); Gloves **Arcane Power** (`ench=7647`, +20 Arcane) or **Minor Haste** (`ench=931`); Shoulders **+5 NR** (`ench=2486`); optional Boots **Speed +8%** (`ench=8737`) |
| **Talents** | 36/0/15 (**0/5 Heart of the Wild**, 5/5 Nature's Focus) | Respec **5/5 HotW** (`sp=17003`, +60+ Int!): either 36/0/15 (55.8% Top-20) or 33/0/18 (2/5 Dreamstate, 0/3 Subtlety, 5/5 HotW, 5/5 Nature's Focus) |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (550.8 DPS · 645,726 Dmg · 306.61s True Dead · 0 Trash CDs)</summary>

378 trash GCDs (363 dmg), 29 Hurricanes, 26 cancels, 0 Elune's Light / 0 Eye / 0 AW / 0 Innervate across 19.5m of trash, 4 zero-dmg pulls (F15, F29, F33, F35), and 0 Hurricanes on 8–11 mob packs (F6, F28, F37).

| Fight | Trash Pack | Dur | DPS | True Act | Hurr (Mobs) | 1st Cast | Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 79.3 | 34.0% | 0 (2) | 4.47s | Travel 4.47s → 11.41s gap → Moonkin → **stopped 20.86s early** (33.78s dead) |
| **F4** | Druid of the Claw | 115.9s | 454.7 | 63.7% | 2 (9) | 4.41s | Only 2 Hurr on 9 mobs; 17.41s (`00:31`) + 8.02s (`01:10`) gaps (33.23s dead) |
| **F5** | Druid of the Claw | 25.7s | 746.8 | 81.7% | 0 (3) | 0.79s | Clean 3-mob multi-DoT, 0.00s dead |
| **F6** | Druid of the Claw | 71.4s | 552.5 | 60.2% | **0 (8)** | 1.47s | **0 Hurr on 8 mobs**; 7.24s pause for Thorns on Dingyy (`00:46.67`, 21.76s dead) |
| **F10** | Huntress | 3.2s | 466.8 | — | 0 (1) | 0.73s | 3.2s micro-pull, instant tag |
| **F11** | Blackthorne Sentinel | 39.4s | 653.1 | 80.0% | 1 (5) | 2.80s | Solid (1 Hurr, 2 cancels, 2.80s dead) |
| **F12** | Druid of the Claw | 38.9s | 613.7 | 79.1% | 2 (3) | 4.90s | 4.90s late pull (8.09s dead); 2 Hurr carried |
| **F13** | Druid of the Claw | 56.8s | 742.2 | 72.2% | 5 (2+) | 1.10s | 5 Hurr pumped 742 DPS; 5.87s gap (`00:35–00:51`, 14.32s dead) |
| **F15** | Starsong / Sendariel | 11.7s | **0.0** | 12.7% | 0 (0) | 7.90s | Zero dmg: only Travel Form @ `00:07.90` |
| **F16** | Starsong / Sendariel | 17.1s | 687.1 | 80.9% | 0 (1) | 0.27s | Crisp 0.27s start (2.99s dead) |
| **F17** | Blackthorne Sentinel | 28.9s | **966.8** | 93.0% | 3 (2+) | 1.65s | **Best trash pull:** 3 Hurr, 0.00s dead |
| **F18** | Ancient Protector | 30.4s | 518.4 | 67.8% | 0 (3) | 2.22s | 3 cancels on 30s pack (3.47s dead) |
| **F19** | Elder Frostsaber | 83.8s | 647.4 | 58.3% | 3 (8) | 7.44s | 7.44s late, 8.94s gap (`00:37.83`), 7.70s tail, 3 cancels (27.01s dead) |
| **F22** | Snow Giant | 159.4s | 562.2 | 65.5% | 4 (12) | 2.54s | **Worst dead time (46.37s)**: 4 gaps (10.6–12.8s), mid-pull MotW (`00:22.80`) |
| **F23** | Stone Giant | 44.6s | 734.6 | 76.5% | 2 (4) | 1.00s | Solid 2 Hurr (6.55s dead) |
| **F25** | Blackthorne Ranger | 34.5s | 802.2 | 86.5% | 3 (2+) | 1.37s | Strong 3 Hurr (0 dead); first 2 GCDs Thorns on melee (01.37/03.28) |
| **F26** | Snow Giant | 16.7s | 769.6 | 98.4% | 0 (1) | 0.24s | Elite 0.24s opener, 98.4% active |
| **F28** | Starsong / Sendariel | 111.9s | **361.9** | 59.5% | **0 (9)** | 6.45s | **0 Hurr on 9 mobs**; 6.45s late, Cat Form `00:50.72` (7.96s), off-heals (36.28s dead) |
| **F29** | Gloomlurker Trash | 8.7s | **0.0** | 0.0% | 0 (0) | — | Zero casts |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0.0% | 0 (0) | — | Zero casts |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0.0% | 0 (0) | — | Zero casts |
| **F37** | Ancient Protector | 95.7s | 521.7 | 70.5% | **0 (11)** | 2.75s | **0 Hurr on 11 mobs**; 3 mid-pull Thorns (`00:55.57–58.53`), 10.18s gap (23.67s dead) |
| **F38** | Stone Giant | 26.2s | 445.2 | 62.4% | 0 (2) | 7.78s | 7.78s late start |
| **F39** | Druid of the Claw | 52.8s | 656.2 | 74.3% | 2 (5) | 1.43s | Solid 2 Hurr (11.42s dead) |
| **F40** | Druid of the Claw | 33.9s | 803.9 | 81.9% | 2 (4) | 1.66s | Strong 2 Hurr, 0.00s dead |

</details>

<details>
<summary>Boss GCD Cadence, Eclipse, Cooldowns, Utility & Low-Parse Forensics (All 13 Bosses)</summary>

Raw boss >2.5s gaps = 357.72s (includes active Hurricane channels & Starfire cast bars); **True Dead-GCD = 124.21s** + **46 cancels (~77.3s)**. Only **7/310 Starfires (2.3%)** fired un-Eclipsed (>=2.70s): F7 `00:33.43` (2.98s), F9 `00:47.36` (2.97s), F14 `02:00.89` (2.72s), F36 `01:02.38` (2.98s post-Wrath miss), F44 `02:28.47` (2.98s), F46 `01:57.31` (2.72s) & `02:16.27` (2.71s). Remember Wrath never consumes Clearcasting (`sp=16870`) in Forever!

| Fight | GCDs (SF/W/MF/IS/H) | True Act | Dead (Canc) | Elune / Eye / Swap | Pots / Runes | Innervate / Util | Key Leak / Gap Receipt |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| **F1** | 50 (15/12/8/10/4) | 96.4% | 0.0s (1) | 06.0s / 51.2s / AW 2.77s | ElemPot `01:27.3` | Inn Orianna *(Shadow!)* | 5× ST IS on Treants (`01:29.24–34.97`); Hurr 13–15s late |
| **F7** | 37 (18/9/6/4/0) | 95.9% | 0.0s (1) | 04.0s / 33.2s / AW **0.79s** | SpellPot 21.8s | — | Skipped Elem Purging; tail SF cancel `01:12.01` |
| **F9** | 70 (23/15/18/12/1) | 87.3% | 7.8s (5) | 04.7s / 44.6s / AW 16.1s | SpellPot `01:15.5` (1/2) | Inn Orianna `01:03` | `01:59.84` (2.9s) & `02:11.96` (4.9s swap stall); 9.1% SF crit |
| **F14** | 75 (30/18/13/13/0) | 92.6% | 3.4s (4) | 03.4s / 49.8s / AW **1.27s** | SpellPot 50.4s (1/2) | Inn Orianna `01:43` | Ignored Stormwraith 41.3s; `02:15.43` Rain of Arrows (`sp=1272606`) |
| **F20** | 45 (19/10/9/7/0) | 84.5% | 9.9s (6) | 04.3s / 34.1s / AW 13.0s | SpellPot 34.4s | Barkskin `00:22.8` | 3 Collapsing Star (`sp=1271414`) dodge gaps (`00:40, 01:06, 01:12`) |
| **F24** | 88 (23/21/22/16/3) | 74.5% | **39.6s (8)** | 39.8s (1/2) / `01:11` / AW 4.8s | **MP `01:01`**, SP `03:05`, DR `01:55` | Inn `02:50`; Reb `01:34`; **Thorns `02:00`** | 9 gaps (`01:51.61–02:00.23` 8.62s → Thorns on Mega); Crystallize (`sp=1293889`) |
| **F27** | 67 (30/17/10/9/0) | 94.3% | 0.0s (4) | 03.7s / 36.9s / AW 5.6s | SpellPot `01:09.3` | Inn Orianna `01:45` | 0 dead; 4 short cancels around 2 Freezing Traps (`sp=1294444`) |
| **F30** | 63 (27/16/10/9/0) | 93.1% | 6.4s (2) | 08.7s / 33.9s / AW 4.9s | ElemPot 18.4s (85.1%) | Inn Arabella `01:32` | `00:00–02.98` late pull; `00:37.33–40.71` Foglurker swap (34.6% SF crit) |
| **F36** | 38 (17/10/6/5/0) | 80.5% | 16.1s (2) | 04.0s / 04.1s / **Rune swap** | SpellPot 53.7s | — | Triple elixir death `00:14–00:22`; `00:46.8` phase; `01:20.03` Wail + 1.67s tail |
| **F41** | 64 (28/16/11/9/0) | 87.1% | 16.4s (1) | 03.5s / 03.5s / **Rune swap** | SpellPot 03.9s | 2× Barkskin (`00:36, 02:00`) | `00:33.43` (10.7s) & `01:58.77` (5.6s) Soul Tether/Rip (`sp=1270498`/`sp=1269555`) |
| **F43** | 85 (8/16/19/20/16) | 89.2% | 11.7s (2) | 23.6s (1/2) / `01:59` / AW 12.2s | SP `02:40` (1/2), 2 DR | Inn `01:26`; Reb Dingyy `03:36`; 4 AP; Bark | 16 Hurr avg 6.68s (4.59s @ `04:03.54`), 7.8–10.5s wave lag |
| **F44** | 111 (41/28/20/18/3) | 95.3% | 3.5s (3) | 03.9s (1/2) / 03.9s / **Draconic 36.3%** | **2× SP (`04.3s, 02:51`)** | Inn Jet Lagg `02:22` | `00:29.78` Crushing Embrace; Hurr ate Dreamless; 9 IS / 10 MF early clips (<11.5s) |
| **F46** | 112 (31/23/29/24/0) | 86.5% | 9.5s (7) | 03.7s (1/2) / 03.7s / AW 10.5s | SP `02:43` (1/2), 2 DR | Inn Orianna `02:06`; 4 AP | `00:38.36–47.82` Malignancy (`sp=1269624`); 20/31 SFs on adds; 6 MF / 4 IS clips |

*Raid Aura Note: In Forever, BOTH Moonkin Aura (`sp=24907`) and Leader of the Pack (`sp=24932`) are 45 yd raid-wide +3% ALL Crit sharing one slot (F14 86.9%+13.1%=100%, F27 26.1%+73.9%=100%)—zero raid crit was ever lost by Miz Xx's positioning.*

</details>

<details>
<summary>#1 Zone 3002 Benchmark Decomposition (F1 Bandalar, F43 Council & F46 Wild King)</summary>

Solo Balance Druid in raid (no mirror); calibrated against n=260 Hyjal Top-20 parses and #1 Zone 3002 deep-dives.

| Metric | F1 Miz (93) vs #1 Flever | F43 Miz (77) vs #1 Kaka Pollo | F46 Miz (77) vs #1 Dobbieofc |
| :--- | :---: | :---: | :---: |
| **Spec / iLvl / Dur** | 36/0/15 · 65 · 116.5s vs 36/0/15 · 62 · 107.5s | 36/0/15 · 65 · 251.9s vs **33/0/18** · 60 · 412.9s* | 36/0/15 · 65 · 220.1s vs **33/0/18** · 61 · 167.1s |
| **Total DPS (Gap)** | 1,028.2 vs **1,461.0** (-432.8) | 1,077.1 vs **2,081.4** (-1,004.3*) | 642.1 vs **950.1** (-308.0) |
| **Intellect (5/5 HotW)** | 302 vs **364** (-62 Int) | 302 vs **324** (-22 Int) | 302 vs **365** (-63 Int) |
| **Starfire (Casts / CPM / DPS)** | 15 / 7.7 / 254.0 vs 10 / 5.6 / 165.9 | 8 / 1.9 / 67.6 vs 4 / 0.6 / 18.8 | 31 / 8.4 / 233.2 vs **32 / 11.5 / 374.0** |
| **Wrath (Casts / CPM / DPS)** | 12 / 6.2 / 79.1 vs 7 / 3.9 / 76.7 | 16 / 3.8 / 55.0 vs 38 / 5.5 / 85.3 | 23 / 6.3 / 93.6 vs 20 / 7.2 / 125.4 |
| **Moonfire (C / Ticks/c / Up)** | 8 / 3.88 / 76.8% vs 5 / 4.80 / 69.7% | 19 / 4.68 / 70.2% vs 12 / 5.00 / 43.6% | 29 / **2.69** / 93.2% vs 21 / **3.95** / 93.6% |
| **Insect Swarm (C / Ticks/c / Up)** | 10 / 7.70 / 76.8% vs 5 / 6.20 / 58.8% | 20 / 6.55 / 73.6% vs 18 / 7.22 / 51.8% | 24 / **4.96** / 88.5% vs 20 / **5.90** / 96.1% |
| **Hurricane (C / Dur / Up / DPS)** | 4 / 7.90s / 27.1% / 401.3 vs **7 / 7.77s / 50.6% / 957.1** | 16 / **6.68s** / 42.5% / 706.1 vs **29 / 7.98s / 56.1% / 1,845.6** | 0 vs 1 (16.4 DPS) |
| **Pots / Extras** | 0 SP (late Elem 25%) vs 1 SP + **Eranikus 101.0 DPS** | 1 SP (11.9%) vs 0 (long prog mega-stack) | 1 SP (13.6%) vs **2 SP (35.9%)** + Sapper 19.8 + Oil 4.9 |

*\*Kaka Pollo's 412.9s kill stacked 112.7 Hurr hits/cast vs Miz's 47.1; even kill-speed adjusted, ~250–350 DPS was lost to wave lag, 6.68s clips, Barkskin pull, late Eye/Pot, and missed Elune #2.*

</details>

<details>
<summary>Talent Tree Comparison vs. Live Top-20 & Sim Meta (36/0/15 vs. 33/0/18)</summary>

| Talent (`sp=`) | Miz (36/0/15, 0/5 HotW) | #1 F1 (36/0/15, 55.8% Meta) | #1 F43/F46 (33/0/18, Sim APL) | Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Core Balance (31 pts)** | 31/31 | 31/31 | 31/31 | Identical core (Starlight Wrath 5, Genesis 5, Moonglow 3, Nature's Majesty 2, Splendor 1, Reach 2, IS 1, Moon & Stars 2, Vengeance 5, Nature's Grace 1, Eclipse 3, Moonkin 1) |
| **Dreamstate** (`sp=408258`) | 5/5 | 5/5 | 2/5 | Strong at 5/5 ONLY paired with 5/5 HotW |
| **Heart of the Wild** (`sp=17003`) | **0/5 (MISSING!)** | **5/5** | **5/5** | Resto Tier 1 (+10% Int): missing it cost **-62 to -63 Int** despite +3–5 ilvl! |
| **Nature's Focus** (`sp=17063`) | 5/5 | 0/5 | **5/5** | Starfire is already 100% pushback-immune; never cut HotW for this (use 33/0/18 for both!) |
| **Subtlety** (`sp=17118`) | 2/3 | 2/3 | 0/3 | Threat never capped; 33/0/18 cuts Subtlety + 3 Dreamstate to keep both HotW & Nature's Focus |
| **Reflection / Naturalist** (`sp=17106`/`sp=17069`) | 3/3 / 5/5 | 3/3 / 5/5 | 3/3 / 5/5 | Identical Resto core (50% casting Spirit regen + 10% all dmg) |

</details>
