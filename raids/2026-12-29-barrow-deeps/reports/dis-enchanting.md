# Dis Enchanting — Affliction Warlock Deep-Dive Raid Review
**Report:** `GDajkbXBRAv4wfgd` — *The Barrow Deeps* (Zone 3003, 10-Man, Classic+ Forever Server)  
**Player:** **Dis Enchanting** (Source ID `2`, Affliction Warlock `35 / 11 / 5`, Item Level `55`, Pet: Felhunter `Zhaadrom` ID `9`)  
**Scope:** All 8 Boss Kills (`22:42` boss combat, 0 boss wipes; Umbrinoth not attempted) + All 34 Trash Pulls (`29:13` trash combat)

---

## 1. Executive Scorecard & Raid Audit

### Snapshot Verdict
Dis Enchanting took a major step forward before this lockout by **upgrading his talent build to the exact Zone 3003 meta `35 / 11 / 5` Affliction tree** (picking up `Nightfall 2/2`, `Wrack 1/1`, `Pandemic 3/3`, `Malevolence 5/5`, `Soul Siphon 3/3`, `Shadow Mastery 5/5`, `Demonic Sacrifice 1/1`, and `Improved Shadow Bolt 5/5`) and upgrading several mid-50s armor/accessory slots (`Tempestwing Circlet` ilvl 70, `Thuzadin Sash` ilvl 61, `Archivist Cape` ilvl 61, `Eye of the Beast` ilvl 63, `Weakness Analyzer` ilvl 65). He also delivered **93.7%–99.8% `Curse of the Elements` uptime across every single boss**, **95.86% damage-active time** on bosses (highest or tied-highest in the raid on multiple encounters, peaking at **98.96%** on Sonya Darkhallow), **zero hard-cast Shadow Bolts**, **zero `Drain Soul` filler interrupts during boss `<20–25%` execute windows**, and **zero deaths across all 34 trash pulls and 7 of 8 bosses** (dying only at `3:25.56` during the 9-death end-of-fight collapse on Khalith).

Yet despite fixing his talent tree and staying constantly active, Dis Enchanting finished at **24th percentile overall across all bosses (`468.3 DPS`, `638,066` total boss damage — also 24th percentile for his ilvl bracket)**, with single-digit parses on **Chillhowl (`8%`, `348.9 DPS`)** and **Sonya Darkhallow (`9%`, `389.3 DPS`)** while teammates in the same raid posted 85th–99th percentile kills.

