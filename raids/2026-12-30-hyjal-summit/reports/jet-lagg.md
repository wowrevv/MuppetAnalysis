# Jet Lagg — Restoration Druid Hyjal Summit Review

**Verdict:** You carried the raid as our **#1 healer on 11/13 bosses (844.8 Boss HPS, 35.5% raid share, 93.8 avg parse, three 99s on F7/F14/F41, #2 raid dispeller with 35 dispels, 0 boss deaths)** and rightly kept dead-button Tranquility at 0 casts. Yet orange parses hide a +360–601 HPS ceiling gap vs. #1 Resto Druids—even when out-casting #1 in CPM on F1 and F46—driven by four fixable leaks: an inverted 38.7% Regrowth R9 / Rejuv R10-spam mix (plus 20 wasted Rejuv R1 GCDs on F46), 43.7% Swiftmend and 7/13 unused NS hoarding (letting Dingyy Il die by 8 HP on F44), the F33 5.41s elixir wipe + 5-boss Gift of the Wild blackout, and 19 Regrowth R7 HoT collisions alongside 333.2s of boss dead gaps.

## Priority Fixes

1. **Invert your spell mix from Rejuv R10 spam to Regrowth R9 dominance (+250–400 HPS):** **Proof:** Regrowth R9 (`sp=9858`, 2,851 eff/cast, 31.9% OH, 1,462 HPS/cast-sec) sat at 38.70% boss share—tripping the Wiki <40% Red Flag—while Rejuv R10 (`sp=9841`, 1,152 eff/cast, 44.1% OH, 789 HPS/cast-sec) ate 379 casts (0.60:1 Reg9:Rej10 vs. #1 parses at 57%–68% Reg9 and 1.6:1–2.3:1). **Fix:** Make Regrowth R9 (`sp=9858`, 66%–72% crit on direct + all 9 ticks via Improved Regrowth `sp=17074`) your default throughput cast on every damaged target, saving Rejuv R10 (`sp=9841`) for movement, Swiftmend setup, and sustained AoE rot.
2. **Press non-consuming Swiftmend on its 15s CD (+85–120 HPS & tank saves):** **Proof:** You pressed only 59/135 boss Swiftmends (`sp=18562`, 43.7%, 2,040 eff/cast at 7.60% OH) with droughts of 92.11s (F43), 89.12s (F30), and 64.78s/44.87s/58.87s (F44)—leaving Swiftmend lit up for 20s (`01:42.04–02:02.01`) on F44 while Dingyy Il died by 8 HP with your Regrowth (`01:56.71`) + Rejuv (`01:57.43`) already ticking and you cast Rejuv on yourself (`02:00.54`). **Fix:** Classic+ Forever Swiftmend never consumes HoTs and scales off Nature's Splendor + Genesis (+10%)—hit it on CD (2.5–3.5 CPM, down to 9.0s CD with T1 5P + Idol of Swiftness) whenever any HoT'd target is down ≥2,000 HP.
3. **Standardize your -3.5s / -2.0s pre-pull and kill opener dead air (F20 F, F43 D-, F36 D):** **Proof:** F20 waited 4.17s then stutter-cancelled 2 opener Regrowth R9s (`00:04.17`, `00:05.46` → first heal at `00:08.83`) plus a `00:15.38` WG cancel; F43 slept 6.50s, double-tapped Warlock Felhunter Zhaadrom (`00:15.72`) with Reg9+Rej10, and froze 7.06s (13.56s idle in 22.78s); F36 idled 12.16s (`00:02.66–00:14.83`); F24 opened at `00:06.64`. **Fix:** Replicate your proven F41 (`00:03.24` SM) / F44 (`00:06.16` WG+SM → 4× Reg9) pre-HoT rhythm (`-3.5s Rej10 → -2.0s Reg9`) on all 13 bosses, plant feet before pull, and deprioritize pet frames.
4. **Stack all five missing Forever consumables and enforce a post-death rebuff checklist (+100–140 HPS):** **Proof:** Dying in 5.43s on F33 Underdusk Frenzy (idle 4.01s, hit swim-speed Pearl of Elune `sp=1262321` at `00:04.88` instead of off-GCD Barkskin `sp=22812` + Bear) wiped fresh Greater Cleric's (`sp=1250926`, +40 Heal) and Greater Mageblood (`sp=1250948`, +20 MP5) after 5.41s, left you at 0% on all 13 bosses for those two plus Elixir of the Mongoose (`sp=17538`, +2% Spell/HoT Crit), Kreeg's Stout Beatdown (`sp=22790`, +25 Spi), and Gizzard Gum (`sp=10693`, +25 Spi), and triggered a 5-boss Gift of the Wild (`sp=21850`) blackout (F36–F46) + 4-boss Arcane Brilliance (`sp=23028`) blackout (F36–F44). **Fix:** Stack all five alongside Distilled Wisdom (`sp=17627`), Phalanx (`sp=1250920`), and Wicked Smoothie (`sp=1249926`), bind Barkskin + Dire Bear for trash aggro, and run a mandatory post-death rebuff checklist (GotW → ping AB → re-drink elixirs) before pull.
5. **Macro Nature's Swiftness + Healing Touch R10 and stop holding NS (prevents F43/F44 deaths):** **Proof:** NS (`sp=17116`) went unused on 7/13 bosses—sitting ready all 4:12 of F43 while Dingyy Il hung at 5,529 HP for 3.47s and died at `03:26.87` during your 3.75s heal pause (`03:22.17–03:25.92`)—misfired into instant Rejuv (`sp=9841`) on F14 (`00:43.54`, idling 3.43s), and paired with Regrowth instead of HT R10 (`sp=9889`, 2,643 avg at 0% OH) on F25, F33, and F46. **Fix:** Bind a dedicated `NS + HT R10` macro for sub-55% tank spikes (`F43 03:23`, `F44 00:35`), never burn NS on instants, and chain Swiftmend + Reg9 + WG R3 through F44 Brambles (keep dead-button Tranquility `sp=9863` at 0 casts).
6. **Eliminate 19 Regrowth R7 HoT collisions (+30–50 HPS on F7/F27/F30/F36/F46):** **Proof:** Twelve Regrowth R7 (`sp=9856`) casts landed onto active 27s R9 HoTs—blocking the HoT completely on F27 (`00:09.81`, `00:11.74` + `00:11.96` cancel), F30 (`00:19.95`), F36 (`00:44.61`, `00:46.67`), and F46 (`00:21.49`, `02:55.03`, `02:57.12`, cratering F46 R7 to 3.6/9 ticks)—plus 7 R9-over-R7 overwrites killing Bloom (`sp=1328622`, e.g., F7 `00:23.42`). **Fix:** Remove Regrowth R7 from tank binds; keep R9 on tanks and use Regrowth R6 (`sp=9750`, MaxLevel 47, 95% coef, 305 mana—9.0/9 ticks on #1 Littlecat & Voq Voq) strictly on un-HoT'd non-tank frames.
7. **Stop over-fishing Rejuv R1 on F46 The Wild King (+200–300 HPS on F46):** **Proof:** From `00:12.22` to `01:35.35` on F46 you spent 20 GCDs (30.0s = 13.6% of the boss) casting Rejuv R1 (`sp=774`, 10% +Heal floor) for 1,942 total healing (97.1/cast) while Bloom overhealed 69.3%; same-spec #1 Voq Voq cast 0 Rejuv R1 (using WG R1 `sp=408120` + 52× Reg9) and won by +506.1 HPS at lower CPM. **Fix:** Cap Rejuv R1 Bloom/OOC fishing to 3–6 casts strictly during zero-damage lulls; during active Dreamfall/Malignancy damage, cast Regrowth R9 and Wild Growth R3/R1.
8. **Cut 33 boss cancels and 333.2s of dead gaps (esp. F20, F27, F44):** **Proof:** F20 dropped to 64.3% busy with 6 cancels (including back-to-back WG cancels at `01:10.95`/`01:13.05` right as Gondor died at `01:13.67`); F27 stepped in 3 Freezing Traps (`01:06.21`, `01:31.46`, `01:34.84`) + 5 cancels; F44 cancelled Rebirth (`00:40.48`, causing a 7.37s zero-heal stall while Claude died) and paused 3.20s (`02:19.19–02:22.39`) as Mass Totems (83 overkill) & Doubt died. **Fix:** Pre-position before 2.43s Wild Growth (`sp=1238215`), weave instant Rejuv/Swiftmend while moving, never cancel a 2.0s Rebirth, and never pause 3–4s after off-GCD mana consumes.
9. **Pair Serenity Field with Innervate, feed Arcane Mage on sprints, and purge Superior Mana Pots:** **Proof:** 9/10 Innervates (`sp=29166`) went to self, 0 to Arcane Mage Doubt Cleanfuse (unused on <100s F7/F20/F36), and 3 clipped at boss death (F14 `02:14.01`, F24 `03:27.85`, F30 `01:53.25` = 50% wasted); you paired Serenity Field (`sp=1291103`, +72 Spi) with Read Leyline (`sp=1259705`, +50% regen) 11/12 times—burning it into F24's 11.85s wave RP (`01:19.40`)—drank a Superior Mana Pot (`sp=17530`) on F43 (`01:16.14`), and used 0 Dark Runes on F44. **Fix:** Pair Serenity Field with Innervate (+400% Spirit regen, or Insight `sp=1299796` / Blue Dragon `sp=23684`) instead of Read Leyline (remembering Leyline/Innervate cannot overlap), pop self-Innervate at 60%–70% mana or feed Doubt on <100s fights, carry Major (`sp=17531`) / Restored (`item=282013`, `sp=1312702`, 20% max mana) Pots + Dark Runes early for 2 cycles on 3:30+ bosses.
10. **Respec dead points, enchant 3 bare slots, add Hyjal trinket swaps & cover Faerie Fire gaps:** **Proof:** Moon and Stars 1/2 (`sp=16821`, 0 Moonfire/Starfire) and Subtlety 2/3 (`sp=17118`, 0 threat deaths) added 0 value; ilvl 70 Grovekeeper Cover (`item=280977`), Soulwoven Drape, and Wildheart Spaulders were bare; Blue Dragon (`item=19288`) procced 0 times on 4/13 bosses (F9/F20/F27/F36) with 0 trinket swaps; and you cast 0 Faerie Fire (`sp=9907`) despite idle openers on F7 (raid FF 79.3%) and F43 (89.0%). **Fix:** Move dead points into 13/0/38 (Starlight Wrath 5/5 `sp=16814` — 6/13 Hyjal #1s; note Moonglow `sp=16845` only cuts damage mana in Forever) or Voq Voq's 11/0/40 (Tranquil Spirit 2/5 `sp=24968`), enchant Head/Legs +8 Spi (`ench=1510`), Cloak +5 All Res (`ench=1888`), Shoulder +5 NR (`ench=2486`), Chest +4 Stats (`ench=1891`) or Mystic Rugged (`ench=8492`), OH +12 Spi (`ench=7660`), bag Royal Seal (`item=18470`, 80% Top-20 F7) + Second Wind (`item=11819`, 1,260 mana in Hyjal), target T1 5P (`sp=1301250`) + Idol of Swiftness (`item=279250`) for 9.0s SM, and tap FF on spare opener GCDs.

## What You Nailed

- **#1 Raid Healing Backbone (844.8 Boss HPS, 93.8 Avg Parse):** Carried 35.5% of boss healing (1.67M boss / 2.54M total), winning 11/13 bosses with three 99s (F7, F14, F41 at 50.7% raid share), a 97 on F1 (90.0% busy, `00:00.23` pull), and 0 boss deaths.
- **#2 Raid Dispeller (35 Dispels, 89.7% Efficiency):** Converted 39 casts (24 Abolish Poison, 15 Remove Curse) into 35 clean dispels (5× Balance Druid Miz Xx's 7), anchoring F43 Council (12 Mass Insect Swarm), F46 Wild King (10 Malignancy), and F9/F14/F24/F41 curses.
- **BiS Weapon Setup & Zero Lockouts:** Held 100% uptime on Distilled Wisdom (`sp=17627`), Wicked Smoothie (`sp=1249926`), Phalanx (`sp=1250920`), and BiS Fang of the Forlorn (`item=278223`) w/ Insight (`ench=8216`, 18.0%–27.1% uptime on 13/13 bosses) + Lesser Mana Oil (`ench=2625`, `sp=25120`), left dead-button Tranquility (`sp=9863`) at 0 casts, and never tripped the Skyborne Read Leyline/Innervate lockout.
- **Sharp Triage & R9 Timer Discipline:** Only clipped Regrowth R9→R9 twice in 38 fights, with 7.60% OH on Swiftmend (2,040 eff/cast) and 0.00% OH on Healing Touch R10 (2,643 eff/cast).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | HPS (% Raid) | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **962.7** (47.4%) | 97 | 1,563.7 | 97.5% | 34.0 CPM > #1's 33.1; 35 Rej10 (54% OH) vs #1's 35 Reg9 |
| **F7** | Ancient of Decay | 1:13.7 | **938.0** (42.4%) | 99 | 1,200.8 | 99.7% | 99 parse + 12.4% WG OH; `00:03.67` idle pull, 2/5 SM, 8× Reg7 |
| **F9** | Time-Lost Battalion | 2:29.3 | **622.0** (38.9%) | 86 | 1,219.3 | 97.4% | Worst OH (56.1%); 6 dispels + Orianna Rebirth; 0 Serenity/BD procs |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **818.9** (35.1%) | 99 | 1,195.1 | 98.7% | 99 parse; 5 cancels, 3/10 SM, NS→Rejuv misfire, clipped Inn |
| **F20** | Priestess of the Eclipse | 1:35.7 | **775.9** (31.3%) | 87 | 1,387.9 | 90.6% | Grade F opener (1st heal `00:08.83`), 6 cancels (2 WG as Gondor died) |
| **F24** | Restoration of Ala'ro | 3:44.1 | **749.2** (32.8%) | 92 | 1,338.2 | 95.8% | `00:06.64` sleep; Serenity burned into 11.85s RP (`01:19.40`); 68.7s gaps |
| **F27** | Tracker Stillwind | 2:10.9 | **909.8** (34.2%) | 96 | 1,322.6 | 98.1% | 50.9% Reg9 share; ate 3 Freezing Traps, 5 cancels, 2× blocked R7 |
| **F30** | Old Gloomlurker | 2:03.2 | **902.6** (45.1%) | 90 | 1,545.9 | 96.3% | Only 2/9 SM (89.1s drought); Inn 50% wasted (`01:53.25`); blocked R7 |
| **F36** | Gharalis the Abyssal | 1:29.7 | **963.7** (37.4%) | 95 | 1,612.0 | 97.4% | Lowest OH (22.7%), but 0 GotW/AB post-F33; 12.2s opener naps |
| **F41** | Kathris the Haunted | 2:13.8 | **891.0** (50.7%) | 99 | 1,311.8 | 99.0% | Carried 50.7% raid healing w/ 0 cancels & pre-HoT SM; 0 GotW/AB |
| **F43** | Council of Thorns | 4:11.9 | **962.9** (32.2%) | 95 | 1,323.9 | 99.3% | 12 Poison dispels, 0 cancels; 0 GotW/AB, Felhunter heal, NS unused |
| **F44** | Nythus the Dreambound | 3:42.2 | **922.6** (32.6%) | 90 | 1,406.5 | 98.4% | Best opener (A-); 0 GotW/AB/Runes; SM ready 20s as Dingyy died (8 HP) |
| **F46** | The Wild King | 3:40.1 | **686.1** (28.1%) | 94 | 1,192.2 | 98.3% | 10 Malignancy dispels; still 0 GotW; 20× Rej1 (1,942 heal); 3× blocked R7 |
| **BOSS** | **All 13 Bosses** | **33:00** | **844.8** (35.5%) | **93.8** | — | **97.3%** | **#1 on 11/13, 0 deaths, 59/135 SM, 33 cancels, 38.7% Reg9 share** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **737.1** (864.2k) | — | — | **63.7%** | **4 zero-cast pulls; F33 5.43s death wiped Cleric/Mageblood/GotW/AB** |

## Opener & Prep Checklist

**Live-Calibrated Forever Opener** *(wowsims/forever Resto is currently a gear-planner stub with no healing APL—Tree of Life/Lifebloom/Nourish do not exist in P1; calibrated from live #1 Zone 3002 casts & Forever DBC):* `-10s` verify full elixir/buff stack + SP-scaling Thorns (`sp=9910`) on both tanks → `-3.5s` Rejuv R10 (`sp=9841`) on MT/OT → `-2.0s` pre-cast Regrowth R9 (`sp=9858`, 1.95s) to land on pull → `0:00–0:20` tap Faerie Fire (`sp=9907`) if uncovered, snap Swiftmend (`sp=18562`, non-consuming!) on first ≥2k dip, chain Regrowth R9 across active rot/tank frames, and pre-cast Wild Growth R3 (`sp=1238215`, 2.43s, 5× Omen of Clarity rolls) into first party AoE (spending Clearcasting `sp=16870` on WG R3 / Reg9).

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:00.23` Rej10 | Leyline `00:22.76` · Ser `00:23.51` · Pot/Rune `00:24.63` | B+ | Fastest engage (10 casts ≤20s, 0 cancels), but 8/10 opening casts were Rej10 (54% OH) over Reg9 |
| **F7** Decay | `00:03.67` Rej10 | Leyline `00:13.51` · Ser `00:14.12` · 0 Inn | C+ | `00:03.67` dead pull (FF down 15.25s); 3× Reg7 on 74s sprint; R9 overwrote Dingyy R7 at `00:23.42` |
| **F9** Battalion | `00:01.69` Reg9 | 0 CDs ≤25s · Ser unused all fight | B- | Good `Reg9 → Rej10 → WG`, but 2.82s gap (`00:04.09`), late SM (`00:19.89`), `00:21.34` Reg7 cancel |
| **F14** Sylvestris | `00:02.83` Rej10 | CDs held to `01:41` · NS→Rej misfire `00:43.54` | C | Only 1 cast in first 6.92s (2.83s late + 4.09s dead air) on twin-tank pull |
| **F20** Priestess | `00:04.17` Reg9 (CANC) | CDs held to `01:01` · 0 Pot/Rune/Inn | F | 2× cancelled opener Reg9 (`00:04.17`, `00:05.46` → 1st heal `00:08.83`) + `00:15.38` WG cancel (5 casts ≤20s) |
| **F24** Ala'ro | `00:06.64` Reg9 | Pot/Rune `00:36` · Ser wasted in `01:19.40` RP | C- | Slowest engage (`00:06.64` / `00:08.59` 1st heal on NPC `id:102`) + 0 SM in 25s; crisp Reg9+Rej10 once awake |
| **F27** Stillwind | `00:00.45` Reg9 | Leyline/Ser `00:34.5` · Pot/Rune `00:50` | D+ | Clean `Reg9 → SM → Rej10` derailed by 2× blocked R7 (`00:09.81`, `00:11.74`) + `00:11.96` R7 cancel (9.67s lost) |
| **F30** Gloomlurker | `00:02.54` Reg9 | CDs `00:59–01:02` · Inn 50% wasted `01:53.25` | C+ | 2.54s late on #1 HPS sprint; blocked R7 on Dingyy (`00:19.95`), then 89.12s SM drought |
| **F36** Gharalis | `00:00.69` Reg9 | Leyline/Ser `00:56.8` · Pot/Rune `01:01` | D | 0 GotW/AB post-F33; clean tank pair followed by 12.16s pure AFK (`00:02.66–00:14.83`), 0 SM ≤25s |
| **F41** Kathris | `00:03.24` SM | Barkskin `00:20.74` · Leyline/Ser/Pot `00:55–57` | B | Proven pre-HoT (`SM → WG → 2× Curse → Barkskin → WG`); docked for 3.24s wait, 0 GotW/AB, Reg7 on MT |
| **F43** Council | `00:06.50` Rej10 | Leyline `01:14`/`03:22` · Sup Pot `01:16` · 0 NS | D- | 0 GotW/AB; slept 6.50s, healed Felhunter Zhaadrom (`00:15.72`), then 7.06s nap (13.56s idle in 22.78s) |
| **F44** Nythus | `00:02.27` Rej10 | Leyline/Ser `00:32–34` · Pot `02:02.97` · 0 Runes | A- | Best opener: proven pre-HoT (`00:06.16` WG+SM → 4× Reg9 → WG); docked for 2.27s start, 3.32s pause, 0 GotW/AB |
| **F46** Wild King | `00:01.54` Reg9 | Leyline/Ser `01:45` · Pot/Rune `02:35` · NS `03:08` | C | Still 0 GotW; elite 10.69s tank pair derailed into 6× Rej1 (`00:12.22–22.66`) + blocked R7 (`00:21.49`) + WG cancel (`00:24.33`) |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | Distilled Wisdom (`sp=17627`, 13/13) | Keep 100% — BiS Phase 1 healing flask |
| **Weapon & Oil** | Fang of the Forlorn (`item=278223`) · Insight (`ench=8216`) + Lesser Mana Oil (`ench=2625`, `sp=25120`) | Verified P1 BiS (18.0%–27.1% Insight uptime; Lesser Mana Oil = +20 Heal/+10 MP5; Brilliant is P2+); upgrade OH Penelope's Rose `ench=7661` → Excellent Spirit +12 (`ench=7660`) |
| **Food & Elixirs** | Wicked Smoothie (`sp=1249926`, 13/13) + Phalanx (`sp=1250920`, 13/13); 0% Cleric/Mageblood/Mongoose/Kreeg/Zanza | Stack ALL five on 13/13: Greater Cleric's (`sp=1250926`, +40 Heal) + Greater Mageblood (`sp=1250948`, +20 MP5) + Mongoose (`sp=17538`, +2% Spell/HoT Crit) + Kreeg's (`sp=22790`, +25 Spi) + Gizzard Gum (`sp=10693`, +25 Spi); re-cast GotW (`sp=21850`) + AB (`sp=23028`) after every death |
| **Pots / Runes / CDs** | 1× Superior Pot (`sp=17530`, F43), 0 Runes on F44, 9/10 Self-Inn (3 clipped), Ser paired w/ Leyline | Carry Major (`sp=17531`) or Restored (`item=282013`, `sp=1312702`, 20% max mana) + Dark Runes early for 2 cycles; pair Serenity Field (`sp=1291103`) w/ Innervate (`sp=29166`) or Insight (`sp=1299796`); feed Arcane Mage on <100s sprints |
| **Trinkets & Idol** | Serenity Field (`item=272439`) + Blue Dragon (`item=19288`, 0 procs on 4/13); Mystic Mushroom (`item=249396`, +5% Spi) | Bag Royal Seal (`item=18470`, +22 Heal/+15 NR — 80% Top-20 F7, 52.7% Hyjal <2:45) + Second Wind (`item=11819`, 1,260 mana in Hyjal); upgrade Idol → Synthesis (`item=272429`) → Swiftness (`item=279250`, -3.0s SM, stacks w/ T1 5P `sp=1301250` for 9.0s SM) |
| **Armor Enchants** | Bare Head (`item=280977`), Bare Back, Bare Shoulders; Chest +10 Int (`ench=1893`), Legs +5 SP (`ench=8489`), Boots +5 Spi (`ench=851`) | Head & Legs +8 Spi (`ench=1510`) or Focus (`ench=2544`); Cloak +5 All Res (`ench=1888`); Shoulder +5 NR (`ench=2486`) or +5 All Res (`ench=2488`); Chest +4 Stats (`ench=1891`) or Mystic Rugged (`ench=8492`); optional Boots Speed +8% (`ench=8737`, never nerfed +4% `ench=911`) |
| **Talents** | 11/0/40 (Moon and Stars 1/2 `sp=16821`, Subtlety 2/3 `sp=17118`) | Drop dead points → **13/0/38** (Starlight Wrath 5/5 `sp=16814` for 1.5s Wrath JoW/OoC weaving — 6/13 Hyjal #1s) or clean **11/0/40** (Tranquil Spirit 2/5 `sp=24968`); optional **21/0/30** NG/RG on heavy rot fights (Nature's Grace `sp=16886` = 1.227s GCD for 3s) |

## Deep-Dive Forensic Receipts

<details>
<summary>Spell Mix, Downrank Collisions & Overheal Audit (13 Bosses · 1,672,404 Boss Healing)</summary>

Measured cast times from Jet Lagg's stream (Skyborne +2% Wind Blessed `sp=1259710` + Glove +1% Haste `ench=931`): Regrowth 1.95s (up to 2.79s under pushback), Wild Growth R3 2.43s (~8.0s cycle, 8.08s min on F44, 5× OoC rolls), Healing Touch R10 2.91s, Read Leyline 0.49s (127.0s min spacing), Swiftmend 1.46s GCD (15.07s min on F43), Serenity Field off-GCD (339.04s min live spacing F30→F36).

| Spell & Exact ID | Boss Share | Eff. Heal | Casts / Procs | Eff / Cast | OH % | Forensic Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Regrowth R9** (`sp=9858`) | **38.70%** | 647,213 | 227 | 2,851 | 31.94% | Below Wiki <40% Red Flag (#1s run 57%–68%; 1,462 HPS/cast-sec) |
| **Rejuvenation R10** (`sp=9841`) | **26.09%** | 436,400 | 379 | 1,152 | 44.12% | Inverted 0.60:1 Reg9:Rej10 ratio (789 HPS/cast-sec, +12.2% OH vs Reg9) |
| **Wild Growth R3** (`sp=1238215`) | 13.25% | 221,618 | 66 | 3,358 | 43.48% | Sharp on F7 (12.4% OH), heavy on F44 (13) & F46 (9); rolls 5× OoC |
| **Bloom** (`sp=1328622`) | 9.48% | 158,579 | 586 procs | 271 | 65.89% | Strong Spirit scaling dragged down by Rejuv-padding OH (69.3% on F46) |
| **Swiftmend** (`sp=18562`) | 7.20% | 120,339 | 59 / 135 | 2,040 | **7.60%** | Best instant button (non-consuming!) pressed at only 43.7% efficiency |
| **Regrowth R7** (`sp=9856`) | 4.53% | 75,741 | 48 | 1,578 | 42.06% | 19 total HoT collisions (12 blocked by active R9 + 7 R9 overwrites) |
| **Healing Touch R10** (`sp=9889`) | 0.63% | 10,572 | 4 | 2,643 | **0.00%** | Phase 1 max rank; zero OH—pair every NS with HT R10, not Regrowth |
| **Rejuvenation R1** (`sp=774`) | 0.12% | 1,942 | 20 (all F46) | 97 | — | 10% +Heal floor trap: burned 30.0s (13.6% of F46) from `00:12.22–01:35.35` |

- **Exact Regrowth R7 (`sp=9856`) Tank Collisions (8 boss blocked + 4 trash + 7 R9→R7 clips):** F27 Dingyy R9 (`00:02.40`) → blocked R7s at `00:09.81` (+7.41s) & `00:11.74` (+9.34s); F30 Dingyy blocked at `00:19.95` (+15.46s); F36 Dingyy R9 (`00:29.96`) → blocked R7s at `00:44.61` (+14.65s) & `00:46.67` (+16.72s); F46 Dingyy blocked at `00:21.49` (+10.80s) and Archdruid Bam blocked at `02:55.03` (+8.70s) & `02:57.12` (+10.79s), cratering F46 R7 to 3.6/9 ticks; F7 R9 overwrote Dingyy's R7 at `00:23.42` (+6.17s), deleting 21s of HoT + Bloom.

</details>

<details>
<summary>Boss Cadence, Cooldown & Triage/Death Audit (All 13 Bosses · 333.19s Dead Gaps · 33 Cancels)</summary>

| Fight | Busy (GCDs) | OH % | Rej10/1 · Reg9/7 | WG · SM | Canc | Dead Gaps >2.5s (Worst Timestamps & Cause) | CDs, Pots, Runes & Innervate |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **F1** | 90.0% (63/77.7) | 44.1% | 35/0 · 12/7 | 2 · 5/8 | 0 | 3.08s (1): `01:23.12–01:26.20` (FoN spawn) | Ley `00:22.76`, Ser `00:23.51`, Pot/Rune `00:24.63`, Inn→Self `01:26.20`, NS 0 |
| **F7** | 83.4% (35/49.2) | 43.6% | 14/0 · 6/8 | 3 · 2/5 | 1 | 3.67s (1): `00:00.00–00:03.67` (avoidable pull; FF down 15.25s) | Ley `00:13.51`, Ser `00:14.12`, NS+HT `00:35.69`, 0 Pot/Rune/Inn |
| **F9** | 76.5% (68/99.5) | 56.1% | 32/0 · 15/1 | 5 · 6/10 | 2 | 20.10s (6): `01:21.13–01:25.43` (4.30s), `00:26.15–00:30.27` (4.11s as Ori died) | NS+HT `00:45.68`, Rez(Ori) `00:49.91`, Pot/Rune `00:53.64`, Inn `01:48.20`, Ser 0 |
| **F14** | 73.4% (62/98.9) | 42.4% | 22/0 · 15/8 | 7 · 3/10 | 5 | 28.87s (8): `02:08.73–02:14.01` (5.28s), `00:33.03–00:37.40` (4.37s), `00:02.83–00:06.92` | NS→Rej misfire `00:43.54`, Ley/Ser `01:41`, Pot/Rune `01:45.84`, Inn `02:14.01` (clip 5.7s) |
| **F20** | 64.3% (36/63.8) | 36.6% | 16/0 · 14/1 | 1 · 2/7 | 6 | 19.27s (5): `00:00–04.17` + 2× Reg9 canc; `00:15.38–00:19.57` WG canc; `01:13.05–01:17.13` (2× WG canc) | NS+HT `00:43.79`, Ley `01:01.40`, Ser `01:02.27`, 0 Pot/Rune/Inn |
| **F24** | 68.4% (90/149.4) | 46.4% | 46/0 · 23/5 | 4 · 6/15 | 3 | 68.68s (15): `01:19.40–01:31.25` (11.85s Wave RP), `02:02.98–02:10.11` (Debilitate), `00:00–06.64` | Pot/Rune `00:36` & `02:40`, Ley `01:18.18`, Ser `01:19.40` (wasted RP), Inn `03:27.85` (clip 3.8s), NS 0 |
| **F27** | 76.5% (58/87.2) | 38.5% | 22/0 · 20/3 | 3 · 6/9 | 5 | 26.00s (7): `00:11.96–00:17.51` (5.56s R7 canc), `01:31.02–01:35.88` (3× Traps), `01:01.52–01:05.53` | Ley/Ser `00:34.51`, Pot/Rune `00:50.00`, Inn `01:41.69`, NS 0 |
| **F30** | 73.3% (52/82.2) | 39.9% | 28/0 · 8/5 | 7 · 2/9 | 3 | 17.46s (5): `01:47.40–01:53.25` (5.85s Wail), `00:26.78–00:30.49` (3.71s), 89.12s SM drought | Ley/Ser `00:59.72`, Pot/Rune `01:01.82`, Inn `01:53.25` (50% wasted — 9.99s left!), NS 0 |
| **F36** | 69.6% (38/59.8) | 22.7% | 25/0 · 4/4 | 2 · 2/6 | 0 | 26.10s (4): `01:19.68–01:29.71` (Piercing Wail `sp=1287735` 8s CC), `00:02.66–00:08.88`, `00:08.88–00:14.83` | Ley/Ser `00:56.76`, Pot/Rune `01:01.17`, 0 NS/Inn |
| **F41** | 77.6% (60/89.2) | 41.1% | 27/0 · 19/1 | 5 · 4/9 | 0 | 18.03s (4): `00:32.39–00:40.80` (8.41s Tether + Soul Rip `sp=1269555`), `01:13.79–01:17.31` | Barkskin `00:20.74`, Ley/Ser/Pot `00:55–57`, Inn `01:33.69`, 0 Rune/NS |
| **F43** | 81.0% (124/168) | 28.9% | 54/0 · 30/0 | 5 · 9/17 | 0 | 53.13s (13): `00:15.72–00:22.78` (7.06s post-Felhunter), `00:00–06.50`, `04:07.02–04:11.94`, 92.11s SM drought | Ley `01:14`/`03:22`, Ser `01:15.55`, Sup Pot `01:16.14`+Rune, Inn `02:00.28`, Maj Pot/Rune `03:22.84`, **0 NS** |
| **F44** | 73.5% (91/148.2) | 47.0% | 26/0 · 42/0 | 13 · 5/15 | 4 | 30.03s (8): `03:27.74–03:33.32` (5.58s), `00:40.48–00:44.82` (Rebirth canc → 7.37s stall), `02:19.19–02:22.39` | Ley `00:32`/`03:24`, Ser `00:34.06`, NS+WG `00:57.34`, Pot `02:02.97`, Rez(Dingyy) `02:08.19`, Inn→Arabella `03:20.97`, **0 Runes** |
| **F46** | 80.0% (105/146.8) | 43.4% | 32/20 · 19/5 | 9 · 7/15 | 4 | 18.76s (6): `01:50.95–01:55.80` (4.84s Fixate), `00:56.91–00:59.78`, `03:37.28` EOF HT canc | Ley `01:44.94`, Ser `01:46.83`, Pot/Rune `02:35.31`, Inn `03:04.75`, NS+Reg9 `03:08.58` |

#### Death & Critical Triage Forensics

| Fight & Time | Victim | Lethal Sequence | Jet Lagg Casts & Verdict |
| :--- | :--- | :--- | :--- |
| **F33** `00:05.43` | **Jet Lagg** | 10 melee hits (636, 664 … 1,065 + 469 ok) from 6,028 HP *(F34 +10.83s `ts=3796680` was unmapped `playerId:0`, 3,948 HP)* | **100% Preventable (Costliest Death):** Idle 4.01s to 1,395 HP → NS+Reg9 (`00:04.13`, +1,890) → Pearl of Elune (`sp=1262321`, `00:04.88`). **No Barkskin (`sp=22812`), no Bear Form, no NS+HT R10**; wiped Cleric's/Mageblood in 5.41s + sparked 5-boss GotW blackout. |
| **F20** `01:13.67` | Gondor Gondor | Collapsing Star + Lunar Mark rot | Cancelled back-to-back WG at `01:10.95` & `01:13.05` (4.08s dead air = 0 healing across final 6s). |
| **F43** `03:26.87` | **Dingyy Il (MT)** | Hung at 5,529–6,495/10,689 HP for 3.47s (`03:22.92–03:26.39`) → Maul 4,514 (`03:26.39`) + Melee 1,714 (+2,013 ok) | **Preventable:** `03:21.68` Leyline → `03:22.84` Pot → `03:23.65` Rune → **3.75s zero healing (`03:22.17–03:25.92`)** → WG landed 1.49s late (`03:28.36`). **NS sat off CD all 4:12** — `NS + HT R10` saves MT past 9,000 HP. |
| **F44** `00:36.20` | **Dingyy Il (#1)** | 7,387 HP (`00:34.66`) → Breath 6,431 + Brambles 1,076 | `00:31.55` Leyline + `00:34.06` Serenity created 3.46s heal pause (`00:32.04–00:35.50`), then Regrowth went to Gondor while **both SM (ready `00:21.16`) & NS were UP**. |
| **F44** `00:40.68` | Claude Pal | Crushing Brambles (326 overkill) | Waited 3.03s → started Rebirth (`00:40.48`) → **cancelled Rebirth** → 7.37s zero-heal stall (`00:37.45–00:44.82`). |
| **F44** `00:57.37` | Mega Pìnt | 6,670 1-shot melee (>6,448 max HP) | Unhealable post-tank loss; Jet rightly snapped `NS + WG` (`00:57.34`/`00:57.53`). |
| **F44** `02:02.01` | **Dingyy Il (#2)** | 6,672/8,679 HP → Breath 6,431 (`02:01.90`) + Agony 241 (**8 overkill!!**) | **100% Preventable (8 HP!):** Had active Regrowth (`01:56.71`) + Rejuv (`01:57.43`) on Dingyy, yet cast Rejuv on Eg Bert (`01:58.92`) & **self (`02:00.54`)** while **SM sat ready for 20s (`01:42.04–02:02.01`)**! |
| **F44** `02:21–22` | Mass (83 ok) & Doubt (844 ok) | 6–7 ticks Crushing Brambles (1,203/1.5s); Orianna died `03:31.27` (SoR expiry after `~03:16.1`) | Landed clutch 2,027 Reg9 on Doubt (`02:19.19`), then paused **3.20s (`02:19.19–02:22.39`)** right as both died. |

- **Raid Utility Check:** Faerie Fire (`sp=9907`, 0 casts) raid average was 92.5% (100% F24, 98.5% F44, 98.0% F36), but dropped to 79.32% on F7 (15.25s down), 87.24% F27 (16.70s down), 88.85% F9, and 88.99% F43 (27.7s down).

</details>

<details>
<summary>#1 Benchmark Decomposition (Bandalar, Council & Wild King) + Talents & Gear Audit</summary>

| Metric | F1 Jet (11/0/40) | F1 #1 Littlecat (11/0/40) | F43 Jet (11/0/40) | F43 #1 Lightwater (21/0/30) | F46 Jet (11/0/40) | F46 #1 Voq Voq (11/0/40) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Dur / HPS** | 1:56.5 / **962.7** | 2:24.9 / **1,563.7** (+601) | 4:11.9 / **962.9** | 4:26.3 / **1,323.9** (+361) | 3:40.1 / **686.1** | 3:51.0 / **1,192.2** (+506) |
| **Casts (CPM) · OH%** | 66 (34.0) · 44.1% | 80 (33.1) · **17.8%** | 129 (30.7) · 28.9% | 148 (33.3) · 30.5% | 109 (29.7) · 43.4% | 110 (28.6) · **31.5%** |
| **Regrowth R9 (`sp=9858`)** | 12 (31.3%, 21.2% OH) | **35 (57.2%, 11.0% OH)** | 30 (41.7%, 25.0% OH) | **78 (67.9%, 24.8% OH)** | 19 (34.5%, 29.5% OH) | **52 (58.8%, 26.1% OH)** |
| **Downrank Regrowth** | 7× R7 (`sp=9856`) | 6× R6 (`sp=9750`, 9.0/9) | 0 | 0 | 5× R7 (3.6/9 ticks!) | 2× R6 (`sp=9750`, 9.0/9) |
| **Rejuv R10 / R1** | **35** (54% OH) / 0 | 22 (20% OH) / 6 | **54** (27% OH) / 0 | 37 (36% OH) / 4 | 32 (47% OH) / **20** | 23 (30% OH) / **0** (3× R8 `sp=9839`) |
| **WG · SM · Bloom** | 2 · 5 · 46 (66% OH) | 2 · 2 · 62 (40% OH) | 5 · 9 · 84 (47% OH) | 0 · **12** (2.7 CPM) · 101 | 9 R3 · 7 · 67 (69% OH) | 8 R3+3 R1 · 7 (0% OH) · 68 |
| **Key Buffs / Procs** | No Cleric/MB/Mong/Kreeg | BD 25.6%, Ser 10.4%, Inn 27.6% | **0 GotW/AB/Elixirs** | NG 49.7%, 656 Spi, Mong/Kreeg | **0 GotW/Elixirs** | Full Cleric/MB/Mong/Kreeg + Synthesis |

#### Talent Tree Options vs. Forever 1.60.1 Meta (n=260 Hyjal Top-20)

| Build | Meta Share | Key Nodes | Classic+ Forever Verification Note |
| :--- | :---: | :--- | :--- |
| **Jet Current (11/0/40)** | 37.7% | Moon and Stars 1/2 (`sp=16821`), Subtlety 2/3 (`sp=17118`) | Both nodes gave 0 value across 38 fights; Moonglow (`sp=16845`) ONLY cuts damage spell mana (Wrath/Thorns), 0% healing discount. |
| **Recommended (13/0/38)** | 35.4% (6/13 #1s) | Drops Subtlety/Reach/Moon → Starlight Wrath 5/5 (`sp=16814`) | Unlocks 1.5s Wrath weaving in calm windows for mana-positive JoW + Omen of Clarity procs and trash DPS. |
| **Clean 11/0/40 (Voq Voq)** | 37.7% | Subtlety → Tranquil Spirit 2/5 (`sp=24968`), Moon → Wrath 1/5 | Keeps Nature's Reach 2/2 + Wild Growth with zero dead points. |
| **Specialist (21/0/30 NG/RG)** | Rot #1s | Drops WG/NS/Naturalist (doesn't speed Reg!) → Nature's Grace (`sp=16880`) | Forever NG (`sp=16886`) grants +10% cast speed & -10% GCD (1.227s GCD!) for 3.0s non-consumed on every direct crit (~50% uptime). *(18/0/33 Insect Swarm `sp=5570` = 19.6% meta only if no Balance Druid.)* |

#### Slot-by-Slot Gear, Trinket & Enchant Audit (F1 → F24 → F46: 0 Swaps)

| Slot | Equipped (ilvl) | Current Enchant | Phase 1 BiS / Upgrade |
| :--- | :--- | :--- | :--- |
| **Head** | Grovekeeper Cover (`item=280977`, 70) | **NONE** | +8 Spirit (`ench=1510`) or Focus +8 Heal/SP (`ench=2544`); keep for T1 5P (`sp=1301250`, -3.0s SM) |
| **Back / Shoulders** | Soulwoven Drape (61) / Wildheart (60) | **NONE / NONE** | Cloak +5 All Res (`ench=1888`); Shoulder +5 NR (`ench=2486`) or +5 All Res (`ench=2488`) |
| **Chest / Legs** | Robes of the Exalted (63) / Moonwoven (65) | +10 Int (`ench=1893`) / +5 SP (`ench=8489`) | Chest +4 Stats (`ench=1891`) or Mystic Rugged (`ench=8492`); Legs +8 Spi (`ench=1510`) or `ench=8492` |
| **Feet / Hands / Wrist / Neck** | Footpads (`item=278522`, 70) / Wildheart / Bleak Howler / Cainwyn | +5 Spi (`ench=851`) / +1% Haste (`ench=931`) / +24 Heal (`ench=2566`) / +11 Heal (`ench=8219`) | Strong BiS core; optional Feet Speed +8% (`ench=8737`, never nerfed +4% `ench=911`) |
| **Weapon / OH** | Fang (`item=278223`, 70) / Penelope's Rose | Insight (`ench=8216`) + Oil (`ench=2625`) / Wisdom (`ench=7661`) | BiS weapon combo; upgrade OH → Excellent Spirit +12 (`ench=7660`) |
| **Trinkets / Idol** | Serenity (`item=272439`) + Blue Dragon (`item=19288`) / Mystic Mushroom (`item=249396`) | 0 swaps (BD 0 procs on F9/F20/F27/F36) | Bag Royal Seal (`item=18470`) + Second Wind (`item=11819`, 1,260 mana); Idol → Synthesis (`item=272429`) → Swiftness (`item=279250`) |

</details>

<details>
<summary>Trash Activity & Dispel Breakdown (All 25 Pulls · 737.1 HPS · 63.7% Busy · 35 Dispels)</summary>

**Dispel Audit:** 35/39 casts (89.7% eff: 24 Abolish Poison, 15 Remove Curse; 5× Miz Xx's 7) — F43 Council 12, F46 Wild King 10, F9 Battalion 6, F14 3, F24 2, F41 2. **Trash Totals:** 864,199 eff healing (737.1 HPS, ~36.5% OH), 430/781.6 on-GCD casts (63.7% busy), 355.8s dead gaps, 4 zero-cast pulls (F10, F15, F29, F35), 1 death (F33).

| Pull | Mob Pack | Dur | Busy (Casts) | 1st Cast | Gaps >2.5s | Top Spells & Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 82.5% (26) | `00:00.35` | 5.31s | Rej:15, Reg:7, WG:3, SM:1 (1 EOF Reg9 cancel) |
| **F4** | Druid of the Claw | 115.9s | 63.6% (44) | `00:00.99` | 43.33s | Rej:27, Reg:11, SM:3, WG:3 (2 cancels; 2× R7→R9 collisions) |
| **F5** | Druid of the Claw | 25.7s | 38.5% (6) | `00:16.32` | 16.32s | Rej:3, Reg:2, SM:1 (16.3s late entry / drinking) |
| **F6** | Druid of the Claw | 71.4s | 79.2% (32) | `00:01.11` | 10.47s | Rej:14, Reg:13, WG:3, SM:2 (1 cancel; 1× R7→R9 + 1× R9→R7 clip) |
| **F10** | Huntress | 3.2s | 0.0% (0) | `00:00.89` | 0.00s | 1 Reg9 BeginCast cut off by 3.2s pack death |
| **F11** | Blackthorne Sentinel | 39.4s | 72.3% (15) | `00:09.50` | 15.33s | Rej:6, Reg:5, HT:2, SM:1 (9.5s late entry) |
| **F12** | Druid of the Claw | 38.9s | 81.3% (19) | `00:01.62` | 3.47s | Rej:12, Reg:5, SM:1, WG:1 (2 cancels) |
| **F13** | Druid of the Claw | 56.8s | 77.1% (28) | `00:05.20` | 14.90s | Rej:22, Reg:4, SM:2 (1 WG cancel) |
| **F15** | Starsong / Sendariel | 11.7s | 0.0% (0) | — | 0.00s | Zero casts during 11.7s skirmish |
| **F16** | Starsong / Sendariel | 17.1s | 84.0% (9) | `00:02.42` | 0.00s | Rej:7, Reg:2 |
| **F17** | Blackthorne Sentinel | 28.9s | 78.5% (13) | `00:03.04` | 3.04s | Rej:7, Reg:5, WG:1 (1 Leyline EOF cancel) |
| **F18** | Ancient Protector | 30.4s | 66.7% (12) | `00:05.99` | 11.27s | Rej:6, Reg:5, SM:1 (1 Reg9 cancel) |
| **F19** | Elder Frostsaber | 83.8s | 66.7% (27) | `00:06.17` | 31.00s | Reg:12, Rej:10, WG:2, Revive:1 (Shakin Bacøn died `00:12.08`) |
| **F22** | Snow Giant | 159.4s | 51.8% (47) | `00:02.80` | **73.54s** | Rej:27, Reg:13, WG:4, SM:1, Barkskin:1 (4 cancels incl. 3× Reg9 `00:46–00:49`) |
| **F23** | Stone Giant | 44.6s | 52.2% (14) | `00:00.10` | 22.31s | Rej:7, Reg:3, Travel:1, SM:1, Leyline:1 |
| **F25** | Blackthorne Ranger | 34.5s | 68.1% (12) | `00:05.80` | 12.69s | Reg:9, Rej:2, WG:1, NS+Reg9 `00:15.49` (Claude Pal) |
| **F26** | Snow Giant | 16.7s | 83.9% (6) | `00:01.43` | 4.70s | Reg:4, Rej:1, WG:1 (1 EOF Reg9 cancel) |
| **F28** | Starsong / Sendariel | 111.9s | 57.6% (37) | `00:04.05` | **55.83s** | Rej:16, Reg:13, SM:4, HT:1 |
| **F29** | Gloomlurker trash | 8.7s | 0.0% (0) | — | 0.00s | Zero casts during 8.7s reset |
| **F33** | **Underdusk Frenzy** | **5.4s** | 55.2% (2) | `00:04.01` | 4.01s | **DIED (`00:05.43`):** idle 4.01s → NS+Reg9 (`00:04.13`) → Pearl (`00:04.88`); no Barkskin |
| **F35** | Underdusk Frenzy | 5.1s | 0.0% (0) | — | 0.00s | Zero casts recovering from F33 |
| **F37** | Ancient Protector | 95.7s | 55.0% (33) | `00:04.00` | **50.55s** | Rej:23, Reg:7, SM:1, Thorns:1 (1× R7→R9 + 1× R9→R7 clip) |
| **F38** | Stone Giant | 26.2s | 52.8% (8) | `00:03.82` | 13.96s | Rej:4, Reg:2, SM:1, WG:1 |
| **F39** | Druid of the Claw | 52.8s | 73.2% (23) | `00:02.25` | 8.96s | Rej:14, Reg:5, WG:2, SM:2 (1 EOF Reg7 cancel) |
| **F40** | Druid of the Claw | 33.9s | 85.8% (17) | `00:02.32` | 0.00s | Rej:9, Reg:6, WG:1, SM:1 |

</details>
