# Dis Enchanting — Affliction Warlock Barrow Deeps Review

**Verdict:** You nailed the 99.4%-meta 35/11/5 Affliction respec, led the raid in boss activity (95.86%, 98.96% on Sonya) with 97.3% Curse of the Elements uptime, zero mid-fight hard-cast Shadow Bolts, zero boss Drain Souls, and 36 clutch Felhunter trash purges/kicks. Four massive leaks trapped you at a 24 average parse (468.3 Boss DPS, 8% Chillhowl, 9% Sonya): clipping 71.5% of boss Wrack channels, casting Demonic Sacrifice zero times in 80 minutes, raiding with 0/10 enchants plus no dual-imbue weapon and level-27/31 gear anchors, and burning 89 boss Life Taps with zero Runes.

## Priority Fixes

1. **Let 6.0s Wrack channels finish instead of clipping 71.5% early (+64–150+ Boss DPS & -25 Life Taps):** **Proof:** You cut 118/165 boss Wrack (`sp=1316697`) casts short before 4.5s (29 for Shadow Trance, 50 for DoTs, 21 for Life Tap incl. 5 straight on F10 `1:11.83–1:44.78`, 9 self-clips, 7 items incl. `3:09.79→3:10.06` Mana Pot F10 & `0:27.81→0:28.62` AW F34), yielding 2.62 ticks/cast (432/930 max) vs. #1s' 3.64–4.60—deleting ~294+ direct ticks (~86.7k raw dmg), DoT half-tick acceleration, and ~18–22k mana. **Fix:** Bind `/cast [nochanneling:Wrack] Wrack`, pop items strictly between channels, and follow `aff_wrack.apl.json`'s `interruptIf` (clip only after ≥2 ticks when Corruption or Bane of Agony drops—never for Siphon Life, Shadow Trance, or Life Tap).
2. **Press Demonic Sacrifice on your IMP—NOT Succubus—plus indoor Doomguard (+60–155 Boss DPS):** **Proof:** You spent 11 Demo points on Demonic Sacrifice (`sp=18788`) and cast it 0 times in 80 minutes, keeping Felhunter Zhaadrom (28.5–41.5 DPS melee, 61.2% hitting totems on F21) out across 7 zero-utility bosses while 100% of #1 35/11/5 parses sacrificed Imp (and #1 Chillhowl added indoor Doomguard for +78.7 DPS). **Fix:** Remember Classic+ Forever flipped 2004 demons—sacrifice **Imp** for Burning Shadow (`sp=18789`, +15% Shadow, 2 hr; Succubus gives Fire `sp=18791`) on all zero-utility bosses, keep Felhunter strictly for F20 Blackmaw and F27–F40 Vor'danaar trash, and drop indoor Doomguard on Chillhowl/Sonya (save outdoor Inferno `sp=1122` for Hyjal).
3. **Enchant all 10/10 bare slots and dual-stack Wizard Oil + Major Spellstone (+160–166 Shadow SP & +2% Haste):** **Proof:** Zero permanent enchants across 16 slots (including ilvl 70 Tempestwing Circlet `item=278280` & Soul Harvester `item=20536`, `temp=NONE` despite 2× Create Firestone `sp=17953`) left every #1 DoT tick hitting 1.75×–2.38× harder than yours (Wrack 273–344 vs. 495–618), even though #5 Well parses wore your exact Soul Harvester with enchants. **Fix:** Enchant Soul Harvester +65 SP (`ench=7662`), dual-stack **Wizard Oil** (`item=20750`, `temp=2627`, +24 SP) + **Major Spellstone** (`item=13603`, `temp=8061`, +21 Shadow SP/+2% Haste; Major Firestone `item=13701` on Tangleclaw Hellfire), and enchant all 9 armor/jewelry slots before next pull.
4. **Replace ilvl 32–52 gear anchors and patch 0% gear Spell Hit (24 boss resists!):** **Proof:** Wearing level-27 Ephemeral Grips (`item=273034`), level-31 Berylline Pads (`item=4197`), green ilvl 48 Band of the Unicorn (`item=7553`), and 0% gear Hit (12% miss under Forever's 17% cap minus 5/5 Suppression `sp=18174`) caused 24 boss resists (9 Wrack, 7 BoA, 5 Corr, 3 SL, 1 `0:09.79` BoD F10, 1 SB) and forced `1.50s` double-casts on every boss (`0:49.17` F4, `2:15.35` F10, `1:41.33` F18). **Fix:** Upgrade to Felcloth Gloves (`item=18407`), Burial Shawl (`item=18681`), Don Mauricio's (`item=22433`), Robe of the Void (`item=14153`), 2pc T1 (+1% Hit `sp=1300966`, skip 5pc), Royal Seal (`item=18467`, 70.6% Top-20), and Wild God's Blessing (`item=291869`, 50% Beasts).
5. **Cut Life Tap bloat by 65%, abuse post-Wrack 5SR regen, and pack Demonic/Dark Runes (+23–35k Boss Dmg):** **Proof:** You spent 89 boss GCDs (133.5s, 14.7% of casts) Life Tapping vs. 32 across all eight #1 parses combined—with 38/89 (42.7%) cast >40% mana (8/8 on Del'lynar incl. `0:55.57` at ~81%, 8/9 on Torment, `4:30.73` 1.44s pre-kill on Sonya), 13 multi-tap chains (4× `1:26.13–1:30.64` F21), and 0 Runes all raid. **Fix:** Pop off-GCD Demonic/Dark Runes (`item=12662`/`item=20520`) on CD, tap strictly below 35% mana right after a completed 6.0s Wrack (Life Tap `sp=11689` scales w/ Spirit and never triggers the 5SR!), and finish fights near 0% mana.
6. **Stop wasting 11 Shadow Trance procs and protect Weakness Analyzer's 20s periodic loophole (+22k+ Dmg):** **Proof:** You let 11 Shadow Trance procs expire (0/2 on F21 Tangleclaw for 20.0s, 2 on F4, 1 on F34, 6 on trash), clipped Wrack 29× with instant SBs (0.81–1.05s avg hold vs. #1s' 2.3–3.3s), and risked shattering Analyzing Weaknesses (`sp=1291101`, +5% Crit 20s until a non-periodic crit). **Fix:** Finish Wrack first inside Trance's 10s window, capture every proc, and HOLD Shadow Trance whenever Analyzing Weaknesses is active unless Trance has ≤1.5s left.
7. **Stop burning 33.6s of Chillhowl opener on excluded Deepscar Seer and stop CoE-padding Gallows (+90+ DPS F26):** **Proof:** On F26 Chillhowl (8% parse), your first 15 casts (`0:00.28–0:33.57`, incl. 2 Trance SBs & 2× 24s BoAs) hit WCL-excluded Deepscar Seer, leaving 0 Corr/SL on Chillhowl until `0:43.6`; on F10 you spent 17 GCDs (`2:27.44–3:25.03`, incl. 5× 5m CoE & 2× 30s SL) on short-lived Coiled Gallows (12.30% share vs. Progress 1.49%). **Fix:** Kill Seer pre-pull (or let Zhaadrom kick/purge while your first 4 GCDs land on Chillhowl), and break cocoons with instant SB/Death Coil/direct Wrack—never 5m CoE.
8. **Delete 5–6× pre-Hellfire CoE tab-spam in a zero-Mage raid (+45.6k Dmg on F21 Tangleclaw alone!):** **Proof:** You cast 129 trash CoEs (18.7% of trash casts, e.g. 15× on F16) and 10 Rumbler CoEs on F21 (`1:04.55–1:10.55`, `1:39.76–1:48.76`), delaying Hellfire 9.0–10.5s and dealing 33,434 Hellfire dmg vs. #1 Jtp One's 79,058 (1 CoE total) on an identical `2:28` kill. **Fix:** Cast CoE strictly on bosses and >30s elites; on 3+ clumped adds give tanks 2s then channel full 15s Hellfires (+Oil of Immolation & Sapper/SAF-T Dynamite).
9. **Sync 5m/6m trinkets, 2m potions, and Bane of Doom timing across bosses (+45–75 Boss DPS):** **Proof:** Trash pops on F9, F20 (`4:02.52`), and F39 (`1:13.23`) locked EotB (`sp=1287840`, 5m CD) out of Khalith/Tangleclaw/Sonya opener; you skipped Weakness Analyzer (`item=272438`, 6m CD) on F4/F18/F26, skipped Spellblasting Potion (`sp=1251932`, 2m CD) on F26/F37 (missed 2nd/3rd on F10/F21/F34/F41), dropped Darlissa BoA for 54.2s on F37 (`0:24.27→1:18.52`), and dumped `3:12.04` Amp Curse + 4 BoAs (`3:37.60–3:42.10`) into 99%-DR Sonya. **Fix:** Hold trinkets 5m pre-boss, wait until `0:06` (all 3 DoTs up!) to pop AW + Spellblasting (`+2:06`/`4:06`), pre-pot `-120s` Elemental Purging (`sp=1252558`) on Well, plant Bane of Doom (`sp=603`) on Sonya at `~3:10` (pops post-Avatar `~4:10` for 4.4–8.8k+), and cast 3× BoD on Khalith.
10. **Stop trash Rank-1 Drain Soul, call for Hellfire PW:S, and survive 76-HP overkills (+trash pace & 0 deaths):** **Proof:** You channeled 26 Drain Soul R1 (`sp=1120`, 338 total dmg over ~54s) on trash while spending ~12 shards all raid, ate 101.6k Hellfire self-burn + 47.6k Glaive (`sp=1300342`) bounces with only 1 PW:S (3.3s), and died on F10 at `3:25.56` to a 76-HP overkill (4,950 Arrax crit at 4,874 HP) 3.5s after a `3:22.03` reflex Life Tap with Healthstone (`sp=11732`) & Death Coil (`sp=17926`, 0 casts all raid) unused. **Fix:** Pre-farm 20–24 shards, multi-dot 2–3 mob Vor'danaar packs from 30 yd (request PW:S before Hellfire), never Life Tap when a tank drops, and bind Healthstone + Death Coil (also your `<2.5s` APL finisher!).

