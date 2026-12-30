# Claude Pal — Retribution Paladin Barrow Deeps Review

**Verdict:** You posted **three 95 boss parses (Tangleclaw, Del'lynar, Torment) plus a 90 on Amethrax** at ilvl 61—hitting 95s without combat potions or Firewater—while finishing **#2 overall Trash Damage (967.6k, ahead of Fury, Enh, and Rogue)** with Meta-exact 12/8/31 Unsealed Wrath and zero downranked spells. Four self-inflicted leaks held your average to 79 (603.3 Boss DPS): camping Seal of Righteousness into bugged 0%-crit JoRs, taking 81.01s of darkness breaks on Sonya, casting Devotion Aura once in 81 minutes, and missing 5/8 boss combat potions plus a 12.0s -50%-damage Chillhowl bubble.

## Priority Fixes

1. **Enforce the 3:1 Unsealed Wrath Echo-twist and dodge bugged JoR (+60–90 Boss DPS):** **Proof:** You camped Seal of Righteousness for 3.96–15.94s (42.32% of F26 Chillhowl, `0:12.93–0:23.83`, `0:38.35–0:54.29`, `1:32.31–1:47.23`; F4 Well `0:16.37–0:20.33`, `0:32.25–0:37.79`, `0:49.42–0:53.98`, `1:04.76–1:10.56`), firing 32.8% JoR (`sp=20286`, 0% crit on 4 bosses due to Patch 1.60.1's ranged-table Conviction `sp=20117` bug, `forever-bugs #643`) vs. 18.0% on seven 12/8/31 #1s, while under-twisting Sonya at 2.0 vs. 3.7 SoR CPM. **Fix:** Pool 3 Echo of Command (`sp=1311703`) stacks, obey `$judgement_outlasts_the_swap` (Judge JoC `sp=20966` first if ready before swing + 1.5s GCD), tap SoR (`sp=20293`) for strictly 1 white swing, and snap back to SoC (`sp=20920`).
2. **Reclaim 81.01s of darkness uptime on F41 Sonya (+190–220 DPS → 730+ DPS):** **Proof:** You stood idle across all three 22.0s Deepening Shadows windows (`0:41.03–1:04.90`, `1:41.43–2:10.51`, `2:45.26–3:13.32`—disengaging 4.65s early during `2:46.23` Enveloping Shadows) and waited 5.75s (`3:19.38→3:25.13`) to Judge Avatar, landing 71.33% active vs. same-pull Rogue 94.58%, Enh 88.44%, and Progress Paladin 92.91%. **Fix:** Tank Sonya 3 yd from an Effigy pillar for 1-step Mark of the Raven LoS (`2.5s` of 3.0s cast) and use Pursuit of Justice (+15%) plus a 1.5s cancel-bubble to stay swinging in darkness.
3. **Lock Retribution Aura on yourself after every pull and death (+25+ DPS & raid mitigation):** **Proof:** You cast Devotion Aura (`sp=10293`) once all raid (0 Retribution/Frost/Shadow Res), so after your `2:56.87` F10 death you played F18–F41 aura-less, logging 85 Ret Aura reflect dmg on F21 Tangleclaw vs. #1 Aa Oo's 3,080 (25.5 DPS) while Chillhowl/Torment/Sonya missed raid-wide Resistance Auras. **Fix:** Keep party-only Retribution Aura (`sp=10301`) permanently active in the tank/melee group (re-toggle post-death) while Eg Bert flexes Devotion or raid-wide Frost (`sp=19898`), Shadow (`sp=19896`), and Fire (`sp=19900`) Res Auras.
4. **Stay behind stationary bosses to erase front-arc parries (+75 DPS on Well → 92+ parse):** **Proof:** On F4 Well of Sorrow you ate 10 Parries (7 Melee, 2 WF, 1 HS) and 5 Blocks (9/46 = 19.57% melee avoidance) vs. #1 Geléhallon Qt's 0/0/0 rear arc—costing ~9,500 dmg under Forever's 14.0% Parry cap (-13.1% simmed Ret DPS)—plus parries on Amethrax (1) and Sonya (2 HS). **Fix:** Enter behind Well, Amethrax, and Sonya before Swing #1 lands so zero white swings, Seal procs, or Echo stacks get parried.
5. **Cancel Divine Shield in 1.5s on Chillhowl and actually press it on Khalith (saves F10 death & +40+ DPS):** **Proof:** You rode out all 12.0s of Divine Shield (`sp=1020`, `0:47.16–0:59.16`) on F26 at -50% all damage (crashing Crusader uptime to 18.35% with a 4.37s cast gap), yet kept Divine Shield, BoP, Freedom, and Lay on Hands (`sp=10310`, 20m CD) unused while dying at `2:56.87` on F10 after a 0.21s Fixate (`sp=1308207`, `2:32.65→2:32.86`) cocoon (`sp=1308194`) cost 49.1s (+~34.7k dmg). **Fix:** Bind `/cancelaura Divine Shield` + `/cast Divine Shield` for 1.0–1.5s immunes, pre-step on Khalith's 1.0s Fixate cast bar (bubbling immediately if targeted), keep Cleansing past Wave 1 (`0:23.53–0:27.87`), and put BoP/Freedom/LoH on live raid binds.
6. **Re-apply JotC on GCD #1 of boss swaps and kill Deepscar Seer pre-pull (+80–120 DPS on F26/F10):** **Proof:** Pulling Chillhowl 2.6s after Deepscar Seer (149.3k HP) voided 40.3s of opener casts (`0:05.74–0:39.82`, 0 WCL credit; 635.0 on-boss DPS after `0:42.05`) and left Chillhowl without JotC (`sp=20303`, +161/+194 Holy SP w/ Libram of Fervor `item=23203`) for 83.8s until `1:19.63→1:23.78`, mirroring your 64.8s missing JotC on F10 Khalith (`1:09.15→2:13.94`). **Fix:** Kill Seer before engaging Chillhowl and make `SotC → Judgement` your literal first GCD on every primary boss or Avatar swap.
7. **Shave 26.35s of non-immunity dead air on F34 Del'lynar (95 → 99 parse):** **Proof:** Outside 30.0s of forced walls (`0:47.64–0:57.85`, `1:49.69–1:59.95`) and Time Stop (`2:29.83–2:39.43`), you re-engaged 4.55s/4.59s late after walls (`1:02.94`, `2:04.54`), left 17.21s in mid-phase gaps (`0:30.50→0:36.54`, `1:06.72→1:12.95`, `1:17.73→1:22.67`), cast `0:48.19` Consecration into immunity (12 Immune ticks), and burned Damage Sigmoid at `0:41.70` (5.94s pre-wall). **Fix:** Pre-position behind Del'lynar during the final wave for `0:58.0`/`2:00.1` contact, hold Consecration past `0:44`/`1:46`, and pop ACA before `0:26.98` Runic Tempest.
8. **Open with Exorcism on Demons, stop hitting MC'd allies, and cast Holy Wrath on 4+ trash (+50–65k trash & +40 DPS Torment):** **Proof:** On double-Demon F37 Torment you delayed Exorcism (`sp=10314`, 1,217.0 avg vs. HS 626.5) until `0:53.09` (4/9 casts), dumped 4 Judges + 2 HS (`0:34.66–1:47.83`) into charmed teammates for 7,428 friendly fire, and cast Holy Wrath (`sp=10318`, 4,165.0 avg/cast) only twice across 34 Undead/Demon trash pulls. **Fix:** Cast Exorcism at `0:04` and on 15s CD vs. Demons/Undead (hard-casting 2.0s Holy Wrath only out of melee on 2-boss Torment, or post-swing on 4+ Undead/Demon trash), and restrict MC interactions to mouseover HoJ/Repentance/Cleanse.
9. **Press Adaptive Combat Assistant on every boss and build Barrow swap trinkets (+20–35 Boss DPS):** **Proof:** ACA (`item=272437`, +11 Expertise = 5.34 EP/rating; Damage Sigmoid `sp=1291097` 5m CD 450 absorb + 100 Nature AoE `sp=1291099`) went completely unpressed on F18, F21, and F26 (and misfired into immunity on F34). **Fix:** Pop ACA once per boss into real AoE/melee splash, and farm Chained Essence (`item=10455`, Tangleclaw/Umbrinoth), Wild God's Blessing/Favor (`item=291869`/`item=278487`, Khalith/Chillhowl), DMC: Maelstrom (`item=19289`), or Blackhand's Breadth (`item=13965`, staggered 20.0s on shared debuff `sp=1318944` with Vro Vro/Syntak/Mass).
10. **Pop combat + 5m pre-pull potions, boss-safe explosives, and finish Patch 1.60.1 prep (+80–120 Boss DPS):** **Proof:** You skipped Major Spellblasting Potion (`sp=1251932`) on 5/8 bosses (delayed to `2:20.54` on Sonya), let Winterfall Firewater (`sp=17038`) stay at 0% across F34/F37/F41, threw 0 explosives, skipped stackable Dragonbreath Chili (`sp=15852`) and R.O.I.D.S. (`sp=10667`), and wore bare shoulders. **Fix:** Pre-pot `-1:45` 5m Slaying/Purging potions (`sp=1252558`/`sp=1252559`/`sp=11406`), drink Spellblasting at `0:02–0:05` (+ `2:05`), swap Wizard Oil (`item=20750`) on Tangleclaw/trash (never post-nerf Shadow Oil `sp=350026`), throw SAF-T Clever Dynamite (`sp=1269282`) / Holy Hand Grenade (`sp=1317268`), and enchant shoulders +5 Res (`ench=2486`/`ench=2483`/`ench=2488`).

## What You Nailed

- **Three 95 Parses + 90 on Amethrax at ilvl 61:** Hit 95 on Tangleclaw (826.9 DPS, 87.40% Consecration buff / 95.14% debuff = 26,506 dmg, `1:36.46` Demonic Rune `sp=16666`, clean 52.2%/47.8% totem SoC splits), Del'lynar (543.3), and Torment (689.6) with 7.2–7.8 Judge / 5.6–5.9 HS CPM matching `wowsims/forever`.
- **#2 Overall Raid Trash Damage (967,599 / 552.3 DPS):** Out-damaged Fury (967.1k), Enh (954.5k), and Rogue (929.3k) across 34 pulls, taking #1 overall on F1 Fungal Abomination (773.2), F16 Frost Elemental (676.0), and F36 Vor'danaar Jailer (695.4).
- **Clutch Utility & Zero Downranks:** Delivered 52 Cleanse (`sp=4987`) casts (stripping Poisoned Knife on F28/F32/F35/F38/F39/F40 and Poison Charge on F8/F12/F14), 7 HoJ (`sp=10308`) stuns (F26 `0:14.68` Seer, F37 `0:29.13` Jet Lagg + `0:38.72` Serpent Sting cleanse), 100% Greater BoM/BoW, and 0 downranks across 1,491 casts.
- **Meta-Exact Core Prep:** Ran the 91.1% Barrow Top-20 12/8/31 Unsealed Wrath tree, dodged the post-nerf Shadow Oil trap with Elemental Sharpening Stone (`item=18262`), and held 100% Flask of Supreme Power (`sp=17628`), Greater Arcane (`sp=17539`), Grizzly + Greater Agi, Wyrmthalak (`item=22321`), and ACA (`item=272437`).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | Well of Sorrow | 2:07.7 | **786.8** | 79 | 1,330.8 | ~95% | 10 frontal Parries (-75 DPS); 9:6 JoC:JoR; `0:16.37` early SoR |
| **F10** | Khalith | 3:46.0 | **469.5** | 51 | 1,116.5 | 67.2% | Pumping 707.2 pre-`2:56.87` death; unused bubble; 64.8s no JotC |
| **F18** | Amethrax | 2:11.4 | **701.6** | 90 | 1,015.4 | ~95% | Crisp 7.8 J / 5.9 HS CPM; 0 ACA; no Aura; 0% JoR crit |
| **F21** | Elder Tangleclaw | 2:28.2 | **826.9** | 95 | 1,428.1* | ~97% | 87.4% Consecrate, #3 raid; 0 ACA; 0 Pot; 85 Ret Aura dmg |
| **F26** | Chillhowl | 2:43.6 | **471.6** | 45 | 1,077.3 | 90.4% | 40.3s Seer stripped (635 on-boss); 83.8s no JotC; 12s bubble |
| **F34** | Del'lynar Songwood | 2:39.5 | **543.3** | 95 | 864.2 | 74.3% | 26.35s fixable gaps; `0:48.19` immune Cons; 0 Pot/Firewater |
| **F37** | Torment of Sayaad | 2:13.9 | **689.6** | 95 | 1,067.1 | ~93% | Exorcism held `53.09s` (4/9); 7.4k MC friendly fire; 0 Pot |
| **F41** | Sonya Darkhallow | 4:32.2 | **530.9** | 82 | 772.5 | 71.3% | 81.01s darkness idle; 2.0 SoR CPM; Pot late `2:20.54`; 0 Firewater |
| **BOSS** | **All 8 Bosses** | **22:42** | **603.3** | **79** | — | **83.5%** | **821.9k (13.6%), #5 DPS; 1 Aura cast; 3/8 Pots; 82:40 JoC:JoR** |
| **TRASH** | **All 34 Pulls** | **29:13** | **552.3** | — | — | **78.2%** | **#2 Trash (967.6k); 52 Cleanse, 7 HoJ; only 2 Holy Wraths** |

*\*Rank #1 Aa Oo ran niche 23/0/28 Shockadin (656.2 Consecration DPS; 6/180 = 3.3% Barrow Top-20); #2 Retired Hero (1,275.3 DPS) through #5 all ran Claude's 12/8/31 Unsealed Wrath.*

## Opener & Prep Checklist

**Sim APL Opener (`default.apl.siml`):** `-1:45` 5m Slaying/Purging pre-pot → `-20s` verify Retribution Aura (`sp=10301`), Firewater/Juju, Well Fed (`sp=1249520`), Chili (`sp=15852`), ST Stone / AoE Wizard Oil → `-1.5s` Seal of the Crusader (`sp=20308`) → `0:00` rear-arc entry + off-GCD Judgement (`sp=20271`, JotC by `0:01`) → overwrite Seal of Command (`sp=20920`) pre-Swing #1 → `0:02–0:05` Major Spellblasting (`sp=1251932`) + Explosive → Holy Strike (`sp=10333`) → Consecration (`sp=20924`) → Exorcism (`sp=10314`, Demons/Undead) → Judge JoC at `0:09` → 3:1 Echo-twist strictly when `$judgement_outlasts_the_swap` holds. **Opener Grade: C+ (72/100).**

| Opener Check | Wowsims APL Target | Claude Pal Log Receipts (`GDajkbXBRAv4wfgd`) | Grade |
| :--- | :--- | :--- | :---: |
| **Pre-Pull Aura (`-20s`)** | Retribution Aura (`sp=10301`) 100%, re-toggle post-death | Devotion Aura cast 1× all raid; OFF F18–F41 after `2:56.87` F10 death | F |
| **Pre-Pull Consumables** | Flask + Elixirs + Firewater/Juju + Well Fed + Chili | Flask/Arcane/Stone 100%; 0% Firewater F34/F37/F41; 0 Chili; 0 Bombs | C+ |
| **`0:00–0:02` JotC & Swaps** | JotC (`sp=20303`) by `0:01` on pull & every boss swap | Crisp `0:01.06` Arrax; missing 64.8s Khalith, 83.8s Chillhowl, 5.75s Avatar | C |
| **`0:02–0:05` Pot & Trinket** | Spellblasting at `0:02–0:05` (`8/8` + `2:05`); timed ACA | Skipped Pot 5/8 bosses (`2:20.54` Sonya); ACA 0× F18/F21/F26, `0:41.70` F34 | D+ |
| **Arc, Twist & Demons** | Rear arc, `$judgement_outlasts_the_swap`, `0:04` Exorcism | 10 Parries F4; early SoR (`0:16.37` F4, `0:12.93` F26); `53.09s` Exorcism delay | C- |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Weapon Imbue** | Elemental Sharpening Stone (`item=18262`) | Keep ST (+2% Crit, stacks w/ WF); swap **Wizard Oil** (`item=20750`, +24 SP) on Tangleclaw/trash. Skip post-nerf Shadow Oil (`item=3824`/`sp=350026`, 10s ICD, 0% SP) & P2 ZG Brilliant (`item=20749`) |
| **Potions & Explosives** | Spellblasting 3/8 (F4/F18/F41), 0 bombs | **Major Spellblasting** (`sp=1251932`, +47 SP) at `0:02–0:05` & `2:05` + `-1:45` 5m **Elemental Purging** (`sp=1252558`, +105 SP), **Beast** (`sp=1252559`), **Demon Slaying** (`sp=11406`, +180 AP) + **SAF-T Clever Dynamite** (`sp=1269282`) / **Holy Hand Grenade** (`sp=1317268`, 0 Eng) / **Sapper** (`sp=13241`); skip boss stun grenades |
| **Elixirs & Food** | Supreme Power (`sp=17628`), Greater Arcane (`sp=17539`), Grizzly+Greater Agi, Firewater (0% F34–F41), Well Fed | Keep Firewater (`sp=17038`, +35 AP) or **Juju Might** (`sp=16329`, +40 AP) 100%; swap **Mongoose** (`sp=17538`) + **Juju Power** (`sp=16323`, +30 Str, overwrites Grizzly) + **R.O.I.D.S.** (`sp=10667`, +25 Str) + **Minor Force** (`sp=1245249`) + **Greater Mageblood** (`sp=1250948`) + **Phalanx** (`sp=1250920`) + **Holy Power** (`item=21546`/`sp=1310077`, if P1 AH; skip Fire/Shadow Power) + **Well Fed** (`sp=1249520`, not XP `sp=1243969`) + **Chili** (`sp=15852`/`sp=15851`) |
| **Trinket Swaps** | Wyrmthalak (`item=22321`, 77.2%) + ACA (`item=272437`, 33.3%) | Press ACA every boss; add **Chained Essence** (`item=10455`), **Wild God's Blessing/Favor** (`item=291869`/`item=278487`), **DMC: Maelstrom** (`item=19289`, 10.6%), or **Blackhand's Breadth** (`item=13965`, 42.8%, stagger 20s `sp=1318944`). Skip nerfed HoJ (`item=11815`) |
| **Enchants & Gear** | Destiny (33–48% +200 Str), Soulforge 5pc, bare Shoulders, Gloves +1% Haste (`ench=931`) | Shoulders **+5 Res** (`ench=2486`/`ench=2483`/`ench=2488`); verify Neck +6 SP (`ench=8218`), Cloak +5 Agi (`ench=7667`), Boots +7 Agi (`ench=1887`)/Mystic (`ench=8492`, never Minor Speed), Gloves keep `ench=931` or test +20 Holy (`ench=7646`)/+15 Str (`ench=2563`). Targets: Drazhuul (`item=278678`), Wyr'raendor (`item=278217`), Hexcalibur (`item=278661`), Abysswalker (`item=280206`), Libram of Fervor (`item=23203`)/Law (`item=272435`), Undertow (`item=278932`), Locket (`item=279498`), Talons (`item=279503`), Justice 2pc (`sp=1300951`)/5pc (`sp=1301702`) |
| **Talents & Macro** | 12/8/31 (`050050002-503-05233011201301351`) | Locked BiS (164/180 = 91.1% Top-20; 174/180 = 96.7% w/ variants; 100% Amethrax/Chillhowl/Del'lynar). On 7:50 Umbrinoth (Ret #3 overall at 1,128.0 med), consider **14/6/31** (2/2 Reverence) at ≥7% Hit. Bind `/cancelaura Divine Shield` + `/cast Divine Shield` |

## Deep-Dive Forensic Receipts

<details>
<summary>Boss Tempo & Cast Comparison vs. Zone 3003 #1 Retribution Paladins</summary>

True Cast CPM strips passive Seal of Command (`sp=20424`), Shahram, and Chained Essence proc rows for apples-to-apples player cadence.

| Fight & Boss | Kill (vs #1) | #1 Ret Player | True CPM | Judge CPM | HS CPM | Consecrate % | JoC : JoR (You vs #1) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **F4** Well of Sorrow | `2:07.7` (`1:38.3`) | Geléhallon Qt | 30.5 vs 34.2 | 7.5 vs 7.9 | 5.6 vs 6.1 | 85.9% vs 73.3% | 9:6 vs **10:2** |
| **F10** Khalith | `3:46.0` (`1:59.4`) | Jimos Ret | 18.3 vs 35.2 | 5.0 vs 7.0 | 3.7 vs 5.5 | 46.1% vs 85.8% | 14:3 vs **10:3** |
| **F18** Amethrax | `2:11.4` (`1:40.9`) | Jk Lee | 29.2 vs 32.1 | 7.8 vs 7.7 | 5.9 vs 5.9 | 79.1% vs 71.4% | 10:6 vs **9:3** |
| **F21** Elder Tangleclaw | `2:28.2` (`2:00.7`) | Aa Oo (23/0/28) | 28.3 vs 32.3 | 7.3 vs 7.5 | 5.7 vs 6.0 | 87.4% vs 89.6% | 14:3 vs 0:14 |
| **F26** Chillhowl | `2:43.6` (`1:06.9`) | Verdictz Suzuki | 25.3 vs 32.3 | 6.6 vs 8.1 | 5.1 vs 6.3 | 77.1% vs 83.7% | **6:6** vs **7:1** |
| **F34** Del'lynar | `2:39.5` (`1:49.7`) | Heam Xz | 21.1 vs 23.5 | 6.0 vs 6.0 | 4.9 vs 4.4 | 55.2% vs 43.8% | 10:5 vs **9:1** |
| **F37** Torment | `2:13.9` (`1:15.9`) | Slight Bb | 28.7 vs 37.1 | 7.2 vs 7.1 | 5.8 vs 6.3 | 68.1% vs 73.8% | 8:4 vs **5:2** |
| **F41** Sonya | `4:32.2` (`4:18.0`) | Varna Vyn | 20.5 vs 26.3 | 5.3 vs 6.7 | 4.2 vs 5.3 | 53.0% vs 46.6% | 15:7 vs **23:4** |

</details>

<details>
<summary>Ability Damage Breakdown (Bosses vs. Trash — 1,789,534 Total Damage)</summary>

Full raid total: 1,789,534 dmg (13.70% raid share, 574.5 DPS, 80.53% active, 1,491 raw casts / 28.7 CPM, #4 overall raid damage).

| Ability (Spell ID) | Boss Dmg | Boss % | Trash Dmg | Trash % | Combined |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Melee (White Swings)** | 179,631 | 21.85% | 210,154 | 21.72% | 389,785 |
| **Seal of Command** (`sp=20424`) | 173,126 | 21.06% | 147,759 | 15.27% | 320,885 |
| **Consecration** (`sp=1280349`) | 93,264 | 11.35% | 185,598 | 19.18% | 278,862 |
| **Holy Strike** (`sp=10333`) | 90,221 | 10.98% | 107,469 | 11.11% | 197,690 |
| **Judgement of Command** (`sp=20966`) | 67,855 | 8.26% | 101,088 | 10.45% | 168,943 |
| **Windfury Totem** (`sp=10610`) | 82,264 | 10.01% | 64,933 | 6.71% | 147,197 |
| **Seal of Righteousness** (`sp=25713`) | 54,966 | 6.69% | 39,849 | 4.12% | 94,815 |
| **Hammer of Wrath** (`sp=24239`) | 28,489 | 3.47% | 53,740 | 5.55% | 82,229 |
| **Judgement of Righteousness** (`sp=20286`) | 32,385 | 3.94% | 20,354 | 2.10% | 52,739 |
| **Flame Lash** (`sp=27655`, Wyrmthalak) | 14,669 | 1.78% | 21,260 | 2.20% | 35,929 |
| **Exorcism** (`sp=10314`) | 4,868 | 0.59% | 5,685 (7c) | 0.59% | 10,553 |
| **Holy Wrath** (`sp=10318`) | 0 | 0.00% | 8,330 (2c) | 0.86% | 8,330 |

</details>

<details>
<summary>Unsealed Wrath Engine Math, F4 Front-Arc Cost, & F10 Death Forensics</summary>

**Unsealed Wrath (`sp=1310735`) & Patch 1.60.1 Conviction Bug:** Judgement (`sp=20271`, 8.0s CD) never consumes your active Seal. Each landed white MH swing stores 1 Echo stack (15s, max 3, 100ms ICD); swinging under a different Seal consumes all stored stacks (3 Echo of Command `sp=1311703` = 3 independent 7 PPM SoC rolls ignoring 1.0s ICD; stores Echo of Righteousness `sp=1311704`). Windfury Totem extra strikes never store or consume Echo stacks (they do proc active Seals and refresh Judgements). Because Conviction (`sp=20117`) grants +6% melee crit to JoC (`sp=20966`, 200% crit) but +0% to ranged-table JoR (`sp=20286`), #1 Sonya Varna Vyn crit 47.8% of 23 JoCs (1,014.5 avg) vs. 0% on JoR (682.0 avg), while twisting SoR 16× (3.7 CPM, 45 SoC = 49.0k, 23 JoC = 23.3k) vs. your 9× (2.0 CPM, 28 SoC = 31.7k, 15 JoC = 12.9k). On F4 Well, #1 Geléhallon Qt held SoR just 2.29s avg across 9 casts (20.6s total) for 10 JoC : 2 JoR.

**F4 Well Front-Arc Avoidance Cost:** 7 Melee Parries + 2 Melee Dodges (9/46 = 19.57%) + 2 Melee Blocks, 2 WF Parries (12.50%) + 1 WF Block, 1 HS Parry (8.33%) + 1 HS Block, 3 SoC Dodges + 1 Block = 10 Parries & 5 Blocks vs. #1's 39/39 Melee, 10/10 HS, 17/17 WF, 29/29 SoC. Lost 7×602.6 + 2×730.5 + 1×847.5 + ~3,000 procs = ~9,500 dmg (~75 DPS → ~862 DPS / ~92+ parse).

**F10 Khalith Death (`2:56.87`) & Utility Receipts:** Cleaving Vro Vro's cocoon (`2:28.20` HS, `2:29.93` Judge), you stayed stacked when Khalith cast 1.00s Fixate (`sp=1308207`) at `2:31.65`, locking at `2:32.65`, tagging at `2:32.86` (0.21s), and wrapping you in Coiled Gallows (`sp=1308194`) at `2:36.85` (4 melee cocooned in 18s: Vro `2:24.69`, Mass `2:30.78`, Claude `2:36.85`, Mega `2:42.94`; ~11.6k HP each). Gallows (`sp=1292098`) drained 471 HP/s for 20s; Arrax Ruinous Blight hit 1,730 at `2:56.43` (4/6,226 HP), 2 HoTs lifted you to 351 HP at `2:56.77`, and the `2:56.87` 471 tick killed you with Divine Shield (`sp=1020`) off CD (breaks Fixate, immunes 12.7k Blight, saves 49.1s / +~34.7k dmg). After 4 Wave-1 Cleanses (`0:23.53–0:27.87`), 0 Cleanses over 2:09 forced Eg Bert into 18 Cleanse GCDs across 143.2k Blight dmg (54.5% of raid dmg; #1 Jimos Ret cast 4 Cleanses in 1:59). Post-Eg Bert death (`3:21.93`), Arrax melee-killed Dis Enchanting (`3:25.56`, 4,874), Maes Tro (`3:29.56`, 3,384+77), and Jet Lagg (`3:37.51`, 3× 2,419)—all savable via BoP or Lay on Hands (`sp=10310`), just like Dingyy's 12.12s F27 bleed-out.

</details>

<details>
<summary>F26 Chillhowl, F34 Del'lynar, F37 Torment, F41 Sonya & Trash Receipts</summary>

- **F26 Chillhowl:** First 40.3s (`0:05.74–0:39.82`: 5 Judges, 3 HS, 2 HoW, 1 HoJ `@0:14.68`, ~36s Melee/WF/Seals) went into Deepscar Seer (0 WCL credit); on-boss `0:42.05–2:43.6` averaged 635.0 DPS despite 83.8s missing JotC (`1:19.63→1:23.78`, 48.78% uptime), 69.2s (42.32%) SoR camp (54.87% SoC vs. 68–81% target), 12.0s -50% bubble (`0:47.16–0:59.16`, 3 Blizzard/Upheaval immunes, 4.37s gap to `0:51.53`, 18.35% Crusader uptime), and an 11.63s mid-fight gap (`1:32.31→1:43.94`, missing `1:39.78` Judge). Raid Frost Res Aura (`sp=19898`) lifts Blizzard mitigation 8.1%→22.0%.
- **F34 Del'lynar:** #1 Heam Xz (`1:49.7`) beat the `1:43` 1-cycle cutoff to delete Wall #2. Your 26.35s fixable gaps: post-wall delays `0:48.19→1:02.94` (14.75s, 4.55s late) & `1:49.78→2:04.54` (14.76s, 4.59s late) = 9.14s; mid-phase gaps `0:30.50→0:36.54` (6.04s post-`0:26.98` Runic Tempest), `1:06.72→1:12.95` (6.23s; Judge idle 3.73s from `1:10.94` to `1:14.67`), and `1:17.73→1:22.67` (4.94s pre-`1:25.19` Orb #3) = 17.21s. `0:48.19` Consecration logged 12 Immune ticks (25.64% miss/immune); `0:41.70` Damage Sigmoid wasted 9.7s into `0:47.64` immunity (3.29% uptime).
- **F37 Torment & Undead/Demon Trash:** Only 4 Exorcisms (`0:53.09`, `1:21.37`, `1:36.38`, `2:04.80`; 1,091 hit / 1,595 crit, 1,217.0 avg vs. HS 626.5, Cons 592.7) vs. #1 Slight Bb's 4 in `1:15.9` (3.2 CPM) + 1 Holy Wrath (1,755) + 44.7% Shadow Res Aura. Friendly fire on MC'd teammates: `0:34.66` J → Mass Totems, `1:06.77` J + `1:07.69` HS → Mega Pìnt, `1:14.77` J → Dis Enchanting, `1:47.27` J + `1:47.83` HS → Mass Totems = 7,428 dmg (4,602 Dis, 1,797 Jet Lagg, plus Mega/Mass). On 4+ Undead/Demon trash (Hungering Felhound, Fel Pollutant, Forlorn Sentinel, Spectral Wildkin, Doomed Naturalist, Phantom Druid), bumping Holy Wrath from 2→8–10 casts (4,165.0 avg / 10 hits + 2s stun) and Exorcism 7→35+ adds +50–65k trash dmg.
- **F41 Sonya:** Darkness idle windows: P1 `0:41.03→1:04.90` (23.87s; Deepening `0:42.32–1:04.32`, Barrage #3 `1:01.07`), P2 `1:41.43→2:10.51` (29.08s; Mark `1:42.73`, Deepening `1:45.50–2:07.50`, Barrage #3 `2:04.28`), P3 `2:45.26→3:13.32` (28.06s; disengaged 4.65s pre-`2:46.23` cast) = 81.01s; Avatar (`3:16.59` spawn, Sonya ~99% DR) SotC `3:19.38` → Judge `3:25.13` (5.75s). #1 Varna Vyn landed 63 2H swings (vs. your 53 in 14s more time); Progress Fury Shindig Ww hit 99.16% active. Raid took 232k+ Shadow dmg with 0% Shadow Res Aura (stacks w/ Shadow Protection `sp=10958` & MotW `sp=9885`).

</details>
