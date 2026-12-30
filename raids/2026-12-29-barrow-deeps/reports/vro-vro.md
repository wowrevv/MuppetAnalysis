# Vro Vro — Fury Warrior Barrow Deeps Review

**Verdict:** You finished **#4 Raid Boss DPS (647.8 DPS, 882,552 dmg, 77 avg parse), #3 Trash DPS (552.0 DPS, 967,066 dmg), and #1 in Raid Interrupts (10/25 = 40.0%)**, capped by a **99 parse on Elder Tangleclaw (1,023.1 DPS, #1 raid by +150.6)** and **95s on Del'lynar and Torment**—all with 0% Battle Shout. Turning a 77 average into routine 95–99s on Barrow Deeps' #2 overall DPS spec comes down to five leaks: hoarding Death Wish/Mighty Rage until `01:36–02:34` (losing 101.3s DW and 6 potions), dropping 3:00 Battle Shout on 3 bosses, paying for 3/3 Imp Rend with 0 casts (`17/34/0` vs `18/33/0`), volunteering for 46 boss Sunders, and losing 53.9s walking in Sonya's Darkness.

## Priority Fixes

1. **Stop hoarding CDs: double-pot Mighty Rage (`00:05` + `02:05`), follow the Recklessness anti-overlap & stagger BHB (+60–110 Boss DPS + 35k Trash):** **Proof:** Holding CDs until `01:36.44–02:34.34` on 7/8 bosses wasted 101.3s of active boss Death Wish (`sp=12328`: 69% clipped at `02:34.34` on F26, 40% clipped at `01:55.74` on F37, 55s lost on F10), 6 unspent Mighty Rage Potions (`sp=17528`, 2:00 CD), 0 trash DW/BHB/Elune across 29:13, 6.05s BHB/Reck overlap on F4, and backwards F21 timing (`02:07.15` BHB & `02:09.09` MR popped *after* `02:07.46` DW expired!). **Fix:** Pop Mighty Rage #1 at `00:05` (≤30 Rage) for 2 pots on every 2:08+ boss, pop DW #1 at `00:05` on >3:05 bosses (like F41 Sonya `00:05.46` + `03:32.54`) or cleanly at t−30s (`t−35s BHB → t−30s DW + Elune → t−20s MR #2 → t−15s Reck` for zero crit overlap!), stagger shared BHB (`sp=1318944`) `0:05 → 0:25 → 0:45 → 1:05`, and burn DW on trash >3:15 from the next boss.
2. **Own 3:00 raid-wide Battle Shout at 100% uptime (+35–60 Personal / +180–280 Raid DPS):** **Proof:** Battle Shout (`sp=11551`, raid-wide 20–30 yd, 3:00 dur) sat at 0.00% personal uptime across 3 full bosses (F18 Amethrax out of Dingyy's range, F21 Tangleclaw, F37 Torment), expired 13.0s inside your F4 Well DW/Reck Execute window (`01:47.4–02:00.44`), and missed 39.77% (697.8s) of trash. **Fix:** Cast Battle Shout at `-3.0s` pre-pull alongside Bloodrage (covers every <3:00 boss with 0 combat GCDs), refresh once at ≤10s left on >3:00 fights, grab Rank 7 (`sp=25289`, +139 AP), and pitch in 1 Demo Shout when tanks miss it (0% on F4/F10/F34).
3. **Respec `17/34/0` → `18/33/0` (Spearing Strike + 2/2 Imp Berserker Rage) & weave critting Rend (+25–45 Boss DPS):** **Proof:** You spent 3/3 points in Improved Rend (`sp=12286`) for 0 Rend casts in 80 minutes and 5/5 Enrage (`sp=12317`, 0% uptime on 4/8 bosses; self-damage never procs it), while `18/33/0` sweeps 87.2% (157/180) of Barrow Top-20 and 22/22 #1 parses via Spearing Strike (`sp=1310222`, 0 Rage → +15 Rage, 150% vs Giants/Dragonkin/Shields), 2/2 Imp Berserker Rage (`sp=20500`, +10 pull Rage + 4× AoE rage), and critting AP-scaling Rend (`sp=11574`, 44–55% crit). **Fix:** Move 2 pts `Enrage 5→3` into `1/1 Spearing Strike` + `2/2 Imp Berserker Rage`, and stance-dance Battle (≤35 Rage, BT/WW ≥1.5s) for Overpower, Spearing Strike, and ST Rend (drop Rend on 2+ targets & <20% Execute).
4. **Follow `fury.apl.json` (Whirlwind #1 > Execute/Bloodthirst) & stay glued on Sonya (+115–145 DPS on F41, +25–45 Raid-Wide):** **Proof:** You lost 53.9s (80.21% active) taking three 26–29s walks during Sonya's hittable Enveloping Shadows phases (`00:40.61–01:06.89`, `01:40.90–02:09.53`, `02:32.31–03:18.72`; Mega stayed 94.6%, Progress Fury 99.16%), crashing WW to 3.5 CPM vs #1's 4.9, while delaying Bloodrage (`sp=2687`) to `00:20.80–01:09.75` on 6/8 bosses. **Fix:** Put MH+OH Whirlwind (`sp=1680` / `sp=462891`, 8s CD, +30% closest-target bonus—stand closest!) #1 above Bloodthirst and Execute, cast Bloodrage at `-3.0s` + Reckless Swings (`sp=1329555`) at `-1.5s` (stop RS during <20% ST Execute!), and stick to the tank marker through Sonya's Darkness.
5. **Stop volunteering for 46 boss Sunder Armors (690 rage) & convert MH whites into Heroic Strike (+45–90 Boss DPS):** **Proof:** In a 2-tank raid you cast 46 boss Sunders (12 on F10 Khalith, 11 on F37 Torment including 5 solo pull Sunders `00:02.57–00:08.58` delaying WW/BT past `00:10`, and 6 solo Sunders on F41 Avatar `03:18.72–03:28.04`), starving HS/Cleave so MH white misses doubled from 4.5–7.5% to 12.9–13.9% (Forever removed the Vanilla HS-queue bug; `3/3 Furious Precision` `sp=1323963` is +10% OH hit ONLY). **Fix:** Cap pull Sunder at 1–2 GCDs, dump ≥35 Rage into Heroic Strike (`sp=11567`, erasing 18% MH miss + 40% MH glance) or ≥25 Rage into Cleave (`sp=20569`), and ask Jet Lagg for 100% Faerie Fire (`sp=9907`, +7.8% phys DPS; does not stack w/ CoR).
6. **Stack Darlissa + Ravus on F37 Torment (+350–500 DPS) & stop Overpowering MC'd allies:** **Proof:** Splitting the bosses forced 14 Heroic Strikes and 0 Cleaves (702.3 DPS) vs #1 Tarcin's 28 Cleaves (46.2k / 464.2 DPS) + 10 WWs (23.2k / 232.9 DPS = 697.1 DPS cleave alone!), and during Primal Attraction (`sp=1292376`) you cleaved 5,468 friendly fire and stance-danced Battle twice to Overpower Jet Lagg (`00:30.36`, 339) and Mega Pìnt (`01:11.01`). **Fix:** Stack both Demons within 8 yd of Windfury Totem to replace 100% of HS with Cleave + dual-hit Whirlwind, and watch nameplates during charms.
7. **Fix Khalith Fixate survival, kill Deepscar Seer before Chillhowl & weave Tangleclaw Retaliation (+160–400+ DPS):** **Proof:** On F10 you popped `02:19.71` DW (+5% dmg taken) in Berserker Stance (+10%) 0.84s before `02:20.55` Fixate and 4.98s before `02:24.69` Coiled Gallows—amplifying strangle drain to 708.0 HP/s (+2,550 extra dmg) across 28.02s stunned before dying at `02:52.71`; on F26 chaining Deepscar Seer deleted 40.3s (24 swings, 4 BTs, 1 OP, 2 Cleaves, `00:32.78` MR #1) for 0 WCL credit (652.3 real DPS → 489.6 / 48 parse). **Fix:** Kite Fixate (`sp=1308207`) on its 1.0s bar and tap Defensive Stance (-10% dmg taken) if caught in Gallows; kill Deepscar Seer 100% dead before Chillhowl; and use offensive Challenging Shout + Retaliation (`sp=20230`, #1 Bobin hit 8,635 / 121.4 DPS) on Tangleclaw when Reck is reserved elsewhere.
8. **Fix 6 empty/sub-BiS enchants & farm Heart of Wyrmthalak + Quel'Shalla (+40–65 Passive Boss DPS):** **Proof:** Your Helm of Glory and Imperial Jewel have `ench=NONE`, Devilsaur Legs run +10 AP (`ench=8491`), Hands run +10 Str (`ench=8207`), Chest runs +3 Stats (`ench=928`), Boots run +7 Agi (`ench=1887`), and you made 0 trinket swaps while 87.2% (157/180) of Barrow Top-20 Fury wear Heart of Wyrmthalak (`item=22321`). **Fix:** Enchant Head & Legs Arcanum of Rapidity (`ench=2543`, +2% Haste), Neck +5 Str (`ench=856`), Hands +15 Str (`ench=2563`), Chest +4 Stats (`ench=1891`), Boots Forever +8% Speed (`ench=8737`, never nerfed `ench=911`!); shift T1 2P to Shoulders + Greaves for Lionheart Helm (`item=12640`), finish Barrow quest OH Quel'Shalla (`item=276786`, +120 AP vs Demons), and farm Heart of Wyrmthalak + Wild God's Favor (`item=278487`) / Battle Chicken (`item=10725`) / Chained Essence (`item=10455`).
9. **Calibrate Flask to the real 8.0% yellow hit cap & add R.O.I.D.S., Chili, `-1:45` pre-pots & explosives (+45–140 Boss DPS):** **Proof:** Because Furious Precision is OH-only, your 7.0% gear hit needed Natural Accuracy (`sp=1293740`, +2% Hit) for 0 yellow misses—leaving +2% Crit (`sp=1293741`) / +2% Exp (`sp=1293742`) locked until gear hits 8.0%+, while you used 0 R.O.I.D.S., 0 Minor Force, 0 Chili, 0 Sappers/SAF-T Clever Dynamite, and only 1 Slaying pot (Khalith). **Fix:** Swap to Natural Aggression (55.4 EP) or Natural Precision (52.4 EP) the instant Lionheart Helm / Don Julio's Band hits 8.0% gear hit; upgrade Giants → Juju Power (`sp=16323`) + R.O.I.D.S. (`sp=10667`) + Minor Force (`sp=1245249`) + Phalanx (`sp=1250920`) + Rumsey (`sp=25804`) + +20 Str food (`sp=1248422`) + Chili (`sp=15852`, skip Fire Power—0% SP scaling!); pre-pot 5m Beast/Demon Slaying at `-1:45`; throw Sapper (`sp=13241`) + non-Eng SAF-T Clever Dynamite (`sp=1269282`, never stun bombs EV-0088!).
10. **Stay inside 30 yd of raid-wide Windfury Totem (F4 Well = +120 DPS) & erase 21 frontal parries/blocks (+15–125 Boss DPS):** **Proof:** On F4 Well you received only 1 Windfury Totem proc (729 dmg / 5.7 DPS vs #1 Lil Peep's 24 procs / 16,881 dmg / 133.9 DPS, and vs 15–23 procs / 75.9–98.0 DPS on your other bosses!), while standing front-arc caused 21 boss parries/blocks (8 White Parries, 9 Yellow Parries, 4 Blocks—worst: F34 Del'lynar 5 Parries + 1 Block = 6.8% swings, F41 Sonya 4 Parries + 1 Block). **Fix:** Hug within 30 yd of Mass Totems's raid-wide Windfury Totem (`sp=10614`) on large hitboxes like Well, and stay strictly inside the rear 180° arc during sidesteps.

## What You Nailed

- **99 Parse on F21 Tangleclaw (1,023.1 DPS, #1 Raid by +150.6) & 95s on Del'lynar/Torment:** Adapted around 53 Whirlwind immunities on AoE-immune totems with 16 Cleaves (32 hits = 2.00/cast, 53.1% crit, 23,446 dmg) + direct totem snipes (Wind 10.8k, Water 2.7k, Fire 3.9k, Earth 3.7k) at 87.8% Flurry / 59.9% Enrage—all with 0% Battle Shout.
- **#1 Raid Interrupter (10/25 = 40.0% Share) & Instant 1.48s Gallows Rescue:** Landed 10/16 Pummel (`sp=6554`) interrupts across Healing Wave (2× F20), Shadow Bolt (F19), Regrowth (F26), Prayer of Healing (3× F27/F32/F40), Plague Mind (2× F33), and both Oghma Tranquilities (F35); intercepted Dingyy's F10 Gallows #1 in 1.48s (`01:05.86`, 3,386 dmg, #3 raid) and led raid Avatar damage on F41 (55,391 = 24.2%).
- **Clockwork Recklessness & 0.98s Overpower Stance-Dancing:** Fit all 3 possible Recklessness casts in 1:12:13 (`09:13.30` F4, `39:13.24` F21 = exact 30:00.0s, `78:51.91` F41), executed 0.95–1.40s Battle weaves (`00:10.00→00:10.13→00:10.98` F34: 6/6 OP crits 5,762; 4/5 F18; 27/31 = 87.1% trash), out-cast #1 Lil Peep on F4 BT (8.5 vs 8.1 CPM), and fired 15 WWs (6.8 CPM) on F18.
- **Already Nailing Forever's Double-Stone Weapon Rule:** Runs Dual Crusader (`ench=1900`) + Dual Elemental Sharpening Stone (`sp=22755`, +4% global crit stacking w/ WF Totem) on ilvl 70 Deathbringer + Dreadmire Hatchet, plus 100% Firewater/Giants/Mongoose/Well Fed and T1 2P Haste (`sp=1300968`).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | Well of Sorrow | 2:07.7 | **941.9** | 81 | 1,825.7 | ~94% | Only 1 WF proc (5.7 DPS); BShout dropped 13s in Reck; 1/2 MR |
| **F10** | Khalith the Dreadspinner | 3:46.0 | **369.4** | 22 | 1,402.5 | 65.5% | Held CDs `02:19.71` → cocooned 28s (`708 HP/s`) → died `02:52.71`; 12 Sunders |
| **F18** | Amethrax | 2:11.4 | **731.4** | 90 | 1,150.6 | ~95% | 0.0% personal BShout; 15 WWs (6.8 CPM); DW `01:44.75` (3.3s clipped) |
| **F21** | Elder Tangleclaw | 2:28.2 | **1,023.1** | 99 | 1,596.4 | ~98% | #1 Raid (+150.6) w/ 0% BShout; BHB & MR popped *after* DW ended |
| **F26** | Chillhowl | 2:43.6 | **489.6** | 48 | 1,317.0 | 92.2% | 40.3s on excluded Seer + DW `02:34.34` (69% clipped on corpse!) |
| **F34** | Del'lynar Songwood | 2:39.5 | **599.9** | 95 | 901.4 | 90.4% | 6/6 OP crits; 5 frontal Parries + 1 Block; 1/2 MR; late DW |
| **F37** | Torment of the Sayaad | 2:13.9 | **702.3** | 95 | 1,325.9 | ~95% | 0% BShout; bosses split (0 Cleaves); 11 Sunders; DW 40% clipped |
| **F41** | Sonya Darkhallow | 4:32.2 | **592.4** | 90 | 806.0 | 80.2% | 2/2 DW+MR & #1 Avatar (55.4k); 53.9s Darkness walk (3.5 WW CPM) |
| **BOSS** | **All 8 Bosses** | **22:42** | **647.8** | **77** | — | **87.3%** | **#4 Boss DPS (882.6k), 101.3s lost DW, 46 Sunders, 1 death** |
| **TRASH** | **All 34 Trash Pulls** | **29:13** | **552.0** | — | — | **79.4%** | **#3 Trash DPS (967.1k; 1.85M total); 0 DW/BHB, 60.2% BShout, 10 Kicks** |

## Opener & Prep Checklist

**Sim APL Opener (`fury.apl.json`, Grade: D+ · Sonya B-):** `-1:45` 5m Beast/Demon Slaying pre-pot → `-4.5s` Berserker Rage (2/2 Imp BR) → `-3.0s` Bloodrage + Battle Shout (3:00 raid-wide) → `-1.5s` Reckless Swings → `-0.9s` Charge/Intercept → `00:00` `1–2 Sunder max → Whirlwind (#1!) → Bloodthirst → HS (≥35R) / Cleave (≥25R)` → `00:05` Mighty Rage #1 (≤30R) + DW #1 (>3:05 bosses) + staggered BHB. **Recklessness Burn:** `t−35s BHB → t−30s DW + Elune → t−20s MR #2 → t−15s Recklessness`.

| Window | Canonical `fury.apl.json` | Your Execution | Status |
| :--- | :--- | :--- | :---: |
| **`-4.5s` Zerk Rage** | Berserker Rage (`sp=18499`, +10 pull Rage w/ 2/2 Imp BR `sp=20500`) | Missing 2/2 Imp Berserker Rage in `17/34/0` build | **MISS** |
| **`-3.0s` Bloodrage + BShout** | Bloodrage (`sp=2687`) + Battle Shout (`sp=11551`, 3:00 raid-wide) | Bloodrage delayed `00:20.80–01:09.75` on 6/8 bosses; 0% BShout on F18/F21/F37; F4 expired `01:47.4` | **FAIL** |
| **`-1.5s` Reckless Swings** | Reckless Swings (`sp=1329555`, 0R → +20R pre-pull; stop in <20% ST Exec) | Cast reactively mid-fight instead of `-1.5s` pre-pull | **LATE** |
| **`00:00–00:10` Core Loop** | 1–2 Sunder max → WW (#1!) → BT → HS/Cleave | 5 solo pull Sunders F37 (`00:02.57–00:08.58`); 6 solo Sunders F41 Avatar (`03:18.72–03:28.04`) | **FAIL** |
| **`00:05` Pull CDs** | MR #1 (2:00 CD → `02:05` Exec) + DW #1 (>3:05) + staggered BHB + Sapper | 0 pull DW/MR/BHB/Sapper on F4–F37; only F41 got `00:05.46` DW + `00:06.42` MR (forgot pull BHB) | **FAIL** |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | Natural Accuracy (`sp=1293740`, needed at 7.0% gear hit!) | Swap → **Natural Aggression** (`sp=1293741`, +2% Crit, 55.4 EP) or **Natural Precision** (`sp=1293742`, +2% Exp, 52.4 EP) the instant gear reaches **8.0% Yellow Hit** |
| **Weapons & Stones** | Deathbringer + Dreadmire Hatchet · Dual Crusader + Dual ESS (`sp=22755`) | **Dual ESS + Dual Crusader = BiS!** Finish Barrow quest OH **Quel'Shalla** (`item=276786`, +120 AP vs Demons); keep Blackcrow until 8% hit without it |
| **Food & Elixirs** | 100% Firewater, Giants, Mongoose, Well Fed | Upgrade Giants → **Juju Power** (`sp=16323`, +30 Str) + **R.O.I.D.S.** (`item=8410`/`sp=10667`, +25 Str) + **Minor Force** (`sp=1245249`) + **Phalanx** (`sp=1250920`) + **Rumsey** (`sp=25804`) + +20 Str food (`sp=1248422`) + **Dragonbreath Chili** (`sp=15852`); skip Fire Power (0% SP); Firewater (+35 AP 30m) is fine vs Juju Might (+40 AP 10m, non-stacking) |
| **Pots & Explosives** | Mighty Rage (10/16 used), Beast Slaying (F10); 0 explosives | Double-pot **Mighty Rage** (`00:05` + `02:05`); pre-pot 5m **Beast** (`sp=1252559`) / **Demon** (`sp=11406`) Slaying at `-1:45`; add **Sapper** (`sp=13241`) + non-Eng **SAF-T Clever Dynamite** (`sp=1269282`, never stun bombs EV-0088!) |
| **Swap Trinkets** | Hand of Justice + Blackhand's Breadth (0 swaps) | Farm **Heart of Wyrmthalak** (`item=22321`, 87.2% Barrow Top-20!); swap **DMC: Maelstrom** (`item=19289`, 65% Well), **Wild God's Favor** (`item=278487`, Khalith/Chill), **Battle Chicken** (`item=10725`), **Chained Essence** (`item=10455`, Umbrinoth) |
| **Enchants & Gear** | Head/Neck unenchanted, Legs +10 AP, Hands +10 Str, Chest +3, Boots +7 Agi | Head/Legs **Rapidity** (`ench=2543`, +2% Haste), Neck **+5 Str** (`ench=856`), Hands **+15 Str** (`ench=2563`), Chest **+4 Stats** (`ench=1891`), Boots Forever **+8% Speed** (`ench=8737`, never `ench=911`!), Shoulders +5 Res (`item=18182`, `ench=2486`/`ench=2483`); shift T1 2P to Shoulders+Greaves for **Lionheart Helm** (`item=12640`) + **Don Julio's Band** (`item=19325`) |
| **Talents** | 17/34/0 (3/3 Imp Rend [0 casts], 5/5 Enrage) | Respec **18/33/0** (`30303213102-050530035122100231`: 1/1 Spearing Strike + 2/2 Imp Berserker Rage, 3/5 Enrage — **87.2% Top-20 & 22/22 #1s!**) |

## Deep-Dive Forensic Receipts

<details>
<summary>Complete Cooldown, Potion & Active Trinket Timing Audit (All 8 Bosses + Trash)</summary>

*Forever CDs: Death Wish (`sp=12328`) 30s / 3:00 (+20% dmg, +5% taken); Mighty Rage (`sp=17528`) 20s / 2:00 Cat 4 (verified F26 `00:32.78 → 02:37.20`); BHB (`sp=1318944`) 20s shared single-instance debuff / 5:00; Elune's Light (`sp=1259799`) 15s / 3:00; Recklessness (`sp=1719`) 15s / 30:00; Bloodrage (`sp=2687`) 10s / 1:00.*

| Fight (Dur) | Death Wish (Act/Max) | Mighty Rage (Use/Max) | BHB | Reck / Elune | 1st Bloodrage | Wasted Value |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **F4 Well** (2:07.7) | `01:36.44` (30/30s) | `01:39.78` (**1/2**) | `01:37.49` (1/1) | Reck `01:51.44`, Elune (15s) | `00:20.80` (2/3) | Missed 1st MR; 6.05s BHB/Reck overlap; BShout dropped `01:47.4–02:00.44` |
| **F10 Khalith** (3:46.0) | `02:19.71` (**5.0/60s**) | `02:20.08` (**1/2**, 4.6s act) | `02:18.46` (1/2, 6.2s) | Elune (15s, paralyzed!) | `00:01.80` (3/4) | Held 2m20s → cocooned `02:24.69` (55.0s active DW lost + died!) |
| **F18 Amethrax** (2:11.4) | `01:44.75` (26.7/30s) | `01:46.12` (**1/2**) | `01:46.48` (1/1) | Elune (15s) | **`00:54.43`** (2/3) | Clipped 3.3s DW; missed 1st MR; lost 1 Bloodrage |
| **F21 Tangle** (2:28.2) | `01:37.46` (30/30s) | **`02:09.09`** (**1/2**, 19.1s) | **`02:07.15`** (1/1) | Reck `01:51.97`, Elune (15s) | `00:08.69` (3/3) | Popped BHB (`02:07.15`) & MR (`02:09.09`) *after* DW (`02:07.46`) ended! |
| **F26 Chillhowl** (2:43.6) | **`02:34.34` (9.3/30s)** | `00:32.78` (Seer) & `02:37.20` (6.4s) | `02:21.62` (20s) | Elune (9.3/15s) | **`00:59.64`** (2/3) | 69% DW (20.7s) & 68% MR #2 (13.6s) wasted on corpse; MR #1 on Seer |
| **F34 Del'lynar** (2:39.5) | `02:09.92` (29.6/30s) | `02:11.90` (**1/2**) | `02:09.94` (1/1) | Elune (15s) | `00:32.81` (2/3) | Missed 1st MR (`00:05` + `02:11`); lost 1 Bloodrage; 9.6s Time Stop |
| **F37 Torment** (2:13.9) | **`01:55.74` (18.1/30s)** | `01:57.73` (**1/2**, 16.1s) | `01:55.89` (18s) | Elune (15s) | `00:39.19` (2/3) | 40% DW (11.9s) & 20% MR (3.9s) clipped; missed 1st MR; lost 1 Bloodrage |
| **F41 Sonya** (4:32.2) | `00:05.46` & `03:32.54` (**2/2**) | `00:06.42` & `03:54.07` (**2/2**) | `03:32.53` (no pull) | Reck `03:48.81`, Elune 2× | **`01:09.75`** (3/5) | Clean 2/2 DW+MR; missed pull BHB; MR #2 delayed 21.5s; lost 2 Bloodrage |
| **ALL TRASH** (29:13) | **0 / 6–8 windows** | **0** | **0 / 6+** | **0 Elune's Light** | 29 (1.0 CPM) | Boss gaps 6.5m–11.5m (`F10→18` 9m12, `F18→21` 7m57, `F26→34` 11m28, `F34→37` 7m15, `F37→41` 6m37) |

</details>

<details>
<summary>Hit-Table, Glancing Blow, Frontal-Parry & Non-HS-Queue Math (539 Boss + 1,044 Trash Swings)</summary>

**Forever Engine Verification:** Yellow hit cap at 300 skill vs L63 = **8.0%** (80 rating); `3/3 Furious Precision` (`sp=1323963`) gives **+10% OFF-HAND white hit ONLY (0 yellow/MH hit)**. Listed gear hit = **7.0%** (Truestrike 2% + Devilsaur 2% + Omokk's 1% + Cutthroat's 1% + Blackcrow 1%), so Natural Accuracy (+2% Hit) lifted you from 7% → 9% (0 physical yellow misses; only misses were Deathbringer's spell-hit Shadow Bolt `sp=1305398`). Forever removed the Vanilla HS-queue bug (`sim/core/spell_outcome.go`): at 9% hit, MH white miss = 18% and OH white miss = 8% (50/50 avg = 13.0% → 12.9–13.9% logged on low-HS fights; high-HS fights convert MH whites to 0%-miss/0%-glance yellow hits, shifting whites onto OH = 4.5–7.5% logged!). At 300 skill, 39.15% glances (~65% avg) + 6.12% boss Dodge make Expertise (2.62 EP/rating) & Haste huge.

| Dataset (Swings) | Hit % | Crit % | Glance % (Ratio) | White Miss | Dodge | Parry + Block | HS + Cleave |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F34 Del'lynar** (88) | 11.4% | 33.0% | 44.3% (81.0%) | **4.5%** (4) | 1.1% (1) | **5.7% (4P, 1B)** | 20 (8.3 CPM) |
| **F4 Well** (93) | 8.6% | 34.4% | 39.8% (68.5%) | **7.5%** (7) | 8.6% (8) | 1.1% (1P) | **37** (17.4 CPM) |
| **F18 Amethrax** (92) | 15.2% | 26.1% | 41.3% (90.1%) | 9.8% (9) | 6.5% (6) | 1.1% (1P) | 28 (12.8 CPM) |
| **F26 Chillhowl** (72 boss) | 18.1% | 31.9% | 30.6% (68.1%) | 11.1% (8) | 8.3% (6) | 0.0% | 20 (boss) |
| **F37 Torment** (93) | 18.3% | 32.3% | 32.3% (63.4%) | **12.9%** (12) | 3.2% (3) | 1.1% (1B) | **12** (5.4 CPM) |
| **F10 Khalith** (101) | 10.9% | 19.8% | 44.6% (78.3%) | **13.9%** (14) | 8.9% (9) | 2.0% (2P) | **17** (5.9 CPM) |
| **6-Boss White (539)** | **13.5%** | **29.3%** | **39.2%** (211) | **10.0%** (54) | **6.1%** (33) | **1.9% (8P, 2B)** | 134 |
| **All Trash (1,044)** | 31.9% | 29.3% | 22.5% (98.2%) | 8.6% (90) | 5.9% (62) | 1.7% (12P, 6B) | 178 |

**Yellow Boss Parries (9) & Blocks (2) = 21 Total Boss Frontal Events:** F10 (1 WW MH + 1 WW OH P), F18 (1 HS + 1 WF P), F21 (1 Cleave + 1 WW add B), F26 (1 WW OH P), F34 (1 BT P), F37 (1 WW OH P), F41 (1 Cleave + 1 WW MH + 2 WF P, 1 WF B).

</details>

<details>
<summary>Encounter Autopsies: Khalith 708 HP/s Death, Chillhowl Seer Exclusion, Sonya Darkness & Umbrinoth Prep</summary>

- **F10 Khalith Death (`02:52.71`, 22 Parse, 369.4 DPS):** Held CDs until `02:18.46` BHB → `02:19.71` Death Wish (+5% dmg taken × Berserker Stance +10% = +15.5% combined!) → `02:20.08` MR → `02:20.55` Fixate (0.47s later!) → `02:20.70` cast → `02:24.69` Coiled Gallows (`sp=1292098`, 11,635 HP). Stunned 28.02s (0 casts post-`02:20.08`, burning 25.0s DW / 15.4s MR / 13.8s BHB). Unlogged 1.0s strangle ticks (proven by PW:Shield absorbing 424 & 396 on Dingyy `03:27.24–03:28.24`) drained **708.0 HP/s** vs ~590–613 HP/s on Mega (`02:40.93` 5,171/7,494 → `02:43.91` +429 Renew = 3,477 → **707.7 HP/s**; `02:46.92` 3,454 → `02:49.93` +341 Regrowth = 1,671 → **708.0 HP/s**), adding ~+2,550 extra damage past 8,904 healing (Swiftmend + Regrowth + 2× PoM + Renew). Chained 6 cocoons in 33s (`02:24.69`–`02:57.54`), killing all 4 melee in 4.16s (`02:52.71–02:56.87`) while raid dealt only 37,641 total Gallows dmg.
- **F26 Chillhowl (48 Parse, 489.6 DPS):** F25 Deepscar Seer (`ts=2522974`, 2.6s) chained into F26 (`ts=2525846`) with 149,293 HP + 286 Fury stacks; WCL strips 100% of Seer dmg. Spent `00:00.00–00:40.33` on Seer (`00:17.88`/`00:29.30` Pummel, `00:32.78` MR #1, `00:35.25` OP, `00:40.78` first Chillhowl Sunder), deleting 24 of 96 swings, 4 of 18 BTs, 1 of 3 OPs, and 2 of 5 Cleaves. True boss pace (`00:40.78–02:43.60` = 122.8s) = **80,105 / 122.8s = 652.3 DPS**, then clipped `02:34.34` DW (9.3s) & `02:37.20` MR #2 (6.4s).
- **F41 Sonya Darkness (53.9s Downtime) & Boss 9 Umbrinoth Prep:** Three Enveloping Shadows phases (`00:41.66–01:04.32`, `01:44.86–02:07.50`, `02:49.23–03:11.91`) produced three cast-free gaps (`00:40.61` RS → `00:54.99` BShout → `01:06.89` Intercept [26.28s]; `01:40.90` → `01:55.18` BShout → `02:09.53` [28.63s]; `02:32.31` → `03:01.88` BShout → `03:18.72` Avatar Sunder), vs Progress Fury Shindig Ww's 99.16% active (738.2 DPS). **Umbrinoth (Boss 9, 7:31–7:50 Demon, Fury #4 spec 1,119.7 med):** Plan 3× DW (`00:05`, `03:10`, `06:20`) + 3–4× MR; equip Wyrmthalak (+13 Fire Res) + Quel'Shalla (+120 Demon AP) + Chained Essence (30% Top-20 for `01:31` Imps & `04:37` Felhunters); pre-pot `-2:00` GFPP + Demon Slaying; spam Berserker Rage into Rain of Chaos (4× damage-taken rage).

</details>

<details>
<summary>Boss Rotational Counts, Trash Breakdown (34 Pulls) & Full Gear/Enchant Roadmap</summary>

#### Boss Rotational Cadence & Uptime Summary (Fury = #2 Barrow DPS Spec, 1,141.1 Avg Med)

| Fight | BShout % | Flurry / Enrage | BT (CPM) | WW (CPM) | HS + Cleave (CPM) | Exec / OP / Sunder | #1 Reference Note |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4 Well** | 89.8% | 79.8 / 0.0% | 18 (8.5) | 13 (6.1) | 37 + 0 (17.4) | 6 / 4 / 2 | #1 Lil Peep 1,825.7 (3 Rends 2,344 / 55% crit; Sapper 2,798) |
| **F10 Khalith** | 76.4%* | 43.7 / 0.0% | 13 (3.5) | 15 (4.0) | 2 + 15 (4.5) | 0 / 6 / **12** | #1 Maerka 1,402.5 (100% BShout while alive; Fury #1 overall) |
| **F18 Amethrax** | **0.0%** | 75.7 / 9.1% | 16 (7.3) | 15 (6.8) | 28 + 0 (12.8) | 7 / 5 / 3 | #1 Davix 1,150.6 (5 Rends + 4 Spearing = 46.6 DPS) |
| **F21 Tangle** | **0.0%** | 87.8 / 59.9% | 19 (7.7) | 16 (6.5) | 11 + 16 (11.0) | 10 / 0 / 3 | #1 Bobin 1,596.4 (Retal 8,635 / 121.4 DPS; Sapper 4,869) |
| **F26 Chillhowl** | 100% | 71.2 / 0.0% | 18 (6.6) | 13 (4.8) | 18 + 5 (8.4) | 10 / 3 / 3 | Live #1 Kharu Worldbreaker 1,317.0 (Lunky 1,237.8) |
| **F34 Del'lynar** | 96.4% | 66.9 / 0.0% | 14 (5.3) | 12 (4.5) | 20 + 0 (7.5) | 6 / 6 / 4 | Live #1 Worstclass 901.4 (Only Blast 896.8: Rend+Spear 28.9 DPS) |
| **F37 Torment** | **0.0%** | 79.6 / 26.9% | 16 (7.2) | 12 (5.4) | 14 + **0** (6.3) | 8 / 2 / **11** | #1 Tarcin 1,325.9 (28 Cleaves 46.2k + 10 WWs 23.2k; Fury #1) |
| **F41 Sonya** | 100% | 64.1 / 8.9% | 24 (5.3) | 16 (3.5) | 31 + 7 (8.3) | 16 / 5 / **8** | #1 Wayners 806.0 (4.9 WW CPM, 84.5% Flurry) |

#### Trash Ability Breakdown (34 Pulls · 29:13 · 967,066 Dmg · 552.0 DPS · #3 Trash)

| Ability | Damage | Share | Casts (CPM) | Hits (Hits/Cast) | Crit % | Top Targets & Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Melee (Auto)** | 296,988 | 30.7% | 1,044 | 880 (333H/306C/235G/6B) | 34.8% | Sentinel (29.5k), Huntress (29.0k), Jailer (19.6k), Frost Elem (19.3k) |
| **Whirlwind (MH+OH)** | 249,199 | 25.8% | 152 (5.2) | 366 MH + 371 OH (2.43/c) | 29.7% | Huntress (34.1k), Frost Elem (31.2k), Sentinel (25.8k), Jailer (17.9k) |
| **Cleave** (`sp=20569`) | 137,447 | 14.2% | 151 (5.2) | 283 (1.87/cast) | 28.6% | Huntress (22.2k), Sentinel (16.5k), Frost Elem (14.3k), Crawler (10.3k) |
| **Bloodthirst** (`sp=23894`) | 106,520 | 11.0% | 161 (5.5) | 146 (11D, 4P) | 30.1% | Huntress (12.0k), Sentinel (12.0k), Jailer (8.8k), Pollutant (7.4k) |
| **Windfury Totem** | 69,776 | 7.2% | — | 145 (4D, 2P) | 31.7% | Sentinel (8.4k), Huntress (7.1k), Oghma (5.8k), Frost Elem (5.7k) |
| **Deep Wound + Shadow Bolt** | 56,795 | 5.9% | — | 616 DW ticks + 139 SB | 16.5% SB | 33,381 Deep Wound (`sp=412613`) + 23,414 Deathbringer SB (`sp=1305398`) |
| **Overpower + HS + Exec** | 50,341 | 5.2% | 31/27/14 | 31 OP / 25 HS / 14 Exec | 87.1% OP | OP 20.5k, HS 16.1k (Ze'flaera/Abom/Oghma), Exec/Util 13.8k; #1 F32 (654.3), F28 (728.8), F35 (715.2); slow F1 (48.5%/380.1) |

#### Phase 1 BiS Gear Targets (n = 180 Barrow Top-20)

Head: **Lionheart Helm** (`item=12640`) or **Thaloruun** (`item=278488`) · Neck: **Locket of Forbidden Love** (`item=279498`, Darlissa) · Chest: **Warplate of Burden** (`item=278452`, fill every bag slot for +10 Str `sp=1307762`!) or Breastplate of Glory · Legs: **Mortal King Legguards** (`item=278486`, Wild King) · Hands: **Great-Horn Gauntlets** (`item=278537`, +27 Beast AP) · OH: **Quel'Shalla** (`item=276786`) · Ring: **Don Julio's Band** (`item=19325`, replaces Magni's Will) · Ranged: **Crystalstring Hornbow** (`item=278666`) / **Bloodseeker** (`item=19107`) once ≥8% gear hit without Blackcrow · Shoulders: **Chromatic Mantle** (`item=18182`) or +5 Nature/Fire Res (`ench=2486` / `ench=2483`).

</details>
