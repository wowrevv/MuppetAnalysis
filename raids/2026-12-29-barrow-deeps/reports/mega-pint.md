# Mega Pìnt — Subtlety Rogue Barrow Deeps Review

**Verdict:** Vindicated by the Classic+ Forever Wiki for 0 Slice and Dice on standard bosses (Use Slice and Dice = false), you still finished **#2 Raid Boss DPS (701.4 DPS, 955,686 dmg, #1 raid on Del'lynar [85], plus 85 Torment, 83 Tangleclaw, 80 Amethrax)** while missing Battle Shout on 3 bosses and Windfury on F4 Well. Turning 61 average into 95–99s on Barrow Deeps' #1 overall DPS spec comes down to four self-inflicted leaks: drifting Shank (3.74 CPM) and Death Mark (3.57 CPM), burning 5/5 Preparations with Vanish off CD and eating 63 front-arc parries/blocks, leaving Royal Seal in your bags while wearing a Hit Flask (0.00% yellow misses) + tank leg patch + bare boots, and losing 86.8s on Chillhowl.

## Priority Fixes

1. **Tighten Shank (3.74 → 5.8 CPM) and Death Mark (3.57 → 5.5 CPM) & cut mid-fight Eviscerates (+90–140 Boss DPS):** **Proof:** Both Shank (`sp=1329549`) and Death Mark (`sp=1325758`) have a 10.0s CD (6.0 CPM ceiling), yet you drifted to 3.74/3.57 CPM (3.24 DM on Tangleclaw, 3.39 on Del'lynar, 3.09 on Sonya) while dumping 5 mid-fight 794-avg Eviscerates (`sp=11300`) on Tangleclaw (vs 2,554-avg DM) and 10 Evis / 0 SnD on F4 Well—the ONE boss where Power Overwhelming energy surplus lets #1 Lenaq Xd weave 4 SnDs (59.7% up, 239 vs 155 melee swings). **Fix:** Keep 0 SnD on the other 7 bosses, press Shank on CD at ≤3 CP / ≤80 Energy, use Eviscerate strictly at ≤6.0s TTD, and spend 4 surplus finishers on Slice and Dice (`sp=6774`) on F4 Well only.
2. **Script the 2.0s Death Mark → 3.0s Shank → 5.0s Rupture opener & pool ≥90 Energy for Eureka! (+35–55 Boss DPS):** **Proof:** Late opener Death Marks (`00:05.58` Del'lynar, `~00:06.6` Tangleclaw) and 2.58–3.60s opener gaps (`00:11.61–00:24.05` Del'lynar; `00:30.22–00:36.23` Well) pushed DM #2 out to 17.7–18.5s (`00:24.28` / `00:24.05`), while `00:02.43` Eureka! on Chillhowl burned into WCL-excluded Seers. **Fix:** Open behind the boss `-2s Premed → 0.0s Garrote (20E w/ Poised sp=1328826) → 1.0s Hemo (5 CP, +40% bleed amp) → 2.0s 5-CP DM + Frenzy → 3.0s Shank → Hemo → 5.0s Rupture → 12.0s DM #2`, and pool to ≥90 Energy (105 Gnome cap) before pressing Eureka! (`sp=1259812`).
3. **Stop attacking from the front arc (63 parries/blocks & 3 parried Ruptures) (+15–25 Boss DPS):** **Proof:** Front-arc swings hit 14% Parry + 5% Block (triggering Parry Haste onto tanks), causing back-to-back 5-CP Rupture parries on F21 Tangleclaw (`00:09.60`, `00:10.60`, finally landing `00:11.60` after DM #1; plus `02:01.52–02:02.52`), a parried Rupture on F34 Del'lynar (`01:32.90`), a parried Ghostly Strike on F10 Khalith (no Garrote proc!), and 63 total parries/blocks (36 boss, 27 trash). **Fix:** Strafe strictly behind the rear hitbox seam before every Ghostly Strike, Rupture, or Death Mark—especially after tank repositions.
4. **Eliminate Rupture clipping, <6.0s unexploded Death Marks & early Ghostly Strikes (+35–55 Boss DPS):** **Proof:** You overwrote a 22.0s Rupture at `00:42.85` on F34 Del'lynar (10.36s after `00:32.49`, deleting 11.64s / ~1,350 dmg + 144% DM feed), burned 12 unexploded <6.0s Death Marks (F4 `02:01.93` missed by 0.19s, F37 `02:10.18` 3.67s pre-death, 10/75 on trash), and wasted `01:42.53` GS right before Sonya disengaged. **Fix:** Refresh Rupture (`sp=11275`) only after expiry, hold Hemo at Garrote <6s (<75 E) so Ghostly Strike (`sp=14278`) lands at Garrote ≤4s, and press Eviscerate instead of DM whenever ≤6.0s remain.
5. **Use Vanish offensively & hold Preparation for full Shank + Premed + GS + Vanish resets (+25–40 Boss DPS):** **Proof:** You cast Vanish (`sp=1857`) only 3 times in 80 minutes (F10 `01:28.10`, F20 `03:44.62`, F41 `01:14.35`; 0 on 6/8 bosses) and pressed Preparation (`sp=14185`) 5/5 times with Vanish still off CD (F4 `00:14.27`, F18 `00:29.84`, F21 `00:43.86`, F34 `01:27.01`, F37 `02:08.01`—5.84s before kill, locking Prep out for all of F41 Sonya!). **Fix:** Press Premed (`sp=14183`, no Stealth needed!) on CD, use offensive `Vanish → Garrote` when Garrote drops with GS on CD, and press Preparation (resets Shank EV-0269 + GS + Premed + Vanish) ONLY when all are on CD at ≤75 Energy with Rupture up—never in the final 15s.
6. **Swap off Hit Flask, run Dual Elemental Sharpening Stones & fix 4 missing/wrong enchants (+55–85 Boss DPS):** **Proof:** With 0.00% yellow misses across 355 boss Hemos (>8% hit from Precision + 2pc Grimstitch + gear), Flask of Natural Accuracy (`sp=1293740`) wasted your flask slot while Mask of the Unforgiven (Head) and Mongoose Boots (Feet) had `ench=NONE`, Devilsaur Leggings wore a tank +3 Sta/+24 Armor kit (`ench=8484`), Chest had +10 AP (`ench=8491`), and OH ran Dense +8 (`temp=1643`) with 0 Chili or Dynamite. **Fix:** Drink Flask of Natural Aggression (`sp=1293741`, +2% Crit—directly lifts DM's damage cap!) or Natural Precision (`sp=1293742`, +2% Exp); run Dual Elemental Sharpening Stone (`ench=2506`, +4% sheet crit via EV-0310, works on Maces); enchant Head/Legs +8 Agi (`ench=1508`), Boots Forever +8% Speed (`ench=8737`, never nerfed `ench=911`!), Chest +4 Stats (`ench=1891`); add Dragonbreath Chili (`sp=15851`) + Minor Force (`sp=1245249`) + Scorpok (`item=8412`) + Juju Power (`sp=16323`) / Juju Might (`sp=16329`) + SAF-T Clever Dynamite (`sp=1269282`, never stun bombs EV-0088) + `-1:45` 5m Beast/Demon Slaying pre-pots.
7. **Fix your trinket swaps & stagger shared Blackhand's Breadth (+25–50 Boss DPS):** **Proof:** You swapped to weak Ancient Power (`sp=1265634`: 8.0 DPS Khalith, 12.3 DPS Amethrax), left Blackhand's Breadth (`sp=1318944`) unpressed on F21/F26/F34 while Royal Seal of Eldre'Thalas (`item=18465`, 70–95% Top-20 on Humanoids) sat in your bags, and popped BHB at `00:04.70`/`00:03.98` risking shared-debuff overwrites. **Fix:** Lock Heart of Wyrmthalak (`item=22321`, 80.6% Top-20) in Slot 1, bank Ancient Power permanently, equip Royal Seal on ALL 3 Humanoids (Tangleclaw, Del'lynar, Sonya), chase Wild God's Favor (`item=278487`) / DMC: Maelstrom (`item=19289`), and stagger BHB `0:05 → 0:25 → 0:45 → 1:05`.
8. **Respec 4 dead talent points (Elusiveness 2/2, drop Imp Gouge 2/3) (+15–25 Boss DPS):** **Proof:** You spent 2 points in Improved Gouge 2/3 (0 casts all raid, 0/440 Top-20) and 2 in Heightened Senses 2/2 instead of Elusiveness 2/2 (`sp=13981`, 3.5m Vanish), while `13/7/31` (`2/2 Lethality` = +20% Hemo/GS crit dmg) wins 50.0% (11/22) of all Phase 1 #1 parses. **Fix:** Move Imp Gouge → `2/2 Imp Expose Armor` (`sp=14168`, or `2/3 Imp SnD` bridge), move Heightened Senses → `2/2 Elusiveness`, and test `13/7/31` (`2/3 Precision, 2/2 Lethality`) once ≥8% hit.
9. **Fix Chillhowl (40.5s Seer tunnel + 46.3s Blizzard walk), Khalith Gallows & Sonya uptime (+150–400 DPS on 3 bosses):** **Proof:** On F26 Chillhowl (9 parse), you spent `00:00.75–00:40.54` dumping 4 DMs, 12 Hemos, 3 Shanks, and `00:02.43` Eureka! into WCL-excluded Deepscar Seers plus 46.27s of cast-free gaps (`00:40.54–00:53.89`, `01:29.76–01:47.37`, `02:21.28–02:36.59`) with 0 Sprints and 0 Escape Artists (29.8s slowed, 7 Upheavals = 11,426 dmg); on F10 Khalith you froze 11.20s after 3 globals on Vro's cocoon (`02:29.39–02:31.74`, 1,772 dmg) before dying to Gallows at `02:53.97`; on F41 Sonya you lost 80.68s across 3 darkness walks (plus 3,342 friendly fire on F37 MC). **Fix:** Clear Seers before Chillhowl and pop Sprint + Escape Artist; burn teammate cocoons with Hemo + Evis and save Vanish for Fixate; pillar-tank Sonya 3 yd from an Effigy to stay active in Darkness.
10. **Claim Kick #2 / Cross (1/8 Kicks landed = 175 Energy burned) & fix raid-wide WF/BShout/Faerie Fire (+120–220 DPS w/ raid buffs):** **Proof:** 7 of 8 Kicks (`sp=1769`) whiffed 0.17–0.81s after Zhaadrom/Vro/Mass (75 Energy burned in 30s of Chillhowl alone; only F20 `03:52.30` Healing Ward landed), while 1 lonely WF hit on F4 Well (308 vs #1's 22,997), 0% Battle Shout on F18/F21/F37, and 0% Faerie Fire (`sp=9907`, does NOT stack w/ CoR via EV-0256) on F4/F37/F41 cost ~120–220 DPS. **Fix:** Claim Kick #2 using Forever's CP persistence (tab-Kick preserves primary CPs!), hug 30 yd of raid-wide Windfury Totem (`sp=10614`), call out Battle Shout (`sp=11551`) + 100% Faerie Fire, and keep Curse of the Elements (`sp=1311680`) boosting your 79.9k Poisons + Flame Lash + Chili + Sappers.

## What You Nailed

- **#2 Raid Boss DPS (701.4 DPS, 955,686 dmg) & 0-SnD Wiki Vindication:** Finished #1 raid on Del'lynar (718.4, 85 parse), 85 Torment, 83 Tangleclaw, and 80 Amethrax while correctly running 0 Slice and Dice on standard bosses despite missing Battle Shout (3 bosses) and Windfury (F4 Well).
- **Strong Core Bleed-Funnel Engine:** Maintained 88.0–98.7% personal Hemorrhage (`sp=16511`, +40% personal bleed amp) on live bosses and 95 total Garrotes (`sp=11290`, 95.1% Well, 84.6% Del'lynar, 82.1% Amethrax, 100,946 boss dmg) via Ghostly Strike (`sp=1329326`) feeding 144% Death Mark storage.
- **Disciplined Consumables & Dual Crusader:** 100% live-boss Mongoose (`sp=17538`), Firewater (`sp=17038`), exact meta +20 Agi Well Fed (`sp=1248420`), Dual Crusader (`ench=1900`), triple-stacked stones + Poisons + WF, 8/8 Thistle Tea (`sp=9512`), 7/8 Major Frenzy (`sp=1251940`, 2× on Sonya `00:02.85`/`03:42.19`), 7/8 Sappers (`sp=13241`, 10,466 boss / 17,365 trash), and 30 Eureka! casts.
- **Savvy Forever Boss Swaps:** Pre-popped 5m Potion of Beast Slaying (`sp=1252559`) on dual-Beast F10 Khalith and swapped to Royal Seal of Eldre'Thalas (`item=18465`, 95% Top-20) on F41 Sonya Darkhallow.

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | Well of Sorrow | 2:07.7 | **1,106.2** | 73 | 1,819.2 | 98.8% | 10 Evis / 0 SnD; 1 WF hit (308); 10th DM missed by 0.19s |
| **F10** | Khalith the Dreadspinner | 3:46.0 | **531.4** | 18 | 1,314.0 | 70.4% | 23.69s stop; Beast Slaying (0 Frenzy); Gallows 1-shot `02:53.97` |
| **F18** | Amethrax | 2:11.4 | **875.5** | 80 | 1,278.8 | 97.9% | 0% BShout; weak Ancient Power (12.3 DPS); 6 parries/blocks; 0 Vanish |
| **F21** | Elder Tangleclaw | 2:28.2 | **790.1** | 83 | 1,410.5 | 96.4% | 0% BShout; 2 parried opener Ruptures; 5 794-avg Evis; BHB unpressed |
| **F26** | Chillhowl | 2:43.6 | **519.4** | 9 | 1,402.2 | 75.2% | 40.54s on excluded Seers + 46.27s Blizzard walk; 0 Sprint/EA |
| **F34** | Del'lynar Songwood | 2:39.5 | **718.4** | 85 | 1,001.8 | 82.4% | #1 Raid DPS! Clipped Rupture `00:42.85`; 1 Parry; 3.39 Shank/DM |
| **F37** | Torment of the Sayaad | 2:13.9 | **709.9** | 85 | 1,306.1 | 89.3% | 0% BShout; 0 Sapper; 3,342 MC FF; `02:08.01` Prep wasted |
| **F41** | Sonya Darkhallow | 4:32.2 | **615.7** | 55 | 897.2 | 72.7% | Smart Royal Seal swap; 80.68s phase walk; Prep locked from F37 |
| **BOSS** | **All 8 Bosses** | **22:42** | **701.4** | **61** | — | **90.0%** | **#2 Boss DPS (955.7k, 15.8%), 3.74 Shank / 3.57 DM, 2 Vanish, 1 death** |
| **TRASH** | **All 34 Trash Pulls** | **29:12** | **530.5** | — | — | **83.1%** | **#5 Trash DPS (929.3k; 1.885M total); 10/75 dead DMs, 1 Sapper, 1/8 Kicks** |

## Opener & Prep Checklist

**Sim APL Stealth Opener (`default.apl.json`, Grade: C+):** `-1:45` 5m Beast/Demon Slaying pre-pot → `-2s` Stealth behind boss + Premed → `0.0s Garrote → 1.0s Hemo (5 CP, +40% bleed amp) → 2.0s 5-CP DM + Major Frenzy → 3.0s Shank → Hemo → 5.0s Rupture → 12.0s DM #2` (Garrote costs 20 E w/ Poised `sp=1328826`; Shank gives +2 CP, +20 net E, -10 finisher discount). Pool ≥90 Energy before Eureka! (`sp=1259812`).

| Opener Window | Textbook Forever APL | Your Execution | Status |
| :--- | :--- | :--- | :---: |
| **`-1:45` Pre-Pot** | 5m Beast (`sp=1252559`) or Demon (`sp=11406`) Slaying so Cat 4 resets by `00:15` | Beast Slaying on F10 (0 Frenzy); 0 Demon Slaying on F37 | **PARTIAL** |
| **`-3s → -1s` Position** | Stealth behind rear arc + `-2s` Premed (`sp=14183`); equip boss trinket | Front-arc F21 (2 Ruptures parried!); Seer opener F26; Royal Seal left in bags F21/F34 | **FAIL** |
| **`0.0s → 2.0s` DM #1** | `Garrote → Hemo (5 CP) → 2.0s DM #1 + Frenzy` | Late DM #1 (`00:05.58` F34, `~00:06.6` F21); `00:02.43` Eureka! on F26 Seers; crisp `00:02.85` Frenzy F41 | **MIXED** |
| **`3.0s → 5.0s` Rupture** | `Shank → Hemo → 5.0s Rupture` inside DM #1; stagger BHB 20s | F21 Ruptures parried `00:09.60`/`00:10.60` (missed DM #1); BHB unpressed F21/F26/F34 | **FAIL** |
| **`12s → 30s` DM #2 & Prep** | 12.0s DM #2; hold Prep until Shank+Premed+GS+Vanish are all on CD at ≤75 E | DM #2 drifted to `00:24.05` (F34) & `00:24.28` (F21); 5/5 Preps with Vanish unused (F4 `00:14.27`) | **FAIL** |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | Natural Accuracy (`sp=1293740`, 0.00% yellow misses!) | **Natural Aggression** (`sp=1293741`, +2% Crit → lifts DM cap!) or **Natural Precision** (`sp=1293742`, +2% Exp) |
| **Weapon Stones & Poisons** | Dense +8 OH (`temp=1643`) + Stones + IP VI / DP IV + Dual Crusader | **Dual Elemental Sharpening Stone** (`ench=2506`, +4% sheet crit via EV-0310, works on Maces); **DP IV slow MH + IP VI fast OH** |
| **Food & Elixirs** | 100% Mongoose, Firewater, +20 Agi Well Fed (`sp=1248420`) | Add **Dragonbreath Chili** (`item=12217`/`sp=15851`) + **Minor Force** (`sp=1245249`) + **Scorpok** (`item=8412`) + **Juju Power** (`sp=16323`) / **Juju Might** (`sp=16329`) |
| **Pots & Explosives** | 8/8 Tea, 7/8 Frenzy, 7/8 Sappers (0 F37, 1 trash); 0 Dynamite | Pre-pot 5m **Beast/Demon Slaying** at `-1:45`; weave **SAF-T Clever Dynamite** (`item=260814`/`sp=1269282`, 1m CD; never stun bombs EV-0088) + extra Sappers |
| **Swap Trinkets** | Wyrmthalak (`item=22321`) + BHB / Ancient Power / Royal Seal | Keep Wyrmthalak; bank Ancient Power; equip **Royal Seal** (`item=18465`, already owned!) on F21/F34/F41; farm **Wild God's Favor** (`item=278487`) & **DMC: Maelstrom** (`item=19289`) |
| **Enchants & Gear** | Head/Boots unenchanted, Legs tank kit (`ench=8484`), Chest +10 AP (`ench=8491`) | Head/Legs **+8 Agi** (`ench=1508`), Boots **+8% Speed** (`ench=8737`, never nerfed `ench=911`), Chest **+4 Stats** (`ench=1891`); verify Neck +5 (`ench=904`), Cloak +5 (`ench=7667`), Bracer +9 (`ench=7656`), Gloves +10 (`ench=8206`); chase **5pc Grimstitch** (`sp=1301708`), **Cutthroat's Signet** (`item=272408`), 1H Axes (Deathbringer `item=17068` / Deepscar Knucklebreaker `item=278555`) |
| **Talents** | 12/8/31 (Imp Gouge 2/3, Heightened Senses 2/2) | Drop Imp Gouge → **2/2 Imp EA** (`sp=14168`); drop Heightened Senses → **2/2 Elusiveness** (`sp=13981`); test **13/7/31** (`2/2 Lethality`) at ≥8% hit |

## Deep-Dive Forensic Receipts

<details>
<summary>Complete Boss & Trash Ability Breakdown vs. #1 Well (Lenaq Xd) & ST Benchmarks</summary>

| Fight | DM Cast/Tick (CPM) | Rupture (Up%) | Garrote (Up%) | Evis (Avg) | Hemo (Debuff%) | Shank (CPM) / GS | Melee (Hits) + WF / Pois / Proc / Engi |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4 Well** | 10/9 (4.70 · 27.0k) | 5 (13.3k / 81.4%) | 5 (11.2k / 95.1%) | **10** (12.6k / 1,256) | 64 (33.3k / 94.7%) | 9 (4.23) / 5 | 155/125 (26.4k) · 308 WF · 9.9k P · 3.3k Pr · 1.1k E |
| **F10 Khalith** | 10/10 (3.45† · 29.9k) | 5 (13.3k / 48.7%) | 5 (13.4k / 59.8%) | 1 (961) | 43 (20.8k / 68.1%) | 11 (3.79†) / 4 | 117/92 (19.0k) · 5.5k WF · 9.9k P · 4.0k Pr · 1.2k E |
| **F18 Amethrax** | 10/10 (4.57 · 29.8k) | 5 (12.2k / 84.8%) | 4 (11.5k / 82.1%) | 0 | 36 (16.6k / 98.7%) | 10 (4.57) / 4 | 121/97 (19.6k) · 7.3k WF · 11.5k P · 4.0k Pr · 739 E |
| **F21 Tangle** | **8/8 (3.24 · 20.4k)** | 8* (12.0k / 72.9%) | 4 (11.5k / 72.9%) | **5** (4.0k / **794**) | 40 (18.4k / 94.3%) | 10 (4.05) / 5 | 132/111 (23.5k) · 9.0k WF · 9.1k P · 1.4k Pr · 5.3k E |
| **F26 Chillhowl** | **11/7*** (4.03 · 17.5k) | 5* (11.3k / 53.8%) | 4 (10.7k / 60.5%) | 1 (1,107) | 40* (13.2k / 89.7%) | 11* (4.03) / 5 | 114/67* (13.4k) · 6.4k WF · 5.9k P · 1.8k Pr · 756 E |
| **F34 Del'lynar** | **9/9 (3.39 · 25.6k)** | 7* (14.5k / 71.1%) | 5 (13.2k / 84.6%) | 0 | 33 (18.9k / 88.0%) | **9 (3.39)** / 5 | 108/90 (19.8k) · 5.7k WF · 9.7k P · 3.1k Pr · 603 E |
| **F37 Torment** | 9/8 (4.03 · 23.5k) | 4 (7.2k / 52.3%) | 4 (10.6k / 71.7%) | 0 | 42* (17.4k / 88.1%) | 9 (4.03) / 4 | 102/89 (17.9k) · 4.9k WF · 8.7k P · 2.7k Pr · 0 E |
| **F41 Sonya** | **14/14 (3.09 · 35.8k)** | 9 (19.1k / 61.4%) | 8 (18.9k / 69.4%) | 0 | 57 (28.1k / 81.4%) | **16 (3.53)** / 9 | 174/146 (33.5k) · 9.7k WF · 15.2k P · 2.3k Pr · 754 E |
| **8 Bosses Sum** | **81/75 (3.57 · 209.6k)** | **48 (103.0k)** | **39 (100.9k)** | **17 (18.6k)** | **355 (166.6k)** | **85 (3.74) / 41** | 1,023/817 (173.0k) · 48.8k WF · 79.9k P · 22.5k Pr · 10.5k E |
| **34 Trash Sum** | **75/65 (141.0k)** | **48 (52.2k)** | **56 (81.6k)** | **70 (56.5k / 807)** | **470 (195.9k)** | **125 / 35** | 1,299/1,093 (215.8k) · 57.8k WF · 53.2k P · 38.3k Pr · 17.4k E |
| **#1 Well (Lenaq)** | 12/12 (5.51 · 40.5k) | 6 (15.7k / 88.5%) | 6 (13.9k / 96.9%) | 10 (12.0k) + **4 SnD** | 71 (47.8k / 98.1%) | 11 (5.05) / 5 | **239/212 (60.4k)** · **23.0k WF** · 12.6k P · 5.4k Pr · 2.5k E |
| **#1 ST Bench** | **5.1–5.9 CPM (25–27%)** | **83–93% up** | **87–97% up** | **0–2 (≤6s only)** | **96–98% up** | **5.8–6.0 CPM** | 0 SnD · Dual Crusader + Dual ESS · Wyrmthalak + Swap |

*†F10 Khalith CPM over 173.97s alive (2.90m). \*F21 8 Ruptures include 2 Parries + 1 reset (5 landed); F26 counts include 4 DMs, 1 Rupture, 12 Hemos, 3 Shanks, 28 swings on WCL-excluded Seers; F34 7 Ruptures include 1 Parry + `00:42.85` clip; F37 42 Hemos include 7 MC friendly-fire casts. Bosses = 21.84m alive / 22.71m total (3.89 alive Shank CPM, 3.30 effective DM CPM, 21.9% DM share); total raid = 1,648 casts.*

</details>

<details>
<summary>Encounter Autopsies: Chillhowl Parse 9, Khalith Death, Sonya Darkness, Front-Arc Parries & Cast Gaps</summary>

- **F26 Chillhowl (9 Parse, 519.4 DPS, 75.20% Active — 86.81s = 53.1% zero Chillhowl casts):** Spent `00:00.75–00:40.54` (40.54s) tunneling WCL-excluded Deepscar Seers (149,293 raid dmg → 0 credit): 4 of 11 Death Marks (`00:02.75`, `00:16.78`, `00:27.94`, `00:39.55` ≈ 10k deleted dmg), 1 Rupture (`00:08.35`), 12 of 40 Hemos, 3 Shanks, 1 GS, 3 missed Kicks, 28 melee swings (114 total vs 86 boss), and `00:02.43` Eureka! while Chillhowl sat at 0% Hemo until `00:55`. Then logged 3 zero-cast gaps totaling 46.27s (`00:40.54–00:53.89` [13.35s walk], `01:29.76–01:47.37` [17.61s Blizzard], `02:21.28–02:36.59` [15.31s Blizzard]), eating 29.8s (18.23%) Blizzard slow and 7 Stalagmite Upheavals (11,426 dmg) with 0 Sprint, 0 Escape Artist, 0 Vanish, unenchanted boots, and unpressed BHB.
- **F10 Khalith (18 Parse, 531.4 DPS, Death @ `02:53.97`):** Pre-death gaps `01:08.71–01:18.50` (9.79s) and `01:37.50–02:01.19` (23.69s after `01:38.52` Fixate). On Vro's Coiled Gallows, swapped for only 2.35s (`02:29.39` Shank 63 crit → `02:30.38` & `02:31.74` Hemos 912 + 1 Melee 206 + Ancient Power 189 + DP IV 402 = 1,772 total = 1.48% fight / 4.71% of raid's 37,641 Gallows dmg vs Dis 13,145 & Syntak 10,264), then froze 11.20s (`02:31.74–02:42.94`, 7.0s idle before targeted). At `02:38.72` Khalith Fixated Mega (`02:38.94–02:42.94` cast; Vanish spent `01:28.10`, Prep locked from F4 `00:14.27` until `03:21.4`), wrapped Mega at 89.5% HP (5,743/6,418), and executed via Environment (`sp=0`) 11.03s later at `02:53.97` (`ts=1028657`), erasing the last 52.03s.
- **F41 Sonya (55 Parse, 615.7 DPS, 72.7% Active) & F37 Torment MC:** Lost 80.68s across three intermissions (`00:48.06–01:09.83` [21.77s], `01:42.53–02:09.97` [27.44s], `02:47.84–03:19.31` [31.47s]; #1 Progress melee stayed 97.8–99.2% active via Effigy pillar-tanking); wasted `01:42.53` GS proc right before disengage (recast `02:09.97`). On F37 MC (`00:31–00:35`, `01:14–01:16`, `01:48–01:52`), dealt 3,342 friendly fire (Dis 1,421 Hemo + 841 Melee; Jet 781 Hemo + 86 Melee; Mass 1 Shank + 3 Hemo; 213 Flame Lash).
- **Front-Arc Parries/Blocks (63 Total) & Melee Cast Gaps:** Bosses: F21 (2 Rupture parries `00:09.60`/`00:10.60`, 4 Melee P, 2 Melee B, 1 Hemo P), F34 (1 Rupture P `01:32.90`→`01:33.89`, 2 Melee P, 1 Melee B), F10 (2 Hemo P, 1 Hemo B, 1 GS P, 2 Melee B), F18 (3 Melee P, 1 Melee B, 1 Hemo P, 1 Hemo B), F26 (4 Melee P), F37 (1 Hemo P, 1 GS B), F41 (1 Melee P, 1 Melee B, 1 Hemo P, 1 WF P), F4 (1 Melee P); Trash: 17 Melee P, 6 Hemo P, 1 WF P, 3 Blocks. Notable gaps: F4 `00:30.22 GS → 00:33.26 Gar → 00:36.23 Hemo` (DM #3→#4 15.16s, #6→#7 17.52s; `02:00.93 Hemo → 02:01.93 DM → 02:06.92 Evis`, died `02:07.74` = 5.81s, missed ~3,004 pop by 0.19s); F18 eleven 2.7–3.9s gaps (`00:21.83–00:28.83`, `01:14.05–01:20.23`, `01:59.17–02:08.03`) + 6.29s disengage (`00:31.86–00:38.15`); F34 `00:11.61→00:14.19→00:17.25→00:20.45→00:24.05` (18.47s DM #2).

</details>

<details>
<summary>Full Kick Interrupt Audit (1/8 Landed) & Four-Act Barrow Trinket Swap Matrix (n = 180)</summary>

| Fight & Time | Target | Interrupt Log Reality | Result |
| :--- | :--- | :--- | :--- |
| **F20** `01:49.23` | Blackmaw Shaman | Mass Totems (Earth Shock) kicked Healing Wave 0.29s earlier (`01:48.94`) | Whiff (-25 E) |
| **F20** `03:52.30` | Blackmaw Totemic | Interrupted Healing Ward (`sp=1299898`) | **1/8 LANDED** |
| **F26** `00:05.74` | Deepscar Seer | Zhaadrom (Spell Lock) kicked Regrowth 0.81s earlier (`00:04.93`) | Whiff (-25 E) |
| **F26** `00:15.74` | Deepscar Seer | Regrowth finished 0.36s earlier (`00:15.38`) | Late (-25 E) |
| **F26** `00:29.55` | Deepscar Seer | Vro Vro (Pummel) kicked Regrowth 0.25s earlier (`00:29.30`) | Whiff (-25 E) |
| **F30** `00:34.13` | Vor'danaar Priestess | Zhaadrom (Spell Lock) kicked Prayer of Healing 0.17s earlier (`00:33.96`) | Whiff (-25 E) |
| **F33** `00:16.54` | Hungering Felhound | Mass kicked `00:13.45`, Dingyy `00:23.18` (no active cast) | Whiff (-25 E) |
| **F35** `00:31.74` | Oghma | Vro Vro kicked Tranquility at `00:25.08` & `00:41.37` | Whiff (-25 E) |

**Four-Act Mid-Raid Trinket Log:** Act I (F4–F6): BHB + Wyrmthalak (F4 `00:04.70` 15.66%, F6 `00:04.05`). Act II (F10–F19 & F33): Ancient Power (`sp=1265634`, ilvl 62→61, 1,804 dmg / 8.0 DPS F10; 1,615 / 12.3 DPS F18). Act III (F20–F37): Re-equipped BHB, pressed only F27 `00:10.30` & F37 `00:03.98` (0 presses on F21/F26/F34 while Royal Seal sat in bags). Act IV (F41): Swapped to Royal Seal (`item=18465`, 95% Top-20).

| Barrow Bosses | Type | Slot 1 (Baseline) | Optimal Slot 2 Swap (2026-12-30 Top-20 Sub, n = 180) |
| :--- | :---: | :--- | :--- |
| **Well (3483), Amethrax (3484)** | Elemental | Wyrmthalak (85–90%) | **DMC: Maelstrom** (`item=19289`, 70% Well / 75% Amethrax) or **HoJ** (`item=11815`, #1 Well) |
| **Tangle (3486), Del'lynar (3487), Sonya (3490)** | Humanoid | Wyrmthalak (55–95%) | **Royal Seal** (`item=18465`, **owned!** 70% Tangle, 95% Del'lynar, 95% Sonya) or BHB (<1:45 Tangle) |
| **Khalith (3489), Chillhowl (3491)** | Beast | Wyrmthalak (75–80%) | **Wild God's Favor** (`item=278487`, +90 AP: 40% Khalith #1 / 30% Chill) or BHB (<1:25 Chill #1) / DMC (35–50%) |
| **Torment (3485), Umbrinoth (3488)** | Demon | Wyrmthalak (85–95%) | **BHB** (#1 1:36 Torment) / **DMC: Maelstrom** (35% Torm / 55% Umbrinoth #1) / **Chained Essence** (`item=10455`, 15% Umb) |

</details>

<details>
<summary>Barrow Deeps Cross-Spec Rogue Meta (Subtlety = #1 Overall DPS) & Phase 1 Gear Roadmap</summary>

| Barrow Boss (ID) | Subtlety Med (#1) | Assassination Med (#1) | Combat Med (#1) | Spec Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Well of Sorrow** (3483) | 1,713.9 (1,819.2) | **1,926.4 (2,142.9)** | 1,688.9 (1,799.8) | Only boss where Assa wins (+212.5 Med); Sub beats Combat |
| **Khalith** (3489) | **1,180.5 (1,314.0)** | 1,060.6 (1,129.8) | 980.0 (1,138.0) | Subtlety #2 overall (+120 Assa, +201 Combat) |
| **Amethrax** (3484) | **1,166.0 (1,278.8)** | 1,043.6 (1,121.2) | 945.0 (1,050.0) | Subtlety #1 overall (+110 over Fury) |
| **Elder Tangleclaw** (3486) | **1,213.2 (1,410.5)** | 1,013.6 (1,240.9) | 1,020.0 (1,274.5) | Subtlety #3 overall (+193–200 over Assa/Combat) |
| **Chillhowl** (3491) | **1,280.1 (1,402.2)** | 1,089.8 (1,162.8) | 1,050.0 (1,145.4) | Subtlety #1 overall (+190 Assa, +230 Combat) |
| **Torment** (3485) | **1,193.8 (1,306.1)** | 950.0 (1,100.0) | 972.0 (1,110.0) | Subtlety #2 overall (+222 Combat) |
| **Del'lynar** (3487) | **959.3 (1,001.8)** | 834.8 (863.9) | 790.0 (850.0) | Subtlety #1 overall (+125 Assa) |
| **Sonya** (3490) | **858.1 (897.2)** | 797.5 (861.1) | 754.0 (850.2) | Subtlety #1 overall (+61 Assa, +104 Combat) |
| **Umbrinoth** (3488) | **1,171.1 (1,275.7)** | 950.0 (1,060.0) | 843.6 (1,138.6, n=8) | Subtlety #2 overall (+328 Combat) |
| **Zone 3003 Avg (9/9)** | **1,192.9 (1,300.6)** | 1,074.5 (1,191.8) | 1,002.3 (1,155.1) | **Subtlety is #1 of all 23 DPS specs (+51.8 over #2 Fury!)** |

**DM Cap Formula & Gear Roadmap:** Sheet Melee Crit directly lifts Death Mark's damage cap (`((156 + 245×CP + 0.04×CP×AP) × (1 + SheetCrit/100)) × 1.20 × 1.5`), while Blood Splatter (`sp=1329256`) extends Garrote to 27s (9 critting ticks, 13.3–32.4% crit, 502–537 crits) and Rupture to 22s. P1 Raid BiS = **5pc Grimstitch** (`sp=1301708`: 2pc +1% Hit, 4pc +24/+60 Humanoid AP, 5pc -5 E on DM & Evis → 10 E DM w/ Boot Knife) + Thaloruun (`item=278488`) + **3pc Eskhandar** (+2% night crit) > **4pc Darkmantle** (`sp=27788`, 0.8 PPM +20 E bridge); replace Magma Forged Band (ilvl 57) w/ **Cutthroat's Signet** (`item=272408`) or **The Uncertain Circle** (`item=278945`); upgrade Stormstrike Hammer (65) + Tooth of the Matriarch (63) toward 1H Axes (Rogues wield Axes in Forever!) **Deathbringer** (`item=17068`, 2.9s #1 MH), **Deepscar Knucklebreaker** (`item=278555`, Humanoids), **Rumination** (`item=278218`), **Dreadmire Hatchet** (`item=278227`, Elementals) + fast OH **Eskhandar's Left Claw** (`item=18202`) / **Flurry Axe** (`item=871`).

</details>
