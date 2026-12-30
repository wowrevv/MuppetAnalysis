# Dis Enchanting — Affliction Warlock Hyjal Summit Review

**Verdict:** You walked out of Hyjal with **0 deaths across 38 fights, 95.9% true channel-aware boss busy efficiency, four 80–85 parses** (85 Bandalar, 82 Wild King within 70.3 DPS of ilvl 62 mirror Lockbron James), better Wrack channel length than your mirror (3.74 vs. 3.24 ticks/cast), and a raid-saving 0.084s-reaction F43 Council Demo Warlock-tank carry. The only things holding you at 605.6 Boss DPS (658.4 across 12 Affliction bosses, 56.2 avg parse) are **0 permanent enchants across all 10 slots** (+121 SP left in town while literally named Dis Enchanting) in ilvl 36 quest shoulders, forgetting Major Spellstone across F1–F24, opener/CD/potion leaks (including a `00:00.11` full-mana F46 opener tap and triple-tapping inside F44 Unstable Dream), and spending 52.2% of trash GCDs on zero-damage casts.

## Priority Fixes

1. **Enchant all 10 bare slots & apply Major Spellstone before F1 (+100–130 Boss DPS):** **Proof:** Zero permanent enchants across all 10 slots left +121 SP and resistances in town (wearing ilvl 36 Berylline Pads and ilvl 52 Robes of Servitude), while exact 1.500s instant GCDs on F1–F24 jumping to 1.471s on F27–F46 prove Major Spellstone (`item=13603`, `ench=8061`, +21 Shadow SP / +2% Haste) was missing for the first six bosses. **Fix:** Apply Phase 1 BiS enchants (`ench=7662` +65 SP 2H, `ench=7665` +16 SP Bracers, `ench=2544` +8 SP Head/Legs, `ench=8218` +6 SP Neck, `ench=8492` +6 SP Chest/Hands/Feet or `ench=8737` +8% Speed Boots, `ench=1888` +5 All Res Cloak, `ench=2486`/`ench=2488` Shoulders), stack Major Spellstone with Phase-1 BiS Wizard Oil (`ench=2627`) before pull 1 (swap Major Firestone `item=13701`, `ench=1825` on F43/Hellfire cleave), and replace Berylline Pads and Robes of Servitude ASAP.
2. **Adopt the `aff_wrack` opener—pre-cast Shadow Bolt, open CoE GCD #1, and delete full-mana opener taps (+20–35 Opener DPS):** **Proof:** You fired 0/12 pre-cast Shadow Bolts (despite nailing -4.0s Soul Fire landing at `00:00.30` on F43), delayed Curse of the Elements (`sp=1311680`) to GCD #3–#5 on 12/13 bosses (+2.98s to +7.82s onto a Foglurker on F30!), and opened F46 with a full-mana Life Tap at `00:00.11` (plus a `00:05.98` GCD #5 tap inside Analyzing Weaknesses on F1). **Fix:** Pre-cast Shadow Bolt R9 (`sp=11661`) at -3.0s, press CoE at 0.0s on the primary boss (`CoE → Amp+BoA → Corr → SL → AW+MSP → Wrack`), and never press Life Tap in the first 15s.
3. **Protect the 20s Weakness Analyzer loophole & cut premature Death Coils (+15–25 Boss DPS):** **Proof:** Popping Weakness Analyzer (`item=272438`, `sp=1291101`) at `00:00.00` on F1/F7 wasted 6.0–7.5s pre-Wrack, direct crits shattered it in 1.09s on F43 (`00:00.49`) and 9.03s on F44 (`00:13.65` Nightfall SB crit), and premature Death Coils risked AW on F20 (`00:22.18`) and clipped F27 Wrack #2 at 1.45s (`00:14.06`). **Fix:** Trigger Weakness Analyzer right after Siphon Life (+5.88s), hold Shadow Trance procs (10s window) until AW expires (periodic DoTs/Wrack crits never consume it), and stop firing mid-window Death Coils.
4. **Double-pot Major Spellblasting & pre-pot Elemental Purging at -120s (+25–40 Boss DPS):** **Proof:** You used only 7 Major Spellblasting Potions (`item=250937`, `sp=1251932`) vs. Lockbron's 17 (0 on F1/F7/F9/F24/F30/F43; Restore Mana `sp=17531` at `00:59.85` on F1; late on F20 `00:18.37`, F36 `00:53.85`, F41 `00:10.63`, F44 `01:47.55`, F46 `00:20.52`), skipped Potion of Elemental Purging (`item=250954`, `sp=1252558`, +105 SP vs. Elementals) on F7, and drank it mid-fight on F30 (`00:23.46`) locking out MSP. **Fix:** Pre-pot 5m Elemental Purging at -120s on F7/F9/F30/F43 so Cat 4 resets before pull, pop MSP #1 at +5.88s and #2 at `~02:06` on all 3m+ bosses (or sync with `~01:25` Dreamless Waking on F44).
5. **Slash Life Tap bloat (202 casts) with Dark Runes & ban Unstable Dream tapping (+20–30 Boss DPS):** **Proof:** You spent 204.0s on boss Life Taps (`sp=11689`, 136 boss / 202 total vs. Lockbron's 147, using only 3 Dark Runes `sp=27869` vs. 13), including triple-tapping at `00:55.89`/`00:57.21`/`00:58.45` 30ms into F44 Unstable Dream (`sp=1270810`, +1000% mana regen!), 19 multi-tap chains (20 taps on F46 vs. #1's 6), and pointless end-of-fight taps (F9 `02:27.60`, F36 `01:28.34`, F44 `03:37.03`). **Fix:** Pop off-GCD Dark/Demonic Rune (`sp=27869`/`sp=16666`) on every 2m CD, never tap during Unstable Dream or <6s TTD, and always chain Life Tap immediately after a full 6.0s Wrack so 5-Second-Rule Spirit regen ticks free.
6. **Overhaul F24 Restoration of Ala'ro (12 parse → +200+ DPS):** **Proof:** You poured 38/121 casts into Crystallize-shielded (`sp=1293889`) Elder Minderel (Death Coil hit for 8!), burned 58.5s on 17 CoEs + 22 Life Taps (with a 2.81s idle gap mid-quad-tap at `01:22.26`), dropped BoA to 33.4%, drank 0 MSPs, and clipped 3 late Hellfires (`02:48.03`) to 5 ticks (5.7 DPS). **Fix:** Swap off Crystallize immediately, keep >90% BoA on kill targets, double-pot MSP, and channel full Hellfires on grouped add waves.
7. **Fix F36 Gharalis (32 parse) & pack mandatory Hyjal creature-type trinket swaps (+30–45 DPS on Undead/Dragonkin):** **Proof:** On F36 you sat the full 8.01s Piercing Wail (`sp=1287735`, `01:20.03–01:28.34`) with Human Will to Survive (`sp=1259718`) ready then Life Tapped 1.37s pre-kill, skipped ready AW (`00:23.8`), held Amplify Curse to `01:15.75`, cast 3 low-value Shadow Wards (`sp=11740`) at 55 DTPS, dropped SL to 66.9%, and camped Cleansed Vilebranch Icon (`item=270276`, +24 SP) on Undead F36/F41 where 95% of Top-20 wear Rune of the Dawn. **Fix:** Break Piercing Wail and Tortured Mind (`sp=1289435`) instantly with Will to Survive, equip Rune of the Dawn (`item=19812`, +46 SP) on F36/F41 and Draconic Infused Emblem (`item=22268`, +70 SP) on F44 Nythus, unequip Forest Icon inside Barrow Deeps, and grab Old Gloomlurker Eye (`item=278419`, +35 SP) for F7/F30.
8. **Strip `/stopcasting` from your F43 Devour Magic macro & spend Decimation procs (+100+ Council DPS):** **Proof:** 13 of 23 cancelled F43 casts (21 Searing Pain, 2 Immolate = ~26s lost) aborted at the exact instant Zhaadrom cast Devour Magic (`sp=19736`, `00:21.62` through `03:59.30`), while 15 Decimation procs (`sp=440873`, 77.0s uptime) yielded only 2 in-fight Soul Fires (plus 14.3% SP / 15.4% Immolate misses without Suppression). **Fix:** Use clean `/cast [@player] Devour Magic` with no `/stopcasting`, fire hasted 2.4s Soul Fires on Decimation procs, and run Elixir of Fire Power + MSP (or the 0/31/20 Hellfire-tank build) when tanking Starsong.
9. **Stop burning 52.2% of trash GCDs on zero-damage casts (-364.5 DPS vs. mirror):** **Proof:** 253 trash GCDs dealt 0 damage—130 CoEs, 66 Life Taps, 35 Drain Souls (563 dmg total), and 20 mid-combat Unending Breath (`sp=5697`) / Detect Invisibility (`sp=11743`) casts (F3 `00:05.95` on Pikz Xo, 6× F22, 2× F29, 6× F37)—plus 4 zero-DPS pulls (F15, F29, F33, F35), 5–8s late entries (F19 `00:07.74`, F28 `00:06.47`, F37 `00:05.32`), and -33.9% fewer Hellfire hits than Lockbron on identical 49 casts (1,471 vs. 2,224). **Fix:** Cut mid-combat UB/DI and short-mob Drain Soul/CoE spam, Corruption top 2–3 mobs, and channel positioned Hellfires on stacked packs.
10. **Finish stacking consumables, trim <3s Wrack clips & check pre-pull buffs (+20–30 Boss DPS):** **Proof:** You dropped Well Fed (`sp=1249520`) on F44 Nythus, missed Gift of the Wild (`sp=21850`) on F1–F24 (6 bosses!), ran 0 Elixir of Fire Power (`item=6373`, `sp=7844`, +10 Fire SP), 0 Cerebral Cortex (`item=8423`, `sp=10692`), 0 Phalanx (`item=250329`, `sp=1250920`), 0 Greater Mageblood (`item=250341`, `sp=1250948`), 0 Oil of Immolation (`sp=11350`) / SAF-T Clever Dynamite (`sp=1269282`), clipped 66/187 Wracks <3s (plus double-pressed F46 Hellfire at `00:31.21`/`00:32.68`), and missed 14–29% of Shadow Bolts below Forever's zero-floor 17% Spell Hit cap. **Fix:** Stack Fire Power/Cortex/Phalanx/Mageblood/Rumsey + Oil/Dynamite (skip melee-only Dragonbreath Chili), verify Well Fed/GotW/Burning Shadow (`sp=18789`) pre-pull, request party Concentration Aura (`sp=19746`) for pushback (note Moonkin/LotP share the same +3% raid-wide crit), and only clip Wrack at ≥2 ticks when Corruption or BoA drops.

