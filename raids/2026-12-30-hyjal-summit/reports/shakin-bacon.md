# Shakin Bacøn — Retribution Paladin Hyjal Summit Review

**Verdict:** You delivered **0/13 boss deaths, 95.5–99.8% Judgement of Wisdom uptime, a tank-saving 5,898-crit Lay on Hands on Council, and a 96 parse on Priestess** while missing four raid buffs. However, your +73.2 Boss DPS headline lead over mirror Claude Pal vanishes across the 11 clean bosses where both lived (ilvl 64–65 Shakin 757.0 vs. ilvl 61 Claude 763.6, plus -122.7 Trash DPS) due to four fixable leaks: **50/50 3:3 Seal of Righteousness camping** (feeding all 13/13 opener Judge #3s to Patch 1.60.1's Conviction-bugged JoR), **0/13 SP consumables + 3.6 DPS post-nerf Shadow Oil**, **5 missing enchants** (incl. a bare Abysswalker Greathammer on F46), and **5/5 Deflection + 8 AFK trash pulls + 8 bosses without Arcane Brilliance** after dying on F19.

## Priority Fixes

1. **Fix Unsealed Wrath twisting (3:1, never 3:3) and obey `$judgement_outlasts_the_swap` (+80–130 Boss DPS):** **Proof:** You camped Seal of Righteousness (`sp=20293`) for 11.62s avg (72/76 windows >5.0s; 50.3% SoR > 48.6% SoC on F43; 40.27s max on F24; 230:199 Echo of Command `sp=1311703`:Echo of Righteousness `sp=1311704` vs #1 2.5–3.0:1), feeding all 13/13 opener Judge #3s into Patch 1.60.1's Conviction-bugged JoR (`sp=20286`, 13.3% crit vs 16.2% JoC `sp=20966`—costing -75,046 SoC and -48,864 JoC vs Claude). **Fix:** Hold Seal of Command (`sp=20920`) for 3 swings (68–81% uptime), twist to SoR ONLY when Judgement (`sp=20271`) has >=swing_timer + 1.5s left (never repeat `F27 +00:16.91` or `F30 +00:18.48`), take ONE white swing (~3.0–3.6s), and twist straight back to SoC (7.3–8.4 Seals/min).
2. **Overhaul your SP consumables and retire post-nerf Shadow Oil (+70–150+ Boss DPS):** **Proof:** You ran 0/13 Greater Arcane Elixir (`sp=17539`, +35 SP), 0/13 Major Spellblasting Potion (`sp=1251932`, +47 SP / 30s; drank 3× Restore Mana `sp=11903` & 1× Healing Pot `sp=17534` on F44 `01:28.41`), 0/13 Dragonbreath Chili (`sp=15851`, stacks free on Well Fed), +20 Str food (`sp=1248422`) instead of +28 SP (`sp=1249520`), 0 Zanzas/Mageblood/Phalanx/Rumsey Rum, and post-nerf Shadow Oil (`sp=3594`, 10s ICD / 0% SP = 3.6 DPS raid-wide!). **Fix:** Coat with Elemental Sharpening Stone (`item=18262`/`ench=2506`, +2% Crit—works on 2H Maces & stacks w/ WF) on ST or Wizard Oil (`item=20750`/`ench=2627`, +24 SP; Brilliant is ZG-locked) on AoE; stack GAE + +28 SP Well Fed (Lobster Stew `item=13933`/Baked Salmon `item=13935`) + Chili + R.O.I.D.S. (`sp=10667`)/Scorpok (`sp=10669`) + Greater Mageblood (`sp=1250948`) + Phalanx (`sp=1250920`) + Rumsey Rum (`sp=25804`), pop 2× Spellblasting on 2:15+ bosses, and pre-pot Elemental Purging (`sp=1252558`, +105 SP F7) / Beast Slaying (`sp=1252559`, +180 AP F30).
3. **Enchant 4 blank slots today and never equip a bare weapon drop mid-raid (+55–90 Boss DPS):** **Proof:** Helm of the Empty Vessel, Seed of Unreason (Neck), Legplates of Predatory Instinct, and ilvl 70 Huntmaster's Gauntlets stayed blank all raid, Wrist/Back/Feet wore outdated enchants (`+9 Str ench=1885`, `+3 Agi ench=849`, `+5 Agi ench=904`), and equipping raw Abysswalker Greathammer (`item=280206`) on F46 dropped Crusader (`ench=1900`, Holy Strength `sp=20007`) from 32.5–74.0% to 0.00% (-86.1 DPS vs Claude; Light in the Dark `sp=1307940` triples vs Undead/Demons, not Wild King!). **Fix:** Apply Arcanum of Rapidity (`ench=2543`, +1% All Haste) to Head & Legs, +6 SP (`ench=8218`, or +5 Str `ench=856`) to Neck, Holy Power (`ench=7646`, +20 Holy) / +15 Str (`ench=2563`) / +1% Haste (`ench=931`) to Hands, +16 SP (`ench=7665`) Wrist, +5 Agi (`ench=7667`) Back, +7 Agi (`ench=1887`) or +6 SP (`ench=8492`) Feet (never Boot Speed—conflicts w/ Pursuit of Justice), and bring Crusader mats for raid drops.
4. **Respec 5/5 Deflection + 1/2 Turn Evil → 5/5 Benediction and pack Dark/Demonic Runes (+3 Spellblasting Pots):** **Proof:** Taking tank Parry talent 5/5 Deflection (`sp=20060`) and dead 1/2 Turn Evil (`sp=1328370`) over 5/5 Benediction (`sp=20101`, -10% mana on all instants—100% of #1 Rets) forced 3× boss Restore Mana pots (`F9 02:09.29`, `F43 03:44.90`, `F46 03:23.91`) and 21 trash SoW casts. **Fix:** Move 5/5 Deflection → 5/5 Benediction and 1/2 Turn Evil → 1/3 Vindication (`sp=9452`) or 1/2 Unyielding Faith (`sp=9453`), carry Dark/Demonic Runes (`item=20520`/`item=12662`, Cat 1153 independent of combat potions!), and once at >=60 Hit Rating (Dwarf Artisan's Precision `sp=1259719` +1% Hit) consider 14/6/31 (`1/3 Precision sp=20189` + `2/2 Reverence sp=1310899`).
5. **Clean up openers and stop mounting or single-buffing mid-boss (+25–45 Boss DPS):** **Proof:** You tried to cast Summon Charger (`sp=23214`) at `00:01.29` on F30 (delaying first hit to `00:04.33` and casting Holy Strike under SoW!), sat idle 4.37s on F24 (`00:07.09` first hit, 39.3% Consecration, mid-boss BoW on Claude `01:56.43` + 9.21s idle), missed pre-SoW on F20/F24/F44, delayed SoC behind Exo/Cons on F41 (`00:04.89`), inverted ST/AoE priority (HS first on AoE F1, Cons first on 6 ST bosses), and cast BoK mid-boss on F44 (`02:47.50`). **Fix:** Unbind Charger from combat keys, always pre-cast SoW (`sp=20357`) at `-00:03.00` → `Off-GCD Judge → GCD 1 SoC`, open Holy Strike (`sp=10333`) first on ST and Consecration (`sp=20924`) first on cleave, and never single-buff mid-boss.
6. **End the 8-pull trash AFK streak and double trash Consecration (+120–160 Trash DPS):** **Proof:** You trailed Claude by -122.7 Trash DPS (-143,855 dmg) via 8/25 zero-DPS pulls (118.98s: F5, F10, F15 Charger `00:09.98`, F17, F18 Charger `00:15.28–00:18.28`, F29, F33, F35 Shadow Oil `00:01.35` after 105.5s downtime), cutting Consecration -47% (3.17/min; 0 F16, 5 F4, 9 F22), tripling SoW to 21 trash casts (even at 5–6s TTD), and casting 0 Exorcism/Holy Wrath + 2 self Holy Lights (`sp=10329`, `F19 00:47.98`, `F28 01:00.18`). **Fix:** Stay on tank heels, coat weapons out of combat, press Consecration on CD (~7/min), and stop judging Wisdom on dying mobs.
7. **Bind a `/cancelaura Divine Shield` macro and stay behind cleaving mobs (fixes F19 death & F36 stun):** **Proof:** Divine Shield (`sp=1020`) had 0 casts in 94 minutes—letting you die on F19 Elder Frostsaber (`00:12.08`, ate `00:09.74` 1,572 frontal Cleave `sp=19632` + 3 Glaives `sp=1289449` + `00:12.06` Thrash `sp=3391` with DS/LoH/Stoneform/Pot ready) and eat an 11.17s tail lockout on F36 Gharalis (`01:18.54→01:29.71`, 8.0s Piercing Wail `sp=1287735` stun). **Fix:** Stand behind cleaving mobs and double-tap `/cast Divine Shield` + `/cancelaura Divine Shield` (Forever DS cuts dmg -50%, so purge in 1–2s like #1 Council's 1.9s!).
8. **Enforce a post-death buff checklist so you never play 8 bosses without Arcane Brilliance (+30–45 Boss DPS):** **Proof:** After dying on F19 (and toggling Fire Resistance Aura `sp=19900` at `00:46.04` on Frost trash!), you played 8 consecutive bosses (F20–F44, 56 minutes) with 0% Arcane Brilliance (`sp=23028`, losing ~22.5 SP via 60% Int→SP Champion of the Light + 560 Mana), 4 bosses (F20–F30) without Fortitude/Spirit (`sp=21564`/`sp=27681`), 6 bosses (F1–F24) without GotW (`sp=21850`), and let Ret Aura (`sp=10301`) fall to 47.83% on F44 after Claude died. **Fix:** Run a mandatory pre-pull buff check after every death, call out Warriors for raid-wide Battle Shout (`sp=11551`, 0% on 8/13 bosses; Moonkin `sp=24907`/LotP `sp=24932` share one 45 yd slot so zero crit was lost there), and snap Ret Aura on instantly if your co-Paladin dies.
9. **Master the Undead kit on F36 Gharalis (55) and F41 Kathris (56) (+120–200 DPS on both):** **Proof:** On Undead F36 you waited 55.54s for Exorcism (`sp=10314`, 2/6 casts, 50% miss) and skipped Rune of the Dawn (`item=19812`, 14/20 Top-20); on Undead F41 you skipped Rune of the Dawn (16/20 Top-20), had a 37.96s Exorcism drought (`00:53.10→01:31.06`), cancelled Holy Wrath (`sp=10318`, `00:44.22`, cost 4.76s), and dropped Consecration to 53.8% (9 casts). **Fix:** Equip Rune of the Dawn (+46 SP vs Undead) + Crusader-enchanted Abysswalker (3× proc vs Undead), press Exorcism on its 15s CD from pull, and only hard-cast 2.0s Holy Wrath right after a white swing on 4+ Undead adds.
10. **Dodge F27 Freezing Traps, retire Maelstrom, and add boss-safe explosives (+100–160 Boss DPS):** **Proof:** Eating 9× Freezing Trap (`sp=1294444`, 19.74% uptime; 8.32s/6.56s/6.24s gaps) cost -151.1 DPS vs Claude on F27, Darkmoon Card: Maelstrom (`item=19289`, Lightning Strike `sp=23687`) dealt only 10.6 DPS raid-wide while 42 Crit / 0 Expertise kept melee crit at 17.0% (Vengeance 85.9% vs #1 96–99.6%), and you threw 0 explosives (#1 Rets gain +73–109 DPS). **Fix:** Pre-step Freezing Traps (keep Freedom/Stoneform ready), keep Wyrmthalak (`item=22321`) + Libram of Law (`item=272435`), replace Maelstrom with staggered Blackhand's Breadth (`item=13965`, 20s stagger!), Adaptive Combat Assistant (`item=272437`, +11 Exp), Alliance Cleansed Vilebranch Icon (`item=270276`), Rune of the Dawn (F36/F41), and Chained Essence (`item=10455`, 84–91 DPS) + Smokey's Lighter (`item=13171`) on F1/F43, stay in 30 yd WF range (198 vs Claude 242 WF hits), and throw SAF-T Clever Dynamite (`sp=1269282`)/Holy Hand Grenade (`sp=1317268`)/Sapper (`sp=13241`, never stun bombs `EV-0088`).

## What You Nailed

- **0/13 Boss Deaths, Clutch Saves & Clean Target Discipline:** Survived all 13 bosses (99.11% active F44, +164.3 DPS over Claude on F43), saved tank Dingyy Il with a 5,898-crit Lay on Hands (`sp=10310`, `F43 03:43.31`), landed 8 Cleanses (`sp=4987`: F20 Lunar Mark, F24 Bloom, F43 Swarm ×2, F46 Malignancy ×4), swapped Crushing Bramble (`F44 01:24.51`), and avoided Barkskinned Sendariel on F43 (59 casts Mave, 2 Baelin).
- **95.5–99.8% Raid Judgement of Wisdom Coverage:** Maintained JoW (`sp=20355`) across 12/13 bosses (98.96% Bandalar, 98.94% Sylvestris, 99.00% Council, 99.38% Nythus, 99.77% Wild King) via clean swap refreshes (F9 ×4, F14, F24, F36).
- **Elite Clean-Boss Judge & Consecration Cadence:** Averaged 8.01–8.09s off-GCD Judgement on clean fights (F1, F7, F14, F20, F30, F43) and posted 94.74% Consecration on F1 Bandalar (beating #1 He Il 88.78% and Claude 88.81%) and 94.68% on F14.
- **Four 90+ Boss Parses & Relentless Execute Hammer of Wrath:** Posted 96 F20 (missing 4 raid buffs!), 95 F14, 91 F9, and 90 F30, and fired 107 instant Hammer of Wraths (`sp=24239`, +22 vs Claude; 2.45/min on F46 outpacing #1 Crimm Md 2.25/min).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **928.6** | 83 | 1,461.9 | 98.0% | 94.7% Cons & 8.05s Judge; 11.1s SoR dwell, 0 SP pots/GAE/Sapper |
| **F7** | Ancient of Decay | 1:13.7 | **685.0** | 83 | 1,144.9 | 94.2% | `00:02.39` late; 5.9% crit, 10.0s SoR dwell, 0 Elem Purge/Spellblast |
| **F9** | Time-Lost Battalion | 2:29.3 | **688.4** | 91 | 1,003.6 | 97.8% | 4× SoW (95.5% JoW); Cons 69.7%; Restore Mana `02:09.29` |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **858.6** | 95 | 1,098.5 | 98.0% | Cleanest fight: 98% Veng, 94.7% Cons, 8.01s Judge; 10.1s SoR dwell |
| **F20** | Priestess of the Eclipse | 1:35.7 | **821.4** | 96 | 1,082.9 | 97.0% | **Best parse** (+Cleanse) despite no pre-SoW, no AB/Fort/Spi/GotW |
| **F24** | Restoration of Ala'ro | 3:44.1 | **531.2** | 65 | 955.0 | 73.7% | `00:04.37` pull nap (`00:07.09` hit), 39.3% Cons, 18.7s gap, mid-boss BoW |
| **F27** | Tracker Stillwind | 2:10.9 | **662.7** | 70 | 1,077.4 | 95.9% | Ate 9× Freezing Trap (19.7% up, -151 vs Claude); 12.1s SoR dwell |
| **F30** | Old Gloomlurker | 2:03.2 | **797.4** | 90 | 1,309.8 | 96.2% | Summon Charger at `00:01.29` (HS under SoW); recovered 90.9% Cons |
| **F36** | Gharalis the Abyssal | 1:29.7 | **583.2** | 55 | 1,056.7 | 85.7% | Undead: 0 Exo for 55.5s (2/6), no Dawn, 11.17s tail stun (DS ready!) |
| **F41** | Kathris the Haunted | 2:13.8 | **563.7** | 56 | 1,218.5 | 96.3% | Undead: late SoC `00:04.89`, 38s Exo drought, canc. HW, 53.8% Cons |
| **F43** | Council of Thorns | 4:11.9 | **823.6** | 60 | 2,355.2 | 98.7% | Clutch LoH & avoided Sendariel; **50.3% SoR > 48.6% SoC**, 0 AoE kit |
| **F44** | Nythus the Dreambound | 3:42.2 | **789.3** | 48 | 1,296.0 | 99.1% | Worst parse despite 99.1% active; 11.3s SoR, HealPot `01:28`, mid BoK |
| **F46** | The Wild King | 3:40.1 | **786.2** | 81 | 1,126.6 | 97.9% | Best pull (`00:00.49`), ruined by **bare Abysswalker** (0% Crusader!) |
| **BOSS** | **All 13 Bosses** | **33:00** | **735.1** | **74.8** | — | **94.7%** | **0 deaths; -6.6 vs Claude (11 clean); 11.6s SoR dwell, 0 SP pots** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **463.8** | — | 586.5 | **59.1%** | **-122.7 vs Claude: 8 AFK pulls (119s), Cons -47%, 21 SoW, F19 death** |

## Opener & Prep Checklist

**Sim APL Opener (`default.apl.siml`, Assigned JoW):** `-00:03.00 Seal of Wisdom` (`-01:45` Elemental Purging F7 / Beast Slaying F30) → `00:00.00 Off-GCD Judgement → Seal of Command → 00:02.00 Major Spellblasting Pot + Trinket/Sapper → Holy Strike (ST) / Consecration (AoE)` → swap the other (+ Exorcism on Undead F36/F41) → `00:08.00 Judge #2 (JoC!)` → bank 3× Echo of Command, twist to SoR ONLY when Judge CD >= swing_timer + 1.5s (`$judgement_outlasts_the_swap`), swing ONCE, twist straight back to SoC before Judge #3!

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:01.20` Judge | 0 Pot · 0 On-Use · 0 Sapper | C+ | Camped SoR 11.97s (`00:10.24→00:22.21`, Judge #3 JoR); HS pre-Cons on AoE |
| **F7** Decay | `00:02.39` Judge | 0 Elem Purging · 0 Spellblast | C- | 2.39s late; Cons pre-HS on ST; SoR 9.41s (`00:13.66→00:23.07`) → JoR |
| **F9** Battalion | `00:02.06` Judge | 0 Pot (Restore Mana `02:09.29`) | C- | 2.77s stall (`00:02.33→00:05.10`); SoR 11.49s (`00:11.12→00:22.61`) → JoR |
| **F14** Sylvestris | `00:01.55` Judge | 0 Pot · 0 On-Use · 0 Bombs | B- | Clean Cons-first 2-target start; SoR 9.31s (`00:12.90→00:22.21`) → JoR |
| **F20** Priestess | `00:00.35` **SoW** | 0 Pot (no AB/Fort/Spi/GotW!) | C | Missed pre-SoW; good ST HS-first + Cleanse; SoR 16.89s (`00:11.00→00:27.89`) |
| **F24** Ala'ro | **`00:04.37` SoW** | 0 Pot (missed 2× windows) | F | 4.37s idle, combat SoW, `00:07.09` first hit, SoR 18.49s (`00:16.11→00:34.60`) |
| **F27** Stillwind | `00:02.08` Judge | 0 Pot (Stoneform 22.05s) | D+ | Twisted SoR 1.17s pre-Judge #3 (`00:16.91→00:18.08`), camped 12.51s |
| **F30** Gloomlurker | **`00:01.29` Charger!** | 0 Beast Slaying · 0 Spellblast | F | Mounted at `00:01.29` (`00:04.33` hit, HS under SoW!), SoR 1.84s pre-Judge #3 |
| **F36** Gharalis | `00:01.20` Judge | 0 Pot · **0 Rune of the Dawn** | D | **0 opener Exorcism** (waited `00:55.54`!), Cons pre-HS, SoR 9.47s |
| **F41** Kathris | `00:01.50` Judge | 0 Pot · **0 Rune of the Dawn** | C- | Exo+Cons before SoC (`00:04.89`, wasted opening swings on SoW); SoR 11.96s |
| **F43** Council | `00:02.51` Judge | 0 Spellblast · 0 AoE trinkets | C | Clean Mave target & Cons-first; 2.51s late; SoR 8.28s ate Judge #3 |
| **F44** Nythus | `00:00.30` **SoW** | 0 Spellblast (HealPot `01:28.41`) | C- | Missed pre-SoW; Cons pre-HS; SoR 13.23s (`00:13.07→00:26.30`) → JoR |
| **F46** Wild King | **`00:00.49`** Judge | 0 Spellblast · **bare Abysswalker** | C+ | Best pull reaction, ruined by 0% Crusader, Cons pre-HS, SoR 11.01s |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Elixirs** | 100% Supreme Power, Mongoose, G.Str, Firewater | Add **Greater Arcane Elixir** (`sp=17539`, +35 SP), **R.O.I.D.S.** (`sp=10667`)/Scorpok (`sp=10669`), **Mageblood** (`sp=1250948`), **Phalanx** (`sp=1250920`), **Rumsey Rum** (`sp=25804`) |
| **Weapon & Imbues** | Post-nerf Shadow Oil (`sp=3594`, 3.6 DPS!); bare F46 hammer | **Crusader** (`ench=1900`) on Abysswalker + **Elemental Sharpening Stone** (`item=18262`/`ench=2506`, ST, works on 2H Maces & stacks w/ WF) or **Wizard Oil** (`item=20750`/`ench=2627`, AoE) |
| **Food & Pots** | +20 Str (`sp=1248422`), 0 Chili, 3× ManaPot, 1× HealPot | **+28 SP Well Fed** (`sp=1249520`) + stackable **Dragonbreath Chili** (`sp=15851`); **2× Major Spellblasting** (`sp=1251932`) + **Dark/Demonic Runes** (`item=20520`/`item=12662`) + F7/F30 slaying pre-pots |
| **Explosives** | 0 explosives across all 38 fights | **SAF-T Clever Dynamite** (`sp=1269282`) / **Holy Hand Grenade** (`sp=1317268`, 0 Eng needed!) + **Sapper** (`sp=13241`); never stun bombs (`EV-0088`) |
| **Swap Trinkets** | Wyrmthalak (`item=22321`) + Maelstrom (`item=19289`, 10.6 DPS) | Keep Wyrmthalak + Libram of Law (`item=272435`); swap Maelstrom → staggered **Breadth** (`item=13965`), **ACA** (`item=272437`), **Vilebranch Icon** (`item=270276`), **Rune of the Dawn** (`item=19812`, F36/F41), **Chained Essence** (`item=10455`) + **Smokey's Lighter** (`item=13171`, F1/F43) |
| **Enchants** | 4 blank slots (Head/Neck/Legs/Hands) + bare F46 hammer | Head/Legs **Rapidity** (`ench=2543`), Neck **+6 SP** (`ench=8218`), Hands **Holy Power** (`ench=7646`)/+15 Str/+1% Haste, Wrist **+16 SP** (`ench=7665`), Back **+5 Agi** (`ench=7667`), Feet **+7 Agi/+6 SP** |
| **Talents** | 12/8/31 (**5/5 Deflection**, 0/5 Benediction, 1/2 Turn Evil) | Move 5/5 Deflection → **5/5 Benediction** (`sp=20101`), Turn Evil → **Vindication/Unyielding Faith**; at >=60 Hit Rating test **14/6/31** (2/2 Reverence `sp=1310899`) |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (463.8 DPS · -122.7 vs. Claude · 8 Zero-DPS Pulls)</summary>

36.5% GCD eff (285/782), 724.40s raw / 821.39s true dead gaps, 62 Consecrations (3.17/min, -47% vs bosses), 21 trash SoW casts, 0 Exorcism, 0 Holy Wrath, 2 self Holy Lights.

| Fight | Trash Pull | Dur | DPS | Active | 1st Cast | Cons / SoW | Forensic Cause |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | 295.7 | 94.8% | 1.92s | 4 / 1 | Only 4 Cons; wasted SoW at `00:48.35` (6s TTD) |
| **F4** | Druid of the Claw | 115.9s | 484.0 | 78.1% | 2.29s | 5 / 3 | 1 Cons every 23.2s + 3 SoW casts (`00:35.9`, `00:53.2`, `01:43.3`) |
| **F5** | Druid of the Claw | 25.7s | **0.0** | 0% | — | 0 / 0 | 100% AFK (25.70s) |
| **F6** | Druid of the Claw | 71.4s | 569.7 | 79.3% | 3.29s | 6 / 1 | 3.29s late opener (SoW first) |
| **F10** | Huntress | 3.2s | **0.0** | 0% | 1.06s | 0 / 0 | Cast SoC `00:01.06`, 0 dmg |
| **F11** | Blackthorne Sentinel | 39.4s | 658.6 | 78.5% | **5.44s** | 2 / 1 | 5.44s late; wasted SoW `00:33.34` (6s left) |
| **F12** | Druid of the Claw | 38.9s | 626.1 | 88.6% | 0.95s | 2 / 2 | Only 2 Cons; 2 SoW (`00:00.95`, `00:31.24`) |
| **F13** | Druid of the Claw | 56.8s | 666.7 | 74.8% | 1.37s | 4 / 1 | 39.4s dead gaps |
| **F15** | Starsong / Sendariel | 11.7s | **0.0** | 0% | 9.98s | 0 / 0 | Only cancelled **Summon Charger (`00:09.98`)** |
| **F16** | Starsong / Sendariel | 17.1s | 425.8 | 75.9% | 0.61s | **0** / 1 | Zero Consecration on multi-mob pack |
| **F17** | Blackthorne Sentinel | 28.9s | **0.0** | 0% | — | 0 / 0 | 100% AFK (28.86s) |
| **F18** | Ancient Protector | 30.4s | **0.0** | 0% | 15.28s | 0 / 0 | Cast **Summon Charger (`00:15.28→00:18.28`)** mid-pull! |
| **F19** | **Elder Frostsaber (DEATH)** | 83.8s | **201.8** | **25.3%** | **6.89s** | 3 / 1 | **Died `00:12.08`** (0 defensives) → Fire Res Aura `00:46.04` + self HL `00:47.98` |
| **F22** | Snow Giant | 159.4s | 447.5 | 64.0% | 2.72s | 9 / 3 | 112.7s dead gaps; 1 Cons every 17.7s; 3 SoW |
| **F23** | Stone Giant | 44.6s | 746.1 | 93.9% | 2.77s | 2 / 2 | Good active time; only 2 Cons |
| **F25** | Blackthorne Ranger | 34.5s | 634.0 | 71.1% | 3.32s | 3 / 2 | Wasted final GCD on SoW (`00:28.06`) |
| **F26** | Snow Giant | 16.7s | 609.1 | 75.3% | 3.77s | 1 / 0 | 3.77s late opener |
| **F28** | Starsong / Sendariel | 111.9s | 552.0 | 79.0% | **6.40s** | 7 / 0 | 6.40s late, 85.4s gaps, self **Holy Light (`01:00.18`)** |
| **F29** | Gloomlurker (trash) | 8.7s | **0.0** | 0% | — | 0 / 0 | 100% AFK (8.72s) |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0% | — | 0 / 0 | 100% AFK (5.43s) |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0% | 1.35s | 0 / 0 | Applied **Shadow Oil (`00:01.35`)** after 105.5s downtime |
| **F37** | Ancient Protector | 95.7s | 521.1 | 93.7% | 2.64s | 7 / 0 | 7 huge gaps (11.92s @ `00:07.51`, 10.54s @ `00:50.81`) |
| **F38** | Stone Giant | 26.2s | 457.4 | 68.0% | 1.58s | 1 / 2 | Double-cast SoW (`00:01.58`, `00:05.11`); only 1 Cons |
| **F39** | Druid of the Claw | 52.8s | 608.3 | 72.9% | 1.32s | 4 / 0 | 10.26s gap (`00:20.33→00:30.59`) + 5.73s (`00:32.08`) |
| **F40** | Druid of the Claw | 33.9s | 769.8 | 66.4% | **7.40s** | 2 / 1 | 7.40s late opener (SoW) + 5.08s gap |

</details>

<details>
<summary>Boss GCD Cadence, Cooldown Drift & Dead-Gap Audit (All 13 Bosses)</summary>

Ret is CD-gated (even #1 He Il fills 61.4% and #1 Crimm Md 56.2% of 1.5s GCDs): Judge 8.0s off-GCD, Consecration 8.0s, Holy Strike 10.0s, instant HoW 6.0s (1.0s GCD w/ 5/5 Champion of the Light), Exorcism 15.0s, Holy Wrath 60.0s (2.0s cast, swing reset). True gaps exclude SoC (`sp=20424`) melee procs (1,053.99s raw / 1,139.49s true).

| Fight | GCD Eff | Pre / True >2.5s | Judge (8s) | HS (10s) | Cons (8s) | HoW/Exo/HW | Key Gap & Utility Receipt |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | 51.5% (40/78) | 56.9 / 62.2s | 15 (8.05s) | 11 (10.5s) | 14 (94.7%) | 4 / 0 / 0 | Structural CD waits inflated by 5.67/m twist & 0 bombs |
| **F7** | 50.9% (25/49) | 32.5 / 34.8s | 9 (8.02s) | 7 (10.3s) | 9 (91.7%) | 2 / 0 / 0 | 6.23s (`00:28.16`), 5.49s (`00:52.16`) avoidable twist gaps |
| **F9** | 52.3% (52/100) | 87.8 / 92.8s | 18 (8.64s) | 14 (11.0s) | 13 (69.7%) | 7 / 0 / 0 | 5.25s, 5.10s, 4.96s swap/mana; Restore Mana `02:09.29` |
| **F14** | 50.6% (50/99) | 70.7 / 83.5s | 19 (8.01s) | 14 (10.5s) | 18 (94.7%) | 4 / 0 / 0 | 6.15s (`00:27.40`), 5.34s Storm Leap movement |
| **F20** | 53.3% (34/64) | 41.5 / 46.0s | 12 (8.09s) | 9 (10.7s) | 10 (78.5%) | 3 / 0 / 0 | 6.79s (`01:07.66`) Collapsing Star; 1× Lunar Mark Cleanse |
| **F24** | 38.8% (58/149) | 143.6 / 156.6s | 22 (10.2s) | 17 (13.0s) | 11 (39.3%) | 8 / 0 / 0 | **18.74s (`01:29.81`)**, 11.23s Beam, 9.21s post-BoW on Claude |
| **F27** | 45.8% (40/87) | 74.6 / 77.9s | 16 (8.45s) | 12 (11.3s) | 15 (89.9%) | 4 / 0 / 0 | 9× Freezing Trap (8.32s @ `01:00.37`, 6.56s, 6.24s); Stoneform |
| **F30** | 51.1% (42/82) | 71.2 / 75.9s | 15 (8.02s) | 12 (10.7s) | 14 (90.9%) | 5 / 0 / 0 | **Canc. Charger (`00:01.29`→`00:04.33`)**; 13.6 Cons hits/cast |
| **F36** | 50.2% (30/60) | 40.3 / 44.9s | 10 (8.26s) | 8 (10.4s) | 10 (89.2%) | 2 / **2** / 0 | **11.17s tail (`01:18.54`, 8s Piercing Wail)**; 1st Exo `00:55.54` |
| **F41** | 49.3% (44/89) | 76.8 / 76.9s | 14 (9.63s) | 10 (13.4s) | **9 (53.8%)** | 8 / **7** / 2 | **37.96s Exo drought (`00:53.10`)**; canc. Holy Wrath (`00:44.22`) |
| **F43** | 49.4% (83/168) | 113.6 / 132.6s | 31 (8.08s) | 23 (10.8s) | 27 (85.7%) | 7 / 0 / 0 | 7.69s (`01:24.48`); LoH `03:43.31` + Restore Mana `03:44.90` |
| **F44** | 48.6% (72/148) | 126.2 / 134.5s | 27 (8.29s) | 21 (10.6s) | 24 (86.3%) | 6 / 0 / 0 | 7.76s Breath; HealPot (`01:28.41`), mid-boss BoK (`02:47.50`) |
| **F46** | 51.8% (76/147) | 118.4 / 121.0s | 27 (8.32s) | 21 (10.6s) | 23 (83.6%) | 9 / 0 / 0 | 8.42s Convoke (`01:08.78`); Restore Mana `03:23.91`; bare hammer |

</details>

<details>
<summary>Unsealed Wrath Seal-Twisting & Patch 1.60.1 Conviction Proof + Mirror Diff vs. Claude Pal</summary>

Per Patch 1.60.1 (forever-bugs #643), JoR (`sp=20286`) & HoW (`sp=24239`) fail to receive +6% Conviction (`sp=20117`) crit, while JoC (`sp=20966`) gets full crit—proven live in both Paladins' logs!

| Twist Metric | Shakin (F1/F43/F46/ALL) | Claude (F1/F43/F46/ALL) | #1 He Il (F1) | #1 Hamburglar (F43) | #1 Crimm Md (F46) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **SoC / SoR Uptime** | 51/48 · 49/50 · 51/49 · **47/40%** | 63/34 · 68/27 · 67/32 · **59/26%** | **80 / 20%** | **81 / 19%** | **68 / 30%** |
| **Avg SoR Dwell** | **11.1 / 11.5 / 12.0s (11.62s avg)** | 4.9 / 5.6 / 5.4s | **2.66s (1 swing)** | **3.09s (1 swing)** | **4.26s (~1 swing)** |
| **Seal Casts/min** | 5.67 / 5.24 / 5.18 | 8.24 / 6.67 / 7.36 | **8.37/m** | **7.27/m** | **8.03/m** |
| **EoC : EoR Ratio** | 16:14 / 32:31 / 29:27 (**1.16:1**) | — | **~3:1 (76.9%)** | **~3:1 (75.4%)** | **~2.5:1 (69.5%)** |
| **JoC / JoR (Crit%)** | 173 (16.2%) / 128 (13.3%) = **57.5%** | 228 (22.4%) / 80 (10.0%) = **74.0%** | **12/2 (85.7%)** | **34/0 (100%)** | **15/7 (68.2%)** |

#### Same-Raid Mirror Diff: Shakin Bacøn (ilvl 64–65) vs. Claude Pal (ilvl 61)

| Metric | Shakin (12/8/31) | Claude (12/8/31) | Delta | Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **All 13 Bosses DPS** | 735.1 (1.46M) | 661.9 (1.31M) | +73.2 | Purely Claude dying on F44 (184.0) & F24 (439.7) |
| **Clean 11 Bosses (excl. F24/F44)** | 757.0 (78.2 parse) | **763.6 (78.9 parse)** | **-6.6** | ilvl 61 Claude beat ilvl 64–65 Shakin when alive! |
| **Clean ST (F1 / F7 / F27 / F46)** | 929 / 685 / 663 / 786 | **1,063 / 864 / 814 / 872** | **-134/-179/-151/-86** | Claude swept every clean ST check |
| **ALL Trash (25 Pulls)** | 463.8 (543.7k) | **586.5 (687.6k)** | **-122.7 (-144k)** | 8 AFK pulls + 3.17/m Consecration blowout |
| **Full-Raid Combined DMG** | 1,998,886 | 1,997,849 | +1,037 (+0.05%) | Dead even despite +3–4 ilvl & living F44 |
| **SoC DMG / WF Hits / Crit** | 285.4k / 198 / 17.0% | **360.5k / 242 / 23.3%** | **-75k / -44 / -6.3%** | Faster twist + -3% Haste enchants + crit gear |
| **SP Prep (GAE / Pots / Food)** | 0/13 / 0 / +20 Str | **13/13 / 9 / +28 SP** | **-35 SP / -9 / -28** | Pure raid-prep gap (Claude also ran Phalanx + Rum) |

</details>

<details>
<summary>Death Forensics — F19 Elder Frostsaber (00:12.08) & 56-Minute Buff Snowball</summary>

Entered 6.89s late (`00:06.89` SoC, `00:09.02` Cons) and stood in front of Elder Frostsaber (0 incoming heals in 20s window):

| Time | Source | Ability | Damage | HP Left (6,726 Max) | Forensic Cause |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `00:09.74` | Elder Frostsaber | **Cleave** (`sp=19632`) | 1,572 | 5,154 (76.6%) | Stood in frontal Cleave arc |
| `00:11.13` | Huntress (×2) | Glaive (`sp=1289449`) | 593 + 600 | 3,961 (58.9%) | Bouncing Glaives while still in front |
| `00:11.23` | Huntress | Glaive (`sp=1289449`) | 508 | 3,453 (51.3%) | **0.84s window — DS, LoH, Stoneform, Pot ALL ready!** |
| `00:12.06` | Frostsaber (Thrash `sp=3391`) | **Melee (×2)** | 2,634 + 819 (312 ovk) | **0 (DEAD `00:12.08`)** | Ate frontal Thrash burst; dead 35.53s |

**Snowball:** Rezzed → toggled Fire Resistance Aura (`00:46.04`) on Frost trash → hard-cast 2.5s self Holy Light (`00:47.98`) → skipped rebuffs, playing **8 straight bosses (F20–F44, 56m)** without Arcane Brilliance and **4 bosses (F20–F30)** without Fortitude/Spirit.

</details>

<details>
<summary>Talent Tree & Enchant Audit vs. Live #1 Meta (12/8/31 & 14/6/31)</summary>

| Talent Node | Shakin (12/8/31) | #1 He Il (14/6/31) | #1 Hamburglar | #1 Crimm Md | Forever Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Benediction** (`sp=20101`) | **0/5** | **5/5** | **5/5** | **5/5** | Mandatory -10% mana on all instant casts |
| **Deflection** (`sp=20060`) | **5/5** | 0/5 | 1/5 | 0/5 | Wasted tank Parry behind bosses |
| **Turn Evil** (`sp=1328370`) | **1/2** | 0/2 | 0/2 | 0/2 | 0 casts; move to Vindication (`sp=9452`) / Unyielding Faith (`sp=9453`) |
| **Precision** (`sp=20189`) | 3/3 | 1/3 (2/2 Rev) | 3/3 | 3/3 | Dwarf +1% Hit lets you drop to 14/6/31 (2/2 Reverence) at ≥60 Hit |

| Slot & Item | Current Enchant | #1 Forever Standard | Missing Value |
| :--- | :--- | :--- | :--- |
| **Head / Legs** (Empty Vessel / Predatory) | **NONE** | **Arcanum of Rapidity** (`ench=2543`, +1% All Haste each) | -2% melee/WF/SoC & spell GCD haste |
| **Neck / Hands** (Seed / Huntmaster's) | **NONE** | **+6 SP** (`ench=8218`) / **Holy Power** (`ench=7646`, +20 Holy) or +15 Str / +1% Haste | 2 blank BiS slots all raid |
| **Weapon F46** (Abysswalker, ilvl 70) | **Shadow Oil ONLY** | **Crusader** (`ench=1900`) + **Elem Sharp** (`ench=2506`) / **Wizard Oil** (`ench=2627`) | 0.00% Holy Strength (+242 AP lost!) |
| **Wrist / Back / Feet** | +9 Str / +3 Agi / +5 Agi | **+16 SP** (`ench=7665`) / **+5 Agi** (`ench=7667`) / **+7 Agi** (`ench=1887`) or +6 SP | Cheap outdated enchants on all 3 slots |

</details>