Our `0.01s` cast-sequence and buff-timeline forensics isolate **five compounding root causes** that explain nearly 100% of the gap between Dis Enchanting (`468.3 DPS`) and Zone 3003 `#1` `35/11/5` Affliction Warlocks (`805–1,346 DPS`):
1. **Chronic `Wrack` Channel Clipping (`71.5%` of all boss `Wrack` casts cut short!):** `Wrack` (`sp=1316697`) is a **6.0-second, 6-tick** channeled Shadow filler, yet Dis Enchanting interrupted **118 of his 165 boss `Wrack` casts** early (most after just `1.48s–2.35s`), averaging only **`2.62` ticks per cast** (`432` ticks from `165` casts) vs `#1` Affliction Warlocks' **`3.64–4.60` ticks per cast**. Paying 100% upfront mana for 30%–44% of a channel wiped out ~340+ `Wrack` ticks (~100,000+ raw damage) and triggered a massive mana drain spiral.
2. **11 Demonology Points Spent on `Demonic Sacrifice 1/1` — Cast `0` Times All Night:** Every `#1` `35/11/5` Affliction Warlock on Forever spends 11 points in Demonology **specifically to sacrifice Succubus before boss pulls for `+15% Shadow Damage`** (and drops **Doomguard / Infernal** on burn fights). Dis Enchanting kept his Felhunter `Zhaadrom` (`27.2–41.5 DPS` melee) alive on **all 8 bosses**, including **7 bosses where `Zhaadrom` contributed 0 interrupts and 0 enemy purges**, turning his 11-point Demonology investment into a dead capstone.
3. **Zero Permanent Enchants on All 10 Enchantable Slots + Zero Wizard Oil (`Create Firestone` Trap) + Sub-55 Gear Anchors:** Wearing **0 enchants** across Head, Neck, Shoulder, Back, Chest, Wrist, Hands, Legs, Feet, and 2H Staff (`Soul Harvester`) plus **no Brilliant Wizard Oil** leaves **`+151 to +157` guaranteed Spell Power and `+1%` Spell Crit** sitting in town — before even replacing his **ilvl 32 `Ephemeral Grips`** (gloves), **ilvl 36 `Berylline Pads`** (shoulders), **ilvl 48 `Band of the Unicorn`** (green ring), **ilvl 52 Chest/Staff/Wand**, and **ilvl 57 0-SP Bracers**, or fixing his **0% gear spell hit** (`24` missed boss spells!). As a result, every single DoT tick hits for **nearly half** of `#1` Affliction parses (`Corruption` avg tick `209–259` vs `#1` `402–491`; `Wrack` avg tick `273–344` vs `#1` `495–618`).
4. **Severe `Life Tap` Bloat (`89` Boss Life Taps vs `#1` Parses' `32` Total; `0` Demonic/Dark Runes):** Dis Enchanting burned **89 GCDs (`133.5s` of casting time, `14.7%` of all boss casts)** Life Tapping on bosses (`177` raid-wide), with **`38 of 89` (`42.7%`) cast while above 40% mana** (`15` above 60% mana, plus a `Life Tap` **1.44s before Sonya died**) and **zero Dark/Demonic Runes** used all night.
5. **Target-Selection & Pre-AoE Setup Leaks:** Dumping the first **34 seconds (`15` casts)** of **Chillhowl** into `Deepscar Seer` (which Warcraft Logs **excludes** from Chillhowl boss damage), spending **10 GCDs (`15s`) tab-casting `Curse of the Elements` on `Raging Rumblers`** before starting `Hellfire` on **Tangleclaw** in a zero-Mage raid (`-45,624` Hellfire damage vs `#1 Jtp One`), wasting **11 `Shadow Trance` procs** (`5` on bosses including `0/2` on Tangleclaw + `6` on trash), and leaving active trinkets (`Weakness Analyzer` / `Eye of the Beast`) unpressed on half the bosses.

---

### Table 1A: All 8 Bosses + Trash Executive Scorecard

| Fight & Boss | Dur | Damage | DPS | WCL % (Ilvl %) | Active % | CoE % | Corr / BoA / SL / BoD Uptime | `Wrack` Casts → Ticks (Ticks/Cast, Clipped) | `Shadow Trance` Procs → `SB` Casts | `Life Tap` (Est >40% Mana) | `#1` Affliction Benchmark (Dur) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4 Well of Sorrow** | `2:08` | `87,637` | **686.0** | **42%** (42%) | `96.1%`* | `97.7%` | `98.7%` / `94.0%` / `70.5%` / — | `17c → 49t` (**2.88**, `12/17` clip) | `6 → 4` (**2 wasted**) | `7` (`2` >40%) | **1,345.5** — *Obban* (`1:51`) / **1,297.2** — *Podadoe* `35/11/5` (`1:55`) |
| **F10 Khalith** *(died 3:25.6)* | `3:46` | `106,830` | **472.8** | **11%** (11%) | `94.8%` | `93.7%` | `95.0%` / `65.5%` / `85.7%` / `26.6%` | `28c → 55t` (**1.96**, `26/28` clip) | `10 → 10` (`0` wasted) | `18` (`2` >40%) | **1,134.0** — *Theloon Pump* (`1:59`, `3` LTs + Rune) |
| **F18 Amethrax** | `2:11` | `68,541` | **521.4** | **20%** (20%) | `96.8%`* | `97.4%` | `93.1%` / `91.3%` / `89.1%` / — | `19c → 63t` (**3.32**, `12/19` clip) | `9 → 9` (`0` wasted) | `9` (`6` >40%) | **1,049.0** — *Suprême Doom* (`1:33`, `2` LTs + Rune) |
| **F21 Elder Tangleclaw** | `2:28` | `87,568` | **590.9** | **55%** (55%) | `95.3%`* | `96.9%` | `83.6%` / `81.0%` / `60.7%` / — | `11c → 40t` (**3.64**, `6/11` clip) | `2 → 0` (**2 wasted**, `20.0s` expired) | `11` (`4` >40%) | **1,156.6** — *Jtp One* (`2:28`, `7` LTs + Rune) |
| **F26 Chillhowl** | `2:44` | `57,086` | **348.9** | **8%** (8%) | `84.3%` | `99.8%` | `92.4%` / `97.5%` / `93.2%` / — | `24c → 58t` (**2.42**, `15/24` clip) | `4 → 4` *(2 hit excluded add!)* | `10` (`5` >40%) | **1,218.3** — *Gogosy Quzbis* (`1:32`, `1` LT + Rune + Doomguard) |
| **F34 Del'lynar Songwood** | `2:39` | `68,374` | **428.7** | **28%** (28%) | `97.0%` | `97.4%` | `90.3%` / `90.3%` / `92.3%` / — | `20c → 58t` (**2.90**, `13/20` clip) | `5 → 4` (**1 wasted**) | `8` (**`8/8` >40%!**) | **876.9** — *Max Verstappen* (`2:18`, `6` LTs + Rune) |
| **F37 Torment of Sayaad** | `2:14` | `56,086` | **419.0** | **21%** (21%) | `97.1%`* | `96.4%` | `94.7%` / `52.0%` / `88.0%` / `89.6%` | `18c → 31t` (**1.72**, `15/18` clip) | `6 → 6` (`0` wasted) | `9` (**`8/9` >40%!**) | **1,071.0** — *Reck Skilgannon* (`1:44`, `0` LTs + Rune + Mana Pot) |
| **F41 Sonya Darkhallow** | `4:32` | `105,944` | **389.3** | **9%** (9%) | `99.0%` | `98.7%` | `86.3%` / `91.5%` / `90.3%` / — | `28c → 78t` (**2.79**, `19/28` clip) | `10 → 10` (`0` wasted) | `17` (`3` >40%) | **805.4** — *Fear Thefearless* (`3:28`, `13` LTs) |
| **ALL 8 BOSSES TOTAL** | **`22:42`** | **`638,066`** | **`468.3`** | **`24%` (`24%`)** | **`95.86%`** | **`97.3%` avg** | **`91.7%` / `83.2%` / `83.8%` / 2 fights** | **`165c → 432t` (`2.62` t/c, `118` clip)** | **`52 → 47` (`5` wasted + `2` add)** | **`89` (`38` >40%)** | **`~1,082` Avg `#1` DPS (`32` total LTs)** |
| **ALL 34 TRASH PULLS** | **`29:13`** | **`766,753`** | **`437.7`** | — | **`74.44%`** | `72.1%` (`129`c!) | `65.0%` / `45.7%` / `27.3%` / `0%` | `67c → 190t` (**2.84** t/c) | `30 → 24` (**6 wasted**, `81.7s` up) | `88` (`3.0` CPM) | `Hellfire`: `42` casts (`372.1k`, `48.5%` of trash dmg) |

*\*All-bosses combined damage-active time is `95.86%` (`89.82%` cast-active at `26.6 CPM`); per-fight active percentages on F10/F26/F34/F41 are directly from WCL's target-split tables.*

---

### Table 1B: What Changed Since Respec vs. What Remains Broken

| Category | What Changed / Current State in `GDajkbXBRAv4wfgd` | Status | Remaining Gap & Exact Cost |
| :--- | :--- | :---: | :--- |
| **Talent Tree (`35/11/5`)** | Respec'd into exact meta `35/11/5`: `Nightfall 2/2`, `Wrack 1/1`, `Pandemic 3/3`, `Malevolence 5/5`, `Soul Siphon 3/3`, `Shadow Mastery 5/5`, `Demonic Sacrifice 1/1`, `Imp Shadow Bolt 5/5`. | **FIXED (Tree)** | `35/11/5` is `#1` overall Warlock spec on Tangleclaw (`1,156.6`) & Sonya (`805.4` vs Destro `681.9` / Demo `647.8`). Execution of its capstones is the bottleneck. |
| **`Shadow Trance` (Nightfall)** | Gained **`52` boss procs + `30` trash procs = `82` procs**; fired **`47` boss + `24` trash = `71` instant `Shadow Bolt`s** (**0 hard-casts**!). | **MOSTLY FIXED** | Still wasted **11 instant `Shadow Bolt`s** (`0/2` on Tangleclaw expiring for full `20.0s`, `4/6` on Well, `4/5` on Del'lynar, `24/30` on trash), fired 2 into excluded `Deepscar Seer`, and **broke `Wrack` mid-channel 29 times** to fire procs immediately instead of finishing `Wrack`. |
| **Boss Execute `Drain Soul`** | Cast **`0` `Drain Soul (Rank 1)` or `(Rank 4)` across all 8 bosses** — completely stopped interrupting `<20–25%` boss execute windows to farm shards. | **FIXED ON BOSSES** | Still cast **`26` `Drain Soul (Rank 1)` (`sp=1120`)** on trash for `338` total damage over `~54s` (`3.08%` of trash time) despite using only ~12 shards all night. |
| **`Demonic Sacrifice 1/1`** | Bought for 11 Demonology points — **cast `0` times in 80 minutes**. Kept Felhunter `Zhaadrom` alive on all 8 bosses. | **BROKEN** | Losing **`+15% Shadow Damage`** (`Touch of Shadow`) on 7 zero-utility bosses costs **`+60 to +140 DPS`** vs `Zhaadrom`'s `27–41 DPS` melee, plus zero **Infernal / Doomguard** cooldown summons. |
| **`Wrack` Channel Discipline** | Cast `Wrack` `165` times on bosses (`7.3 CPM`) as primary filler. | **BROKEN** | Interrupted **`118 / 165` (`71.5%`)** `Wrack` channels before 4.5s (`2.62` ticks/cast out of `6.0`), deleting ~`340+` ticks and burning ~`20,000` wasted mana. |
| **DoT Refresh Timing** | Primary-target `Corruption` (`18.1–19.9s`) and `Bane of Agony` (`24.1–25.5s`) refresh discipline is clean — **almost zero genuine early clipping of final Agony ticks**! | **GOOD (Hidden Hit Issue)** | What look like `1.50s` "clips" (`0:49.17→0:50.69` F4, `2:15.35→2:16.85` F10, `1:41.33→1:42.83` F18, `3:37.60–3:42.10` F41) are **missed casts from having 0% spell hit on gear** (`24` boss spell misses) + Sonya's Avatar phase. |
| **`Life Tap` & Mana Economy** | `177` `Life Tap`s (`89` bosses / `88` trash), `1` Mana Potion all raid, `0` Dark/Demonic Runes. | **BROKEN** | **`57` excess boss GCDs (`85.5s`)** vs `#1` parses (`32` total LTs); **`38/89` (`42.7%`)** cast above `40%` mana (`8/8` on Del'lynar, `8/9` on Torment). |
| **Enchants, Oils & Gear (`ilvl 55`)** | Upgraded Head (`70`), Belt (`61`), Cloak (`61`), Trinkets (`63/65`), **but 0 permanent enchants on all 10 slots**, **0 Wizard Oil**, `Create Firestone` x2 with a 2H staff, & still wearing ilvl **32** hands, **36** shoulders, **48** ring, **52** chest/staff/wand (`0` swaps F4→F41). | **CRITICAL** | Missing **`+151 to +157` free Spell Power & `+1%` Crit** from enchants + Brilliant Wizard Oil alone, plus another **`+120–160` SP & `+3–5%` Hit/Crit** from replacing remaining sub-55 anchors. |

---

### Table 1C: Complete Felhunter (`Zhaadrom`) Utility Log Across All 42 Fights
Across the entire 80-minute raid, `Zhaadrom` cast **`7` `Spell Lock`s (`6` successful interrupts, `1` 0.01s overlap whiff)** and **`33` `Devour Magic`s (`30` successful purges/dispels, `3` whiffs on clean friendly targets)**:

| Pull / Encounter | `Spell Lock` (`7` Casts) | `Devour Magic` (`33` Casts) | Combat Impact & Verdict |
| :--- | :--- | :--- | :--- |
| **F1 Fungal Abomination** *(Trash)* | `0` | `2` (`0:48.71 → Mega Pìnt`, `0:56.84 → Maes Tro`) | **2/2 Defensive Dispels:** Removed `Lunar Cascade` (`1283850`) magic DoT from Rogue and Holy Priest. |
| **F4 Well of Sorrow** *(Boss 1)* | `0` | `0` | **Zero Utility (`38.8 DPS` melee, `22.2%` miss/dodge/parry).** Should sacrifice Succubus (`+15% Shadow`) + summon Doomguard/Infernal. |
| **F10 Khalith** *(Boss 2)* | `0` | `0` | **Zero Utility (`29.4 DPS` melee).** `Ruinous Blight` is a Poison (`Cleanse`/`Abolish Poison`); `Curative Spores` wasn't kickable by pet. Sacrifice Succubus! |
| **F18 Amethrax** *(Boss 3)* | `0` | `0` | **Zero Utility (`41.5 DPS` melee).** Pure single-target Patchwerk race. Sacrifice Succubus! |
| **F19 Blackmaw Warrior** *(Trash)* | `1` (`1:15.59 → Blackmaw Augur`) | `0` | **Clutch Kick:** Interrupted `Blackmaw Augur`'s raid-wide `Shadow Bolt Volley` (`1299896`). |
| **F20 Blackmaw Ursa** *(Trash, 4:18)* | `3` (`1:02.23`, `1:38.51 → Spiritcaller`; `2:55.70 → Shaman`) | `12` (`11` Enemy Purges, `1` whiff `@3:27.27 → Claude Pal`) | **MVP Pull of the Raid:** Kicked `Banish` (`1308855`) twice + `Healing Wave` (`1299958`) once, and **purged `Bloodlust` (`1299956`) 11 times** off Blackmaw Shamans/Spiritcallers/Warriors/Totemics! |
| **F21 Elder Tangleclaw** *(Boss 4)* | `0` | `0` | **Zero Utility (`35.0 DPS` melee — `61.2%` wasted hitting Earth/Water/Wind Totems, only `2,011` dmg on boss!).** Sacrifice Succubus or Imp! |
| **F24 Frost Giant** *(Trash)* | `0` | `1` (`0:06.94 → Dis Enchanting`) | **1/1 Self-Dispel:** Immediately stripped `Frost Nova` (`1300193`) root off himself (`0.1s` debuff uptime). |
| **F26 Chillhowl** *(Boss 5)* | `1` (`0:04.92 → Deepscar Seer`) | `2` (`0:06.89`, `0:15.50 → Deepscar Seer`) | **Only Boss With Felhunter Value:** Kicked `Deepscar Seer`'s `Regrowth` (`1300581`) at `0:04.92` and purged `Regrowth` HoT twice (`0:06.89`, `0:15.50`). Zero utility for remaining `2:28` once Seer died. |
| **F27 Vor'danaar Huntress** *(Trash)* | `0` *(Missed `0:27` PoH — Vro kicked)* | `3` (`0:06.67`, `0:16.16`, `0:25.64 → Priestess`) | **3/3 Purges:** Stripped `Renew` (`1300352`) 3x off `Vor'danaar Priestess` (tank Dingyy died at `0:12.12` to Sentry `Shoot` volley). |
| **F28 Vor'danaar Jailer** *(Trash, 60.7s)* | **`0` (MISSED OPPORTUNITY)** | **`0` (MISSED OPPORTUNITY)** | **Zero pet casts** on a 61s Vor'danaar Jailer/Huntress/Sentinel pack while Dis channeled 4 clipped `Hellfire`s. |
| **F30 Vor'danaar Jailer** *(Trash)* | `1` (`0:33.96 → Priestess`) | `3` (`0:11.59`, `0:29.32 → Priestess`; `0:19.75 → Jailer`) | **Elite Execution:** 3x `Renew` purges + interrupted `Vor'danaar Priestess`'s `Prayer of Healing` (`1334652`). |
| **F31 Ze'flaera** *(Trash)* | `0` | `1` (`0:07.28 → Eg Bert` — **Whiff**) | Target had no magic debuff to remove. |
| **F32 Vor'danaar Jailer** *(Trash, 128.3s)* | `0` *(Vro kicked PoH `@0:18.69`)* | `3` (`0:04.62`, `0:12.68`, `0:22.84 → Priestess`) | **3/3 Purges** in opening 23s, then `0` casts over final 105s. |
| **F33 Hungering Felhound** *(Trash)* | `1` (`0:13.46 → Felhound` — **Whiff**) | `0` | Missed `Plague Mind` (`1303209`) interrupt by **0.01s** because `Mass Totems` landed `Earth Shock` at `0:13.45`. |
| **F34 Del'lynar Songwood** *(Boss 6)* | `0` | `0` | **Zero Utility (`34.1 DPS` melee).** Sacrifice Succubus (`+15% Shadow`)! |
| **F35 Oghma & F36 Jailer** *(Trash)* | **`0`** *(Vro kicked `Tranquility` 2x on F35)* | **`0`** | Zero kicks on Oghma's `Tranquility` (`1324542`) and zero purges on F36 Jailer. |
| **F37 Torment of Sayaad** *(Boss 7)* | `0` | `2` (`0:29.27 → Jet Lagg` **Whiff**; `1:52.93 → Self`) | Removed mind-controlled/reflected `Stormstrike` (`17364`) from himself at `1:52.93` (negligible value vs `+15% Shadow Damage` across full fight). |
| **F39 Vor'danaar Jailer** *(Trash, 114.6s)* | **`0` (MISSED OPPORTUNITY)** | **`0` (MISSED OPPORTUNITY)** | Zero pet utility casts across a nearly 2-minute Vor'danaar Jailer/Huntress/Sentinel pull. |
| **F40 Vor'danaar Huntress** *(Trash)* | `0` *(Vro kicked PoH `@0:21.70`)* | `4` (`0:04.48`, `0:13.96`, `0:23.56 → Priestess`; `0:31.62 → Huntress`) | **4/4 Purges:** Cleanly stripped `Renew` 4x off `Priestess` and `Huntress`. |
| **F41 Sonya Darkhallow** *(Boss 8)* | `0` | `0` | **Zero Utility (`28.5 DPS` melee, `13.9%` miss/dodge/parry, `52.9%` glancing).** Sacrifice Succubus (`+15% Shadow`) + summon Doomguard/Infernal! |

---

## 2. What Dis Enchanting Does Well

1. **Rock-Solid `Curse of the Elements` Raid Support (`93.7%–99.8%` Boss Uptime):** As the raid's sole Warlock, Dis Enchanting applied `Curse of the Elements` (`sp=1311680`) within the first `2.98s–4.77s` on single-boss pulls (`0:02.98` Well, `0:03.47` Amethrax, `0:04.63` Tangleclaw, `0:04.11` Del'lynar, `0:03.57` Sonya) and maintained **`97.3%` average uptime across all 8 bosses** — boosting every `Flame Shock`, `Explosive Trap`, `Magma Totem`, `Consecration` / Arcane / Fire / Shadow proc, and all of his own Shadow/Fire damage for the entire raid.
2. **Correct Respec Into the Meta `35 / 11 / 5` Build, Zero Hard-Cast Shadow Bolts & Zero Boss-Execute `Drain Soul` Interruptions:** Moving into `Nightfall 2/2` + `Wrack 1/1` + `Pandemic 3/3` + `Malevolence 5/5` + `Soul Siphon 3/3` + `Shadow Mastery 5/5` unlocked periodic DoT crits (`15%–28%` crit ticks on `Corruption`, `Bane of Agony`, `Siphon Life`, and `Wrack`) and **`82` `Shadow Trance` procs** across the raid. Every single one of his `71` `Shadow Bolt` casts all night was an **instant-cast `Shadow Trance` proc** (`begincast` and `cast` timestamps identical to `0.00s`), meaning he completely broke the trap of hard-casting 2.5s–3.0s `Shadow Bolt`s as Affliction — and he cast **zero `Drain Soul (Rank 1)` or `(Rank 4)` channels during boss `<20–25%` execute phases**.
3. **Clean Primary-Target `Bane of Agony` & `Corruption` Expiry Discipline (No Habitual Early Clipping!):** A `0.01s` interval audit of his primary-target DoTs reveals that when his casts land, he lets **`Bane of Agony` run its full 24.0s duration** so its back-loaded final ticks hit for maximum damage (`24.20s`, `24.89s`, `24.29s` on Well; `24.37s`, `24.82s`, `24.27s` on Amethrax; `24.32s`, `25.06s`, `24.14s`, `25.27s`, `25.33s` on Chillhowl; `25.20s`, `24.34s`, `24.54s`, `24.09s` on Del'lynar; `24.78s`, `24.10s`, `24.29s`, `25.08s`, `25.56s`, `25.45s` on Sonya), and refreshes **`Corruption` right after its 18.0s expiry** (`18.11s–19.93s`).
4. **High Boss Activity (`95.86%`), Smart Defensive Utility & Active Trash Pet Control:** He led the entire raid in active time on Sonya Darkhallow (`98.96%`) while weaving **`7` `Shadow Ward`s (`54.06%` uptime)** to mitigate `Deepening Shadows` and `Shadow Barrage`, kept `Soulstone Resurrection` on healers (`Maes Tro` on Khalith, `Jet Lagg` on Chillhowl), handed out `Detect Invisibility` and `Unending Breath`, maintained `100%` `Flask of Supreme Power` + `Shadow Power` + `Greater Arcane Elixir` + `Elixir of the Mongoose` + `Well Fed`, and actively piloted `Zhaadrom` to purge **26 enemy buffs** (`11x Bloodlust`, `13x Renew`, `2x Regrowth`), dispel **4 friendly magic debuffs** (`2x Lunar Cascade`, `1x Frost Nova`, `1x Stormstrike`), and land **6 clutch `Spell Lock` interrupts** on trash and Chillhowl's add.

---

## 3. Twelve Ultra-Specific, Numbers-Backed Coaching Tips

### Tip 1: Stop Interrupting Your 6.0-Second `Wrack` Channels After 1–2 Ticks (`118 / 165` Channels Clipped = `2.62` Ticks/Cast vs `#1`'s `3.64–4.60`)
This is Dis Enchanting's **#1 mechanical DPS and mana leak** in the entire log. When left undisturbed (such as `0:05.98 → 0:12.07 → 0:18.20` on F4 Well of Sorrow, or `0:06.58 → 0:12.65`, `1:10.42 → 1:16.48`, `2:16.55 → 2:22.61`, `2:30.32 → 2:36.38` on F41 Sonya), `Wrack` (`sp=1316697`) channels for **6.0 seconds, dealing 1 tick every 1.0s (6 ticks total)**.

Across all 8 bosses, Dis Enchanting cast `Wrack` **`165` times**, which at full duration (minus `10` missed casts = `155` landed channels) can produce up to **`930` ticks**. Instead, he landed only **`432` ticks (`2.62` ticks per cast; `2.79` per landed channel)** because he **interrupted `118` of his `165` `Wrack` channels (`71.5%`) before `4.5s`**!

Look at what broke his `118` clipped `Wrack` channels at `0.01s` resolution:
- **`29` broken by firing an instant `Shadow Trance` `Shadow Bolt` mid-channel** (almost always at `2.18s–2.36s` — right after Tick #2 — even though `Shadow Trance` lasts **10.0 full seconds**!).
- **`26` broken by refreshing `Corruption`** & **`15` broken by refreshing `Bane of Agony`** & **`9` broken by refreshing `Siphon Life`** mid-channel (`1.49s–3.40s` into `Wrack`) instead of refreshing a DoT *before* starting `Wrack` or waiting for `Wrack` to finish.
- **`21` broken by panic-pressing `Life Tap` mid-channel** (e.g., on **F10 Khalith** he broke five consecutive `Wrack` channels at `1:11.83 → 1:13.31` [`1.48s`], `1:28.19 → 1:30.47` [`2.28s`], `1:31.97 → 1:34.19` [`2.22s`], `1:37.17 → 1:39.46` [`2.29s`], and `1:42.46 → 1:44.78` [`2.32s`] to `Life Tap`!).
- **`9` broken by recasting `Wrack` on top of his own active `Wrack`** (`1:27.78 → 1:29.26` [`1.48s`] on F4; `1:59.78 → 2:02.13` [`2.35s`] and `2:30.45 → 2:31.95` [`1.50s`] on F10; `1:45.83 → 1:47.33` [`1.50s`] on F18; `1:32.14 → 1:33.64` [`1.50s`] on F21; `1:44.04 → 1:45.54` [`1.50s`] and `2:31.87 → 2:34.54` [`2.67s`] on F26; `0:51.32 → 0:53.66` [`2.34s`] on F37; `2:54.16 → 2:55.67` [`1.51s`] on F41).
- **`7` broken by popping potions/trinkets/consumables mid-channel** — most painfully on **F10 Khalith at `3:09.79`**, where he cast `Wrack` and drank `Restore Mana` **0.27 seconds later (`3:10.06`)**, immediately removing `Wrack` for **0 ticks**, and on **F34 Del'lynar at `0:27.81`**, where popping `Weakness Analyzer` **0.81 seconds later (`0:28.62`)** killed `Wrack` before Tick #1!

**Why this creates a double catastrophe:**
1. **Lost Uptime & Ticks:** On **F37 Torment**, `18` `Wrack` casts produced just **`31` ticks (`1.72` ticks/cast, `27.16%` uptime)** vs `#1 Reck Skilgannon`'s `13` casts producing **`57` ticks (`4.38` ticks/cast, `56.33%` uptime)**. On **F34 Del'lynar**, `20` casts gave `58` ticks (`2.90` t/c, `39.03%` uptime) vs `#1 Max Verstappen`'s `15` casts giving `69` ticks (`4.60` t/c, `52.01%` uptime). On **F41 Sonya**, Dis had `30.82%` `Wrack` uptime vs `#1 Fear Thefearless`'s `60.11%` (and `#1` speedrun guild Progress's `74.99%`!). Across all 8 bosses, raising his `165` `Wrack` casts from `2.62` to `4.40` ticks/cast adds **`+294` `Wrack` ticks = `+86,700` boss damage (`+63.6 DPS` every boss)** even at his current ilvl 55 spell power!
2. **Upfront Mana Incineration:** `Wrack` deducts 100% of its mana cost at `0.00s`. Cutting `118` channels short at 1–2 ticks threw away **~`18,000–22,000` mana** on un-ticked channel seconds — directly causing roughly **25 of his 89 boss `Life Tap`s**!
3. **In-Game Fix:** Treat `Wrack` as a committed 6-tick channel on your cast bar. **Never mash the `Wrack` keybind while already channeling `Wrack`**, pop trinkets/potions *between* channels, check if any DoT has `<3s` remaining *before* starting `Wrack`, and when `Shadow Trance` procs mid-channel, **let `Wrack` finish its remaining ticks first** before firing your instant `Shadow Bolt`!

---

### Tip 2: Press `Demonic Sacrifice` on Succubus (`+15% Shadow Damage`) on the 7 Zero-Utility Bosses — and Summon `Doomguard` / `Infernal` on Burn Fights!
Look at Dis Enchanting's decoded Demonology talents:
> `Demonic Embrace 5/5`, `Demonic Aegis 2/2`, `Fel Vitality 3/3`, **`Demonic Sacrifice 1/1`** (`35 / 11 / 5`)

He invested **11 talent points** in Demonology to unlock `Demonic Sacrifice 1/1` — and then **cast `Demonic Sacrifice` ZERO times across the entire raid**, keeping Felhunter `Zhaadrom` alive on every boss.

Compare that against **every single `#1` `35/11/5` Affliction parse in Zone 3003** (note: while pure stationary cleave/burn fights like Well of Sorrow see `#1` Demonology `Goon Ology` [`1,617.9 DPS` via `Summon Incubus` / `Demonic Pact`] and `#1` Destruction `Buttery Popcorn` [`1,502.2 DPS` via `Incinerate` / `Conflagrate`] edge ahead, `35/11/5` Affliction **out-parses every Demonology and Destruction Warlock on Forever** on movement/multi-target bosses like Elder Tangleclaw [`1,156.6 DPS`] and Sonya Darkhallow [`805.4 DPS` vs Destro `#1 Mokin Heral` `681.9` and Demo `#1 Chickenjoe Nuggets` `647.8`] — *provided you actually activate `Demonic Sacrifice`*!):
- **F10 Khalith `#1` Theloon Pump (`1,134.0 DPS`):** Sacrificed Succubus (`0` normal pet melee; `+15% Shadow Damage`).
- **F18 Amethrax `#1` Suprême Doom (`1,049.0 DPS`):** Sacrificed Succubus (`No pet`; `+15% Shadow Damage`).
- **F21 Elder Tangleclaw `#1` Jtp One (`1,156.6 DPS`):** Sacrificed pet (`No pet`; `+15% Shadow Damage` or Sacrificed Imp `+15% Fire Damage` for `79.1k` `Hellfire`).
- **F26 Chillhowl `#1` Gogosy Quzbis (`1,218.3 DPS`):** Sacrificed Succubus (`+15% Shadow Damage`) **AND dropped `Doomguard` (`7,906` dmg = `78.7 DPS` via `Melee` + `Rain of Fire`)**!
- **F34 Del'lynar `#1` Max Verstappen (`876.9 DPS`):** Sacrificed Succubus (`0` pet damage; `+15% Shadow Damage`).
- **F37 Torment `#1` Reck Skilgannon (`1,071.0 DPS`):** Sacrificed Succubus (`0` pet damage; `+15% Shadow Damage`).
- **F41 Sonya `#1` Fear Thefearless (`805.4 DPS`):** Sacrificed Succubus (`No pet`; `+15% Shadow Damage`).

**The Math (`Zhaadrom` Melee vs. `Touch of Shadow` `+15%` + Guardians):**
- On the **7 bosses where `Zhaadrom` had 0 interrupts and 0 enemy purges** (`F4`, `F10`, `F18`, `F21`, `F34`, `F37`, `F41`), `Zhaadrom` dealt only **`28.5 to 41.5 DPS`** (`3,173` of his `5,184` damage on F21 Tangleclaw wasn't even on the boss — it was hitting `Earth/Water/Wind Totems`!), crippled by `29%–57%` Glancing Blows and `4%–22%` Miss/Dodge/Parry.
- Sacrificing **Succubus** (`Touch of Shadow`: **`+15% Shadow Damage` for 30 minutes**) multiplies `Corruption`, `Bane of Agony`, `Wrack`, `Siphon Life`, `Bane of Doom`, and `Shadow Bolt` (`91%–94%` of his non-pet damage). Even at his current ilvl 55 gear, `+15%` Shadow Damage adds **`+60 to +70 DPS`** (netting **`+25 to +40 DPS`** over `Zhaadrom` immediately), and once enchanted/geared (`800–1,050` Shadow DPS), `+15%` Shadow Damage is worth **`+120 to +157 DPS`** — **4x `Zhaadrom`'s output** — with zero pet-death or totem-target losses!
- Even better: on key single-target or add-cleave bosses (**Well of Sorrow, Chillhowl, or Sonya Darkhallow**), once your 30-minute `Demonic Sacrifice` buff is active, you can **still drop an `Infernal` (`Inferno` AoE impact stun/burn + immolation aura + melee) or `Doomguard` (`78.7 DPS` as `#1 Gogosy Quzbis` did on Chillhowl)** on its 1-hour guardian cooldown for an extra **`+70–110 DPS`** burst!

**Exact Pet Routing Plan for Barrow Deeps:**
1. **F1–F18 (Start through Well of Sorrow, Khalith, Amethrax):** Summon & **Sacrifice Succubus** (`+15% Shadow`) before F4 Well of Sorrow; keep `Touch of Shadow` rolling through Khalith and Amethrax (Paladins/Druid handle all Poison dispels on F1–F14, and Warriors/Shaman/Rogue cover F19 kicks).
2. **F20 Blackmaw Ursa Trash:** Summon **Felhunter `Zhaadrom`** specifically for the 4-minute Blackmaw Shaman/Spiritcaller gauntlet (`Bloodlust` purges + `Banish`/`Healing Wave` kicks).
3. **Before F21 Elder Tangleclaw:** **Sacrifice Imp (`+15% Fire` for `Hellfire` Rumbler burn) or Succubus (`+15% Shadow`)**!
4. **F26 Chillhowl → F40 Vor'danaar Trash:** Re-summon **Felhunter** right before Chillhowl if your raid needs the opening 15s `Deepscar Seer` `Regrowth` kick/purges, then keep Felhunter out for **every** Vor'danaar Priestess/Jailer trash pack (`F27–F33`, `F35–F36`, `F38–F40`) — **except before `F34 Del'lynar`, `F37 Torment`, and `F41 Sonya`**, where you **Sacrifice Succubus** (re-summoning after the boss) and drop **Infernal / Doomguard** on **Sonya Darkhallow** (or **Chillhowl**)!

---

### Tip 3: Enchant All 10 Empty Gear Slots + Swap `Create Firestone` for `Brilliant Wizard Oil` (`+151 to +157` Free Spell Power & `+1%` Spell Crit!)
Look at Dis Enchanting's per-tick damage side-by-side against `#1` `35/11/5` Affliction Warlocks across every single boss:

| Boss | `Corruption` Avg Tick (Dis vs `#1`) | `Bane of Agony` Avg Tick (Dis vs `#1`) | `Wrack` Avg Tick (Dis vs `#1`) | `Siphon Life` Avg Tick (Dis vs `#1`) | `Shadow Bolt` Avg Hit (Dis vs `#1`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **F4 Well of Sorrow** | `259.4` vs **`402.2`** (`1.55x`) | `209.4` vs **`386.3`** (`1.84x`) | `343.9` vs *(SM/Ruin)* | `100.0` vs **`145.4`** (`1.45x`) | `1,047` vs **`1,987`** (`1.90x`) |
| **F10 Khalith** | `244.9` vs **`458.4`** (`1.87x`) | `173.1` vs **`318.1`** (`1.84x`) | `293.7` vs **`618.2`** (`2.10x`) | `90.2` vs **`148.9`** (`1.65x`) | `863` vs **`1,597`** (`1.85x`) |
| **F18 Amethrax** | `232.5` vs **`443.8`** (`1.91x`) | `196.2` vs **`343.4`** (`1.75x`) | `279.7` vs **`581.1`** (`2.08x`) | `90.2` vs **`157.8`** (`1.75x`) | `955` vs **`1,736`** (`1.82x`) |
| **F21 Tangleclaw** | `236.0` vs **`419.5`** (`1.78x`) | `204.5` vs **`318.5`** (`1.56x`) | `300.1` vs **`573.5`** (`1.91x`) | `90.7` vs **`136.8`** (`1.51x`) | *(0 cast)* vs **`1,822`** |
| **F26 Chillhowl** | `209.0` vs **`490.8`** (`2.35x`) | `176.5` vs **`420.9`** (`2.38x`) | `296.7` vs **`560.1`** (`1.89x`) | `87.6` vs **`156.7`** (`1.79x`) | `765` vs **`2,194`** (`2.87x`) |
| **F34 Del'lynar** | `252.1` vs **`446.1`** (`1.77x`) | `186.4` vs **`340.7`** (`1.83x`) | `285.4` vs **`554.1`** (`1.94x`) | `94.7` vs **`149.8`** (`1.58x`) | `822` vs **`1,674`** (`2.04x`) |
| **F37 Torment** | `214.9` vs **`412.2`** (`1.92x`) | `178.6` vs **`322.2`** (`1.80x`) | `272.7` vs **`494.8`** (`1.81x`) | `96.1` vs **`131.8`** (`1.37x`) | `801` vs **`1,469`** (`1.83x`) |
| **F41 Sonya** | `224.5` vs **`334.0`** (`1.49x`) | `163.3` vs **`250.8`** (`1.54x`) | `316.6` vs **`439.7`** (`1.39x`) | `97.8` vs **`118.5`** (`1.21x`) | `861` vs **`1,251`** (`1.45x`) |

Every single `#1` tick hits **`1.75x to 2.38x` harder** than Dis Enchanting's! Why? Half of that gap isn't even raid drops — **Dis Enchanting has ZERO permanent enchants on every single slot (`10 / 10` empty!) and ZERO weapon oil!**

Even more telling: **Rank `#5` Affliction Warlock on Well of Sorrow (`Mace Doomer`, `1,246.6 DPS`)** and **Rank `#5` Demonology Warlock (`Pepega Warlock`, `1,517.7 DPS`)** both parsed top-5 in the world while wielding **Dis Enchanting's EXACT same ilvl 52 staff `Soul Harvester` (`id=20536`)** — because theirs carried Forever server's **2H Staff `+65 Spell Power` permanent enchant (`enchId=7662`) + `Brilliant Wizard Oil` (`temp=2627`)**!

Meanwhile, Dis Enchanting cast **`Create Firestone` (`sp=17953`) twice** during the raid — conjuring an off-hand Firestone item that **cannot even be equipped while holding a 2-handed staff (`Soul Harvester`)**, and even with a 1H weapon only boosts Fire damage while leaving his weapon completely dry of Wizard Oil!

**Immediate Enchant + Weapon Oil Checklist (Verified Forever-Server Enchant IDs from `#1` Logs):**
1. **2H Staff (`Soul Harvester` or upgrade):** **`+65 Spell Power`** (`enchId=7662`) — *massive Forever-server 2H caster enchant!* (Or `1H +30 SP [2504]` + `Off-Hand +9 Int [7659]` / `+6 Int +5 Spi [7661]`).
2. **Temporary Weapon Imbue (100% Uptime):** **`Brilliant Wizard Oil`** (`temp=2627`: **`+36 Spell Power & +1% Spell Crit`**) — never `Create Firestone`!
3. **Wrist:** **`+16 Spell Power`** (`enchId=7665`).
4. **Head (`Tempestwing Circlet`, ilvl 70 BiS epic!):** **`Healing and Spell Damage +8`** (`enchId=2544`).
5. **Legs (`Dreadmist Leggings` or upgrade):** **`Healing and Spell Damage +8`** (`enchId=2544`) or `Spell Power +6 and Armor +40` (`enchId=8492`).
6. **Neck (`Nacreous Shell Necklace`, ilvl 61 — same neck `#1` Warlocks wear!):** **`+6 Spell Power`** (`enchId=8218`).
7. **Chest:** **`Spell Power +6 and Armor +40`** (`enchId=8492`).
8. **Hands:** **`Spell Power +6 and Armor +40`** (`enchId=8492`) or `Haste +1%` (`enchId=931`).
9. **Feet:** **`Speed Increase`** (`enchId=8737` — huge for Del'lynar/Chillhowl/Sonya movement) or **`Spell Power +6 and Armor +40`** (`enchId=8492`).
10. **Cloak & Shoulders:** **`+5 All Resistances`** (`enchId=1888`) / `+12 Fire Resist` (`enchId=2463`) on Cloak + **`+5 Shadow/Fire/Nature Resist`** (`enchId=2488/2483/2486`) on Shoulders.

**Total Instant Gain Before Stepping Back Into Raid:** **`+151 to +157 Spell Power` + `+1% Spell Crit` + `+8% Run Speed` + `+10 All/School Resist`** without needing a single boss drop!

---

### Tip 4: Complete 16-Slot `ilvl 55` Gear Audit — Replace Remaining Sub-55 Anchors (`ilvl 32` Hands, `ilvl 36` Shoulders, `ilvl 48` Ring, `ilvl 52` Chest/Staff/Wand) & Fix `0%` Gear Spell Hit (`24` Resisted Boss Casts!)
Dis Enchanting made **zero gear swaps between F4 and F41 (`IDENTICAL TO F4`)**, sitting at `300 Intellect`, `269 Spirit`, `346 Stamina`, `28 Crit` (`1%` gear spell crit — way below `#1` parses' `56–91` crit rating!), and **`0%` gear Spell Hit**. While he recently upgraded his Head (`Tempestwing Circlet` ilvl 70), Belt (`Thuzadin Sash` ilvl 61), Cloak (`Archivist Cape` ilvl 61), and Trinkets (`Eye of the Beast` ilvl 63 + `Weakness Analyzer` ilvl 65), **all 16 equipped items carry `ench=NONE` and seven slots remain severely under-budgeted**:

| Priority | Slot | Equipped Item on F4 & F41 (`ilvl` / `id`, All `ench=NONE`) | Status / Deficit | Target Upgrade Worn by Zone 3003 `#1–#5` Parses |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Hands** | **`Ephemeral Grips`** (`ilvl 32`, `id=273034`, rare) | **CRITICAL:** Level ~27 dungeon gloves — zero endgame SP! | **`Felcloth Gloves`** (`ilvl 62`, `id=18407`, crafted — worn by **7/8 `#1` parses**!) or `Mirewoven Mitts` (`ilvl 65`) |
| **2** | **Shoulder** | **`Berylline Pads`** (`ilvl 36`, `id=4197`, rare) | **CRITICAL:** Level 31 RFK shoulders — costing ~25+ Shadow SP! | **`Felcloth Shoulders`** (`ilvl 62`, `id=14112`), **`Burial Shawl`** (`ilvl 61`, Scholo), or `Mantle of the Timbermaw` (`ilvl 61`) |
| **3** | **Finger 1** | **`Band of the Unicorn`** (`ilvl 48`, `id=7553`, uncommon) | **CRITICAL:** Level 43 green leveling ring! | **`Don Mauricio's Band of Domination`** (`ilvl 63`, Scholo), **`Channeler's Ring`** (`ilvl 65`), or `Rune Band of Wizardry` (`ilvl 63`, Hit/SP) |
| **4** | **Chest** | **`Robes of Servitude`** (`ilvl 52`, `id=20530`, rare) | **WEAK:** Level 50 Warlock quest robe. | **`Robe of the Void`** (`ilvl 62` Tailoring epic, `id=14153` — **7/8 `#1` parses**!) or `Robe of Winter Night` (`ilvl 57` BoE) |
| **5** | **2H Weapon** | **`Soul Harvester`** (`ilvl 52`, `id=20536`, rare, `temp=NONE`) | **WEAK & UNENCHANTED:** ST quest staff (+24 Shadow SP, 0 Crit/Hit). | Enchant `+65 SP [7662]` + `Brilliant Wizard Oil [2627]` immediately; upgrade to `Rod of the Ogre Magi` (`63`) / `Headmaster's Charge` (`62`) / `Soulrip Staff` (`70`) |
| **6** | **Wand** | **`Tidesong Wand`** (`ilvl 52`, `id=276735`, rare) | **WEAK:** Low-ilvl wand missing Shadow SP. | **`Bonecreeper Stylus`** (`ilvl 62`, `id=13938`, Scholo) or **`Skul's Ghastly Touch`** (`ilvl 60`, `id=13396`, Strat UD) |
| **7** | **Wrist** | **`Magister's Bindings`** (`ilvl 57`, `id=16683`, rare) | **WEAK:** Pure Int/Spi T0 bracers with 0 base Spell Power. | **`Sublime Wristguards`** (`ilvl 60`, DM-N) or `High Councillor's Bracers` (`ilvl 60` of Shadow Wrath) + `+16 SP [7665]` |
| **8** | **Legs** | `Dreadmist Leggings` (`ilvl 61`, `id=16699`, rare) | Unenchanted T0 legs (low SP, 0 Hit/Crit). | Enchant `+8 SP [2544]`; upgrade to **`Leggings of Torment`** (`ilvl 63`, UBRS) or `Dreadspun Legwraps` (`ilvl 68`) |
| **9** | **Feet** | `Kayser's Boots of Precision` (`ilvl 61`, `id=22231`, rare) | Unenchanted (`0` Run Speed / SP). | Enchant `Speed [8737]` or `+6 SP [8492]`; swap `Omnicast Boots` (`59`) / `Demonheart Boots` (`60`, T1 2P Hit!) |
| **10** | **Waist** | `Thuzadin Sash` (`ilvl 61`, `id=18740`, rare) | Upgraded from old ilvl 50 belt; solid pre-BiS. | Upgrade to **`Belt of the Archmage`** (`ilvl 62`, `+1% Crit`) or `Ban'thok Sash` (`ilvl 54`, `+1% Hit` + SP) |
| **11** | **Back** | `Archivist Cape` (`ilvl 61`, `id=13386`, rare) | Upgraded from old ilvl 51 cloak; unenchanted. | Enchant `+5 All Res [1888]`; upgrade to **`Arcanoweave Cloak`** (`ilvl 65`, `+1% Hit` + SP) or `Sapphiron Drape` (`68`) |
| **12** | **Trinket 1** | `Eye of the Beast` (`ilvl 63`, `id=13968`, rare) | Upgraded (`+2%` Crit / active burst — must press on CD!). | Pair with **`Royal Seal of Eldre'Thalas`** (`ilvl 62`, `id=18467`) when passive SP/MP5/Hit outweighs 2nd on-use |
| **13** | **Finger 2** | `Songstone of Ironforge` (`ilvl 60`, `id=12543`, rare) | **GOOD:** Pre-BiS ring worn by multiple Top-5 parses. | Keep as Ring #2 once `Band of the Unicorn` (`ilvl 48`) is replaced! |
| **14** | **Neck** | `Nacreous Shell Necklace` (`ilvl 61`, `id=22403`, rare) | **GOOD (Needs `+6 SP [8218]`):** Worn by `#1 Fear Thefearless`. | Enchant `+6 SP [8218]`; later `Orb of the Darkmoon` (`ilvl 65`) |
| **15** | **Trinket 2** | `Weakness Analyzer` (`ilvl 65`, `id=272438`, rare) | **META BiS:** Worn by **all 8 `#1` parses**! | Keep — press on **every** boss (skipped on F4, F18, F26)! |
| **16** | **Head** | `Tempestwing Circlet` (`ilvl 70`, `id=278280`, epic) | **RAID BiS EPIC (Needs `+8 SP [2544]`):** Worn by Top-5 parses! | Enchant `+8 SP [2544]` immediately! |

**Why Spell Hit Matters Even With `5/5 Suppression` (Proof From His `0.01s` Logs):**
Against level 63 raid bosses (`17%` base spell resist, `16%` spell hit cap), `5/5 Suppression` (`+10%` Affliction hit) still leaves a **`6%` miss chance on every Affliction cast** and a full **`16%` miss chance on `Shadow Bolt` and `Hellfire`**. Across the 8 bosses, Dis Enchanting suffered **`24` full spell resists** (`9` `Wrack`s, `7` `Bane of Agony`s, `5` `Corruption`s, `3` `Siphon Life`s, `1` `Bane of Doom` on F10 `@0:09.79`, `1` `Shadow Bolt` on F18, `3` `Hellfire` ticks).

Cross-referencing those `Misses` with his `0.01s` cast timestamps proves that **nearly every `1.50s` double-cast in his logs was a forced re-cast after a resist**:
- **F4 Well:** `0:49.17 Bane of Agony` **MISSED** → forced `0:50.69 Bane of Agony` (`1.52s` lost).
- **F10 Khalith:** `0:09.79 Bane of Doom` **MISSED** (put BoD on a 60s CD for `0` damage!); `0:20.29 Siphon Life` **MISSED** → `0:21.79` recast; `0:33.97 Corruption` **MISSED** → `0:35.46` recast; `2:14.90 Amplify Curse` + `2:15.35 Bane of Agony` **MISSED** → `2:16.85` recast!
- **F18 Amethrax:** `0:35.43 Siphon Life` **MISSED** → `0:36.93` recast; `0:38.44 Corruption` **MISSED** → `0:39.93` recast; `1:40.02 Amplify Curse` + `1:41.33 Bane of Agony` **MISSED** → `1:42.83` recast; `1:55.64 Corruption` **MISSED** → `1:57.13` recast!
- **F34 Del'lynar & F37 Torment:** `0:21.15 → 0:22.66 Corruption` (F34) and `1:24.62 → 1:26.12 Corruption` (F37) both **MISSED**!
Picking up **`4%–6%` Spell Hit** (via `Arcanoweave Cloak` / `Ban'thok Sash` / `Rune Band of Wizardry` / Forever's **Tier 1 `Demonheart` 2-Piece Hit Bonus `sp=1300966`**) caps Affliction spells at `99%/100%` hit, saving ~3 GCDs and ~900 mana per boss while eliminating missed `Bane of Doom` and `Amplify Curse` windows!

---

### Tip 5: Cut `Life Tap` Bloat by 65% (`89` Boss Life Taps vs `#1`'s `32` Total; `38/89` Cast Above `40%` Mana + `0` Demonic/Dark Runes)
Dis Enchanting cast **`89` `Life Tap`s across 8 bosses (`3.92 CPM`, `14.7%` of all boss casts = `133.5 seconds` of GCDs)** plus **`88` `Life Tap`s on trash (`177` total)** — nearly **3x as many** as all eight `#1` Affliction Warlocks combined (`32` total across 8 bosses: `0` on Well, `3` on Khalith, `2` on Amethrax, `7` on Tangleclaw, `1` on Chillhowl, `6` on Del'lynar, `0` on Torment, `13` on Sonya)!

Reconstructing his `5,742` mana pool (`300 Int` + `100%` `Greater Blessing of Wisdom` + `92%–100%` `Judgement of Wisdom` on 7/8 bosses) across every timestamp reveals **three distinct `Life Tap` habits costing ~55 boss GCDs**:
1. **Habitual Early Tapping Above `40%–80%` Mana (`38 / 89 = 42.7%` of all boss `Life Tap`s; `15` above `60%` mana!):**
   - **F34 Del'lynar (`8` Life Taps — `8 / 8` cast above `40%` mana!):** He tapped at `0:19.65` (`~68%` mana), `0:29.31` (`~65%`), `0:42.67` (`~55%`), `0:44.16` (`~69%`), **`0:55.57` (`~81%` mana!)**, `1:08.00` (`~77%`), `1:30.97` (`~71%`), and `2:21.35` (`~41%`), **finishing the kill with `~55%` unused mana**! At least **5 of those 8 GCDs** were 100% wasted.
   - **F37 Torment (`9` Life Taps — `8 / 9` cast above `40%` mana!):** Tapped at `0:19.46` (`~62%`) and `0:29.22` (`~69%`), both times **breaking `Wrack` after 1.50s**, and ended with `~40%` unused mana (`#1 Reck Skilgannon` cast **`0` Life Taps** on Torment!).
   - **F21 Tangleclaw & F18 Amethrax:** Double-tapped at `0:28.60 + 0:30.11` (`~61% → 75%` mana) on Tangleclaw and tapped at `0:32.44` (`~64%`) + `1:10.94/1:15.44/1:25.66/1:38.33/1:39.83` (`52%–66%` mana) on Amethrax (`~33%` ending mana).
   - **F41 Sonya (`17` Life Taps):** His final `Life Tap` at **`4:30.73`** broke a `Wrack` channel after `2.20s` literally **1.44 seconds before Sonya died (`4:32.17`)** (right after also breaking `Wrack` at `4:25.53` to refresh `Demon Armor` with 6.6s left in the raid!).
2. **13 Multi-Tap Chains (2x, 3x, and 4x Consecutive `Life Tap`s):** On **F21 Tangleclaw** (`1:26.13 → 1:27.65 → 1:29.13 → 1:30.64`) he pressed `Life Tap` **4 times in a row (6.0s of zero DPS)**; on **F26 Chillhowl** (`0:49.63 → 0:51.14 → 0:54.15` and `2:23.42 → 2:24.92 → 2:26.43`) and **F41 Sonya** (`3:25.54 → 3:27.04 → 3:28.55`) he triple-tapped **3 times in a row**. Unless moving while every DoT is already ticking, never chain 3–4 taps when 1 tap covers the next 15–20s of DoTs/Wrack.
3. **Zero `Demonic Runes` / `Dark Runes` Used All Night:** While teammates (`Syntak Arrow`, `Jet Lagg`, `Mass Totems`) popped `Dark Runes` and **6 of 8 `#1` Affliction Warlocks popped `Demonic Rune` (`sp=16666`)**, Dis used **`0` Runes**. Because `Demonic/Dark Runes` (`900–1,500` mana, **off-GCD**) sit on a separate cooldown from `Major Spellblasting Potion`, popping 1 Rune per boss + stopping `Wrack` clipping eliminates **45–55 `Life Tap` GCDs** (`70–82s` of extra `Wrack` channeling = **`+23,000–35,000` free boss damage**)!
- **Rule of Thumb:** Never `Life Tap` above `35%` mana unless forced to move while all instant DoTs are already fresh and `Shadow Trance` is not active; below `20%` boss HP, tap only the exact mana needed to reach `0%` at boss death!

---

### Tip 6: `Shadow Trance` (Nightfall) Audit — Capture the `11` Wasted Procs (`0/2` on Tangleclaw!) & Stop Breaking `Wrack` to Fire Them Early
Upgrading to `Nightfall 2/2` generated **`52` `Shadow Trance` procs on bosses** (from `668` `Corruption` ticks + `432` `Wrack` ticks = `1,100` eligible ticks, a `4.7%` observed proc rate!) and **`30` procs on trash (`82` total)**. Converting `47 / 52` (`90.4%`) on bosses and `24 / 30` (`80.0%`) on trash without a single hard-cast `Shadow Bolt` shows he **is** watching for the proc — but **two specific leaks** cost him ~`22,000+` damage:
1. **`11` Wasted `Shadow Trance` Procs (`5` Boss + `6` Trash):**
   - **F21 Elder Tangleclaw (`2` procs, `20.0s` buff uptime → `0` `Shadow Bolt`s fired!):** Both procs sat untouched for their entire `10.0s` duration (`2 x 10.0s = 20.0s`) while he spam-tabbed `Curse of the Elements` onto Rumblers and channeled `Hellfire`.
   - **F4 Well of Sorrow (`6` procs, `5.3s` uptime → `4` `Shadow Bolt`s fired):** `2` procs overwritten/expired during `Hellfire` / `Corruption` add-tabbing.
   - **F34 Del'lynar (`5` procs, `12.1s` uptime → `4` `Shadow Bolt`s fired):** `1` proc expired untouched (`10.0s` of the `12.1s` total uptime).
   - **All Trash (`30` procs, `81.7s` uptime → `24` `Shadow Bolt`s fired):** `6` procs expired (`~60s` of the `81.7s` uptime).
   - At his current `~860–1,047` avg instant `Shadow Bolt` (`~1,600–2,000` once enchanted/sacrificed) plus `Improved Shadow Bolt 5/5` (`Shadow Vulnerability +20%` Shadow damage for 12s on crits!), those `11` missed instant bolts cost **`~9,600` raw damage (`~19,000` geared)**.
2. **`29` of `47` Boss `Shadow Bolt`s Interrupted `Wrack` Mid-Channel:** Look at his average `Shadow Trance` hold time on bosses where he fired every proc: `7.3s / 9 = 0.81s` on Amethrax, `6.1s / 6 = 1.02s` on Torment, `4.2s / 4 = 1.05s` on Chillhowl — vs `#1` parses holding `Shadow Trance` for **`2.3s to 3.3s` on average** (`16.5s / 7` Khalith, `7.3s / 3` Amethrax, `13.2s / 4` Torment, `40.8s / 13` Sonya)! Why do `#1` Affliction Warlocks hold `Shadow Trance` for `2–3s`? **Because when `Nightfall` procs 2 seconds into `Wrack`, `#1` Warlocks finish the remaining `3–4` ticks of `Wrack` FIRST, then fire the instant `Shadow Bolt` before the 10-second `Shadow Trance` buff expires** — getting **both** all 6 `Wrack` ticks AND the instant `Shadow Bolt` without wasting upfront `Wrack` mana!

---

### Tip 7: `Bane of Doom` + `Curse of the Elements` Coexistence Proof & The `F41 Sonya` Pre-Avatar Immunity Trick
Dis Enchanting's own **F10 Khalith** and **F37 Torment** logs prove two critical Forever-server mechanics beyond doubt:
1. **`Bane of Doom` (`sp=603`) and `Curse of the Elements` (`sp=1311680`) 100% coexist on the SAME target simultaneously:** On **F37 Torment**, Dis cast `Bane of Doom → Ravus` at `0:01.77` and `Curse of the Elements → Ravus` at `0:14.96`. Both stayed active together, `Bane of Doom` detonated at `1:01.77` for **`4,412`**, he re-applied `Bane of Doom → Ravus` at `1:02.66`, and it detonated a second time at `2:02.66` for **`4,412`** (`8,824` total = **`15.73%` of his entire fight damage**, `89.64%` BoD uptime alongside `96.44%` CoE uptime!). Being the sole Warlock on `Curse of the Elements` **never** prevents using `Bane of Doom`.
2. **`Bane of Doom` shares the per-target *Bane* slot with `Bane of Agony` (1 Bane per target, AND `Bane of Doom` can CRIT with `Pandemic 3/3` — `#1 Reck Skilgannon` crit Torment for `12,574`!):**
   - **Why `#1` `35/11/5` Affliction Warlocks keep `Bane of Agony` on pure 1-target fights (`Amethrax`, `Chillhowl`, `Del'lynar`, `Tangleclaw`):** With `Improved Bane of Agony 2/2`, `Amplify Curse`, `Pandemic 3/3`, and `Soul Siphon 3/3`, rolling `Bane of Agony` deals **`8,000–9,000` damage per 60s** at Dis's current gear (`14,000–19,150` at BiS) vs `Bane of Doom`'s `4,412` normal (`~5,300` expected with crit) over 60s. (By contrast, Destruction and Demonology lack Agony/Pandemic talents, so they use `Bane of Doom` on every boss!)
   - **Where Dis Enchanting MUST Add / Fix `Bane of Doom`:**
     - **F41 Sonya Darkhallow (`4:32`) — The Pre-`Avatar of Vengeance` Immunity Trick:** At `3:16.59`, Sonya spawned `Avatar of Vengeance` and gained ~99% damage reduction until `~4:01` (`Bane of Agony` ticked on Sonya for **`1` damage [`Min=1`]** and `Corruption` ticked for **`2` damage [`Min=2`]**!). Dis wasted `Amplify Curse` + `Bane of Agony` on Sonya at **`3:12.04`** (4.5s before immunity!) and then spammed `Bane of Agony` **4 more times (`3:37.60`, `3:39.10`, `3:40.60`, `3:42.10`)** into shielded/resisting Sonya! Instead, **cast `Bane of Doom` on Sonya at `~3:10` right before `Avatar of Vengeance` spawns** (and save `Amplify Curse` + `Bane of Agony` for `Avatar of Vengeance` at `3:18`!): `Bane of Doom` silently counts down through Sonya's entire 45s immunity phase and **detonates at `~4:10` AFTER `Avatar of Vengeance` dies for a full `4,412–8,824` hit**!
     - **F10 Khalith (`3:46`, Two-Boss Fight):** Keep `Amplify Curse` + `Bane of Agony` rolling 100% on primary burn target `Broodweaver Arrax` and put `Bane of Doom` on `Khalith` on cooldown (`0:02`, `1:03`, `2:04` — he missed his `0:09.79` cast due to 0% gear hit, landed `1:14.82` for `4,411`, and **forgot to cast a 3rd `Bane of Doom` at `2:15`** when `91s` still remained in the fight!).
     - **F37 Torment (`2:14`, Two-Boss Fight):** Keep his exact `2x Bane of Doom` plan on `Ravus`, **but don't forget `Bane of Agony` on `Darlissa`** — he let `Bane of Agony` fall off `Darlissa` from `0:24.27` to `1:18.52` (**54.2 seconds of downtime**, dropping BoA uptime to `52.03%` vs `#1`'s `90.46%`!).

---

### Tip 8: Stop Dumping 34 Seconds of Opener Casts Into `Deepscar Seer` on `F26 Chillhowl` (`8%` Parse!) & Stop Padding `Coiled Gallows` on `F10 Khalith` (`11%` Parse!)
Why did Dis Enchanting score his worst parse of the entire raid (**`8th percentile`, `348.9 DPS`**) on **F26 Chillhowl** despite `99.83%` CoE uptime and `0` deaths?
- Look at WCL's `[PLAYER_DAMAGE_DONE_WITH_TARGET_SPLIT]` on F26 Chillhowl: **100.00% of ranked boss damage is `Chillhowl` only (`531.2k`) — all `149.3k` damage dealt to `Deepscar Seer` is EXCLUDED from WCL parses!**
- Now look at Dis Enchanting's opening **34 seconds (`0:00.28` to `0:33.57`)** on F26:
  `0:00.28 CoE → Seer` | `0:01.78 Siphon Life → Seer` | `0:03.28 Wrack → Seer` | `0:08.03 Wrack → Seer` | `0:14.11 Wrack → Seer` | `0:16.31 Shadow Bolt → Seer` | `0:17.81 Corruption → Seer` | `0:19.30 Corruption → Seer` | `0:20.81 BoA → Seer` | `0:22.30 BoA → Seer` | `0:25.31 CoE → Seer` | `0:28.31 Siphon Life → Seer` | `0:29.81 Wrack → Seer` | `0:32.06 Shadow Bolt → Seer` | `0:33.57 Wrack → Seer`!
- He spent **15 player casts (including 2 of his 4 `Shadow Trance` procs and two 24s `Bane of Agony` casts at `0:20.81`/`0:22.30` on an add that died at `0:40`!)** on `Deepscar Seer`, leaving **ZERO `Corruption` and ZERO `Siphon Life` on `Chillhowl` for the first `43.6` seconds of the boss fight**!
- **The Fix on Chillhowl:** Send `Zhaadrom` to `Spell Lock` / `Devour Magic` `Deepscar Seer`'s `Regrowth` (or let melee cleave Seer), put **all 4 core debuffs (`CoE`, `Bane of Agony`, `Corruption`, `Siphon Life`) onto `Chillhowl` in the first 6 seconds**, and only toss a bare `Corruption` onto Seer if needed — instantly recovering ~`15,000+` ranked boss damage (`+90+ DPS`).
- **Same Discipline on F10 Khalith (`Coiled Gallows`):** Between `2:27.44` and `3:25.03`, Dis spent **17 GCDs** (`5x Curse of the Elements`, `8x Corruption`, `2x 30s Siphon Life`, `2x Wrack`, `2x Shadow Bolt`) dumping `13,145` damage (`12.30%` of his total vs top guild Progress's `1.49%`) into short-lived `Coiled Gallows` roots while `Broodweaver Arrax` was still alive and wiping the raid. Never cast a 5-minute `Curse of the Elements` (5 times!) or 30-second `Siphon Life` on a root add that dies in a few seconds — fire an instant `Shadow Trance` bolt or `Wrack` to break out a teammate, while keeping full DoTs ticking on `Arrax` and `Khalith`!

---

### Tip 9: Stop Tab-Casting `Curse of the Elements` 5–6 Times Before Pressing `Hellfire` in a Zero-Mage Raid (`-45,624` Damage on `F21 Tangleclaw` Alone!)
Across 34 trash pulls + 8 bosses, Dis Enchanting cast `Curse of the Elements` **`158` times (`129` on trash = `18.70%` of all his trash casts, plus `10` casts on `Raging Rumblers` during `F21 Elder Tangleclaw`)**!

Look at his `0.01s` sequence whenever AoE adds spawn:
- **F21 Elder Tangleclaw Wave 1 (`1:04.55–1:13.55`):** Cast `CoE → Raging Rumbler` **5 times in a row** (`1:04.55`, `1:06.05`, `1:07.54`, `1:09.05`, `1:10.55`) + `Corruption` (`1:12.05`) before finally starting `Hellfire` at **`1:13.55`** (`9.0s` delay!).
- **F21 Elder Tangleclaw Wave 2 (`1:39.76–1:50.25`):** Cast `CoE → Raging Rumbler` **5 more times** (`1:39.76`, `1:41.25`, `1:42.75`, `1:44.25`, `1:48.76`) before starting `Hellfire` at **`1:50.25`** (`10.5s` delay!).
- **F16 Frost Elementals (`75.9s` trash pull):** Cast **`15` `Curse of the Elements`** (`5` before `0:13.93 Hellfire`, `4` before `0:39.83 Hellfire`, `6` before `1:10.88 Hellfire`)! Same pattern on `F1`, `F12`, `F14`, `F15`, `F19`, `F28`, `F33`, `F35`, `F40`.

**Why This Loses Massive AoE Damage in Your Specific 10-Man Comp:**
1. Your raid runs **0 Mages, 0 Elemental Shamans, and 0 Balance Druids** (Fury Warrior, Rogue, Ret Paladin, MM Hunter, Enh Shaman). On short-lived AoE packs, **90%+ of raid damage is Physical** — `Curse of the Elements` (`+10%` Fire/Shadow) primarily buffs only your own `Hellfire` (`~250`/tick), `Explosive Trap`, and `Magma Totem`.
2. Spending `7.5s–10.5s` (`5–7` GCDs + `1,000–1,200` mana) tabbing `CoE` onto 5 mobs sacrifices **`8–10` ticks of `Hellfire` across 5 mobs (`~10,000–12,500` damage)** just to gain `+10%` (`+25`/tick) on the final 5–6 ticks (`~625–750` damage) — a **net loss of `~9,500` damage per wave**!
3. Compare **F21 Elder Tangleclaw (`2:28`)** directly against `#1 Jtp One` (**exact same `2:28` fight length!**): `#1 Jtp One` cast **`1` `Curse of the Elements` total** (on the boss, **`0` on Rumblers**) and channeled `5` `Hellfire`s for **`44.4s` → `315` hits = `79,058` `Hellfire` damage (`533.4 DPS`)**. Dis cast **`11` `CoE`s** and channeled `5` late/clipped `Hellfire`s for **`30.7s` → `134` hits = `33,434` damage (`225.6 DPS`)** — losing **`45,624` damage (`-307.8 DPS`)** on the exact same kill timer!
- **The Fix:** Put `CoE` **only** on high-HP elites/bosses (`>30s` time-to-live). When `Raging Rumblers`, `Corrupted Tears`, `Spiderlings`, or 4+ trash mobs group on the tanks, give tanks `2s` for snap threat (`Thunder Clap` / `Consecration`) and go **straight into a full 15-second `Hellfire`**!

---

### Tip 10: Trash `Hellfire` Channel Survival (`101.6k` Self-Damage + `47.6k` Glaive Cleave) & Cut the `26` `Drain Soul (Rank 1)` Channels (`338` Total Damage!)
On trash, `Hellfire` (`42` casts, `372,085` dmg = `48.53%` of his trash output) makes Dis Enchanting's AoE respectable, **but two trash habits cost him `25.5%` inactive time (`74.44%` trash active %) and heavy self/cleave damage**:
1. **Clipped `Hellfire` Restarts & Standing in `Glaive` Cleave Without a Shield:** A full `Hellfire` (`1,300` upfront mana) lasts `15.0s`, yet across `42` trash casts he averaged `10.2` ticks (`428` self-ticks, `101,605` self-damage), frequently restarting after `4.3s–8.5s` due to pushback/aggro/damage (`F28`: `7.28s`, `4.31s`; `F32`: `4.62s`, `6.08s`; `F27`: `8.45s`; `F35`: `9.56s`; `F21`: `7.19s` with `17` melee hits + `6` Crushing Blows + `Dazed`). Worse, stepping into melee range of `Vor'danaar Huntress`/`Sentinel` packs exposed him to **`74` `Glaive` (`sp=1300342`) bounces for `47,604` damage** (`23.3%` of all trash damage taken), while he had `Power Word: Shield` for only **`3.3s` (`1` cast!) across all 34 trash pulls**. Ask `Maes Tro` for a pre-channel `Power Word: Shield` before stepping in to `Hellfire` (preventing pushback and soaking the opening self-ticks), and on **2–3 target `Vor'danaar Huntress/Sentinel` packs**, stay at 30 yards multi-dotting `Corruption` + `Bane of Agony` + `Wrack` instead of eating `Glaive` cleave in melee!
2. **`26` `Drain Soul (Rank 1)` (`sp=1120`) Casts on Trash for `338` Total Damage (`13.0` dmg/cast over `~54s`!):** While Dis completely fixed execute shard-draining on bosses (`0` boss `Drain Soul` casts), on trash he spent `3.08%` of all combat (`~54 seconds`) channeling **`26` `Drain Soul (Rank 1)`** casts (plus `2` `Drain Soul Rank 4` `[sp=11675]`) despite consuming only **~12 Soul Shards** across the entire 80-minute raid (`4` `Bane of Doom`, `3` `Major Healthstone`, `~2` `Soulstone`, `2` `Create Firestone`, `~1` pet summon)! Enter raid with 20–24 shards pre-farmed, stop conjuring `Firestone`s, and only tap a dying mob with **max-rank `Drain Soul` (`sp=11675`)** in the final `1.5s` of its life if your shard count actually dips below 6.

---

### Tip 11: Stop Burning Trinkets on Pre-Boss Trash (`F9`/`F20`) & Sync Both Trinkets + `Amplify Curse` + `Major Spellblasting Potion` on Every Boss
Dis Enchanting has **two strong on-use DPS trinkets** equipped on every fight — **`Eye of the Beast` (`sp=1287840`, 2-min CD, `20s` buff)** and **`Weakness Analyzer` (`Analyzing Weaknesses` `sp=1291101`, `20s` buff)** — plus **`Amplify Curse` (`sp=18288`)** and **`Major Spellblasting Potion` (`sp=1251932`, `30s` buff)**. Yet across 8 boss kills, his cooldown activation rate was severely fragmented:

| Boss (Duration) | `Eye of the Beast` | `Weakness Analyzer` | `Major Spellblasting Pot` | `Amplify Curse` | What Went Wrong |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **F4 Well (`2:08`)** | `1` (`@1:36.79`) | **`0` (SKIPPED!)** | `1` (`@1:48.88` — `18.9s` left!) | Pre-pull (`0.0s` — expired!) | Held EotB 97s, popped Potion 19s before kill, forgot AW, didn't cast BoA until `0:24.97`! |
| **F10 Khalith (`3:46`)** | **`0` (Burned on F9 trash!)** | `1` *(Pre-popped `3.8s` early, `0` 2nd use!)* | `1` (`@1:05.49`) | `1` (`@2:14.90` — BoA missed!) | Popped EotB on 32s trash `F9`, missed 2nd AW at `2:00`, held Amp Curse 135s! |
| **F18 Amethrax (`2:11`)** | `1` (`@0:00.47`) | **`0` (SKIPPED!)** | `1` (`@0:04.94`) | `1` (`@1:40.02` — BoA missed!) | Great EotB+Pot opener, but forgot AW completely and held Amp Curse 100s! |
| **F21 Tangleclaw (`2:28`)** | **`0` (Burned on F20 `@4:02`!)** | `1` (`@0:43.28`) | `1` (`@0:06.23`) | `1` (`@1:21.64`) | Popped EotB 12s before F20 trash ended, locking it out for Tangleclaw! |
| **F26 Chillhowl (`2:44`)** | `1` (`@0:43.61`) | **`0` (SKIPPED!)** | **`0` (NO POTION!)** | `1` (`@0:47.89`) | Zero AW, zero Spellblasting Potion, 44s delay on EotB/Amp Curse! |
| **F34 Del'lynar (`2:39`)** | `1` (`@0:01.09`) | `1` (`@0:28.62` — broke `Wrack`!) | `1` (`@0:05.06`) | `1` (`@0:01.09`) | Best opener of raid — just popped AW 0.81s into a `Wrack` channel! |
| **F37 Torment (`2:14`)** | `1` *(Pre-popped `1.1s` early)* | `1` (`@0:32.04`) | **`0` (NO POTION!)** | Pre-pull (`@0:00.27`) | Forgot `Major Spellblasting Potion`! |
| **F41 Sonya (`4:32`)** | **`1 / 3`** (`@1:20.47`) | **`1 / 2+`** (`@2:42.34`) | **`1 / 2`** (`@0:03.69`) | `2` (`@0:00.58`, `@3:12.04`) | **4:32 fight allows 3 uses of 2-min trinkets (`0:00`, `2:02`, `4:04`) & 2 Potions — got only 1 of each!** |

**The Fix:**
1. **Never press 2-minute trinkets in the final 90 seconds of a pre-boss trash pull** (`F9` before Khalith, `F20 @4:02.52` before Tangleclaw, `F39 @1:13.23` before Sonya).
2. **Standard Boss Opener (`0:00–0:06`):** `Curse of the Elements` (if solo Lock, so raid gets `+10%` from `0:01`) → `Eye of the Beast` + `Major Spellblasting Potion` + `Amplify Curse` + **`Bane of Agony`** → **`Corruption`** → **`Siphon Life`** → full 6.0s **`Wrack`** (snapshots your `30s` Spellblasting Potion + `20s` trinket window onto every DoT!). Once Trinket #1's 20s shared lockout ends at `0:21`, pop **`Weakness Analyzer`** right *before* refreshing `Corruption`/`Bane of Agony` and starting a fresh 6.0s `Wrack` — and on `4:00+` fights like Sonya, hit Trinkets again at `2:05` and `4:05` plus a 2nd `Major Spellblasting Potion`!

---

### Tip 12: `F10 Khalith` Death Forensics (`3:25.56` — Literal `76-HP Overkill`!) & Missing Consumables (`Elixir of Fire Power` + `Sappers` + `Demonic Runes`)
Dis Enchanting's **only death in all 42 fights** occurred at **`3:25.56` on F10 Khalith** (`Death #6` of 9, 3.63s after off-tank `Eg Bert` died to `Ruinous Blight` at `3:21.93`). While the raid was already collapsing, look at the exact `0.01s` survival lesson in his final 3.6 seconds:
- `3:21.93`: Off-tank `Eg Bert` dies; `Ruinous Blight` hits Dis Enchanting for `900` (`1,022` absorbed by `Power Word: Shield`), leaving him at **`5,295 / 6,324` HP (`83.7%`)** while loose `Broodweaver Arrax` (on whom Dis had `56,650` threat!) turns toward him.
- `3:22.03` (**0.10s after his tank died!**): Dis Enchanting presses **`Life Tap`** (sacrificing ~`660` HP when he still had ~`31%` mana and only ~20s left on the boss!), then casts `Siphon Life → Coiled Gallows` (`3:23.52`) and `Wrack → Coiled Gallows` (`3:25.03`).
- `3:25.54`: Loose `Broodweaver Arrax` melee-crits Dis Enchanting at `4,874 / 6,324` HP for **`4,950` damage (`4,874` + `76 OVERKILL`)** — while his **`Major Healthstone` (`sp=11732`, `+1,200–1,440` HP) sat unused in his bag** (`0` Healthstone casts on Khalith, vs `1` each on F26, F37, F41)!
- **Takeaway:** Skipping that single reflex `Life Tap` at `3:22.03` after a tank death — or pressing `Major Healthstone` / `Death Coil` (`sp=17926`, `+300+` drain heal — notice `#1` parses cast `Death Coil` on cooldown as an instant mobile nuke + self-heal while Dis cast **`0` `Death Coil`s all raid**!) — turns a `76-HP` overkill into surviving the kill at `~600–1,800` HP!
- **Final Consumable Polish to Match `#1` Parses:** Keep his excellent `Flask of Supreme Power` + `Shadow Power` + `Greater Arcane Elixir` + `Well Fed`, and add:
  1. **`Demonic Runes` / `Dark Runes`** (`1` per boss — `#1` priority consumable missing from his bags).
  2. **`Elixir of Fire Power` (`sp=7844`, `+40 Fire SP`)** — stacks alongside `Shadow Power` + `Greater Arcane Elixir` on `#1` parses (`Obban`, `Jtp One`, `Buttery Popcorn`, `Goon Ology`) and supercharges all `49` `Hellfire` channels on trash, Well of Sorrow, and Elder Tangleclaw!
  3. **`Goblin Sapper Charges` (`sp=13241`) / `Dense Dynamite` (`sp=23063`)** — off-GCD AoE burst during `Hellfire` packs (`Raging Rumblers`, `Corrupted Tears`, `Chillhowl`, `Sonya` Avatar phase).
  4. **`Rumsey Rum Black Label` (`+15 Stamina`)** & **`Potion of Elemental Purging` (`sp=1252558`)** pre-popped before `Elder Tangleclaw` (used once by Dis on trash and by `#1 Jtp One` for `92.4%` uptime on Tangleclaw!).

---

## 4. Prioritized Action Plan for Next Lockout (Projected Gain: `+380 to +520 DPS`)

1. **Before Raid (Town Prep — `+151–157 SP`, `+1% Crit`, `+4–6% Hit`):** Put **`+65 Spell Power` (`7662`)** on your 2H Staff + **`Brilliant Wizard Oil` (`temp=2627`)**, enchant Wrist (`+16 SP`), Head/Legs (`+8 SP`), Neck/Chest/Hands/Feet (`+6 SP` / `Boot Speed`), craft/farm **`Felcloth Gloves` (`ilvl 62`)**, **`Felcloth Shoulders` / `Burial Shawl` (`ilvl 61–62`)**, **`Robe of the Void` (`ilvl 62`)**, and replace `Band of the Unicorn` (`ilvl 48`) + `Tidesong Wand` (`ilvl 52`), adding `Demonic Runes` and `Elixir of Fire Power` to your bags.
2. **Pre-Pull Boss Habit (`+60–140 DPS`):** **Sacrifice Succubus (`Demonic Sacrifice` → `+15% Shadow Damage`)** on all 7 zero-utility bosses (keeping Felhunter only for F20 Blackmaw, F26 Chillhowl's 15s Seer opener if needed, and F27–F40 Vor'danaar Priestess trash — and actively purging on F28/F36/F39 Jailer packs too!), and drop **Doomguard / Infernal** on Chillhowl or Sonya.
3. **In-Fight Cast-Bar Discipline (`+150–220 DPS`):** Let every **`Wrack` channel tick all 6 times (`6.0s`)** — never clip `Wrack` at `1.5s–2.3s` for an early `Life Tap` or immediate `Shadow Trance` bolt (finish `Wrack`, *then* fire your instant `Shadow Bolt` within its 10s window, and never let `Shadow Trance` expire like `0/2` on Tangleclaw!), stop `Life Tapping` above `35%` mana, dot **Chillhowl** first on F26, drop **`Bane of Doom` on Sonya at `3:10`** right before `Avatar of Vengeance` immunity, and go **straight into `Hellfire`** on AoE packs without spending 5–6 GCDs tab-casting `Curse of the Elements` first!
