# Sammish Goodtouch — Shadow Priest Hyjal Summit Review

**Verdict:** You survived all **38 fights with 0 deaths**, kept 100% uptime on core Flask/Shadow/Arcane consumables, pressed Inner Focus 12× more than mirror Shadowform Oz (24 vs. 2), and stepped up with a genuine 20/31/0 Holy dual-spec on Council of Thorns. Four fixable leaks held you to a **23.9 avg DPS parse (465.5 DPS on 12 DPS bosses, -182.2 behind identical-spec Oz; 406.2 overall)**: clipping 93 boss Mind Flays 0.001–0.50s before the 1.44× Tick 3, logging 366.9s of pure DPS-boss idle, overwriting 59/131 24s SW:Ps early while opening 7/12 bosses with VE, and wearing 7–8 bare slots + Herbalism +5 gloves + dead Zarla's Snack Pouch + expired Wizard Oil + 0 Mongoose/Spellblasting/Purging potions.

## Priority Fixes

1. **Stop clipping Mind Flay in the 2.50–2.99s death zone (+27–71 Boss DPS):** **Proof:** 248 boss Mind Flays (`sp=18807`) averaged 2.02 ticks/cast (identical 2.02 on trash: 148/299) with 93 casts (37.5%) cut right before Tick 3 (F1 `00:07.62` at 2.95s, F7 `00:46.70` at 2.999s, F36 2.96s/2.97s/2.97s straight, F44 `03:08.17` at 2.89s) plus 34 cut <2.0s—244 lost ticks (123,115+ dmg) vs. Oz's 2.93 and #1 Jroo Xd's 3.00. **Fix:** Wait the extra 0.15s for the 1.44× Tick 3 (`1.00× → 1.20× → 1.44×`, 200% crits + Dark Inspiration `sp=1326159` refresh) before queueing Mind Blast (`defaults.siml`: `channel mind_flay until or($MF3)`).
2. **Fix your pull opener—pre-cast Mind Blast and drop GCD #1 Vampiric Embrace (+15–25 Opener DPS):** **Proof:** You logged 0/13 pre-pull casts, late starts on F30 (+5.17s), F43 (+4.77s), F46 (+3.38s), and F1 (+2.13s), Vampiric Embrace (`sp=15286`) GCD #1 on 7/12 bosses (92–95% OH, 0 casts on Stormwraith in 25s on F14!), 11/12 openers clipping Mind Flays (5 straight on F27), and 6/12 overwriting 24s SW:P before `00:20`. **Fix:** Pre-cast Mind Blast (`sp=10947`) at -1.5s, open `0.0s MSP + SW:P → DP → SW:D → full 3-tick MF → MB → Weakness Analyzer + IF → full 3-tick MF` (tab-SW:P Stormwraith at 1.5s on F14), and weave VE only during heavy raid AoE (#1 Bandalar cast 0 VE).
3. **Enchant 7–8 bare slots, retire Herbalism +5 gloves, get a +65 SP 2H staff & hit ≥6 Spell Piercing (+50–75 Boss DPS):** **Proof:** You trailed Oz by -13.6% (SW:P) to -17.7% (MF) per hit while wearing 7 bare slots on F1–F44 (ilvl 49 Magister Cowl, healing cloak Hide of the Wild, healing ring Fordring's Seal, 0-SP Penelope's Rose) + Herbalism +5 (`ench=909`) gloves before swapping onto bare ilvl 55 Virtuous Hands for F46 (8 bare slots, ilvl 60). **Fix:** Enchant Head/Legs Arcanum of Focus (`ench=2544`, +8 SP), Neck (`ench=8218`, +6 SP), Chest/Hands Mystic Rugged Armor Kit (`ench=8492`, +6 SP), Wrist (`ench=7665`, +16 SP), Boots Speed (`ench=8737`, +8%—not nerfed Minor Speed!), Back Lesser Shadow Res (`ench=13522`, +10 SR cuts SW:D backlash) or `ench=1888`, upgrade to 2H Key to the Kingdom (`item=228166`) / Soulrip Staff (`item=278229`) + Spellblasting (`ench=7662`, +65 SP), and hit ≥6 Spell Piercing (2.49 EP; 1–5 gives 0%!) + 12% gear Hit while avoiding Spell Haste (-0.09 EP).
4. **Replace dead Zarla's Snack Pouch & swap Hyjal creature-type trinkets (+25–45 Boss DPS):** **Proof:** Zarla's Snack Pouch (ilvl 55) logged 0 procs and 0 casts across all 12 DPS bosses, while Draconic Infused Emblem (`sp=1318930`) stayed locked on Undead F36/F41 where 80–95% of Top-20 swap Rune of the Dawn. **Fix:** Equip Weakness Analyzer (`item=272438`, 70% Hyjal—pop after MB+SW:D so periodic ticks never consume +5% crit) + Forest Cleansed Vilebranch Icon (`item=270276`) / Jewel of the Guard Captain (`item=270225`, +24 SP +7 Crit), swap Rune of the Dawn (`item=19812`, +46 SP) on F36/F41, keep Draconic Emblem specifically for Dragonkin F44 Nythus (+70 SP), and consider Rune of Perfection (`item=21565`, +10 Pierce in Hyjal).
5. **Fix consumables—Mongoose, Spellblasting/Purging pots, Wizard Oil & 0-death food drops (+35–55 Boss DPS):** **Proof:** 0/13 Elixir of the Mongoose (`sp=17538`, +2% Spell Crit, Oz 13/13), 0/13 Major Spellblasting Potion (`sp=1251932`, Oz 12), 0/2 -120s Potion of Elemental Purging (`sp=1252558`, +105 SP on F7/F30), Wizard Oil (`sp=25121`, +24 SP) expired after F1 through F46, Well Fed (`sp=1249520`) dropped on F24 (7 parse) and F46 (10 parse) despite 0 deaths, Sage's Tea (`sp=1249927`) healing food stayed on for F44 Nythus, and Prayer of Shadow Protection (`sp=27683`) dropped to 0% on F24/F27/F30. **Fix:** Maintain 100% Mongoose, +28 SP Well Fed, 30m Wizard Oil, Cerebral Cortex (`sp=10692`), Phalanx (`sp=1250920`), Greater Mageblood (`sp=1250948`), Shadow Prot, and Inner Fire (`sp=10952`), pre-pot Elemental Purging at -120s on F7/F30, pop MSP at `00:00`/`02:05` + Demonic Runes (`sp=16666`), and throw non-Eng SAF-T Clever Dynamite (`item=260814`, `sp=1269282`).
6. **Eliminate 366.9s of pure DPS-boss idle blackouts (+40–60 Boss DPS):** **Proof:** Pure channel-adjusted idle sank F24 (78.4s, 7 parse), F46 (71.6s: `00:37.89–00:49.24` 11.35s, `02:14.62–02:25.41` 10.79s, `01:10.62–01:19.24` 8.61s), F41 (44.8s: `01:49.64–02:09.19` 19.55s ignoring all 3rd-wave Souls + 11.58s/10.08s/7.66s), F20 (`01:07.31–01:18.32` 11.01s + 6.31s tail), and F36 (`01:16.56–END` 13.15s tail). **Fix:** Weave instant SW:P, DP, SW:D, and moving SAF-T Clever Dynamite on every 1.50s GCD during Collapsing Star, Soul Tether, Wild Form, Fixate, and Heaven's Wrath.
7. **Stop overwriting 24s SW:P early (59/131 casts) & multi-DoT every add (+30–50 Boss DPS):** **Proof:** 45.0% of boss SW:Ps (`sp=10894`) overwrote the same target <21s (13/17 on F46 down to 4.38s; 11/16 on F44 incl. `02:56.22`/`02:57.71` 1.50s double-tap; 4/6 on F36; 6 inside openers), while you cast 0 opener spells on F14 Stormwraith, 1 SW:P on F46 Wild Spirits / 0 on Silken Tombs (-191.7 DPS on SW:P alone vs. #1 Jake Pr's 23 casts!), and only 5 on F1 Treants vs. #1 Jroo Xd's 19 (529.6 DPS). **Fix:** Never overwrite SW:P before all 8 ticks (24.0s) finish, tab-SW:P up to 5 adds living ≥9–12s immediately, and snipe Devouring Contagion (`sp=1309950`) jumps within 10 yds on dying adds.
8. **Kill Mind Blast (7.5s cycle) & SW:D (18s CD) drift and pair Inner Focus strictly with full 3-tick MF (+25–35 Boss DPS):** **Proof:** You logged only 140/228 theoretical Mind Blasts (4.86 CPM vs. Oz 5.60–6.20; 44.25s max drought F46, 27.37s F41), 65/99 SW:Ds (`sp=1309636`, 2.26 CPM; 75.67s drought F46, 69.69s F41), and 63/82 DPs (`sp=19280`, 30.3% F24, 48.5% F14); Inner Focus (`sp=14751`) was skipped on F7, held 56–80s on 4 bosses, wasted on SW:P on F40 (`00:11.62` = 0% crit!), and BOTH boss `IF→MF` casts (F1 `00:07.62`, F44 `03:08.17`) were clipped at 2.95s/2.89s. **Fix:** Keep MB (6.0s CD w/ 4/5 Imp MB) and SW:D on cooldown right behind DoTs, and fire `strict_sequence(IF → full 3-tick MF)` within 10s of pull (Forever's DBC bitmask grants +25% crit only to MF and MB—never DP/SW:P/SW:D!).
9. **Never drop Shadowform for self-Renew, swap Silence → Early Demise, & stay out of Nythus melee (+15–25 Boss DPS):** **Proof:** Dropping Shadowform (`sp=15473`) twice on F20 (`00:24.16`, `00:47.30`) for 70.1%-OH self-Renews burned 4 GCDs + 2 form costs, healing Ala'ro on F24 triggered a 27.9s DPS blackout (`01:47.98–02:15.90`), Silence (`sp=15487`) logged 0 interrupts in 38 fights, and standing in melee on F44 Nythus logged 31 dagger swings + 6 Windfury procs. **Fix:** Use PW:S (`sp=10901`) and Dispel Magic (`sp=988`) inside Shadowform, respec 1/1 Silence → 1/2 Early Demise (`sp=1310076`) or 3/5 Mental Strength (`sp=18551`, 15/3/33), and stand at 30 yd in a Concentration Aura / Mana Spring group (Moonkin/LotP share the same 45 yd raid-wide +3% crit).
10. **Clean up trash engagement (301.7s idle, 5 zero-cast pulls) & tighten F43 Holy flex if ever required:** **Proof:** Trash had 5 zero-cast pulls (F10, F15, F29, F33, F35), late entries on F6 (+22.71s, 249.7 DPS), F3 (+10.35s, 97.3 DPS), F28 (+7.26s + Levitate `sp=1706` after 10.2s idle), F37 (+6.21s), and F38 (+5.27s), 45.4s idle on F22, and 0 SW:D on F37/F39/F40; F43 20/31/0 Holy flex (433.9 HPS, 18 heal parse) logged 117.4s pure idle (46.6%), 0 PoH R4 (`sp=10961`, 25.3% of #1 Dark Dawns), 24 downranked FH R5 (`sp=10915`), 8 cancelled heals, Burst of Knowledge (`sp=15646`) held to `03:46.22`, 0% Inner Fire, 0 dispels, and 0-Heal Supreme Power flask. **Fix:** Move with tanks on trash and tag short mobs with instant SW:P/SW:D; per Hyjal Meta (0/25 Top-25 flex-heal Council), stay Shadow—or if healing, pre-stage PoM (-3s), cast PoH R4 + max-rank FH R7 (`sp=10917`) + 150-mana Soul Warding PW:S (5–7 CPM), pop Burst <`00:45`, and eat +28 SP food before Nythus.

## What You Nailed

- **0 Deaths Across All 38 Fights:** Clean survival across the full 93-minute Hyjal clear (0.0 trash DTPS, 49–159 boss DTPS).
- **12× Mirror's Inner Focus Reflex:** Pressed Inner Focus (`sp=14751`) 24 times (13 bosses, 11 trash) vs. Shadowform Oz's 2 casts—aiming that habit at full 3-tick Mind Flays unlocks peak sim value.
- **100% Core Flask/Elixir & Max-Rank Shadow Discipline:** Held 13/13 Supreme Power (`sp=17628`), Shadow Power (`sp=11474`), and Greater Arcane Elixir (`sp=17539`) with zero downranked Shadow casts.
- **Proven Execution Windows & Team-First F43 Dual-Spec:** Hit a 57 parse on F30 (593.7 DPS, 89.4% DP, 6.20 SW:P T/C), beat Oz and #1 Jroo Xd on F1 DP uptime (82.4%), logged 2.6s pure idle on F7, and brought a real 20/31/0 Holy build (Insight `sp=1299796` 22.2%, T1 2P `sp=1300954`, legit Lesser Heal R1 `sp=2050` PoM bounces) to stabilize Council.

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **586.0** | 22 | 1,217.4 | 95.5% | 10/20 MF clipped (incl. `IF→MF` 2.95s); only 5 Treant SW:P vs #1 19 |
| **F7** | Ancient of Decay | 1:13.7 | **529.7** | 44 | 1,065.2 | 89.1% | 2.6s idle, yet 1.76 MF T/C (11/17 clipped), 0 IF, 0 Elem Purging |
| **F9** | Time-Lost Battalion | 2:29.3 | **474.5** | 34 | 882.1 | 93.1% | 3 swap blackouts (7.9/6.6/6.4s); 13/26 MF death-zone; 15% MB miss |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **535.5** | 21 | 1,004.9 | 95.4% | 0 casts on Stormwraith in 25s; 48.5% DP; 4 early SW:P; IF `01:18.62` |
| **F20** | Priestess of the Eclipse | 1:35.7 | **404.8** | 21 | 914.3 | 93.0% | Dropped Shadowform 2× for 70%-OH Renew; 11.01s blackout; 1.58 MF T/C |
| **F24** | Restoration of Ala'ro | 3:44.1 | **264.0** | 7 | 950.9 | 75.7% | 0 food/oil/Shadow Prot; 27.9s heal blackout; 78.4s pure idle; 30.3% DP |
| **F27** | Tracker Stillwind | 2:10.9 | **472.8** | 19 | 931.0 | 95.2% | 1.73 MF T/C (5 straight opener clips!); MB 11.6s avg; 3/6 early SW:P |
| **F30** | Old Gloomlurker | 2:03.2 | **593.7** | 57 | 1,215.2 | 92.8% | Best parse (89.4% DP); +5.17s late pull, 0 Elem Purging, 11/20 clips |
| **F36** | Gharalis the Abyssal | 1:29.7 | **445.5** | 14 | 878.5 | 91.7% | No Dawn; 13.15s tail gap; 28.6% MB miss; 4/6 early SW:P (12.62s) |
| **F41** | Kathris the Haunted | 2:13.8 | **394.2** | 14 | 1,006.8 | 96.1% | No Dawn; 48.9s in 4 gaps (19.55s skipped 3rd Souls); 69.7s SW:D gap |
| **F43** | Council of Thorns* | 4:11.9 | **0.0** *(433.9H)* | — | 1,218.6 | 99.3% | 20/31/0 Holy flex (18 heal parse): 117.4s idle, 0 PoH R4, 24× FH R5 |
| **F44** | Nythus the Dreambound | 3:42.2 | **574.2** | 24 | 1,019.3 | 97.7% | Heal food; 31 melee swings + 6 WF; 1.78 MF T/C; 11/16 early SW:P |
| **F46** | The Wild King | 3:40.1 | **423.8** | 10 | 961.7 | 96.2% | 0 food/oil, 8 bare slots; 71.6s idle; 13/17 early SW:P, 1 add SW:P |
| **12 DPS** | **12 DPS Bosses (Excl. F43)** | **28:48** | **465.5** | **24** | **647.7** | **92.6%** | **-182.2 DPS (-28.1%) vs identical-spec Oz; 366.9s pure idle** |
| **BOSS** | **All 13 Bosses** | **33:00** | **406.2** | **24** | — | — | **484.3s pure idle (24.5%), 14 cancels, 0 pots, 0 Mongoose, 0 deaths** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **431.3** | — | — | **71.0%** | **5 zero-cast pulls (F10/15/29/33/35), 301.7s pure idle, 2.02 MF T/C** |

*\*F43 bench is #1 Shadow (1,218.6); #1 Holy bench = 1,117.3 HPS (Dark Dawns). 12 DPS bench = mirror Shadowform Oz (647.7).*

## Opener & Prep Checklist

**Sim APL Opener (`defaults.siml`):** `-120s Elem Purging` (F7/F30) → -60s Shadowform/Inner Fire/Shadow Prot/Wizard Oil → `-1.5s Mind Blast → 0.0s MSP + SW:P` (tab-SW:P Boss #2 at 1.5s on F14) `→ 1.5s DP → 3.0s SW:D → 4.5s full 3-tick MF` (skip VE at 100% HP) `→ 7.5s MB → 9.0s Weakness Analyzer + IF → full 3-tick MF`. *F43 Holy:* `-3s PoM R3 → -1s Renew R9 → 0s Soul Warding PW:S → PoH R4`.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:02.13` SW:P | `IF→MF` `00:06.20` (clip 2.95s!) · 0 Pot | D+ | Late pull; VE GCD #3; clipped all 4 opener MFs (2.95/2.89/2.90/2.78s) |
| **F7** Decay | `00:00.69` VE | 0 IF · 0 Elem Purging · 0 MSP | D | VE GCD #1; 3/5 opener MFs clipped (1.58/2.00/2.91s); SW:P clip `00:22.77` |
| **F9** Battalion | `00:00.62` VE | `IF→MB` `00:04.90` · 0 Pot | C- | VE GCD #1; 4/5 opener MFs clipped (2.60/1.49/2.65/2.84s) |
| **F14** Sylvestris | `00:01.36` VE | IF held `01:18.62` · 0 Pot | D- | 0 Stormwraith casts in 25s; 4/4 opener MFs clipped; SW:P clip 14.03s |
| **F20** Priestess | `00:01.54` DP | IF held `01:19.95` · 0 Pot | D+ | Only non-VE opener, then clipped MF 2.98/1.62/2.79s & self-Renew `00:24.16` |
| **F24** Ala'ro | `00:01.65` SW:P | IF held `00:56.46` · 0 Pot/Food/Oil | F | Only 8 casts in 20s (2.64s + 4.11s idle); SW:D `00:16.88`, MF `00:18.38` |
| **F27** Stillwind | `00:00.56` VE | `IF→MB` `00:04.95` · 0 Pot/Oil | F | VE GCD #1; 5 straight clipped MFs (1.51/2.86/1.58/2.96/1.51s); SW:P 13.57s |
| **F30** Gloomlurker | `00:05.17` DP | `IF→MB` `00:13.48` · 0 Elem Purging | F | +5.17s late + 3.54s idle; MB `00:13.48`, SW:D `00:18.03`; 1.50s MF clip |
| **F36** Gharalis | `00:01.68` VE | `IF→MB` `00:06.10` · 0 Pot · No Dawn | D- | VE GCD #1; 3 straight 2.96/2.97/2.97s MF clips; SW:P halved (12.62s) |
| **F41** Kathris | `00:00.54` VE | IF held `01:00.74` · 0 Pot · No Dawn | D | VE GCD #1; MB delayed `00:06.58`; 4 straight MF clips (2.71/2.72/2.58/2.92s) |
| **F43** Council* | `00:04.77` FH R5 | Burst held `03:46.22` · 0 pre-PoM | D- | First heal `00:06.27`; 4.92s gap at `00:10.77`; 0 PoH R4 |
| **F44** Nythus | `00:01.46` SW:P | `IF→MB` `00:05.75` · 0 Pot · Heal food | D- | VE GCD #2; 4 straight clipped MFs (1.81/2.92/1.49/1.67s); SW:P 18.29s |
| **F46** Wild King | `00:03.38` VE | `IF→MB` `00:07.72` · 0 Pot/Food/Oil | D+ | Only full 3-tick opener MFs (3.07/3.06/3.25s), yet +3.38s VE & SW:P 13.84s |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Elixirs** | 13/13 Supreme Power + Shadow + GAE · **0/13 Mongoose** | Add **Elixir of the Mongoose** (`sp=17538`, +2% Spell Crit, cheaper than Owl under AI!) + **Cerebral Cortex** (`sp=10692`) + **Phalanx** (`sp=1250920`) + **Greater Mageblood** (`sp=1250948`); note Supreme Power = 0 Heal on F43 |
| **Weapon & Oil** | 1H Blade of New Moon (Revelation) + 0-SP Penelope's Rose · Oil OFF F24–F46 | Refresh **Wizard Oil** (`ench=2627`, `sp=25121`, +24 SP, P1 BiS) every 30m; upgrade to **2H Staff** (Key to the Kingdom `item=228166` / Soulrip Staff `item=278229`) + **Spellblasting** (`ench=7662`, +65 SP) |
| **Food & Raid Buffs** | 9/13 SP food · 2/13 Heal food (F43/F44) · 0% F24/F46 · 0% Shadow Prot F24/27/30 | Keep **+28 SP Well Fed** (`sp=1249520`, never mistake XP Boost `sp=1243969`!), **Shadow Prot** (`sp=27683`), and **Inner Fire** (`sp=10952`) at 100% (swap off Sage's Tea `sp=1249927` before F44!) |
| **Pots, Runes & AoE** | 0 MSP · 0 Elem Purging · 0 DPS Runes · 0 Dynamite | **-120s Elem Purging** (`sp=1252558`, F7/F30), **MSP** (`sp=1251932`, `00:00` & `02:05`), **Demonic Runes** (`sp=16666`), **SAF-T Clever Dynamite** (`item=260814`, `sp=1269282`, 0 Eng); skip melee-only Chili |
| **Swap Trinkets** | Draconic Infused Emblem + dead Zarla's Snack Pouch | Equip **Weakness Analyzer** (`item=272438`) + Forest **Vilebranch Icon** (`item=270276`) / **Guard Captain** (`item=270225`); swap **Rune of the Dawn** (`item=19812`) on F36/F41, keep **Draconic** on F44 Nythus, consider **Rune of Perfection** (`item=21565`, +10 Pierce) |
| **Enchants & Gear** | 7–8 bare slots · Herbalism +5 gloves · ilvl 49 Helm · heal Cloak/Ring | Enchant **+48–54 SP** (`ench=2544`/`ench=8218`/`ench=8492`/`ench=7665`), Boots **Speed** (`ench=8737`, +8%), Back **+10 SR** (`ench=13522`); replace Magister Cowl, Hide of the Wild, Fordring's Seal; stack **≥6 Spell Piercing** (2.49 EP) & **12% gear Hit** (avoid Haste!) |
| **Talents** | 14/3/34 (Silence 1/1, Early Demise 0/2, 4/5 Imp MB) | Keep mandatory 4/5 Imp MB (`sp=15273`, never 5/5!); move 1/1 Silence → **1/2 Early Demise** (`sp=1310076`) or **3/5 Mental Strength** (`sp=18551`, 15/3/33 = 17.3% Top-20) |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (431.3 DPS · 301.7s Pure Idle · 5 Zero-Cast Pulls)</summary>

423/781.6 theoretical GCDs (54.1%), 301.7s pure channel-adjusted idle (25.7%; 652.5s raw >2.5s), 7 cancelled casts, 2.02 MF ticks/cast (148/299), 5 zero-cast pulls (F10, F15, F29, F33, F35), and 0 SW:D on F37/F39/F40.

| Fight | Trash Pull | Dur | DPS | Active | 1st Cast | Pure Idle | Worst Gap & Forensic Cause |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | **97.3** | 74.7% | **`00:10.35`** | **23.0s** | `00:18.14–00:31.18` (13.0s AFK); 10.4s late pull |
| **F4** | Druid of the Claw | 115.9s | 482.4 | 76.1% | `00:00.84` | **20.6s** | `00:21.00–00:29.31` (8.3s); 1 cancel; 16 MF |
| **F5** | Druid of the Claw | 25.7s | **657.5** | 76.3% | `00:02.99` | 4.3s | Best trash DPS; clean multi-DoT (3.1s tail) |
| **F6** | Druid of the Claw | 71.4s | **249.7** | **44.0%** | **`00:22.71`** | **33.0s** | AFK first 22.71s + `00:41.84–00:54.24` (12.4s); 2 MF <2s |
| **F10** | Huntress | 3.2s | **0.0** | 0.0% | `00:03.11` | 3.1s | 0-cast #1: began 1.5s MB 0.10s pre-death (use SW:P/SW:D!) |
| **F11** | Blackthorne Sentinel | 39.4s | 618.2 | 83.8% | `00:01.92` | 9.5s | `00:12.75–00:16.63` (3.9s); IF+MB `00:09.58` |
| **F12** | Druid of the Claw | 38.9s | 593.7 | **89.1%** | `00:00.72` | 4.2s | Best trash active %; `00:22.71–00:27.49` (4.8s) |
| **F13** | Druid of the Claw | 56.8s | 503.0 | 63.8% | `00:00.34` | **18.8s** | VE opener + `00:26.15–00:38.19` (12.0s) + 1 cancel |
| **F15** | Starsong / Elder | 11.7s | **0.0** | 0.0% | — | 11.7s | 0-cast #2: absent full 11.7s pull |
| **F16** | Starsong / Elder | 17.1s | 614.6 | 78.8% | `00:00.60` | **0.1s** | Cleanest trash execution all raid |
| **F17** | Blackthorne Sentinel | 28.9s | 600.4 | 78.0% | `00:01.47` | 2.2s | 1 cancel; solid cadence (`00:14.17–00:18.63` 4.5s) |
| **F18** | Ancient Protector | 30.4s | 591.1 | 77.7% | `00:02.88` | 4.6s | 2 MF <2s clips |
| **F19** | Elder Frostsaber | 83.8s | 527.9 | 71.6% | `00:01.36` | **20.6s** | `00:29.36–00:37.30` (7.9s) + 6.47s tail + 1 cancel |
| **F22** | Snow Giant | 159.4s | **394.4** | **62.6%** | `00:03.38` | **45.4s** | 28.5% idle (`02:13.02–02:25.51` 12.5s); only 9 MB & 3 DP |
| **F23** | Stone Giant | 44.6s | 541.1 | 81.1% | `00:04.62` | 10.7s | Late 4.62s pull; `00:32.75–00:36.66` (3.9s) |
| **F25** | Blackthorne Ranger | 34.5s | 611.2 | 82.5% | `00:00.59` | 4.8s | Good pace; IF+MB `00:09.45` |
| **F26** | Snow Giant | 16.7s | 429.9 | 72.0% | `00:00.16` | 1.4s | 1 cancel; 2.61s tail |
| **F28** | Starsong / Elder | 111.9s | **402.7** | 72.0% | **`00:07.26`** | **33.0s** | Late pull; only 1 SW:D in 112s; Levitate `00:54.99` after 10.2s idle |
| **F29** | Gloomlurker Trash | 8.7s | **0.0** | 0.0% | — | 8.7s | 0-cast #3: zero participation |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0.0% | — | 5.4s | 0-cast #4: zero participation |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0.0% | — | 5.1s | 0-cast #5: zero participation |
| **F37** | Ancient Protector | 95.7s | **318.5** | 67.5% | **`00:06.21`** | **30.1s** | Late pull; 0 SW:D in 95.7s; 5 MB; `00:27.22–00:36.57` (9.3s); 1 cancel |
| **F38** | Stone Giant | 26.2s | **330.2** | **53.6%** | **`00:05.27`** | 8.2s | Late 5.27s pull |
| **F39** | Druid of the Claw | 52.8s | 516.2 | 70.9% | `00:00.57` | **12.8s** | 0 SW:D in 52.8s; `00:18.45–00:28.27` (9.8s) |
| **F40** | Druid of the Claw | 33.9s | 500.4 | 75.5% | `00:02.13` | **11.2s** | 0 SW:D; wasted `IF→SW:P` (`00:11.62` = 0% crit bonus!) |

</details>

<details>
<summary>Boss GCD Cadence, Mind Flay Clip Buckets & Cooldown Drift (All 13 Bosses)</summary>

**Mind Flay Duration Buckets (248 Boss Casts → 500 Hits = 2.02 T/C, 244 Lost Ticks):** <1.00s: 3 (1.2%) · 1.00–1.99s: 31 (12.5%, worst F44 9, F27 5, F7 4) · 2.00–2.49s: 11 (4.4%) · **2.50–2.99s Death Zone: 93 (37.5%!!)** · 3.00–3.35s clean 3-tick: 58 (23.4%) · >3.35s (movement aborts): 52 (21.0%). Stopping just the 93 death-zone clips recovers 46,925+ boss dmg (+27.2+ DPS); matching #1's 3.00 T/C unlocks 123,115+ dmg (+71.3 DPS ceiling).

| Fight | GCDs (CPM) | Pure Idle (Canc) | MF H/C (T/C · 2.5–3s) | MB / SW:D (Avg CD) | DP Up% · SW:P (<21s) | IF Target | Worst Dead Gaps & Verified Cause |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | 48 (25.2) | 17.7s (0) | 46/20 (2.30 · 10) | 9/16 (11.0s) · 4/7 (30.7s) | 82.4% · 10 (4 / 5.30) | MF (clip 2.95s) | `00:49.16` (6.77s, Heaven's Wrath), `01:17.20` (4.15s), `00:55.93` (3.75s) |
| **F7** | 35 (28.5) | 2.6s (0) | 30/17 (1.76 · 7+4<2s) | 7/10 (8.8s) · 3/5 (26.1s) | 67.6% · 4 (1 / 3.75) | **0** | `01:00.62–01:04.30` (3.68s Mycosis); cleanest cadence, worst MF clips |
| **F9** | 62 (25.3) | 20.2s (0) | 54/26 (2.08 · 13) | 13/20 (9.8s) · 5/9 (30.0s) | 67.7% · 10 (3 / 3.90) | MB | `01:53.91` (7.93s), `02:11.46` (6.63s swap lag), `02:22.66` (6.44s) |
| **F14** | 63 (25.9) | 13.9s (2) | 62/26 (2.38 · 10) | 14/20 (8.2s) · 6/9 (25.9s) | 48.5% · 10 (4 / 6.00) | MB (`01:18.62`) | `01:31.29` (4.08s), `01:49.84` (4.04s), `00:56.93` (3.96s); 2 MB cancels |
| **F20** | 37 (23.8) | 26.0s (0) | 19/12 (1.58 · 4+3<2s) | 8/13 (9.3s) · 3/6 (24.0s) | 75.2% · 4 (0 / 6.75) | MB (`01:19.95`) | `01:07.31` (11.01s Collapsing Star), `01:29.39` (6.31s tail), `01:02.55` (4.77s) |
| **F24** | 78 (21.4) | **78.4s** (1) | 32/16 (2.00 · 3) | 16/30 (12.7s) · 7/13 (34.2s) | 30.3% · 24 (6 / 3.38) | MB (`00:56.46`) | `01:28.28` (9.70s), `01:47.98` (9.25s + 15.2s heal), `03:32.63` (7.42s), `01:39.57` (6.02s) |
| **F27** | 55 (25.7) | 19.7s (0) | 45/26 (1.73 · 7+6<2s) | 10/18 (11.6s) · 6/8 (23.7s) | 67.6% · 6 (3 / 5.83) | MB | `01:07.25` (4.66s traps), `00:32.62` (4.25s), `00:22.46` (4.23s idle), `00:59.71` (4.14s) |
| **F30** | 51 (25.3) | 22.0s (0) | 43/20 (2.15 · 8+3<2s) | 10/17 (10.3s) · 5/7 (23.2s) | **89.4%** · 10 (3 / 6.20) | MB | `00:00.00` (5.17s pull!), `00:36.96` (4.81s Wail), `01:39.34` (3.94s), `00:05.17` (3.54s) |
| **F36** | 33 (22.7) | 21.1s (0) | 27/13 (2.08 · 6) | 7/12 (9.7s) · 3/5 (21.1s) | 80.3% · 6 (4 / 4.83) | MB | `01:16.56–END` (13.15s tail / Wail `01:20.03`), `00:46.62` (6.05s swap), `00:59.23` (3.77s) |
| **F41** | 47 (21.5) | **44.8s** (1) | 26/13 (2.00 · 8) | 8/18 (13.0s) · 4/8 (42.4s) | 74.1% · 14 (7 / 2.71) | MB (`01:00.74`) | `01:49.64` (**19.55s** skipped 3rd Souls!), `00:30.97` (11.58s), `01:09.57` (10.08s), `00:48.72` (7.66s) |
| **F43** | 84 (20.7) | **117.4s** (8) | *(20/31/0 Holy)* | — | — | N/A (20/31/0) | 32 gaps (`03:30.93` 9.66s, `00:09.27` 6.42s, `02:52.96` 6.20s, `02:22.51` 6.08s); 8 heal cancels |
| **F44** | 100 (27.5) | 28.8s (0) | 66/37 (1.78 · 12+9<2s) | 22/30 (8.6s) · 11/13 (20.6s) | 78.6% · 16 (**11** / 4.31) | MB + MF (clip 2.89s) | `02:44.64` (6.93s), `02:10.47` (5.03s), `00:56.95` (4.83s), `03:03.96` (4.21s) |
| **F46** | 77 (21.5) | **71.6s** (2) | 50/22 (2.27 · 5) | 16/30 (12.4s) · 8/13 (28.7s) | 68.3% · 17 (**13** / 4.00) | 2× MB | `00:37.89` (11.35s), `02:14.62` (10.79s), `01:10.62` (8.61s), `02:25.41–02:38.62` (13.2s) |

</details>

<details>
<summary>Same-Raid Mirror Diff vs. Shadowform Oz & Slot-by-Slot Gear/Enchant Audit</summary>

#### Mirror Diff (14/3/34 Sammish ilvl 61→60 vs. 14/3/34 Shadowform Oz ilvl 62)

Oz won all 12 shared DPS bosses (+103.3 to +242.6 DPS; 647.7 vs. 465.5 DPS = **-182.2 DPS**): **~75–90 DPS (45%)** = gear/7–8 bare slots/expired oil/dead trinket/missing Mongoose & pots (-13.6% to -17.7% per-hit scaling), **~92–107 DPS (55%)** = MF clipping, 366.9s idle, 59 early SW:P overwrites, CD drift, VE openers & Shadowform drops.

| Metric (ALL Combat Unless Noted) | Sammish | Shadowform Oz | #1 Forever (F1 / F46) | Root Cause Attribution |
| :--- | :---: | :---: | :---: | :--- |
| **12-Boss DPS / Avg Parse** | 465.5 (23.9) | 647.7 (68.0) | 1,217.4 / 961.7 | -182.2 DPS mirror gap (406.2 incl. F43 Holy) |
| **SW:P** (Avg / C / H / DPS) | 382.7 / 256 / 1,125 (4.39) / 135.6 | 442.7 / 321 / 1,614 (5.03) / 224.1 | F1: 456.3 / 19 / 131 (6.89) / 529.6 | -13.6% SP deficit + 489 fewer ticks (early clips + low multi-DoT) |
| **Mind Flay** (Avg / C / H / DPS) | 482.7 / 396 / 799 (2.02) / 122.3 | 586.6 / 364 / 885 (2.43; F1 2.93) / 164.5 | F1: 668.1 / 17 / 51 (3.00) / 301.9 | +32 MORE casts than Oz for -86 FEWER hits (-17.7% hit + clipping) |
| **Mind Blast** (C / CPM / Avg) | 219 (4.53) / 1.1k | 294 (5.60) / 1.3k | F46: 20 (6.1) / 1.6k | -1.07 MB CPM (-19% volume) + -15% hit scaling |
| **Devouring Plague** (C / H / Up%) | 93 / 567 / 54.9% (269.6) | 109 / 721 / 67.5% (307.3) | F46: 8 / 61 / 93.9% (374.9) | -12.3% SP deficit + -12.6% uptime gap |
| **SW:D** (C / H / Avg / Miss%) | 96 / 91 / 1.2k (5.21% miss) | 99 / 98 / 1.3k (1.01% miss) | F46: 10 / 10 / 1.4k | Missed CDs F41/F46 + low Hit (zero-floor 17% cap) |
| **MSP / Mongoose / Active Trnk** | 0 / 0/13 / 0 | 12 / 13/13 / 20 (12 AW + 8 Eye) | Pots + Purging + Mongoose + AW + Icon | ~+80–110 DPS scaling & burst deficit |

#### Bare Gear & Enchant Audit (7 Bare Slots F1–F44 → 8 on F46)

| Slot | Equipped (F1–F44 → F46) | Current Enchant | Phase 1 BiS Upgrade (`ench=`) |
| :--- | :--- | :--- | :--- |
| **Head / Legs** | Magister Cowl (**ilvl 49**) / Magister's Leggings (61) | NONE / NONE | **Arcanum of Focus** (`ench=2544`, +8 SP each); replace Helm (Crown of Conviction/Hollow Queen/Spellweaver's) |
| **Neck / Wrist** | Anastari Heirloom (60) / Virtuous Wraps (65) | NONE / NONE | **Neck SP** (`ench=8218`, +6 SP) / **Bracer Greater SP** (`ench=7665`, **+16 SP**) |
| **Chest / Hands** | Garb of Endless Gleam (65) / Grimm's → Virtuous (55) | NONE / **Herbalism +5** (`ench=909`) → NONE | **Mystic Rugged Armor Kit** (`ench=8492`, +6 SP/+40 Armor each; AQ40 +20 Shadow Gloves is P2+) |
| **Feet / Back / Shld** | Maleki's (62) / Hide of the Wild (62) / Nathrezim (63) | NONE ×3 | **Boots Speed** (`ench=8737`, +8%) / **+10 SR Back** (`ench=13522`, replace heal cloak!) / **Dawn Mantle** (`ench=2488`/`ench=2486`) |
| **Weapon / OH / Rings** | Blade of New Moon (Revelation) + Penelope's Rose (+6 Int/+5 Spi) · Songstone / Fordring's Seal | Wizard Oil F1 → **OFF F24–F46!** | **2H Staff** (Key to the Kingdom / Soulrip Staff) + **+65 SP** (`ench=7662`) + **Wizard Oil** (`ench=2627`); replace heal ring (Signet of Darkhallow/Don Rodrigo's Pierce!) |
| **Trinkets** | Draconic Infused Emblem (63) + Zarla's Snack Pouch (55, 0 value) | F43: Burst of Knowledge | **Weakness Analyzer** + **Forest Icon** (swap **Rune of the Dawn** F36/F41, keep **Draconic** F44 Nythus, **Rune of Perfection** +10 Pierce) |

</details>

<details>
<summary>Disaster-Boss Forensics (F43 Holy Flex, F24, F46, F41, F36, F20, F44) & Talent Comparison</summary>

- **F43 Council (20/31/0 Holy Flex — 433.9 HPS, 18 Heal Parse):** Legitimately dual-specced (Soul Warding `sp=402000`, PoM `sp=1240827` 19 casts, Holy Binding `sp=1328570` 24 procs, Inspiration `sp=14893` 4.87%, T1 2P, Insight `sp=1299796` 22.2%, Sage's Tea `sp=1249927`), dedicated-healing Dis Enchanting (49 casts), Zhaadrom (11), and Dingyy Il (17), with 0 IF (100% standard in 20/31/0!) and 2 legit 26-mana Lesser Heal R1 (`sp=2050`) self-casts (`00:24.10`, `04:00.59`) forcing PoM bounces. Held back by: **117.4s pure idle (46.6%)** + 8 cancelled heals + +4.77s late start, **0 PoH R4** (`sp=10961`, 25.3% of #1 Dark Dawns hitting pets uncapped across 40 yds!), 24 downranked FH R5 (`sp=10915`) vs. FH R7 (`sp=10917`), only 10 Soul Warding PW:S (2.4 vs. #1's 6.9 CPM), PoM averaging 2.95 hits/cast (38.4% OH vs. #1's 4.62 / 8.3% OH), Burst of Knowledge held to `03:46.22`, 0% Inner Fire, 0 dispels across 2 casts (`01:51.23`, `02:41.82`), and 0-Heal Supreme Power flask. *(Hyjal Meta: 0/25 Top-25 guilds flex a 4th healer on Council.)*
- **F24 Ala'ro (7 parse, 264.0 DPS):** 0 food, expired oil, 0% Shadow Prot, 27.9s blackout (`01:47.98–01:57.24` 9.25s idle → `01:57.24–02:12.43` dropped Shadowform for 1 Renew + 4 GH on Ala'ro → 3.48s idle), 78.4s pure idle, 30.3% DP.
- **F46 Wild King (10 parse, 423.8 DPS):** 0 food/oil, 8 bare slots (ilvl 60), +3.38s VE opener, 71.6s idle (11.35s/10.79s/8.61s + 13.2s stutter), 6× VE, 13/17 early SW:P, 1 Wild Spirit SW:P (0 Silken Tomb), 75.7s SW:D drought.
- **F41 Kathris (14 parse, 394.2 DPS) & F36 Gharalis (14 parse, 445.5 DPS):** Missing Rune of the Dawn on both; F41 lost 48.9s in 4 gaps (19.55s at `01:49.64–02:09.19` skipped all 3rd-wave Souls!), 69.7s SW:D drought; F36 ate 8s Piercing Wail (`01:20.03`) → 13.15s tail gap + 6.05s swap lag + 28.6% MB miss (2/7) + 4/6 early SW:P.
- **F20 Priestess (21 parse, 404.8 DPS) & F44 Nythus (24 parse, 574.2 DPS):** F20 dropped Shadowform twice (`00:24.16`, `00:47.30`) for 70.1%-OH Renew (568 eff. heal) + 11.01s Collapsing Star blackout + 6.31s tail; F44 kept Sage's Tea, logged 31 dagger swings (156 dmg) + 6 WF procs (582 dmg), clipped 21/37 MFs (incl. `03:08.17` `IF→MF`), and overwrote 11/16 SW:P early.

| Talent (`sp=`) | Sammish (14/3/34) | Hyjal 15/3/33 (17.3%) | #1 Jroo (16/0/35) | #1 Jake (14/3/34) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Silence** (`sp=15487`) | 1/1 | 0/1 | 0/1 | 0/1 | Dead point (0 interrupts in 38 fights) |
| **Early Demise** (`sp=1310076`) | 0/2 | 0/2 | 2/2 | 1/2 | Free direct swap from Silence (+15%–30% SW:D crit ≤20%) |
| **Mental Strength** (`sp=18551`) | 2/5 | 3/5 | 5/5 | 2/5 | Scales total Int (59.2 Int = 1% crit); clean 15/3/33 upgrade |
| **Twilight Focus** (`sp=14913`) | 3/3 | 3/3 | 0/3 | 3/3 | Keep 3/3 (70% pushback resist) unless full parse mode |
| **Improved Mind Blast** (`sp=15273`) | 4/5 | 4/5 | 4/5 | 4/5 | Mandatory 4/5 (never 5/5!)—locks 6.0s CD = 2× full MF |

</details>