## What You Nailed

- **95.9% True Channel-Aware Boss Efficiency & 0 Deaths:** Held 98.2% (F1), 97.5% (F7), 99.1% (F9), 99.0% (F14), and 98.9% (F44) true busy uptime with 0 deaths across all 38 fights.
- **Heroic F43 Council Demo Warlock-Tank Carry:** Dual-specced Demonology (Soul Link `sp=25228`, Demonic Pact `sp=425464`, Demonic Knowledge `sp=412732`), nailed -4.0s pre-cast Soul Fire (`00:00.30`), tanked Lady Starsong at 532.4 DTPS with 0 deaths, and devoured 15/15 Moonfires in 1,261ms (0.084s avg).
- **Four 80–85 Parses Unenchanted in ilvl 36 Shoulders:** Posted 85 Bandalar, 82 Wild King (within 70.3 DPS of ilvl 62 Lockbron), 81 Decay, and 80 Gloomlurker with clean pre-summoned outdoor Infernos (`sp=1122`, 141.4 F1 / 116.7 F46 DPS, preserving Imp Burning Shadow `sp=18789`) and blistering Will to Survive breaks (0.357s F24, 0.262s F46).
- **Superior Wrack Channel Length & Core Elixir Discipline:** Beat Lockbron on Wrack ticks/cast (3.74 boss / 3.53 ALL vs. 3.24 ALL), fired 0 hard-cast Shadow Bolts (66/74 = 89.2% Nightfall, 12/12 F46, 7/7 F44), kept 13/13 Supreme Power (`sp=17628`) + Shadow Power (`sp=11474`) + GAE (`sp=17539`) + Mongoose (`sp=17538`), and landed smart off-target Bane of Doom (`sp=603`, 11.0k crit on F30 Foglurker).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **976.0** | 85 | 1,471.6 | 98.2% | Pre-Inferno (141.4 DPS), 0 gaps; no Spellstone, AW 7.5s early, ManaPot |
| **F7** | Ancient of Decay | 1:13.7 | **780.3** | 81 | 1,340.5 | 97.5% | 4.09 Wrack T/C, 0 gaps; skipped Elem Purging & MSP, no Spellstone |
| **F9** | Time-Lost Battalion | 2:29.3 | **514.4** | 37 | 920.7 | 99.1% | 13 Life Taps (19.5s + `02:27.60`), 0 MSP w/ open CD, 82.3% BoA |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **735.9** | 63 | 1,131.6 | 99.0% | Off-target BoD (72.4 DPS) + Rune; 0 Stormwraith DoTs in 25s; 8/20 clips |
| **F20** | Priestess of the Eclipse | 1:35.7 | **588.6** | 45 | 1,210.9 | 95.9% | 4.00 Wrack T/C; late MSP (`00:18.37`), early DC (`00:22.18`), no Spellstone |
| **F24** | Restoration of Ala'ro | 3:44.1 | **360.7** | 12 | 1,049.4 | 96.3% | 38 casts into Crystallize (DC hit 8!), 17 CoE + 22 LT, 33.4% BoA |
| **F27** | Tracker Stillwind | 2:10.9 | **655.0** | 56 | 1,142.6 | 95.2% | Spellstone ON (1.471s GCD!) + #1 CD sync; 1.45s Wrack clip into DC |
| **F30** | Old Gloomlurker | 2:03.2 | **731.4** | 80 | 1,286.0 | 96.4% | 11.0k Foglurker BoD crit; late `00:01.95`, CoE on add, mid-fight Elem Purging |
| **F36** | Gharalis the Abyssal | 1:29.7 | **572.7** | 32 | 1,049.7 | 88.4% | Sat 8.01s Piercing Wail w/ racial ready; 0 AW, late Amp, no Dawn |
| **F41** | Kathris the Haunted | 2:13.8 | **655.6** | 67 | 1,114.9 | 92.1% | 4.24 Wrack T/C (209 DPS); 9.31s CC gaps, late MSP (`00:10.63`), no Dawn |
| **F43** | Council of Thorns* | 4:11.9 | **243.3** | 34 | 1,814.0 | 89.1% | Heroic Demo tank (532.4 DTPS, 0.084s Devour); 23 cancels, 2/15 Decimation SFs |
| **F44** | Nythus the Dreambound | 3:42.2 | **747.1** | 57 | 1,209.0 | 98.9% | 4.00 Wrack T/C, 4 Hellfires; no food, AW eaten 9.03s, Unstable Dream 3× LT |
| **F46** | The Wild King | 3:40.1 | **736.7** | 82 | 1,085.6 | 96.2% | Within 70.3 DPS of Lockbron, 12/12 NF; `00:00.11` pull LT, 20 taps, 1 MSP |
| **BOSS** | **All 13 Bosses** | **33:00** | **605.6** | **56** | **1,217.4** | **95.9%** | **658.4 across 12 Aff bosses (-190.4 vs Lockbron); 0 deaths, 0 perm enchants** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **427.5** | — | **792.0** | **90.1%** | **52.2% (253) zero-dmg GCDs: 130 CoE, 66 LT, 35 DS, 20 UB/DI, 4 zero-DPS** |

