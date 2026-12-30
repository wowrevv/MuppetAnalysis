# Dingyy Il — Protection Warrior Hyjal Summit Review

**Verdict:** You posted **four 99 parses (91.1 avg, 449.7 Boss DPS)**, beat #1 World Wild King Prot Warrior Gillas Vibes on Shield Slam DPS (140.8 vs. 132.6), finished #2 in raid interrupts (5/5 Starfall Shield Bashes + 1 Renew dispel), and cleanly re-potted 4 elixirs mid-combat after double deaths. Four fixable habits cost you #1 contention and 3 deaths: **macro-locking 15s Reckless Swings to 60s Bloodrage** (14 exact 0.00s pairs), 32.9% Shield Block uptime allowing **18 boss melee crits (4.89%)**, 252 zero-damage boss Sunders (39 cast with Shield Slam ready + a 4-Sunder F41 opener), and holding 3m Last Stand / 4m -60% Shield Wall through two Breath of Decay deaths on Nythus (plus hardcasting a 1.0s grenade at 5,529 HP on Council).

## Priority Fixes

1. **Bind 3m Last Stand & 4m -60% Shield Wall directly to Nythus's 3.00s Breath of Decay (eliminates 2/3 deaths):** **Proof:** On F44 Nythus, Breath of Decay (`sp=1315237`, 6,431 unblockable Nature) telegraphed for 3.00s at `00:32.60→00:35.60` and `01:58.90→02:01.90`—you pressed Shield Block (`00:35.55`, 0% effect on Nature spells!) before Death #2 (`00:36.20`, KB Brambles 1,076+1,306) and cast Revenge/HS before Death #3 (`02:02.01`, KB Rootbound Agony 241+8 overkill!) while Last Stand (`sp=12975`, ready pre-pull) and Shield Wall (`sp=871`, ready `00:11.50`) sat unused until `02:58.34`/`03:17.08`. **Fix:** Press off-GCD Last Stand (+2.6–3.2k HP) on danger Breath #1, -60% Shield Wall (cuts Breath to 2,572) on Breath #2, pop Damage Sigmoid (`sp=1291097`), sidestep Crushing Brambles (`sp=1271000`) after tick #1, stop locking Cat 4 with Stoneshield (`01:42.57`) before Nature breaths, and keep Rumsey Rum (`sp=25804`, +150 HP) up through F46.
2. **Never drop Shield Block or hardcast a 1.0s grenade below 60% HP (eliminates F43 Council death):** **Proof:** On F43 (`03:26.87`, KB Baelin melee 1,714+2,013), Greater Stoneshield (`sp=17540`) sat expired for 92s (`~01:54.5`), Shield Block (`sp=2565`) went unpressed for 12.70s (`03:14.18`→death), and you hardcast a 1.0s Thorium Grenade (`sp=19769`, `03:24.03→03:25.03`) at 5,529 HP—dropping Dodge/Parry/Block to 0% right into Maul (4,514) + melee (3,727) while stun grenades deal 0 dmg to stun-immune bosses (`EV-0088`). **Fix:** Refresh Greater Stoneshield at `01:55` (Armor never starves Rage in Forever), roll off-GCD Shield Block every 5s, and swap boss stun grenades for off-GCD Goblin Sapper (`sp=13241`) or safe-HP Dense/SAF-T Dynamite.
3. **Un-macro 15s Reckless Swings from 60s Bloodrage (+45–60 Boss DPS):** **Proof:** 14 exact 0.00s in-combat pairs (F1 `01:30.25`, F46 `01:02.95`/`02:04.26`/`03:15.51`, etc.) + 10 pre-pull pairs throttled Reckless Swings (`sp=1329555`) to 0.70 boss CPM (0 in-combat on 4:12 F43; 3 on F46 vs. #1 Gillas's 10 / 3.1 CPM) and burned its 8s buff at -7.78s pre-pull on F36. **Fix:** Put standalone Bloodrage (`sp=2687`) at -6.0s and give Reckless Swings its own key (2.5–3.5 CPM) to fuel 15+ CPM Heroic Strikes and erase rage droughts (F7 `00:54.14–01:02.65`, F20 `00:09.48–00:18.59`).
4. **Double Shield Block uptime (32.9% → 60%+) to erase your 4.89% boss melee crit rate (+30–40 DPS + huge EHP):** **Proof:** At 4.09 boss CPM (32.9% uptime vs. #1's 58.2–66.1%), you ate 18 boss melee crits (F14 14.8% = 4/27, F24 7.5% = 3/40, F43 5.2% = 5/97, F44 5.6%, F41 3.1k crit), averaged 5.97s to pull SB (`00:11.49` F30, `00:08.69` F24), and starved Revenge (`sp=11601`, 2.5 vs. 4.0 CPM on F46). **Fix:** Pair off-GCD Shield Block with Charge (`sp=1240289`) at 0.0s and roll it at 6.5–7.5+ CPM—including F27 Tracker Stillwind, where Forever's ranged-block mechanic lets Shield Block block physical shots for free Shield Spec Rage and Revenge procs!
5. **Stop spamming zero-damage Sunder Armor & obey the `SS CD ≥ 1.5s` Delay Check (+40–65 Boss DPS):** **Proof:** Forever has no Devastate (Split `sp=1308463` ticks come from Amalgamation Splitter), yet Sunder Armor (`sp=11597`) was your #1 cast (252 boss / 435 total, 152 past stack 5, 36 on F43, 25 on F46 vs. #1's 14), including 39 cast with Shield Slam (`sp=23925`) ALREADY ready (9 F24, 6 F44, 5 F41) and a Grade F 4× Sunder F41 opener (`00:11.26` first SS → `00:13.15` Taunt!). **Fix:** Open `SS → Rev → Sunder`, never cast Sunder when `SS CD < 1.5s` or after 5 stacks over Rev/RS/TC/DS/Rend, and never Sunder inside Execute (F46 `03:31.50`).
6. **Pre-cast raid-wide 3m Battle Shout at -5s, pre-pop 15m Retaliation & hold bosses inside 30 yd of Windfury (+55–140 Boss DPS + raid AP):** **Proof:** You cast Battle Shout (`sp=11551`, raid-wide 20–30 yd, 3m) only once on bosses (F44 `02:40.51`), leaving the raid at 0% on 6 bosses (F1, F7, F14, F27, F30, F41), cast 0 independent 15m Retaliations (`sp=20230`, +55.5 DPS on #1 F1 Bandalar!), and got only 3 Windfury hits (`sp=10612`, 5.9 vs. #1's 153.2 DPS) on F1. **Fix:** Pre-shout at -5.0s, pre-pop `Battle → Retaliation (-1.5s) → Def (-1.0s)` on melee/add bosses (F1, F14, F30, F43), and keep bosses within 30 yd of raid-wide Windfury Totem.
7. **Fix 45s Demo Shout (46.3% → 90%+), critting Rend (26.2% → 80%+) & Thunder Clap (62.6% → 80%+) (+15–25 DPS + EHP):** **Proof:** Demoralizing Shout (`sp=11556`) lasts 45.0s in Forever, yet waited until `01:05.06` (F36), `01:16.59` (F44), and `01:21.86` (F46) for cast #1 (2.4% F24, 30.3% F14/F46, 1 cast in 19.5m of trash!), critting Rend (`sp=11574`) sat at 45.0% on F46 vs. #1's 82.1% (-10 DPS), and Def-Stance Thunder Clap (`sp=11581`) sagged to 40.7% F7 / 66.0% F46. **Fix:** Apply TC + DS in the opener (refresh DS every ~40s) and keep Rend rolling whenever Delay Check passes.
8. **Hold 3m Elune's Light for boss openers, press Damage Sigmoid & commit to Execute + Cleave (+50–80 Boss DPS):** **Proof:** Burning Elune's Light (`sp=1259799`) on pre-boss trash (F5, F13, F19, F22, F40) locked out 5 boss openers, forgetting a ready Elune on F46 until `02:18.69` lost a 2nd racial in Execute, off-GCD Damage Sigmoid (`sp=1291097`, absorbs never starve Rage!) was skipped on 7/13 bosses, F46 had 0 Mighty Rage Potions (`sp=17528`) vs. #1's 2 and bailed from Execute 8.6s early (9 vs. 21 casts, -73.9 DPS; plus 4× stance-dancing on F9 `01:54.78–02:00.88`), and F1 had 7 Cleaves vs. #1's 14 (-118.4 DPS w/ TC). **Fix:** Hold Elune inside 2.5m of bosses (fire `00:00` on 3m+ fights), pop Sigmoid every boss, commit to <20% Execute with `SW + Bloodrage + Mighty Rage`, and dump Cleave (`sp=20569`) + 6s TC on ≥2 targets.
9. **Enchant bare Thundercrest Pauldrons, swap Seal of the Dawn on Undead & keep Rumsey/Chili/Zanza up through F46 (+25–40 Boss DPS):** **Proof:** ilvl 70 Thundercrest Pauldrons (`item=278297`) and Crystalstring Hornbow (`item=278666`) were bare all night; 0 gear swaps missed Seal of the Dawn (`item=13209`, +78 AP, 65%/55% Top-20 on F36/F41) and Heart of Wyrmthalak (`item=22321`); Rumsey Rum (`sp=25804`) died after F36 (0% F41–F46!), Well Fed (`sp=1248406`) dropped on F41, and you had 0 Dragonbreath Chili (`sp=15851`, +10.2 DPS F1), 0 Zanza (R.O.I.D.S. `sp=10667` / Lung Juice `sp=10668`), and 0 Elixir of Minor Force (`sp=1245249`). **Fix:** Enchant Shoulders +5 NR (`ench=2486`) & Bow Sniper Scope (`ench=664`), swap Seal of the Dawn on F36/F41, keep Rumsey/Well Fed (+20 Str `sp=1248422` farm, +20 Stam F43/F44) + Chili + Zanza + 5m Beast Slaying (`sp=1252559`) pre-pots rolling, and shift Neck/Wrist/Hands/Head/Legs to Strength enchants once at 60%+ SB.
10. **Eliminate zero-participation trash pulls & late openers (preventing loose-mob raid deaths):** **Proof:** You logged 0.0% active on F15, F33 (Jet Lagg died to melee at `00:05.43`!), and F35 (drank Firewater at `00:02.75`, 0 attacks), arrived late on F16 (13.23s, 1 cast), F26 (5.43s), and F19 (3.66s, Shakin Bacøn died at `00:12.08`!), and cast more trash Sunders (183) than Cleaves (148) or Shield Slams (131). **Fix:** Engage every pack instantly with Vanguard Def-Stance Charge (`sp=1240289`), press `TC + Demo + Cleave`, and drink elixirs out of combat.

## What You Nailed

- **Four 99 Parses (91.1 Avg) & World-Beating Shield Slam:** Posted 99s on Bandalar (668.7), Sylvestris (619.9), Gloomlurker (652.8), and Wild King (520.0)—beating #1 World Gillas Vibes on Wild King Shield Slam DPS (140.8 vs. 132.6, 34.6% crit) and matching #1 Blue Shout Execute DPS on Bandalar (157.8 vs. 160.7).
- **Decoupled Burst Combos & Wild King Threat Recovery:** Executed clean `Shield Wall + Zerker + Recklessness + Execute` windows (F1 11 Executes @ 80% crit, F24 5 @ 100%, F46 9 @ 88.9%) and an 8s threat-drop save on F46 (`02:55.78` Taunt → Challenging Shout → Battle → Mocking Blow → Def → `03:03.79` Taunt).
- **#2 in Raid Interrupts + Offensive Dispel:** Stopped 5/5 Priestess Starfalls (`sp=1300354`) with Shield Bash (`sp=1672`) across F17/F18/F22/F25/F37 and dispelled Renew (`sp=1289450`) on F22 with Shield Slam.
- **Elite Baseline Prep & Mid-Combat Re-Elixiring:** 0 cancelled casts, 11/13 pre-pull Bloodrages, 100% Flask of the Titans (`sp=17626`), verified Elemental Sharpening Stone + Crusader (`ench=1900`) + Thorium Shield Spike (`ench=1704`) + +8% Speed Boots (`ench=8737`) + 2P Tank / 2P DPS T1 (`sp=1300970`/`sp=1300968`), and instant 4-elixir re-potting after both F44 battle rezzes (`00:46.13–00:50.03`, `02:12.96–02:16.84`).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **668.7** | 99 | 964.9 | 99.3% | Elite Execute (157.8); 0% BShout, 3 WF hits, 0 Retal, half #1 Cleaves |
| **F7** | Ancient of Decay | 1:13.7 | **447.2** | 96 | 801.0 | 97.9% | 8.52s rage drought (`00:54.14`); 0% BShout; Elune on CD from F5 |
| **F9** | Time-Lost Battalion | 2:29.3 | **434.5** | 98 | 628.8 | 99.5% | 26 Sunders (3 w/ SS rdy); 4× stance-dance (`01:54–02:01`); 1st DS `00:49.77` |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **619.9** | 99 | 849.1 | 99.1% | 11 Executes; ate **14.8% melee crits** (4/27) w/ 35.6% SB & 30.3% DS |
| **F20** | Priestess of the Eclipse | 1:35.7 | **384.1** | 94 | 807.1 | 99.1% | Two 9s+ ON-GCD droughts; SS 9.48s avg; 23.1% SB; Elune burned F19 |
| **F24** | Restoration of Ala'ro | 3:44.1 | **341.0** | 87 | 625.6 | 82.5% | `00:06.63` 1st SS; 2.4% DS; 15.5% SB (7.5% crits); 9 Sunders w/ SS rdy |
| **F27** | Tracker Stillwind | 2:10.9 | **498.0** | 97 | 786.7 | 98.9% | Best opener (B+, Stoneshield pre-pot) + Intercepts; 28.7% SB missed ranged blocks |
| **F30** | Old Gloomlurker | 2:03.2 | **652.8** | 99 | 995.4 | 98.4% | 97.0 Revenge DPS; 4× opener Sunders delayed SS#2 `00:12.57` & SB `00:11.49` |
| **F36** | Gharalis the Abyssal | 1:29.7 | **366.1** | 90 | 712.3 | 88.0% | Best SB (65.2%, 0 crits); 8s Wail stun tail; DS `01:05.06`; no Dawn |
| **F41** | Kathris the Haunted | 2:13.8 | **243.4** | 79 | 671.2 | 87.7% | Grade F 4× Sunder opener (`00:11.26` SS); 0 food/Rum/Dawn; 3.1k crit |
| **F43** | Council of Thorns | 4:11.9 | **408.8** | 73 | 1,027.9 | 94.1% | **1 death (`03:26.87`)**: 12.7s no SB, 92s no Stoneshield, 1s grenade at 5.5k HP |
| **F44** | Nythus the Dreambound | 3:42.2 | **364.2** | 74 | 700.6 | 99.7% | **2 deaths (`00:36.20`, `02:02.01`)**: Breath w/ LS+SW ready; Death #3 by **8 HP**! |
| **F46** | The Wild King | 3:40.1 | **520.0** | 99 | 741.3 | 99.2% | Beat #1 SS; forgot Elune `02:18.69`, DS `01:21.86`, 3 RS, 9 Exe, 0 MRP |
| **BOSS** | **All 13 Bosses** | **33:00** | **449.7** | **91** | — | **95.3%** | **4× 99s, 3 deaths, 18 crits (4.89%), 32.9% SB, 46.3% DS, 252 Sunders** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **375.6** | — | — | **87.9%** | **5/5 Starfall kicks, 183 Sunders, 1 Demo Shout, 3 zero-DPS (F15/33/35)** |

## Opener & Prep Checklist

**Sim APL Opener (`default.apl.json`):** `-6.0s Bloodrage` (standalone—NEVER macro Reckless Swings!) `→ -5.0s Battle Shout` (raid-wide 3m) `→ -1.5s Battle Stance + Retaliation + Pre-Pot → -1.0s Def Stance → 0.0s Charge (Vanguard) + Shield Block + Elune + ACA → Shield Slam → Revenge → Sunder (to 5) / TC → DS → Reckless Swings → SS (6s)`. Obey **Delay Check (`SS CD ≥ 1.5s`)** before any Sunder/Rend/Shout.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:00.27` Chg / `00:00.83` SS | Pre-BR+RS (-1.38s) · Elune `00:00.83` | B- | 0 BShout, 0 Retal (-55.5 DPS); `00:07.27` Sunder pushed SS#2 to `00:08.76`; SB `00:03.13` |
| **F7** Decay | `00:00.33` Chg / `00:01.07` SS | Pre-BR+RS (-0.71s) · Elune `00:13.48` | B- | 0 BShout; Elune on 12.8s CD from F5; SB `00:03.28`; skipped ready ACA |
| **F9** Battalion | `00:00.48` Elune / `00:00.69` SS | Pre-BR+RS (-3.09s) · 0 Retal/ACA | C | 6 Sunders in 20s (SS#3 `00:15.47`); 15s SB drought; 0 TC (26.5s) / DS (49.8s) |
| **F14** Sylvestris | `00:00.62` SS | Pre-BR+RS (-3.21s) · Elune `01:08.72` | C- | 6 Sunders in 20s; 0 BShout/Retal; Elune burned F13; TC 30.9s, DS 32.4s |
| **F20** Priestess | `00:00.80` SS | Pre-BR+RS (-0.69s) · Elune `01:04.04` | D | 7 ON-GCDs in 20s (`00:09.48–00:18.59` blackout); Elune burned F19; SB `00:04.62` |
| **F24** Ala'ro | `00:01.78` RS+BR | 0 pre-pull · Elune `00:22.29` (F22 CD) | D+ | In-combat RS+BR delayed 1st SS to `00:06.63` & SB to `00:08.69`; DS `00:33.96` |
| **F27** Stillwind | `00:00.59` Elune / `00:00.79` SS | Pre-BR+RS + Stoneshield (-2.21s) | B+ | Best opener (13 ON-GCDs, early TC/DS); 0 BShout; SB `00:03.30` + 8.1s gap |
| **F30** Gloomlurker | `00:01.06` RS+BR | 0 pre-pull · Elune `00:01.28` · ACA `00:33.20` | D+ | 4 straight opener Sunders delayed SS#2 to `00:12.57` & SB to `00:11.49` |
| **F36** Gharalis | `00:00.29` Elune+SS | Pre-BR+RS (**-7.78s!**) · 0 ACA | B | Best early SB (`00:02.53`, 0 crits); -7.78s macro wasted 7.8s of RS; DS `01:05.06` |
| **F41** Kathris | `00:00.41` Chg / `00:01.97` Sun | Pre-BR+RS · Elune `00:51.25` (F40 CD) | F | **4 zero-dmg Sunders** → 1st SS `00:11.26` → `00:13.15` Taunt; 0 Food/Rum/Dawn |
| **F43** Council | `00:02.01` Elune / `00:02.28` SS | Pre-BR+RS + Stoneshield (-5.53s) · ACA `00:20.47` | C | Slow `00:02.28` start; SB `00:06.19`; 0 Retal; 0 in-combat BR/RS for 4:12! |
| **F44** Nythus | `00:00.18` SS | Pre-BR+RS + Elune (-0.04s) · 0 Rum | C+ | Slick SS#1/#2; SB `00:05.77`, SS#3 drifted 11.0s; DS `01:16.59` (post-Death #1) |
| **F46** Wild King | `00:00.12` SS | Pre-BR (-4.69s) · Elune **`02:18.69`**! | C- | `00:03.53–00:07.07` gap into Sunder w/ SS rdy; SB `00:05.49`; DS `01:21.86`; forgot Elune |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | 13/13 Flask of the Titans (`sp=17626`) | Elite prog choice; once death-free, **Flask of Natural Precision** (`sp=1293742`, +30 Stam +2% Expertise in Hyjal) is Sim BiS |
| **Weapon & Shield** | Crusader (`ench=1900`) + Elemental Sharpening Stone + Thorium Shield Spike (`ench=1704`) | **100% BiS!** Properly triple-stacks Crusader + +2% Crit Stone + Windfury Totem |
| **Food & Elixirs** | 12/13 +20 Stam (`sp=1248406`, 0% F41) · Rumsey 0% F41–F46 · 11/13 Phalanx/Mongoose/Firewater/Arthas/Juju Power | Keep **Rumsey Rum** (`sp=25804`) 13/13; swap **+20 Str food** (`sp=1248422`) on farm (+20 Stam F43/F44); add **Dragonbreath Chili** (`sp=15851`), **R.O.I.D.S.** (`sp=10667`) / **Lung Juice** (`sp=10668`), **Minor Force** (`sp=1245249`), Juju Might (`sp=16329`) |
| **Pots & Explosives** | 4 MRP · 4 Stoneshield · 4 Sappers · 9 Thorium Grenades | **2× MRP** (`sp=17528`) on F46/Execute bosses; 5m **Beast Slaying** (`sp=1252559`) pre-pot F14/F30; refresh **Stoneshield** (`sp=17540`) at `01:55` on F43; drop boss stun grenades (`EV-0088` = 0 dmg) for off-GCD **Sappers** / safe **Dense Dynamite** |
| **Swap Trinkets** | Adaptive Combat Assistant + Royal Seal (0 swaps) | BiS default; swap **Seal of the Dawn** (`item=13209`, +78 AP, 65%/55% Top-20) on F36/F41 and **Heart of Wyrmthalak** (`item=22321`) on non-Undead parses |
| **Enchants** | Bare Shoulders & Bow · BiS Boots (`ench=8737` +8%), Chest (`ench=8719`), Back (`ench=7667`) | Enchant **Thundercrest Pauldrons** +5 NR (`ench=2486`) & Bow **Sniper Scope** (`ench=664`); once at 60%+ SB, shift Neck (`ench=856` +5 Str), Wrist (`ench=1885` +9 Str), Hands (`ench=2563` +15 Str), Head/Legs (`ench=1506` +8 Str / `ench=2543` +1% Haste) |
| **Talents** | Enrage Deep Prot 1/18/32 (Reckless Swings 1/1, Anticipation 3/5) | **100% Meta BiS** (identical to #1 Wild King Gillas Vibes)—demands 2.5–3.5 CPM Reckless Swings & 60%+ Shield Block (else 4/15/32 wins) |

## Deep-Dive Forensic Receipts

<details>
<summary>All 3 Deaths — Exact 20-Second Pre-Death Forensic Recaps (F43 & F44 ×2)</summary>

#### Death #1 — F43 Council of Thorns @ `03:26.87` (KB: Baelin Ashleaf Melee, 1,714 + 2,013 overkill)
- `01:54.31` Last Stand (on 3m CD until `04:54`). Pre-pull Greater Stoneshield (-5.53s) expired at `~01:54.5` — **92s without Stoneshield** while Cat 4 sat 100% ready!
- `03:04.58` Shield Wall (-60%, faded `03:16.58`). `03:14.18` last Shield Block — **12.70s (2 full 5s CDs) without SB!**
- `03:20.53` Baelin Melee 1,772 (8,250/10,689) → `03:22.92` Baelin Melee 2,815 (5,529/10,689, 51.7% HP) → `03:23.13` Cleave.
- **`03:24.03–03:25.03`: Hardcast 1.0s Thorium Grenade (`sp=19769`) at 5,529 HP** — zeroing Block/Dodge/Parry while SB, Stoneshield, Major Healing Pot, and Healthstone all sat ready!
- `03:26.06` PoM +843 (6,495, Treant -267 → 6,228) → `03:26.39` Baelin Maul (`sp=1289144`) 4,514 (1,714, blk=0) → `03:26.85` Melee 3,727 (1,714+2,013 overkill) → **DEAD `03:26.87`**. *(100% preventable via Stoneshield, SB, Major Healing Pot, or not hardcasting a 0-dmg boss stun grenade.)*

#### Death #2 — F44 Nythus @ `00:36.20` (KB: Crushing Brambles `sp=1271000`, 1,076 + 1,306 overkill)
- `00:11.50` 4m Shield Wall (`sp=871`) came 100% ready (21.1s pre-Breath); 3m Last Stand (`sp=12975`) and 5m Damage Sigmoid (`sp=1291097`) were ready before pull!
- `00:31.67` Brambles tick #1 (1,733, 8,956/10,689) → **`00:32.60` Nythus begins 3.00s Breath of Decay (`sp=1315237`)** → `00:33.18` Brambles #2 (1,733, 7,497, casts SS `00:33.30`) → `00:34.66` Brambles #3 (1,733, 7,387, casts Sunder #9 `00:34.81` + HS `00:35.41`).
- **`00:35.55`: Pressed Shield Block 0.05s before unblockable 6,431 Nature Breath!**
- `00:35.60` Breath hits 6,431 (1,431/10,689) → `00:36.00` Rootbound Agony (`sp=1270260`) 355 (1,076) → `00:36.18` Brambles #4 2,382 (1,076+1,306) → **DEAD `00:36.20`**. *(Last Stand survives at ~1,900 HP; -60% Shield Wall cuts Breath to 2,572 and survives at ~4,195 HP; sidestepping Brambles saves 7,581 dmg!)*

#### Death #3 — F44 Nythus @ `02:02.01` (KB: Rootbound Agony `sp=1270260`, 241 + **8 HP overkill!**)
- Post-rez max HP dropped 10,689 → 8,679 (-2,010 HP without Fort/Kings/MotW) and Rumsey Rum (+150 HP) had expired after F36!
- `01:42.57` Drank Greater Stoneshield (locked Cat 4 for Armor 19s before a Nature Breath!). `01:53.72` Full 8,679 HP → `01:56.32`/`01:57.82` melees (1,245/1,207) + Agony drop HP to 6,205–6,672.
- **`01:58.90`: Nythus begins 3.00s Breath of Decay** — you cast `01:59.91` Revenge & `02:01.07` HS with **0 defensives** (Last Stand & Shield Wall STILL 100% READY!).
- `02:01.90` Breath hits 6,431 (241/8,679) → `02:02.00` Rootbound Agony ticks 249 (241+8 overkill) → **DEAD BY 8 HP at `02:02.01`**. *(Preventable 4 ways: Last Stand → 2,596 HP, Shield Wall → ~4,000 HP, Rumsey Rum alone → 142 HP, or Lung Juice/+5 NR shoulders!)*

</details>

<details>
<summary>Full 25-Pull Trash Audit (375.6 DPS · 64.0% ON-GCD · 183 Sunders vs. 1 Demo Shout)</summary>

500/781.6 ON-GCDs (64.0%), 337 OFF-GCDs, 385.3s raw gaps >2.5s, 5/5 Starfall kicks, 1 Renew dispel, 6 Grenades, 1 Sapper, 8 Reckless Swings, 10 Bloodrages, 53 Shield Blocks, 131 SS, 148 Cleaves, **183 Sunders**, and **1 Demo Shout** across 19:32.

| Fight | Trash Pull | Dur | DPS | Active | ON-GCD (%) | 1st Cast | Key Casts & Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 112.2 | 97.8% | 26 (71.7%) | `00:00.53` | 8 SS / 7 Sun / 7 Clv / 7 SB; high armor mob |
| **F4** | Druid of the Claw | 115.9s | 402.1 | 99.7% | 52 (67.3%) | `00:00.22` | 23 Sunders, 15 Clv, 9 SB, 0 DS/RS, 1 Grenade |
| **F5** | Druid of the Claw | 25.7s | **597.3** | 96.2% | 14 (81.7%) | `00:00.02` | Best trash eff.; **burned Elune before F7!** |
| **F6** | Druid of the Claw | 71.4s | 377.6 | 96.2% | 36 (75.6%) | `00:00.15` | 12 Clv, 5 TC, 5 SB, 1 Grenade, 1 BShout (`01:09.83`) |
| **F10** | Huntress | 3.2s | 203.1 | 77.9% | 1 (46.7%) | `00:00.52` | 3.2s cleanup mob (1 Sunder) |
| **F11** | Blackthorne Sentinel | 39.4s | 469.7 | 95.1% | 18 (68.6%) | `00:01.13` | 8 Clv, 5 SS, 3 TC, 1 Conc Blow |
| **F12** | Druid of the Claw | 38.9s | 344.3 | 67.4% | 14 (53.9%) | `00:00.16` | Dropped mid-pull (1 SB, 7 Clv) |
| **F13** | Druid of the Claw | 56.8s | 445.8 | 95.3% | 25 (66.0%) | `00:01.64` | 13 Sunders, 1 SB/Rev; **burned Elune before F14!** |
| **F15** | Starsong / Elder | 11.7s | **0.0** | **0.0%** | 0 (0.0%) | — | Zero participation (78.1s after F14) |
| **F16** | Starsong / Elder | 17.1s | 166.9 | **37.7%** | 1 (8.8%) | **`00:13.23`** | Arrived 13.23s late (1 Shield Slam total!) |
| **F17** | Blackthorne Sentinel | 28.9s | 524.8 | 92.0% | 16 (83.2%) | `00:00.89` | Clutch Starfall Bash + Grenade + BShout (`00:26.28`) |
| **F18** | Ancient Protector | 30.4s | 418.8 | 99.6% | 11 (54.3%) | `00:02.88` | Clutch Starfall Bash + Intercept; slow opener |
| **F19** | Elder Frostsaber | 83.8s | 510.6 | 91.5% | 35 (62.6%) | `00:03.66` | 16 Clv + Sapper; 3.66s late (Shakin died `00:12.08`); **Elune before F20!** |
| **F22** | Snow Giant | 159.4s | 354.8 | 79.4% | 66 (62.1%) | `00:00.17` | Starfall Bash + Renew dispel; 74.1s gaps; burned Elune/ACA pre-F24 |
| **F23** | Stone Giant | 44.6s | 460.0 | 99.8% | 21 (70.6%) | `00:00.54` | **ONLY trash pull w/ Demo Shout (1!)**; 9 Clv |
| **F25** | Blackthorne Ranger | 34.5s | 290.5 | 88.6% | 14 (60.8%) | `00:01.95` | Clutch Starfall Bash + Grenade; 0 SB/Rev/TC |
| **F26** | Snow Giant | 16.7s | 142.3 | **65.9%** | 5 (45.0%) | **`00:05.43`** | 5.43s late arrival; 2× Sunder opener; BShout `00:14.31` |
| **F28** | Starsong / Elder | 111.9s | 413.4 | 85.9% | 52 (69.7%) | `00:01.54` | 21 Sunders vs. 2 SB in 1:52; 14 Clv + Grenade |
| **F29** | Gloomlurker (reset) | 8.7s | 52.2 | 3.6% | 4 (68.8%) | `00:02.08` | 8.7s boss leash/reset pull before F30 |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | **0.0%** | 0 (0.0%) | — | Zero participation (Jet Lagg died `00:05.43`!) |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | **0.0%** | 0 (0.0%) | `00:02.75` | Drank Winterfall Firewater (`00:02.75`); 0 attacks |
| **F37** | Ancient Protector | 95.7s | 408.9 | 95.7% | 41 (64.3%) | `00:01.70` | 5th Starfall Bash; 15 Clv, 16 Sunders, 5 SB |
| **F38** | Stone Giant | 26.2s | 355.7 | 86.3% | 12 (68.7%) | `00:02.15` | Single giant; 6 Sunders in 26s, 3 SB |
| **F39** | Druid of the Claw | 52.8s | 298.8 | 97.1% | 21 (59.7%) | `00:00.01` | Instant opener; 5 TC, only 1 SB |
| **F40** | Druid of the Claw | 33.9s | 389.2 | 99.5% | 15 (66.3%) | `00:01.11` | 1 Conc Blow; **burned Elune before F41!** |

</details>

<details>
<summary>Boss GCD Cadence, Mitigation & Major Cooldown Audit (All 13 Bosses)</summary>

**Boss Melee Crits Taken:** 18 crits across 368 landed boss melee hits (**4.89%**; 29/771 = 3.8% ALL): F14 14.8% (4/27: 12.5% Stormwraith, 33.3% Sylvestris), F24 7.5% (3/40), F44 5.6% (1/18), F43 5.2% Baelin (5/97), F27 3.7% (1/27), F46 3.3% (1/30), F30 3.1% (1/32), F1 2.8% (5.3% on Bandalar), F41 100% (1/1, 3.1k). Zero cancelled casts across all 38 fights (9/9 Thorium Grenades completed).

| Fight | ON-GCD (%) | SS (Avg) | Rev / SB (%) | Sun (>5 / Rdy) | TC / DS / Rend | Exe / RS / BR* | Major Dead Gaps >2.5s & Cause |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | 62 (79.8%) | 14/20 (6.99s) | 16 / 12 (52.6%) | 8 (3 / 2) | 6 / 1 / 2 | 11 / 1 / 1 | `00:46.06` (3.64s Roots), `00:49.70` (3.75s HS weave), `01:36.58` (2.57s) |
| **F7** | 34 (69.2%) | 10/13 (6.84s) | 5 / 7 (55.6%) | 8 (3 / 0) | 2 / 1 / 3 | 4 / 1 / 1 | `00:54.14–01:02.65` (**8.52s** rage drought w/ BR ready until `01:03.70`!) |
| **F9** | 72 (72.3%) | 18/25 (8.69s) | 11 / 11 (33.6%) | 26 (9 / 3) | 6 / 2 / 2 | 4 / 2 / 2 | `01:55.23–02:02.19` (**6.97s**, 4× stance-dance dumped rage), `00:57.32` (5.96s) |
| **F14** | 77 (77.9%) | 18/25 (7.25s) | 13 / 10 (35.6%) | 21 (11 / 1) | 6 / 1 / 3 | 11 / 2 / 1 | `00:32.36` (5.20s Storm Leap), `01:45.42` (5.37s Sapper/range), `02:03.82` (4.01s) |
| **F20** | 38 (59.6%) | 11/16 (9.48s) | 2 / 4 (23.1%) | 12 (7 / 3) | 2 / 1 / 4 | 5 / 1 / 1 | `00:09.48` (**9.11s**) & `00:33.95` (**9.69s**): Lunar Mark/Starfall + low rage |
| **F24** | 88 (58.9%) | 23/38 (9.28s) | 12 / 7 (15.5%) | 32 (14 / **9**) | 4 / 1 / 3 | 5 / 3 / 3 | Wave/Debilitate gaps (11.8s, 15.9s, 16.4s); 9 Sunders w/ SS ready |
| **F27** | 63 (72.2%) | 15/22 (7.60s) | 9 / 9 (28.7%) | 14 (9 / 0) | 4 / 3 / 6 | 10 / 2 / 1 | `01:04.28` (7.26s) & `01:31.96` (7.66s) Freezing Traps (Intercept saves!) |
| **F30** | 64 (77.9%) | 15/21 (7.17s) | 15 / 10 (34.4%) | 13 (8 / 4) | 5 / 2 / 3 | 8 / 2 / 2 | `00:30.97` (5.00s, 3 HS + Sigmoid, 0 ON-GCD), `01:36.46` (5.00s pure gap) |
| **F36** | 40 (66.9%) | 11/15 (7.23s) | 10 / 10 (**65.2%**) | 11 (2 / 1) | 3 / 1 / 1 | 2 / 1 / 1 | `00:46.38` (4.69s swap); `01:17.59–END` (12.12s = 8s Piercing Wail stun) |
| **F41** | 43 (48.2%) | 10/23 (9.92s) | 0 / 2 (10.5%) | 16 (10 / **5**) | 1 / 1 / 2 | 8 / 2 / 2 | Three Soul Tether waves (13.6s, 12.1s, 10.1s); 5 Sunders w/ SS ready |
| **F43** | 129 (76.8%) | 32/42 (7.92s) | 32 / 28 (37.7%) | **36** (31 / 2) | 12 / 9 / 4 | 2 / **0** / **0** | **`03:26.35–03:41.79` (15.44s death)**; 0 in-combat BR/RS in 4:12! |
| **F44** | 88 (59.4%) | 21/38 (10.32s) | 11 / 13 (29.8%) | **30** (25 / **6**) | 7 / 4 / 3 | 7 / 3 / 2 | **Deaths + re-elixiring (17.9s @ `00:34.81`, 19.7s @ `01:59.91`)**; 7.3s Dream |
| **F46** | 90 (61.3%) | 26/37 (8.72s) | 9 / 12 (34.3%) | **25** (20 / 3) | 6 / 3 / 5 | 9 / 3 / 3 | Spider/Fixate (10.6s, 7.6s, 12.1s); `03:31.50` Sunder→Def ended Exe early |

*\*In-combat casts (11 pre-pull BR + 10 pre-pull RS excluded).*

#### Major Decoupled Cooldowns & Consumables Audit (Forever Patch 1.60.1)

| Cooldown / Item (`sp=`) | Forever CD | Boss (Trash) | Raid Capacity | Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Reckless Swings** (`sp=1329555`) | 15s (8s / +20 Rage) | 23+10 pre (8) | 90–110+ (3.1 CPM) | Macro-locked to 60s Bloodrage (14 exact 0.00s pairs) |
| **Shield Block** (`sp=2565`) | 5s off-GCD | 135 (53) · 32.9% | 240+ (58–66%) | Half #1's rate → 18 boss crits + starved Revenge |
| **Retaliation / Recklessness** (`sp=20230`/`sp=1719`) | 15m / 30m indep. | **0** / 3 (0) | 5–6 / 3–4 | Retal unbound (+55.5 DPS on F1); Reck drifted 38.5m/53.0m |
| **Shield Wall / Last Stand** (`sp=871`/`sp=12975`) | 4m (-60%) / 3m indep. | 7 / 5 (0) | 12–13 each | Both sat unused through BOTH F44 Breath deaths! |
| **Elune / Sigmoid / MRP** (`sp=1259799`/`sp=1291097`/`sp=17528`) | 3m / 5m / 2m | 16 / 6 / 4 | 17 / 13 / 12–16 | Elune burned pre-boss 5× & late F46; 7 bosses skipped Sigmoid; 0 MRP F46 |

</details>

<details>
<summary>#1 Benchmark Decomposition (Wild King vs. Gillas Vibes & Bandalar vs. Blue Shout) + Talent Audit</summary>

#### F46 Wild King: Dingyy Il (520.0 DPS, ilvl 66) vs. #1 Gillas Vibes (741.3 DPS, ilvl 64) — Identical 1/18/32 Spec (-221.3 DPS)

| Ability / Metric | Dingyy Il (220.1s) | #1 Gillas Vibes (194.4s) | Gap & Root Cause |
| :--- | :---: | :---: | :--- |
| **Shield Slam** (`sp=23925`) | **140.8 DPS** (26 casts, 34.6% crit) | 132.6 DPS (24 casts) | **Dingyy WINS +8.2 DPS!** |
| **Execute** (`sp=20662`) | 75.8 DPS (9 casts, 8.9% Zerker) | 149.7 DPS (21 casts, 19.5% Zerker) | **-73.9 DPS:** bailed 8.6s early, 0 MRP vs. 2, forgot Elune |
| **Heroic Strike** (`sp=11567`) | 94.7 DPS (38 / 10.4 CPM) | 150.4 DPS (50 / 15.4 CPM) | **-55.7 DPS:** rage-starved (3 RS vs. 10, 0 MRP, 389 vs. 511 Str) |
| **Revenge / Shield Block** | 28.0 DPS (9 Rev / 12 SB = 34.3%) | 62.7 DPS (13 Rev / 25 SB = 66.1%) | **-34.7 DPS:** half the SB casts = half the Revenge procs |
| **Windfury** (`sp=10610`) | 49.1 DPS (25 hits @ 432.2) | 77.2 DPS (27 hits @ 555.5) | **-28.1 DPS:** Ironfoe + 511 Str + R.O.I.D.S./Str food (100% RaidCrit via LotP+Moonkin!) |
| **Sunder / Rend / TC / DS** | 25 Sun · 45% Rend · 66% TC · 30% DS | 14 Sun · 82% Rend · 80% TC · 90% DS | +11 wasted Sunders; -17.9 DPS Rend/TC; -59.5% Demo Shout |
| **Sapper / Chili / Wyrmthalak** | 0.0 DPS | 26.1 DPS (15.5 + 1.7 + 8.9) | Post-nerf apples-to-apples free damage left behind |

#### F1 Bandalar: Dingyy Il (668.7 DPS) vs. #1 Blue Shout (964.9 DPS, 4/15/32) — Gap: -296.2 DPS
- **Positioning/Buffs (-147.3 DPS):** Only 3 Windfury hits (5.9 vs. 153.2 DPS—keep bosses inside 30 yd of raid-wide WF Totem!) and 0% raid-wide Battle Shout.
- **Rotation (-148.9 DPS):** 0 Retaliation vs. +55.5 DPS; 7 Cleaves + 6 TC vs. 14 Cleaves + 12 TC (**-118.4 DPS**); 0 Dragonbreath Chili vs. +10.2 DPS; 52.6% vs. 58.2% SB. *(Dingyy beat #1 on Shield Slam 107.4 vs. 100.9, out-Revenged 16 vs. 14, and matched Execute 157.8 vs. 160.7!)*

#### Talent Meta (n=260 Hyjal Top-20: Enrage Deep Prot = 96.9%)

| Tree | Dingyy (1/18/32, 16.5%) | #1 Wild King Gillas (1/18/32) | #1 Bandalar Blue Shout (4/15/32, 21.5%) | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Arms** | Imp Rend 1/3 | Imp Rend 1/3 | Deflection 4/5 | Identical to #1 Wild King (3/16/32 leads all-round at 26.5%) |
| **Fury** | Imp Exe 2/2, Reckless Swings 1/1 | Identical (18 pts) | Drops Imp Exe & RS | Only worth running if you actually press RS at 2.5–3.5 CPM! |
| **Prot** | Anticipation 3/5, Imp BR 2/2 | Identical (32 pts) | Anticipation 5/5, 0 Imp BR | With 3/5 Anticipation, 60%+ Shield Block is mandatory |

</details>
