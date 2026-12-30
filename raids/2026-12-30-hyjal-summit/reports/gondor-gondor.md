# Gondor Gondor — Arms Warrior Hyjal Summit Review

**Verdict:** You carried **46.2% of the entire raid's interrupts (12/26)**, maintained **100% Flask of Natural Aggression (13/13)**, ran a point-for-point #1-meta 32/18/1 tree, dropped a **95 parse on Stillwind**, and matched #1 Arms's Execute pace on Wild King (**129.1 DPS**). What dragged you to **647.6 Boss DPS (57.0 avg)** were pure execution and prep leaks: 0/13 pre-pull setups plus 93 boss Sunders (25 on Council for a 9 parse in the exact Destiny sword #1 used for 1,280.1 DPS), 0% raid-wide Battle Shout on six bosses, an end-of-raid consumable collapse across F41–F46, and a preventable 55-HP overkill death on Priestess.

## Priority Fixes

1. **Run the Sim APL pre-pull (-4.0s → -0.9s) and cap opener Sunder at 1–2 casts (+60–110 Boss DPS):** **Proof:** Zero pre-pull casts (0/13) and 46 opener Sunders (`sp=11597`) buried 1st Mortal Strike (`sp=21553`) at +11.67s avg (+18.68s F24, +16.18s F30 after Sundering a Foglurker at +08.67s, +14.21s F1) and 1st Slam at +20.11s (+56.02s F43), plus F41's 3-stance tango (00:00.46→01.94→02.92) and F44's +02.22s ST Whirlwind burying 2.0× Dragonkin Spearing Strike (1,091.6 avg!) to +12.72s. **Fix:** Pre-pull -4.0s Battle Stance (`sp=2457`) → -3.0s Bloodrage (`sp=2687`) + Battle Shout (`sp=11551`) → -1.5s Reckless Swings (`sp=1329555`) → -0.9s Charge (`sp=11578`) → 1–2 Sunders max → Rend R7 (`sp=11574`; or Spear first on Nythus/Giants) → MS by +03.5s → Slam by +05.0s, holding ST Heroic Strike (`sp=11567`) until Rage ≥ 80.
2. **Maintain 100% raid-wide Battle Shout (fix 0% raid-wide on 6 bosses + 0% on Council) (+116 personal / +800–1,000 raid AP):** **Proof:** Forever Rank 6 Battle Shout (`sp=11551`, 3m, 20–30 yd raid-wide) was 0.00% raid-wide on F1, F7, F14, F27, F30, F41 (726.5s) and 0.00% personal on F43 (46.87% weighted overall—note LotP/Moonkin share the exact same +3% raid-wide crit, so zero crit was lost there). **Fix:** Shout at -3.0s pre-pull every boss, refresh <10s left, and stay inside 20–30 yd on spread fights.
3. **Stop tunneling Barkskin, burning 25 Sunders, and Pummel-camping Zerk on F43 Council (9 parse → +500–700 DPS):** **Proof:** Wielding the exact same ilvl 57 Destiny (`item=647`) as #1 Shoop Shanghai (1,280.1 DPS), you posted 468.9 DPS by spending 25 GCDs on Sunder (8 during Execute `03:40.87–04:00.33` at 98.5% boss uptime), hitting Barkskinned Mave/Sendariel (95.7% up, halving MS to 707.8 vs. 1,355), camping Berserker 65.8% with 18.87s frozen before 5 Pummels (incl. wrong-target Sendariel `+01:25.45`), dumping 23 ST HS vs. 0 on #1, and waiting 56s for Slam & `02:02.89` for 1st SS. **Fix:** Stay 65%+ Battle Stance on unshielded targets + Treants, cap Sunders at 2 total (93 boss Sunders raid-wide), bind a 1-button focus macro (`/cast [nostance:3] Berserker Stance; Pummel`) for 0s dead waiting, and dump rage into Cleave (`sp=20569`).
4. **Press Sweeping Strikes every 30s + Whirlwind/Cleave on every multi-target boss (+120–280 Cleave DPS):** **Proof:** You cast 0 Sweeping Strikes (`sp=12292`) on F1 Bandalar (`+00:20.80`/`+01:21.52` Treants vs. #1 Ahl's 2 SS = 59.7 DPS + 5 WW = 152.5 DPS), 1 SS on F43 (2.1 DPS vs. #1 Shoop's 5 SS = 132.2 DPS + 13 WW = 191.7 DPS), 1 on F9, and 1 on F24 with 7s left (`03:36.58`). **Fix:** Pool 55+ Rage, pop off-GCD SS on CD (7–8 casts on Council), replace HS with Cleave (Rage ≥ 30), and dance briefly to Berserker for WW (`sp=1680`) on 2–4 targets.
5. **Align unshared Retaliation, Recklessness, BHB (never overlap!), and 2-Pot Mighty Rage (+60–120 Boss DPS):** **Proof:** You cast 0 Retaliations (`sp=20230`, unshared 15m CD—#1 Bandalar got 123.0 DPS), only 2 Recklessness (`sp=1719`: F14 had a 4.05s dead gap inside it; F46 fired after elixirs expired w/ 0 MRP), wasted BHB (`sp=1318944`) on F7 (`01:11.31`, 2.43s left) & F44 (`01:39.77`, 3.93s AFTER +100% Dreamless Waking following 6.62s dead gaps `01:25.69–01:32.31`), and wasted MRP (`sp=17528`) on F30 (`01:57.08`, 6.16s left) while skipping it on 7/13 bosses (F14/F20/F36/F41/F43/F44/F46). **Fix:** Never overlap BHB (+5% Crit) with Recklessness (+100% Crit)—hand BHB (-35s→-15s) into Reck (-15s→0s) respecting raid stagger, pop Retaliation on Bandalar Treants, bank 60+ Rage for F44 `01:25.84`, and pop 2× MRP (`00:05` + `02:05`) on >2:20 bosses.
6. **Fix your F41–F46 consumable collapse and add free stacking Forever consumes (+80–140 DPS on Rootspire):** **Proof:** You had 0 Firewater (`sp=17038`) on F41–F46, 0 Well Fed (`sp=1248422`) on F41, Mongoose (`sp=17538`, 59.8%) & Greater Str (`sp=11405`, 61.4%) expired mid-fight on F46 before Reck + 21 Executes, 0/13 Chili (`sp=15852`)/Phalanx (`sp=1250920`)/Rumsey (`sp=25804`)/R.O.I.D.S. (`sp=10667`)/Minor Force (`sp=1245249`)/explosives, and drank elixirs mid-combat (F22 `00:11.10`/`00:14.64`) + cancelled a stone mid-pull (F35 `00:00.61`). **Fix:** Refresh <10m buffs before Rootspire, upgrade Giants → Juju Power (`sp=16323`, +30 Str) + Juju Might (`sp=16329`, +40 AP), stack Chili + Phalanx + Rumsey + R.O.I.D.S. + Minor Force, pre-pot Beast Slaying (`sp=1252559`) on Sylvestris/Gloomlurker, and throw non-Engineer SAF-T Clever Dynamite (`item=260814`, `sp=1269282`) every 1m.
7. **Enchant all 3 bare slots (including ilvl 70 BiS Boots!), swap to +2% Crit stone, and bring swap trinkets (+55–85 Boss DPS):** **Proof:** Eye of Rend, Devilsaur Leggings, and ilvl 70 Tier 1 Greaves of Glory were bare; Wrists had +9 Stam (`ench=1886`), Chest +3 (`ench=928`), Hands +10 (`ench=8207`); Destiny ran Dense +8 (`sp=16641`); and you made 0 trinket swaps (missing Seal of the Dawn `item=13209` on F36 75% / F41 85% Top-20 and Heart of Wyrmthalak `item=22321` 77.7% Top-20). **Fix:** Apply Head/Legs Arcanum of Rapidity (`ench=2543`, +1% Haste; or +8 Str `ench=1506`), Boots Speed +8% (`ench=8737`, never nerfed +4% `ench=911`), Wrist +9 Str (`ench=1885`), Chest +4 (`ench=1891`), Hands +15 Str (`ench=2563`), Elemental Sharpening Stone (`item=18262`, `ench=2506`, stacks w/ WF), bag Seal of the Dawn for Undead, and farm Heart of Wyrmthalak (Chained Essence `item=10455` on F1/F43).
8. **Camp Battle Stance (80–88% ST), push 36.5 → 48–55+ CPM via on-CD Slam & Hamstring WF-fishing, and stay behind bosses (+60–100 Boss DPS):** **Proof:** F41 camped Berserker 68.9% (yielding 1 OP, 3 Spear, 3 Rend, 8 MS); F46 trailed #1 Dax Xo by -12.4 CPM (1.9 vs. 3.7 Slam, 1.9 vs. 7.3 Hamstring → 32 vs. 39 WF hits = -93.6 WF DPS) with two 6.00s MS→MS gaps (`01:59.53`, `02:39.83`) and a cancelled Slam into 7.03s dead (`01:11.08`); and frontal parries spiked MS misses to 40% (F9), 21% (F14), and 17.4% (F46). **Fix:** Camp Battle Stance, press MS every 6.0s and Improved Slam (`sp=1310200`—zero swing reset in Forever) every 10.0s without cancelling, fish WF/Sword Spec/Crusader with Hamstring (`sp=7373`) in open GCDs, and hug the rear 180° arc (80 Hit Rating cap).
9. **Prevent survivable deaths (F20 55-HP overkill) with Phalanx/Rumsey and a panic macro (+200+ DPS on F20):** **Proof:** You died at F20 `01:13.67` by 55 HP overkill to Lunar Mark (`sp=1271351`) + 2× Lunar Cascade (`sp=1294848`) after freezing 11.24s post-`01:02.43` with potion CD unused, 0 Defensive Stance (`sp=71`, -10% DR = ~780+ saved), 0 unshared Shield Wall (`sp=871`), and 0 Phalanx/Rumsey (+550 max HP). **Fix:** Run Phalanx + Rumsey full-time and bind `/cast Defensive Stance` + `/use Major Healing Potion` / Healthstone for <40% HP DoT spikes.
10. **Press Berserker Rage on fears/AoE and erase 457.88s trash dead gaps (4 zero-DPS pulls) (+120+ Trash DPS):** **Proof:** Only 2 Berserker Rages (`sp=18499`) all night—you ate the full 8.01s Piercing Wail (`sp=1287735`, F36 `01:20.03`, 11.13s tail) and Gruesome Wail (`sp=1271848`, F30); on trash you logged 4 zero-DPS pulls (F15/F29/F33/F35), 88.73s dead on F22, 56.52s on F28 (0 WW/Cleave), 49.06s on F37, 42.91s on F19 (6.53s late + 8.11s tail AFK), and 54 trash Sunders. **Fix:** Break fears instantly with Berserker Rage (and pop pre-AoE for 4× damage-taken rage), re-buff running between packs, Charge <1.0s, press SS+WW+Cleave on packs, and slam 2.0× Spearing Strike on Snow/Stone Giants (F22/F23/F26/F38).

## What You Nailed

- **Carried 46.2% of Raid Interrupts (12/26):** More than double any teammate—landed 6/11 Tranquility (`sp=1280634`) kicks on Council, stopped Kathris Shriek (`sp=1269546`, `01:04.49`), and killed F28 Shadow Bolt Volley (`sp=9081`, `01:47.60`) + 3× Wrath.
- **Top-Bracket ST Ceiling on Clean Pulls:** Posted 95 Stillwind (861.8 DPS, synced BHB + MRP), 89 Decay (780.3 DPS, 85.4% eff, 45.6 CPM, 1 gap), 84 Gharalis (689.7), and 81 Sylvestris (830.1, 17-cast opener).
- **#1-Pace Execute Finish & Clean Overpower Mechanics:** Pumped 21 Executes on F46 Wild King (129.1 DPS vs. #1's 132.0, Rank 6 raid) despite expired elixirs, landed 97/97 Overpowers @ 81.4% crit (102.4k dmg), and ran verified max-rank Rend R7.
- **100% Meta Build, Flask Commitment & Custom Enchants:** Exact #1 32/18/1 tree, 100% Flask of Natural Aggression (`sp=1293741`) on 13/13 bosses, 96–99% active on 10/13 bosses, and Forever Neck +5 Str (`ench=856`) & Cloak +5 Agi (`ench=7667`).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **857.4** | 74 | 1,710.9 | 97.4% | 0% BShout, 0 SS/Reck/Retal/BHB; 4 Sunders pushed 1st MS to 14.21s |
| **F7** | Ancient of Decay | 1:13.7 | **780.3** | 89 | 1,219.7 | 95.7% | Cleanest 85.4% eff (45.6 CPM); 0% BShout; BHB popped 2.43s pre-kill |
| **F9** | Time-Lost Battalion | 2:29.3 | **532.1** | 48 | 1,064.1 | 96.3% | 40% MS avoidance (6/10); 10 Sunders; 1 SS/1 WW; MS avg 14.96s |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **830.1** | 81 | 1,400.7 | 98.8% | Fastest MS (7.77s), 2 SS + Reck (4.05s gap inside!); 0% BShout; 11 Sunders |
| **F20** | Priestess of the Eclipse | 1:35.7 | **445.8** | 29 | 1,371.4 | 75.1% | Died `01:13.67` by 55 HP overkill after 11.24s freeze; 0 Pot/Def Stance |
| **F24** | Restoration of Ala'ro | 3:44.1 | **501.9** | 52 | 1,030.7 | 74.3% | 6.06s late pull (MS 18.68s); wave gaps; 1 SS (7s left); 9 Sunders |
| **F27** | Tracker Stillwind | 2:10.9 | **861.8** | 95 | 1,261.2 | 98.6% | Peak parse (synced BHB + MRP); 0% BShout; 4 pull Sunders; 12.46s trap |
| **F30** | Old Gloomlurker | 2:03.2 | **665.0** | 69 | 1,474.9 | 94.1% | 4.74s late; Sundered Foglurker; 0% BShout; MRP wasted 6.16s pre-kill |
| **F36** | Gharalis the Abyssal | 1:29.7 | **689.7** | 84 | 968.0 | 96.2% | Clean 84 (91.9% BShout); no Dawn; 0 MRP/BHB; full 8s Wail (0 ZR) |
| **F41** | Kathris the Haunted | 2:13.8 | **398.2** | 26 | 1,146.8 | 96.2% | 0 Food/Firewater/Dawn/BShout/MRP; 3-stance pull + 68.9% Zerk (1 OP, 3 Spear) |
| **F43** | Council of Thorns | 4:11.9 | **468.9** | 9 | 1,280.1 | 98.6% | 25 Sunders (8 Execute); 1 SS vs #1's 5; 56s Slam; 65.8% Zerk |
| **F44** | Nythus the Dreambound | 3:42.2 | **764.9** | 26 | 1,569.7 | 98.7% | Opened ST WW (2× Spear waited 12.72s); 6.62s dead in Dreamless; BHB 3.9s late |
| **F46** | The Wild King | 3:40.1 | **767.3** | 59 | 1,223.6 | 98.6% | Elite 21-Exec finish (129.1 DPS); Mongoose/Giants expired pre-Reck; 17.4% MS miss |
| **BOSS** | **All 13 Bosses** | **33:00** | **647.6** | **57.0** | **1,286.3** | **94.8%** | **1.28M dmg, 1 death, 0/13 pre-pulls, 0% Raid BShout (6×), 93 Boss Sunders** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **469.1** | — | — | **72.7%** | **4 zero-DPS pulls (F15/29/33/35); 457.9s gaps; F22 mid-pull elixirs** |

## Opener & Prep Checklist

**Sim APL Opener (`arms.apl.json`, 32/18/1 Arms):** -4.0s Battle Stance (`sp=2457`) → -3.0s Bloodrage (`sp=2687`) + Battle Shout (`sp=11551`) → -1.5s Reckless Swings (`sp=1329555`) → -0.9s Charge (`sp=11578`) → 0.0s 1–2× Sunder max + SAF-T Dynamite / Sapper → 1.5s Rend R7 (`sp=11574`; or 2.0× Spearing Strike `sp=1310222` on Nythus/Giants!) → 3.0s Mortal Strike (`sp=21553`) → 4.5s Improved Slam (`sp=1310200`) → 6.0s Spearing Strike → Overpower / Hamstring WF-fish (ST HS only at Rage ≥ 80; Sweeping Strikes + Cleave / brief WW on 2+ targets; MRP at `00:05–00:15` on >2:20 fights).

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:00.51` Charge | 0 BHB/SS/Retal/Reck · MRP `01:39.27` | C- | 4 of first 6 GCDs Sunder → 1st MS 14.21s, Slam 17.00s, RS 25.50s, 0% BShout, 0 SS |
| **F7** Decay | `00:00.81` Charge | MRP `00:28.73` · BHB `01:11.31` (2.4s left!) | B- | Clean `Charge→Spear`, then 4 Sunders (MS 10.66s), 0% BShout, BR at 44.27s |
| **F9** Battalion | `00:00.70` Zerk | 0 opener CDs · SS `01:10.31` · MRP `01:19.69` | D+ | Pointless Zerk start + low-rage HS (03.76s) pre-Battle; Rend 09.32s, MS 12.80s |
| **F14** Sylvestris | `00:00.70` Battle | BHB `00:35.76` · SS `01:14.52` · Reck `01:19.15` | B | Best opener (17 casts, MS 07.77s, 2 Sunders); 0% BShout, 4 early HS delayed Slam 17.20s |
| **F20** Priestess | `00:00.80` Charge | 0 CDs / 0 Pots / 0 BHB all fight | C | Crisp pull (MS 07.97s), then 3rd Sunder (09.47s), late Slam (14.15s), 6.63s gap (15.74s) |
| **F24** Ala'ro | `00:06.06` Zerk | MRP `02:35.31` (1/2) · BHB `03:15.39` · SS `03:36.58` | F | 6.06s AFK pull, skipped Charge for Intercept dance, 4 Sunders → MS 18.68s, Slam 23.16s |
| **F27** Stillwind | `00:00.57` BR | Synced BHB `01:50.21` + MRP `01:53.29` (95!) | C+ | Fast pull, then 4 Sunders + early HS (05.39s) → MS 12.42s, Slam 14.92s, 0% BShout |
| **F30** Gloomlurker | `00:04.74` BR | BHB `01:45.15` · MRP `01:57.08` (6.2s left!) | F | 4.74s late, missed Charge, Sundered Foglurker (08.67s), MS 16.18s, Slam 21.26s, 0% BShout |
| **F36** Gharalis | `00:01.84` Charge | 0 BHB / 0 MRP / 0 Reck · RS `01:00.48`! | D+ | Late pull + 4 Sunders + combat BShout (07.31s) → MS 11.81s, Slam 21.99s, RS absent 60s |
| **F41** Kathris | `00:00.46` Battle | 0 BHB / 0 MRP / 0 Reck / 0 Food / 0 Firewater | D- | 3-stance pull tango (0.46→1.94→2.92), 3 Sunders (MS 10.63s), Slam cancel (12.12s), Zerk camp |
| **F43** Council | `00:00.96` Battle | 0 BHB / 0 MRP (0/2) / 0 Reck · SS `02:02.89` | F | 5 of first 11 GCDs Sunder, 1 MS in 25s, 0 Slam until 56.02s, ST HS on 4 bosses, 0% BShout |
| **F44** Nythus | `00:01.23` BR | 0 MRP (0/2) / 0 Reck · BHB `01:39.77` (3.9s late!) | D- | Opened Zerk ST WW (02.22s, 601 dmg) + combat BShout/RS, burying 2.0× Spear (1,092 avg) to 12.72s |
| **F46** Wild King | `00:01.06` Zerk | 0 MRP (0/2) · BHB `01:38.75` · Reck `03:03.36` | C+ | High 18-cast start, but useless `Zerk→BR→Battle`, 3 Sunders (MS 08.88s), 24.18s combat BShout |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Shouts** | Flask of Natural Aggression (`sp=1293741`) 13/13 · BShout 46.9% | Keep Flask 13/13; pre-pull **Battle Shout** (`sp=11551`, 3m raid-wide) for 100% raid uptime |
| **Weapon & Stone** | Destiny (ilvl 57, Crusader `ench=1900`, Dense +8 `sp=16641`) | Swap to **Elemental Sharpening Stone** (`item=18262`, `ench=2506`, +2% Crit—100% #1s, stacks w/ WF) |
| **Food & Elixirs** | Well Fed 12/13 (0% F41) · Mongoose/Giants expired F46 · Firewater 9/13 | Refresh <10m pre-Rootspire; upgrade Giants → **Juju Power** (`sp=16323`, +30 Str) + **Juju Might** (`sp=16329`); stack **Chili** (`sp=15852`) + **Phalanx** (`sp=1250920`) + **Rumsey** (`sp=25804`) + **R.O.I.D.S.** (`sp=10667`) + **Minor Force** (`sp=1245249`) |
| **Pots & Explosives** | Mighty Rage (`sp=17528`) 6/13 (0 on F41–F46) · 0 explosives | Pop 1–2 **Mighty Rage** (`00:05` + `02:05` on >2:20 bosses), pre-pot **Beast Slaying** (`sp=1252559`) on F14/F30, throw **SAF-T Clever Dynamite** (`item=260814`, `sp=1269282`, 0 Eng req) every 1m |
| **Swap Trinkets** | Hand of Justice + Blackhand's Breadth (0 swaps all night) | Swap **Seal of the Dawn** (`item=13209`, +78 AP vs. Undead, 75–85% Top-20) on F36/F41; farm **Heart of Wyrmthalak** (`item=22321`, 77.7% Top-20); opt Chained Essence (`item=10455`) F1/F43 |
| **Enchants** | Bare Head/Legs/ilvl 70 Boots · Wrist +9 Stam · Chest +3 · Hands +10 | Head/Legs **Rapidity** (`ench=2543`, +1% Haste) or +8 Str (`ench=1506`), Boots **Speed +8%** (`ench=8737`, never nerfed `ench=911`), Wrist **+9 Str** (`ench=1885`), Chest **+4** (`ench=1891`), Hands **+15 Str** (`ench=2563`), opt Shoulder NR (`ench=2486`) & Scope (`ench=664`) |
| **Talents** | 32/18/1 Arms (identical to 21/22 Phase 1 #1 Arms parses) | Keep 32/18/1 on Destiny; shift to **18/33/0 DW Fury** (1,230.0 Top-20 med, #1 overall Hyjal spec) once two P1 1H weapons drop |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (469.1 DPS · 72.7% Active · 457.9s in >2.5s Gaps)</summary>

652 casts (33.4 CPM, 57.7% On-GCD eff), 4 zero-DPS pulls (F15, F29, F33, F35), 54 trash Sunders, 5 cancelled casts (F6, F22, F25, F28 Slams + F35 sharpening stone), and mid-combat elixirs (F22). Note: Snow/Stone Giants (F22, F23, F26, F38) take 2.0× damage from Spearing Strike (`sp=1310222`).

| Pull | Pack | Dur | DPS | Active | 1st Cast | Gaps >2.5s | Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 208.6 | 94.0% | 1.42s | 8.7s | Solid 40.8 CPM (7 MS, 1 SS, 3 Sun); armor DR |
| **F4** | Druid of the Claw | 115.9s | 472.2 | 86.2% | 2.07s | 36.9s | Wrath kick (`01:39.28`); only 1 SS in 116s; 6.10s/5.42s gaps |
| **F5** | Druid of the Claw | 25.7s | 663.5 | 78.6% | 3.27s | 6.0s | 3.27s late; crisp SS+Cleave burst |
| **F6** | Druid of the Claw | 71.4s | 421.1 | 79.5% | 3.02s | 30.2s | Wrath kick (`01:03.20`); 2 SS; cancelled Slam (`01:07.70`) |
| **F10** | Huntress | 3.2s | 108.4 | 0.0% | 0.03s | 0.0s | Micro 3s mob (1 WW, Def Stance `00:00.78`) |
| **F11** | Blackthorne Sentinel | 39.4s | 470.7 | 93.3% | 1.88s | 16.4s | 0 WW; 6.17s & 4.56s gaps |
| **F12** | Druid of the Claw | 38.9s | 665.6 | 91.1% | 1.92s | **0.0s** | Cleanest pull (44.7 CPM, Charge Stun kick), 6 Sunders |
| **F13** | Druid of the Claw | 56.8s | 585.9 | 93.9% | 0.33s | 18.1s | Snappy pull + 2 SS; 8.32s gap (`00:26.33`) |
| **F15** | Starsong / Elder | 11.7s | **0.0** | 0% | — | 0.0s | 100% AFK / 0 casts |
| **F16** | Starsong / Elder | 17.1s | 494.6 | 89.1% | 1.03s | 3.3s | 5 of 15 casts spent on Sunder Armor |
| **F17** | Blackthorne Sentinel | 28.9s | 535.8 | 79.7% | **4.51s** | 8.3s | 4.51s late; solid cleave once engaged |
| **F18** | Ancient Protector | 30.4s | 549.5 | 81.0% | 3.42s | 7.3s | 3.42s late; 5 Sunders, 1 MS |
| **F19** | Elder Frostsaber | 83.8s | 614.0 | 82.1% | **6.53s** | **42.9s** | 6.53s late + 8.11s tail AFK + 7.29s mid-gap (51% dead) |
| **F22** | Snow Giant | 159.4s | 358.5 | 67.9% | **4.99s** | **88.7s** | Drank Mongoose (`00:11.10`) & Giants (`00:14.64`) **mid-pull**; 0 SS; 3× 12–15s gaps; Slam cancel |
| **F23** | Stone Giant | 44.6s | 475.5 | 93.3% | 2.04s | 14.8s | 0 SS (use 2.0× Spear vs. Giants) |
| **F25** | Blackthorne Ranger | 34.5s | 563.8 | 86.0% | 3.36s | 15.8s | Cancelled Slam (`00:13.08`); 0 SS |
| **F26** | Snow Giant | 16.7s | 531.9 | 63.0% | 2.94s | 2.9s | 3 Sunders in 16.7s |
| **F28** | Starsong / Elder | 111.9s | 466.3 | 79.2% | **5.17s** | **56.5s** | Clutch Volley kick (`01:47.60`), but 0 WW/0 Cleave, 14.76s gap (`00:47.06`), Slam cancel |
| **F29** | Gloomlurker (pack) | 8.7s | **0.0** | 0% | 3.25s | 8.7s | Pressed Berserker Stance (`00:03.25`) only — 0 dmg |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0% | — | 0.0s | 100% AFK / 0 casts |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0% | 0.61s | 4.4s | Applied & cancelled Dense Sharpening Stone mid-pull (`00:00.61`) |
| **F37** | Ancient Protector | 95.7s | 427.7 | 92.3% | **4.73s** | **49.1s** | Wrath kick (`00:07.21`); three 8s+ gaps (51% dead) |
| **F38** | Stone Giant | 26.2s | 494.7 | 86.5% | 0.94s | 6.5s | 5 Sunders in 26s pull |
| **F39** | Druid of the Claw | 52.8s | 565.8 | 95.1% | 1.46s | 20.5s | 6.40s Exec→Charge gap (`00:20.04`); 3.33s tail |
| **F40** | Druid of the Claw | 33.9s | **704.6** | 92.4% | 1.85s | 11.7s | Peak trash DPS (3 WW, 4 Cleave); still 0 SS |

</details>

<details>
<summary>Boss GCD Cadence, Cooldown Drift, Cast Cancels & Avoidance Audit (All 13 Bosses)</summary>

1,204 boss casts (36.5 CPM, 875/1,319.7 On-GCD = 66.3% eff, 607.55s across 129 >2.5s gaps). 3 boss Slam cancels (F20 `00:56.62`, F41 `00:12.12`, F46 `01:11.08`). Overall avoidance: MS 8.16% (40% F9, 21.1% F14, 17.4% F46, 10% F43), Cleave 10.0%, Hamstring 7.37%, WF 5.46%, Exec 5.19%, Melee 4.77%.

| Fight | On-GCD (CPM) | Gaps >2.5s | MS (6s) | Spear / RS (15s) | BSh / Sun / SS | Pots & Major CDs | Worst Dead Gaps & Verified Cause |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **F1** | 76.0% (41.2) | 7 / 20.7s | 14/20 (7.4s) | 5/8 · 4/8 | 0% / 4 / 0 | MRP `01:39.27` · 0 BHB/Reck | 3.60s (`00:37.07`), 3.59s (`00:51.49`), 2.73s tail |
| **F7** | 85.4% (45.6) | 1 / 3.8s | 8/13 (6.5s) | 5/5 · 4/5 | 0% / 4 / 0 | MRP 28.73 · BHB `01:11.31` | Lone 3.79s gap (`00:59.39` Mycosis); BHB 2.43s pre-kill |
| **F9** | 65.3% (35.8) | 12 / 45.6s | 10/25 (15.0s) | 7/10 · 5/10 | 86% / 10 / 1 | SS `01:10` · MRP `01:20` · BHB `01:42` | 8.09s swap (`01:56.69`), 4.50s (`00:58.83`), 3.17s post-BHB |
| **F14** | 75.8% (42.9) | 6 / 24.4s | 19/25 (7.3s) | 8/10 · 4/10 | 0% / 11 / 2 | BHB 35.8 · Reck `01:19.15` · 0 MRP | **4.05s dead inside Reck (`01:23.09`)**; 4.96s swap (`01:35.09`) |
| **F20** | 42.3% (24.5) | 4 / 47.5s | 8/16 (7.8s) | 3/7 · 3/7 | 77% / 3 / 0 | **0 CDs / 0 Pots** | **33.26s tail** (11.24s freeze + 22s dead); 6.63s Starfall (`00:15.74`) |
| **F24** | 49.5% (28.7) | 20 / 123.4s | 16/38 (12.5s) | 8/15 · 6/15 | 93% / 9 / 1 | MRP `02:35` · BHB `03:15` · SS `03:37` | Wave gaps (18.7s, 15.1s, 12.4s), 6.06s pull, 3.20s Cyclone post-MRP |
| **F27** | 67.6% (38.1) | 10 / 41.1s | 13/22 (9.5s) | 7/9 · 3/9 | 0% / 5 / 0 | BHB `01:50.21` + MRP `01:53.29` | 12.46s Howling Wind/Arrow (`01:00.00`), 4.10s Trap (`01:26.57`) |
| **F30** | 74.2% (38.9) | 7 / 32.9s | 12/21 (8.1s) | 7/9 · 4/9 | 0% / 3 / 0 | BHB `01:45.15` · MRP `01:57.08` | 7.64s (`01:35.95`), 5.76s (`00:43.89`), 4.74s pull, 3.88s Wail (0 ZR) |
| **F36** | 75.2% (38.1) | 4 / 22.8s | 9/15 (8.2s) | 4/6 · 1/6 | 92% / 6 / 0 | **0 BHB / 0 MRP / 0 Reck** | **11.13s tail** (8.01s Piercing Wail `01:20.03`, 0 ZR); 6.29s (`00:45.67`) |
| **F41** | 52.7% (29.1) | 8 / 52.7s | 8/23 (12.3s) | 3/9 · 3/9 | 0% / 6 / 0 | **0 BHB / 0 MRP / 0 Reck** | 3× Soul Tether (12.48s, 9.57s, 7.89s), 7.71s Vent, 5.07s Exec |
| **F43** | 66.7% (39.3) | 20 / 69.7s | 20/42 (12.5s) | 6/17 · 9/17 | 0% / **25** / 1 | SS `02:02.89` · **0 BHB/MRP/Reck** | **18.87s Pummel-camping freezes** (5.23s, 3.72s, 3.70s, 3.12s, 3.10s) |
| **F44** | 72.9% (39.7) | 14 / 50.1s | 25/38 (7.3s) | 13/15 · 11/15 | 98% / 3 / 1 | BHB `01:39.77` · **0 MRP/Reck** | **6.62s dead inside Dreamless (`01:25.69–01:32.31`)**; 10.27s Bramble (`00:29.62`) |
| **F46** | 68.8% (35.4) | 16 / 73.0s | 23/37 (7.5s) | 11/15 · 8/15 | 99% / 4 / 2 | BHB `01:38.75` · Reck `03:03.36` · 0 MRP | 12.80s Fixate (`02:08.07`), 7.03s Slam cancel (`01:11.08`), two 6.00s MS→MS |

</details>

<details>
<summary>#1 Arms Benchmark Decomposition (Bandalar, Same-Destiny Council & Wild King) + F20 Death Forensics</summary>

#### F43 Council of Thorns: Gondor (Destiny) vs. #1 Shoop Shanghai (Exact Same Destiny Sword!) — Gap: -811.2 DPS

| Metric | Gondor (251.9s, 9 Parse) | #1 Shoop Shanghai (143.1s) | Primary Driver |
| :--- | :---: | :---: | :--- |
| **DPS / CPM / Stance** | 468.9 / 39.3 / **32.7% Bat · 65.8% Zerk** | **1,280.1** / 54.9 / **65.4% Bat · 34.7% Zerk** | Pummel-camping Zerk locked out OP/Spear/Rend/SS + 18.87s frozen |
| **Mortal Strike** | 20 (4.8 CPM) — 50.6 DPS (707.8 avg) | 20 (8.4 CPM) — **151.5 DPS (1,355 avg)** | Same sword, half hit: 108 casts on Mave + 17 Sendariel into 95.7% Barkskin + 0% BSh/FW |
| **Sweeping / WW** | 1 SS (**2.1 DPS**) · 11 WW (75.8 DPS) | **5 SS (132.2 DPS) · 13 WW (191.7 DPS)** | -246.0 DPS by waiting 2m for SS & half WW CPM |
| **OP / Slam / Clv vs HS** | OP 18.3 · Slam 10.6 (56s!) · 9 Clv + **23 HS** | **OP 98.8 · Slam 73.0 · 9 Clv + 0 HS** | Dumped 23 ST HS on 4-boss cleave + 1/3rd Slam/OP CPM |
| **Sunder Armor** | **25 casts (6.0 CPM = 37.5s GCDs!)** | **2 casts (0.8 CPM)** | 5 pull, 5 (`02:39`), 6 (`03:04`), 8 during Execute (`03:40–04:00`) at 98.5% uptime |
| **Melee + WF + DW** | 85.2 + 75.1 + 19.2 = **179.5 DPS** | 162.2 + 184.3 + 47.9 = **394.4 DPS** | Barkskin DR + 0% BShout/Firewater/MRP + +8 vs. +2% Crit stone |

#### F1 Bandalar (857.4 vs. #1 Arms Ahl Aundoh 1,710.9, #1 Fury Imlomu 1,808.5) & F46 Wild King (767.3 vs. #1 Dax Xo 1,223.6)

- **F1 Bandalar (-853.5 DPS):** Gondor played pure ST (41.2 vs. 59.6 CPM) while Ahl farmed Treants—WW 25.2 vs. 152.5, Cleave 51.0 vs. 189.7, SS 0 vs. 59.7, unshared **Retaliation 0 vs. 123.0** (+30.9% Enrage), MS 152.5 vs. 220.4, Slam 41.0 vs. 79.0, Hamstring 2.6 vs. 5.6 CPM, Rend 60.8% vs. 86.9% up, Reck/Sapper/Chili 0 vs. 36.4+ crit amp, Melee/WF/DW 294.9 vs. 460.6 (Temerabor, 0% BShout).
- **F46 Wild King (-456.3 DPS):** Gondor matched #1 on Execute (**21 casts, 129.1 DPS** vs. 132.0), but trailed in CPM (35.4 vs. 47.8), MS (134.7 / 17.4% miss vs. 232.9 / 0% miss), Hamstring WF-fishing (1.9 vs. 7.3 CPM → 131.8 vs. 225.4 WF DPS), HS/Slam/OP (148.5 vs. 279.8), and lost Mongoose (59.8%) + Giants (61.4%) for the final 85s with 0 Firewater/MRP.

#### F20 Priestess Death Receipt (`01:13.67`, 29 Parse — 55 HP Overkill, 4 Unused Saves)

Sat healthy at 7,197/7,364 HP (`00:58.44`), Lunar Mark (`sp=1271351`, ~700/s) started `00:59.63`, and cast final Mortal Strike at **`01:02.43`** (5,075 HP)—**then froze 11.24s**. Healers topped him to 7,074/7,364 (`01:06.84`, Flash Heal + Regrowth), before 7 Lunar Mark ticks (4,843) + 2× Lunar Cascade (`sp=1294848`: `01:09.21` 1,415, `01:12.20` 1,504) killed him at `01:13.67` (**664 hit, 55 overkill**). Any ONE of 4 unused saves prevented it: (1) Healing Pot/Healthstone (pot CD unused), (2) Defensive Stance (-10% DR = ~780+ saved), (3) unshared Shield Wall (`sp=871`), or (4) Phalanx + Rumsey (+550 max HP).

</details>

<details>
<summary>Talent Tree Verification (32/18/1) & Long-Term Arms → DW Fury Roadmap</summary>

Your 32/18/1 tree (3/3 Imp HS, 3/3 Imp Rend, 3/3 Imp TM, 2/2 Imp OP, 1/1 AM, 3/3 DW, 2/2 Impale, 3/3 2H Spec, 1/1 Spearing Strike, 2/2 Bloodthrill, 2/2 Imp Slam, 1/1 SS, 5/5 Weaponmaster, 1/1 MS / 5/5 Cruelty, 5/5 Unbridled Wrath 60%, 2/2 Imp Exec, 5/5 Enrage, 1/1 Reckless Swings / 1/2 Imp Bloodrage) is **100% identical** to 78.1% of Hyjal Top-20 Arms and 21/22 Phase 1 #1 Arms parses—zero talent changes needed while swinging Destiny (2H Fury is 0.5% Top-20). Once two Phase 1 1H weapons drop (Deathbringer, Deepscar Knucklebreaker, Quel'Shalla, Yjn'raathma, or Persuader), **18/33/0 Dual-Wield Fury** is the #1 overall Hyjal DPS spec (1,230.0 Top-20 median, +99 DPS above Arms's 1,131.3).

</details>
