# Lockbron James — Affliction Warlock Hyjal Summit Review

**Verdict:** You finished **#2 overall Boss DPS (885.7 DPS, 89.3 avg parse, three 99s, 98 Nythus, 0 deaths, 0 cancelled boss casts)** and **#1 Raid Trash DPS (792.0 DPS, 928.5k dmg)**—crushing mirror Dis Enchanting by +280.1 Boss DPS with sharp 3/3 Elemental Purging pre-pots and an F44 Draconic Emblem swap. Reaching a 95+ average comes down to four self-inflicted leaks: cutting 113/214 Wrack channels early (3.28 h/c vs #1 4.21–4.50), assassinating your own Analyzing Weaknesses on 5 bosses (1.53s on F14; 1,403 Rune self-crit on F7), target/opener breakdowns (F46 38 GCDs on Wild Spirits, F24 5.78s AFK, F30 2.82s Dreadsteed, F43 Barkskin Sendariel), and missed Pots/Runes + dropped Infallible Mind and an unenchanted cloak.

## Priority Fixes

1. **Stop Clipping Wrack (`sp=1316697`) Channels (+50–95 Boss DPS):** **Proof:** Only 76/206 non-tail boss Wracks reached ≥5.5s (3.28 h/c across 214c/702h vs #1 4.21–4.50 h/c); outside 17 Spell Resists (7.9%), you clipped 113 channels—91 with GCDs (41 Corr, 21 BoA, 17 Life Tap, 6 SB, 2 CoE, 2 DC, 2 HF), 8 self/swap clips (2.11–4.50s), and 14 with off-GCD items (F9 `00:14.62` at 0.89s Rune, F7 `01:00.16` 1.16s Pot, F14 `02:07.21` 1.48s Pot, F44 `00:30.85` 1.95s Fire Shield, F30 `00:11.93` 2.68s AW, F1 `00:13.81` 3.25s Greench). **Fix:** Refresh DoTs <4.5s before channeling, wrap Wrack in `[nochanneling:Wrack]`, clip only after ≥2 ticks if Corruption or BoA has already dropped (never for Life Tap, Siphon Life, Nightfall, or items), and chain Life Tap after tick 6 so the expired 5s FSR ticks Spirit mana freely while preserving Wrack's half-tick DoT doubling.
2. **Stop Assassinating Analyzing Weaknesses (`sp=1291101`) With SB or Rune Crits (+25–45 Boss DPS):** **Proof:** Any non-periodic crit instantly deletes Weakness Analyzer (`item=272438`, 20s +5% Crit); you vaporized 65.21s across 5 bosses—F14 (`00:06.75` SB crit → dead in 1.53s, 92.4% lost!), F27 (`00:12.29` SB → 6.91s), F24 (`02:35.26` SB → 6.97s), F44 (`00:11.16` SB → 7.25s), and F7 (`00:17.48` Demonic Rune 1,403 self-crit → dead at 12.12s!). **Fix:** Copy your A-grade F41 opener (`00:06.26` SB → `00:07.27` AW = 20.00s): hold every Shadow Trance (`sp=17941`) SB, Death Coil (`sp=17926`), and Demonic/Dark Rune until AW expires at 20.0s.
3. **Fix F46 Wild King Target Selection & Pre-Summon Inferno on ST Bosses (+175 DPS Wrack on F46, +40–80 DPS F1/F46):** **Proof:** Dumping 38 GCDs (12 BoA, 6 SL, 2 CoE, 5 Wrack, 13 Corr) onto dying Wild Spirits collapsed F46 boss Wrack uptime to 30.45% (130.3 DPS, 2.86 h/c) vs #1 Toxicfluid Forever's 58.02% (305.3 DPS, 4.21 h/c; BoA 8.09 vs 13.17 h/c; SL 6.58 vs 15.17 h/c), while hard-casting Inferno (`sp=1122`) at `00:00.10–00:02.07` wasted 2.0s + a full mana bar (16 Life Taps vs #1 6) instead of matching your F1 pre-summon (147.3 DPS) or #1 Gaudi's F1 Treant meteor (`sp=22699`, +64.7 DPS / 7,654 dmg). **Fix:** Toss only instant Corruption onto Wild Spirits for Nightfall, keep 3/3 Soul Siphon (`sp=17804`) + 6-tick Wrack locked on Valdrus, pre-summon Inferno pre-pull on outdoor ST bosses (coexists with Burning Shadow `sp=18789`), and save in-combat Inferno meteor for 5+ add waves.
4. **Enforce -120s Elemental Purging Pre-Pots & Strict 2m Pot/Rune Cadence (+35–60 Boss DPS):** **Proof:** Pre-potting Elemental Purging (`item=250954`, `sp=1252558`, +105 SP 5m) at -60s (940.3s) on F7 locked Major Spellblasting (`item=250937`, `sp=1251932`) until `01:01.33`, while delays cost 5 Pots and 3+ Runes (F46 1/2 Pots 93.8s unused & 1/2 Runes → 16 LT; F24 held to `02:29.04` → 17 LT; F43 Pot #1 `01:00.12` missed `00:27.43` Hellfire #1 & Pot #3, Rune #1 `03:56.86` → 23 LT, 0 Amp Curse; F36 `00:57.30` Pot eaten by `01:20.03` Piercing Wail `sp=1287735`; F44 Pot #2 29.3s late at `02:34.37`; F1 `00:50.05` missed both Hellfires). **Fix:** Pre-pot Elemental Purging at -120s (F7/F30/F43) so Spellblasting stacks at `00:05`, press Pot #2 at `02:05` (`04:05` Council), and pop Runes at `~00:26` (post-AW) & `~02:26` to slash your 97 boss Life Taps (`sp=11689`, 145.5s).
5. **Fix Boss Target, Phase & CoE Discipline (+30–70 Boss DPS):** **Proof:** On F43 Council you cast 0 Amplify Curse (`sp=18288`) and funneled Pre-SB/BoA/2× SL/SB/Wrack into Barkskin-armored (`sp=1289128`, -20–28% DR, 95%+ up) Elder Sendariel (crashing Wrack to 379.3 avg vs 510–568); on F44 Nythus you pressed Life Tap at `00:57.87` just 2.04s into Unstable Dream's (`sp=1270643`, `00:55.83`) +1000% mana regen; on F24 you put SL on Sylandris (`00:14.02`) then Wrack on Aelandra (`00:15.48`, 2/3 Soul Siphon); and you overlapped Dis Enchanting's CoE (`sp=1311680`) on 5 bosses (F30 `00:04.29`, F46). **Fix:** Focus Mave/Baelin on Council (keep BoD `sp=603` on Starsong + press Amp Curse), never Life Tap in Unstable Dream, verify all 3 DoTs share your Wrack target, and let Dis solo ST CoE (CoR `sp=11717` was rightly skipped since it doesn't stack with our Druids' 91.4% Faerie Fire `sp=9907`).
6. **Commit Full Hellfire (`sp=11684`) Cycles + Major Firestone Swap on AoE Bosses (+100–300 DPS on F1/F43):** **Proof:** You beat #1 on every DoT on F1 (+224.1 Corr) and F43 (+228 combined DoTs), yet trailed #1 Gaudi Ftd on F1 Hellfire (-275.4 DPS: 2/15.8%/135h vs 6/35.3%/269h) and #1 Pao Omega on F43 Hellfire (-932.6 DPS: 7/34.0%/661h vs 17/44.1%/1,828h in 40/11/0 Fel Conc 3/3 + Grim Reach 2/2). **Fix:** Swap Slot B from Major Spellstone (`item=13603`, `ench=8061`) to Major Firestone (`item=13701`, +21 Fire / +2% Crit—Haste doesn't speed Hellfire or Wrack!) alongside Wizard Oil (`item=20750`, `ench=2627`) on Bandalar & Council, and stack Oil of Immolation (`sp=11350`) + Spellblasting + full Hellfires on Treant waves.
7. **Delete the F24 Pull AFK, F30 Horseback Pull, F20 Dodge Gaps & 22–25s Siphon Life Clips (+80–140 DPS on F24/F36):** **Proof:** F24 had a 5.78s pull AFK, 3 micro-Hellfires (4.94s, 3.16s, 2.21s = 23h/26.1 DPS), and 4 straight Life Taps (`01:29.40–01:33.86`); F30 sat mounted on Dreadsteed (`sp=23161`) for 2.82s (2.29%); F20 had three 3.37–3.58s zero-cast Collapsing Star gaps (`00:19.64`, `00:37.80`, `01:13.72`); and you clipped 30s Siphon Life (`sp=18881`) with 22–25s left (`F24 00:52.47→00:57.70` 24.77s, `F36 00:56.66→01:03.99` 22.67s mid-Pot!, `F27 00:40.84→00:48.38` 22.47s) plus F46 Corr (`01:18.86→01:28.57` 8.29s). **Fix:** Dismount by -5s, press instant DoTs/Life Tap while dodging F20 stars, skip F24 Hellfire unless adds live ≥8s, and never overwrite DoTs early (Forever has zero Pandemic rollover!).
8. **Standardize -2.8s Pre-Cast Shadow Bolt & Convert Nightfall Outside AW (+15–30 Boss DPS):** **Proof:** Only 6/13 pulls had clean pre-cast SB (F7, F9, F14, F27, F41, F43); F1 (`00:00.18`) and F20 (`00:00.05`) hard-cast post-pull (-2.5–3.0s delay) and 5 skipped it, while 13/71 Shadow Trance (`sp=17941`) procs expired (18.3%: F1 3/4 at 5.98s hold, F9/F41/F43 2 each, F14/F20/F44/F46 1 each). **Fix:** Pre-cast Shadow Bolt R9 (`sp=11661`, 2.94s) at -2.8s every pull to fish Shadow Vulnerability (`sp=17794`, +20% Shadow 12s), and fire Nightfall immediately after your current Wrack whenever AW is off.
9. **Close Your Forever Spell Hit Gap Toward 12% Gear Cap (+25–40 Boss DPS):** **Proof:** Forever's boss Spell Hit cap is 17% (170 Rating, zero 1% floor) and 5/5 Suppression (`sp=18174`) grants +5% Hit to ALL Warlock spells (incl. SB) + -20% threat; your ~3–4% gear hit (Spellweaver's Turban, Arcanoweave Cloak, Channeler's Ring) left ~8–9% miss chance, causing 8/66 (12.12%) boss SB misses, 17 Wrack resists, and Amp-buffed BoA resists (F24 `02:24.65`, F36 `00:02.62`). **Fix:** Target 2pc Demonheart (`sp=1300966`, +1% Hit) + Tempestwing Circlet / Astral Veil / Soulrip Staff / Signet of Darkhallow following SP > Crit (200% Pandemic) > Hit (12% gear cap) > Haste > Int ≈ Spell Pierce (0% negative-resist Spell Pierce on DoTs).
10. **Refresh Infallible Mind, Enchant Arcanoweave Cloak, Confirm Rune of the Dawn & Add Cat 24 Bombs (+30–55 Passive DPS):** **Proof:** Infallible Mind (`sp=10692`, +28 Int w/ Kings) died at `00:23.22` on F36 (25.89%) and stayed 0% across F41–F46 (Int dropped `364→336`), Arcanoweave Cloak (ilvl 65) had zero enchant all raid, Legs/Hands sat on +5 SP (`ench=8489`), and you logged 0 Category 24 explosives across 38 fights. **Fix:** Re-pop Cerebral Cortex Compound at 60m before F36, enchant Cloak +5 All Res (`ench=1888`, P1 BiS; Subtlety `ench=2621` is P2 AQ40), upgrade Legs → Arcanum of Focus (`ench=2544`, +8 SP) & Hands → Mystic Rugged Kit (`ench=8492`, +6 SP), confirm Rune of the Dawn (`item=19812`, +46 SP vs Undead, 38/40 Top-20) on F36/F41, carry Sapper (`item=10646`, `sp=13241`) or non-Eng SAF-T Clever Dynamite (`item=260814`, `sp=1269282`), and request party-only Concentration Aura (`sp=19746`, 35% pushback immunity) on Council/Nythus/Gloomlurker (LotP `sp=24932` & Moonkin `sp=24907` are already 45 yd raid-wide).

## What You Nailed

- **#1 Raid Trash DPS (792.0 DPS, 928.5k dmg) & #2 Boss DPS (885.7 DPS, 7.41% share):** Owned trash via 31 Hellfires (320.3k), 158 Corruptions (308.8k), 26 Oils of Immolation (15.6k; 37/24.4k raid-wide), 0.00s true gaps on 14/25 pulls, and four 1,000+ DPS packs (F5, F17, F25, F40).
- **Three 99 Parses + 98 Nythus & Zero Cancelled Boss Casts:** 0.00s true dead gaps on F7 (97), F14 (99, 96.6% busy), and F44 (98, 97.5% busy), A-grade F41 opener (`00:06.26` SB → `00:07.27` AW), and 0.07s Fear recovery on F46 (`02:24.75→02:24.82`).
- **High-IQ Forever Prep & Swaps:** 100% Flask/Food/Shadow/Arcane/Fire/Mongoose/Phalanx, dual Wizard Oil + Major Spellstone (1.471s GCD), swapped-Imp Burning Shadow (`sp=18789`), 3/3 Elemental Purging pre-pots (F7/F30/F43), F44 Draconic Emblem (`sp=1318930`, 18.0% up), and F1 pre-summoned Inferno (147.3 DPS, beat #1's 140.3!).
- **Zero Deaths Across 38 Fights & Elite Off-Target Bane of Doom:** Survived 49 self-damaging Hellfires (54.8k SL leech + 3 Healthstones `sp=11732` + 3 Death Coils) while hitting 93.5–100% Corruption on 11/13 bosses and 3/3 BoD on F43 Starsong (21.6k, 7.2k avg).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **1,353.3** | 99 | 1,471.6 | 96.4% | Pre-Inferno (147.3 DPS); 2 vs 6 Hellfires; late Pot (`00:50`); 3/4 NF exp |
| **F7** | Ancient of Decay | 1:13.7 | **981.6** | 97 | 1,340.5 | 95.9% | 0 gaps & -60s Purging (locked Pot to `1:01`); Rune self-crit killed AW |
| **F9** | Time-Lost Battalion | 2:29.3 | **687.4** | 86 | 920.7 | 94.6% | 2/2 Pots, 100% Corr; worst Wrack (2.78 h/c, `00:14.62` 0.89s clip) |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **956.9** | 99 | 1,131.6 | 96.6% | 0 gaps, 95%+ DoTs, 2/2 Pots; `00:06.75` SB killed AW (1.53s) |
| **F20** | Priestess of the Eclipse | 1:35.7 | **769.8** | 88 | 1,210.9 | 94.8% | Three 3.4–3.6s star-dodge gaps; post-pull SB; 9/14 Wracks clipped |
| **F24** | Restoration of Ala'ro | 3:44.1 | **575.3** | 69 | 1,049.4 | 82.8% | 5.78s pull AFK; wrong-target SL; CDs held 2m29s; 17 LT; SB killed AW |
| **F27** | Tracker Stillwind | 2:10.9 | **812.9** | 91 | 1,142.6 | 97.5% | Clean pre-SB & 3/3 NF; Freezing Trap `01:06.13`; SB killed AW (6.91s) |
| **F30** | Old Gloomlurker | 2:03.2 | **1,002.4** | 99 | 1,286.0 | 95.3% | 100% Purging (from F28), best Wrack (3.93 h/c); mounted 2.82s at pull |
| **F36** | Gharalis the Abyssal | 1:29.7 | **664.8** | 60 | 1,049.7 | 95.1% | Held Pot (`00:57.30`) eaten by `01:20.03` Wail; 3 resists; Infallible died |
| **F41** | Kathris the Haunted | 2:13.8 | **772.8** | 90 | 1,114.9 | 96.8% | Grade A opener (20.0s AW!); 2× Soul Rip CCs; 0% Infallible; 2/7 NF exp |
| **F43** | Council of Thorns | 4:11.9 | **1,138.9** | 93 | 1,814.0 | 99.0% | 286.9k (9.5% share, 88.4% Purging, 3 BoD); 0 Amp; Barkskin pull; 23 LT |
| **F44** | Nythus the Dreambound | 3:42.2 | **983.4** | 98 | 1,209.0 | 98.2% | 0 gaps, Draconic Emblem swap, 2/2 Pots/Runes; SB killed AW; Dream LT |
| **F46** | The Wild King | 3:40.1 | **807.0** | 92 | 1,085.6 | 99.0% | 38 GCDs on Wild Spirits (-175 Wrack DPS); hard Inferno; 1/2 Pots; 16 LT |
| **BOSS** | **All 13 Bosses** | **33:00** | **885.7** | **89.3** | — | **95.5%** | **#2 Boss DPS (7.41%), 93.2% true busy, 94.5s true dead, 3.28 Wrack h/c** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **792.0** | — | — | **84.4%** | **#1 Raid Trash DPS (928.5k), 90.1% true busy, 14/25 pulls 0.00s gaps** |

## Opener & Prep Checklist

**Sim APL Opener (`aff_wrack.apl.json`, 1.471s GCD):** -120s Elemental Purging *(F7/F30/F43)* / Pre-summon Inferno *(outdoor ST)* → -2.8s Pre-cast Shadow Bolt R9 → `0:00 CoE` *(if assigned)* → Corruption → Amp Curse + BoA → Siphon Life → Weakness Analyzer + Major Spellblasting → 6.0s Wrack. **Sacred `0:06–0:26` Rule:** Hold all Shadow Bolt, Death Coil, and Demonic/Dark Runes until Analyzing Weaknesses expires at 20.0s.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | 0.18s B (3.12s C) | AW 7.82s (20s) · Pot 50.05s | B- | Post-pull Hard-SB (-2.94s); 17.06s Greench clipped Wrack (3.25s); Pot missed HF |
| **F7** Decay | 1.73s C (Pre-SB) | -60s Purging · AW 5.39s (**12.12s!**) · Pot `01:01` | B | -60s Purging locked Pot; 17.48s Rune clipped Wrack (5.08s) & 1,403 self-crit killed AW |
| **F9** Battalion | 1.24s C (Pre-SB) | AW+Pot 5.13s (20s) · Rune 15.51s | B+ | Textbook 0–6s; 13.16s SB gambled AW; 15.51s Rune clipped Wrack at **0.89s** |
| **F14** Sylvestris | 2.21s C (Pre-SB) | AW+Pot 5.94s (**1.53s!**) · Rune 13.31s | C | A+ first 5.94s, then 06.75s SB crit killed AW in **1.53s** (92.4% lost); Rune clip |
| **F20** Priestess | 0.05s B (2.99s C) | AW+Pot 7.02s (20s) · Rune 13.29s | B- | Post-pull Hard-SB (-2.5s); 19.64s SB risked AW + 3.58s dodge gap |
| **F24** Ala'ro | **5.78s C** | **0 Amp/AW/Pot** (held 2m29s!) | F | 5.78s AFK; SL on Sylandris then Wrack on Aelandra (2/3 SS); lost opener Pot |
| **F27** Stillwind | 1.58s C (Pre-SB) | AW+Pot 5.94s (**6.91s!**) · Rune 21.64s | C+ | Clean 6.40s, then 12.29s Nightfall SB crit killed AW at **6.91s** (65.5% lost) |
| **F30** Gloomlurker | **2.83s C (Mounted!)** | 100% Purging · AW+Pot 14.61s · Amp CD | D+ | Sat on Dreadsteed 2.82s; Amp lost on F29 reset; 14.61s AW clipped Wrack (2.68s) |
| **F36** Gharalis | 1.15s C | **0 AW/Pot** (held to 57.30s!) | D | No pre-SB; held CDs into Wail; 17.92s DC clipped Wrack (1.48s); 3 resists |
| **F41** Kathris | 1.76s C (Pre-SB) | AW+Pot 7.27s (**20.00s!**) · Rune 24.97s | A | **Best pull:** dumped 6.26s NF SB before AW, then chained two full 6.0s Wracks |
| **F43** Council | 1.00s C (Pre-SB) | 88.4% Purging · **0 Amp** · AW 26.28s · Pot `01:00` | C | Great 3.08s Starsong BoD, but 0 Amp Curse, Barkskin pull, un-potted HF #1 |
| **F44** Nythus | 0.76s C | AW+Pot 5.05s (**7.25s!**) · Draconic swap | B- | Fast 0.76s engage & swap; skipped pre-SB; 11.16s SB crit killed AW (7.25s) |
| **F46** Wild King | 0.10s B (**Hard-Inf**) | AW+Pot 6.34s (20s) · Rune 25.77s | C+ | Hard-cast Inferno (0.10–2.07s) burned tempo + mana bar (16 LT vs #1 6) |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | 13/13 Supreme Power (`sp=17628`) | 100% BiS locked in |
| **Weapon & Imbues** | Rod of the Ogre Magi (`ench=7662` +65 SP) + Wizard Oil (`ench=2627`) + Major Spellstone (`ench=8061`) | Swap Slot B to **Major Firestone** (`item=13701`, +21 Fire/+2% Crit) on F1/F43 Hellfire fights; keep Spellstone on ST |
| **Food & Elixirs** | +28 SP (`sp=1249520`), Shadow/Arcane/Fire/Mongoose/Phalanx; Infallible died F36 | Re-pop **Infallible Mind** (`sp=10692`) at 60m before F36 (lost 0% F41–F46); Mongoose > Owl (Arcane Brilliance overwrites Owl!) |
| **Pots & Explosives** | 3/3 Purging (`sp=1252558`), 17/22 Spellblasting (`sp=1251932`), 13 Runes, 37 Oils (`sp=11350`), 0 Cat 24 | Pre-pot Purging at **-120s** (not -60s); hit 2m Pot/Rune cycles; add **Sapper** (`item=10646`, `sp=13241`) or non-Eng **SAF-T Dynamite** (`item=260814`, `sp=1269282`) |
| **Swap Trinkets** | Vilebranch Icon (`item=270276`) + Weakness Analyzer (`item=272438`) + F44 Draconic (`item=22268`) | Confirmed F44 Draconic swap (`sp=1318930`); verify **Rune of the Dawn** (`item=19812`, +46 SP vs Undead, 95% Top-20) on F36/F41 |
| **Enchants** | **Back (Arcanoweave Cloak) BARE** · Legs/Hands +5 SP (`ench=8489`) · Boots +8% Speed (`ench=8737`) | Enchant Back **+5 All Res** (`ench=1888`, P1 BiS; Subtlety `ench=2621` is P2), Legs **Arcanum of Focus** (`ench=2544`, +8 SP), Hands **Mystic Rugged Kit** (`ench=8492`, +6 SP) |
| **Talents & Buffs** | 35/11/5 (Imp DS `sp=18789` verified) | **100% P1 Raid BiS** (94.2% Hyjal Top-20); optional 40/11/0 for #1 Council; request party-only **Concentration Aura** (`sp=19746`) on Council/Nythus/Gloom |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (792.0 DPS · #1 Raid · 928,544 Dmg · 0.00s Gaps on 14/25 Pulls)</summary>

31 Hellfire (320.3k), 158 Corruption (308.8k), 67 BoA (142.6k), 52 Wrack (73.3k), 35.8k SB, 26 Oil of Immolation (15.6k); only 1 cancelled cast all raid (F22 `00:59.19` Dreadsteed).

| Fight | Trash Pack | Dur | DPS | Busy % | 1st Cast | HF/Wr/LT/Oil | Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 586.0 | 98.5% | 0.50s | 2/2/1/0 | 0.00s true gaps; clean 98.5% busy |
| **F4** | Druid of the Claw | 115.9s | 790.8 | 93.9% | 0.24s | 4/5/8/4 | 5.07s post-LT move gap; 4× Oil+HF |
| **F5** | Druid of the Claw | 25.7s | **1,015.4** | 98.6% | 0.31s | 0/2/0/0 | 0.00s gaps; 1k+ multi-DoT cleave |
| **F6** | Druid of the Claw | 71.4s | 949.8 | 96.0% | 0.45s | 3/1/4/3 | 3.38s LT→LT move; 3× Oil+HF |
| **F10** | Huntress | 3.2s | 100.0 | 72.0% | 0.90s | 0/1/0/0 | 3.2s stray mob; 1 Wrack @ 0.90s |
| **F11** | Blackthorne Sentinel | 39.4s | 950.3 | 97.0% | 0.65s | 2/1/1/1 | 0.00s gaps; flawless 2× HF+Oil |
| **F12** | Druid of the Claw | 38.9s | 907.6 | 93.6% | 1.41s | 1/2/1/1 | 0.00s gaps; clean |
| **F13** | Druid of the Claw | 56.8s | 981.7 | 97.7% | 0.08s | 3/1/4/3 | Instant 0.08s pull, 3× Oil+HF |
| **F15** | Starsong / Council RP | 11.7s | **0.0** | 38.3% | 5.63s | 0/0/1/0 | Brief transit aggro (5.63s LT → 7.33s mount) |
| **F16** | Starsong / Sendariel | 17.1s | 661.0 | 96.2% | 0.60s | 0/2/0/0 | 0.00s gaps; clean |
| **F17** | Blackthorne Sentinel | 28.9s | **1,015.7** | 96.2% | 0.53s | 1/1/0/1 | 0.00s gaps; 1k+ Oil+HF |
| **F18** | Ancient Protector | 30.4s | 936.1 | 95.4% | 0.70s | 0/3/0/0 | 0.00s gaps; clean |
| **F19** | Elder Frostsaber | 83.8s | 904.5 | 85.0% | 1.78s | 3/1/4/3 | 11.92s dead (3.93s LT→LT + 7.99s tail) |
| **F22** | Snow Giant | 159.4s | 684.8 | 89.4% | 2.65s | 3/10/12/3 | 9.64s chain transit; Dreadsteed 22.05s & cancel 59.19s |
| **F23** | Stone Giant | 44.6s | 852.1 | 96.0% | 1.60s | 1/1/1/1 | 0.00s gaps; clean |
| **F25** | Blackthorne Ranger | 34.5s | **1,019.5** | 97.2% | 0.90s | 2/0/0/1 | 0.00s gaps; 1k+ 2× HF+Oil |
| **F26** | Snow Giant | 16.7s | 758.3 | 94.4% | 0.93s | 0/4/0/0 | 0.00s gaps; clean |
| **F28** | Council Trash Pack | 111.9s | 691.1 | 79.4% | 4.59s | 0/7/6/0 | 23.85s dead (4.59+5.82+13.44s); smart Purging pre-pot `01:19.96` (3436.15s) for F30! |
| **F29** | Gloomlurker (Reset) | 8.7s | **0.0** | 50.4% | 1.90s | 0/0/0/0 | Reset pre-pull (3.32s Amp burned 3m CD for F30!) |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0.0% | — | 0/0/0/0 | 5.4s micro-pack melted |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0.0% | — | 0/0/0/0 | 5.1s micro-pack melted |
| **F37** | Ancient Protector | 95.7s | 674.8 | 92.1% | 0.22s | 3/3/6/2 | 7.98s dead (4.50s SB→BoA + 3.48s LT→SB) |
| **F38** | Stone Giant | 26.2s | 843.8 | 99.6% | 0.02s | 0/4/0/0 | Instant 0.02s engage, 99.6% busy |
| **F39** | Druid of the Claw | 52.8s | 808.5 | 86.7% | 0.73s | 1/2/1/1 | 3.53s gap post-Wrack |
| **F40** | Druid of the Claw | 33.9s | **1,052.3** | 90.9% | 1.40s | 2/1/0/2 | Peak trash pull (1,052.3 DPS), 2× Oil+HF |

</details>

<details>
<summary>Boss GCD Cadence, Wrack Clip Forensics, Nightfall & Cooldown Audit (All 13 Bosses)</summary>

Raw >2.5s boss gaps = 1,014.95s, of which **920.46s (90.7%)** was active Wrack (6.0s) and Hellfire (15.0s) channeling; **True Dead Gaps = 94.49s** (20 gaps; 44.9s mechanic CC). Excludes 8 boss-mechanic self-triggers (7 Emerald Weakness `sp=1289126`, 1 Unstable Dream `sp=1270810`).

| Fight | True Busy | True Dead | Wrack (C/H, h/c) | Nightfall | Pot / Rune / AW / Amp | LT | Key Drift / Gap / Clip Receipt |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: | :--- |
| **F1** | 95.2% | 2.72s (1) | 11/41 (3.73, 7<5.5s) | 1/4 (3 exp) | 1/1 (`00:50`) · 1 · 20.0s · 1 | 3 | `00:25.15–00:27.86` (2.72s Treant swap); Greench & Rune clips |
| **F7** | 95.1% | 0.00s (0) | 15/47 (3.13, 11<5.5s, 3r) | 1/1 (0) | Purg -60s · 1/1 (`01:01`) · 1 · **12.1s** · 1 | 0 | `00:17.48` Rune 1,403 self-crit killed AW; `01:00.16` Pot 1.16s clip |
| **F9** | 95.9% | 2.76s (1) | 18/50 (**2.78**, 13<5.5s, 2r) | 6/8 (2 exp) | 2/2 (`00:05, 02:06`) · 1 · 20.0s · 1 | 8 | `02:14.73–02:17.49` (2.76s swap); `00:14.62` Rune **0.89s** clip |
| **F14** | 96.6% | 0.00s (0) | 19/71 (3.74, 11<5.5s, 2r) | 6/7 (1 exp) | 2/2 (`00:06, 02:09`) · 1 · **1.5s!** · 1 | 5 | `00:06.75` SB crit killed AW in 1.53s; `02:07.21` Pot 1.48s clip |
| **F20** | 91.5% | 10.35s (3) | 14/45 (3.21, 9<5.5s) | 4/5 (1 exp) | 1/1 (`00:07`) · 1 · 20.0s · 1 | 4 | `00:19.64` (3.58s), `00:37.80` (3.37s), `01:13.72` (3.40s) star dodges |
| **F24** | 84.2% | **36.96s** (8) | 16/48 (3.00, 10<5.5s) | 6/6 (0) | **1/2 (`02:29`)** · 1/2 · **7.0s!** · 1 | **17** | `00:00–05.78` AFK; `01:49.82–02:04.42` wave; 4 straight LT `01:29–01:34` |
| **F27** | 93.8% | 3.93s (1) | 20/63 (3.15, 9<5.5s, 2r) | 3/3 (0) | 1/2 (`00:06`) · 1 · **6.9s!** · 1 | 6 | `01:04.95–01:08.89` (Freezing Trap `sp=1294444`); SL clipped 22.47s left |
| **F30** | 94.7% | 2.83s (1) | 15/59 (**3.93**, 10<5.5s) | 4/4 (0) | 100% Purg · 1/1 (`00:15`) · 1 · 20.0s · 1 | 2 | `00:00–02.83` mounted on Dreadsteed; `00:11.93` AW 2.68s clip |
| **F36** | 83.3% | 10.23s (1) | 12/35 (2.92, 7<5.5s, 2r) | 3/3 (0) | 1/1 (`00:57`) · 0 · 20.0s · 1 (res) | 0 | `01:19.48–END` (`01:20.03` Wail 8s CC); 8.6% Wrack crit; SL clipped 22.67s |
| **F41** | 90.1% | 10.83s (2) | 16/60 (3.75, 9<5.5s, 1r) | 5/7 (2 exp) | 1/2 (`00:07`) · 1 · **20.0s** · 1 | 3 | `00:35.37–40.56` (5.19s) & `01:12.64–18.29` (5.64s) Soul Tether/Rip CCs |
| **F43** | 95.8% | 2.60s (1) | 7/20 (2.86, 5<5.5s) | 6/8 (2 exp) | 88.4% Purg · **2/3 (`01:00, 03:23`)** · 1/2 · 20.0s · **0** | **23** | `00:12.77–00:15.36` (2.60s); 0 Amp Curse; Rune #1 at `03:56.86` |
| **F44** | **97.5%** | 0.00s (0) | 30/103 (3.43, 17<5.5s, 3r) | 8/9 (1 exp) | 2/2 (`00:05, 02:34`) · 2/2 · **7.3s!** · 1 | 10 | `00:57.87` LT in Unstable Dream; `00:30.85`/`02:09.22` Fire Shield clips |
| **F46** | 92.3% | 11.29s (1) | 21/60 (2.86, 12<5.5s, 2r) | 5/6 (1 exp) | **1/2 (`00:06`)** · 1/2 · 20.0s · 1 | **16** | `02:13.53–02:24.82` (10s Dreadful Screech `sp=1269585` Fear, 0.07s recov) |

**Exact 8 Self/Swap Wrack Clips (2.11–4.50s):** F46 `01:12.60` (2.11s), F27 `00:30.85` (3.03s), F24 `02:36.72` (3.28s), F46 `03:33.95` (4.12s), F30 `01:09.15` (4.38s), F7 `00:30.33` (4.49s), F30 `00:14.87` (4.50s), F36 `00:20.06` (4.50s). **Healthstone/DC Wrack Clips:** F36 `00:50.08` (3.22s HS), F46 `02:50.00` (3.05s HS), F36 `00:17.92` (1.48s DC), F43 (1 DC).

</details>

<details>
<summary>#1 Benchmark Decomposition (F1, F43, F46) + Same-Raid Mirror Diff vs. Dis Enchanting</summary>

| Boss | Lockbron vs. #1 Forever | Exact Spell-by-Spell Delta | Root Cause |
| :--- | :---: | :--- | :--- |
| **F1 Bandalar** | 1,353.3 vs **1,471.6** (Gaudi Ftd, -118.3) | Hellfire **-275.4** (286.3 vs 561.7), BoA **-166.7** (223.2 vs 389.9), Inferno Meteor **-64.7** (0 vs 64.7). Beat #1 on Corr (+224.1), Wrack (+83.2), SL (+19.2), Pet (+7.0), Greench (+21.9), Fire Shield (+21.0). | 2 vs 6 Hellfires (15.8%/135h vs 35.3%/269h), missed 8-Treant Inferno meteor (7,654 dmg), Pot missed both HF, Spellstone over Firestone, 3/4 NF expired. |
| **F43 Council** | 1,138.9 vs **1,814.0** (Pao Omega, -675.1) | Hellfire **-932.6** (584.1/661h vs 1,516.7/1,828h). Beat #1 on BoA (+94.3), Corr (+86.4), BoD (+47.1), SB (+24.4), Fire Shield (+13.2). | #1 ran 40/11/0 + Firestone + 17 stacked Hellfires (44.1%) vs 7 (34.0%); Lockbron hit Barkskin Sendariel (379.3 Wrack avg), 0 Amp, late Pot #1 (`01:00.12`), late Rune (`03:56.86`). |
| **F46 Wild King** | 807.0 vs **1,085.6** (Toxicfluid, -278.6) | **Wrack -175.0** (130.3/30.5% vs 305.3/58.0%), Corr -68.6, BoA -27.6, SB -26.5, SL -24.2. Beat #1 on HF (+37.4) & Inferno (+7.1). | 38 GCDs wasted on Wild Spirits (BoA 8.09 vs 13.17 h/c, SL 6.58 vs 15.17), hard Inferno (`00:00.10`), 1/2 Pots/Runes (16 vs 6 LT), 10s Fear, 0% Infallible. |

#### Same-Raid Mirror Diff: Lockbron James vs. Dis Enchanting (Both 35/11/5)

| Metric | Lockbron (ilvl 62) | Dis Enchanting (ilvl 57) | Delta | Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Boss DPS (Avg Parse)** | **885.7** (89.3) | 605.6 (56.2) | +280.1 (+33.1) | Lockbron won 13/13 bosses (+70.3 to +895.6*; Dis tanked F43 w/ Felhunter) |
| **CoE (`sp=1311680`) Duty** | 20 casts (26.6%) | **168 casts (86.0%)** | Dis soloed 8/13 | Raid CoE hit 95.1–100% on 13/13; stop overlapping Dis on ST (F30/F46) |
| **Pots / Runes / Prep** | **17 SB / 3 Purg / 13 Rune** | 7 Pot / 3 Rune | Huge prep edge | Lockbron ran 100% Fire Power, 37 Oils, F44 Draconic Emblem |
| **Life Taps (Boss / Trash)** | **97 / 50 (147)** | 202 total (14.4%) | -55 casts saved | Still bloated on F24 (17), F43 (23), F46 (16) |
| **F46 Wild King Edge** | Hard Inf, 1 Amp, 2.86 h/c, 10s Fear | **Pre-Inf, 2 Amp, 3.69 h/c (0 res), Will to Survive + 6 Shadow Ward** | Gap shrunk to +70.3 | Dis's clean ST discipline & Fear break almost closed a 5-ilvl gap! |

</details>

<details>
<summary>Talent Tree Comparison vs. Live #1 Meta (35/11/5 vs. 40/11/0)</summary>

| Build Metric | Lockbron (35/11/5) | #1 Bandalar & Wild King (35/11/5) | #1 Council (40/11/0) | Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Top-20 Hyjal Share** | 94.2% (245/260) | 94.2% (245/260) | 3.5% (AoE specialist) | **100% BiS standard raid spec** |
| **Affliction Core** | Suppression 5/5, Imp Corr 5/5, Malevolence 5/5, Imp LT 2/2, Imp BoA 2/2, Amp 1/1, Nightfall 2/2, Pandemic 3/3, SL 1/1, Soul Siphon 3/3, Shadow Mastery 5/5, Wrack 1/1 | Identical | Keeps Nightfall 2/2; adds **Fel Conc 3/3 + Grim Reach 2/2** | 40/11/0 prevents pushback on 17 Hellfires on F43 |
| **Demo / Destro** | Demo Embrace 5/5, Fel Vit 3/3, Demo Aegis 2/2, **Demonic Sacrifice 1/1** + **Imp SB 5/5** | Identical | 11 Demo / 0 Destro | Imp sacrifice = **Burning Shadow (`sp=18789`, +15% Shadow)**—opposite 2004 Vanilla! |

</details>