## What You Nailed

- **97.3% Boss Curse of the Elements (`sp=1311680`) Uptime:** Applied within `2.98–4.77s` on single-target pulls (93.7%–99.8% across all 8 bosses)—the exact right Forever Curse when a Druid maintains Faerie Fire (`sp=9907`, which overwrites CoR `sp=11717`).
- **Raid-Leading Activity (95.86% Boss, 98.96% Sonya) & Zero Bad Habits:** Respec'd into exact 35/11/5, fired 71/71 Shadow Bolts exclusively as instant Nightfall procs (0 mid-fight hard-casts), cast 0 boss Drain Souls, wove 7 Shadow Wards (54.1%) on Sonya, and posted 0 trash deaths.
- **Clean Primary DoT Expiry Timing:** Let Bane of Agony (`sp=11713`) finish its 1.5× final third (`24.09–25.56s`) and refreshed Corruption (`sp=11672`) cleanly (`18.11–19.93s`) with almost zero premature clipping.
- **Strong Core Buffs & Active Trash Pet Control:** Maintained 100% Supreme Power (`sp=17628`), Shadow Power (`sp=11474`), Greater Arcane (`sp=17539`), Mongoose (`sp=17538`), Well Fed (`sp=1249520`), Soulstones on healers, and piloted Zhaadrom to 26 enemy purges (11 Bloodlust, 13 Renew, 2 Regrowth), 4 dispels, and 6 Spell Locks.