*\*F43 dual-specced Demonology to tank Lady Starsong. Active column shows true channel-aware busy % (WCL Active: 97.1% bosses / 78.4% trash). Trash bench = mirror Lockbron James.*

## Opener & Prep Checklist

**Sim APL Opener (`aff_wrack.apl.json`):** `-120s Elem Purging` (Elementals) → -60s Imp Burning Shadow (`sp=18789`) + Wizard Oil + Major Spellstone + outdoor Inferno → `-3.0s Shadow Bolt R9 → 0.0s CoE → 1.47s Amp+BoA` (only snapshot!) `→ 2.94s Corruption → 4.41s Siphon Life → 5.88s AW+MSP → 6.0s Wrack` (hold Shadow Trance during AW!). *F43 Demo tank:* `-4.0s Soul Fire → 0.0s CoE → BoD → SP`.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:00.00` Amp+BoA | AW `00:00.00` (7.5s early) · 0 MSP | C | Full-mana `00:05.98` LT; 0 pre-SB; CoE GCD #3; no Spellstone |
| **F7** Decay | `00:00.00` Amp+BoA | AW `00:00.00` (6.0s early) · 0 Pot | C+ | Missed +105 Elem Purging & MSP; CoE GCD #3; no Spellstone |
| **F9** Battalion | `00:00.11` Amp+BoA | Pre-Elem Purging · 0 MSP (CD open!) | B- | Left free MSP unused; CoE GCD #3; 0 pre-SB; no Spellstone |
| **F14** Sylvestris | `00:00.44` Amp+BoA | AW `00:06.13` · MSP `00:07.26` | B | CoE GCD #4 (`00:04.95` post-Corr miss); 0 Stormwraith DoTs in 25s |
| **F20** Priestess | `00:00.85` Amp+BoA | AW `00:05.41` · MSP `00:18.37` (late) | C+ | Delayed MSP 12s (clipped Wrk #2/#3); `00:22.18` DC inside AW |
| **F24** Ala'ro | `00:01.73` Amp+BoA | AW `00:06.08` (6.2s early) · 0 MSP | D | 4 GCDs + Amp on Minderel; double-CoE Sylandris; no Spellstone |
| **F27** Stillwind | `00:00.65` Amp+BoA | AW `00:05.18` · MSP `00:06.20` (best!) | B- | Spellstone ON; ruined A- sync by clipping Wrk #2 at 1.45s for `00:14.06` DC |
| **F30** Gloomlurker | `00:01.95` BoA | AW `00:06.10` · Elem `00:23.46` (mid!) | D | Slowest pull; Amp at `01:43.65`; `00:07.82` CoE on Foglurker; late Wrk |
| **F36** Gharalis | `00:01.40` BoA | 0 AW (rdy `00:23.8`) · MSP `00:53.85` | D- | Zero CDs for 53.8s; Amp at `01:15.75`; `00:13.36` Shadow Ward; no Dawn |
| **F41** Kathris | `00:00.80` Amp+BoA | AW `00:05.24` · MSP `00:10.63` (late) | B- | Clipped Wrk #1 at 4.01s for `00:10.70` SB; `00:16.73` Ward; no Dawn |
| **F43** Council* | `00:00.30` Soul Fire | AW `00:00.49` (eaten 1.09s!) · 0 MSP | C+ | Only pre-cast + GCD #1 CoE (`00:00.42`); AW shattered; 3 opener SP cancels |
| **F44** Nythus | `00:01.73` Amp+BoA | AW `00:06.06` (eaten 9.03s) · MSP `01:47.55` | D | 0% food; `00:13.65` SB crit killed AW; skipped opener + Dreamless MSP |
| **F46** Wild King | `00:00.11` Life Tap! | AW `00:06.09` · MSP `00:20.52` (late) | C+ | Opened final boss w/ full-mana LT; late MSP lost pot #2; double HF `00:31.21` |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Elixirs** | 13/13 Supreme Power + Shadow + GAE + Mongoose | Keep all 4; add **Elixir of Fire Power** (`sp=7844`, +10 Fire SP), **Cerebral Cortex** (`sp=10692`, +25 Int), **Phalanx** (`sp=1250920`), **Greater Mageblood** (`sp=1250948`, +20 MP5), **Rumsey Rum** (`sp=25804`) |
| **Weapon Imbues** | Wizard Oil (`ench=2627`) · Spellstone off F1–F24 | Keep **Wizard Oil** (P1 Slot-A BiS; Brilliant is P2+) + stack **Major Spellstone** (`ench=8061`) from F1 (**Major Firestone** `ench=1825` on F43/Hellfire) |
| **Food & Raid Buffs** | 12/13 +28 SP (`sp=1249520`, 0% F44) · 0% GotW F1–F24 | Refresh food before F44; verify **GotW** (`sp=21850`) + Imp **Burning Shadow** (`sp=18789`) pre-pull; request party **Concentration Aura** (`sp=19746`; LotP/Moonkin share identical +3% crit) |
| **Pots, Runes & AoE** | 7 MSP · 2 Elem Purging · 3 Runes · 0 Oil/Dyn | **16–17 MSP** (`sp=1251932`, 2× on 3m+ fights), **-120s Elem Purging** (`sp=1252558`, F7/F9/F30/F43), **Dark/Demonic Rune** every 2m, **Oil of Immolation** (`sp=11350`) / **SAF-T Dynamite** (`sp=1269282`; skip Chili) |
| **Swap Trinkets** | Weakness Analyzer + Cleansed Vilebranch Icon | Keep Forest Icon on neutral Hyjal bosses (**unequip in Barrow Deeps!**); swap **Rune of the Dawn** (`item=19812`, +46 SP, 95% Top-20) on F36/F41, **Draconic Emblem** (`item=22268`, +70 SP) on F44, target **Gloomlurker Eye** (`item=278419`) |
| **Enchants & Gear** | 0/10 perm enchants · ilvl 36 Shoulders · ilvl 52 Chest | Enchant **all 10 slots** (+121 SP + Res: `ench=7662`/`ench=7665`/`ench=2544`/`ench=8218`/`ench=8492`/`ench=8737`/`ench=1888`/`ench=2486`); replace Berylline Pads, Robes of Servitude, and rings (good Rivendare → Unicorn swap for F46) |
| **Talents** | Affliction 35/11/5 · Demo dual-spec F43 | **100% BiS Affliction** (94.2% Hyjal / 99.4% Barrow Top-20); optional **0/31/20 Hellfire-Tank** (Intensity 3/3 + Conc Aura = 100% pushback immunity) for F43 |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (427.5 DPS vs. Mirror 792.0 · 253 Zero-Dmg GCDs)</summary>

253 of 485 trash GCDs (52.2%) dealt 0 damage: 130 CoEs, 66 Life Taps, 35 Drain Souls (563 dmg total), and 22 utility casts (11 Unending Breath `sp=5697`, 9 Detect Invisibility `sp=11743`, 1 Demon Armor, 1 Felsteed), plus 4 zero-DPS pulls (F15, F29, F33, F35).

| Fight | Trash Pull | Dur | DPS | Active (Busy) | 1st Cast | Zero-Dmg Casts (CoE/LT/DS/Util) | Forensic Callout |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 338.2 | 82.1% (89.0%) | `00:05.95` | 1 / 3 / 2 / 1 | Opened pull casting Unending Breath on Pikz Xo; 1 HF |
| **F4** | Druid of the Claw | 115.9s | 431.9 | 96.3% (92.6%) | `00:01.57` | 13 / 7 / 2 / 0 | 22/47 zero-dmg GCDs (33s); 3 Hellfires |
| **F5** | Druid of the Claw | 25.7s | 345.5 | 84.1% (93.3%) | `00:00.81` | 3 / 2 / 2 / 0 | 7/13 zero-dmg casts; 0 Hellfire |
| **F6** | Druid of the Claw | 71.4s | 502.6 | 75.9% (94.4%) | `00:01.67` | 8 / 2 / 2 / 2 | Mid-combat DI (`00:45.04`) & UB (`00:46.51`); 3 HF |
| **F10** | Huntress | 3.2s | 70.4 | 0.0% (63.6%) | `00:01.17` | 0 / 0 / 2 / 0 | Only 2 Drain Soul shard snipes |
| **F11** | Blackthorne Sentinel | 39.4s | **696.3** | 83.5% (91.1%) | `00:03.08` | 4 / 0 / 0 / 0 | Best trash pull: 0 LT/DS/Util, 2 clean Hellfires |
| **F12** | Druid of the Claw | 38.9s | 481.1 | 91.4% (99.2%) | `00:00.19` | 5 / 1 / 2 / 1 | Mid-pull Demon Armor refresh; 1 HF |
| **F13** | Druid of the Claw | 56.8s | **653.3** | 93.5% (97.6%) | `00:01.24` | 8 / 5 / 0 / 0 | Strong 3-Hellfire cleave despite 8 CoEs |
| **F15** | Starsong / Pack | 11.7s | **0.0** | 0.0% (25.9%) | `00:05.94` | 0 / 0 / 0 / 1 | Zero-DPS #1: only Summon Felsteed at `00:05.94` |
| **F16** | Starsong / Pack | 17.1s | 369.6 | 81.8% (94.2%) | `00:00.99` | 0 / 1 / 1 / 0 | Clutch Will to Survive on Heavy Stomp |
| **F17** | Blackthorne Sentinel | 28.9s | 553.2 | 62.7% (88.0%) | `00:03.37` | 4 / 0 / 0 / 0 | Late entry (`00:03.37`), 4 CoEs before 1 HF |
| **F18** | Ancient Protector | 30.4s | 262.5 | 76.0% (88.9%) | `00:03.32` | 3 / 2 / 3 / 0 | 8/14 zero-dmg casts; 0 HF |
| **F19** | Elder Frostsaber | 83.8s | 336.6 | 58.4% (86.4%) | **`00:07.74`** | 12 / 7 / 2 / 2 | Worst pull entry + UB/DI (`00:31.97`/`00:33.47`); 23/36 zero-dmg |
| **F22** | Snow Giant | 159.4s | 332.5 | 58.7% (88.9%) | `00:01.90` | **18 / 13 / 7 / 6** | Biggest sink: 44/70 (62.9%) zero-dmg incl. 6 UB/DI (`00:57.41–01:55.53`) |
| **F23** | Stone Giant | 44.6s | 550.8 | 93.0% (97.7%) | `00:00.99` | 5 / 2 / 1 / 0 | Clean 97.7% busy + Will to Survive on Heavy Stomp; 2 HF |
| **F25** | Blackthorne Ranger | 34.5s | 481.5 | 59.2% (92.3%) | `00:02.64` | 5 / 3 / 1 / 0 | 9/14 zero-dmg casts; 2 Hellfires salvaged DPS |
| **F26** | Snow Giant | 16.7s | 536.7 | 87.0% (92.3%) | `00:01.28` | 1 / 0 / 1 / 0 | Clean short pull |
| **F28** | Starsong / Pack | 111.9s | 440.2 | 75.8% (86.0%) | **`00:06.47`** | 12 / 7 / 1 / 0 | Late entry + 20/45 zero-dmg casts; 5 Hellfires |
| **F29** | Gloomlurker Trash | 8.7s | **0.0** | 0.0% (95.4%) | `00:00.40` | 1 / 0 / 0 / 2 | Zero-DPS #2: 2× Unending Breath (`00:00.40`, `00:01.90`) + 1 CoE |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0.0% (0.0%) | — | 0 / 0 / 0 / 0 | Zero-DPS #3: 0 casts |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0.0% (29.7%) | `00:00.92` | 0 / 0 / 0 / 1 | Zero-DPS #4: only Detect Invisibility at `00:00.92` |
| **F37** | Ancient Protector | 95.7s | 348.7 | 78.9% (91.7%) | **`00:05.32`** | **11 / 7 / 3 / 6** | Late entry + 6 UB/DI (`00:31.96–01:21.60`) = 27/46 (58.7%) zero-dmg |
| **F38** | Stone Giant | 26.2s | 504.5 | 89.2% (97.0%) | `00:00.79` | 2 / 0 / 2 / 0 | Clean fast opener |
| **F39** | Druid of the Claw | 52.8s | 502.5 | 91.6% (95.2%) | `00:01.07` | 8 / 4 / 0 / 0 | 12/20 zero-dmg casts; 2 Hellfires carried |
| **F40** | Druid of the Claw | 33.9s | **605.0** | 82.6% (92.7%) | `00:02.48` | 6 / 0 / 1 / 0 | Strong finish w/ 2 clean Hellfires |

</details>

<details>
<summary>Boss Channel-Aware GCD Cadence, Spellstone Proof, Wrack Clips & CD Drift (All 13 Bosses)</summary>

True Dead Gaps (>2.5s) subtract full active channels (Wrack up to 6.0s, Hellfire up to 15.0s) and hard-cast durations: only 32.54s across 13 bosses (~23.9s boss CC, ~8.7s slop), plus ~26s lost to 23 cancelled casts on F43. All 66 boss Shadow Bolts were instant Shadow Trance procs (0 hard-cast). **Spell Hit Alert:** Forever removed the 1% miss floor (17% cap = 12% gear Hit w/ 5/5 Suppression), causing SB misses (F7 25.0%, F30 20.0%, F41 28.6%, F44 14.3%), Corr resists (F14 `00:01.94`, F36 `00:22.35`), and F43 threat misses (14.3% SP 8/56, 15.4% Immolate 2/13). **Pandemic 200%-Crit Tick Proof:** Normalized Corr/Wrack base ticks (F1 235.1/308.7, F14 240.0/311.6, F20 253.8/315.9 → post-Spellstone F27 259.7/323.9, F36 277.8/341.7, F41 267.7/332.7, F44 267.3/333.7, F46 262.0/337.3) confirm Imp Burning Shadow (`sp=18789`) stayed active all raid—even after F43 Felhunter swap!

| Fight | GCDs (WCL / Busy) | Inst GCD (Stone) | Wrack H/C (Full / <3s) | LT (CPM) / NF→SB | AW (Dur) / MSP | Amp / Rune | True Dead Gaps >2.5s & Cause |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **F1** | 50 (97.8 / 98.2%) | 1.500s (OFF) | 33/10 (3.30 · 2/5) | 7 (3.6) · 5→4 | `00:00.00` (20.0s) · 0 (Mana `00:59.85`) | `00:00.00` / 1 (`00:57.40`) | None (0.00s) |
| **F7** | 28 (96.8 / 97.5%) | 1.500s (OFF) | 45/11 (4.09 · 5/4) | 2 (1.6) · 6→4 | `00:00.00` (20.0s) · 0 (0 Elem!) | `00:00.00` / 0 | None (0.00s) |
| **F9** | 67 (91.3 / 99.1%) | 1.500s (OFF) | 53/15 (3.53 · 7/5) | **13** (5.2) · 6→5 | On 6m CD · 0 (CD open!) | `00:00.10` / 0 | None (0.00s); 5 double-taps + `02:27.60` pre-death tap |
| **F14** | 66 (98.1 / 99.0%) | 1.500s (OFF) | 72/20 (3.60 · 4/8) | 6 (2.4) · 12→10 | `00:06.13` (20.0s) · `00:07.26` | `00:00.44` / 1 (`01:33.23`) | None (0.00s) |
| **F20** | 37 (96.9 / 95.9%) | 1.500s (OFF) | 48/12 (4.00 · 6/4) | 6 (3.8) · 3→3 | `00:05.41` (20.0s) · `00:18.37` | `00:00.61` / 0 | `01:13.97–01:16.57` (2.59s, Collapsing Star / Umbral Collapse) |
| **F24** | 118 (98.2 / 96.3%) | 1.500s (OFF) | 49/17 (2.88 · 3/7) | **22** (5.9) · 2→2 | `00:06.08` (20.0s) · 0 (2 missed) | `00:01.41` / 0 | `01:22.26–01:25.08` (2.81s slop inside quad-LT `01:19–01:29`) |
| **F27** | 50 (97.4 / 95.2%) | **1.471s (ON)** | 73/19 (3.84 · 6/5) | 6 (2.8) · 4→4 | `00:05.18` (20.0s) · `00:06.20` | `00:00.64` / 0 | `01:36.15–01:39.44` (3.28s dodging Freezing Trap) |
| **F30** | 60 (96.7 / 96.4%) | **1.471s (ON)** | 49/15 (3.27 · 3/7) | 8 (3.9) · 5→5 | `00:06.10` (20.0s) · 0 (Elem `00:23.46`) | `01:43.65` / 0 | None (0.00s; minor 1.98s at `00:37.39`) |
| **F36** | 34 (94.0 / 88.4%) | **1.471s (ON)** | 42/9 (4.67 · 6/3) | 4 (2.7) · 4→3 | 0 (rdy `00:23.8`) · `00:53.85` | `01:15.75` / 0 | `01:20.20–01:28.34` (8.14s Piercing Wail w/ racial ready → LT!) |
| **F41** | 50 (97.8 / 92.1%) | **1.471s (ON)** | 72/17 (4.24 · 7/4) | 5 (2.2) · 8→7 | `00:05.24` (20.0s) · `00:10.63` | `00:00.78` / 0 | `00:34.08` (2.84s) & `01:14.95` (6.47s): Tether/Tortured Mind/Soul Rip |
| **F43** | 126* (99.0 / 89.1%) | 1.500s (Demo) | Demo Tank | **25** (6.0) · — | `00:00.49` (**1.09s!**) · 0 | N/A / 0 | 23 cancelled casts (13 via Devour macro = ~26s lost) |
| **F44** | 85 (99.4 / 98.9%) | **1.471s (ON)** | 104/26 (4.00 · 10/9) | 12 (3.2) · 7→7 | `00:06.06` (**9.03s!**) · `01:47.55` | `00:01.73`, `03:15.98` / 0 | None (0.00s); 3× LT inside Unstable Dream (`00:55.89–00:58.45`) |
| **F46** | 104 (98.2 / 96.2%) | **1.471s (ON)** | 59/16 (3.69 · 6/5) | **20** (5.5) · 12→12 | `00:06.09` (20.0s) · `00:20.52` | `00:00.98`, `03:01.91` / 1 (`03:09.34`) | `02:19.61–02:26.01` (6.41s, Screech while racial on CD from `01:25.20`) |

*\*Excludes 15 off-GCD Zhaadrom Devour Magic (`sp=19736`) casts.*

</details>

<details>
<summary>Same-Raid Mirror Diff vs. Lockbron James (ALL Combat) & 10-Slot Enchant Sheet</summary>

#### Mirror Ability Diff (Dis Enchanting ilvl 57→56 vs. Lockbron James ilvl 62 — Identical 35/11/5)

Total ALL-combat gap: 1,699,986 vs. 2,681,810 (-981,824 / -36.6%; -226k from F43 Demo tanking, -756k from missing ~220–260 SP, trash bloat, pots/runes, and F24).

| Ability (`sp=`) | Dis DMG (Casts / Hits) | Lockbron DMG (Casts / Hits) | Avg Hit Diff | Forensic Driver |
| :--- | :---: | :---: | :---: | :--- |
| **Corruption** (`sp=11672`) | 434,823 (284 / 1,487) | 751,856 (349 / 1,928) | 293.9 vs. 392.8 (-25.2%) | -25% SP gap + 65 fewer multi-DoT/trash casts |
| **Bane of Agony** (`sp=11713`) | 301,932 (108 / 1,314) | 574,101 (186 / 2,000) | 230.3 vs. 287.7 (-20.0%) | 78 fewer casts (F24 33.4% + multi-target trash) |
| **Hellfire** (`sp=11684`) | 371,281 (49 / 1,471) | 548,203 (49 / 2,224) | 253.3 vs. 246.8 (+2.6%) | Identical 49 casts, yet -753 hits (-33.9%) on positioning/F43 |
| **Wrack** (`sp=1316697`) | 286,159 (216 / 759) | 433,545 (268 / 863) | 377.0 vs. 502.7 (-25.0%) | Dis **wins** 3.53 vs. 3.24 T/C; loses purely on SP + cast volume |
| **Siphon Life / SB** | 172,455 (158 / 865) | 246,614 (200 / 1,005) | -16.2% / -24.8% | Both strictly Nightfall SBs; -25% SP gap |
| **Inferno / BoD / Oil** | 95,899 (0 Oil) | 121,172 (37 Oil = 24.4k) | Dis +4.9k BoD | Tied on pre-Inferno (`sp=1122`); Lockbron used Oil of Immolation |
| **Zero-Dmg & Cons.** | 202 LT · 168 CoE · 55 DS/UB · 7 MSP · 3 Runes | 147 LT · 20 CoE · 0 DS/UB · 17 MSP · 13 Runes | +258 wasted GCDs | -10 MSP, -10 Runes, +55 LT, +148 CoE, +55 trash DS/UB/DI |

#### 10-Slot Permanent Enchant Sheet (+121 SP + Resistances Missing)

| Slot | Equipped (ilvl) | Current Enchant | Phase 1 BiS Standard & Missing Power |
| :--- | :--- | :--- | :--- |
| **2H Weapon** | Soul Harvester (52) | Wizard Oil ONLY | **Spellblasting** (`ench=7662`, **+65 SP**) + Wizard Oil (`ench=2627`) + Major Spellstone (`ench=8061`) |
| **Head / Legs** | Tempestwing Circlet (70!) / Dreadmist Leggings (61) | NONE / NONE | **Arcanum of Focus** (`ench=2544`, **+8 SP** each; Legs budget `ench=8492` +6 SP) |
| **Wrist / Neck** | Magister's Bindings (57) / Nacreous Shell (61) | NONE / NONE | **Greater Spellpower** (`ench=7665`, **+16 SP**) / **Neck Spell Power** (`ench=8218`, **+6 SP**) |
| **Chest / Hands / Feet** | Robes of Servitude (52) / Dreadmist (59) / Kayser's (61) | NONE ×3 | **Mystic Rugged Armor Kit** (`ench=8492`, **+6 SP/+40 Armor** each; Feet alt: **Speed** `ench=8737` +8%) |
| **Shoulder / Back** | Berylline Pads (**ilvl 36!!**) / Archivist Cape (61) | NONE / NONE | **Nature/Chromatic Mantle** (`ench=2486`/`ench=2488`, +5 NR/All Res) / **Greater Resistance** (`ench=1888`, +5 All Res) |

*Ring trace:* Swapping Seal of Rivendare (0 SP) → Band of the Unicorn (+13 SP) before F46 was a smart net upgrade; chase Don Mauricio's Band, Channeler's Ring, Signet of Darkhallow, or Warden's Signet alongside replacing Berylline Pads (Demonheart/Burial/Deepburn) and Robes of Servitude (Robe of the Void/Withered Boughs).

</details>

<details>
<summary>Crash-Boss Forensics (F24, F36, F43 Demo Tank, F9 & F44) & Talent Audit</summary>

- **F24 Ala'ro (12 parse, 360.7 DPS):** 38/121 casts (31.4%) went into Crystallize-shielded (`sp=1293889`) Elder Minderel (DC hit 8, SB 506.5, Corr 223.9, BoA 170.7); 17 CoEs (9 on short Sentinels) + 22 LTs = 58.5s zero damage; 33.4% BoA (7 casts); 0 MSP; 3 late clipped Hellfires (`02:48.03`, 3.22s/2.07s/1.51s = 5 hits / 5.7 DPS).
- **F36 Gharalis (32 parse, 572.7 DPS):** Sat 8.01s Piercing Wail (`sp=1287735`, `01:20.03–01:28.34`) with Will to Survive ready (unused 17.5m since F24) then Life Tapped 1.37s pre-kill; 0 AW (ready `00:23.8`), 3 Shadow Wards (4.5s at 55 DTPS), 66.9% SL, late MSP (`00:53.85`), Amp held to `01:15.75`, no Rune of the Dawn.
- **F43 Council (34 parse, 243.3 DPS — Demo Warlock Tank):** Soaked 532.4 DTPS on Lady Starsong (86 Arcane Wraths 63.8k, 15 Moonfires 21.6k, 11 Starsurges 30.4k, 5 Mass Insect Swarms 18.4k, 39.0k Soul Link split) with 0 deaths and 15/15 Moonfire Devours (0.084s avg). Leaks: 23 cancelled casts (13 triggered by Devour macro at `00:21.62`..`03:59.30` = ~26s lost), 15 Decimation procs → 2 in-fight Soul Fires, AW dead in 1.09s, 14.3% SP / 15.4% Imm misses, 0 Fire Power/MSP, 25 LTs (0 Runes).
- **F9 Battalion (37 parse, 514.4 DPS):** 99.1% busy, yet 13 LTs (19.5s = 13.1% of fight, 5 double-taps + `02:27.60` pre-death), 0 MSP despite open Cat 4 CD after pre-potted Elem Purging, 5 CoEs on short adds (none on Basaltus/Astraea), 82.3% BoA, 1 clipped 6.63s Hellfire (25.0 DPS).
- **F44 Nythus (57 parse, 747.1 DPS):** Dropped Well Fed (`sp=1249520`), `00:13.65` Nightfall SB crit killed AW at 9.03s, triple-tapped (`00:55.89`/`00:57.21`/`00:58.45`) 30ms into Unstable Dream (`sp=1270810`, 29.98s +1000% mana regen), and drank lone MSP at `01:47.55` (missing both opener and `~01:25` Dreamless Waking).
- **Talent Audit:** Affliction 35/11/5 (`CkQAAAAAAAAAAAAAAAAAAAAAAAAgBAGzgxMzYmxYYmB`) is **100% node-for-node BiS** (245/260 = 94.2% Hyjal Top-20, 179/180 = 99.4% Barrow Top-20, identical to #1 Bandalar Gaudi Ftd, #1 Wild King Toxicfluid Forever, and Lockbron). Council DPS specialists run 40/11/0 (#1 Pao Omega 1,814.0); Demo tanking can adopt 0/31/20 Hellfire-Tank (#1 Demo Council Slap Slap 1,681.7: Intensity 3/3 + Conc Aura = 100% pushback immunity, Molten Skin 3/5, Soul Link).

</details>
