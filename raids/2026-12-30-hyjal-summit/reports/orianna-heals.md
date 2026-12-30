# Orianna Heals — Holy / Shadow Priest Hyjal Summit Review

**Verdict:** Across your 8 Holy bosses (20/31/0), you played at an upper-echelon raid ceiling—**697.2 HPS, 87.4 avg parse, five 93–99s (99 Priestess, 96 Wild King), and a 7–1 mirror win over Arabella (+94.5 HPS)**. What held Holy short of permanent 95–99s and sank your 5 Shadow bosses (15/3/33, 398.6 DPS, 14.4 avg parse) was pure discipline hygiene: 0/13 pre-pulls + 453 Rank 7 Renews (0 R9), 26.8s AFK inside Spirit of Redemption + a 5-boss Prayer of Spirit/Fortitude blackout, 5 total dispels vs. Arabella's 53, and showing up to Shadow in Mithril Spurs, Distilled Wisdom, 7 bare slots, and Rank 5 Mind Flay (80 clipped ticks).

## Priority Fixes

1. **Fix 0/13 pre-pulls, stop pull-shielding Warrior Dingyy Il, and open with PoM / -1.5s Mind Blast (+80–120 HPS / +50 DPS):** **Proof:** Holy delayed PoM (`sp=1240827`) to `00:28.01` (F20), `00:23.91` (F27), `00:19.39` (F14), `00:15.04` (F24), `00:13.44` (F9), and `00:11.59` (F44), pull-shielded Protection Warrior Dingyy Il (`F24 00:00.23`, `F14 00:06.62`) starving opening Rage, and froze on pull (F14 `00:06.62`, F27 5 casts in 20s); Shadow walked into F30 out of Shadowform (`sp=15473`, `00:01.03`), skipped `-1.5s` Mind Blast (`sp=10947`) on 5/5 bosses, and skipped `-120s` Elemental Purging (`sp=1252558`, +105 SP 5m) on Elemental F7 & F30. **Fix:** Holy: pre-cast `-3s` PoM on MT and `-1s` Renew R9, pre-shielding Prot Paladin Eg Bert only; Shadow: pre-cast Shadowform (`-60s`), pre-pot Elemental Purging (`-120s` on F7/F30), and pre-cast `-1.5s` Mind Blast.
2. **Bind Max-Rank Mind Flay R6 and NEVER clip Tick 3 (+150–250 Shadow DPS):** **Proof:** You cast Rank 5 Mind Flay (`sp=17314`, 330.8/tick on F1 vs. #1 Jroo Xd's 668.1 on R6) 177 times (101 boss / 76 trash) and Rank 6 (`sp=18807`) 0 times, and lost 80/303 boss ticks (2.21/cast; F7 1.87, F36 2.00, F41 1.86 with 8 <2.75s clips) vs. #1's exact 3.00/cast. **Fix:** Delete Mind Flay R5 from all bars and wait for Tick 3 every cast—Improved Mind Flay (`sp=1225139`) ramps `1.00× → 1.20× → 1.44×`, so clipping Tick 3 deletes 39.6% of channel damage and breaks party +15% Spirit Dark Inspiration (`sp=1326159`).
3. **Actually cast inside Spirit of Redemption (+15k–25k free healing per death):** **Proof:** You sat completely motionless for 11.78s on F9 (`00:27.94–00:39.72`, throwing only 2 late Renew R7s before `00:42.95` expiry) and all 15.03s on F44 (`03:16.24–03:31.27` after Crushing Embrace execute `sp=1331365`)—wasting 26.81s of free infinite-mana healing. **Fix:** The instant Spirit of Redemption (`sp=27827`) triggers, chain PoH R4 (`sp=10961`) / GH R4 (`sp=10965`) / FH R7 (`sp=10917`) nonstop for all 15 seconds.
4. **Move from 100% Renew R7 (453 casts) to Renew R9—especially in Unstable Dream (+100–180 Holy HPS):** **Proof:** You cast 453 Renew R7 (`sp=10927`, MaxLevel 49 = 100% SP, valid only for >4m OOM marathons) and 0 Renew R9 (`sp=10929`, +399 pre-crit/cast with 1.50× crits—#1's 562–605 HPS engine), averaging 183.6 eff/tick (48.5%–56.8% OH on 7/8 bosses) vs. #1's 415–464/tick, and even burned F44's 30s +1,000% mana regen Unstable Dream (`sp=1270810`, `00:55.86–01:25.86`) on 11× Renew R7 (50.8% OH). **Fix:** Bind Renew R9 as default across 1.5–3.5m bosses, reserve R7 strictly for OOM tails (`F43 03:24+`), and pump PoH R4 + Renew R9 + FH R7 during Unstable Dream.
5. **Lock Prayer of Mending to 5+ CPM with clean bounces and target PoH onto pet groups (+80–150 Holy HPS):** **Proof:** You cast only 72/144 boss PoMs (2.99 CPM vs. #1's 5.0–5.8 CPM; droughts of 69.3s F24, 44.5s F9, 38.2s F43, 35.6s F44, 34.4s F46) and averaged 3.36 hits/cast (crashing to 1.89 on F24 & 2.47 on F43 by recasting over active chains vs. 5.00 F20 / 4.75 F27 / 4.45 F46), while PoH (`sp=10961`) averaged 4.90 hits/cast (0 on F27, 75.6% OH on F44). **Fix:** Cast PoM every ~11s onto active-damage targets without clipping active chains (nudge stuck ranged PoMs with one 26-mana Lesser Heal R1 `sp=2050`), and aim 40-yd PoH R4 at injured Hunter/Warlock pet parties (5.6–6.3 hits/cast on #1s).
6. **Fix your 20/31/0 Holy tree (Twilight Focus 3/3, SG 5/5, MA 3/3) to stop 55 cancelled casts (+50–90 HPS):** **Proof:** Spending 5 points in Divine Fury (`sp=18530`) for just 7 non-Ala'ro GHs left you at 0/3 Twilight Focus (`sp=14913`), fueling 55 Holy cancels (11 F24, 10 F9, 8 F44 incl. 4 straight FH stutter-cancels `03:10.49–03:11.89`, 6 each F27/F43/F46); meanwhile Litany 2/2 (`sp=1317006`) only refunds 5%→10% base mana in 1.60.1, and Inner Focus (`sp=14751`) was wasted on FH R7 (`F9 00:17.32`), PoM (`F27 00:35.16`), and self-PW:S after a 10.12s AFK (`F46 00:36.49–00:46.61`). **Fix:** Respec to #1 20/31/0 Throughput (drop Divine Fury → Twilight Focus 3/3 + Holy Nova 1/1 + Holy Reach 1/2) or General (Holy Spec 5→2 → Twilight Focus 3/3), move Litany 2→1 into Spiritual Guidance 5/5 (+22.6 permanent Heal / +45.2 during Insight), and drop IF for Mental Agility 3/3 (150-mana PW:S, 292-mana PoM).
7. **Fix your 5-vs-53 dispel deficit, pre-stage T1 3P Fear Ward, and press Gnome racials:** **Proof:** Arabella out-dispelled you 32–5 on shared Holy bosses (18–0 F9 where Fel Kindling `sp=1290729` ticked 5× on you; 9–0 F20 as Gondor died to Lunar Mark); despite 3P T1 (`sp=1301041`, 2m Fear Ward CD), you cast Fear Ward (`sp=6346`) only twice on bosses (0 on F36/F41, `02:21.81` on F46); Contingency Plan (`sp=1277640`) was cast once all raid (`F43 03:50.21`, 23.3s after MT Dingyy died); and Eureka! (`sp=1259823`) was skipped on 6/8 Holy bosses and pre-clicked into 0%-scaling DoTs on F41. **Fix:** Bind mouseover Dispel Magic (`sp=988`), pre-stage Fear Ward on MT on F36/F41/F46, drop Contingency Plan on MT pre-burst (F43/F44/F46), and pop Eureka! during Holy PoH/FH bursts or Shadow MB+2×MF (≥8s DoTs left, like F7 `00:15.10`).
8. **End the 5-boss post-death buff blackout, keep 100% Inner Fire, and fix Fade/food/elixir discipline:** **Proof:** After dying on F9 (`00:27.92`, Basaltus 4,843 / 710 overkill with 0% Inner Fire `sp=10952` +1,395 armor and 0 Fade `sp=586` despite Huntress melee 3.1s earlier), you played 5 straight bosses (F14–F30, 40+ min) with 0% Prayer of Spirit (`sp=27681`) and Prayer of Fortitude (`sp=21564`) (plus 0% GotW `sp=21850` on F14–F24), left Inner Fire off on 11/13 bosses, missed food on 5 bosses + wore Healing Tea (`sp=1249927`) on 3 Shadow bosses, skipped Cleric's (`sp=1250926`) / Mageblood (`sp=1250948`) on F14–F41 & F46, and chugged 4 elixirs mid-combat on F43 (`02:07.56–02:18.39`). **Fix:** Rebuff PoS/PoF/GotW/Inner Fire + Phalanx (`sp=1250920`) / Cleric's / Mageblood immediately after every death, press Fade on add aggro, eat spec-correct food (Sage's Tea `sp=1249927` Holy / +28 SP `sp=1249520` Shadow) 13/13, and pop Mana Pot + Dark Rune early (<70% mana; missed 1st cycle F44 `02:29.96` & 2nd pot F46).
9. **Fix Holy trinket swaps, missing Lesser Mana Oil (F9/F14), and 2 bare Holy slots:** **Proof:** You wore Holy BiS Royal Seal (`item=18469`, +22 Heal/+15 NR) on Shadow F7 and benched it on all 8 Holy bosses for Mindtap Talisman (`item=18371`, 0 Heal, -60 Int debuff), ran F9/F14 without Lesser Mana Oil (`ench=2625`, +20 Heal/+10 MP5), and left Hide of the Wild & Pauldrons of Conviction unenchanted. **Fix:** Equip Royal Seal (or Hyjal Forest Cleansed Vilebranch Icon `item=270276`) over Mindtap on <3m Holy bosses, farm Serenity Field (`item=272439`, 78.5% Hyjal #1 — doubles to +144 Spi during Insight `ench=8216`!), maintain 100% Lesser Mana Oil, enchant Cloak +5 All Res (`ench=1888`) & Shoulders (`ench=2488`/`ench=2486`), and upgrade Halo/Leggings (`ench=2544`) & Robes (`ench=8492` or Truefaith `item=14154`).
10. **Either properly gear, spec, pot & multi-DoT Shadow—or stay Holy full-time (+450–650 Shadow DPS):** **Proof:** Shadow ran 15/3/33 without Inner Focus (`sp=14751`, +25% crit on all 3 Flay ticks) or Shadow Reach 2/2 (22 yd Flay), wore Distilled Wisdom (`sp=17627`, -150 SP vs. Supreme Power `sp=17628`), 0 SP consumes/Sappers, a bare 1H Mastersmith's Hammer w/ Lesser Mana Oil, Mithril Spurs (`ench=464`), 7 bare slots, only +3 Spell Piercing (Crown `item=278615` — 1–5 Pierce = 0.00% dmg!), skipped Rune of the Dawn (`item=19812`, 80% F36 / 95% F41), cast 5 ST SW:P on F1 vs. #1's 19 (529.6 DPS from SW:P alone!), suffered 5 boss resists (12% hit cap, 0% floor), and drifted MB to 10.16–15.35s (max 35.27s F41). **Fix:** If swapping Shadow: respec 14/3/34 (keep Twilight Focus 3/3 + 4/5 Imp MB, add IF + Shadow Reach 2/2 + Early Demise 1/2), grab a 2H Staff (Key to the Kingdom `item=228166` / Soulrip Staff `item=278229`) w/ Spellblasting (`ench=7662`, +65 SP) + Wizard Oil (`ench=2627`), enchant all 7 slots, cross ≥6 Spell Piercing (2.49 EP), bring Rune of the Dawn + Weakness Analyzer (`item=272438`) + Vilebranch Icon + full SP flask/elixirs/Sappers, and multi-DoT SW:P on Bandalar—otherwise stay Holy full-time where you parse 87–99.

## What You Nailed

- **Elite 20/31/0 Holy Ceiling (697.2 HPS, 87.4 Avg Parse):** Five 93–99 parses across 8 Holy bosses—99 on F20 Priestess (819.5 HPS, 5.00 PoM hits/cast), 96 on F46 Wild King (752.9 HPS), 95 on F14, 94 on F27, and 93 on F43 (19.49% OH, 2× `IF → PoH`).
- **7–1 Mirror Win Over Arabella (+94.5 HPS):** Out-healed same-raid mirror by +136,373 effective healing across 8 shared Holy bosses (+311.7 F20, +191.3 F9, +149.1 F27, +139.9 F46) via Soul Warding PW:S (129.3k boss / 188.4k raid, 0.68% OH on F44) and Flash Heal R7 (252.2k raid).
- **Forever-Calibrated Holy Core Kit:** Already running 4P T1 Conviction, Gift of the Elven Magi w/ BiS Insight (`ench=8216`, 18.0%–22.9% uptime), Penelope's Rose w/ Wisdom (`ench=7661`), Speed +8% boots (`ench=8737`), Elixir of the Mongoose (`sp=17538`), and Kreeg's Stout Beatdown (`sp=22790`).
- **High Early Shadow Tempo & Textbook F7 Eureka!:** Held 96.6%–97.4% GCD efficiency with 0.0s idle on F1/F7/F30 and hit `00:15.10` Eureka! on F7 in the exact `defaults.siml` window (≥10s DoTs left into `MB + 2×MF`).

## Boss & Trash Scorecard

| Fight | Encounter | Dur | Role / Output | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1** | Bandalar | 1:56.5 | Sh · **451.3 DPS** | 9 | 1,217.4 | 97.4% | 96.6% eff crushed by R5 Flay, Wisdom flask, 7 bare slots, 5 SW:P |
| **F7** | Ancient of Decay | 1:13.7 | Sh · **442.1 DPS** | 25 | 1,065.2 | 97.2% | Crisp `00:15.10` Eureka!; 1.87 MF ticks/cast, 0 Purging, wore Royal Seal |
| **F9** | Time-Lost Battalion | 2:29.3 | Ho · **512.7 HPS** | 77 | 1,327.3 | 98.1% | Died `00:27.94` (no Inner Fire/Fade), 11.78s AFK in SoR, 0 dispels, 0 Oil |
| **F14** | Sylvestris & Stormwraith | 2:28.3 | Ho · **687.0 HPS** | 95 | 1,102.4 | 97.1% | Elite 95 despite `00:06.62` pull AFK, `00:19.39` PoM, 0 Oil/PoS/PoF/GotW/food |
| **F20** | Priestess of the Eclipse | 1:35.7 | Ho · **819.5 HPS** | 99 | 1,120.3 | 95.3% | Best fight (99, +311.7 vs Arab) despite `00:28.01` PoM, 0 dispels, 0 PoS/PoF |
| **F24** | Restoration of Ala'ro | 3:44.1 | Ho · **621.0 HPS** | 80 | 1,264.7 | 97.6% | Lone loss to Arab (-103.2): pull-shielded War MT, 11 cancels, 69.3s PoM drought |
| **F27** | Tracker Stillwind | 2:10.9 | Ho · **778.4 HPS** | 94 | 1,255.8 | 98.1% | Strong 94 (FH R7 + PoM); 5 casts in 20s, `00:23.91` PoM, IF→PoM |
| **F30** | Old Gloomlurker | 2:03.2 | Sh · **452.2 DPS** | 22 | 1,215.2 | 95.1% | GCD #1 Shadowform (`00:01.03`), `00:07.45` MB, R5 Flay, Healing Tea, 0 PoS/PoF |
| **F36** | Gharalis the Abyssal | 1:29.7 | Sh · **369.4 DPS** | 8 | 878.5 | 87.9% | No Rune of the Dawn, Healing Tea, 2 clipped opener Flays, 13.3s MB avg |
| **F41** | Kathris the Haunted | 2:13.8 | Sh · **299.0 DPS** | 8 | 1,006.8 | 90.2% | 8 hard-clipped R5 Flays (1.86/cast), pre-pull Eureka! wasted, 21.7s gaps |
| **F43** | Council of Thorns | 4:11.9 | Ho · **771.0 HPS** | 93 | 1,117.3 | 97.9% | 19.5% OH & best Holy opener; chugged 4 elixirs mid-fight (`02:07–02:18`), OOM tail |
| **F44** | Nythus the Dreambound | 3:42.2 | Ho · **665.2 HPS** | 65 | 1,415.9 | 89.5% | 11× R7 Renews in Dream, 4× FH cancels, died `03:16` → 15.03s SoR AFK |
| **F46** | The Wild King | 3:40.1 | Ho · **752.9 HPS** | 96 | 1,413.3 | 99.4% | Clutch 96 (+139.9 vs Arab); `00:36.49–00:46.61` AFK wasted IF, late `02:21` FW |
| **BOSS** | **13 Bosses (8 Ho / 5 Sh)** | **33:00** | **697.2 Ho / 398.6 Sh** | **67.7** | — | **84.7%** | **87.4 Ho, 14.4 Sh; 0/13 pre-pulls, 56 cancels, 80 lost MF, 5 dispels** |
| **TRASH** | **All 25 Trash Pulls** | **19:32** | **299.4 HPS / 146.9 DPS** | — | — | **26.1 CPM** | **14 Ho, 8 Sh, 3 AFK (F15/33/35); 23 cancels, 10 MF clips, 209.6s idle** |

## Opener & Prep Checklist

**Holy (20/31/0) Forever Opener** *(skip obsolete `holy_testing.apl.json` which calls removed Binding Heal `sp=1240772` & penalized Heal R4 `sp=6064`):* `-10s` verify 1h buffs + Inner Fire (`sp=10952`) + Lesser Mana Oil (`ench=2625`) + T1 3P Fear Ward (`sp=6346`) on MT (F46) → `-3.0s` PoM R3 (`sp=1240827`) on MT (pre-shield Prot Paladin Eg Bert ONLY, never Rage Warrior Dingyy Il) → `-1.0s` Renew R9 (`sp=10929`) + optional Contingency Plan (`sp=1277640`) → `0:00–0:20` Renew R9 + FH R7 (`sp=10917`, procs Inspiration `sp=14893`) + PoM #2 (`00:08–00:10`) + PoH R4 (`sp=10961`) on pet group + 150-mana PW:S (`sp=10901`).

**Shadow (`defaults.siml`) Forever Opener:** `-120s` Elemental Purging (`sp=1252558`, +105 SP 5m on F7/F30) → `-60s` Shadowform (`sp=15473`) + Inner Fire + Wizard Oil (`ench=2627`) + Supreme Power (`sp=17628`) → `-1.5s` pre-cast Mind Blast (`sp=10947`) → `0:00` Spellblasting Pot (`sp=1251932`) + SW:P (`sp=10894`) → DP (`sp=19280`) → SW:D (`sp=1309636`) → optional VE (`sp=15286`, skip on F1) → `0:06` MB → `0:07.5` Weakness Analyzer + IF (`sp=14751`) + Eureka! (`sp=1259823`, only when DoTs ≥8s!) → 2× full 3-tick Mind Flay R6 (`sp=18807`) → MB.

| Boss | 1st Cast | CD / Pot Sync | Grade | Exact Leak vs. APL |
| :--- | :---: | :--- | :---: | :--- |
| **[Sh] F1** Bandalar | `00:00.66` MB (lands `00:02.17`) | Eureka `00:43.90` · 0 Spellblasting/Sapper | C- | Missed `-1.5s` MB, spent GCD 4 on VE (#1 skips), `00:23.97` SW:D, R5 Flay, 0 multi-DoT SW:P/consumes |
| **[Sh] F7** Decay | `00:00.48` MB (lands `00:01.98`) | Eureka `00:15.10` (textbook!) · 0 Purging | C+ | Nailed Gnome Eureka! into MB+2×MF, but missed `-120s` Elemental Purging (+105 SP), `-1.5s` MB, R6 Flay, wore Royal Seal |
| **[Ho] F9** Battalion | `00:00.90` PW:S (self) | IF `00:17.32` (→FH R7) · Eureka `00:26.76` · 0 Fade | F | 4.63s post-pull AFK, `00:13.44` PoM, FH R5 cancel, IF wasted, 0 Inner Fire/Oil/Fade → `00:27.94` death |
| **[Ho] F14** Sylvestris | `00:06.62` PW:S (Dingyy) | IF `00:29.22` (→GH4) · Pot `00:58.56` · 0 Eureka | D- | `00:06.62` dead silence, pull-shielded War MT, `00:19.39` PoM #1, R7 Renew spam, 0 Oil/PoS/PoF/GotW/food |
| **[Ho] F20** Priestess | `00:00.05` Renew R7 | IF `00:15.19`→PoH · Pot `00:35.85` · 0 Mindtap/Eureka | C+ | Instant pull & good IF→PoH (99 parse), but **0 PoM until `00:28.01`** (2–3 chains lost), 2.71s PoH cancel, 6× R7 Renew |
| **[Ho] F24** Ala'ro | `00:00.23` PW:S (Dingyy) | Pot `00:23.52` · Rune `00:56` · IF `01:10.64` · 0 Eureka | C- | Fast start & early Pot, but pull-shielded War MT (`00:00.23`), `00:15.04` PoM (1.89 hits/cast), unbuffed R7 spam |
| **[Ho] F27** Stillwind | `00:01.77` FH R7 | Pot `00:30.77` · IF `00:35.16` (→PoM!) · Rune `00:50` | D | Only 5 completed casts in 20s (2× FH cancel + 4.93s gap), `00:23.91` PoM #1, wasted IF on PoM |
| **[Sh] F30** Gloomlurker | `00:01.03` **Shadowform** | Eureka `00:30.88` · 0 Purging/Spellblasting | D- | Burned GCD #1 toggling Shadowform (`sp=15473`), delayed MB to `00:07.45`, clipped 1st R5 Flay (2.98s), Healing Tea |
| **[Sh] F36** Gharalis | `00:00.54` SW:P | Eureka `00:26.20` · 0 Dawn/FW/Spellblasting | D | Pushed MB behind VE (`00:06.96`), `00:12.91` SW:D, clipped 2× opener R5 Flays (2.93s, 2.29s), no Rune of the Dawn |
| **[Sh] F41** Kathris | `00:00.59` MB (lands `00:02.09`) | Pre-pull Eureka (wasted on DoTs!) · 0 Dawn/FW | D+ | Burned Eureka! on 0%-scaling DoTs (SW:P/DP/VE), double-tapped 1.51s R5 Flay (`00:15.73→00:17.24`), no Dawn |
| **[Ho] F43** Council | `00:03.02` PW:S (Pikz) | IF `00:11.29`→PoH · Pot `00:32.79` · Rune `00:46.13` | B- | Best Holy opener (`00:04.64` PoM, 0 cancels, clean IF→PoH, early pot/rune); docked for 3.02s lag, R7 Renew, 0 elixirs pre-pull |
| **[Ho] F44** Nythus | `00:01.18` Renew R7 | IF `00:12.48`→PoH · Mindtap `00:52` · Pot `02:30` | C | 6 of first 7 GCDs = R7 Renew (50.8% OH), `00:11.59` PoM on ranged Spriest, late Pot/Rune lost 1st cycle |
| **[Ho] F46** Wild King | `00:01.29` Renew R7 | Pot `00:35.87` · IF `00:36.50` (→self PW:S!) · FW `02:21` | C | Crisp pull, but 0 pre-pull FW/PoM, 2 cancels (`00:16.71`, `00:23.44`), 0 Cleric/Mageblood, `00:36.49` 10.12s meltdown |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Flask** | Distilled Wisdom (`sp=17627`, 13/13) | BiS for Holy; **costs -150 SP on all 5 Shadow bosses** vs. Flask of Supreme Power (`sp=17628`) |
| **Weapon & Oil** | **Ho:** Gift of Elven Magi (Insight `ench=8216`, missed Oil F9/F14) + Penelope's Rose (`ench=7661`) · **Sh:** Bare 1H Mastersmith's Hammer + Mana Oil | **Ho:** Keep 100% Lesser Mana Oil (`ench=2625`, +20 Heal/+10 MP5; Brilliant is P2+). **Sh:** Equip **2H Staff** (Key to the Kingdom `item=228166` / Soulrip Staff `item=278229`) w/ Spellblasting (`ench=7662`, +65 SP — 2H only!) + Wizard Oil (`ench=2627`, +24 SP) |
| **Food & Elixirs** | Sage's Tea (`sp=1249927`, 8/13; worn on 3 Sh!), Mongoose (`sp=17538`, 13/13), Kreeg's (`sp=22790`), Fort (`sp=1250931`), erratic Cleric/Mageblood; 0 Sh SP elixirs; 11/13 no Inner Fire | **Ho:** 13/13 Sage's Tea + Phalanx (`sp=1250920`, upgrades Fort w/ +500 Armor) + Cleric's (`sp=1250926`) + Mageblood (`sp=1250948`) + Mongoose + Kreeg's + 100% Inner Fire (`sp=10952`) + post-death PoS/PoF/GotW. **Sh:** +28 SP food (`sp=1249520`, skip melee-only Chili) + Shadow Power (`sp=11474`) + Greater Arcane (`sp=17539`) + Cortex (`sp=10692`) |
| **Pots / Runes / Racials** | Good Holy Pots/Runes (9/6, late on F44, 1 pot F46); 0 Sh Spellblasting/Purging/Sappers; 1 Contingency Plan; 2/8 Holy Eureka! | **Ho:** Early Pot/Rune (<70% mana), Contingency Plan (`sp=1277640`) pre-burst on MT, Eureka! (`sp=1259823`) on PoH/FH bursts. **Sh:** `-120s` Elemental Purging (`sp=1252558`, F7/F30) + Major Spellblasting (`sp=1251932`) + Sapper (`sp=13241`) / Dense Dynamite (`sp=23063`) |
| **Trinkets** | **Ho:** Blue Dragon (`item=19288`) + Mindtap (`item=18371`, 0 Heal) · **Sh:** Blue Dragon + Royal Seal (`item=18469` on F7!) | **Ho:** Farm Serenity Field (`item=272439`, 78.5% #1 — +144 Spi in Insight!) + Blue Dragon (3m+) or Royal Seal / Cleansed Vilebranch Icon (`item=270276`, <3m). **Sh:** Weakness Analyzer (`item=272438`, 70%) + Vilebranch Icon (74.6%) + Rune of the Dawn (`item=19812`, 80% F36 / 95% F41) |
| **Armor Enchants** | **Ho:** Bare Cloak/Shoulders; Halo/Legs +8 Spi (`ench=1510`); Robes +3 Stats (`ench=928`); Speed +8% (`ench=8737`) · **Sh:** 7 bare slots + Mithril Spurs (`ench=464`) + 3 Spell Pierce | **Ho:** Cloak +5 All Res (`ench=1888`), Shoulders (`ench=2488`/`ench=2486`), Halo/Legs Focus (`ench=2544`), Robes `ench=8492` (or Truefaith `item=14154`). **Sh:** Ditch Spurs → Speed (`ench=8737`), enchant all 7 slots (Focus `ench=2544`, Neck +6 SP `ench=8218`, Wrist +16 SP `ench=7665`, Chest/Hands `ench=8492`), cross **≥6 Spell Piercing** (1–5 = 0% dmg!) |
| **Talents** | **Ho:** 20/31/0 (0/3 Twilight Focus, 4/5 SG, 2/2 Litany, 1/1 IF, 2/3 MA) · **Sh:** 15/3/33 (0/1 IF, 1/2 Shadow Reach) | **Ho:** Twilight Focus 3/3 (`sp=14913`), SG 5/5, Litany 1/2, MA 3/3 (drop IF; Throughput drops DF or General trims Holy Spec 5→2). **Sh:** **14/3/34** (keep Twilight Focus 3/3 + 4/5 Imp MB; add IF `sp=14751` → MF R6, Shadow Reach 2/2, Early Demise 1/2) or 16/0/35 |

## Deep-Dive Forensic Receipts

<details>
<summary>Holy & Shadow Spell Mix, Mind Flay Clipping & Overheal Audit</summary>

#### Shadow Rotation Forensics (All 5 Bosses · 177 Rank 5 Flays `sp=17314` · 0 Rank 6 `sp=18807`)

| Fight | MF Ticks / Casts (Lost) | <2.75s Clips | MB Avg (Max) | SW:D · DP Up | Resists & Key Rotation Leak |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **F1** | 59 / 23 (10 lost, 2.57/cast) | 1 (`00:38.47`) | 8.97s (12.22s) | 4 (26.0s) · 52.3% | 1/13 MB resist; only 5 ST SW:P (96.7 DPS) vs #1 Jroo Xd's 19 multi-DoT SW:P (529.6 DPS) |
| **F7** | 28 / 15 (17 lost, **1.87/cast**) | 2 (`00:55.66`, `01:05.81`) | 8.74s (11.46s) | 4 (21.8s) · 61.1% | 1/9 MB + 1/4 SW:D resist; textbook `00:15.10` Eureka!, 0 Elemental Purging |
| **F30** | 59 / 23 (10 lost, 2.57/cast) | 1 (`01:03.69`) | 10.16s (16.56s) | 6 (20.5s) · 58.4% | GCD #1 Shadowform (`00:01.03`), clipped 1st Flay (2.98s), Healing Tea |
| **F36** | 36 / 18 (18 lost, **2.00/cast**) | 3 (`00:15.91`, `00:24.93`, `00:38.64`) | 13.33s (22.72s) | 3 (27.4s) · 53.5% | 1/6 MB resist; 2 clipped opener Flays (2.93s, 2.29s), no Dawn, 7.27s post-Wail tail |
| **F41** | 41 / 22 (**25 lost, 1.86/cast**) | **8** (`00:15.73`–`01:29.77`) | 15.35s (**35.27s**) | 3 (45.3s) · 71.8% | **2/8 MB resist**; 8 hard clips (`00:15.73 [1.51s]`, `00:25.31 [2.28s]`, `00:41.27 [1.59s]`, `01:00.09 [1.50s]`, `01:03.08 [1.50s]`, `01:25.21 [2.65s]`, `01:27.86 [1.91s]`, `01:29.77 [1.50s]`) |

- **Holy Spell Ledger (8 Bosses · 1,005,689 Eff Healing):** Renew R7 (`sp=10927`) 311 boss / 142 trash = **453 casts (0 Renew R9 `sp=10929`)** averaging 183.6 eff/tick (898/cast, 48.5%–56.8% OH on 7/8 bosses, 23.2% F43) vs #1s' 100% R9 (415–464/tick, 562–605 HPS); Prayer of Mending (`sp=1240827`, `sp=1313381`) 72/144 boss casts (2.99 CPM, **3.36 hits/cast** — crashed to 1.89 on F24 & 2.47 on F43 by overwriting active chains vs 5.00 F20 / 4.75 F27 / 4.45 F46); Prayer of Healing R4 (`sp=10961`) 29 casts (4.90 hits/cast vs #1's 5.64–6.29; 0 on F27, 75.6% OH F44); Flash Heal R7 (`sp=10917`) 199 raid casts (252.2k, 9.27% OH); PW:S R10 (`sp=10901`) 129.3k boss / 188.4k raid (0.68% OH F44, 6.68% F43); Greater Heal only 18 boss casts (11 on F24 Ala'ro, 7 across the other 7 bosses); F43 OOM tail (`03:24–04:11`): 3× GH R2 (`sp=10963`) + 4× Lesser Heal R1 (`sp=2050`, 90.3 avg) fishing Blue Dragon (7 procs, 35.05% uptime).
- **F44 Unstable Dream (`sp=1270810`, `00:55.86–01:25.86`):** During 30s of +1,000% mana regen + 15% haste, cast 1 PoH, 3 FH, 3 PW:S, 2 PoM, and **11× downranked Renew R7 (`00:57.02–01:20.99`, 50.79% OH)**.

</details>

<details>
<summary>Boss Cadence, Cooldown & Death Forensics (All 13 Bosses · 154.7s Gaps · 56 Cancels · 26.8s Angel AFK)</summary>

| Fight | Eff % (Casts) | 1st Cast | Canc (Lost) | Idle >2.5s (Timestamps) | PoM / MB Cadence | Major CDs & Pots | Forensic Cause / Note |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| **F1** [Sh] | 96.6% (53) | `00:00.66` MB | 1 (0.74s) | None (0.0s) | MB 8.97s · SW:D 26.0s | Eureka `00:43.90` | Clean pressing; R5 Flay, Wisdom flask, 5 SW:P |
| **F7** [Sh] | 97.4% (36) | `00:00.48` MB | 0 | None (0.0s) | MB 8.74s · SW:D 21.8s | Eureka `00:15.10` | Textbook Eureka!; 17 lost MF ticks, wore Royal Seal |
| **F9** [Ho] | 69.3% (67) | `00:00.90` PW:S | **10** (11.9s) | **29.4s (4):** `00:02.40–07.03`, **`00:27.30–39.72` (SoR AFK!)**, `00:42.69–51.36`, `01:40.54–44.24` | PoM 7/15 (21.2s, 3.14h) | IF `00:17.32` (FH), Eureka `00:26.76`, Mindtap `01:55.92`, 0 Pot/Rune | Died `00:27.94` (no IF/Fade), 11.78s Angel AFK, double PoH cancel |
| **F14** [Ho] | 83.1% (74) | `00:06.62` PW:S | 5 (7.3s) | 10.5s (2): `00:00–06.62`, `02:24.47–28.34` (PoH canc) | PoM 8/15 (15.9s, 3.25h) | IF `00:29.22` (GH4), Pot `00:58.56`, Mindtap `01:15.44`, 0 Rune/Eureka | 6.62s pull AFK; 0 Oil/PoS/PoF/GotW/food |
| **F20** [Ho] | 83.0% (48) | `00:00.05` Renew | 3 (5.0s) | 2.7s (1): `00:15.76–18.45` (PoH canc) | PoM 4/10 (**5.00h**, `00:28.01` #1) | IF `00:15.19`→PoH, Pot `00:35.85`, 0 Mindtap/Rune/Eureka | 99 parse despite 28s PoM wait & 0 dispels |
| **F24** [Ho] | 83.2% (116) | `00:00.23` PW:S | **11** (~11s) | 2.7s (1): `01:52.87–55.54` | PoM 9/23 (**1.89h**, 69.3s gap) | Pot `00:23.52`/`02:32.37`, FW `00:52.49`, Rune `00:56`, IF `01:10.64`, Mindtap `01:43` | Pull-shielded MT, 11 cancels, 33.8% OH |
| **F27** [Ho] | 82.5% (72) | `00:01.77` FH R7 | 6 (~6.5s) | 8.8s (2): `00:03.26–08.19`, `01:41.59–45.41` (Trap+PoH canc) | PoM 8/14 (4.75h, `00:23.91` #1) | Pot `00:30.77`, IF `00:35.16` (PoM!), Rune `00:50.22`, 0 Mindtap/Eureka | Only 5 casts in opener 20s; IF wasted on PoM |
| **F30** [Sh] | 93.3% (56) | `00:01.03` **Sform** | 0 | None (0.0s) | MB 10.16s (max 16.6s) | Eureka `00:30.88` | Forgot pre-pull Shadowform; Healing Tea |
| **F36** [Sh] | 86.5% (36) | `00:00.54` SW:P | 0 | 10.6s (2): `00:47.61–50.91` (Fear), `01:22.44–29.71` (Wail tail) | MB 13.33s (max 22.7s) | Eureka `00:26.20`, 0 FW | 18 lost MF ticks, no Dawn, 0 FW |
| **F41** [Sh] | 79.2% (56) | `00:00.59` MB | 0 | **21.7s (4):** `00:33.98–41.27`, `01:10.57–14.12`, `01:15.62–18.93`, `01:57.22–02:04.76` | MB 15.35s (**35.3s max**) | Pre-pull Eureka (wasted), Silence `01:04.58`, 0 FW | 8 hard MF clips, Stratholme Holy Water, Soul Tether |
| **F43** [Ho] | 82.5% (128) | `00:03.02` PW:S | 6 (8.3s) | **24.8s (8):** `00:00–03.02`, **`03:24.71–04:11.53` (5 OOM gaps = 16.44s)** | PoM 15/26 (**2.47h**, 38.2s max) | 2× IF→PoH (`00:11`, `03:19`), 2× Pot/Rune, Mindtap `01:34`, Eureka `03:49`, CP `03:50` | Mid-fight elixir chug (`02:07–02:18`); CP 23.3s after MT died |
| **F44** [Ho] | 82.5% (120) | `00:01.18` Renew | **8** (7.0s) | **27.4s (1):** **`03:14.86–42.24` (killed `03:16.24` → 15.03s SoR AFK)** | PoM 10/23 (3.30h, 35.6s max) | IF `00:12.48`→PoH, Mindtap `00:52`, Pot `02:30`, Rune `02:36`, 0 Eureka/CP | 4× FH stutter (`03:10–03:12`), missed 1st Pot/Rune cycle |
| **F46** [Ho] | 82.2% (116) | `00:01.29` Renew | 6 (10.0s) | **16.2s (3):** `00:23.09–25.82`, **`00:36.49–46.61` (10.12s AFK!)**, `01:13.97–17.29` | PoM 11/23 (4.45h, 34.4s max) | Pot `00:35.87` (1 only), IF `00:36.50` (→self PW:S!), Rune `01:36`, FW `02:21.81`, Mindtap `02:34` | `00:36.49` PoH cancel + 10.12s AFK; 0 Cleric/Mageblood |

#### Exact Death Forensics (F9 & F44 — WCL Spirit of Redemption `sp=20711`/`sp=27827` Quirk)

*(WCL logs 2 death rows 15.01s apart on F9 and 1 `KB = None` expiry row on F44 — 3 logged rows across 2 real lethal events.)*

- **F9 Time-Lost Battalion (Fatal `00:27.92`, SoR Expiry `00:42.95` — 100% Preventable):** `00:12.43–00:16.44` Fel Kindling (`sp=1290729`) ticked 5× (never self-dispelled) → `00:23.14` Huntress Glaive 958 → `00:24.32` PW:S (1,198) → `00:24.82` Huntress melee 2,063 (865 through → 4,238 HP; loose adds on top of you!) → `00:25.80` Renew on Archdruid Bam + `00:26.76` Eureka! (**0 Fade `sp=586`**, 0 self-FH) → `00:27.92` Basaltus melee **4,843 (710 overkill)** triggers SoR at `00:27.94`. Missing Inner Fire (`sp=10952`, +1,395 armor ≈ ~850 DR on a 5,553 swing) alone prevented the 710 overkill. Then sat **11.78s completely AFK (`00:27.94–00:39.72`)**, cast 2 R7 Renews, got FH cut off at `00:42.95`, rezzed `00:51.36`, and skipped PoS/PoF for 5 bosses.
- **F44 Nythus the Dreambound (Execute `03:16.24`, SoR Expiry `03:31.27`):** `03:03.34` Crushing Embrace warning (`sp=1334278`, 1.35% up) → `03:06.32` 10s lethal cast (`sp=1331365`) → `03:10.49–03:11.89` 4× stutter-cancelled FHs → **`03:16.24`** executed from 5,762/5,762 HP (all buffs drop at exact 88.30%) → **15.03s completely AFK (`03:16.24–03:31.27`)** casting **ZERO spells** while lethal raid damage ticked.

</details>

<details>
<summary>Healer Mirror Diff (Orianna 20/31/0 vs. Arabella 17/34/0) + Dual-Spec Talents & Gear Audit</summary>

| Metric (8 Shared Holy Bosses unless noted) | Orianna Heals (20/31/0, ilvl 64) | Arabella Ivanovic (17/34/0, ilvl 63) | Verdict |
| :--- | :---: | :---: | :--- |
| **8-Boss Effective Healing / Avg Parse** | **1,005,689 (697.2 HPS · 87.4)** | 869,316 (602.6 HPS · 67.0) | Orianna won 7/8 bosses by **+136,373 (+94.5 HPS)** (+311.7 F20, +191.3 F9, +149.1 F27, +139.9 F46, +110.9 F44, +102.6 F43, +2.0 F14; lost F24 -103.2) |
| **PW:S (`sp=10901`) & FH R7 (`sp=10917`)** | **129.3k boss / 188.4k raid · 252.2k FH R7** | 6.9k (3 casts) · 0 FH R7 | Massive 20/31/0 Soul Warding + max-rank FH R7 advantage |
| **Total Raid Dispels (`sp=988`)** | **5 total (5 during Holy)** | **53 total (32 during Ori's Holy)** | Brutal deficit: 0–18 F9, 0–9 F20 (Gondor died), 1–3 F24, 3–2 F28, 1–0 F46 |
| **Overheal % (F14 / F24 / F43 / F46)** | 39.1% / 33.8% / 19.5% / 33.1% | **24.4% / 12.7% / 14.4%** / 37.7% | Arabella cleaner on F14 & F24 (where Ori's 33.8% OH & 69.3s PoM drought lost) |
| **Food (`sp=1249927`) & Deaths** | 8/13 food (3 on Shadow!) · 2 real deaths | **13/13 food · 0 deaths** | Arabella much cleaner prep/survival hygiene |

#### Dual-Spec Talent & Loadout Swap Audit (F1 → F7 → F9 → F14 → F20 → F24 → F46)

| Area | Current Setup | Wiki-Verified Issue | Upgrade / Forever Fix |
| :--- | :--- | :--- | :--- |
| **Holy Tree (20/31/0)** | Divine Fury 5/5 + Holy Spec 5/5, 0/3 Twilight Focus, 4/5 SG, 2/2 Litany, 1/1 IF, 2/3 MA | Only 7 non-Ala'ro GHs; 0/3 Twilight drove 55 cancels; Litany 2/2 is only 5%→10%; IF wasted on F9/F27/F46 | Throughput (drop DF → Twilight Focus 3/3 + Nova + Reach 1/2) OR General (Holy Spec 5→2 → Twilight Focus 3/3); Litany 2→1 → SG 5/5 (+22.6/+45.2 Heal); IF → MA 3/3 |
| **Holy Gear & Swaps** | 4P T1 Conviction, Gift of Elven Magi (`ench=8216`, 0 Oil F9/F14), Penelope's Rose (`ench=7661`), Jeweled Amulet (`ench=8219`), Wyrmthalak (`ench=2566`), Sayaadstep (`ench=8737`), Mindtap (`item=18371`), Blue Dragon (`item=19288`) | Benched owned Royal Seal (`item=18469`) for Mindtap (0 Heal, -60 Int); missed Lesser Mana Oil F9/F14; bare Hide of the Wild & Pauldrons; Halo/Legs +8 Spi (`ench=1510`) | Farm Serenity Field (`item=272439`, 78.5% #1 — +144 Spi in Insight); equip Royal Seal (69.4% Barrow BiS w/ `sp=1318480`) or Vilebranch Icon (`item=270276`) over Mindtap; 100% Oil (`ench=2625`); enchant Cloak (`ench=1888`), Shoulders (`ench=2488`/`ench=2486`), Focus (`ench=2544`), Robes `ench=8492` (or Truefaith `item=14154`); keep valid Gloves +1% Haste (`ench=931`) or `ench=8492` |
| **Shadow Tree (15/3/33)** | Twilight Focus 3/3 (good!), 4/5 Mental Strength, 1/1 Silence, 0/1 IF, 1/2 Shadow Reach, 0/2 Early Demise | Skipped IF (`sp=14751`, +25% crit across all 3 ramped Flay ticks — always IF→MF, never DoTs/SW:D!); 22 yd Flay range | Standard **14/3/34** (62.3% Hyjal: Mental Strength 2/5, IF 1/1, Shadow Reach 2/2, Early Demise 1/2, keeping Twilight Focus 3/3 + 4/5 Imp MB) or 16/0/35 parse build |
| **Shadow Gear & Swaps** | Bare 1H Mastersmith's Hammer + Mana Oil, Crown (`item=278615`, +3 Pierce), Tempest Talisman, Deadwalker Mantle, Endless Gleam, Rootsilk Cuffs, Shadowy Laced Handwraps, Maleki's w/ Mithril Spurs (`ench=464`), Royal Seal (F7!), Votive/Blessed healing rings | 7 bare slots + mounted Spurs; +3 Spell Piercing = **0.00% dmg** (1–5 truncated under 1% — must hit ≥6 for 2.49 EP!); missed 2H Spellblasting (+65 SP); skipped Rune of the Dawn (`item=19812`) & SP consumes | Equip 2H Staff (Key to the Kingdom `item=228166` w/ +5 Pierce / Soulrip Staff `item=278229`) + Spellblasting (`ench=7662`) + Wizard Oil (`ench=2627`); enchant all 7 slots (`ench=2544`, `ench=8218`, `ench=7665`, `ench=8492`, `ench=8737`); cross ≥6 Pierce; equip Weakness Analyzer (`item=272438`) + Vilebranch Icon + Rune of the Dawn + DPS rings |

</details>

<details>
<summary>Trash Activity & Dispel Breakdown (All 25 Pulls · 299.4 HPS / 146.9 DPS · 510 Casts)</summary>

22/25 active pulls (14 Holy, 8 Shadow, 3 AFK: F15, F33, F35): 350,970 trash healing (299.4 HPS) + 172,202 trash damage (146.9 DPS), 510 casts (26.1 CPM), 23 cancels, 10 clipped Flays, 209.6s gaps >2.5s, 3 dispels (F28 Mistrot), 1 Silence interrupt (F6 Wrath).

| Pull | Mob Group | Dur | Spec | Casts (CPM) | 1st Cast | Canc/Clip · Idle | Top Casts & Forensic Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | 54.4s | Sh | 25 (27.6) | `00:01.32` | 0/0 · 0.0s | MF R5:10, SW:P:4, MB:4 — Clean cadence (213.1 DPS) |
| **F4** | Druid of the Claw | 115.9s | Sh | 50 (25.9) | `00:01.55` | 2/4 · 12.1s | MF R5:19, SW:P:13, MB:7 — Multi-SW:P + Eureka!, 4 clips (322.0 DPS) |
| **F5** | Druid of the Claw | 25.7s | Sh | 12 (28.0) | `00:01.63` | 0/1 · 0.0s | MF R5:5, SW:P:3, Silence:1 — Solid burst (427.5 DPS) |
| **F6** | Druid of the Claw | 71.4s | Sh | 30 (25.2) | `00:02.88` | 0/3 · 8.6s | MF R5:13, SW:P:7, MB:6 — Clean Wrath Silence (440.6 DPS) |
| **F10** | Huntress | 3.2s | Ho | 1 (18.7) | `00:01.08` | 2/0 · 0.0s | FH:1 — Stray 3s pull |
| **F11** | Blackthorne Sentinel | 39.4s | Ho | 16 (24.4) | `00:04.36` | 1/0 · 7.4s | PW:S:4, GH:3, Renew:3 — 4.36s late pull |
| **F12** | Druid of the Claw | 38.9s | Ho | 21 (32.4) | `00:00.59` | 1/0 · 3.0s | Renew:12, PoM:3, FH:3 — High 32.4 CPM |
| **F13** | Druid of the Claw | 56.8s | Ho | 21 (22.2) | `00:06.12` | 0/0 · **23.0s** | Renew:15, PW:S:4, PoM:1 — 23.0s idle / 6.12s late |
| **F15** | Starsong / Elder | 11.7s | **AFK** | **0** (0.0) | — | 0/0 · 11.7s | **Zero casts on 11.7s pull** |
| **F16** | Starsong / Elder | 17.1s | Ho | 11 (38.5) | `00:01.75` | 0/0 · 0.0s | Renew:8, PW:S:2, PoM:1 — Peak trash 38.5 CPM |
| **F17** | Blackthorne Sentinel | 28.9s | Ho | 17 (35.3) | `00:02.14` | 0/0 · 0.0s | Renew:10, PW:S:3, PoM:2 — Clean 35.3 CPM |
| **F18** | Ancient Protector | 30.4s | Ho | 16 (31.6) | `00:00.59` | 1/0 · 3.4s | FH:7, PW:S:4, Renew:3 — Active tank healing |
| **F19** | Elder Frostsaber | 83.8s | Ho | 42 (30.1) | `00:06.16` | 1/0 · 12.4s | FH:18, Renew:14, PW:S:7 — 6.16s late (Shakin died `00:12.08`) |
| **F22** | Snow Giant | 159.4s | Ho | 68 (25.6) | `00:06.05` | **6/0 · 42.6s** | Renew:38, PW:S:13, PoM:6 — 42.6s idle & 6 cancels |
| **F23** | Stone Giant | 44.6s | Ho | 17 (22.9) | `00:02.44` | 1/0 · 11.1s | Renew:14, PoM:2, PW:S:1 — Light dmg (weave Holy Fire/Smite) |
| **F25** | Blackthorne Ranger | 34.5s | Ho | 16 (27.8) | `00:00.47` | 0/0 · 0.0s | Renew:7, PoH:3, PW:S:3 — Fast PoH on Rain of Arrows |
| **F26** | Snow Giant | 16.7s | Ho | 7 (25.2) | `00:03.39` | 2/0 · 6.2s | Renew:3, PW:S:1, IF:1 — Short pull |
| **F28** | Starsong / Elder | 111.9s | Ho | 55 (29.5) | `00:02.37` | 4/0 · 13.7s | Renew:15, FH:13, PW:S:7 — 3 Mistrot dispels, 1 FW, 2× Levitate (5.54s) |
| **F29** | Gloomlurker reset | 8.7s | Util | 2 (13.8) | `00:07.20` | 0/0 · 7.2s | PW:S:2 — Pull/reset snippet |
| **F33** | Underdusk Frenzy | 5.4s | **AFK** | **0** (0.0) | — | 0/0 · 5.4s | **Zero casts (Jet Lagg died `00:05.43`)** |
| **F35** | Underdusk Frenzy | 5.1s | **AFK** | **0** (0.0) | — | 0/0 · 5.0s | **Zero casts** |
| **F37** | Ancient Protector | 95.7s | Sh | 36 (22.6) | `00:03.72` | 1/1 · **21.4s** | MF R5:14, SW:P:11, MB:4 — Three 7–8s AFK gaps (366.2 DPS) |
| **F38** | Stone Giant | 26.2s | Sh | 12 (27.5) | `00:00.60` | 1/0 · 0.0s | MF R5:4, SW:P:3, MB:2 — Clean pull (439.3 DPS) |
| **F39** | Druid of the Claw | 52.8s | Sh | 23 (26.1) | `00:01.53` | 0/1 · 8.0s | SW:P:9, MF R5:7, MB:4 — 8.1s gap at `00:12.04` (360.7 DPS) |
| **F40** | Druid of the Claw | 33.9s | Sh | 12 (21.2) | `00:07.47` | 0/0 · 7.5s | SW:P:5, MF R5:4, MB:2 — 7.47s late arrival (430.5 DPS) |

</details>
