# Dingyy Il — Protection Warrior Barrow Deeps Review

**Verdict:** You posted **five 88–99 boss parses (99 Well, 97 Amethrax, 96 Del'lynar, 93 Tangleclaw, 88 Sonya)**, led tanks across 34 trash pulls (375.2 DPS, 90.21% active), and executed a textbook decoupled `Shield Wall → Berserker Stance → Recklessness → 8× 100%-crit Execute` finisher on Well of Sorrow. Five leaks kept you from dominating solo-tank speed clears: 608 zero-damage Sunders, low Shield Block uptime (2.5 CPM, 6 boss crits + 25 crushes), pressing 15s-CD Reckless Swings twice all night, skipping Execute on 4 bosses, and saving your lone combat potion until 32.7s before the raid ended.

## Priority Fixes

1. **Slash Sunder spam (608 casts → 5–7 CPM) and triple Shield Block (+120–180 DPS & 0 Crits/Crushes):** **Proof:** You fired 249 boss Sunders (11.0 CPM; 17.9 CPM on F37) + 359 trash Sunders (`sp=11597` deals 0 damage—Split `sp=1308463` is Amalgamation Splitter's 2.25 PPM weapon proc!), violating the APL 1.5s Shield Slam Delay Check while parking Shield Block (`sp=2565`) at 2.5 boss / 2.0 trash CPM (44–87s naps on F4/F26/F34) and eating 6 boss crits (up to 3,006), 20 trash crits, and 25 boss crushes. **Fix:** Refresh 5-stack Sunder only at ≤10s (5–7 CPM), push Rage-neutral Shield Block to 7+ boss / 6+ trash CPM (blocks ranged Shoot `sp=1300398`, Glaive `sp=1300342`, & Poisoned Knife `sp=1300347`!), and double Revenge (`sp=11601`, 2 Rage) from 3.2→7.5+ CPM.
2. **Stance-weave `<20%` Execute on ALL 8 bosses—not just half (+120–230 DPS per boss):** **Proof:** Your 99 Well finisher detonated 8 Executes (`sp=20662`, 18,146 dmg / 142.0 DPS), yet you cast **0 Executes** on F18 Amethrax (#1: 25.1k / 229.4 DPS), F26 Chillhowl (#1: 14.1k / 186.2 DPS), F34 Del'lynar (#1: 10.4k), and F37 Torment (#1: 9.3k), sitting in 99.4%–100% Defensive Stance. **Fix:** Pair decoupled 4m Shield Wall (`sp=871`) / Last Stand / Stoneshield at 18–20% HP, dump Rage ≤40, swap to Battle (`sp=2457`) or Berserker (`sp=2458`, w/ Recklessness `sp=1719`), drink Mighty Rage Potion (`sp=17528`), and spam Execute.
3. **Press 15s-CD Reckless Swings and 15m-CD Retaliation (+70–96 DPS + nonstop Rage):** **Proof:** Across 51:55 of combat you cast your 16th-Fury capstone Reckless Swings (`sp=1329555`, +20 Rage / 15s CD) twice (F21 4.34%, F41 4.86%, 0 trash vs. #1s' 2.5–3.5 CPM / 23%–29%) and decoupled 15m Retaliation (`sp=20230`) **0 times** (missing 4–5 windows worth +96.3 DPS on F21 & +70.5 DPS on F37). **Fix:** Keybind Reckless Swings beside Shield Slam (or respec 4/15/32), and run the APL pre-pull `-4s Battle → -1.5s Retaliation → -1s Def` on Well, Tangleclaw, Torment, and Umbrinoth.
4. **Lock in the `-6s` Battle Shout + early Demo Shout / Thunder Clap opener (+raid survival & threat):** **Proof:** You self-cast Battle Shout (`sp=11551`, 3m raid-wide) twice all night—leaving you at 0.0% BShout on F18, F21, and F37—skipped Demo Shout (`sp=11556`, 45s) on F4, F10, F34, and F27 (delayed to `0:44.41` F21, `1:02.56` F26, `1:20.04` F41; ~8% trash), and held TC (`sp=11581`, 30s) to `0:40.83` on F10 while clustering 4 TCs in 21s on F4. **Fix:** Run `-6s Bloodrage → -5s Battle Shout` pre-pull (100% coverage on 7/8 bosses!), open `Shield Slam → Revenge → TC → Demo` in GCDs 1–4, and refresh TC/Demo at ≤6s remaining.
5. **Prevent the F27 140-HP death and keybind ACA Damage Sigmoid (0 deaths & +450 free eHP):** **Proof:** You zoned into F1–F10 wearing an ilvl 1 PvP Insignia (`item=274445`), then clicked Adaptive Combat Assistant's (`item=272437`, 86.1% Top-20) off-GCD Damage Sigmoid (`sp=1291097`, 450 absorb + 0 Rage penalty) only once after F14; on F27 (`0:12.12` death, 0 heals after F26), Shield Wall/Last Stand were on CD, yet at `0:08.43` (3,252 HP) you spent 32+ Rage on `0:09.17` HS + `0:09.21` Shield Slam instead of off-CD Shield Block #2 (~235 HP saved), Damage Sigmoid (450 absorb), or Healing Pot + Healthstone (~2.7–3.4k eHP)—dying by 140 overkill. **Fix:** Lock ACA in Slot 1 from Pull #1, press Damage Sigmoid every boss and trash emergency, pause 10s post-Chillhowl for healer res, and never hardcast 1.0s grenades <60% HP (sets Dodge/Parry/Block to 0%).
6. **Stack Khalith+Arrax (F10) and Ravus+Darlissa (F37) inside Windfury Totem (+500–700 DPS on 2 worst parses):** **Proof:** Prot Warrior is the #1 DPS tank spec on F10 (889.4 #1) and F37 (1,005.4 #1), yet chasing 0-melee Khalith in Berserker Stance with a shield (0 swings, 0% Enrage, trapped 55.8s in unbroken `2:50.24` Gallows → 12 parse) and tanking Ravus outside 30-yd WF Totem on F37 (1 WF proc = 0.44%, 0 Cleaves vs. #1 Dowser War's 50 Cleaves = 43.9k → 59 parse) gutted both fights. **Fix:** Solo-tank stacked bosses inside WF Totem (1T/2H/7D B1–B8, Eg Bert Ret → Holy on Umbrinoth), or if 2-tanking, equip DW/2H DPS weapons whenever taking zero swings and swap immediately to break cocoons.
7. **Stop saving potions until Boss 8—run `-1:45` 5m Slaying pre-pots, Stoneshield, & explosives (+40–80 Boss DPS):** **Proof:** You drank 1 combat potion in 80 minutes (Greater Stoneshield `sp=17540` at `3:59.52` on F41, 32.7s pre-kill), 0 trash pots/Healthstones, 0 Chili (`sp=15852`), 0 R.O.I.D.S. (`sp=10667`), and 0 explosives. **Fix:** Pre-pot `-1:45` 5m Beast Slaying (`item=250955`/`sp=1252559`, +180 AP) on F10/F26 and Demon Slaying (`item=9224`/`sp=11406`, +180 AP) on F37/Umbrinoth so Mighty Rage is up for `<20%`; pre-pot `-1.5s` Stoneshield on other bosses; add Chili, R.O.I.D.S./Lung Juice (`item=8411`), Juju Might (`item=12460`), Minor Force (`item=247755`), and Sapper (`item=10646`) / SAF-T Clever Dynamite (`item=260814`, 0 Eng; skip stun grenades `EV-0088`).
8. **Swap +9 Stamina → Thorium Shield Spike, enchant bare shoulders, & verify +8% Boots (+20–35 Boss DPS):** **Proof:** The Immovable Object (`item=19321`) wore +9 Stam (`ench=1886`) instead of Thorium Shield Spike (`ench=1704`, 100% of #1s, 20–47 hits/boss = 515–1,649 dmg), Thundercrest Pauldrons (`item=278297`) were bare, Gloves/Neck/Wrist wore Agi/Stam over Str, and Sabatons need verification against nerfed +4% Minor Speed (`ench=911`). **Fix:** Apply Thorium Shield Spike (`ench=1704`), Shoulder +5 Res (`ench=2486`/`ench=2483`/`ench=2488`), Gloves +15 Str (`ench=2563`), Neck +5 Str (`ench=856`), Wrist +9 Str (`ench=1885`), and confirm Beneris +8% Speed (`ench=8737`).
9. **Weave critting Forever Rend (`sp=11574`) and learn the 3/16/32 vs. 1/18/32 trade-off (+20–30 Boss DPS):** **Proof:** Classic+ Forever Rend R7 scales with AP and crits (26.5%–34.8% tick crit; #1 Chillhowl got 2,035 dmg / 26.8 DPS at 91.9% uptime) while sitting completely unused in your rotation. **Fix:** Maintain Rend when threat is secure and Shield Slam CD ≥1.5s; keep 3/16/32 (33.9% Top-20) once pressing Reckless Swings, or test 1/18/32 (20.0%, 9/22 #1s, 7-Rage Execute `15-3-5`) once 60%+ Shield Block is automatic.
10. **Stop the 0.25s Deepscar Seer chain-pull on F26 and prep Chained Essence for 9/9 Umbrinoth:** **Proof:** F26 started 0.25s after F25 (`2525.59s→2525.84s`) with Seer alive—stripping 149.3k raid dmg (21.94%) from WCL while Seer buffed Chillhowl 5× with Fury of the Deep Scar (`sp=1300595`, `0:18.81+`). **Fix:** Kill Seer 100% before pulling Chillhowl; for 7:31–8:02 Umbrinoth, equip Chained Essence (`item=10455`, 45% Top-20 for Portal 1 Imps/Portal 3 Felhunters—already dealt 5,358 AoE on F16!) with `-2:00` Greater Fire Prot, Juju Ember, 2× Demon Slaying (`-1:45` & `5:00`), and rotated 4m Shield Wall / 3m Last Stand through Portal 4 (`6:25`).

## What You Nailed

- **Five 88–99 Boss Parses & Elite F4 Closer:** Posted 99 Well (851.2 DPS, `1:50.58` Shield Wall → `1:51.12` Zerk → `1:52.73` Recklessness → 8 Executes / 18.1k → `2:06.63` Last Stand), 97 Amethrax, 96 Del'lynar, 93 Tangleclaw, and 88 Sonya.
- **#1 Tank Trash Pace & Smart Utility:** Led tanks across 34 pulls (657.4k / 375.2 DPS vs. Eg Bert 589.5k; 90.21% active, 545.2k / 35.83% dmg soaked, 207 Cleaves, 191 Shield Slams, 136 Revenges, 67 TCs), landed 4 Shield Bash (`sp=1672`) kicks, and dispelled Bloodlust (`sp=1299956`), Regrowth (`sp=1300581`), & 2× Renew (`sp=1300352`) via Shield Slam (`sp=23925`).
- **BiS T1 Mix, Meta Spec & Weapon Stack:** Ran exact #1 3/16/32 (Enrage Deep Prot 98.9% Top-20), paired 2P DPS T1 Haste (`sp=1300968`) + 2P Tank T1 Def (`sp=1300970`), and stacked Crusader (`ench=1900`) + Elemental Sharpening Stone (`item=18262`) with Windfury (46.2k boss / 47.6k trash; dodged post-nerf Shadow Oil).
- **A+ Passive Prep & 98%–100% Sunder Uptime:** Held 98.1%–100.0% Sunder across all 8 bosses plus ~100% Titans (`sp=17626`), Phalanx (`sp=1250920`), Mongoose (`sp=17538`), Gift of Arthas (`sp=11371`), Juju Power (`sp=16323`), Firewater (`sp=17038`, expired 78.2s into F41), and Rumsey (`sp=25804`, missed F26).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | Well of Sorrow | 2:08 | **851.2** | 99 | 1,029.9 | ~98% | 100%-crit 8-Execute finisher; 1 crit (3k), 7 crushes; 0 Demo |
| **F10** | Khalith | 3:46 | **180.5** | 12 | 889.4 | 55.3% | 0 swings on Khalith (91.4% Zerk w/ shield); 55.8s cocooned |
| **F18** | Amethrax | 2:11 | **395.3** | 97 | 709.4 | ~95% | Clean 50% block; 0% BShout; 0 Executes; 1 crit, 3 crushes |
| **F21** | Elder Tangleclaw | 2:28 | **491.5** | 93 | 1,053.2 | ~96% | 6 Executes, sole ACA cast; 36 Sunders; 0% BShout; 1 Demo |
| **F26** | Chillhowl | 2:44 | **247.2** | 66 | 812.4 | 81.3% | 0.25s Seer chain-pull (149k stripped); 87s SB nap; 0 Executes |
| **F34** | Del'lynar Songwood | 2:39 | **272.3** | 96 | 488.3 | 75.7% | 68.15s to 1st SB (7.1%); 0 Demo; 0 Executes; 0 crits/crushes |
| **F37** | Torment of Sayaad | 2:14 | **311.6** | 59 | 1,005.4 | ~97% | Out of WF range (1 proc), 0 Cleaves, 40 Sunders, 0% BShout |
| **F41** | Sonya Darkhallow | 4:32 | **251.2** | 88 | 485.7 | 73.1% | 2 crits (5.3k), 5 crushes; 44 Sunders; lone Pot at `3:59.52` |
| **BOSS** | **All 8 Bosses** | **22:42** | **343.7** | **76** | — | **81.7%** | **300.6 DTPS (53.3% mit); 6 crits, 25 crushes; 249 Sunders** |
| **TRASH** | **All 34 Pulls** | **29:13** | **375.2** | — | — | **90.2%** | **#1 Tank (657.4k), 59.7% mit (20 crits); F27 death `@0:12.12`** |

## Opener & Prep Checklist

**Sim APL Opener (`warrior/protection/default.apl.json`):** `-1:45` 5m Beast/Demon Slaying pre-pot (or `-1.5s` Stoneshield) → `-6.0s` **Bloodrage** (`sp=2687`, zero combat pull on Forever!) → `-5.0s` **Battle Shout** (`sp=11551`, 3m raid-wide) → `-4.0s` **Battle Stance** (`sp=2457`) → `-1.5s` **Retaliation** (`sp=20230`, 15m decoupled CD) → `-1.0s` **Defensive Stance** (`sp=71`) → `0:00.0` **Charge** (`sp=11578`) + off-GCD **Shield Block** (`sp=2565`) before Swing #1 → GCD 1–4: **Shield Slam** (`sp=23925`) → **Revenge** (`sp=11601`) → **Thunder Clap** (`sp=11581`) → **Demo Shout** (`sp=11556`) + off-GCD **Damage Sigmoid** (`sp=1291097`) / **Reckless Swings** (`sp=1329555`). **Opener Grade: C-.**

| Pull Timer | Wowsims APL Action | Dingyy Il Log Receipts (`GDajkbXBRAv4wfgd`) | Grade |
| :---: | :--- | :--- | :---: |
| **`-1:45` / `-1.5s`** | Pre-pot Slaying (`sp=11406`/`sp=1252559`) or Stoneshield (`sp=17540`) | 0 pre-pots across 8 bosses; lone Stoneshield at `3:59.52` on F41 | F |
| **`-6.0s → -5.0s`** | Bloodrage → raid-wide 3m Battle Shout (`sp=11551`) | 0 self-casts on 7/8 bosses (1 `@1:11.79` F26); 0% BShout F18/F21/F37 | D- |
| **`-4.0s → -1.0s`** | Battle Stance → decoupled 15m Retaliation (`sp=20230`) → Def | 0 Retaliation casts in 80 minutes (4–5 windows skipped) | F |
| **`0:00.0`** | Charge + off-GCD Shield Block (`sp=2565`) pre-Swing #1 | `68.15s` delay on F34; `3.43s` (9 hits) on fatal F27; 0 on F10 | D |
| **`0:00–0:06`** | Shield Slam → Revenge → TC → Demo + ACA / Reckless Swings | Demo delayed `0:44–1:20` (0 on F4/F10/F34/F27); ACA 1×; Reckless 2× | C- |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Shield & Weapon** | Amalgamation Splitter (`item=280207`, Crusader+Crit Stone); Immovable Object (`item=19321`, +9 Stam `ench=1886`) | Weapon 100% BiS (keep Elemental Stone `ench=2506`, skip Shadow Oil). Swap Shield → **Thorium Shield Spike** (`item=12645`, `ench=1704`, 100% #1s; pure EH alt Excellent Stam `ench=7663` +12) |
| **Armor Enchants** | Naked Thundercrest (`item=278297`); Gloves +10 Agi (`ench=8206`); Neck +5 Agi; Wrist +9 Stam; Boots Minor Speed; Head/Legs +100 HP (`ench=1503`); Chest Wild Leather (`ench=8719`); Back +5 Agi (`ench=7667`) | Shoulders **+5 Res** (`ench=2486`/`ench=2483`/`ench=2488`), Gloves **+15 Str** (`ench=2563`, or `ench=8719`), Neck **+5 Str** (`ench=856`), Wrist **+9 Str** (`ench=1885`, def +9 Def `ench=8214`), Boots verify **+8% Speed** (`ench=8737` Beneris, not nerfed +4% `ench=911`!). Head/Legs speed alt: +8 Str (`ench=1506`)/+1% Haste (`ench=2543`), hunt Mortal King Legguards (`item=278486`) |
| **Trinkets** | F1–F10 PvP Insignia (`item=274445`) → F14–F41 ACA (`item=272437`) + Royal Seal (`item=18466`); F16 Chained Essence (`item=10455`) | Lock **ACA** (86.1% Top-20) Slot 1 from Pull #1 + **Royal Seal** (51.1%, +30 BV = +60 Shield Slam); farm **Wyrmthalak** (`item=22321`, 23.9%, +13 FR) / DMC: Maelstrom for farm bosses; swap **Chained Essence** (45% Umbrinoth!) on big trash + Boss 9 |
| **Active Consumables** | 100% Titans/Phalanx/Mongoose/Arthas/Juju Power/Firewater/Rumsey; 1 Pot all raid | Farm alt Flask **Natural Precision** (`item=274275`/`sp=1293742`, +30 Sta/+2% Exp). Add `-1:45` **Beast/Demon Slaying** (`item=250955`/`item=9224`), `-1.5s` **Stoneshield** (`sp=17540`), `<20%` **Mighty Rage** (`sp=17528`), **Major Healing + Healthstone** (Cat 4 / Cat 1153 separate), **Chili** (`item=12217`/`sp=15852` + Well Fed `sp=1248422`/`sp=1248406`, not XP `sp=1243969`), **R.O.I.D.S.** (`item=8410`)/Lung Juice (`item=8411`), **Juju Might** (`item=12460`), **Minor Force** (`item=247755`), **Sapper/SAF-T Dynamite** (`item=10646`/`item=260814`), Umbrinoth **GFPP + Juju Ember** |

## Deep-Dive Forensic Receipts

<details>
<summary>Trash F27 Death Forensics (`0:12.12`, Vor'danaar Huntress Pack — 10,419 HP, 140 Overkill, 0 Heals)</summary>

Pull began `2717.77s` (28.33s after F26 ended `2689.44s`; Jet Lagg died `2:37.53`). Total incoming: 26 attacks, 22 landed (4 avoided), 10,419 HP + 140 overkill = 10,559 post-mitigation (64.05% mitigated), 0 heals received. Shield Wall (`2:12.93`, 71.1s prior) and Last Stand (`2:40.83`, 43.2s prior) were legitimately on CD.

| Enemy & Ability | Atks | Landed (Avoid) | Post-Mit Dmg | Share | Avg Hit |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Vor'danaar Sentry** — Shoot (`sp=1300398`) | 10 | 9 (1 `@0:06.28`) | 4,230 (+140 ok) | 40.6% | 485.6 (383 blk vs ~498) |
| **Vor'danaar Huntress** — Melee (`sp=1`) | 10 | 7 (3 `@0:04.55`/`0:05.73`/`0:08.76`) | 3,103 | 29.8% | 443.3 (359–511) |
| **Vor'danaar Huntress** — Glaive (`sp=1300342`) | 5 | 5 (0) | 2,653 | 25.5% | 530.6 (457 blk vs 565–597) |
| **Vor'danaar Priestess** — Melee (`sp=1`) | 1 | 1 (0) | 433 | 4.2% | 433.0 |

**0.01s Reconstruction:** `0:00.00–0:03.14` (10,419→5,967 HP / 57.3%): ate 9 hits (`0:01.69` 460 Glaive + 496 Shoot, `0:01.76` 487 Melee, `0:02.10` 498 Shoot, `0:02.98–0:03.14` 5-hit burst 511/433/574/497/496) while pressing `0:01.05` Revenge & `0:02.77` Shield Slam (0 SB/TC/Demo). `0:03.43`: SB #1 (`sp=2565`) blocked `0:04.38` Shoot (383, 953 mit, saved 115 HP) & `0:06.75` Glaive (457, 1,079 mit, saved 117 HP; proved ranged attacks roll Block, trigger Shield Spec `sp=1310318` +5 Rage, and open Revenge); cast `0:04.33` Sunder, `0:05.73` Taunt, `0:06.08` Sunder, `0:07.70` Revenge. `0:08.43` (3,252 HP / 31.2%): SB came off 5.0s CD with full Rage (`0:08.76` Master of Defense `sp=23602`, `0:09.19` Unbridled Wrath), yet spent 32+ Rage on `0:09.17` HS (`sp=11567`) + `0:09.21` Shield Slam (`sp=23925`). `0:09.44–0:12.12`: 597 Glaive (`0:09.44`), 498 Shoot (`0:09.59`), 377 Melee (`0:10.16`), 565 Glaive (`0:10.35`), `0:10.71` Concussion Blow, 496 Shoot (`0:10.86`), 359 Melee (`0:11.49`), lethal `0:12.11` Shoot (360 + 140 overkill). Four off-CD saves individually erased the 140 overkill: (1) `0:08.43` SB #2 (~230–240 HP); (2) ACA Damage Sigmoid (off CD 340s since F21 → 450 absorb = 3.2× overkill, 0 Rage loss); (3) Major Healing Pot (1,050–1,750) / Stoneshield + Major Healthstone (1,200+ → ~2,700–3,400 eHP); (4) Opening TC + Demo (59.4% of dmg was Huntress/Priestess).

</details>

<details>
<summary>Boss Mitigation, Stance Split, Debuff Uptimes & APL Cast Ratios</summary>

#### Mitigation & Incoming Melee Table (All 8 Bosses + Trash)

| Fight | DTPS (Total) | Mit % | Swings | Avoid % (M/D/P) | Blocks (%) | Crits (%) | Crushes (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F4** Well | 682.8 (87.2k) | ~53% | 67 (52/15) | 16.4% (3/8/0) | 20 (29.9%) | **1** (1.5%, 3,006) | **7** (10.4%, 1,497) |
| **F10** Khalith | 67.7 (15.3k*) | 9.4% | 0 | — | 0 | 0 | 0 |
| **F18** Amethrax | 253.4 (33.3k) | ~58% | 26 | 30.8% (2/5/1) | 13 (50.0%) | **1** (3.8%, 1,931) | **3** (11.5%, 1,613) |
| **F21** Tangleclaw | 686.0 (101.7k†) | ~57% | 75 | 33.3% (3/15/7) | 23 (30.7%) | **1** (1.3%, 2,007) | **5** (6.7%, 1,521) |
| **F26** Chillhowl | 290.4 (47.5k) | ~52% | 38 | 18.4% (2/4/1) | 9 (23.7%) | 0 | **1** (2.6%, 1,556) |
| **F34** Del'lynar | 209.4 (33.4k) | ~56% | 44 | 40.9% (2/9/7) | 7 (15.9%) | 0 | 0 |
| **F37** Torment | 385.2 (51.6k) | ~54% | 55 (Ravus) | 25.5% (1/9/4) | 21 (38.2%) | **1** (1.8%, 1,146) | **4** (7.3%, 991) |
| **F41** Sonya | 325.4 (88.6k) | ~52% | 49 (40/9) | 36.7% (5/9/4) | 14 (28.6%) | **2** (4.1%, 5,301) | **5** (10.2%, 2+3 Av) |
| **ALL BOSSES** | **300.6 (409.6k)** | **53.3%** | **354** | **28.0% (18/59/22)** | **107 (30.2%)** | **6 (1.7%)** | **25 (7.1%)** |
| **ALL TRASH** | **311.2 (545.2k)** | **59.7%** | **1,006** | **29.5% (80/120/97)** | **189 (18.8%)** | **20 (2.0%, 20.5k)** | **0 (0.0%)** |

*\*F10 all Ruinous Blight. †F21 raw table includes env/totems (355.3 boss-table DTPS). Note: Anticipation 2/5 sits below 440 Def—don't gut threat gear for 440 Def (-9% DPS/TPS for -4.5% DTPS); Shield Block (+75% Block, 2 charges, 5s CD, 7s dur, Shield Spec 5/5 `sp=12298`) pushes crits/crushes off the 102.4% table.*

#### Stance, Shield Block, Sunder & Raid Debuff Uptimes

| Fight | Stance (Def/Bat/Zerk) | SB (CPM / Up) | Sunder (CPM / Up) | Demo % | TC % | BShout % | Execute (Dmg) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F4** Well | 87 / 0 / 13% | 8 (3.8 / 33.4%) | 23 (10.8 / 98.1%) | **0.0%** (0) | 72.5% (8) | 89.8% (0) | **8** (18,146) |
| **F10** Khalith | **8.6** / 0 / **91.4%** | **0** (0%) | 17 (4.5 / 99.4%) | **0.0%** (0) | **13.3%** (1) | **58.0%** (0) | 1 (1,032) |
| **F18** Amethrax | 100 / 0 / 0% | 8 (3.7 / 28.5%) | 29 (13.2 / 98.2%) | 79.4% (3) | 80.9% (4) | **0.0%** (0) | **0** |
| **F21** Tangleclaw | 92.2 / 0 / 7.8% | 8 (3.2 / 25.0%) | 36 (14.6 / 98.6%) | **30.4%** (1) | 76.0% (6) | **0.0%** (0) | **6** (8,108) |
| **F26** Chillhowl | 99.4 / 0.6 / 0% | 6 (2.2 / 16.4%) | 31 (11.4 / 100%) | **58.2%** (3) | 63.1% (4) | **56.1%** (1) | **0** |
| **F34** Del'lynar | 100 / 0 / 0% | **2** (0.8 / **7.1%**) | 29 (10.9 / 99.5%) | **0.0%** (0) | **37.6%** (2) | 96.4% (0) | **0** |
| **F37** Torment | 100 / 0 / 0% | 12 (5.4 / 46.1%) | **40 (17.9** / 98.1%) | 65.9% (2) | **51.4%** (5) | **0.0%** (0) | **0** |
| **F41** Sonya | 95.8 / 0 / 4.2% | 13 (2.9 / 28.1%) | **44** (9.7 / 99.2%) | **44.9%** (4) | 68.8% (10) | 100.0% (0) | 3 (4,682) |
| **TRASH (34)** | Mostly Def (13 Chg) | **58** (2.0 / 13.6%) | **359** (12.3) | **~8%** (11) | 67 casts | **53.0%** (1) | **0** |

#### APL Cast Ratio Comparison (Bosses 22.7m · Trash 29.2m · P1 Trainer Ranks Verified)

| Ability | Boss Casts (CPM) | Trash Casts (CPM) | #1 Boss CPM | APL Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Sunder Armor** (`sp=11597`) | **249 (11.0)** | **359 (12.3)** | 4.3–7.9 | 0 dmg; 2×–3× over-cast (~1,080+ Rage & 180s GCDs wasted) |
| **Shield Slam** (`sp=23925`) | 136 (6.0) | 191 (6.5) | 7.0–9.2 (max 10) | Delayed 2–3s by Sunder breaking 1.5s Delay Check |
| **Revenge** (`sp=11601`) | 73 (3.2) | 136 (4.7) | 6.5–9.5 (max 12) | Under-cast ~50% (2 Rage w/ Focused Rage); starved by low SB |
| **Shield Block** (`sp=2565`) | 57 (2.5) | 58 (2.0) | 6.9–10.2 | Must triple (9.3 Well, 8.1 Khalith, 7.7 Ameth, 9.2 Tangle, 8.7 Chill, 10.2 Torm, 6.9 Sonya) |
| **Heroic Strike** (`sp=11567`) | 214 (9.4) | 115 (3.9) | 8–18 (excess) | True cost ~20–28 Rage (suppresses MH white); queue >30–35 Rage |
| **Cleave** (`sp=20569`) | 51 (2.2; 0 F37) | 207 (7.1) | 19.0 F10 / 26.9 F37 | Unlocked when stacking Khalith+Arrax & Ravus+Darlissa |
| **Execute** (`sp=20662`) | 18 (4 bosses) | 0 | 4–12 every boss | Missing on F18/F26/F34/F37 (16–20% of #1 total boss DPS) |
| **Reckless Swings** (`sp=1329555`) | **2 all night** | **0** | 2.5–3.5 (23–29%) | Buff `sp=1337215` (+20 Rage / 15s CD); Gillas pressed 10× Wild King |

</details>

<details>
<summary>F10 Khalith Collapse Forensics & 1-Tank Speedrun Comparison vs. #1 Prot Warriors & Progress (49:44)</summary>

**F10 Khalith Collapse:** Khalith (308.4k HP) has 0 melee swings and spams Fixate (`sp=1308207`, 21 casts) + Coiled Gallows (`sp=1308194`, 11,635 HP, 396–590 HP/s `sp=1292098` → `sp=0`); Broodweaver Arrax (463.1k HP, 108 swings + 15 Dreadful Pierce `sp=1292327`) is the sole melee boss. Eg Bert solo-tanked Arrax (102 swings, 78,532 melee, 11 crushes, 85.85% dmg) while Dingyy chased Khalith (76.30% Khalith, 18.40% Arrax, 5.31% / 2,165 Gallows) in 91.42% Zerk with 1H+shield (51 white swings avg 265.8, 10 Hamstrings avg 49.5, 0% Enrage `sp=12880`). Past `2:20`, Gallows chained every ~6.1s: Vro `2:24.69` (dies `2:52.71`), Mass `2:30.78` (`2:56.81`), Claude `2:36.85` (`2:56.87`), Mega `2:42.94` (`2:53.97`), **Dingyy `2:50.24`** (2nd cocoon after earlier PvP Trinket `sp=438273` — remained unbroken 55.8s until `3:46.0`; lines 4530/4537 show Maes Tro PW:S absorbing 424 `@3:27.24` & 396 `@3:28.24` from `sp=1292098`), Eg Bert `2:57.54` (dies `3:21.93` → Arrax kills Dis `3:25.56`, Maes `3:29.56`, Jet `3:37.51`; Syntak finishes).

#### Side-by-Side: 2-Tank Comp vs. #1 Solo-Tank Prot Warriors & Progress (`49:44` Sonya / `1:04:00` 9/9)

10/10 Top-10 clears run **1T/2H/7D through Sonya**, flexing a hybrid to 3rd Healer (**1T/3H/6D**) on Boss 9 **Umbrinoth**. Single-boss combined DTPS was only 491 (Amethrax, 50–58% healer overheal), 590 (Chillhowl), 364 (Del'lynar), and 652 (Sonya)—less than Dingyy's solo 683 DTPS on Well! Optimal roster: Dingyy solo-tanks all 9 bosses while Eg Bert flexes Ret B1–B8 → Holy + Fire Res Aura on Umbrinoth (cutting timers 15–25%, deleting F10's `2:20+` cascade and F34's Wall #2).

| Boss | Dingyy (DPS/DTPS) | Eg Bert (DPS/DTPS) | #1 Prot Warrior Solo-Tank Benchmark | Progress (`49:44`, 1T Visp + 7D) |
| :--- | :---: | :---: | :--- | :--- |
| **F4** Well | 851.2 / 682.8 | 412.0 / 274.0 (83 Tears) | Tj Swedog 1,029.9 (`1:50`): solo stacked + Cleave/Sapper/Spike | `1:59` solo Boss + Tears |
| **F10** Khalith | 180.5 / 67.7 | 297.2 / 483.7 (102 Arrax) | Tj Swedog 889.4 (`1:44`): solo Arrax on Khalith, 33 Cleaves (300.4 DPS) | `1:53` (0 deaths, 1 Gallows) |
| **F18** Amethrax | 395.3 / 253.4 | 288.7 / 238.1 (19 swg) | 세홍 세홍 709.4 (`1:49`): solo + 12 Executes (25.1k) | `1:49` solo |
| **F21** Tangleclaw | 491.5 / 686.0 | 436.5 / 164.6 (196 Rumb) | Gillas Vibes 1,053.2 (`1:24`): solo + Retaliation (`sp=20240`, 8.1k / 96.3 DPS) | `1:30` solo Boss + Rumblers |
| **F26** Chillhowl | 247.2 / 290.4 | 171.9 / 299.5 (38 swg) | Gillas Vibes 812.4 (`1:15`): clean solo (71.4% SB), 6 Executes (14.1k) | `1:18` clean (0 Seers, 7 Rime Slams) |
| **F34** Del'lynar | 272.3 / 209.4 | 194.5 / 154.5 (21 swg) | Shunar 488.3 / Baldur 466.6 (`2:46`): 30.4% Zerk, 10 Executes (10.4k) | `1:54` solo (skipped Wall #2, 53 swg) |
| **F37** Torment | 311.6 / 385.2 | 371.9 / 375.1 | Dowser War 1,005.4 (`1:51`, exact gear/spec): stacked, 50 Cleaves (43.9k) + Retal (7.9k) | `1:35` stacked (routed 6th) |
| **F41** Sonya | 251.2 / 325.4 | 196.2 / 326.5 (26 swg) | Tj Swedog 485.7 (`3:28`): solo (60.0% SB, 7 Reckless Swings ~28%) | `3:43` solo (53 swg, 6 Kicks w/ Grounding) |

</details>
