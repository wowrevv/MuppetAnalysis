# Jet Lagg — Restoration Druid Barrow Deeps Review

**Verdict:** You anchored **#1 effective healing on all 8 bosses (750.8 HPS, 53.25% share, 96 Sonya, 93 Tangleclaw, 91 Chillhowl)** and all 34 trash pulls (50.53%), went 7-for-7 on Curse of Doom, and brought the exact #1 Serenity Field + Blue Dragon hardware. Five fixable leaks kept you off 95+ speedrun pace: 0% Faerie Fire on 3 bosses (~202 lost Raid DPS), 87.5–100% HoT deletion from downranked Regrowth R7 colliding with R9, 0 Barkskin and 0 Rebirth casts all raid, a `1:37.16` Tangleclaw Innervate locking it out of Chillhowl where you stood `9.93s` in Blizzard, and casting Mark of the Wild on F27 while the MT sat at 20.7% HP.

## Priority Fixes

1. **Lock Faerie Fire R4 into Pull GCD #1 on every boss (+~202 Raid DPS / ~274.7k boss damage):** **Proof:** As our sole Druid (and because Faerie Fire `sp=9907` does not stack with Curse of Recklessness `sp=11717` per `EV-0256` while Warlock runs CoE `sp=1311680`), leaving FF at 0.0% on Well (-420.0 Raid DPS), Torment (-256.9), and Sonya (-213.1, armor mit 10.64% vs Progress's 6.54%) plus `1:02–2:05` opener delays on F10/F18/F34 taxed 7 physical raiders across the whole clear. **Fix:** Cast Faerie Fire R4 (`sp=9907`) at `0:01` every pull, verify no resist at 0% hit (F34 `2:04.90` resisted → `2:06.37`), and refresh every `38s`.
2. **Stop casting Regrowth R7 onto tanks already wearing Regrowth R9 (recovers 87.5–100% deleted HoT ticks):** **Proof:** On F41 Sonya, 8/8 Regrowth R7 (`sp=9856`) casts onto R9 tanks yielded just 9/72 ticks (1.12/cast = 87.5% HoT blocked by `dot.go` RankGroup!), F10/F37 returned 0 ticks (100% loss), and 27 trash casts averaged 4.07/9 ticks (54.8% loss). **Fix:** Never mix Regrowth ranks on tanks—spot-heal active-R9 tanks with Healing Touch R7 (`sp=8903`, 75% coef) / R8 (`sp=9758`, 100%) / R10 (`sp=9889`, 0% OH on F10/F26/F41), and save Regrowth R6 (`sp=9750`, 305 mana, 95% coef) or R7 strictly for non-R9 targets.
3. **Move out of Chillhowl Blizzard and bind Barkskin (0 casts all raid → prevents both boss deaths):** **Proof:** On F26 (`2:37.53`), you stopped at `2:22.12` for Read Leyline (`sp=1259705`) and stood `9.93s` inside Blizzard (`sp=1311628`, 3 avoidable ticks = 1,636 Frost = 1.78× your 921 overkill), while on F10 (`3:33.49–3:37.51`) unpressed Barkskin (`sp=22812`, -20% Phys DR + 100% pushback immunity, usable while CC'd) would have shaved ~1,445 physical damage off Arrax's 508-overkill finish. **Fix:** Sidestep ground AoE immediately after tick 1 and press 1m-CD Barkskin (`sp=22812`) for pushback-free self-Regrowths and physical emergencies.
4. **Press Rebirth on boss deaths and don't freeze on tank busters (prevents F10 9-death collapse):** **Proof:** On F10 Khalith, Rebirth (`sp=20748`) stayed at 0 casts across `25.06s` (`2:56.87→3:21.93`) after 4 melee died to Gallows, and at `3:20.11` you Rejuv'd Syntak Arrow `0.33s` after Dreadful Pierce (`3:19.78`, 2,965) dropped Eg Bert to 22.6% HP (`3.67s` zero casts on Eg → lethal `3:21.93` Blight, 547 overkill, triggering 3 backline deaths). **Fix:** Fire Regrowth R9 on tank busters immediately and combo `Barkskin → Rebirth` (`2.0s`, pushback-proof) the moment a tank or top melee drops (battle-rez expires if combat ends unaccepted).
5. **Skip late Tangleclaw Innervate so it is live for Chillhowl, and never overlap Read Leyline (fixes F26 OOM):** **Proof:** Popping Innervate (`sp=29166`) at `1:37.16` on 52.3%-OH Tangleclaw (`2,338.43s` report time, with only `29.6s` trash F24+F25 before Chillhowl) locked its `360s` CD until `2,698.43s`—`9.0s` after Chillhowl died—forcing 6 panic Rejuv R1s (`sp=774`) and a fatal mid-Blizzard Read Leyline. **Fix:** Skip Innervate on Tangleclaw (or use `<1:10`), stack Innervate with Serenity (`sp=1291103`) / Insight (`sp=1299796`) / Blue Dragon (`sp=23684`), and keep Read Leyline (Energized `sp=1270842`) strictly staggered since Innervate cancels/blocks it.
6. **Heal first, Mark of the Wild second on post-rez trash pulls (saves F27 MT death):** **Proof:** On F27 (`0:09.3`), you cast Mark of the Wild (`sp=9885`) while MT Dingyy Il sat at 2,157/10,419 HP (20.7%) with 0 heals received and Swiftmend off CD for `31.1s` (since `2:35.18` F26), dying `2.8s` later at `0:12.12` (140 overkill) while Maes cast 3 raid Prayers. **Fix:** On any combat pull after a res, land `Rejuv R10 → Swiftmend` or Regrowth R9 first and hold raid buffs until tanks sit >80% with HoTs rolling.
7. **Close `74–101s` Swiftmend droughts (adds ~12.3k cheap effective healing on Chillhowl alone):** **Proof:** Forever's `15s`-CD Swiftmend (`sp=18562`, ~2,050 non-crit / 3,075 crit at 17.3% boss OH / 5.9% trash OH) **never consumes your HoT**, yet you used only 40/86 (46.5%) boss CDs with `101.17s` (F26), `100.89s` (F10), `85.96s` (F34), `74.44s` (F21), and `62.04s` (F41) droughts. **Fix:** Fire Swiftmend proactively every `15–18s` on any HoT'd target missing ≥2,000 HP, saving ~2,000+ mana per boss.
8. **Shift into Forever's Regrowth R9 engine and use Forever's `MaxLevel >= 48` downranks (cuts 41–58% OH & boosts HPS):** **Proof:** #1 Forever Resto Druids derive 57–68% of HPS from 525-mana critting Regrowth R9 (`sp=9858`, 13.5–17.6 CPM) vs your 33.5% (5.2 CPM), while you blanketed 240 max-rank Rejuv R10 (`sp=9841`, 335 mana, 49–51% OH on 4 bosses) and 1,050-mana Wild Growth R3 (`sp=1238215`, 61.6% trash OH). **Fix:** Ramp Regrowth R9 on heavy rot fights, replace raid-blanket R10 with 100%-coef Rejuv R8 (`sp=9839`, 235 mana, -24% cost) or 85%-coef R7 (`sp=8910`, 195 mana), sink Clearcasting (`sp=16870`) into Wild Growth R3 (5× OOC rolls!), and use Wild Growth R1 (`sp=408120`, 550 mana) on light rot/trash.
9. **Adopt speed-clear healer tempo: walk-drink, weave Wrath/Moonfire, and pre-roll Abolish Poison (cuts `23:38` OOC idle):** **Proof:** You logged 0 walk-drink ticks, 64.3% trash activity (17.8 CPM), 0 boss damage on 52–58%-OH fights (vs Vexillum's Momoh Barasi at 15.3k boss / 44.0k trash dmg, 92.0% active!), and cast Abolish Poison (`sp=2893`) `4.4–11.6s` reactively on Khalith (`2:18.03` overlapped Eg Bert's `2:17.97` Cleanse; `<1.0s` dupes on F8/F32/F35/F39/F40). **Fix:** Walk-drink into pull starts, weave Wrath on JoW bosses during >50%-OH openers, and pre-roll Abolish Poison `2s` ahead of Arrax's strict `25.5s` Ruinous Blight timer.
10. **Fill all 5 bare enchant slots, add +50 stackable Spirit, and move 1 dead talent point (+76–152 Spirit & +8% run speed):** **Proof:** Feet (BiS ilvl 70 Footpads), Legs, Head, Back, and Shoulders all had `ench=NONE`, you skipped stackable Kreeg's + Gizzard Gum, and Moon and Stars 1/2 gave 0.0 boss value inside your already-BiS `11/0/40` spec. **Fix:** Apply Speed +8% (`ench=8737`, NOT nerfed +4% `ench=911`!) to Boots, +8 Spirit (`ench=1510`) to Legs/Head, +5 All Res to Cloak (`ench=1888`) & Shoulders (`ench=2488`), verify OH +12 Spirit (`ench=7660`), drink Kreeg's (`sp=22790`) + Gizzard Gum (`sp=10693`), and move Moon and Stars → Nature's Reach / Starlight Wrath (keep `11/0/40`—do NOT buy Moonglow `sp=16845` myths!).

## What You Nailed

- **#1 Raid Healing Anchor (1.78M Eff Heal, 96 Sonya):** Led effective healing on 8/8 bosses (53.25% share) and 34 trash pulls (50.53%), posting 96 Sonya (21.6% RG R9 OH), 93 Tangleclaw, 91 Chillhowl, and cleanly solo-healing the final `32.6s` of Del'lynar after Maes Tro died.
- **Elite Rejuvenation Completion Fueling Bloom (`sp=1328622`):** Averaged 4.86/5.00 ticks per boss Rejuv (spotless 5.00/5.00 on Sonya, 4.96/5.00 on Khalith/Tangleclaw), generating 124,195 effective passive Bloom healing.
- **100% Curse of Doom & High-Volume Poison Cleansing:** Removed 7/7 Curse of Doom (`sp=1308856`) cleanly on the `4:17.5` F20 Ursa marathon (plus F19 Curse of Weakness) and stripped 39 poisons (12 Blights, 21 Knives, 5 Charges, 1 Deadly IV).
- **Wiki-Verified #1 Regen Hardware & Consumable Core:** Already running BiS Serenity Field (`item=272439`) + Blue Dragon (`item=19288`, 61.7% Barrow Top-20; 9.2–28.2% up), Insight (`ench=8216`, 18.4–23.5% up) + Lesser Mana Oil (`ench=2625`), Mystic Mushroom (`item=249396`, keep it!), Distilled Wisdom (`sp=17627`), Cleric's, Mageblood, +20 Spirit food, 9 Mana Pots, and 4 Dark Runes.

## Boss & Trash Scorecard

| Fight | Encounter | Dur | HPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | Well of Sorrow | 2:08 | **1,174.5** | 83 | 1,866.5 | 29.1 CPM | 0% FF (-420 Raid DPS); 36.2% OH; 0 Pot/Serenity/Leyline |
| **F10** | Khalith | 3:46 | **721.9** | 81 | 1,377.6 | 23.1 CPM | 19% FF; 0 Rebirth; `100.9s` SM gap; died `3:37.51` (0 Barkskin) |
| **F18** | Amethrax | 2:11 | **569.9** | 47 | 1,288.5 | 24.2 CPM | 57.6% OH; FF at `1:02.61`; burned Innervate+Pot+Serenity on low dmg |
| **F21** | Elder Tangleclaw | 2:28 | **691.2** | 93 | 1,171.2 | 24.7 CPM | 52.3% OH; `1:37.16` Innervate locked F26; `85.4s` FF & `74.4s` SM gaps |
| **F26** | Chillhowl | 2:44 | **800.1** | 91 | 1,534.5 | 23.5 CPM | No Innervate (`9.0s` short); `101.2s` SM gap; `9.93s` Blizzard death `2:37.53` |
| **F34** | Del'lynar Songwood | 2:39 | **580.5** | 83 | 1,017.6 | 24.1 CPM | Solo-healed final `32.6s` cleanly; FF `2:06.37`; `86.0s` SM gap; 53.8% OH |
| **F37** | Torment of Sayaad | 2:14 | **689.2** | 60 | 1,309.2 | 23.7 CPM | 0% FF (-257 Raid DPS); 0 Serenity/Leyline; 45.1% OH; 1 RG R7 (0 ticks) |
| **F41** | Sonya Darkhallow | 4:32 | **796.4** | 96 | 1,069.9 | 22.9 CPM | Raid-best parse; 5.0/5 Rejuv ticks; 0% FF; 8 RG R7s lost 87.5% HoT |
| **BOSS** | **All 8 Bosses** | **22:42** | **750.8** | **79** | — | **89.9%** | **1.02M eff (53.3% #1), 41.4% OH, 24.1 CPM, 0 boss dmg, 0 Barkskin/Rebirth** |
| **TRASH** | **All 34 Pulls** | **29:13** | **434.1** | — | 458.6 | **64.3%** | **760.6k eff (50.5% #1), 42.1% OH, 17.8 CPM, 14.4k dmg; F27 `0:09.3` MotW** |

## Opener & Prep Checklist

**Wiki-Triangulated Forever Resto Opener *(wowsims stub has `enableHealing: false`)*:** `-10s Kreeg's + Gizzard Gum + Thorns` (`sp=9910`) on MT → `-3.5s Rejuv R10` (`sp=9841`) on MT (arms `0:00` Swiftmend + `+11.5s` Bloom) → `-2.0s Regrowth R9` (`sp=9858`) landing on pull → `0:01 GCD #1 Faerie Fire R4` (`sp=9907`, verify hit!) → `0:03–0:18 Roll Regrowth R9 + first ≥2k-dip Swiftmend` (`sp=18562`) + `Clearcasting → WG R3` (`sp=1238215`) → `0:35–0:50 Major Mana Pot + Dark Rune` at -2,000 mana + safe Read Leyline (staggered from Innervate).

| Opener Phase | Target Forever Standard | Verified Barrow Deeps Receipt | Grade | Exact Fix |
| :--- | :--- | :--- | :---: | :--- |
| **Pre-Pull Stack** | Flask + Elixirs + Oil + +50 Spirit | Nailed core stack; missing Kreeg's + Gizzard Gum & 5 bare enchants | B+ | Add +50 stackable Spirit & enchant all 5 slots |
| **Pre-Cast HoTs** | `-3.5s Rejuv R10 → -2.0s RG R9` | 5.2 CPM RG R9 (vs #1 13.5–17.6); 24.1 total CPM; 0 walk-drinks | C | Pre-roll MT HoTs & walk-drink into trash pulls |
| **Pull GCD #1** | `0:01` Faerie Fire R4 (recast resists) | 0 casts F4/F37/F41; `1:02` F18, `1:53` F10, `2:04.9` resist → `2:06.4` F34 | F | Hard-bind Faerie Fire (`sp=9907`) to `0:01` every boss |
| **First-15s Tempo** | RG R9 + early Swiftmend + OOC WG R3 | Max Rejuv R10 blanket (52–58% OH on 3 bosses); SM slept `0:35–0:57`; 0 boss dmg | C | Hit Swiftmend by `0:15`; weave Wrath on >50%-OH pulls |
| **Early Mana CDs** | Pot/Rune `0:35–0:45`; protect F26 CD | 0 Pot/Serenity/Leyline F4; late `1:37.2` F21 Innervate locked F26; F26 Blizzard Leyline | D+ | Skip F21 Innervate; never cast Leyline in ground AoE |
| **Post-Rez Pull** | Stabilize tank before raid buffs | F27 `0:09.3` Mark of the Wild w/ MT at 20.7% HP & SM ready `31.1s` | F | `Rejuv → Swiftmend` or RG R9 before any buff |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Consumables** | Distilled Wisdom (`sp=17627`), Cleric's (`sp=1250926`), Mageblood (`sp=1250948`), Whale (`sp=1250981`), Phalanx (`sp=1250920`), +20 Spi Food (`sp=1249926`), Lesser Mana Oil (`sp=25120`), 7 Major + 2 Sup Pots, 4 Dark Runes | Add stackable **Kreeg's Stout Beatdown** (`item=18284`, `sp=22790`, +25 Spi/-5 Int) + **Gizzard Gum** (`item=8424`, `sp=10693`, +25 Spi) = +~76 buffed / +152 w/ Insight; **`R-0054` gold tip:** Prayer of Spirit overwrites Whale's +25 Spi → buy cheapest of Whale / **Mongoose** (`sp=17538`) / Owl (`sp=1250940`) / Sages (`sp=1250941`) |
| **5 Bare Enchants** | Bare Feet (Footpads ilvl 70 BiS!), Legs (Moonwoven ilvl 65), Head (Bad Hat ilvl 56), Back (Soulwoven ilvl 61), Shoulders (Wildheart ilvl 60); Weapon Insight (`ench=8216`) | Boots **Speed +8%** (`ench=8737` — NOT nerfed +4% Minor Speed `ench=911`!), Legs & Head **Lesser Arcane Amalgamation** (`ench=1510`, `sp=15406`, +8 Spi; alt `ench=8492`/`2544`), Cloak **Greater Resistance** (`ench=1888`, +5 All Res), Shoulders **Chromatic Mantle** (`ench=2488`) / **Nature** (`ench=2486`); verify OH **Excellent Spirit** (`ench=7660`, +12 Spi) or **Wisdom** (`ench=7661`) |
| **Gear, Idol & Talents** | `11/0/40` (Moon and Stars 1/2), Serenity Field (`item=272439`) + Blue Dragon (`item=19288`), Mystic Mushroom (`item=249396`), Footpads (`item=278522`) | Keep `11/0/40` (50.0% Barrow Top-20; **Moonglow `sp=16845` gives 0% heal discount!**) moving Moon and Stars → **Nature's Reach** / **Starlight Wrath** (flex `13/0/38` for Wrath-weaving or `18/0/33` for Insect Swarm `sp=5570` on Sonya; skip `21/0/30` 0/180); keep **Mystic Mushroom** (+5% Spi = +38–80 Spi, #1 Council BiS!) until 5pc Grovekeeper + 2+ CPM SM → **Idol of Swiftness** (`item=279250`, `9s` SM) or **Synthesis** (`item=272429`); chase **4pc Feralheart** (1.0 PPM 200m ~16.7 MP5) → **5pc Grovekeeper** keeping Footpads + **Living Crown** (`item=252561`) |

## Deep-Dive Forensic Receipts

<details>
<summary>Exact Spell-ID & Rank Breakdown (Bosses vs. Trash vs. Raw Events)</summary>

Cast-time spells log both begincast and cast in raw WCL streams; completed in-combat casts (548 boss + 519 trash = 1,067) are shown alongside raw report events. Forever's `HealCoefficientShare` keeps 100% +Heal scaling only at `MaxLevel >= 48` (-5%/lvl to 10% floor at `<=28`), while Bloom (`sp=1328622`, 100% current Spirit, 150% crit) is never rank-penalized (proved on F26 `2:17.73`/`2:19.20`: Rejuv R1 popped 504/1,009 Blooms on Vro Vro/Maes, matching max-rank Blooms `2:24.64` 1,513 crit on Mega & `2:26.82` 1,009 on Eg Bert).

| Spell & Exact ID | Rank & Forever 1.60.1 Rule | Raw Evts | Boss (Eff / Share / OH%) | Trash (Eff / Share / OH%) | Ticks/Cast (Max) |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **Regrowth** (`sp=9858`) | R9 Max (525m, `27s` critting HoT; #1s = 57–68%) | 481 | 118 (342,824 · 33.5% · 33.6%) | 114 (303,268 · 39.9% · 30.9%) | 8.72 / 7.43 (9) |
| **Rejuvenation** (`sp=9841`) | R10 Max (335m, `15s`; R11 AQ20) | 461 | 240 (299,346 · 29.3% · 40.8%) | 221 (238,291 · 31.3% · 42.6%) | 4.86 / 4.45 (5) |
| **Wild Growth** (`sp=1238215`) | R3 Max (1,050m, `2.5s`, 5× OOC rolls) | 160 | 50 (185,612 · 18.1% · 43.2%) | 24 (54,854 · 7.2% · 61.6%) | — |
| **Bloom** (`sp=1328622`) | Passive expiry (100% Spirit, 150% crit) | — | Passive (75,564 · 7.4% · 67.4%) | Passive (48,631 · 6.4% · 71.6%) | 333 / 266 hits |
| **Swiftmend** (`sp=18562`) | `15s` CD instant (non-consuming, +10% Genesis) | 77 | 40 (71,209 · 7.0% · 17.3%) | 37 (71,594 · 9.4% · 5.9%) | — |
| **Regrowth** (`sp=9856`) | R7 (370m, 100% coef — **blocked by R9!**) | 103 | 23 (31,366 · 3.1% · 43.1%) | 27 (32,230 · 4.2% · 41.8%) | **5.48 (1.12 F41!) / 4.07** |
| **Healing Touch** (`sp=9889`) | R10 (755m, `3.0s`; 0% OH on F10/F26/F41) | 21 | 8 (16,119 · 1.6% · 30.5%) | 2 (6,363 · 0.8% · 11.1%) | 2,784–2,969/hit |
| **Rejuv R1** (`sp=774`) / **Tranq** (`sp=9863`) | 25m (10% coef, 100% Bloom) / R3 channel | 6 / 1 | 6 (947 · 0.1% · 0%) / 0 | 0 / 1 (5,355 · 0.7% · 26.0%) | 5.00 / 20 ticks |
| **Abolish** (`sp=2893`) / **Remove Curse** (`sp=2782`) | 39 poisons / 8/8 curses (7/7 Doom!) | 48 / 8 | 14 / 0 | 34 / 8 | F20 Doom 7/7 |
| **Read Leyline** (`sp=1259705`) / **FF R4** (`sp=9907`) | `0.5s` → `15s` Energized / -505 armor | 31 / 18 | 7 / 11 | 8 / 7 | — |
| **Innervate** (`sp=29166`) / **Serenity** (`sp=1291103`) | 6m +400% Spi (7/7 self) / +72 Spi `15s` | 7 / 7 | 7 / 6 | 0 / 1 | — |
| **Mana Pot** (`sp=17531`/`17530`) / **Rune** (`sp=27869`) / **NS** (`sp=17116`) | Major / Sup / Dark Rune / 3m NS | 7/2 / 4 / 6 | 7/0 / 4 / 3 | 0/2 / 0 / 3 | — |
| **Offense** (`sp=9876`/`9835`/`5176`) · **Rebirth/Barkskin** (`sp=20748`/`22812`) | Starfire/Moonfire/Wrath · Battle Res / -20% DR | 17/4/2 · **0/0** | **0/0/0** · **0/0** | 8/4/1 (5,948/2,304/125 + 4,755 Melee + 1,278 WF) · **0/0** | **0 Barkskin/Rebirth** |

*Downrank targets from #1 logs: Rejuv R8 (`sp=9839`, MaxLevel 51, 235m, 100% coef — Vexillum Momoh Barasi cast 133 R8s at 248.3/tick [1,230/cast] vs R10's 275.2 [1,334/cast] = 92.2% heal for -24% mana; Khalith #1 Nemnem Ceycey 46 R10 + 18 R8 at 15.26% OH); Rejuv R7 (`sp=8910`, MaxLevel 45, 195m, 85% coef — Tangleclaw #1 Hool Ovari 29 R7 vs 13 R10, 15.35% OH vs your 50.63%); Regrowth R6 (`sp=9750`, MaxLevel 47, 305m, 95% coef — 9.00/9.00 ticks on #1 Bandalar/Wild King); WG R1 (`sp=408120`, 550m, 142 max tick — 21.0% OH on Momoh & #1 Quick Life); HT R7 (`sp=8903`, 425m, 75% coef — 7× on #1 Wild King Voq Voq) / HT R8 (`sp=9758`, 520m, 100% coef); Well #1 Hoofs Withthefur 16 HTs at 19.8% OH.*

</details>

<details>
<summary>Death Forensics: F26 Chillhowl (2:37.53), F10 Khalith Collapse & F27 Tank Death</summary>

#### F26 Chillhowl Fatal Timeline (`2:05.82 → 2:37.53` · Max HP 5,683 · 9,940 Dmg Taken · 3,277 Self-Heal · 0 From Maes Final 32s)
- `2:05.82` Stalagmite Upheaval (`sp=1302989`) -1,340 → 4,343 (76.4%); unhealed `18.7s`.
- `2:22.12–2:22.60` `0.48s` Read Leyline (`sp=1259705`); Blizzard (`sp=1311628`) lands `2:22.51` → stood **`9.93s` (4 ticks)**: `2:24.52` -467 (3,909), `2:26.52` -584 (3,329), `2:28.52` -526 (2,807, self-Rejuv at `2:28.32`), `2:30.52` -526 (2,284 = 40.2%). Three avoidable ticks (1,636) = **1.78× your 921 overkill**.
- `2:31.33` Rejuv +410 (2,698) → `2:33.41` Furious Smash (`sp=1304936`) -2,679 → **23 HP (0.4%)** + `2:33.51` Snowdrift (`sp=1305338`) → `2:34.33` Rejuv +409 (432) → `2:35.18` self-Swiftmend (`sp=18562`) +2,048 (2,480, proving non-consuming!) → `2:35.51` Snowdrift -1,375 (1,108) → `2:37.33` Rejuv +410 (1,518) → `2:37.42` Stalagmite -1,206 (316) → `2:37.51` Snowdrift -316 (921 overkill) → **DEAD `2:37.53`** (`6.1s` pre-kill; Dark Rune `1:05.59` -980 HP, Serenity `1:07.08`).

#### F10 Khalith Two-Stage Collapse (`2:52.71 → 3:37.51`)
- **Stage 1 (`2:52.71–2:56.87`):** Unbroken Coiled Gallows (37.6k raid dmg) executed 4 melee (Vro Vro `2:52.71`, Mega `2:53.97`, Mass `2:56.81`, Claude `2:56.87` stripping Devo/GBoM); Rebirth sat unpressed for `25.06s`.
- **Stage 2 (`3:08.26–3:37.51`):** After `3:08.26` SM + `3:09.71` Rejuv on Eg Bert and `3:11.93` Rejuv on Dis, a `3.54s` idle gap preceded `3:15.47–3:18.47` HT on Dingyy; at `3:20.11` you Rejuv'd Syntak **`0.33s` after `3:19.78` Dreadful Pierce (2,965) dropped Eg Bert to 2,224/9,826 (22.6%)**, then started zero casts on Eg for `3.67s` (`3:20.11–3:23.78`). Eg died `3:21.93` (1,188 melee `3:21.08` + 1,145 Blight, 547 overkill); loose Arrax killed Dis (`3:25.56`, 4,874), Maes (`3:27.54`+`3:29.56`), and you (`3:33.49–3:37.51`, 2,419+2,418+2,389, 508 overkill—Barkskin saves ~1,445!).

#### F27 Trash Tank Death (`start=2,717.77s`, `28.33s` Post-Chillhowl)
After accepting Maes's Resurrection (`sp=20770`, The Quick and the Dead `sp=1262307`), Dingyy pulled F27 (`0:00.00`) and ate 10,559 physical dmg (0 heals from either healer). At `0:09.3` (Dingyy at 2,157/10,419 = 20.7%, Swiftmend off CD `31.1s`), you cast Mark of the Wild (`sp=9885`), while Maes cast 3 raid Prayers at `0:11.2`/`0:12.7`/`0:14.2` as Dingyy died at `0:12.12` (140 overkill).

</details>

<details>
<summary>Faerie Fire Armor Tax, Swiftmend Droughts, Innervate Math & Co-Healer/Speed Benchmarks</summary>

| Metric / Segment | Jet Lagg | Maes Tro (Co-Healer) | Vexillum Momoh Barasi | Forensic Gap |
| :--- | :---: | :---: | :---: | :--- |
| **Boss Eff HPS (OH %)** | **750.8** (41.4%) | 596.3 (37.3%) | 748.2 (38.1%) | Jet 548 casts (24.1 CPM) vs Momoh 686 (28.1 CPM, 99.0% active) |
| **Boss Damage (Deaths)** | 0 (2) | 12,693 (3) | **15,298 (0)** | Momoh wove 59 Wraths + 32 FFs with 0 deaths |
| **Trash Eff HPS (Active)** | **434.1** (64.3%) | 391.0 (80.1%) | **458.6** (92.0%) | Jet 0 walk-drinks & 553.3k trash OH (`23:38` OOC idle B1–B8) |
| **Trash Damage** | 14,410 (8.2 DPS) | 28,355 (16.2 DPS) | **43,951 (32.5 DPS)** | 3.1× Jet's trash dmg (#1 Progress 49:44 / #2 Vexillum 52:12 vs 1:12:13) |

- **Faerie Fire Armor Proof (Our Raid vs #1 Progress 100% FF):** Sonya (0% vs 17 casts): 10.64% vs 6.54% (-4.10%, -58.0k / -213.1 Raid DPS); Arrax (19.0%): 9.70% vs 5.41% (-4.29%); Chillhowl (48.9%): 8.50% vs 5.15% (-3.35%); Del'lynar (20.8%): 6.15% vs 3.44% (-2.71%); Well (0%): -53.6k / -420.0 Raid DPS; Torment (0%): -34.4k / -256.9 Raid DPS. Total: **~274,700 lost boss damage (~201.6 Raid DPS)** for ~28 GCDs.
- **Swiftmend Benchmark:** Torment #1 Absolute Yewnit 8/9 in 2:19 (126.6 HPS, 0.0% OH); Chillhowl Beav Dr 4/5 in 1:17 (134.3 HPS, 0.26% OH); #1 Council Lightwater Xx 12 casts (2.7 CPM, 5.4% OH, 1,323.9 HPS wearing Mystic Mushroom!). Your F41 gaps: `62.04s`, `50.39s`, `45.89s`.
- **Self-Innervate vs Maes Tro Math:** Base 504 Spi (306 Int / 272 Stam / 88 Agi / 132 Str) × 1.15 Living Spirit + raid buffs = ~768 Spi vs Maes ~550 (400 base), so self-Innervate yields +38–40% more mana—but curing 45–58% OH frees surplus mana on 2m fights (F18/F21/F37) so Maes stops wanding (162 boss shots / 1,071 raw events!) and casts PoH on F4/F10.
- **Curse & Poison Receipts:** F20 Curse of Doom (`sp=1308856`) 7/7 cleansed: Mega `0:54.56`, Dis `1:00.28`, Eg `1:15.56` & `1:39.25`, Dingyy `1:51.77`, Claude `1:59.50`, Mass `2:06.93`. Khalith Ruinous Blight strict `25.5s` cadence: `0:20.28`, `0:45.79`, `1:11.36`, `1:39.35`, `2:04.91`, `2:30.44`, `2:55.97`, `3:21.41` (pre-roll Abolish `2s` ahead at `2:54`/`3:19`).
- **Boss 9 Umbrinoth (7:31–8:01, 1T/3H/6D, 1,104.2 med / 1,265.0 #1 HPS):** Keep Serenity Field (100% Top-20) + Blue Dragon (85% Top-20; Royal Seal 0%!), instant `<2s` Remove Curse (`sp=2782`) on `~40s` Mark of Doom (`sp=1295704`), pre-roll Rejuv + WG for `31–32s` Rain of Chaos, pop Innervate #1 `<1:45` for 2 uses, cycle 3–4 Pots/Runes on `2:00` CD, and `-2:00` pre-pot GFPP.

*Wiki Refs: [Resto Druid Brain](../../wiki/classes/druid-restoration.html) · [Sim APLs](../../wiki/apls/README.html) · [Barrow Deeps Meta](../../wiki/bosses/barrow-deeps.html) · [Global Mechanics](../../wiki/mechanics/forever-global-mechanics.html) · [Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html)*

</details>
