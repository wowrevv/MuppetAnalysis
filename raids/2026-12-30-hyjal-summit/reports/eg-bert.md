# Eg Bert — Protection Paladin Hyjal Summit Review

**Verdict:** You delivered **0 deaths across all 38 fights**, ripped a **95 parse on Ancient of Decay** (93.6% Iron Creed, 4.4s idle), held Council of Thorns together at **575.2 DTPS** after the main tank fell, and finished **#3 in raid dispels** (15 Cleanses, 9 Malignancies on Wild King). Four fixable leaks held you to **343.8 Boss DPS (76.9 avg parse)**: 8m 12s (491.9s) of pure CD-ready boss idle (including an 8.16s nap straight after a `00:00.14` Wild King launch), skipping 115 Consecrations and 74 Holy Shields, swinging a slow 2.20 green sword with 4 bare slots and un-oiled Bandalar, recasting active Seals 21 times, and leaving 7/13 bosses unpotted (while drinking lower-tier Superior pots on 4).

## Priority Fixes

1. **Lock `-1.5s Seal → -1.0s Holy Shield` pre-pull & kill opener naps (+40–70 Boss DPS):** **Proof:** You skipped pre-pull Holy Shield (`sp=1239570`) on 10/13 bosses, pulled 3 completely Seal-less (F24, F30, F44), followed a `00:00.14` Wild King launch with an 8.16s nap (`00:01.28→00:09.44`), stalled 7.94s on F24 (`00:00.70→00:08.64`), pulled F30 2.88s late + 5.24s Seal-less (`00:08.12`), froze 6.00s on F41 (`00:01.99→00:07.99`), and dropped 0 Consecrations in `00:00–00:25` on F9 (loose adds killed Orianna Heals at `00:27.94`). **Fix:** Pre-cast `-1.5s Seal → -1.0s Holy Shield` on every pull timer and execute `0.0s Jdg (off-GCD) → (Swap Seal) → SJ (off-GCD) → HS → Cons` (`default.apl.siml`).
2. **Eliminate 491.9s boss / 345.6s trash CD-ready idle & push Consecration (80%+) and Holy Shield (85%+) (+70–120 Boss DPS + EHP):** **Proof:** Even subtracting 456.1s of structural kit lock, 491.9s of boss combat sat with core buttons ready—skipping 115 Consecrations (`sp=20924`, 54.7% avg: 35.7% F24, 50.0% F46, 76.3% vs. #1's 89.2% F43) and 74 Holy Shields (63.9% avg: 21.4% / 43.4s avg gap F24, 52.8% F46, 55.1% at 575.2 DTPS F43), plus 12.95s dry on F46 (`02:48.42→03:01.38`), 6.04s dry inside F44 Dreamless Waking (`01:25.61→01:31.65`), 79.3s idle on F22 trash, and 0-cast pulls F10/F15/F35. **Fix:** Roll Holy Strike (6s, keeping Iron Creed `sp=1311033` + Shieldsworn `sp=1328551` at 85–92%+), off-GCD Judgement (8s), Consecration (8s), and Holy Shield (10s) on cooldown—even while kiting Fixate.
3. **Replace the slow 2.20-speed green Battlefell Sabre with a fast 1.60–1.80 SP weapon (+60–100 ST DPS):** **Proof:** On F46 Wild King, Battlefell Sabre (`item=15220`, 2.20 speed) logged only 90 swings (54 SoR, 15 WF = 111.6 DPS) vs. #1 Sir Yuh's 1.60-speed Hand of Edward the Odd (`item=2243`, 148 swings, 130 SoR, 24 WF = 216.3 DPS, +104.7 DPS!). **Fix:** Prioritize Hand of Edward the Odd, Sageblade (`item=22383`, 1.80), or a fast Hyjal SP 1H as your #1 gear upgrade.
4. **Stop recasting active Seals (21 wasted GCDs) & camp Seal of Righteousness when safe (+25–45 Boss DPS):** **Proof:** Judgement (`sp=20271`) does NOT consume Seals in Forever, yet you overwrote active Seals <22s 21 times—including 4× Seal of Fury (`sp=20423`) in 35s on F24 (`02:21.82→02:31.74→02:39.60→02:48.10→02:57.31`), 2.24s SoR dup on F1 (`00:52.19→00:54.43`), 5.11s SoF dup on F27, and 9.48s SoR dup on F44 inside Dreamless Waking—while leaving 24.1% (F30), 16.0% (F36), and 10.9% (F46) completely Seal-less! **Fix:** Refresh Seals only near 30s expiry and default to Seal of Righteousness (`sp=20293`) outside taunt/absorb windows—especially on Undead/Beasts because Seal of Fury receives 0% creature-type bonus SP!
5. **Press off-GCD Swift Judgement every 60s & fix your Undead kit on F41/F36 (+45–60 Undead DPS):** **Proof:** You missed 12/40 boss Swift Judgements (`sp=1310994`, 0 mana, off-GCD: 0/3 F27, 1/3 F30, 2/4 F46, 73.1s avg); on Undead F41 Kathris you pressed only 3/9 Exorcisms (`sp=10314`, `00:00.50`, `00:41.77`, `01:32.26` = 41s/50s gaps!) and 1/2 Holy Wraths (`sp=10318`, missed 2nd Soul wave `02:01.02`!), and on F36 Gharalis you stopped casting for the final 10.94s (`01:18.77→01:29.71`). **Fix:** Fire Swift Judgement at `00:01` and every 60s, press Exorcism on its 15s CD on Undead, Holy Wrath every Soul wave, and finish F36 cleanly after Piercing Wail (`sp=1287735`).
6. **Enchant all 4 empty slots & never pull F1 without Wizard Oil (+20–30 Boss DPS + EHP):** **Proof:** Head (Foreman's Head Protector `item=22223`), Neck (Horn of Ve'han `item=275736`), Back (Arcanoweave Cloak `item=272411`), and Shoulders (Stockade Pauldrons `item=14552`) were bare on all 13 bosses, and MH ran Crusader (`ench=1900`) without Wizard Oil (`item=20750`, `ench=2627`, +24 SP) on F1 Bandalar. **Fix:** Enchant Head (`ench=1503` +100/150 HP or `ench=2544` +8 SP), Neck (`ench=8218` +6 SP or `ench=925` +5 Def—Forever necks are enchantable!), Back (`ench=1889` +70 Armor or `ench=7667` +5 Agi), and Shoulders (`ench=2486` +5 NR), apply Wizard Oil before F1 (stacks w/ Windfury & beats post-nerf Shadow Oil `sp=350026`), and flex Wrists +16 SP (`ench=7665`) / Hands +20 Holy SP (`ench=7646`) on farm bosses once at 440 Def.
7. **Upgrade Superior → Major Spellblasting pots, pre-pot 5m Slaying/Purging, weave Oil of Immolation & flex Supreme Power (+45–70 Boss DPS):** **Proof:** 7/13 bosses went completely unpotted (F1, F7, F9, F24, F27, F41, F46), all 4 Spellblasting pots (F14 `00:24.52`, F20 `00:47.47`, F30 `01:47.92` clipped, F36 `00:10.05`) were lower-tier Superior (`item=250936`, `sp=1251931`) instead of Major (`item=250937`, `sp=1251932`, +47 SP), and you had 0 Juju Power (`sp=16323`), 0 Juju Might/Firewater (`sp=16329`/`sp=17038`), 0 Elixir of Fire Power (`sp=7844`), 0 Zanza, 0 Oil of Immolation (`sp=11350`), 0% Rumsey on F24 (44.9% F9), and refreshed Elixir of Holy Power (`sp=1310077`) / Minor Force (`sp=1245249`) mid-pull on F33 while Jet Lagg died! **Fix:** Pre-pot 5m Elemental Purging (`sp=1252558`, F7/F30) and Beast Slaying (`sp=1252559`, F14/F27/F30/F46), sync Major Spellblasting on pull/Dreamless Waking, weave post-swing Cat 79 Oil of Immolation (independent of Pot CD!), stack Jujus/Fire Power/Zanza/Chili (`sp=15851`) out of combat, and swap to Supreme Power (`sp=17628`) on sub-350 DTPS farm bosses (never stack Grizzly `sp=1250986` w/ Mongoose).
8. **Upgrade Engineering to Dense Dynamite / Holy Hand Grenade + off-GCD Sappers (+15–30 Boss DPS):** **Proof:** All 39 dynamites were Solid Dynamite (`sp=12419`, 283.9 avg vs. Dense Dynamite `item=18641`, `sp=23063` 447.3 avg = +58%!), and you popped only 3 Goblin Sapper Charges (`sp=13241`) all night (0 on F9, F24, F46, or any of 25 trash pulls!). **Fix:** Carry Dense Dynamite or Holy Hand Grenade of Alterac (`item=284868`, `sp=1317268`, scales w/ Holy!) timed right after MH swings, pop off-GCD Sappers before Dynamite on cleave pulls, and never throw stun bombs on bosses (`EV-0088`).
9. **Stop hard-casting Holy Light & re-buffing Kings mid-tank on F24 Ala'ro (32 parse) + cut 7 cancelled casts:** **Proof:** On F24 you paused 7.74s twice (`01:47.49`, `02:09.24`) to hardcast 3× Holy Light (`sp=10329`, `01:55.23`, `01:57.73`, `02:16.97`—dropping avoidance/block to 0%!) plus GBoK/BoK (`02:00.91`/`02:02.40`; also GBoK at F44 `02:48.32`), and cancelled 7 casts (5× HoW: F1 `01:53.23`, F9 `01:58.17`, F14 `02:28.17`, F41 `02:13.66`, F12 `00:18.99`; FoL F7 `00:43.47`; HL F23 `00:32.95`). **Fix:** Let your 4 healers heal Ala'ro while you keep Holy Shield/Consecration rolling, and cast 1.0s Hammer of Wrath right after a white MH swing.
10. **Upgrade your Hyjal trinket swaps (use Smokey's Lighter on Plants!) & fix raid-wide buff gaps (+25–45 Boss DPS):** **Proof:** Sanctified Orb (`item=20512`) stayed glued to Slot 2 with 0 on-use activations; you popped Smokey's Lighter (`item=13171`) on F7/F27/trash yet cast 0 on Plant-Treant bosses F1 Bandalar & F43 Council (2× Fire cone, 25% Top-20!); and raid buffs missed Battle Shout (`sp=11551`, 0% on 9/13 bosses) + Thorns (`sp=9910`, 3.7% F20, 40.2% F27) while Rets camped dead Fire Res Aura (`sp=19900`). **Fix:** Farm Adaptive Combat Assistant (`item=272437`, 52.3% Hyjal BiS) + Forest Jewel of the Guard Captain (`item=270225`) / Cleansed Vilebranch Icon (`item=270276`), swap Rune of the Dawn (`item=19812`, 70%/90% Top-20!) on F36/F41, Draconic Infused Emblem (`item=22268`, 35%) on F44, fire Smokey's Lighter on F1/F43, demand Battle Shout/Thorns, and move Rets to raid-wide Shadow Res Aura (`sp=19896`, F30/F36/F41) + party Sanctity Aura (`sp=20218`, +10% Holy!). *(Note: LotP+Moonkin summed to 100% RaidCrit—zero crit lost there!)*

## What You Nailed

- **0 Deaths Across 38 Fights & Clutch Council Anchor:** Survived 52:32 of combat unscathed, absorbing **575.2 DTPS** (144.9k dmg taken, 70.6% Redoubt) to save Council of Thorns after MT Dingyy Il died at `03:26.87`.
- **Elite Boss Peaks When Locked In:** Ripped a **95 on Ancient of Decay** (388.5 DPS, 93.6% Iron Creed/Shieldsworn, 12/13 HS, 4.4s idle), a **91 on Priestess** (83.3% HSh), and A- openers on F36 (14 casts/20s) and F43.
- **#3 Overall Raid Dispeller & Proactive Utility:** Landed 15 Cleanses (9 Malignancies `sp=1269624` on F46 with 1.50s chains `00:37.87→00:42.38` & `03:04.15→03:07.38`, 2 MT Cleanses on F20 `00:15.43`/`00:40.20`), saved Dingyy Il with BoP (`sp=10278`) + instant re-Kings on F28 (`00:54.26→00:59.66`), plus 15 HoJ (`sp=10308`) and 9 Templar's Bulwarks (`sp=1311015`).
- **Exact Sim BiS 0/35/16 Tree, Shield Spike & Core Prep:** 100% Retribution Aura (`sp=10301`, 36,125 dmg), Thorium Shield Spike (`ench=1704`, 12,656 dmg / 533 blocks), Wild Leather Armor Kits (`ench=8719`), 100% Flask/SP-Food/GAE/Mongoose/Phalanx/Arthas + Elixir of Holy Power/Minor Force, 0 mana pots needed (95.3–99.8% JoW), and active 39-Dynamite / 3-Sapper / 5-Lighter habit (45.5k dmg).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **470.3** | 80 | 1,095.5 | 98.3% | Out-CPM'd #1; pulled un-oiled, 0 pots, 55.0% Cons (8/15), 2.24s dup SoR |
| **F7** | Ancient of Decay | 1:13.7 | **388.5** | 95 | 673.6 | 96.8% | Best fight: 93.6% Iron Creed, 12/13 HS, 4.4s idle; 0 Elem Purging |
| **F9** | Time-Lost Battalion | 2:29.3 | **297.3** | 86 | 641.1 | 97.0% | 0 Cons in first 25s (8/19); HoW cancel (`01:58.17`); 0 pots; 39.9s idle |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **360.3** | 84 | 694.9 | 97.2% | 81.0% HSh + Superior pot (`00:24.52`); `01:20.35` 9.42s gap; 55.3% SoF |
| **F20** | Priestess of the Eclipse | 1:35.7 | **310.7** | 91 | 776.6 | 96.8% | Peak 83.3% HSh + 2 MT Cleanses; 0 Cons until `00:21.59`; 3.7% Thorns |
| **F24** | Restoration of Ala'ro | 3:44.1 | **220.2** | 32 | 619.3 | 77.5% | 90.5s idle, 21.4% HSh (5/23), 35.7% Cons, 5 dup SoFs, 3× Holy Light |
| **F27** | Tracker Stillwind | 2:10.9 | **308.8** | 78 | 759.1 | 96.9% | 0/3 Swift Jdg; 40.2% Thorns; 0 pots; 5.11s dup SoF (`01:01.35→01:06.46`) |
| **F30** | Old Gloomlurker | 2:03.2 | **374.4** | 85 | 895.0 | 96.4% | 24.1% Seal-less (29.7s!); `00:02.88` late pull; 1/3 SJ; clipped pot `01:47.92` |
| **F36** | Gharalis the Abyssal | 1:29.7 | **332.2** | 86 | 717.2 | 88.5% | Best opener (14 casts) + 5 Exo; 10.94s tail AFK; 16% Seal-less; no Dawn |
| **F41** | Kathris the Haunted | 2:13.8 | **285.9** | 83 | 714.0 | 90.5% | Undead: only 3/9 Exo (41s/50s gaps) & 1/2 Holy Wrath; 40.3% Cons; no Dawn |
| **F43** | Council of Thorns | 4:11.9 | **503.7** | 57 | 1,683.0 | 99.1% | Clutch 575.2 DTPS & A- opener; missed 8 Cons & 6 HSh; 0 Lighter |
| **F44** | Nythus the Dreambound | 3:42.2 | **332.8** | 77 | 656.0 | 99.5% | 4/4 SJ & 74.7% HSh; forgot pre-SoL/HSh; 57.3% Cons; 0 pot for Dreamless |
| **F46** | The Wild King | 3:40.1 | **293.9** | 66 | 666.2 | 99.4% | 9 Malignancy Cleanses; 8.16s opener nap; 12.95s gap; 52.8% HSh; 50.0% Cons |
| **BOSS** | **All 13 Bosses** | **33:00** | **343.8** | **77** | — | **94.8%** | **0 deaths, 332.6 DTPS, 491.9s pure CD-ready idle, 21 dup Seals, 7 unpotted** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **383.7** | — | — | **87.2%** | **345.6s CD idle, 3 zero-cast (F10/15/35), F33 mid-fish elixirs, F22 79.3s idle** |

## Opener & Prep Checklist

**Sim APL Opener (`default.apl.siml`):** -20s RF / Ret Aura / Wizard Oil → -115s 5m Elem Purging / Beast Slaying (or -3s Stoneshield F43) → `-1.5s Seal → -1.0s Holy Shield → 0.0s Jdg (off-GCD) + Swap Seal + MSP → 0.3s SJ (off-GCD) → 1.5s HS → 3.0s Cons/Exo` → roll 6s HS / 8s Jdg / 8s Cons / 10s HSh + weave Sapper / post-swing Oil of Immolation / Dense Dynamite (12–15 casts in 20s).

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:01.08` Jdg (JoL) | 0 Pot · SJ `00:37.31` · No Oil | C+ | Un-oiled; no pre-HSh delayed HS (`00:04.81`) & Cons (`00:06.86`); skipped 2nd Cons |
| **F7** Decay | `00:01.24` Jdg (JoL) | 0 Pot (0 Elem!) · SJ `00:10.89` | B+ | Crisp 12 casts; no pre-HSh + Solid Dyn pushed HSh to `00:07.98`; skipped pots |
| **F9** Battalion | `00:01.30` HSh | 0 Pot · SJ `00:23.80` (2/3) | D | **0 Cons in `00:00–00:25`**; two 5s stalls (`00:02.80`, `00:10.60`); dup SoR `00:08.17` |
| **F14** Sylvestris | `00:00.47` HSh | SJ `00:18.76` (2/3) · Sup Pot `00:24.52` | B- | Sharp launch, then 6.31s stall (`00:04.38→00:10.69`); late SJ/Pot lost extra uses |
| **F20** Priestess | `00:01.66` Jdg (JoL) | SJ `00:13.28` · Sup Pot `00:47.47` | C | Late pull; **0 Cons until `00:21.59`**; HS#2 drifted +5.6s (clutch MT Cleanse `00:15.43`) |
| **F24** Ala'ro | `00:00.70` SoR | 0 Pot · SJ `00:26.10` · Eranikus `02:35` | F | Pulled Seal-less/no HSh; **7.94s opener stall** (`00:00.70→00:08.64`); HS `00:12.28`, Cons `00:14.37` |
| **F27** Stillwind | `00:01.26` Jdg (JoL) | **0/3 SJ ALL FIGHT!** · 0 Pot | B- | Clean 11-cast GCD loop; no pre-HSh, never pressed SJ, 0 Beast/Spell pot |
| **F30** Gloomlurker | `00:02.88` HS | SJ `00:53.11` (1/3) · Sup Pot `01:47.92` | F | **2.88s late + 5.24s stall = 8.12s Seal-less**; Jdg `00:09.52`, HSh `00:11.54`, Cons `00:13.54` |
| **F36** Gharalis | `00:00.27` Cons | SJ `00:05.12` · Sup Pot `00:10.05` | A- | **Best opener (14 casts, 2× Exo!)**; no pre-HSh (`00:04.77`), late Sup Pot, no Dawn |
| **F41** Kathris | `00:00.50` Exo | Pre-SoR/HSh · SJ `00:01.37` · 0 Pot | C- | Flawless `00:00.50→00:01.99`, then **6.00s freeze** (`00:07.99`); Cons `00:11.77`, skipped Exo #2 |
| **F43** Council | `00:00.84` Jdg* | Pre-SoR/HSh · SJ `00:01.33` · Sapper `00:25.66` | A- | 2nd-best opener; drop Cons earlier than `00:05.08`, -3s Stoneshield, add Lighter |
| **F44** Nythus | `00:01.55` SoL | SJ `00:03.93` (4/4) · 0 offensive Pot | C | Forgot pre-SoL & pre-HSh (burned 2 opener GCDs); HS `00:04.55`, Cons `00:15.15` |
| **F46** Wild King | `00:00.14` Jdg | Pre-SoR/HSh · SJ `00:00.74` (2/4) · 0 Pot | D+ | `00:00.14` World-#1 launch → **8.16s complete nap** (`00:01.28→00:09.44`)! |

*\*F43 boss-triggered Emerald Weakness (`sp=1289126`) logged at `00:00.57`; first manual cast was `00:00.84` Judgement.*

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | 13/13 Flask of the Titans (`sp=17626`) | Solid for Council/prog; swap to **Flask of Supreme Power** (`sp=17628`, +150 SP) on sub-350 DTPS farm bosses |
| **Weapon & Imbue** | 2.20 green Battlefell Sabre (Crusader) · **No Oil F1** (Wizard Oil F24–F46) | Upgrade to **1.60–1.80 SP 1H** (Hand of Edward `item=2243` / Sageblade `item=22383`); keep **Wizard Oil** (`ench=2627`, +24 SP) from F1 (stacks w/ WF & beats post-nerf Shadow Oil `sp=350026`) |
| **Food & Elixirs** | 13/13 +28 SP (`sp=1249520`), GAE, Mongoose, Phalanx, Arthas, Holy Power, Minor Force · Rumsey 0% F24 | Add **Juju Power** (`sp=16323`), **Juju Might** (`sp=16329`)/Firewater, **Elixir of Fire Power** (`sp=7844`), **R.O.I.D.S.**/**Lung Juice**, keep **Rumsey** & **Chili** (`sp=15851`) up; never stack Grizzly (`sp=1250986`) w/ Mongoose |
| **Pots & Engi** | 7/13 unpotted · 4× Superior Pot · 39× Solid Dyn · 3 Sappers · 0 Oil of Immolation | Upgrade to **Major Spellblasting** (`sp=1251932`), pre-pot 5m **Elem Purging** (`sp=1252558`) & **Beast Slaying** (`sp=1252559`), weave Cat 79 **Oil of Immolation** (`sp=11350`), upgrade to **Dense Dynamite** (`sp=23063`) / **Holy Hand Grenade** (`sp=1317268`) + off-GCD **Sappers** |
| **Swap Trinkets** | Eranikus/Stabilizer + Sanctified Orb (0 uses!) · Smokey's Lighter (0 on F1/F43!) | Farm **Adaptive Combat Assistant** (`item=272437`, 52.3%) + Forest **Guard Captain** (`item=270225`) / **Vilebranch** (`item=270276`); swap **Rune of the Dawn** (`item=19812`) on F36/F41, **Draconic** (`item=22268`) on F44, pop **Smokey's Lighter** (`item=13171`) on F1/F43 |
| **Enchants** | 4 bare slots (Head, Neck, Back, Shoulders) · BiS Wild Leather Kits (`ench=8719`) + Spike (`ench=1704`) | Enchant Head (`ench=1503`/`ench=2544`), Neck (`ench=8218` +6 SP / `ench=925`), Back (`ench=1889`/`ench=7667`), Shoulders (`ench=2486`); farm flex Wrist +16 SP (`ench=7665`) & Hands +20 Holy SP (`ench=7646`) |
| **Talents** | 0/35/16 Shieldsworn (`-05302102313501531-50233000201`) | **100% node-for-node Sim BiS** (45.0% Hyjal Top-20 #1 full-clear spec; never mid-raid respec!) |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (383.7 DPS · 345.6s CD-Ready Idle · 3 Zero-Cast Pulls)</summary>

529 manual casts (549 incl. 20 Cloud of Chained Essence pulses `sp=1300240`), 571.1s raw >2.5s gaps, 345.6s pure CD-ready idle, 0 trash Sappers, 3 zero-cast pulls (F10, F15, F35), and mid-pull elixir refreshes on F33 while Jet Lagg died.

| Fight | Trash Pull | Dur | DPS | Active | CPM | CD Idle | Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 278.4 | 95.8% | 28.7 | 8.6s | Clean pull; 0/1 SJ |
| **F4** | Druid of the Claw | 115.9s | 406.9 | 99.1% | 30.0 | 23.8s | 10/15 Cons, 9/12 HSh, dup SoF (9.7s) |
| **F5** | Druid of the Claw | 25.7s | 460.3 | 85.3% | 25.7 | 3.3s | 4.28s tail idle; 1/3 HSh |
| **F6** | Druid of the Claw | 71.4s | 434.5 | 100.0% | 29.4 | 14.1s | `00:38.5→00:49.0` (10.4s gap); 1 self-Cleanse (`01:00.15`) |
| **F10** | Huntress | 3.2s | 119.6 | 69.7% | **0.0** | 3.2s | Auto-attack/passive only (0 casts) |
| **F11** | Blackthorne Sentinel | 39.4s | 610.5 | 98.8% | 36.6 | 10.4s | Strong AoE + Cloud of Chained Essence |
| **F12** | Druid of the Claw | 38.9s | 459.4 | 99.5% | 33.9 | 7.4s | HoW cancel (`00:18.99`); 2× dup SoF (9.2s, 11.6s) |
| **F13** | Druid of the Claw | 56.8s | 514.7 | 95.1% | 28.5 | 11.7s | 6.93s tail idle + 6.2s mid-pull gap |
| **F15** | Starsong / Sendariel | 11.7s | **0.0** | **0.0%** | **0.0** | **11.7s** | 100% AFK / out of range for full pull |
| **F16** | Starsong / Sendariel | 17.1s | 473.3 | 97.1% | 35.0 | **0.0s** | Flawless 0.0s CD-ready idle |
| **F17** | Blackthorne Sentinel | 28.9s | **769.7** | 98.9% | 41.6 | 9.1s | Highest trash DPS (Cloud + AoE) |
| **F18** | Ancient Protector | 30.4s | 269.6 | 82.4% | 21.7 | 10.5s | Late `00:04.33` opener; 1/4 Consecration |
| **F19** | Elder Frostsaber | 83.8s | 439.0 | 85.6% | 25.8 | **21.7s** | `00:24.7→00:35.1` (10.45s gap) + 8.48s tail idle |
| **F22** | Snow Giant | 159.4s | **217.8** | **66.1%** | **22.2** | **79.3s** | Huge bleed: 23.4s, 17.1s, 15.3s gaps; 7/20 Cons, 9/16 HSh |
| **F23** | Stone Giant | 44.6s | 373.9 | 77.1% | 25.6 | 15.0s | `00:03.90` late + 5.7s gap + HL cancel (`00:32.95`) + 4.6s tail |
| **F25** | Blackthorne Ranger | 34.5s | 496.5 | 98.4% | 33.0 | 13.0s | Good DPS w/ Cloud; 2/5 Cons & 2/4 HSh |
| **F26** | Snow Giant | 16.7s | 362.9 | 97.7% | 32.4 | 3.6s | Tight short pull |
| **F28** | Starsong / Sendariel | 111.9s | 337.2 | 81.8% | 26.8 | **42.7s** | Clutch BoP (`00:54.26`) + re-BoK (`00:59.66`) on Dingyy; 7/14 Cons, 7/12 HSh |
| **F29** | Gloomlurker (reset) | 8.7s | **0.0** | 0.0% | 20.6 | 4.1s | Jdg/HS/HSh in 3.1s then leash/reset |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0.0% | 22.1 | 3.4s | Refreshed Holy Power + Minor Force mid-fish while Jet Lagg died |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0.0% | **0.0** | 5.0s | 0 casts / 0 dmg (missed fast 5s pull) |
| **F37** | Ancient Protector | 95.7s | 369.8 | 99.2% | 29.5 | 16.3s | `00:50.1→00:59.6` (9.5s gap); 6/10 HSh; dup SoF (7.3s) |
| **F38** | Stone Giant | 26.2s | 296.5 | 99.9% | 27.5 | 10.5s | 0/3 Holy Shield |
| **F39** | Druid of the Claw | 52.8s | 405.4 | 97.8% | 27.3 | 11.8s | `00:17.3→00:26.3` (9.0s gap); 3/7 Cons, 3/6 HSh |
| **F40** | Druid of the Claw | 33.9s | **711.3** | 98.4% | 44.2 | 5.4s | Strong closing AoE (Cloud + Healing Pot) |

</details>

<details>
<summary>Boss Cooldown Drift, True CD-Ready Idle & 21 Redundant Seal Overwrites (All 13 Bosses)</summary>

*Manual vs. Pulse Events:* Cloud of Chained Essence (`sp=1300240`) emitted 31 boss / 20 trash pulse events on top of 9 activations (`sp=12766`); manual casts were 956 boss (29.0 CPM) and 529 trash (27.1 CPM). Raw boss gaps >2.5s (948.0s) split into **456.1s structural kit lock** + **491.9s pure unpressed-CD idle**.

| Fight | Core (Act/Th) | HS 6s (Avg) | Jdg 8s (Avg) | Cons 8s (Avg) | HSh 10s (Avg) | SJ / HoW-Exo | CD Idle, Cancels & Key Drift |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | 54 / 67 | 16/20 (7.1s) | 14/15 (8.5s) | **8/15 (13.8s)** | **8/12 (14.0s)** | 2/2 · 2 / 0 | 17.9s idle (`00:17.76` missed Treant Cons); HoW cancel `01:53.23` |
| **F7** | 37 / 45 | 12/13 (6.1s) | 9/10 (8.8s) | 6/10 (12.3s) | 5/8 (13.8s) | 2/2 · 2 / 0 | **4.4s idle** (best!); FoL cancel `00:43.47`; 7.9% Seal-less |
| **F9** | 67 / 85 | 22/25 (6.8s) | 16/19 (9.6s) | **8/19 (15.6s)** | 11/15 (14.2s) | 2/3 · 2 / 0 | 39.9s idle (two 5s opener stalls); HoW cancel `01:58.17` + 3.6s freeze |
| **F14** | 71 / 85 | 20/25 (7.4s) | 17/19 (8.9s) | 12/19 (12.2s) | 12/15 (12.3s) | 2/3 · 3 / 0 | 25.2s idle (`01:20.35` 9.42s, `01:36.36` 6.20s); HoW cancel `02:28.17` |
| **F20** | 44 / 55 | 13/16 (7.1s) | 11/12 (9.0s) | **6/12 (13.2s)** | 8/10 (11.7s) | 2/2 · 2 / 0 | 15.2s idle (`00:05.36` 4.29s, 4.11s tail); 9.1% Seal-less |
| **F24** | **74 / 130** | **24/38 (9.2s)** | **17/29 (12.6s)** | **10/29 (22.4s)** | **5/23 (43.4s!)** | 3/4 · 0 / 0 | **90.5s idle** (7.94s, 10.13s, 11.72s, 2× 7.74s → 3× HL + Kings) |
| **F27** | 58 / 77 | 18/22 (7.3s) | 12/17 (11.2s) | 10/17 (13.7s) | 11/14 (12.3s) | **0/3** · 2 / 0 | 36.5s idle (`00:52.17` 6s Wind, `01:21.64` 7s Trap, `01:01.35` dup SoF) |
| **F30** | 54 / 73 | 18/21 (7.0s) | 12/16 (9.7s) | 11/16 (9.9s) | **8/13 (15.1s)** | **1/3** · 0 / 0 | 28.7s idle (2.88s late + 5.24s gap, `01:20.27` 6.21s); **24.1% Seal-less** |
| **F36** | 40 / 52 | 11/15 (7.0s) | 10/12 (8.3s) | 8/12 (10.2s) | 7/9 (12.3s) | 2/2 · 1 / 5 | 15.7s idle (**10.94s tail AFK** `01:18.77→01:29.71`); **16.0% Seal-less** |
| **F41** | **51 / 78** | **15/23 (9.2s)** | 13/17 (10.6s) | **7/17 (19.3s)** | **8/14 (14.3s)** | 2/3 · 4 / **3** | 46.3s idle (6.00s opener, 10.37s Souls); missed 2nd HW; HoW cancel `02:13.66` |
| **F43** | 117 / 145 | 34/42 (7.5s) | **22/32 (11.6s)** | 24/32 (9.9s) | **20/26 (13.0s)** | 4/5 · 1 / 0 | 49.1s idle (`01:23.14` SoW + 4.56s gap; `03:00.95`/`03:06.60` 4.5s gaps) |
| **F44** | 103 / 128 | 31/38 (7.1s) | 24/28 (9.5s) | **16/28 (13.3s)** | 17/23 (13.1s) | 4/4 · 2 / 0 | 50.9s idle (`01:25.61` 6.04s inside Dreamless → dup SoR; `02:48.32` GBoK) |
| **F46** | **83 / 127** | **28/37 (8.1s)** | **20/28 (11.1s)** | **13/28 (16.3s)** | **11/23 (19.6s)** | **2/4** · 3 / 0 | **71.6s idle** (8.16s pull nap, 12.95s Fixate `02:48.42`); 10.9% Seal-less |

**21 Redundant Same-Seal Recasts (<22s):** F24 `02:21.82→02:31.74→02:39.60→02:48.10→02:57.31` (4× SoF in 35s + `00:25.78→00:43.20`), F1 2.24s SoR (`00:52.19→00:54.43`), F27 5.11s SoF (`01:01.35→01:06.46`), F14 5.65s SoF (`01:08.82→01:14.47`), F44 9.48s SoR (`01:22.17→01:31.65`), F9 11.74s SoF (`01:16.42→01:28.16`), F41 1.50s SoF→SoR (`00:21.33→00:22.83`), plus 9 on trash (F4, F12×2, F19, F22×2, F28, F37).

</details>

<details>
<summary>#1 Benchmark Decomposition (F46 Wild King, F1 Bandalar & F43 Council)</summary>

#### F46 Wild King: Eg Bert (293.9 DPS) vs. #1 Sir Yuh (666.2 DPS) — Controllable Gap: +304.6 DPS (2.04×!)

Both fights lasted ~3:38 (220.1s vs. 217.1s) with minimal melee hits (12 vs. 29). Stripping Sir Yuh's 67.7 DPS non-replicable pre-nerf Chili/Shadow Oil + Undead racial still leaves **598.5 vs. 293.9 DPS**:

| Source | Eg Bert (F46) | #1 Sir Yuh (F85) | Delta | Root Cause |
| :--- | :--- | :--- | :---: | :--- |
| **Melee + SoR + WF** | 111.6 (90 swg, 54 SoR, 15 WF) | 216.3 (148 swg, 130 SoR, 24 WF) | +104.7 | 2.20 green sword vs. 1.60 Hand of Edward, 10.9% Seal-less, 28.6% SoF |
| **Consecration** | 34.4 (13 casts, 50.0% up) | 85.6 (23 casts, 84.0% up) | +51.2 | 10 skipped Consecrations (112 lost ticks) + lower SP |
| **Holy Shield (Both)** | 27.4 (11 casts, 52.8% up) | 62.5 (19 casts, 88.2% up) | +35.1 | 8 skipped Holy Shields (30 lost hits) |
| **Judgement (JoR+JoF)** | 43.9 (20 Jdg + 2 SJ) | 78.0 (25 Jdg + 4 SJ) | +34.1 | 7 missed Judgements + 6 low-dmg JoF over JoR |
| **Holy Strike** | 43.6 (28 casts, 384 avg) | 77.5 (34 casts, 561 avg) | +33.9 | 6 missed HS + Titans/0-pot/0-SP enchants vs. Supreme/Major/Beast/+42 SP |
| **HoW + Engi/Shield/Oil** | 21.2 (3 HoW, Solid Dyn, 0 Sap) | 78.6 (5 HoW, Dense, Sap, Immolation) | +57.4 | Missing Dense Dyn, Sapper, Cat 79 Oil of Immolation, offensive shield |
| **Pre-Nerf / Racial** | 0.7 (post-nerf Chili) | 67.7 (pre-nerf Chili/Oil + Undead) | *(+67.0)* | *Excluded from controllable target* |

#### F1 Bandalar (470.3 vs. #1 Oathbreaker Vallah 1,095.5) & F43 Council (503.7 vs. #1 Mypally Sux 1,683.0)
- **Role / Add-Density Variance (~+550 DPS F1, ~+880 DPS F43 + ~230 pre-nerf F43):** Both #1s solo-tanked huge melee packs (370 hits F1; 1,494 hits F43 = 5,279 Cons ticks + 306 Ret Aura + 146 Thorns + 77 Spike), whereas Eg Bert split-tanked with Dingyy Il (51 hits F1; 188 hits F43) and actually **beat both #1s in CPM** (34.0 vs. 29.5 F1; 32.2 vs. 26.7 F43).
- **Controllable Leaks (~+80–120 DPS each):** Consecration uptime (55.0% vs. 75.0% F1; 76.3% vs. 89.2% F43), 6 missed Council Holy Shields (55.1% at 575.2 DTPS), un-oiled F1, 0 Smokey's Lighter on Plant Treants, 0 Major Spellblasting / -3s Stoneshield, 0 Juju Power, and Solid vs. Dense Dynamite.

</details>

<details>
<summary>Classic+ Forever Shieldsworn Mechanics, Talent Meta & Enchant Reference</summary>

- **Shieldsworn Core (0/35/16):** Holy Strike (`sp=10333`, 6s CD) grants 6s Iron Creed (`sp=1311033`, -6% DR; stacks multiplicatively w/ Imp. RF `sp=20468` -12% = **17.28% permanent all-school DR**) + Shieldsworn (`sp=1328551`, Spell Block) even on miss/dodge/parry, and on hit triggers a free crittable (1.5×) Holy Shield proc (`sp=456544`) + zero-ICD 4% max-Mana restore (`sp=1310925`; note Shieldsworn HS cannot proc WF but still procs Crusader). Consecration (`sp=20924`) marks the first 4 mobs (`sp=1280353`, 312 + 33.6% SP crittable). Iron Creed averaged 76.0% (peaked 93.6% F7, sagged 62.0% F24 / 65.2% F41 vs. #1's 91.8%).
- **Hidden Forever Quirks:** Seal of Fury (`sp=20423`) gets **0% creature-type bonus SP**, while Seal of Righteousness (`sp=20293`) scales fully; Patch 1.60.1's Conviction (`sp=20117`) bug omits +6% crit from ranged-table HoW/JoR/JoF; Windfury Totem (`sp=10610`) extra swings wipe stored Reckoning (`sp=1326084`) stacks; **Bubble-Taunt** (`Divine Shield` `sp=1020` + `SoF → Jdg → 2.8s SJ` = 6s immune hold, 50s Forbearance) is your emergency buster tool.
- **Talent Meta (n=260 Hyjal Top-20):** 0/35/16 Shieldsworn leads full clears at **45.0%** (Council 85%, Ala'ro 70%, Wild King 60%, Bandalar 55%). 23/28/0 Shockprot (31.9%, 7/13 #1 crowns) rules <2:30 ST/Undead burns; 10/31/10 Hybrid Shieldsworn (14.2%) trades Anticipation/Sanctified for Divine Strength 5/5 + Imp Seals 5/5 once gear hits 440 Def. Lock 0/35/16 for speedruns!

</details>