## Boss & Trash Scorecard

| Fight | Encounter | Dur | DPS | Parse | #1 Bench | Active | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4** | Well of Sorrow | 2:08 | **686.0** | 42 | 1,345.5* | 96.1% | 12/17 Wrack clips; 0 AW; Pot `@1:48.88`; 2 Trance lost |
| **F10** | Khalith | 3:46 | **472.8** | 11 | 1,134.0 | 94.8% | 26/28 Wrack clips (1.96 t/c); 18 LTs; 17 Gallows GCDs; 76-HP death |
| **F18** | Amethrax | 2:11 | **521.4** | 20 | 1,049.0 | 96.8% | 12/19 Wrack clips; 0 AW; 6/9 LTs >40%; 5 boss resists |
| **F21** | Elder Tangleclaw | 2:28 | **590.9** | 55 | 1,156.6 | 95.3% | 10 Rumbler CoEs (-45.6k Hellfire); 0/2 Trance; 4× LT chain |
| **F26** | Chillhowl | 2:44 | **348.9** | 8 | 1,218.3 | 84.3% | 33.6s opener on excluded Seer; 0 AW; 0 Pot; 15/24 clips |
| **F34** | Del'lynar Songwood | 2:39 | **428.7** | 28 | 876.9 | 97.0% | 8/8 LTs >40% (`0:55.57` ~81%); `0:28.62` AW broke Wrack |
| **F37** | Torment of Sayaad | 2:14 | **419.0** | 21 | 1,071.0 | 97.1% | 15/18 Wrack clips (1.72 t/c); 54.2s BoA drop; 8/9 LTs >40%; 0 Pot |
| **F41** | Sonya Darkhallow | 4:32 | **389.3** | 9 | 805.4 | 99.0% | 30.8% Wrack vs #1 60.1%; 17 LTs (`4:30.73`); 4 BoAs into DR |
| **BOSS** | **All 8 Bosses** | **22:42** | **468.3** | **24** | **992.2**† | **95.9%** | **638.1k; 118/165 Wrack clips; 0 Imp Sac; 0/10 enchants; 89 LTs** |
| **TRASH** | **All 34 Pulls** | **29:13** | **437.7** | — | — | **74.4%** | **766.8k (48.5% Hellfire); 129 CoEs; 26 R1 Drain Souls; 36 pet plays** |

*\*Well #1 Obban ran 30/0/21 SM/Ruin (1,345.5); #1 35/11/5 Podadoe hit 1,297.2 (#1 Demo 1,617.9, Destro 1,502.2). On the other 8/9 bosses, 35/11/5 Affliction is #1 Warlock (#3 overall Del'lynar, #5 Torment, 20/20 Umbrinoth). †Zone 3003 Affliction Top-20 median.*

## Opener & Prep Checklist

