# Eg Bert — Protection Paladin Barrow Deeps Review

**Verdict:** You posted a **76 overall Boss DPS parse (282.4 DPS, twin 91s on Amethrax & Torment)**, carried 19 raid Cleanses while solo-tanking Broodweaver Arrax, and already run the #1 `0/35/16` Shieldsworn build with post-nerf Wizard Oil and Wild Leather Armor Kits. Four fixable leaks held back both survival and throughput: walking in below the 440 Defense cap with 4 bare enchant slots, a `25.20s` zero-cast OOM blackout on Khalith with 0-mana Lay on Hands ready, inverted aura assignments (0% Devotion on 4 bosses, 0% Frost Res on Chillhowl), and 0 active trinket value on half the raid while splitting 19–26 boss swings as a second tank.

## Priority Fixes

1. **Enchant all 4 bare slots to seal the 440 Defense crit-immunity cap (0 boss crits):** **Proof:** You ate 2 melee crits on F26 Chillhowl (1,590 & 1,665 = 12.5% of landed hits), 1 crit on F21 (246), and 3 trash crits (681–894) with Head, Neck, Shoulders, and Cloak unenchanted. **Fix:** Apply Deflection (`ench=925`, +5 Def) to Horn of Ve'han (`item=275736`), Lesser Arcane Amalgamation (`ench=1503`, +150 HP) or Arcanum of Focus (`ench=2544`, +8 SP) to Head, Phase-1 Chromatic Mantle (`item=18182`, `ench=2488`, +5 All Res) to Shoulders, Superior Defense (`ench=1889`, +70 Armor) or Greater Resistance (`ench=1888`) to Cloak, and add 1 more Justice Prot piece for T1 2pc (`sp=1300949`, +7 Def).
2. **Never die OOM on F10 Khalith with 0-mana Lay on Hands and 20-mana Holy Strike ready (prevents 4-death wipe cascade):** **Proof:** After `2:56.73` Healing Potion, you went `25.20s` with zero casts (Holy Shield down `29.9s` → 11 Crushes for 18,445 dmg; Iron Creed dropped), left 0-mana Lay on Hands unused across the `2.14s` window (`3:19.78` Dreadful Pierce → `3:21.92` lethal Ruinous Blight, 547 overkill) after Forbearance (`sp=25771`) expired pre-`3:03`, and never clicked Sanctified Orb's ~340 mana restore. **Fix:** Keep 20-mana Holy Strike (`sp=10333`, restores 4% / ~200+ max mana!) on 6s CD, carry Major Mana Potions + Cat 1153 Dark/Demonic Runes + Greater Stoneshield (`sp=17540`), and bind Lay on Hands plus `/cast Divine Shield` + `/cancelaura Divine Shield` for <25% tank busters.
3. **Fix late Swift Judgement openers and never starve Chillhowl of Judgement of Wisdom (+15–30 DPS & healer mana):** **Proof:** Off-GCD 0-mana Swift Judgement (`sp=1310994`) drifted to `0:15.32` (F21), `0:18.14` (F41), and `0:23.57` (F34), while on F26 Chillhowl you dumped 4 straight Judgements (`0:10.69–0:35.97`) into WCL-stripped Deepscar Seer and delayed boss JoW until `1:20.26` (48.78% JoC / 70.81% JoW). **Fix:** Follow `default.apl.siml` (`0:00 Boss Judgement → Combat Seal → 0:00.3 Swift Judgement → Holy Strike → Consecration`) and lock JoW onto every boss inside `0:08` before touching adds.
4. **Stop double-tapping Forever's persistent 30s Seals (+9 GCDs & ~1,800 mana saved on F41):** **Proof:** Despite nailing 4 SoR casts for 15 Judgements on F37, you cast 18 Seals on F41 Sonya (needs 9 max), burning zero-Judgement swaps at `1:05.10→1:06.60`, `2:47.36→2:48.86`, and `3:31.14→3:33.29` (SoF over SoF!). **Fix:** Trust that Judgement never consumes Seals in Forever and only refresh your active Seal as its 30s timer expires or for a planned Taunt.
5. **Run Seal of Righteousness while off-tanking and stop burning 240-mana Holy Shield on 19 swings (+35–55 OT DPS & ~2,500 mana/boss):** **Proof:** Your SoR+JoR averaged 95–116 / 391–450 vs SoF+JoF's 58–78 / 232–333 (and SoF gets 0% creature-type SP per `EV-0143`), yet you sat in SoF 48–68% while OTing F18/F26/F41 and cast 240-mana Holy Shield for 86.8% uptime on F18 (19 swings) and 0.67 procs/cast on F26 while letting it drop for 3/5 Avatar Crushes (4,390 dmg) on F41. **Fix:** Default to SoR (`sp=20293`) whenever off-tanking or on Beasts/Undead, keep 20-mana Holy Strike rolling on CD, and save 240-mana Holy Shield (`sp=1239570`) for real tanking windows (F10, F37, F41 Avatar).
6. **Own party-only Devotion Aura and toggle raid-wide Frost Resistance Aura on Chillhowl (+735 Tank Armor & +13.9% Blizzard mitigation):** **Proof:** Letting Ret Paladin Claude Pal hold party-only Devotion Aura (`sp=10293`) left tanks at 0% Devotion on F4, F34, F37, and F41 and stripped -735 Armor off you at `2:56.86` on Khalith when Claude died, while F26 Chillhowl ran 0% raid-wide Frost Res Aura (`sp=19898`). **Fix:** Own Devotion Aura by default in the tank group while Claude holds Ret Aura (`sp=10301`), and swap roles whenever a boss needs raid-wide Frost/Shadow/Fire Res Aura (`sp=19898`/`19896`/`19900`).
7. **End the trinket shell game and farm Adaptive Combat Assistant (+1.1% Expertise & ~4k AoE on F21):** **Proof:** You logged 0 active trinket casts on F18, F21 Tangleclaw (missing ~3.5–4.5k Chained Essence AoE on 10+ Rumblers), and F34, got 0 ticks from Chained Essence (`sp=12766`) on single-target F26, and swapped into Defender's Grip (-17 Stam / -64 Armor) on F41 for 1 swing every `10.5s`. **Fix:** Farm Adaptive Combat Assistant (`item=272437`, 62.8% Barrow Top-20) + Heart of Wyrmthalak (`item=22321`, 22.8%), reserve Defender's Grip (`item=272440`) for heavy MT fights (F10/F37/Umbrinoth), and bind Chained Essence (`item=10455`) loudly for F4/F21/trash.
8. **Help Cleanse Vor'danaar trash poisons and put Blessing of Protection on raid frames (saves DPS GCDs & F27 tank life):** **Proof:** You ate 29 Poisoned Knives (`sp=1300347`, 32,844 dmg) on trash while casting 1 Cleanse all night—forcing Ret DPS Claude Pal to cast 39 trash Cleanses (5 straight onto you on F35 `0:43.78–0:53.21` + 4 on F39) and pulling Mass Totems off DPS—while 0 BoP/LoH/heals were pressed as Dingyy Il died to 100%-physical focus fire on F27 (`0:12.12`). **Fix:** Cleanse Poisoned Knife on OT trash GCDs and bind BoP (`sp=10278`) to rescue focused tanks or healers.
9. **Add Forever's missing Holy SP/MP5 elixirs, 5m pre-pots, and off-GCD Goblin Sappers (+40 Holy SP & +20 MP5):** **Proof:** You skipped Elixir of Holy Power (`sp=1310077`) and Greater Mageblood (`sp=1250948`, ~900 mana on F10), burned Cat 4 at `0:15.71` on F10 for outdated Superior Spellblasting (`sp=1251931`), and threw 33 lower-tier Solid Dynamites vs only 1 Goblin Sapper (`sp=13241`). **Fix:** Keep Wizard Oil (`ench=2627`) and Dragonbreath Chili, add Elixir of Holy Power + Greater Mageblood + Major Spellblasting (`sp=1251932`) + `-1:30` 5m Slaying/Purging pre-pots + Oil of Immolation (`sp=11350`, press right after MH swings per `EV-0334`), and upgrade to Goblin Sappers + Dense/SAF-T Clever Dynamite.
10. **Replace green Battlefell Sabre and pick a 1-Tank Barrow / Umbrinoth lane (+100+ DPS & ~15–20m raid pace):** **Proof:** Green ilvl 62 Battlefell Sabre trails BiS caster weapons by +90–94 SP, and splitting 89 boss swings across 4 single-boss fights (1 swing/`8.2s`) is why Top-10 clears (49:44–58:14) run 1T/2H/7D B1–8 → 1T/3H/6D Umbrinoth. **Fix:** Chase Sageblade (`item=22383`) / Hand of Edward the Odd (`item=2243`) + Bulwark of Lost Seasons (`item=278216`), and either solo-tank Prot Pal showcase fights (F4, F21 #11 overall, Umbrinoth #1 Tank DPS!) in `0/35/16` while Dingyy goes Fury, or flex Ret B1–8 → Holy 3rd Healer on Umbrinoth (Fire Res Aura + Mark of Chaos Cleanses).

## What You Nailed

- **Heroic Early-Fight Cleansing While Solo-Tanking Arrax (F10):** Cast 19 Cleanses (5.0 CPM, `0:23.13–2:38.72`) stripping Ruinous Blight off 5 teammates while tanking 100% of Broodweaver Arrax's melee and Dreadful Pierces.
- **Exact #1 Meta Spec, Armor Kits & Post-Nerf Imbue:** Already running `0/35/16` Shieldsworn (50.0% Barrow Top-20, 80% Umbrinoth), post-nerf Wizard Oil (`ench=2627`, dodging the 0%-SP Shadow Oil trap), Wild Leather Armor Kits (`ench=8719`), and Bracer +9 Def (`ench=8214`).
- **Clutch Defensive & CC Play (F34 & F37):** Twin **91** parses (Amethrax/Torment), instant `0:27.82` HoJ on MC'd Mass Totems + 5 Exorcisms (4,621 dmg) on F37, `0.45s` Divine Shield (`1:52.35`) immuning 5 Arcane Orbs on F34, and 15 trash HoJs (`71.9s` stunned).
- **Strong Core Buff Stack & Shieldsworn Cadence:** 81.0–89.5% Shieldsworn uptime on active pulls (F4/F18/F21/F37), 100% Flask of the Titans (`sp=17626`), Phalanx, Greater Arcane, Mongoose, and 92.6–99.6% Gift of Arthas (`sp=11374`) across 7/8 bosses.

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | Well of Sorrow | 2:08 | **412.0** | 85 | 1,096.9 | 88.7% | Pure add OT (0 boss / 83 Tears); 89.5% Shieldsworn; 0% Devotion |
| **F10** | Khalith | 3:46 | **297.2** | 70 | 814.9 | 78.5% | Solo MT Arrax (102 swings); 19 Cleanses; died `3:21.93` OOM w/ LoH ready |
| **F18** | Amethrax | 2:11 | **288.7** | 91 | 638.4 | 94.2% | Split OT (19 swings); over-cast HS (86.8%); 68.3% SoF; 0 trinket |
| **F21** | Elder Tangleclaw | 2:28 | **436.5** | 74 | 1,502.0 | 92.5% | Add OT (196 Rumblers); 0 Chained Essence; 143 Cons ticks immune on totems |
| **F26** | Chillhowl | 2:44 | **171.9** | 34 | 712.3 | 88.7% | 2 boss crits; `80s` JoW blackout (Seer dumps); 0% Frost Res; 0 Essence |
| **F34** | Del'lynar Songwood | 2:39 | **194.5** | 86 | 490.4 | 75.5% | Clutch `1:52.35` bubble (5 Orbs); Swift Judge `0:23.57`; 0 trinket; 0% Devo |
| **F37** | Torment of Sayaad | 2:14 | **371.9** | 91 | 998.8 | 95.2% | Dedicated Darlissa MT (63 swings); `0:27.82` HoJ; 4 SoR→15 JoR; 5 Exorcisms |
| **F41** | Sonya Darkhallow | 4:32 | **196.2** | 82 | 409.9 | 84.6% | Split OT (26 swings); 18 Seals (9 wasted); 3 Avatar Crushes; 0% Devo |
| **BOSS** | **All 8 Bosses** | **22:42** | **282.4** | **76** | — | **86.1%** | **384.7k dmg (27.3 CPM); 254 boss / 303 add swings; 412.7k taken (55.6% mit)** |
| **TRASH** | **All 34 Pulls** | **29:13** | **336.5** | — | 375.2 | **90.0%** | **589.5k dmg (26.0 CPM); 1,067 swings (3 crits); 15 HoJs; only 1 Cleanse** |

## Opener & Prep Checklist

**Wowsims Forever `0/35/16` Opener (`default.apl.siml`):** `-20s Righteous Fury` (`sp=25780`) + Aura → `-90s 5m Slaying/Purging pre-pot` (or `-3s Stoneshield` `sp=17540`) → `-1.5s Debuff Seal` (SoW `sp=20357` / SoC `sp=20308`) → `-1.0s Holy Shield` (MT pulls only) → `0.0s [OFF-GCD] Boss Judgement` (`sp=20271`) + `Combat Seal (SoF MT / SoR OT)` → `0.3s [OFF-GCD] Swift Judgement` (`sp=1310994`) → `1.5s Holy Strike` (`sp=10333`) → `3.0s Consecration` (`sp=20924`) or Exorcism (`sp=10314`) + `[OFF-GCD] Goblin Sapper` (`sp=13241`) / Trinket.

| Opener Check | Target (`default.apl.siml`) | Verified Barrow Deeps Receipt | Grade | Exact Fix |
| :--- | :--- | :--- | :---: | :--- |
| **Swift Judgement** | `0:00.3–0:02.0` off-GCD | F18 `0:04.21`; F26 `0:10.69` (Seer); F21 `0:15.32`; F41 `0:18.14`; F34 `0:23.57` | D+ | Macro behind `0:00` Judge→Seal unless holding Taunt |
| **Boss Debuff Lock** | JoW/JoC on Boss by `0:08` | 7/8 crisp (90.9–99.98%, F10 `0:08.08`); F26 dumped 4 into Seer → JoW at `1:20.26` | C | Judge boss JoW inside `0:08` before touching adds |
| **Pre-Pull Pots/Elixirs** | Holy Power + Mageblood + pre-pot | 0% Holy Power/Mageblood; F10 `0:15.71` Superior Spellblasting (`sp=1251931`) | C | Stack +40 Holy + +20 MP5; pre-pot 5m Slaying or Stoneshield |
| **Trinket & Explosives** | Active trinket + Sapper `0:03–0:05` | 0 active casts on F18/F21/F34; 0 dmg F26; 1 Sapper vs 33 Solid Dynamites | D | Bind Chained Essence on F4/F21; swap to Sapper + Dense/SAF-T |
| **Pre-Pull Aura** | Tank owns Devo or raid Res Aura | Ret held Devo on 5 bosses (0% F4/F34/F37/F41; 0% Frost Res F26) | D+ | Own Devo by default; flip w/ Claude for Res Aura bosses |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Elixirs** | Titans + Phalanx + G. Arcane + Mongoose + Gift of Arthas + Rumsey + Chili | Add **Elixir of Holy Power** (`item=21546`, `sp=1310077`, +40 Holy SP) + **Greater Mageblood** (`item=250341`, `sp=1250948`, +20 MP5); Supreme Power (`sp=17628`) on farm; keep +28 SP (`sp=1249520`) / +20 Stam (`sp=1248406`) food + free Chili |
| **Potions & Bombs** | Superior Spellblasting, Heal Pot, 33 Solid Dynamite, 1 Sapper, 3 Lighter | **Major Spellblasting** (`sp=1251932`, +47 SP), 5m **Elemental Purging** (`sp=1252558`, +105 SP) / **Beast** (`sp=1252559`) / **Demon** (`sp=11406`, +180 AP), **Stoneshield**, **Major Mana + Runes** (Cat 1153), **Oil of Immolation** (`sp=11350`), **Goblin Sapper** + **Dense / SAF-T Clever Dynamite / Holy Hand Grenade** (no stun bombs `EV-0088`) |
| **4 Bare Enchants** | Bare Neck, Head, Shoulder, Cloak; Wild Leather Kits (`ench=8719`) & Bracer +9 Def (`ench=8214`) | Neck **Deflection** (`ench=925`, +5 Def → +6 SP `ench=8218` once capped), Head **+150 HP** (`ench=1503`) / **+8 Stam** (`ench=1507`) / **+8 SP** (`ench=2544`), Shoulder **+5 All/Nature/Fire Res** (`ench=2488`/`2486`/`2483`; ZG is P2+), Cloak **+70 Armor** (`ench=1889`) / **+5 Res** (`ench=1888`) / **+5 Agi** (`ench=7667`); keep Wizard Oil (`ench=2627`, NOT post-nerf Shadow Oil `sp=350026`!) |
| **Gear & Trinkets** | Battlefell Sabre (ilvl 62), Draconian Deflector + Thorium Spike (`ench=1704`), Sanctified Orb (`item=20512`), Stabilizer / Essence, Libram of Law | **Adaptive Combat Assistant** (`item=272437`, 62.8% Top-20) + **Heart of Wyrmthalak** (`item=22321`, 22.8%) / **Stabilizer** (`item=272440`, 16.1%) / **Wild God's Blessing** (`item=291869`, +53 SP Beasts); **Sageblade** (`item=22383`) / **Edward** (`item=2243`) + **Bulwark of Lost Seasons** (`item=278216`) / **Skullflame** (`item=1168`); **Libram of the Wild Sky** (`item=278278`) / **Steadfast** (`item=279247`) / **Fervor** (`item=23203`); **T1 2pc** (`sp=1300949`); offensive swap Gloves +20 Holy (`ench=7646`) & Wrists +16 SP (`ench=7665`) |
| **Talents & Role** | `0/35/16` Shieldsworn (already #1 Barrow build, 50.0% Top-20) | Keep `0/35/16` for progression/AoE/Umbrinoth (80% Top-20); optional `23/28/0` Shockprot dual-spec strictly for `<2:30` ST farm parses (F10/F26/F34/F37, 0/20 on Umbrinoth!); keep Wild Leather on Boots (Pursuit of Justice doesn't stack w/ boot speed) |

## Deep-Dive Forensic Receipts

<details>
<summary>F10 Khalith Exact Death Reconstruction (3:21.93) & 40-Second OOM Blackout</summary>

Khalith deals zero melee swings and has no threat table—100% of boss melee and Dreadful Pierce (`sp=1292327`) comes from Broodweaver Arrax (463.1k HP). Across the first `2:51`, you cast 16 full-rank Consecrations (565 mana), 19 Cleanses (`0:23.13–2:38.72`: Maes 5, Mega 5, Dis 4, Vro 3, Jet 2; Claude stopped at `0:27.87` w/ 4), 13 Holy Shields (240 mana), 23 Holy Strikes, 17 Judgements, and 6 Seals while sitting in Seal of Wisdom for only `5.4s` (2.39% vs 66.75% SoR), with 0 Mageblood (~900 mana), 0 Major Mana Pots, 0 Runes, and 0 Sanctified Orb (~340 mana) uses—spending Cat 4 on `0:15.71` Superior Spellblasting (`sp=1251931`) and `2:56.73` Healing Potion (+2,091).

Rotational shutdown: last Cleanse `2:38.72` → last Judgement `2:39.54` (`42.4s` pre-death, forfeiting 120 mana/`8s` Sanctified Judgement) → last Holy Shield `2:42.07` (expired `2:52.07`, leaving `29.9s` at 0% HS) → last Consecration `2:51.57` → 4 melee died `2:52.71–2:56.87` (Claude's `2:56.86` death stripped party Devotion Aura -735 Armor + GBoM) → final action `2:56.73` Heal Pot → **`25.20s` zero-cast freeze** → Redoubt (`sp=20128`) fell off `3:05.02`. Result: **11 Crushing Blows (18,445 dmg, 1,602–1,809)**. Both Templar's Bulwark (`sp=1311015`, `8.0s`, 6,808 absorbed across 5 hits) and Stabilizer (`sp=1291105`, `15.0s`) were spent early, and `50.0s` Forbearance (`sp=25771` w/ Sacred Duty 2/2) had **already expired prior to `3:03`**, leaving 0-mana Lay on Hands available for `2.14s` (`3:19.78–3:21.92`). After `3:21.93`, loose Arrax killed Dis Enchanting (`3:25.54`, 4,874), Maes Tro (`3:29.55`, 3,384+77), and Jet Lagg (`3:37.50`, 2,419+2,418+1,881) within `15.6s`.

| Timestamp | Source → Target | Ability / Event | Amount (Mit) | Eg Bert HP (9,826) | Missing Mitigation / Save |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `3:15.06` | Arrax → Eg Bert | Melee (Unblocked Crush) | -1,809 (1,370) | 4,942 (50.3%) | HS down `23s`; no Iron Creed; no Devotion |
| `3:15.73–3:18.72` | Jet & Maes → Eg Bert | HoTs + PoM (+946) | +2,624 | 6,301 (64.1%) | Arrax starts `2.0s` Dreadful Pierce at `3:17.76` |
| `3:19.07` | Arrax → Eg Bert | Melee (Unblocked Hit) | -1,223 (2,000) | 5,078 (51.7%) | Renew +429 at `3:19.64` → 5,189 HP |
| `3:19.78` | Arrax → Eg Bert | Dreadful Pierce (`sp=1292327`) | -2,965 (4,850) | **2,224 (22.6%)** | Unblocked (4/7 Pierces blocked earlier w/ HS) |
| `3:21.03` | Jet Lagg → Eg Bert | Regrowth tick | +341 | 2,247 (22.9%) | **0-mana Lay on Hands OFF Forbearance & unpressed** |
| `3:21.08` | Arrax → Eg Bert | Melee (Unblocked Hit) | -1,188 (1,945) | **1,059 (10.8%)** | Ruinous Blight cast `3:21.41`; Rejuv +404 `3:21.72` → 1,145 |
| `3:21.92` | Arrax → Eg Bert | Ruinous Blight (`sp=1292328`) | -1,145 (547 OK) | **0 — DEAD (`3:21.93`)** | Triggers 3 backline deaths `3:25.54–3:37.50` |

</details>

<details>
<summary>Holy Shield, Tanking Split vs. Dingyy Il & Aura Coordination Audit (All 8 Bosses)</summary>

In Forever, 240-mana Holy Shield (`sp=1239570`, `10s` CD/dur, 4 charges, +30% Block, 181 + 6.5% SP, 1.2× threat, cannot crit) is distinct from Shieldsworn's free bonus strike (`sp=456544`, 0 charges, fired by 20-mana Holy Strike `sp=10333`, 6.5% SP, 1.5× spell crit, Spell Hit table → 10 misses + 1 immune across 8 bosses at +3% Precision vs 17% boss cap). Holy Strike always refreshes `6s` Spell Block (`sp=1328551`), -6% Iron Creed (`sp=1311033`, stacking multiplicatively with -12% Imp RF for **17.28% all-school DR**), and 4% max mana bypassing Shield Spec's `3s` ICD—even on a miss/dodge/parry. Every 4m Templar's Bulwark (`sp=1311015`, `8s` 100% max-HP absorb) triggers `50.0s` Forbearance (`sp=25771`).

| Fight | Swings (Eg vs Dingyy) | Tank Dmg Share | Blocks (% Hits) | Crushes / Crits | HS Casts (Up %) | HS Procs (/Cast) | Active Auras (Eg / Claude) & Gap |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | 0 vs 52 (+83/15 add) | 35.0k (28.6%) vs 87.2k | 29/59 (49.2%) | 0 / 0 | 11 (69.2%) | 19 (1.73) | Frost Res (92.7%) / Ret — **0% Devo** (49.6k + 7 crushes on Dingyy) |
| **F10** | **102 vs 0** (+14 Pierce) | 109.3k (87.7%) vs 15.3k | 38/67 (56.7%) + 4/7 P | **11 (18.4k)** / 0 | 13 (59.1%) | **38 (2.92)** | Ret (89.4%) / Devo (78.3%) — Claude died `2:56.86` stripping Devo |
| **F18** | 19 vs 26 (+3/2 Brk) | 31.3k (48.5%) vs 33.3k | 12/16 (75.0%) + 2/3 B | 1 (1,358) / 0 | **11 (86.8%)** | 16 (1.45) | Ret (35.3 avg) / Devo (99.4%) — inverted; over-cast HS as OT |
| **F21** | 0 vs 73 (+196/2 add) | 24.4k (31.6%) vs 52.8k | 49/144 (34.0%) | 0 / 1 (246) | 9 (48.6%) | 18 (2.00) | Ret (5,408 dmg, 143+46 ticks) / Devo (99.2% Dingyy, 0% Eg >30y) |
| **F26** | 23 vs 24 (+15/14 add) | 49.0k (50.8%) vs 47.5k | 8 boss (50%) + 2 add | **2 / 2 (3,255!)** | 9 (60.8%) | **6 (0.67)** | Ret / Devo (91–96%) — **0% Frost Res** (8.1%→22.0% Blizzard mit) |
| **F34** | 21 vs 44 | 24.7k (42.5%) vs 33.4k | 9/13 (69.2%) | 2 (2,726) / 0 | 7 (43.9%) | 7 (1.00) | Ret (12 self) / OOR — **0% Devo**; Dingyy 0 Ret procs on 26 hits |
| **F37** | **63 vs 55** (+9 Ravish) | 50.3k (49.3%) vs 51.6k | ~29 + 3/5 Ravish | 0–low | 9 (57.9%) | **26 (2.89)** | Shadow Res (96.7%) / Ret — **0% Devo**; Dingyy 9.45% SR (`30.2s` HS gap) |
| **F41** | 26 vs 40 (+9/9 Avatar) | 88.8k (50.1%) vs 88.6k | 15/22 (68.2%) + 3/4 S | **5 (3 Avatar 4.4k)** | 10 (38.8%) | 18 (1.80) | Shadow Res (98.4%) / Ret — **0% Devo** (69.1k Sonya + 13.5k Avatar) |

*Note: Party-only (30 yd) auras are Devotion (`sp=10293`, +735 Armor), Retribution (`sp=10301`, 20 + 0.06 Holy SP), Concentration, and Sanctity. Raid-wide (30 yd) Resistance Auras (`sp=19900`/`19898`/`19896`, +60 Res) explicitly stack with Shadow Protection (`sp=10958`) and MotW (`EV-0350`). Also avoid AoE-immune totems on F21 (143 Cons = 25.7% + 38 Judgements Immune; kill Water Totem first ST to stop `14.5s` Crushing Waters) and hold Cons before F34's `0:47.6` & `1:49.7` `10.2s` immunity walls (8 ticks lost on `1:42.58` cast).*

</details>

<details>
<summary>Mid-Raid Gear Swap & Fight-by-Fight Active Trinket Audit (F4 → F41)</summary>

Between F4 and F41 you kept Sanctified Orb (`item=20512`, ilvl 52, +15 SP + ~340 mana, 13.3% Top-20) parked in Trinket 2 while swapping Finger 2 Naglering (`item=11669`, ilvl 59) → Don Mauricio's Band of Domination (`item=22433`, ilvl 63) and Trinket 1 Chained Essence (`item=10455`, ilvl 60) → Defender's Grip Stabilizer (`item=272440`, ilvl 65, +13 Def + `15s` +8% Block 6m CD): **net sheet delta -17 Stam (475→458, ~-206 raid HP), -64 Armor (7,597→7,533), +14 Crit (0→14, +1.0%)**, with Str 210, Agi 116, Int 209, Spi 158, Parry 12, Block 11 unchanged.

| Fight | Active Trinket Cast | Logged Result | Swap & Usage Verdict |
| :--- | :--- | :--- | :--- |
| **F4 Well** | Chained Essence (1) | 2,030 AoE Nature/Poison (14 ticks on Tears) | Good — clean AoE add fight (0 boss swings) |
| **F10 Khalith** | Stabilizer (1) | `15.0s` Stabilized (+8% Block) on Arrax | Right trinket; spent early & never clicked Sanctified Orb mana |
| **F18 Amethrax** | **None (0)** | 0 dmg / `0s` Stabilized (19 swings) | Blank slot — neither trinket pressed |
| **F21 Tangleclaw** | **None (0)** | 0 dmg / `0s` Stabilized (196 Rumblers) | Costly miss — unpressed Chained Essence left ~3.5–4.5k AoE |
| **F26 Chillhowl** | Chained Essence (1) | **0 ticks** (`sp=12766` missed/immune) | Zero value — AoE trinket swapped onto ST Beast sprint |
| **F34 Del'lynar** | **None (0)** | 0 dmg / `0s` Stabilized (21 swings) | Blank slot — neither trinket pressed |
| **F37 Sayaad** | Stabilizer (1) | `15.0s` Stabilized on Darlissa (63 swings + 9 Ravish) | Good — real MT mitigation window |
| **F41 Sonya** | Stabilizer (1) | `15.0s` Stabilized (5.51% up) on 26 swings in `272s` | Backwards — gave up Stam/Armor for 1 swing/`10.5s` |

*Zone 3003 Top-20 (n=180): #1 Adaptive Combat Assistant (`item=272437`, 113/180 = 62.8%; 85% Amethrax/Del'lynar, 80% Chillhowl, 75% Khalith; +1.1%/11 Exp + off-GCD 450 absorb `15s`/5m `sp=1291097`), #2 Heart of Wyrmthalak (`item=22321`, 41/180 = 22.8%, +13 FR + 1.95 PPM Flame Lash `sp=27656` 112–168 Fire 3× Orcs, 0% SP scaling, double-procs off SoF/SoR), #3 Stabilizer (`item=272440`, 29/180 = 16.1%, 40% Tangleclaw/Umbrinoth, 30% Sonya). Situational: Jewel of the Guard Captain (`item=270225`, 11.1% Barrow / 25.0% Hyjal), Seed of Eternity (`item=278208`, 8.3%, +10 Stam/+10 Def, 25% Umbrinoth), Briarwood Reed (`item=12930`, 8.3%), Chained Essence (`item=10455`, 7.2%, 20% Khalith/Umbrinoth, 15% Tangleclaw), Wild God's Blessing (`item=291869`, +53 SP Beasts, 15% Chillhowl), Blackhand's Breadth (`item=13965`, 6.7%, stagger `20s` debuff `sp=1318944`). Skip Lion Horn of Stormwind (`item=14557`, <3%, proc halved outside cities/strongholds).*

</details>

<details>
<summary>Zone 3003 Top-20 Benchmarks, Forever Engine Quirks & 1-Tank / Umbrinoth Roadmap</summary>

| Slot / Factor | Eg Bert (GDajkbXBRAv4wfgd) | Zone 3003 #1 / Top-20 (n=180) | Post-Nerf Impact |
| :--- | :--- | :--- | :--- |
| **Tank Count** | 2 Tanks (89 swings across 4 ST bosses) | **1 Solo Tank** (10/10 Top-10 clears) | 2–4× more blocks (HS + Spike + Bulwark), Reckoning & Ret Aura |
| **Talents** | `0/35/16` (50.0% Top-20, 80% Umbrinoth) | `0/35/16` (50.0%) vs `23/28/0` (23.9%, 5/9 #1s, 0/20 Umbrinoth) vs `10/31/10` (7.8%) | Keep `0/35/16` for prog/AoE/Umbrinoth; `23/28/0` only on `<2:30` ST farm |
| **Weapon & Imbue** | Battlefell Sabre (ilvl 62) + Wizard Oil (`ench=2627`) | Sageblade (`item=22383`, +94 SP/+1% Hit) / Edward (`item=2243`, +90 SP) / Amalgamation Splitter / Flurry Axe + Wizard Oil | +90–94 SP or +70–110 melee DPS; ignore pre-nerf Shadow Oil (`sp=350026`, now 0% SP / 3.1–4.8 DPS) |
| **Shield & Relic** | Draconian Deflector + Spike; Libram of Law | Bulwark of Lost Seasons (`item=278216`) / Skullflame (`item=1168`, 175.2 DPS F21); Wild Sky (`item=278278`) / Steadfast / Fervor | +8 Def + AoE block proc; -1s Holy Strike CD vs Beasts (F10/F26) |
| **440 Def Math** | +25 from Kits/Bracer + 20 Anticipation (4 bare slots) | 440 Def (+140 over 300, 0.04% crit/Def) via Neck +5 (`ench=925`: #1 Flexi Pala, #2 랑에 님, #3 Panduh Ret, #5 Narbi Narbi) + T1 2pc (+7) | Eliminates boss crits (1,590–1,665 on F26) |

**Forever Engine Quirks & Trash Notes:**
- **Windfury Totem (`sp=10610`) vs Reckoning & Shieldsworn:** Raid-wide (30 yd) WF stacks with Wizard Oil, but Shieldsworn Holy Strike with a shield cannot proc WF (MH Crusader still procs; `23/28/0` allows HS→WF), and a WF extra swing **deletes all stored Reckoning (`sp=1326084`) stacks without firing them**.
- **Conviction & Swing Resets (`EV-0334`):** Conviction 3/3 (`sp=20117`, +6% crit) currently fails to apply to ranged-table spells (JoR/JoF/HoW). Oil of Immolation (`sp=11350`, Cat 79 `3s` CD), Healing/Mana Pots, and `1.0s` Dynamites reset your MH swing timer—press immediately *after* an auto lands.
- **Trash Cleanse & F27 Save:** You cast 1 trash Cleanse while Claude cast 39 (5 onto you on F35 Oghma `0:43.78`, `0:48.58`, `0:50.02`, `0:51.50`, `0:53.21` + 4 on F39 Jailer) and Mass Totems stopped DPS for Cure Poison (`1:20.00`, `1:21.46` F39). On F27 (`0:01.28–0:11.47`), Dingyy ate 10× Sentry Shoot (`sp=1300398`) + 4× Glaive (`sp=1300342`) + melee (10,559 physical, 0 heals) dying at `0:12.12` while BoP/LoH/FoL/HL all sat at 0 casts all raid.
- **1-Tank / Umbrinoth Speedrun Plan:** Top-10 clears (#1 Progress 49:44 / 1:04:00, #2 Vexillum 52:12 / 1:06:31, #3 TØXIC 58:14 / 1:08:51 vs our 1:12:13, Khalith 1:53 vs 3:46, Chillhowl 1:18 vs 2:44) run 1T/2H/7D B1–8 then 5–6m staging into 1T/3H/6D on Umbrinoth. Solo-tanking F4, F21 (#11 overall DPS!), and Umbrinoth (#1 Tank DPS at 743.1 med / 902.0 #1!) lets Dingyy flex Fury (851.2 DPS, 99 on Well); alternatively, flexing Ret B1–8 → Holy 3rd Healer on Umbrinoth (+60 Fire Res Aura `sp=19900` saving 200k+ dmg + instant Cleanse on Mark of Chaos `sp=1295767`) delivers the exact Top-5 clear blueprint.

*Wiki Refs: [Prot Paladin Brain](../../wiki/classes/paladin-protection.html) · [Sim APLs](../../wiki/apls/README.html) · [Barrow Deeps Meta](../../wiki/bosses/barrow-deeps.html) · [Global Mechanics](../../wiki/mechanics/forever-global-mechanics.html) · [Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html)*

</details>
