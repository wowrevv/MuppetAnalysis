# Maes Tro — Holy Priest Barrow Deeps Review

**Verdict:** You posted a **clutch 87 parse on Chillhowl (695.8 HPS, 7.55% PoM overheal)** solo-anchoring the finish after Jet Lagg froze, maintained 100% pre-pull raid Prayers across all 8 bosses, and already run Phase-1 BiS Lesser Mana Oil + Serenity Field + Cavernous Royal Seal. Four clean mechanical leaks created the -154.5 HPS gap behind Jet Lagg: fighting Druid HoTs with 271 max-rank Renews (45.6% OH) instead of `20/31/0` Soul Warding shields (8 casts all night), going 0/153 on raid dispels, playing 4 straight bosses (45+ mins) without Inner Fire and 6/8 without elixirs, and dying on Del'lynar by 29 HP while casting 3 raid Prayers mid-pull on F27 as the MT died.

## Priority Fixes

1. **Respec `17/34/0` → `20/31/0` (Soul Warding + Imp PW:S 3/3) and replace 35% of Renews with 150-mana shields (+120–180 Boss HPS):** **Proof:** You cast PW:Shield (`sp=10901`) only 8 times across all 8 bosses (1.89% share) while 271 max-rank Renews (`sp=10929`) bled 45.55% overheal (280,420 wasted; 59.8% F18, 55.0% F21) behind Druid HoTs, whereas `20/31/0` wins 18/22 Phase-1 #1s (7/9 Barrow) and let Progress's Feyo One cast 327 150-mana shields (390,053 = 37.7% at 3.97% OH). **Fix:** Drop Inner Focus (`sp=14751`) for Imp PW:S 3/3 (`sp=14748`) + Soul Warding (`sp=402000`, keeping Mental Agility 3/3), trim Litany (`sp=1317006`, 5%/10%) to 1/2, and pre-shield bursts before Druid HoTs tick.
2. **Pre-cast Prayer of Mending at `-3s` and close `18–38.5s` cooldown gaps (+40–70 Boss HPS):** **Proof:** PoM (`sp=1240827`, `10s` CD / 292 net mana) averaged 3,086 eff healing/cast (23.7% OH, 2.5× Renew), yet you hit only 82/~134 boss CDs (61%), starting late at `0:26.98` (F4), `0:38.54` (F10, ~13 missed = ~36k heal), and `0:23.96` (F26) while wanding 162 boss globals (23.8% of actions). **Fix:** Pre-cast PoM R3 on the MT at `-3s` every pull, fire it on CD (5.0–5.8 CPM), and bounce stranded charges with 26-mana Lesser Heal R1 (`sp=2050`).
3. **Never chain-cast 3 raid Prayers mid-pull while the tank is bleeding out (saves F27 MT death):** **Proof:** On F27 (`start=2,717.77s`), after finishing your mid-pull Res (`sp=20770`) at `0:04.22`, you cast 0 heals for `7.00s` and then fired Prayer of Fortitude (`0:11.22`, Dingyy at 360 HP = 3.5%), Spirit (`0:12.72`), and Shadow Prot (`0:14.22`) as Dingyy died at `0:12.12` (10,559 dmg, 140 overkill, 0 heals). **Fix:** Stabilize tanks first (`PW:S → PoM → FH` or 0-mana Divine Grace) and save ~8,000-mana raid Prayers for out-of-combat.
4. **On F34 Del'lynar, self-shield or self-Divine Grace below 40% HP and heal strictly via raid frames (beats 29-HP lethal overkill):** **Proof:** At `1:50.22` (1,589 HP = 27.2%, after `1:48.42` Orb + `1:49.52` detonation + avoidable `1:49.94` Inexorable Advance 3,349), you refreshed Jet's active Renew and stood `1.51s` in Overflowing Mana (`sp=1297905`) to die at `1:51.90` by 29 overkill while PW:S (0 casts) and Divine Grace (0 casts) sat unused—then healed Windfury Totem III (amt=0) at `2:05.38` in angel form. **Fix:** Press self-PW:S or 0-mana Divine Grace (`sp=1277378`) the instant you dip <40%, step out of puddles, keep Phalanx/Rumsey active (+15 HP/Stam!), and heal strictly through raid frames.
5. **On F10 Khalith, press Fade when a tank dies, stop wasting Inner Focus on PW:S, and triage healers in Angel Form (prevents 3 deaths):** **Proof:** You gave Eg Bert 0 direct heals/re-shields for `7.89s` (`3:14.04→3:21.93`, 547 overkill) after Divine Grace cleared Weakened Soul, burned Inner Focus (`3:25.84`) on non-critting PW:S onto Dingyy with 0 Fades all fight before Arrax crushed you twice (`3:27.54`/`3:29.55`), and landed an angel Flash Heal on 100%-HP Syntak Arrow (`3:36.44`, amt=0) `1.07s` before Jet died by 508 HP. **Fix:** Tank dies → instant `Fade` (`sp=10942`) + `self-PW:S`, pair any Inner Focus strictly with PoH R4, and triage healers/tanks first in Spirit of Redemption.
6. **Use 40-yard Prayer of Healing R4 on AoE bosses and direct heals to lift Tank Inspiration from 9–29% to 60%+ (+200+ HPS on F4 & +25% tank armor):** **Proof:** On F4 Well, 59× Flash Heal dumped 31,207 Holy Binding self-OH (71.3%) vs #1 Efeles Lightborn's 54× PoH R4 (1,192 HPS from PoH alone!), and because Renew crits never proc Inspiration (`sp=14893`), casting 0 Greater Heals on 5/8 bosses (16/52 GHs aborted = 30.8%!) left tank Inspiration at ~9–17% on F10 (0% on Eg's `42.8s` death window) and ~22–29% on F18/F21/F34/F41. **Fix:** Alternate 40-yard PoH R4 (`sp=10961`, hits any party + pets!) Group 1 ↔ Group 2 on F4/F26/Umbrinoth, and weave 100%-coef Greater Heal R2 (`sp=10963`, 387m—NEVER Heal R4 `sp=6064`'s 55% trap!) / GH R4 / FH R7 on tanks.
7. **Reclaim Dispel Magic (0/153 raid dispels!) for Torment stuns, enemy purges, and Umbrinoth (+75 freed DPS/tank GCDs):** **Proof:** Going 0/153 left Jet in a full `6.00s` HoJ (`sp=10308`) on F37 and `12.0s` Lunar Cascade (`sp=1283850`) on F1, forced Warlock pet Zhaadrom to dispel *you* on F1 (`0:56.84`) + carry 26 purges, and left 21 Vor'danaar Renews (`sp=1300352`) and 13 Blackmaw Bloodlusts (`sp=1299956`) to DPS/tanks. **Fix:** Bind Dispel Magic (`sp=988`, 0s CD, strips 2 buffs/debuffs) for F37 HoJ/Stormstrike, F1 Lunar Cascade, F24 Frost Nova, trash Renew/Bloodlust, F26 Seer Regrowth, and Umbrinoth's `40s` Mark of Chaos (`sp=1295767`).
8. **Weaponize Human racial Divine Grace for double-shield rescues (2 → 5–7 clutch casts/raid):** **Proof:** Leaving 0-mana 10m-CD Divine Grace (`sp=1277378`, <50% HP, strips Weakened Soul `sp=6788`) idle for 45+ minutes missed both F27 (Dingyy at 3.5%) and F34 (you at 27.2%). **Fix:** Chain `PW:S → Divine Grace → immediate 2nd PW:S` for ~4,400–5,500 instant EHP+absorb on tank busters and self-saves.
9. **Swap wand pebbles for `Holy Fire → SW:Pain → Smite` on low-damage bosses like F18 Amethrax (+200+ DPS):** **Proof:** On F18 (9 parse, 49.8% OH), 31 wand shots (13.3% miss) dealt 18.4 DPS while zero-Shadow Holy Priests (Spiritual Guidance `sp=14901` + ~108+ SP + Divine Fury) pull 241.2 DPS on Amethrax (Catgirl Nya) and 270.8–598.5 DPS across Barrow. **Fix:** On >50%-OH openers, keep PoM + pre-shields rolling, drop SW:Pain (`sp=10894`), and cast `Holy Fire` (`sp=15261`) → `Smite` (`sp=10934`).
10. **Fix the 4-boss Inner Fire & 6/8 zero-elixir blackout, upgrade to 1H+OH w/ Insight, and add Renew R7 + Dark Runes:** **Proof:** After dying on F10, you played F18–F34 (45+ mins) at 0% Inner Fire (-1,395 Armor), ran 0 Elixirs on 6/8 bosses, wore an ilvl 54 2H staff with unenchanted Shoulders, used 0 Dark Runes (`sp=27869`) / 0 Renew R7 (`sp=10927`, -103m, 100% coef), and skipped Serenity (`sp=1291103`) on F34/F37 (`5:08` idle). **Fix:** Re-buff Inner Fire + 4-elixir stack (Cleric's + Mageblood + Phalanx + cheap Mongoose per `R-0054`) after every death, swap to 1H + OH w/ Insight (`ench=8216`) + OH +12 Spirit (`ench=7660`), enchant Shoulders/Cloak +5 All Res, bind Renew R7 + Dark Runes, and press Serenity every boss.

## What You Nailed

- **Clutch Pressure Healing (87 Chillhowl, 75 Sonya):** On F26, 10 PoMs bounced 41 times (41.5% crit) for 43,345 eff heal at 7.55% OH + 5 GHs while solo-anchoring after Jet died; on F41, 21 PoMs (4.6 CPM) delivered 65,819 eff heal (241.8 HPS, 20.9% OH) + 7 GHs (7.1% OH).
- **100% Pre-Pull Raid Buff Discipline:** All 8 boss pulls opened with 100% Prayer of Fortitude (`sp=21564`), Prayer of Spirit (`sp=27681`), and Prayer of Shadow Protection (`sp=27683` — cutting 32.5% off Passion Nova).
- **Zero-Freeze Spirit of Redemption Reflexes & Utility Flashes:** Began casting `0.78s` (`3:30.34`) after F10's lethal hit (1,863 crit + Inspiration on Dingyy) and `1.02s` on F34; cycled 3 Fades (20.7% up) on F4 and landed a clutch `1:04.71` Psychic Scream (`sp=10890`) on F37.
- **True Phase-1 BiS Oil, Trinkets, Enchants & Flask Core:** 100% Distilled Wisdom (`sp=17627`), Sage's Tea (`sp=1249927`, +44 Heal), P1 BiS Lesser Mana Oil (`sp=25120`), #1/#2 Barrow trinkets (Serenity Field + Cavernous +16 Spi Royal Seal), 11 boss Mana Pots, and BiS enchants on Head/Legs/Neck/Wrist/Feet (Speed +8% `ench=8737`).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | HPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | Well of Sorrow | 2:08 | **1,004.1** | 69 | 1,826.2 | 44.6 CPM | 59× FH (71.3% Binding OH), 1× PoH vs #1 54×; PoM `0:26.98`; 0 Elixirs |
| **F10** | Khalith | 3:46 | **548.1** | 37 | 1,137.8 | 29.5 CPM | PoM `0:38.54`; `7.9s` Eg drought; IF on PW:S; 0 Fade; died `3:29.56` |
| **F18** | Amethrax | 2:11 | **409.9** | 9 | 1,213.9 | 33.8 CPM | 49.8% OH; 30× Renew (59.8% OH); 31× wand; 0% Inner Fire; 0 PW:S |
| **F21** | Elder Tangleclaw | 2:28 | **553.7** | 76 | 1,111.8 | 34.8 CPM | 42× Renew (55.0% OH); 0 combat PW:S vs #1 22×; 0% Inner Fire |
| **F26** | Chillhowl | 2:44 | **695.8** | 87 | 1,266.1 | 21.6 CPM | Best parse! 7.6% PoM OH; solo-anchored end; 0% Inner Fire; 0 IF/Elixirs |
| **F34** | Del'lynar Songwood | 2:39 | **387.3** | 30 | 1,031.7 | 21.1 CPM | Died `1:51.90` (29 overkill, refreshed Jet Renew); healed totem; 0% Inner Fire |
| **F37** | Torment of Sayaad | 2:14 | **582.5** | 63 | 1,259.6 | 33.6 CPM | 37× Renew, 0× GH vs Calu 19×; 0 Serenity; Jet sat `6.0s` in HoJ |
| **F41** | Sonya Darkhallow | 4:32 | **627.6** | 75 | 979.0 | 27.8 CPM | Strong 21× PoM (65.8k, 20.9% OH), 7× GH; only 2× PW:S vs #1 23× |
| **BOSS** | **All 8 Bosses** | **22:42** | **596.3** | **56** | — | **96.3%** | **812.4k eff (42.3%), 37.3% OH, 30.0 CPM, 12.7k wand, 0 dispels, 8 PW:S** |
| **TRASH** | **All 34 Pulls** | **29:13** | **391.0** | — | 469.4 | **84.3%** | **684.9k eff (45.5%), 36.7% OH, 27.5 CPM, 28.4k dmg; F27 3-Prayer tank death** |

## Opener & Prep Checklist

**Live #1 Forever Holy Opener *(do NOT copy broken `holy_testing.apl.json`—it calls removed Binding Heal R4 `sp=1240772` & 55%-coef Heal R4 `sp=6064`!)*:** `-10s Inner Fire` (`sp=10952`) + 4-elixir stack + Fear Ward (`sp=6346`) on MT (F37) → `-3.0s PoM R3` (`sp=1240827`) on MT → `-1.0s Renew R9` (`sp=10929`) on MT *(never pre-shield Rage tank Dingyy; pre-shield Paladin OT/clothies!)* → `0:01–0:15` AoE pulls (F4/F26): alternate `PoH R4` (`sp=10961`) G1 ↔ G2; low-dmg (F18): `Holy Fire → SW:Pain → Smite` + pre-shield Geode Pulse; heavy ST: lock tank Inspiration (`GH R2/R4` / `FH R7`) + bounce PoM #2 at `~0:08` → `~65–70%` Mana: Major Mana Pot + Dark Rune + Serenity Field (sync w/ Insight).

| Opener Phase | Live #1 Forever Standard | Verified Barrow Deeps Receipt | Grade | Exact Fix |
| :--- | :--- | :--- | :---: | :--- |
| **Pre-Pull Buffs** | Raid Prayers + Inner Fire + 4 Elixirs | 100% Prayers (A+), but 0% Inner Fire F18–F34 & 0 Elixirs 6/8 bosses | D | Run `3s` self-buff/elixir check after every death |
| **Pre-Cast (`-3s`)** | `-3s PoM R3 → -1s Renew R9` on MT | First PoM delayed to `0:26.98` (F4), `0:38.54` (F10), `0:23.96` (F26) | F | Pre-cast PoM at `-3s` so PoM #2 lands by `0:07` |
| **First-15s Loop** | Match fight (PoH / PW:S / Smite) | F4 59× FH (1× PoH); F18/F21/F34 0 combat PW:S + Renew into HoTs; F27 3 Prayers | F | Open PoH on AoE, `Holy Fire → Smite` on F18, heal before buffing on F27 |
| **Mana & Trinket CDs** | Pot + Rune at 65–70% + Serenity every boss | 11 Boss Pots, 0 Dark Runes, skipped Serenity F34/F37 (`5:08` idle), botched IF | C- | Pair Pots + Dark Runes early; press Serenity every boss |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Talents** | `17/34/0` (Inner Focus, Divine Fury 5/5, Litany 2/2, 0 Soul Warding) | Respec **`20/31/0`** (18/22 P1 #1s; drop Inner Focus → Imp PW:S 3/3 + Soul Warding 1/1, keep Mental Agility 3/3, Litany 1/2): **General** trims Holy Spec 5→2 (+Twilight Focus 3/3, keeps Divine Fury 5/5) or **Throughput** (Megsy Megs/Feyo One) drops DF for Holy Spec 5/5 + Holy Nova (`sp=15237`) + Holy Reach 1/2 (`sp=27789`); never copy `16/35/0` sim preset (1.1%) or Power Infusion (0/440) |
| **Weapon, OH & Enchants** | Glowing Brightwood Staff (ilvl 54, `item=812`, +100 Heal `ench=8212`, Lesser Mana Oil `ench=2625`); bare Virtuous Mantle (`item=226951`); Hide of the Wild (Armor +60 `ench=884`) | Swap 2H staff → **1H + OH** (Fang of the Forlorn `item=278223` / Matron's Call `item=278551` / Elven Magi `item=13360` + Penelope's Rose `item=15805` / Despair's End `item=278405` / Lei `item=19312`) w/ **Insight** (`ench=8216`, 35%/`45s` ICD +100% Spi `sp=1299796`) + OH **Excellent Spirit** (`ench=7660`, +12 Spi) or **Wisdom** (`ench=7661`); **keep P1 BiS Lesser Mana Oil** (Brilliant is P2 ZG!); enchant Shoulders **+5 All Res** (`ench=2488`) & Cloak **+5 All Res** (`ench=1888`) |
| **Gear, Trinkets & Consumes** | 6/8 Virtuous, Serenity Field (`item=272439`) + Royal Seal (`item=18469`, Cavernous +16 Spi `sp=1318480`), Distilled Wisdom, Sage's Tea, 11 Major Mana Pots, 0 Runes, Elixirs 2/8 bosses | Keep #1/#2 Barrow trinkets (73.9%/69.4%), farm **Blue Dragon** (`item=19288`, 40% Sonya), **Truefaith** (`item=14154`), **T1 5pc** (-1s PoM `sp=1301703`), **Warden's Signet** (`item=275983`), **Belt of Restorative Gales** (`item=278272`), **Torch/Wand of Pale Light** (`item=279246`/`278305`); lock **Cleric's** (`sp=1250926`) + **Mageblood** (`sp=1250948`) + **Phalanx** (`sp=1250920`, +400 HP/+500 Armor) + cheap **Mongoose** (`sp=17538`, exact same +2% crit as Whale per `R-0054`!) + **Rumsey** (`sp=25804`) / **Kreeg's** (`sp=22790`) + **Dark Runes** (`sp=27869`) + **Renew R7** (`sp=10927`) |

## Deep-Dive Forensic Receipts

<details>
<summary>Exact Spell-ID, Rank, Aborted-Cast (31) & Inspiration Audit</summary>

Zero downranked heals were cast all raid (0 Renew R7 `sp=10927` MaxLevel 49 100% SP -103m / 6.91 HPM — Feyo One cast 78 R7 vs 43 R9; 0 Greater Heal R2 `sp=10963` MaxLevel 51 100% SP 387m / 5.16 HPM; 0 Flash Heal R5 `sp=10915` MaxLevel 49 100% SP; 0 Lesser Heal R1 `sp=2050`). Correctly skipped Heal R4 (`sp=6064`, 55% SP) and GH R1 (`sp=2060`, 85% SP). Comparing raw begincast+cast events exposes **31 aborted casts (8 FH, 16 GH = 30.8% abort rate, 7 PoH)**.

| Spell & Exact ID | Boss Casts (Eff / Share / OH%) | Trash Casts (Eff / Share / OH%) | Raw Events | Mechanical / Stop-Cast Receipt |
| :--- | :--- | :--- | :---: | :--- |
| **Renew R9** (`sp=10929`) | 271 (335,173 · 41.3% · **45.6%**) | 299 (294,479 · 43.0% · **47.5%**) | 570 | 0 R7 downranks; crits (10–22%) **never proc Inspiration** |
| **PoM R3** (`sp=1240827`/`1313381`) | 82 (253,061 · 31.2% · 23.7%) | 89 (248,556 · 36.3% · 28.6%) | 171 | 3,086 eff/cast (~14.9 HPM); crits **DO** proc Inspiration |
| **Flash Heal R7** (`sp=10917`) | 100 (107,164 · 13.2% · 26.6%) | 27 (36,289 · 5.3% · 4.8%) | 262 (127 hit) | 8 cancelled; 59/100 boss casts on F4 (3–7 on 6 bosses) |
| **Greater Heal R4** (`sp=10965`) | 15 (40,605 · 5.0% · 10.7%) | 21 (56,468 · 8.2% · 4.6%) | 88 (36 hit) | **16 cancelled (30.8%!)**; 0 casts on 5/8 bosses |
| **PoH R4** (`sp=10961`) | 11 (39,331 · 4.8% · 38.0%) | 7 (28,711 · 4.2% · 26.7%) | 43 (18 hit) | 7 cancelled (`2.97s` w/ 1% haste); 40 yd any party + pets |
| **Holy Binding** (`sp=1328570`) | Proc (16,665 · 2.1% · **76.4%**) | Proc (4,360 · 0.6% · **76.2%**) | 94b / 25t | 50% self-heal of ally FH at 0 threat (100% OH in SoR) |
| **PW:Shield R10** (`sp=10901`) | **8** (15,334 · 1.9% · 11.8%) | 17 (15,592 · 2.3% · 9.8%) | 25 | 1,022 cap / `4s` CD vs Feyo One's 327 Soul Warding (390.1k) |
| **Divine Grace** (`sp=1277378`) / **6pc Virtuous** (`sp=27779`) | **2** (4,115 · 0.5% · 0%) / Proc (976) | **0** / Proc (488) | 2 | 0m, 10m CD, <50% HP, strips Weakened Soul (`sp=6788`) |
| **Wand Shoot** (`sp=5019`) | 162 (12,693 dmg · 9.3 DPS) | 328 (28,136 dmg) | 1,071 (490 hit) | **23.8% of boss casts & 40.9% of trash casts** |
| **CDs & Utility** | IF 9 · Pots 11 · Serenity 6 · Fade 3 · Scream 1 · **Dispels 0** | IF 4 · Pots 0 · Serenity 1 · Fade 1 · Scream 1 · SW:D 1 (219) · **Dispels 0** | — | 0 Dark Runes; F27 combat Res + 3 Prayers; F41 IF aborted PoH (`4:21.33→4:22.12`); F18 IF at `1:54.13` → 3 aborted PoHs (`2:00.42–2:04.27`) |

*Inspiration (`sp=14893`, +25% Armor `15s`) verification: FH/GH/PoH/PoM crits apply it (F10 `3:31.84→3:31.85` FH 1,863 on Dingyy; F34 `1:59.99→2:00.01` PoM 1,338 on Eg), while Renew crits do NOT (F10 `3:16.63` 644 Eg, `3:33.84` 601 Dingyy, `2:41.44` 644 Mass = 0 procs). Per-tank ceilings: F10 ~9–17% (9 raid crits: 5 PoM × 40.1% = ~2.0 tank, 1 FH post-Eg-death, 0 GH, 3 PoH; 0.0% in Eg's `42.8s` death log `2:39–3:21.93`); F18/F21/F34/F41 ~22–29% (~4.2/5.2/4.8/10.4 est tank crits; 0 FH/GH crits on F41); F4/F26/F37 ~41–64% (17 PoM crits F26, 11 F37).*

</details>

<details>
<summary>Complete 0.01s Death Forensics: F34 Del'lynar (1:51.90), F10 Khalith & F27 Tank Drop</summary>

#### F34 Del'lynar Songwood (`1:48.42 → 1:51.90` Lethal 29 Overkill → `2:06.93` WCL Quirk 8 Angel Expiry · Max HP 5,842)

| Timestamp | Event & Ability (Exact ID) | HP Delta | HP (5,842 Max) | Forensic Receipt |
| :---: | :--- | :---: | :---: | :--- |
| `1:48.42` | Arcane Orb (`sp=1295764`) + Arcane Vulnerability (`sp=1298674`) | -939 | 4,903 (83.9%) | Orb clip amplifies subsequent Arcane hits |
| `1:48.73` | Maes Cast: Renew (`sp=10929`) → Dis Enchanting | 0 | 4,903 (83.9%) | `1.5s` GCD (`1:48.73→1:50.22`); Jet WG applied `1:49.30` |
| `1:49.52` | Arcane Orb detonation (`sp=1297881`) | -1,340 | 3,563 (61.0%) | 2,279 taken in `1.10s`; self-Renew +429 & expires `1:49.80` (3,992) |
| `1:49.94` | Inexorable Advance (`sp=1297898`, 0 hits in Progress's 16 casts!) | **-3,349** | **643 (11.0%)** | `1:49.96` PoM (`sp=1313381`) +946 → 1,589 (27.2%, bounces Eg `1:50.27`) |
| **`1:50.22`** | **FATAL GCD: Refreshes active Renew on Jet Lagg** | 0 | **1,589 (27.2%)** | PW:S (1,022/1,236 absorb) & Divine Grace (~2,050, 0m) both ready! |
| `1:50.39` | Steps into Overflowing Mana (`sp=1297904`, 0 non-tanks in Progress) | +219 WG | 1,808 (30.9%) | Stands inside `0.50s`-tick puddle for `1.51s` |
| `1:50.90–1:51.40` | Overflowing Mana (`sp=1297905`) Tick #1 -759 + WG +203 + Tick #2 -679 | -1,235 | **573 (9.8%)** | Open GCD at `1:51.72` (`0.18s` pre-Tick #3) — nothing pressed |
| **`1:51.90`** | **Overflowing Mana Tick #3 (573 + 29 OVERKILL = 602 raw)** | **-573** | **0 — DEAD** | Strips 14 buffs → `15.03s` SoR; `2:05.38` FH → Windfury Totem III (amt=0); `2:06.93` angel expiry (`32.55s` dead) |

#### F10 Khalith (`3:12.55 → 3:44.58`) & Double-Death Quirk 8
- **Eg Bert Drop:** `3:12.55` PW:S (1,022 absorbed `3:13.05`) → `3:14.04` Divine Grace (1,952, cleared Weakened Soul) → `7.89s` zero direct heals/re-shields (only `3:18.51` PoM 946 bounced to Felhunter) → `3:19.78` Pierce (2,965), `3:21.08` Melee (1,188), `3:21.92` Blight (1,145/547 overkill).
- **Maes Death & Soulstone Double-Row:** `3:22.09` Blight (1,730 → 3,855) + `3:25.11` tick (184 → 3,671) → `3:25.54` Arrax kills Dis (4,874) → `3:25.84→3:26.38` Inner Focus spent on non-critting PW:S onto Dingyy (0 Fades!) → `3:27.54` Crush (3,384 → 287) + `3:28.09` Blight (210 → 77 = 1.3%) → `1.67s` idle (`3:27.88–3:29.55`) → Crush #2 (77 + 3,266 OK) = **Death #7 (`3:29.56`)**; active Soulstone (`sp=20765`) flickered after `15.02s` SoR logging **Death #9 (`3:44.58`)**. Inside SoR, `3:36.44` FH healed 100%-HP Syntak (amt=0, plus `3:41.66`/`3:43.72`) `1.07s` before Jet died (`3:37.50`, 508 OK).

#### F27 Trash (`dur=47.32s`, `start=2,717,770`, `28.33s` Post-Chillhowl)
`0:00.00–0:04.22` mid-pull Res (`sp=20770`) on Jet (Jet Poised `sp=1328827` = `43.1s`) → `7.00s` zero heals (Dingyy 53.6%→6.9%; Jet MotW `0:09.32`) → `0:11.22` Prayer of Fortitude (`36.1s` up, Dingyy 719→360 HP = 3.5%) → `0:12.12` Dingyy dies (10,559 across 27 hits: 10× Sentry Shoot `sp=1300398`, 4× Glaive `sp=1300342`, 11× Huntress + 1× Priestess melee, 140 OK, 0 heals) → `0:12.72` Prayer of Spirit (`34.6s`) → `0:14.22` Prayer of Shadow Prot (`33.1s`).

</details>

<details>
<summary>0/153 Raid Dispel Audit, Talent Tree Breakdown & Offensive Holy Benchmarks</summary>

#### Full Raid Dispel Share (153 Total — Maes Tro 0)

| Dispel Caster | Role | Def | Purge | Total | What They Covered Instead of Maes Tro |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Jet Lagg** | Resto Druid | 47 | 0 | **47** | 39 Abolish Poison + 8 Remove Curse (7× F20 Doom, F19 Weakness) |
| **Claude Pal** | Ret Paladin | 43 | 0 | **43** | 43 DPS GCDs cleansing Poisoned Knife, Charge, Blight, Lunar Cascade, Sting |
| **Zhaadrom** (Pet) | Felhunter (`8s` CD) | 4 | **26** | **30** | Dispelled Lunar Cascade off **Maes himself** (F1 `0:56.84`, `7.9s`/894 dmg; Jet ate full `12.0s`/1,617) + 26 purges |
| **Eg Bert** | Prot Paladin | 19 | 0 | **19** | 19 tanking GCDs cleansing F10 Ruinous Blight |
| **Mass Totems** / **Dingyy+Dis** | Enh / Tank+Lock | 3 | 11 | **14** | 4+2 purges on 21× Vor'danaar Renew (`sp=1300352`, ~2,050/tick F27/30/32/40), 13× F20 Bloodlust (`sp=1299956`, Maes wanded 47.3%), 3× F26 Seer Regrowth (`sp=1300581`) |
| **Maes Tro** | **Holy Priest** | **0** | **0** | **0** | Progress Feyo One cast 4× boss Dispel Magic; #1 Council Dark Dawns cast 9× in 1 fight; Umbrinoth requires `40s` Mark of Chaos (`sp=1295767`, ~260/s from `sp=1296016`)! |

#### Live 2026-12-30 Talent Meta (n=180 Barrow / n=260 Hyjal) & Gear/DPS Notes
- **Build Split:** `20/31/0` (83/180 = 46.1% Barrow + `19/32/0` 15.6%; 145/260 = 55.8% Hyjal + `19/32/0` 9.6%; 18/22 World #1s, 7/9 Barrow) vs `17/34/0` (58/180 = 32.2% Barrow [65% Well, 45% Khalith], 71/260 = 27.3% Hyjal, 3/22 #1s — best only alongside a [Discipline Priest](../../wiki/classes/priest-discipline.html) owning Weakened Soul!) vs `16/35/0` sim preset (2/180 = 1.1%, 1/260 = 0.4%, 0/22) vs Power Infusion (`sp=10060`, 0/440). Improved Healing 3/3 is mandatory even without GH because its -15% cost discounts PoM to 292 mana.
- **Gear Detail (416 Int / 408 F41, 400 Spi, 315 Stam, 28 Crit, 6/8 Virtuous 2pc +8 Res / 3pc +8 MP5 / 4pc 5% 200m `sp=450554` / 6pc `sp=27779` 488 absorb):** Keep Arcanum of Focus (`ench=2544`) on Head/Legs (3/3 #1s; upgrades Circlet of Preserved Moments `item=278940` +86 Heal, Lucid Slumber `item=278448`, Gathering Flame `item=278970` +88), Animated Chain (`ench=8219` +11/+4), Virtuous Bracers (`ench=2566` +24), Boots of Conviction (`ench=8737` +8%), Stagspeaker Sash, Band of Mending + Fordring's Seal (Blessed Band of Light `item=272407`), Virtuous Robe (`ench=1893` +10 Int) / Mitts (`ench=931` +1% Haste; #1s also use Mystic Rugged Armor Kit `ench=8492` +6 SP/+40 Armor), Pauldrons of Conviction (`item=280917`) or Rare PvP Mantle+Boots (+44 Heal 2pc), and Wand of Eternal Light (`item=22254`). Meta gap vs Resto Druid is -84.3 HPS (1,087.7 vs 1,172.0); our -154.5 HPS gap (-210.6k) was nearly double the meta gap.
- **Pure-Holy Offensive Benchmarks (Spiritual Guidance 5/5 `sp=14901` = 25% Heal +100 / 8% Dmg +32 + gear/enchants ~108+ SP):** Athela Wodfyr (`20/31/0`) 598.5 DPS Well; Holy Brad (`20/31/0`) 404.6 Chillhowl / 301.2 Tangleclaw / 247.7 Torment / 189.6 Sonya; Oernie Ratnold (`17/34/0`) 270.8 Tangleclaw; Catgirl Nya (`20/31/0`) 241.2 Amethrax (13× your 18.4); Lelzzmann Forever (`17/34/0`) 223.1 Khalith; #1 Chillhowl Daddy Doodle (1,266.1 HPS) tagged SW:Pain (1,411 = 21.1 DPS from 1 GCD); #1 Sonya Nych Eia 23× PW:S, 2 Runes, 3,039 Divine Grace crit; #1 `17/34/0` Torment Calu Fourtwenty 1,234.6 HPS (19× GH at 0.05% OH); Progress Feyo One 742.8 boss / 469.4 trash (24.4%/24.2% OH, 3 Runes); Vexillum Milli White 3 Runes.

*Wiki Refs: [Holy Priest Brain](../../wiki/classes/priest-holy.html) · [Sim APLs](../../wiki/apls/README.html) · [Barrow Deeps Meta](../../wiki/bosses/barrow-deeps.html) · [Global Mechanics](../../wiki/mechanics/forever-global-mechanics.html) · [Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html)*

</details>