**Sim APL Opener (`aff_wrack.apl.json`):** `-120s` Elemental Purging (`item=250954`, Well) → `-60s` Imp **Demonic Sacrifice** (`sp=18789`, +15% Shadow), Demon Armor, **Wizard Oil + Major Spellstone** stacked, hold 5m/6m trinkets on pre-boss trash → `-3.0s` hard-cast 1 **Shadow Bolt R9** (`sp=11661`) → `0:00` **CoE** (`sp=1311680`) on boss (+ EotB `sp=1287840` while 0% gear Hit) → `0:01.5` **Amp Curse** (`sp=18288`, ONLY snapshotting spell!) + **Bane of Agony** (`sp=11713`) (+ **Bane of Doom** `sp=603` on 2nd boss) → `0:03.0` **Corruption** (`sp=11672`) → `0:04.5` **Siphon Life** (`sp=18881`) → `0:06.0` **Weakness Analyzer** (`item=272438`) + **Major Spellblasting** (`sp=1251932`) → full 6.0s **Wrack** (`sp=1316697`, hold Trance during AW!). **Opener Grade: D+.**

| Window | Textbook `aff_wrack.apl.json` | Dis Enchanting Log Receipts (`GDajkbXBRAv4wfgd`) | Grade |
| :--- | :--- | :--- | :---: |
| **`-120s` / `-60s`** | Elemental pre-pot (F4), Imp Sac (`sp=18789`), dual imbue, save trinkets | 0 Elemental pre-pots; 0 Imp Sacs; `temp=NONE`; burned EotB on F9/F20/F39 | F |
| **`-3.0s` Pre-Cast** | Hard-cast 1 Shadow Bolt R9 (`sp=11661`) for free hit + ISB roll | 0 pre-cast Shadow Bolts across all 8 bosses | D |
| **`0:00` Target/CoE** | CoE on boss (+ EotB while under Hit cap) | Clean 2.98–4.77s on 5 bosses; F26 spent `0:00.28–0:33.57` (15c) on Seer | C- |
| **`0:01.5–0:04.5`** | Amp Curse + BoA → Corr → SL (3 Soul Siphon stacks) | F4 Amp expired (`0:24.97` BoA); F10/F18 Amp missed; early Corr/SL resists | C- |
| **`0:06.0` Burst** | Dynamic AW + Spellblasting after 3 DoTs → full 6.0s Wrack | Skipped AW (F4/F18/F26) & Pot (F26/F37); `0:28.62` AW & `0:19.5` LTs broke Wrack | D |

| Prep Category | Current Setup | Upgrade / Forever Rule |
| :--- | :--- | :--- |
| **Weapon & Imbues** | Bare Soul Harvester (`item=20536`, `temp=NONE`) | **+65 SP** (`ench=7662`, budget `ench=8211` +55; skip Revelation `ench=8217`) + dual-stack **Wizard Oil** (`item=20750`, `temp=2627`, +24 SP; Brilliant `item=20749` is P2) + **Major Spellstone** (`item=13603`, `sp=1237159`, `temp=8061`, +21 Shadow/+2% Haste; **Major Firestone** `item=13701`/`temp=1825` on Tangleclaw) |
| **Armor Enchants** | 0 / 10 permanent enchants | Wrist **+16 SP** (`ench=7665`), Head/Legs **+8 SP** (`ench=2544`), Neck **+6 SP** (`ench=8218`), Chest/Hands **Mystic Rugged** (`item=252487`, `ench=8492`, +6 SP; skip Haste `ench=931`), Feet **Speed +8%** (`ench=8737`, not nerfed `ench=911`) or `ench=8492`, Cloak **+5 All Res** (`ench=1888`), Shoulders **+5 Res** (`ench=2486`/`ench=2483`/`ench=2488`) |
| **Consumables** | 100% Supreme/Shadow/Arcane/Mongoose/Well Fed; 0 Runes | Add **Demonic/Dark Runes** (`item=12662`/`sp=16666`, `item=20520`/`sp=27869`), **Major Spellblasting** (`item=250937`/`sp=1251932`, 2m CD), `-120s` **Elemental Purging** (`item=250954`/`sp=1252558`, Well/Tangleclaw), **Elixir of Fire Power** (`item=6373`/`sp=7844`, +10 Fire), **Sapper/SAF-T Dynamite** (`item=10646`/`sp=13241`, `item=260814`/`sp=1269282`, 0 Eng), **Phalanx** (`item=250329`/`sp=1250920`), **Rumsey** (`item=21151`/`sp=25804`), **Cerebral Cortex** (`item=8423`/`sp=10692`), **LIP** (`item=3387`) |
| **Trinkets & Pet** | EotB (`item=13968`, 5m) + Weakness Analyzer (`item=272438`, 6m); Felhunter 8/8 | Keep **Weakness Analyzer** (94.4% Top-20); farm **Royal Seal** (`item=18467`, 70.6%, +18/+36 Demons) + **Wild God's Blessing** (`item=291869`, +53 Beasts, 55% Chillhowl/45% Khalith; no Hyjal trinkets indoors). Sacrifice **Imp** (`sp=18789`) on bosses + indoor **Doomguard** |

