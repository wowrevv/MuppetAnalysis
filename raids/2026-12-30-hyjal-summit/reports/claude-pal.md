# Claude Pal — Retribution Paladin Hyjal Summit Review

**Verdict:** You have genuine **95–97 single-target hands**, posting **Raid #1 DPS on Decay (97)** and out-damaging +3 ilvl mirror Shakin Bacøn by **+67,556** across four clean kills (F1, F7, F27, F46) while landing **11 clutch Cleanses** and bringing Elixir of Holy Power that even #1 logs missed. Finishing **-73.2 DPS (-144,892 dmg) behind Shakin at 661.9 Boss DPS (70.1 avg)** came strictly from four self-inflicted leaks: two deaths with Divine Shield saved for trash, 0/13 opener Spellblasting pots plus 7/13 backwards `HS → SoC` openers, three minutes tunneling Barkskinned Elder Sendariel on Council (26 parse), and 61 missed Consecrations plus five straight bosses without Arcane Brilliance.

## Priority Fixes

1. **Bind `/cancelaura Divine Shield` and press it on bosses instead of trash (+155k+ Boss Dmg / +7+ Avg Parse):** **Proof:** Your only 2 Divine Shields (`sp=1020`) went to trash (F25 `00:15.56`, F28 `00:52.77`), while you died on F24 (`00:59.38`, 3× Lunar Rage `sp=1306811`—pressed Cons at `00:59.09` @ 1,385 HP w/ DS, LoH, and Pot ready) and F44 (`00:40.68`, 7 ticks Crushing Brambles `sp=1271000` over 9.00s—froze 4.80s post-`00:35.88` Cons w/ DS off CD 33m15s, LoH `sp=10310`, and 450-absorb Damage Sigmoid `sp=1291097` vs. 326 overkill). **Fix:** Double-tap `/cancelaura Divine Shield` (1–2s like #1 Hamburglar's 1.9s cancel, bypassing Forever's -50% dmg debuff) or pop off-GCD Sigmoid on lethal bursts (F24 Tick 2, F44 Tick 2) and F36 Piercing Wail (`01:20.03`).
2. **Fix opener order (`Judge → SoC → HS → Cons`), pre-cast SotC, and pull on time (+30–80 Boss DPS):** **Proof:** 7/13 pulls pressed Holy Strike before SoC (F1/F9/F30/F36/F41/F43/F44), delaying Swing #1 Echo + 1st SoC proc to 8.11–8.37s (vs. 2.80–3.47s when SoC came first); 3 pulls forgot pre-pull SotC (`sp=20308`: F24 7.87s Judge/11.09s Cons, F30 2 wasted GCDs, F36 10.22s late Exo vs. 0.63s F41); and F43 sat idle 6.35s (10.37s 1st Cons). **Fix:** Pre-cast SotC pre-pull, fire off-GCD Judgement (`sp=20271`) at 10 yd → swap SoC (`sp=20920`) before Swing #1 & HS (`sp=10333`) → Cons (`sp=20924`), and open with 30-yd Exorcism (`sp=10314`) on both Undead bosses (F36/F41).
3. **Pop Major Spellblasting Potion at `00:02–00:05` and pre-pot Elemental Purging on F7 (+25–45 Boss DPS):** **Proof:** You logged 0/13 opener pots (9/20 windows total, 11 missed, 49.40s clipped via late execute pots on F1 `01:34.30`, F7 `00:56.50`, F27 `01:54.47`, F44 `00:25.93`, and F46 `02:05.20`), skipped pots on F9/F20/F24/F41, and locked out Pot #2 on F14/F30/F43/F46. **Fix:** Drink Pot #1 (`sp=1251932`) alongside Judge #1 (`00:02–00:05`) to unlock Pot #2 at `02:05` on every >2:00 fight, and pre-pot 5m Elemental Purging (`sp=1252558`, +105 SP vs. Elementals) at `-1:45` before F7 (or Beast Slaying `sp=1252559` +180 AP on Beasts).
4. **Swap off Barkskinned Elder Sendariel on F43 Council (26 parse → +165–300 DPS):** **Proof:** You put 48 targeted casts (`01:02.33–04:07.91`, 73% of fight) into Sendariel's 12× Barkskin (`sp=1289128`, every 20.6s), cutting Melee (363.8), JoC (496.4), SoC (705.7), and HoW (713.5) by 26–49% vs. Shakin (-41,375 dmg) while logging 931 Consecration ticks (227.7 DPS) vs. #1 Hamburglar's 4,972 (995.8 DPS) in your exact Destiny sword. **Fix:** Pivot onto unshielded councilors (Mave/Starsong/Baelin) whenever Barkskin lands and stand dead-center on all 7 Force of Nature (`sp=1281765`) Treant waves for Consecration.
5. **Eliminate Consecration drift (61 missed casts) and 1.0s-GCD HoW gaps (+35–90 ST / +250–700 AoE DPS):** **Proof:** Boss Consecration (`sp=20924`, crits 150% in Forever = 9.3% of ST DPS & 26–42% of cleave) hit only 73.1% efficiency (166/227, 5.66 alive CPM vs. #1s' 84.6–88.8% and Shakin's 83.6–94.7%), drifting +1.7–3.3s at Cons #2 (F14 5.42→16.61s, F46 5.75→17.02s) and crashing on F9 (64.3%), F41 (47.8%), and F24 (43.6%); instant 1.0s-GCD HoW (`sp=24239`) drifted 13.76s on F46 (6/8 vs. Shakin's 9). **Fix:** Press Consecration strictly every 8.0s and fire 1.0s-GCD HoW strictly every 6.0s below 20% HP.
6. **Trim Seal of Righteousness windows to 1 swing (<3.5s) and honor `$judgement_outlasts_the_swap` (+20–40 ST DPS):** **Proof:** 38/85 boss `SoR → SoC` swaps (44.7%) lingered >5.0s (8.93s F1, 10.63s F9, 9.51s F14), and F41 Judged at `00:17.76` (0.19s before SoC `00:17.95`); because live Patch 1.60.1 Conviction (`sp=20117`, +6% crit) is bugged on ranged-table JoR (`sp=20286`), your boss JoR critted 8.9% vs. JoC's 17.0% (24.2% JoR leak vs. #1s' 0–14.3%). **Fix:** Pool 3 Echoes (~10.5s SoC), flip to SoR (`sp=20293`) ONLY when Judgement won't come ready mid-swap, detonate 1 swing, and flip straight back to SoC.
7. **Bring mandatory Hyjal swaps (Rune of the Dawn, Chained Essence, Smokey's Lighter, Wizard Oil, Libram of Law) (+30–85 Boss DPS):** **Proof:** You made 0 gear swaps all night—leaving Adaptive Combat Assistant (`item=272437`, strong ST w/ +11 Exp) glued on during Undead F36/F41 (70–80% Top-20 swap Rune of the Dawn `item=19812`, +46 SP) and AoE F1/F43 (missing Chained Essence `item=10455` 84–91 DPS, Smokey's Lighter `item=13171` 5/20 Council, Wizard Oil `item=20750`, and Libram of Law `item=272435`), while running 5pc Soulforge (1 shy of 6pc +23 SP). **Fix:** Keep Elemental Sharpening Stone (`ench=2506`, never post-nerf 3.6 DPS Shadow Oil `sp=350026`) + Adaptive Combat Assistant for ST, swap Rune of the Dawn on F36/F41, and equip AoE kit + Wizard Oil on F1/F43.
8. **Add free stacking Dragonbreath Chili, R.O.I.D.S., and boss-safe explosives (+20–50 Boss DPS):** **Proof:** You ran 0/13 Dragonbreath Chili (`sp=15851`, stacks ON TOP of Well Fed `sp=1249520` for free procs + Vengeance crits, 12.9 DPS on #1 Bandalar even post-nerf), 0/13 R.O.I.D.S. (`sp=10667`, +25 Str = 60 EP), only 2 Sappers (`sp=13241`), and 0 Dynamite/Holy Hand Grenade/Runes. **Fix:** Eat Well Fed first + Chili (`sp=15852`) second, add R.O.I.D.S., optionally upgrade Grizzly+Agi+Firewater → Mongoose (`sp=17538`) + Juju Power (`sp=16323`) + Juju Might (`sp=16329`) + Minor Force (`sp=1245249`) for +5 Str/+5 AP/+1 Dmg, and throw SAF-T Clever Dynamite (`sp=1269282`) / Holy Hand Grenade (`sp=1317268`) every 1m (never 0-dmg stun bombs).
9. **Fix F41 Soul Tether blackouts (31.2s), F36 tail idle/parries, and post-death buff debt (+35–60 DPS on F27–F46):** **Proof:** F41 had 3 downtime gaps (10.37s, 7.41s, 13.38s → 78.6% active vs. Shakin's 96.3%) and only 4 Windfury hits; F36 quit at `01:16.39` (13.32s tail + 8.01s unbubbled Piercing Wail `sp=1287735`, 13.6% Melee / 25% SoC / 36.4% Cons miss, 4 WF hits); and post-F24 death you fought 125.3s bare (spending 2 GCDs re-buffing Might instead of off-GCD elixirs) then ran **5 straight bosses (F27–F43) with 0% Arcane Brilliance** (gutting 60% Int→SP via Champion of the Light), 2 without Fort, and F46 without GotW. **Fix:** Hug Mass Totems + rear arc (-13.1% frontal parry tax), hit Fragmented Souls during Soul Tether, bubble-cancel Piercing Wail, and enforce a strict post-rez elixir/AB buff check.
10. **Clean up trash engagement (4 skipped pulls, F22 95.1s gaps) and finish P1 gear upgrades (+150–250 Trash DPS):** **Proof:** You skipped 4 pulls (F15/F29/F33/F35 = 30.85s), arrived 4.5–20.3s late on 6 pulls (F3 20.33s/112.2 DPS, F37 10.42s), quit 10.35s early on F19, logged 95.1s of gaps on F22 (22.09s max), threw 0 trash Sappers, and wore bare Soulforge Spaulders + ilvl 57 Destiny. **Fix:** Stay mounted with tanks, drop Consecration + Sapper/Dynamite on 5+ mob packs, enchant shoulders with Nature Mantle (`ench=2486`, +5 NR), chase Drazhuul/Wyr'raendor/Hexcalibur/Abysswalker + Gloves Holy Power (`ench=7646`)/Superior Str (`ench=2563`), and swap 1/2 Unyielding Faith → 1/3 Vindication (or 14/6/31 w/ 2/2 Reverence `sp=1310899` at ≥7% Hit).

## What You Nailed

- **Legitimate 95–97 ST Ceiling (Raid #1 on F7):** Posted 97 Decay (863.7 DPS, Raid #1), 96 Bandalar (1,063.0), 96 Priestess (816.6), 95 Stillwind (813.8), and 94 Wild King (872.3)—out-damaging +3 ilvl mirror Shakin by **+67,556 dmg** across F1/F7/F27/F46.
- **Elite Judgement & Holy Strike Cadence (0 Cancels):** Maintained 91.2% Judgement efficiency (207/227, +0.00s median drift on 10/13 bosses), 89.1% Holy Strike (163/183), 0.57s/0.63s pull reflexes on F46/F41, and 0 cancelled casts.
- **Disciplined 3-Echo SoC Pooling & Smart Weapon Imbue:** Averaged 10.33s median in SoC (243 procs / 360.5k vs. Shakin's 169 / 285.4k) and stayed on Elemental Sharpening Stone over Shakin's post-nerf 3.6 DPS Shadow Oil trap.
- **Top-Tier Hybrid Prep & Team Utility:** Brought full SP/melee elixirs including Elixir of Holy Power (`sp=1310077`, +40 Holy SP—beating 0/3 #1 logs), near-flawless P1 enchants, 11 clutch Cleanses (4 Mistrot, 4 Insect Swarm, 3 Malignancy), and 3 HoJ stuns.

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | **1,063.0** | 96 | 1,461.9 | 98.2% | 15/15 Judg, 12/12 HS, +134.4 vs Shakin; HS pre-SoC; pot clipped -7.8s |
| **F7** | Ancient of Decay | 1:13.7 | **863.7** | 97 | 1,144.9 | 95.6% | **Raid #1 DPS** (+178.7 vs Shakin); best opener; pot clipped -12.8s |
| **F9** | Time-Lost Battalion | 2:29.3 | **668.1** | 88 | 1,003.6 | 97.4% | Cons dropped to 64.3% (12/19); 0 pots/Sappers; 10.63s SoR camp |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | **833.4** | 93 | 1,098.5 | 98.1% | 19/19 Judg, 15/15 HS; late `00:18.89` pot killed Pot #2; Cons 79% |
| **F20** | Priestess of the Eclipse | 1:35.7 | **816.6** | 96 | 1,082.9 | 95.7% | 12/12 Judg, 36% melee crit; 0 pots; 16.01s opener SoC camp |
| **F24** | Restoration of Ala'ro | 3:44.1 | **439.7** | 40 | 955.0 | 65.8% | F-opener (7.87s Judge); died `00:59.38` bubble ready; 0 post-rez elixirs |
| **F27** | Tracker Stillwind | 2:10.9 | **813.8** | 95 | 1,077.4 | 97.4% | +151.1 vs Shakin w/ 0 AB & 0 Fort; pot held to `01:54.47` (-13.6s) |
| **F30** | Old Gloomlurker | 2:03.2 | **774.2** | 87 | 1,309.8 | 96.4% | Still 0 AB/Fort; forgot pre-pull SotC + HS pre-SoC; late `00:23.15` pot |
| **F36** | Gharalis the Abyssal | 1:29.7 | **563.2** | 49 | 1,056.7 | 84.9% | Stopped `01:16.39` (8s unbubbled Wail); 13.6% melee/25% SoC miss; no Dawn |
| **F41** | Kathris the Haunted | 2:13.8 | **532.7** | 47 | 1,218.5 | 78.6% | 31.2s Soul Tether blackouts; Cons 47.8%; 0 pots; no Dawn; 4 WF hits |
| **F43** | Council of Thorns | 4:11.9 | **659.3** | 26 | 2,355.2* | 97.0% | 48 casts into Sendariel Barkskin; 6.35s late; 931 vs 4,972 Cons ticks |
| **F44** | Nythus the Dreambound | 3:42.2 | **184.0** | 3 | 1,296.0 | 17.1% | Died `00:40.68` (7 Bramble ticks) w/ DS, LoH & 450-absorb Sigmoid ready |
| **F46** | The Wild King | 3:40.1 | **872.3** | 94 | 1,126.6 | 99.2% | Best 0.57s pull (+86.1 vs Shakin), 3 Cleanses; pot held to `02:05.20` |
| **BOSS** | **All 13 Bosses** | **33:00** | **661.9** | **70.1** | — | **87.7%** | **1.31M dmg, 2 deaths (225.1s), 61 missed Cons, 0/13 pull pots, 0 AB (5×)** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **586.5** | — | — | **77.2%** | **4 skipped pulls (30.9s), F3 20.3s AFK, F22 95.1s gaps, 0 Sappers** |

*\*#1 Council Hamburglar (2,355.2 DPS) includes 442.5 DPS pre-nerf SP-scaling Chili; ex-Chili he still logged 1,912.7 DPS in ilvl 57 Destiny.*

## Opener & Prep Checklist

**Sim APL Opener (`default.apl.siml`, 12/8/31 Unsealed Wrath):** `-1:45` Pre-pot Elemental Purging on F7 (`sp=1252558`, +105 SP 5m) → -5s pre-cast Seal of the Crusader (`sp=20308`) → 0.5s (10 yd, or 30-yd Exorcism on F36/F41) off-GCD Judgement (`sp=20271`) + Major Spellblasting Potion (`sp=1251932`) + GCD 1 Seal of Command (`sp=20920`, BEFORE Swing #1 & HS!) → 2.0s Holy Strike (`sp=10333`) → 3.5s Consecration (`sp=20924`) → 8.5s off-GCD Judgement #2 (under SoC!) → ~10.5s (3 Echoes & `$judgement_outlasts_the_swap`) swap SoR (`sp=20293`) for 1 swing → back to SoC before Judge #3.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **F1** Bandalar | `00:02.05` Judge+HS | 0 pull pot (`01:34.30` -7.8s) · Sapper 43.94 | B- | HS before SoC (3.54s, 1st proc 8.11s); Cons #2 +2.00s drift |
| **F7** Decay | `00:01.27` Sig→1.67 J+SoC | Sig 1.27s · 0 pull pot (`00:56.50` -12.8s) | B+ | Best rotational opener (SoC pre-HS, 2.80s proc); docked for late pot/no Purging |
| **F9** Battalion | `00:02.34` Judge+HS | 0 pots · 0 Sig · 0 Sappers | C+ | 2.34s late; HS pre-SoC (8.37s proc); Cons #2 +1.72s drift; 0 CDs |
| **F14** Sylvestris | `00:02.07` Judge+Sig | Sig 2.07s · Pot `00:18.89` (killed Pot #2!) | B | Clean Judge→SoC→HS; Cons #2 +3.19s (5.42→16.61); late pot blocked Pot #2 |
| **F20** Priestess | `00:02.44` Judge+Sig | Sig 2.44s · 0 pots all fight | C+ | 2.44s late; camped SoC 16.01s (~4.5 swings, over-capping Echoes); Cons +2.00s |
| **F24** Ala'ro | `00:02.15` SoC (no SotC!) | Sig 7.87s · 0 pots all fight | F | Forgot pre-pull SotC (`SoC→SotC→SoC`), delaying Judge to 7.87s & Cons to 11.09s |
| **F27** Stillwind | `00:02.38` Judge→2.73 SoC | Sig 37.09s · 0 pull pot (`01:54.47` -13.6s) | B- | Clean Judge→SoC→HS (3.41s proc); Cons #2 +1.99s; 0 AB/Fort; threw away Pot #1 |
| **F30** Gloomlurker | `00:01.70` SoC (no SotC!) | Sig 4.22s · Pot `00:23.15` (blocked Pot #2) | D | Forgot SotC (2 wasted GCDs) AND HS before SoC (6.12s), pushing Cons to 8.81s |
| **F36** Gharalis | `00:01.60` SotC (no pre!) | 0 pull pot (`00:57.88`) · 0 Sig · no Dawn | D+ | Forgot SotC, skipped 30-yd pull Exo (10.22s!), HS pre-SoC, 16.37s SoC camp |
| **F41** Kathris | `00:00.63` Exo | Sig 1.77s · 0 pots · no Dawn | C+ | Elite 0.63s Exo pull, then HS pre-SoC (3.59s) + bugged JoR (17.76s vs 17.95s SoC) |
| **F43** Council | `00:06.35` Judge+HS+Sig | Sig 6.35s · Pot `00:27.26` (no Pot #2) | F | 6.35s sightseeing opener (10.37s 1st Cons!), HS pre-SoC, 1/2 pots |
| **F44** Nythus | `00:02.29` Judge+HS | Pot `00:25.93` (-15.2s death) · 0 Sig | C+ | 2.29s pull; HS pre-SoC (8.31s proc); Cons #2 +1.54s; died `00:40.68` |
| **F46** Wild King | `00:00.57` Judge+Sig | Sig 0.57s · 0 pull pot (`02:05.20`!) | B | Crispest 0.57s Judge→SoC→HS pull; +3.27s Cons #2 (17.02s); skipped pull pot |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask & Raid Buffs** | Supreme Power (`sp=17628`) 13/13 · 0% AB (F27–F43) · 0% GotW (F46) | Enforce post-death **Arcane Brilliance** (60% Int→SP!), Fort, & GotW checks; re-elixir off-GCD post-rez |
| **Weapon & Imbues** | Destiny (ilvl 57, Crusader `ench=1900`, Elem Stone `ench=2506`) | Keep **Elemental Sharpening Stone** on ST (NEVER post-nerf 3.6 DPS Shadow Oil `sp=350026`!); swap **Wizard Oil** (`item=20750`, +24 SP) on F1/F43; chase Drazhuul/Wyr'raendor/Hexcalibur/Abysswalker |
| **Food & Elixirs** | Well Fed (`sp=1249520`) + Greater Arcane + Holy Power (`sp=1310077`) + Mageblood + Grizzly + Greater Agi + Firewater + Phalanx + Rumsey | Elite base—add free stacking **Dragonbreath Chili** (`sp=15852`, after Well Fed) + **R.O.I.D.S.** (`sp=10667`, +25 Str); opt upgrade Grizzly/Agi/Firewater → **Mongoose** (`sp=17538`) + **Juju Power** (`sp=16323`) + **Juju Might** (`sp=16329`) + **Minor Force** (`sp=1245249`) |
| **Pots & Explosives** | 9/20 Spellblasting (0/13 openers) · 2 Sappers · 0 Dynamite/Runes | Pop **Spellblasting** (`sp=1251932`) at `00:02–00:05` + `02:05`, pre-pot **Elemental Purging** (`sp=1252558`) on F7, add **Dark/Demonic Runes**, **SAF-T Clever Dynamite** (`sp=1269282`) & **Holy Hand Grenade** (`sp=1317268`) |
| **Swap Trinkets & Relic** | Heart of Wyrmthalak + Adaptive Combat Assistant (`item=272437`) · Libram of Fervor · 5pc Soulforge | Swap **Rune of the Dawn** (`item=19812`, 70–80% Top-20) on F36/F41; **Chained Essence** (`item=10455`) + **Smokey's Lighter** (`item=13171`) + **Libram of Law** (`item=272435`) + 6pc Soulforge on F1/F43; opt Blackhand's Breadth (`item=13965`) / Vilebranch Icon (`item=270276`) |
| **Enchants** | Rapidity Head/Legs · Neck +6 SP · Chest +4 · Bracer +16 SP · Gloves +1% Haste · Boots +7 Agi · Cloak +5 Agi · **Bare Shoulders** | Add **Nature Mantle** (`ench=2486`, +5 NR) to shoulders; on future upgrades consider Gloves **Holy Power** (`ench=7646`, +20 Holy) or **Superior Str** (`ench=2563`) & Boots **+6 SP Kit** (`ench=8492`) for AoE (PoJ +15% ignores Speed) |
| **Talents** | 12/8/31 (1/2 Unyielding Faith) | Core tree matches 86.2% Top-20; move flex point → **1/3 Vindication** (`sp=9452`) or 1/5 Deflection (`sp=20060`), and shift to **14/6/31** (2/2 Reverence `sp=1310899`) at ≥7% gear Hit (6% Dwarf) |

## Deep-Dive Forensic Receipts

<details>
<summary>Full 25-Pull Trash Audit (586.5 DPS · 77.2% Weighted Active · 633.7s in >2.5s Gaps)</summary>

0 Sappers or Dynamite across 25 packs (`19:32.42`, 687,584 dmg; Consecration #1 source at 164,452 = 23.9%), 4 zero-cast pulls (30.85s), 6 late openers (4.50–20.33s = 51.27s), and both raid Divine Shield casts spent on trash (F25, F28).

| Pull | Pack | Dur | DPS | Active | 1st Cast | >2.5s Gaps | Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | **112.2** | 60.5% | **20.33s** | 35.1s | AFK first 20.33s (`00:20.33` SoC); 6.1s gap (`00:23.30`) |
| **F4** | Druid of the Claw | 115.9s | 602.3 | 86.5% | 0.71s | 67.7s | 14.6s mid-pack gap (`00:48.87–01:03.48`) |
| **F5** | Druid of the Claw | 25.7s | 772.8 | 78.2% | 2.81s | 15.6s | 6.3s gap (`00:04.31`) |
| **F6** | Druid of the Claw | 71.4s | 724.2 | 94.0% | 2.03s | 43.7s | 8.0s gap (`00:43.21`) |
| **F10** | Huntress | 3.2s | 632.5 | 50.9% | 1.50s | 0.0s | 1 HoW snipe (`00:01.50`) |
| **F11** | Blackthorne Sentinel | 39.4s | 509.4 | 74.5% | **4.73s** | 27.2s | Late entry; 6.0s gap (`00:10.33`) |
| **F12** | Druid of the Claw | 38.9s | 657.3 | 92.5% | 0.36s | 16.0s | Clean HoJ (`sp=10308`) on Howling Matriarch (`00:31.61`) |
| **F13** | Druid of the Claw | 56.8s | 744.0 | 78.3% | 0.68s | 20.9s | 8.7s gap (`00:25.66`) |
| **F15** | Starsong / Elder | 11.7s | **0.0** | 0% | — | — | Zero participation (11.65s AFK) |
| **F16** | Starsong / Elder | 17.1s | 698.0 | 65.5% | 1.61s | 5.4s | 7.7s gap (`00:04.96`) |
| **F17** | Blackthorne Sentinel | 28.9s | 546.7 | 76.0% | **4.50s** | 19.4s | Late entry; 5.9s gap (`00:06.58`) |
| **F18** | Ancient Protector | 30.4s | 632.1 | 69.6% | **6.60s** | 16.9s | Late entry; 5.6s gap (`00:10.78`) |
| **F19** | Elder Frostsaber | 83.8s | **857.1** | 81.3% | 2.55s | 47.6s | Strong DPS, then quit **10.35s early** |
| **F22** | Snow Giant | 159.4s | **447.8** | 60.1% | 1.09s | **95.1s** | Worst pull: 9.76s (`00:52.97`), 15.27s (`01:51.38`), **22.09s (`02:11.06`)** |
| **F23** | Stone Giant | 44.6s | 804.5 | 93.1% | 2.97s | 26.2s | Clean sustain |
| **F25** | Blackthorne Ranger | 34.5s | 529.9 | 75.3% | 0.24s | 16.0s | **Divine Shield #1 (`00:15.56`)** — 1 pull after dying on F24 w/ it ready! |
| **F26** | Snow Giant | 16.7s | 416.4 | 52.5% | 0.47s | 10.6s | 7.2s gap (`00:00.47`) |
| **F28** | Starsong / Elder | 111.9s | 603.4 | 83.3% | **4.69s** | 63.4s | 4× Mistrot tank Cleanses + **Divine Shield #2 (`00:52.77`)**; 4.69s late |
| **F29** | Gloomlurker (pack) | 8.7s | **0.0** | 0% | — | — | Zero participation (8.72s) |
| **F33** | Underdusk Frenzy | 5.4s | **0.0** | 0% | — | — | Zero participation (5.43s) |
| **F35** | Underdusk Frenzy | 5.1s | **0.0** | 0% | — | — | Zero participation (5.05s) |
| **F37** | Ancient Protector | 95.7s | 542.9 | 85.8% | **10.42s** | 50.4s | 10.42s AFK opener; 8.6s gap (`00:51.59`) |
| **F38** | Stone Giant | 26.2s | 442.7 | 89.9% | 0.51s | 11.1s | 5.9s gap (`00:04.31`) |
| **F39** | Druid of the Claw | 52.8s | 757.3 | 94.7% | 2.18s | 29.4s | Clean; 8.0s gap (`00:18.19`) |
| **F40** | Druid of the Claw | 33.9s | 814.9 | 89.9% | 2.80s | 15.9s | Clean finish |

</details>

<details>
<summary>Boss Cooldown Drift, True Gaps (1,044.7s Total / 344.2s True >=6s) & Avoidance Audit</summary>

Retribution (12/8/31) is cooldown-gated (8s off-GCD Judge, 10s HS, 8s Cons, 6s 1.0s-GCD HoW, 15s Exo): 700.48s (67.1%) of raw >2.5s spacing is normal 2.5–6.0s CD-wait, while **225.11s (21.5%) is death downtime** (F24 39.67s, F44 185.43s) and **119.10s (11.4%) is true alive >=6.0s blackouts**. Zero cancelled begincasts (0/87). Avoidance stayed clean (4.3% boss melee avg) except frontal spikes on **F36** (13.6% Melee, 12.5% HS, 25% SoC, 36.4% Cons), **F9** (15% SoC), **F30** (10.5% SoC, 8.3% HS), **F41** (8.7% Melee, 10% SoC), and **F46** (9.5% HS). Windfury hit 96–167 DPS on clean bosses but collapsed to 4 hits on F36 (36.2 DPS) and F41 (15.6 DPS).

| Fight | Alive | Man / GCD | Judg (8s) | HS (10s) | Cons (8s · Up%) | HoW / Exo | Pot & True >=6.0s Gaps |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | 116.5s | 62 / 45 | 15/15 (+0.00s) | 12/12 (+0.00s) | 13/15 (88.8%) | 4/4 / — | Pot `01:34.30` (-7.8s); Sapper 43.94; 0 true gaps |
| **F7** | 73.7s | 38 / 27 | 9/10 (+0.00s) | 7/8 (+0.01s) | 9/10 (88.9%) | 2/3 / — | Pot `00:56.50` (-12.8s); 0 true gaps |
| **F9** | 149.3s | 68 / 50 | 18/19 (+0.01s) | 14/15 (+0.01s) | **12/19 (64.3%)** | 4/5 / — | **0/2 Pots**; 7.00s swap (`00:53.35–01:00.35`) |
| **F14** | 148.3s | 75 / 54 | 19/19 (+0.00s) | 15/15 (+0.01s) | 15/19 (79.0%) | 4/5 / — | Pot `00:18.89` (no #2); 7.24s Storm Leap (`00:59.48`) |
| **F20** | 95.7s | 42 / 29 | 12/12 (+0.00s) | 9/10 (+0.52s) | **9/12 (72.9%)** | 2/3 / — | **0/1 Pot**; 7.14s gap (`01:08.31–01:15.45`) |
| **F24** | 184.7s | 79 / 60 | 18/24 (+0.00s) | 15/19 (+0.16s) | **14/24 (43.6%)** | 3 / — | **0/2 Pots**; 39.67s DEAD + 17.64s (`01:46.80`) + 9.24s (`02:10.48`) |
| **F27** | 130.9s | 62 / 44 | 16/17 (+0.01s) | 12/14 (+0.00s) | 13/17 (77.3%) | 3/4 / — | Pot `01:54.47` (-13.6s, no #1); 7.29s Trap (`01:33.69`) |
| **F30** | 123.2s | 63 / 46 | 15/16 (+0.00s) | 12/13 (+0.01s) | 12/16 (77.9%) | 5 / — | Pot `00:23.15` (blocked #2); 6.54s gap (`01:09.58`) |
| **F36** | 89.7s | 43 / 32 | 10/12 (+0.01s) | 8/9 (+0.00s) | **8/12 (71.4%)** | 1 / 5/6 | Pot `00:57.88`; **13.32s tail** (`01:16.39` + 8s Wail) |
| **F41** | 133.8s | 56 / 43 | **12/17** (+0.00s) | **10/14** (+1.99s) | **8/17 (47.8%)** | 7/12 / 8/9 | **0/2 Pots**; 10.37s (`00:31.50`), 7.41s (`00:49.85`), 13.38s (`01:53.76`); 2 HW |
| **F43** | 251.9s | 125 / 91 | 31/32 (+0.00s) | 24/26 (+0.00s) | **26/32 (79.6%)** | 6/8 / — | Pot `00:27.26` (no #2); Sapper `02:17.38`; 6.06s (`01:10.34`); 1 mid-combat Might |
| **F44** | 40.7s | 19 / 13 | 5/6 (+0.00s) | 4/5 (+0.00s) | 4/6 (13.0%) | 0 / — | Pot `00:25.93` (-15.2s); **185.43s DEAD** (`00:36.80–03:42.24`) |
| **F46** | 220.1s | 109 / 80 | 27/28 (+0.00s) | 21/23 (+0.20s) | **23/28 (81.3%)** | 6/8 / — | Pot `02:05.20` (no pull pot); 13.76s HoW gap; 6.48s (`00:17.58`) |

</details>

<details>
<summary>Unsealed Wrath Twisting, #1 Council Autopsy, Mirror Diff vs. Shakin Bacøn & Death Forensics</summary>

#### Unsealed Wrath (`sp=1310735`) & Live Conviction (`sp=20117`) JoR Bug Audit

White swings bank up to 3 Echoes (~10.5s on 3.6s Destiny; Windfury never banks/consumes Echoes). Because Patch 1.60.1 Conviction (+6% crit) applies to melee-table JoC (`sp=20966`) yet **fails on ranged-table JoR (`sp=20286`) & HoW (`sp=24239`)**, lingering past 1 swing in SoR (38/85 boss swaps >5.0s) costs both SoC procs (964.5 vs. 291.1) and crit refreshes for Vengeance (`sp=20050`).

| Metric | Claude (Boss / All) | Shakin (F46 / All) | #1 He Il (F1) | #1 Hamburglar (F43) | #1 Crimm Md (F46) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **SoC / SoR Uptime** | ~66% / ~26% (F1 63/34%) | 50.5% / 49.1% (F46) | **80.2% / 19.8%** | **80.6% / 18.7%** | **68.3% / 29.7%** |
| **Twist Window (SoC / SoR)** | 10.33s med / **4.72s med (5.58s avg)** | ~2–3 swings SoR | ~10–12s / **2.7s** | ~13s / **3.1s** | ~10.6s / ~4.3s |
| **JoC Hits (Avg / Crit)** | 141 (799 / 17.0%) · 228 (794 / 22.4%) | 173 (775 / 16.2%) | 12 (1,155 / 33.3%) | 34 (972 / 20.6%) | 15 (847 / 13.3%) |
| **JoR Hits (Avg / Crit)** | 45 (737 / **8.9%**) · 80 (670 / **10.0%**) | 128 (746 / 13.3%) | 2 (882 / 0%) | **0 (0% JoR!)** | 7 (960 / 28.6%) |
| **JoC Share** | **75.8%** boss (24.2% JoR) | 57.5% (42.5% JoR) | **85.7%** | **100.0%** | 68.2% |

#### Same-Raid Mirror Diff (Claude Pal ilvl 61 vs. Shakin Bacøn ilvl 64) & F43 Council Autopsy

- **Where Claude won (+67,556 dmg across 4 bosses):** F1 (+134.4 DPS), F7 (+178.7), F27 (+151.1), F46 (+86.1) via better SoC uptime (67.3% vs. 50.5% F46), 74% vs. 57.5% JoC share, Elemental Stone vs. Shakin's post-nerf Shadow Oil (11,472 dmg = 3.6 DPS), and full SP consumes (Shakin had 0 Greater Arcane/Holy Power/Spellblasting).
- **Where Claude lost the raid (-196,401 dmg on 3 bosses):** F44 (**-605.3 DPS / -134,526 dmg**, bubble-ready death), F43 (**-164.3 DPS / -41,375 dmg**, 48 casts into Sendariel's 12× Barkskin + 79.6% vs. 85.7% Cons), and F24 (**-91.5 DPS / -20,500 dmg**, F-opener + bubble-ready death + 0 post-rez elixirs). Remaining 6 bosses = -16,047 dmg (F41 active 78.6% vs. 96.3% + Shakin's weapon Shadow Bolt 58.2k & DMC Maelstrom 33.3k).
- **F43 vs. #1 Hamburglar (Exact Same Destiny Sword, ilvl 60):** Hamburglar logged 1,912.7 DPS ex-Chili (2,355.2 w/ pre-nerf Chili) via 4,972 Cons ticks (995.8 DPS vs. 931 / 227.7 = **+768.1 DPS**), Chained Essence (84.2 DPS), 4× SAF-T Dynamite (71.5 DPS), Sapper (37.3 DPS), 100% JoC (971.6 vs. 496.4), and zero Barkskin tunneling.

#### Both Preventable Deaths (0 Boss Divine Shields All Night)

- **F24 Ala'ro (`00:59.38`):** Huntress Sylandris fired 3× Lunar Rage (`sp=1306811`: `00:57.35` 2,454 → 3,772 HP; `00:58.34` 2,387 → 1,385 HP; `00:59.34` 1,385 + 1,085 overkill). Pressed Consecration at `00:59.09` (0.25s pre-death) with DS, LoH, and Pot ready; sat dead 39.38s, spent 2 post-rez GCDs (`01:38.76`/`01:40.20`) buffing Might on Mega Pìnt/Eg Bert, and fought 125.3s with 0 elixirs.
- **F44 Nythus (`00:40.68`):** Crushing Embrace (`sp=1334278`) spawned Bramble at `00:30.18`; ate 7 ticks of Crushing Brambles (1,203 each from `00:31.68` to `00:40.68`, final 877 + 326 overkill) while tunneling Nythus (`00:33.33`/`00:34.29`), pressing Consecration (`00:35.88`), and freezing **4.80s** with DS (ready 33m15s), LoH, and off-GCD Damage Sigmoid (450 absorb > 326 overkill!) all untouched—costing 181.56s (~135k+ dmg).

</details>

<details>
<summary>Talent Tree Verification (12/8/31 vs. 14/6/31) & Gear Swap Matrix</summary>

| Node / Slot | Claude Current | Forever #1 / Sim Standard | Verdict |
| :--- | :---: | :---: | :--- |
| **Core 12/8/31 Tree** | Unsealed Wrath + 5/5 CotL + 3/3 Precision | 86.2% Hyjal Top-20 (`build_unsealed_wrath.siml`) | Meta-perfect core (vs. 3.8% Shockadin) |
| **1 Flex Point** | 1/2 Unyielding Faith (`sp=9453`) | 1/3 Vindication (`sp=9452`) / 1/5 Deflection | Swap flex point; move to **14/6/31** (2/2 Reverence `sp=1310899`) once ≥7% gear Hit |
| **Undead Swap (F36/F41)** | Adaptive Combat Assistant (no swap) | **Rune of the Dawn** (`item=19812`, +46 SP) | 70% Gharalis & 80% Kathris Top-20 swap |
| **AoE Swap (F1/F43)** | Adaptive + Libram of Fervor + Elem Stone | **Chained Essence** + **Smokey's Lighter** + **Libram of Law** + **Wizard Oil** | Worth +100–250 AoE DPS; add 6pc Soulforge (+23 SP) if owned |

</details>