## Deep-Dive Forensic Receipts

<details>
<summary>16-Slot ilvl 55 Gear Audit (Zero Swaps F4→F41 · 300 Int · 269 Spi · 2.0% Gear Crit · 0% Hit)</summary>

Crit Rating sat at 28 (2.0% at Forever's 14/1%) vs. #1s' 56–91 (4.0%–6.5%). Aim for 4%–8% Hit naturally toward Forever's 12% gear cap (17% - 5/5 Suppression `sp=18174`; 0% miss floor). Never chase 5pc Demonheart (-3.5% vs. offset BiS).

| Pri | Slot | Equipped (All `ench=NONE`) | Status | Pre-BiS & Phase 1 Raid BiS Upgrades |
| :---: | :--- | :--- | :--- | :--- |
| **1** | Hands | Ephemeral Grips (`item=273034`, 32) | Critical (L27) | Felcloth Gloves (`item=18407`) → Distant Self (`item=278971`) / Demonheart (`item=280888`, 2pc T1) / Mirewoven (`item=278413`) |
| **2** | Shoulder | Berylline Pads (`item=4197`, 36) | Critical (L31) | Burial Shawl (`item=18681`) / Felcloth (`item=14112`) / Demonheart (`item=273942`/`item=280882`) → Deepburn (`item=278946`) |
| **3** | Finger 1 | Band of the Unicorn (`item=7553`, 48) | Critical (L43 green) | Don Mauricio's (`item=22433`) / Rune Band (`item=22339`) / Channeler's (`item=272406`) → Signet (`item=278981`) + Bound Wyrm (`item=278395`, +28 Demons) |
| **4** | Chest | Robes of Servitude (`item=20530`, 52) | Weak (L50 quest) | **Robe of the Void** (`item=14153`, P1 BiS) / Winter Night (`item=14136`) / Darlissa's Embrace (`item=278964`, +35 Demons) |
| **5** | 2H Staff | Soul Harvester (`item=20536`, 52) | Bare (+24 Shad) | Enchant +65 SP + dual imbue now (#5 Well Mace Doomer 1,246.6 & #5 Demo Pepega 1,517.7 wore it!); → Headmaster's (`item=13937`)/Ogre Magi (`item=18534`) → Parallax (`item=278671`)/Soulrip (`item=278229`) |
| **6** | Wand | Tidesong Wand (`item=276735`, 52) | Weak | Skul's (`item=13396`) / Bonecreeper (`item=13938`) → Sorrow's Reflection (`item=278667`) / Forgotten Wails (`item=278226`) |
| **7** | Wrist | Magister's Bindings (`item=16683`, 57) | 0 base SP | Sublime (`item=18497`) → Dryad's (`item=19595`) / Moonwake (`item=278210`) + `ench=7665` |
| **8** | Legs | Dreadmist Leggings (`item=16699`, 61) | Low SP, 0 Hit/Crit | Enchant `ench=2544`; → Torment (`item=22342`) → Dreadspun (`item=278934`) / Overwhelming Power (`item=279495`) |
| **9** | Feet | Kayser's Boots (`item=22231`, 61) | Unenchanted | Enchant `ench=8737`/`ench=8492`; → Omnicast (`item=11822`) / Demonheart (`item=280889`) / Shriekstep (`item=278463`) |
| **10** | Waist | Thuzadin Sash (`item=18740`, 61) | Solid Pre-BiS | Belt of the Archmage (`item=18405`) + swap Webwoven Sash (`item=278659`, +28 Beasts) |
| **11** | Back | Archivist Cape (`item=13386`, 61) | Unenchanted | Enchant `ench=1888`; → Arcanoweave (`item=272411`) → Black March (`item=278917`) / Astral Veil (`item=278539`) |
| **12** | Trinket 1 | Eye of the Beast (`item=13968`, 63) | 1.7% Top-20 | Keep until Hit improves → Royal Seal (`item=18467`, 70.6%) + Wild God's Blessing (`item=291869`, 50% Beasts) |
| **13** | Finger 2 | Songstone of Ironforge (`item=12543`, 60) | Good Pre-BiS | Keep as Ring #2 |
| **14** | Neck | Nacreous Shell (`item=22403`, 61) | Good (bare) | Enchant `ench=8218` (+6 SP); later King's Covenant (`item=278495`) / Orb of Darkmoon (`item=19426`) |
| **15** | Trinket 2 | Weakness Analyzer (`item=272438`, 65) | Locked BiS (94.4%) | Keep permanently; never skip on bosses |
| **16** | Head | Tempestwing Circlet (`item=278280`, 70) | P1 Raid BiS (bare) | Enchant `ench=2544` (+8 SP) immediately |

</details>

<details>
<summary>Boss Tick Scaling vs. #1 Parses + Cooldown Execution Audit (All 8 Bosses)</summary>

#### Per-Tick Damage Gap (Dis Enchanting vs. #1 Affliction)

| Boss | Corruption Tick | Bane of Agony Tick | Wrack Tick | Siphon Life Tick | Shadow Bolt Hit |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **F4** Well | 259.4 vs **402.2** (1.55×) | 209.4 vs **386.3** (1.84×) | 343.9 vs *(SM/Ruin)* | 100.0 vs **145.4** (1.45×) | 1,047 vs **1,987** (1.90×) |
| **F10** Khalith | 244.9 vs **458.4** (1.87×) | 173.1 vs **318.1** (1.84×) | 293.7 vs **618.2** (2.10×) | 90.2 vs **148.9** (1.65×) | 863 vs **1,597** (1.85×) |
| **F18** Amethrax | 232.5 vs **443.8** (1.91×) | 196.2 vs **343.4** (1.75×) | 279.7 vs **581.1** (2.08×) | 90.2 vs **157.8** (1.75×) | 955 vs **1,736** (1.82×) |
| **F21** Tangleclaw | 236.0 vs **419.5** (1.78×) | 204.5 vs **318.5** (1.56×) | 300.1 vs **573.5** (1.91×) | 90.7 vs **136.8** (1.51×) | 0 vs **1,822** |
| **F26** Chillhowl | 209.0 vs **490.8** (2.35×) | 176.5 vs **420.9** (2.38×) | 296.7 vs **560.1** (1.89×) | 87.6 vs **156.7** (1.79×) | 765 vs **2,194** (2.87×) |
| **F34** Del'lynar | 252.1 vs **446.1** (1.77×) | 186.4 vs **340.7** (1.83×) | 285.4 vs **554.1** (1.94×) | 94.7 vs **149.8** (1.58×) | 822 vs **1,674** (2.04×) |
| **F37** Torment | 214.9 vs **412.2** (1.92×) | 178.6 vs **322.2** (1.80×) | 272.7 vs **494.8** (1.81×) | 96.1 vs **131.8** (1.37×) | 801 vs **1,469** (1.83×) |
| **F41** Sonya | 224.5 vs **334.0** (1.49×) | 163.3 vs **250.8** (1.54×) | 316.6 vs **439.7** (1.39×) | 97.8 vs **118.5** (1.21×) | 861 vs **1,251** (1.45×) |

#### Boss Cooldown & DoT Uptime Audit (Verified Forever CDs: EotB 5m · AW 6m · Pot 2m · Amp Curse 3m)

| Boss | CoE / Corr / BoA / SL | Wrack (t/c, clip) | EotB (5m) | AW (6m) | Pot (2m) | Amp Curse (3m) | LTs (>40% Mana) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F4** Well | 97.7 / 98.7 / 94.0 / 70.5% | 17→49 (2.88, 12) | 1/1 (`1:36.79`) | **0/1** | 1/1 (`1:48.88`) | Expired (`0:00`) | 7 (2) |
| **F10** Khalith | 93.7 / 95.0 / 65.5 / 85.7% | 28→55 (1.96, 26) | **0/1** (F9) | 1/1 (`-3.8s`) | **1/2** (`1:05.49`) | **1/2** (`2:14.90` miss) | 18 (2) |
| **F18** Amethrax | 97.4 / 93.1 / 91.3 / 89.1% | 19→63 (3.32, 12) | 1/1 (`0:00.47`) | **0/1** | 1/1 (`0:04.94`) | 1/1 (`1:40.02` miss) | 9 (6) |
| **F21** Tangleclaw | 96.9 / 83.6 / 81.0 / 60.7% | 11→40 (3.64, 6) | **0/1** (F20) | 1/1 (`0:43.28`) | **1/2** (`0:06.23`) | 1/1 (`1:21.64`) | 11 (4) |
| **F26** Chillhowl | 99.8 / 92.4 / 97.5 / 93.2% | 24→58 (2.42, 15) | 1/1 (`0:43.61`) | **0/1** | **0/2** | 1/1 (`0:47.89`) | 10 (5) |
| **F34** Del'lynar | 97.4 / 90.3 / 90.3 / 92.3% | 20→58 (2.90, 13) | 1/1 (`0:01.09`) | 1/1 (`0:28.62` clip) | **1/2** (`0:05.06`) | 1/1 (`0:01.09`) | 8 (**8/8**) |
| **F37** Torment | 96.4 / 94.7 / 52.0 / 88.0% | 18→31 (1.72, 15) | 1/1 (`-1.1s`) | 1/1 (`0:32.04`) | **0/1** | 1/1 (`0:00.27`) | 9 (**8/9**) |
| **F41** Sonya | 98.7 / 86.3 / 91.5 / 90.3% | 28→78 (2.79, 19) | 1/1 (`1:20.47`) | 1/1 (`2:42.34`) | **1/3** (`0:03.69`) | 2/2 (`0:00.58`, `3:12.04`) | 17 (3) |

*#1 Benchmarks: F10 Theloon Pump (3 LT+Rune), F18 Suprême Doom (2 LT+Rune), F21 Jtp One (7 LT+Rune+92.4% Elemental Purging, 5 Hellfires 44.4s/315 hits = 79.1k vs. Dis 30.7s/134 hits = 33.4k), F26 Gogosy Quzbis (1 LT+Rune+Doomguard 7,906/78.7 DPS), F34 Max Verstappen (6 LT+Rune, 15c→69t Wrack 4.60 t/c, 52.01% vs. 39.03%), F37 Reck Skilgannon (0 LT+Rune+Pot, 13c→57t 4.38 t/c, 56.33% vs. 27.16%, 12,574 BoD crit, 90.46% BoA), F41 Fear Thefearless (13 LT, 60.11% Wrack vs. 30.82%; Progress 74.99%).*

</details>

<details>
<summary>Complete Felhunter (Zhaadrom) Utility Audit Across All 42 Fights (7 Spell Locks · 33 Devour Magics)</summary>

Zero boss utility on 7/8 bosses (F4, F10, F18, F21, F34, F37, F41), where Zhaadrom dealt 28.5–41.5 DPS melee (29%–57% glancing, 4%–22% avoid). Exact Forever Sacrifice map: Imp → Burning Shadow (`sp=18789`, +15% Shadow, 2 hr), Succubus → Touch of Fire (`sp=18791`, +15% Fire), Voidwalker → Fel Energy (`sp=18792`, 2% mana/4s), Felhunter → Fel Stamina (`sp=18790`, 3% HP/4s).

| Fight | Spell Lock (7) | Devour Magic (33) | Combat Impact & Pet Routing Verdict |
| :--- | :---: | :---: | :--- |
| **F1** Fungal (Trash) | 0 | 2 (`0:48.71` Mega, `0:56.84` Maes) | 2/2 dispels of Lunar Cascade (`sp=1283850`) |
| **F4/F10/F18** (B1–B3) | 0 | 0 | Zero utility (38.8 / 29.4 / 41.5 DPS); keep **Imp Sacrificed** (`sp=18789`) |
| **F19** Blackmaw (Trash) | 1 (`1:15.59` Augur) | 0 | Kicked SB Volley (`sp=1299896`); top speedruns skip pack |
| **F20** Blackmaw Ursa (4:18) | 3 (`1:02.23`, `1:38.51`, `2:55.70`) | 12 (11 purges, 1 whiff `@3:27.27`) | **MVP Pull:** 2× Banish (`sp=1308855`), 1× HW (`sp=1299958`), 11× Bloodlust (`sp=1299956`) |
| **F21** Tangleclaw (B4) | 0 | 0 | 35.0 DPS (61.2% / 3,173 of 5,184 dmg on totems); **Imp Sac** (or Succubus Hellfire) |
| **F24** Frost Giant (Trash) | 0 | 1 (`0:06.94` self) | Stripped Frost Nova (`sp=1300193`, 0.1s uptime) |
| **F26** Chillhowl (B5) | 1 (`0:04.92` Seer) | 2 (`0:06.89`, `0:15.50` Seer) | Only boss value (Regrowth `sp=1300581`); kill Seer pre-pull → **Imp Sac + Doomguard** |
| **F27** Huntress (Trash) | 0 *(Vro `@0:27` PoH)* | 3 (`0:06.67`, `0:16.16`, `0:25.64`) | 3× Renew (`sp=1300352`) purges off Priestess |
| **F28 / F36 / F39** Jailer | **0 (missed)** | **0 (missed)** | Zero casts across 60.7s (F28), F36, & 114.6s (F39) Vor'danaar pulls |
| **F30** Jailer (Trash) | 1 (`0:33.96` Priestess) | 3 (`0:11.59`, `0:19.75`, `0:29.32`) | Kicked PoH (`sp=1334652`) + 3× Renew purges |
| **F31 / F33** (Trash) | 1 whiff (`0:13.46` F33) | 1 whiff (`0:07.28` F31 Eg Bert) | F33 missed Plague Mind (`sp=1303209`) by 0.01s after Earth Shock (`0:13.45`) |
| **F32 / F40** Vor'danaar | 0 *(Vro kicked PoH)* | 7 (3 on F32 `0:04.62–0:22.84`; 4 on F40) | Clean Renew purges on Priestess/Huntress (`0:04.48–0:31.62` F40) |
| **F35** Oghma (Trash) | 0 *(Vro 2× Tranq)* | 0 | Missed Oghma Tranquility (`sp=1324542`) kicks |
| **F34 / F37 / F41** (B6–B8) | 0 | 2 on F37 (`0:29.27` whiff, `1:52.93` self) | Self Stormstrike (`sp=17364`) negligible vs. +15% Shadow; **Imp Sac** + **Doomguard** |

</details>

<details>
<summary>0.01s Forensic Receipts: Wrack Clips, Resists, Life Taps, BoD Coexistence, Trash Hellfire & F10 Death</summary>

- **Wrack Self-Clips (9):** F4 `1:27.78→1:29.26` (1.48s); F10 `1:59.78→2:02.13` (2.35s) & `2:30.45→2:31.95` (1.50s); F18 `1:45.83→1:47.33` (1.50s); F21 `1:32.14→1:33.64` (1.50s); F26 `1:44.04→1:45.54` (1.50s) & `2:31.87→2:34.54` (2.67s); F37 `0:51.32→0:53.66` (2.34s); F41 `2:54.16→2:55.67` (1.51s). Clean full-channel proofs: F4 `0:05.98→0:12.07→0:18.20`; F41 `0:06.58→0:12.65`, `1:10.42→1:16.48`, `2:16.55→2:22.61`, `2:30.32→2:36.38`.
- **0%-Hit Forced Recasts:** F4 `0:49.17→0:50.69` BoA; F10 `0:09.79` BoD miss (60s CD lost; landed `1:14.82` for 4,411; skipped 3rd `@2:15`), `0:20.29→0:21.79` SL, `0:33.97→0:35.46` Corr, `2:14.90` Amp + `2:15.35→2:16.85` BoA; F18 `0:35.43→0:36.93` SL, `0:38.44→0:39.93` Corr, `1:40.02` Amp + `1:41.33→1:42.83` BoA, `1:55.64→1:57.13` Corr; F34 `0:21.15→0:22.66` Corr; F37 `1:24.62→1:26.12` Corr.
- **High-Mana Life Tap Receipts (5,742 Pool, 100% GBoW, 92%–100% JoW 7/8 Bosses):** F34 `0:19.65` (~68%, broke Wrack 1.50s), `0:29.31` (~65%), `0:42.67` (~55%), `0:44.16` (~69%), `0:55.57` (~81%), `1:08.00` (~77%), `1:30.97` (~71%), `2:21.35` (~41%, ended ~55% mana); F37 `0:19.46` (~62%) & `0:29.22` (~69%, both broke Wrack 1.50s, ended ~40%); F21 `0:28.60+0:30.11` (~61%→75%) & 4× chain `1:26.13–1:30.64`; F18 `0:32.44` (~64%) + `1:10.94–1:39.83` (52%–66%, ended ~33%); F26 3× chains `0:49.63–0:54.15` & `2:23.42–2:26.43`; F41 3× chain `3:25.54–3:28.55`, `4:25.53` Demon Armor clip (6.6s left), `4:30.73` LT clip (1.44s pre-`4:32.17` kill).
- **Bane of Doom (`sp=603`) + CoE Coexistence & Sonya Avatar Trick:** F37 proved 1 Bane + 1 Curse coexist (`0:01.77` BoD + `0:14.96` CoE on Ravus; BoD popped `1:01.77` & `2:02.66` for 4,412 each = 8,824 / 15.73% dmg, 89.64% uptime). Keep BoA on primary Wrack targets (BoD gives no Soul Siphon or half-ticks: BoA ~8–9k/60s now, 14–19.2k BiS vs. ~5.3k expected BoD). On F41 Sonya, Avatar spawns `3:16.59` (~99% DR until `~4:01`; BoA Min=1, Corr Min=2): plant BoD on Sonya at `~3:10` and save Amp Curse + BoA for Avatar at `3:18`.
- **Shadow Trance (82 Total, 4.7% Rate on 1,100 Boss Ticks = 668 Corr + 432 Wrack):** Hold times were 0.81s F18 (7.3s/9), 1.02s F37 (6.1s/6), 1.05s F26 (4.2s/4) vs. #1s' 2.3–3.3s (16.5s/7 Khalith, 7.3s/3 Amethrax, 13.2s/4 Torment, 40.8s/13 Sonya). Crits proc personal, charge-free Shadow Vulnerability (`sp=17794`, +20% Shadow 12s).
- **Trash Hellfire & F10 Death (`3:25.56`):** 42 trash Hellfires averaged 10.2/15 ticks (428 self-ticks, 101,605 self-dmg; clipped F28 7.28s/4.31s, F32 4.62s/6.08s, F27 8.45s, F35 9.56s, F21 7.19s eating 17 melee + 6 crushes + Dazed; 74 Glaives = 47,604 dmg). On F10 (`3:21.93`), Eg Bert died and Blight hit 900 (1,022 PW:S absorbed) leaving Dis at 5,295/6,324 HP (83.7%, 56,650 Arrax threat); `3:22.03` reflex Life Tap (-~660 HP at ~31% mana) → `3:23.52` SL + `3:25.03` Wrack on Gallows → `3:25.54` Arrax melee-crit 4,950 at 4,874 HP (76 overkill) with Major Healthstone (`sp=11732`, 1,200–1,440 HP; used on F26/F37/F41) & Death Coil R3 (`sp=17926`, 460+21.4% SP, 100% heal) untouched.

</details>
