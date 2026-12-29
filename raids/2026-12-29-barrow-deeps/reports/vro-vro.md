# Vro Vro — Fury Warrior Deep-Dive Raid Review
**Report:** `GDajkbXBRAv4wfgd` — *The Barrow Deeps (10-Man, Zone 3003 — Classic+ Forever)*  
**Player:** **Vro Vro** (Source ID `10` | Night Elf Fury Warrior | ilvl `63` | Talents `17 / 34 / 0`)  
**Scope:** All 8 Boss Kills (`22:42` boss combat, 0 wipes; Umbrinoth skipped) + All 34 Trash Pulls (`29:13` trash combat)  
**Benchmark:** Server `#1`–`#5` Fury Warrior parses on every encounter + `#1` Speedrun guild `<Progress>` (`KZ3RCLbBNnmYaAkW`)

---

## 1. Executive Scorecard

### Full-Raid Output Summary
* **All Bosses Combined:** **`882,552` damage (`647.8 DPS`, `77` WCL Parse / `77` ilvl Parse, `87.26%` active)** — `#4` overall in the raid behind `Syntak Arrow` (`717.9`), `Mega Pìnt` (`701.4`), and `Mass Totems` (`666.1`).
* **All Trash Combined (34 Pulls):** **`967,066` damage (`552.0 DPS`, `79.36%` active)** — `#3` overall on trash, trailing `#2 Claude Pal` (`967,599`) by **533 total damage** (`0.3 DPS`) and `#1 Syntak Arrow` (`1,143,270`).
* **Full Raid Combined (Bosses + Trash):** **`1,849,618` total damage (`14.15%` of raid damage)** + **`10` of the raid's `25` successful interrupts (`40.0%` raid share — #1 in the raid)**.
* **The Headline Story:** When Vro Vro is planted in melee range with multi-target cleave and incoming rage, his raw rotational ceiling is genuinely **95th–99th percentile** — highlighted by his **99 parse (`1,023.1 DPS`, #1 in the raid by +150.6 DPS)** on **Elder Tangleclaw** achieved **with `0.00%` Battle Shout, `0.00%` Trueshot Aura, `0.00%` Retribution Aura, and completely desynced cooldowns**, plus **95 parses** on **Del'lynar Songwood** and **Torment of the Sayaad** (also with `0.00%` Battle Shout!). What dragged his overall boss average down to `77` were **five massive, recurring execution leaks**:
  1. **Chronic Cooldown Holding (`1:36`–`2:34` into fights):** Costing **101.3 seconds of active boss `Death Wish` uptime**, **6 entire `Mighty Rage Potions`**, **2 `Blackhand's Breadth` activations**, and **6–8 free trash `Death Wish` windows**.
  2. **Catastrophic `Battle Shout` Drops:** **`0.00%` personal uptime on THREE entire boss kills** (`F18 Amethrax`, `F21 Elder Tangleclaw`, `F37 Torment of the Sayaad`), a `13.0s` drop inside his `Recklessness`/`Death Wish` Execute window on `F4 Well of Sorrow`, and `39.77%` downtime on trash.
  3. **`F10 Khalith` Death at `2:52.71` (`22` Parse):** Popping `Death Wish` at `2:19.71` (`0.84s` before getting Fixated and `4.98s` before getting hung in `Coiled Gallows` at `2:24.69`), amplifying `Coiled Gallows`'s strangle damage by `+20%` (`590/s -> 708/s`) for `25s` while paralyzed as the raid failed to break him out.
  4. **`F26 Chillhowl` Botched Pull (`48` Parse) & `F41 Sonya` Darkness Downtime (`80.21%` Active):** `40.3s` spent killing a `149.3k`-HP `Deepscar Seer` trash add that Warcraft Logs strips 100% from boss DPS credit, and `53.9s` of lost uptime wandering blind during Sonya's three `22s` `Enveloping Shadows` phases while she remained fully attackable.
  5. **Forever Classic+ Meta Gaps (`17/34/0` vs `18/33/0` `Spearing Strike` + Critting `Rend`, Missing Head/Neck/Leg Haste Enchants, Overcapped `Flask of Natural Accuracy`, and Paying a 46-Cast `Sunder Armor` Tax in a 2-Tank Raid).**

---

### Table 1A: All 8 Bosses + Trash Performance & Rotational Scorecard

| Fight & Boss | Kill Time (*#1 Time*) | Vro DPS (**Parse**) | Server `#1` Fury DPS | Active % | Personal B.Shout % | Flurry / Enrage % | BT Casts (*CPM*) | WW Casts (*CPM*) | HS + Cleave (*CPM*) | Exec / OP / Sunder | Primary Limiting Factor |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4 Well of Sorrow** | `2:07.7` (*2:06.1*) | **941.9** (**81**) | `1,825.7` (*Lil Peep*) | ~94%+ | `89.8%` | `79.8%` / `0.0%` | `18` (*8.5*) | `13` (*6.1*) | `37` + `0` (*17.4*) | `6` / `4` / `2` | **Only 1 Windfury proc (`5.7 DPS` vs `#1`'s `133.9`)**; BShout dropped `13.0s` inside DW/Reck; missed 1st Mighty Rage |
| **F10 Khalith** | `3:46.0` (*2:03.8*) | **369.4** (**22**) | `1,402.5` (*Maerka*) | **65.5%** | `76.4%`* | `43.7%` / `0.0%` | `13` (*3.5*) | `15` (*4.0*) | `2` + `15` (*4.5*) | `0` / `6` / **`12`** | Held CDs `2m20s` -> trapped in `Coiled Gallows` `@2:24.69` w/ DW `+20%` dmg taken -> **died `@2:52.71`**; `12` Sunders |
| **F18 Amethrax** | `2:11.4` (*1:46.2*) | **731.4** (**90**) | `1,150.6` (*Davix*) | ~95%+ | **0.0%** | `75.7%` / `9.1%` | `16` (*7.3*) | `15` (*6.8*) | `28` + `0` (*12.8*) | `7` / `5` / `3` | **`0.0%` personal Battle Shout** (out of Dingyy's shout range!); held DW to `1:44.75` (`3.3s` clipped); missed 1st MR |
| **F21 Tangleclaw** | `2:28.2` (*1:11.1*) | **1,023.1** (**99**) | `1,596.4` (*Bobin*) | ~98%+ | **0.0%** | `87.8%` / `59.9%` | `19` (*7.7*) | `16` (*6.5*) | `11` + `16` (*11.0*) | `10` / `0` / `3` | **`0.0%` Battle Shout + `0.0%` Trueshot**; popped BB (`2:07.15`) & MR (`2:09.09`) *after* Reck & DW expired! |
| **F26 Chillhowl** | `2:43.6` (*1:06.9*) | **489.6** (**48**) | `1,237.8` (*Lunky*) | `92.2%` | `100%` | `71.2%` / `0.0%` | `18` (*6.6*) | `13` (*4.8*) | `18` + `5` (*8.4*) | `10` / `3` / `3` | **`40.3s` fighting `Deepscar Seer` (`0` WCL parse credit)** + popped DW `@2:34.34` (**`9.3s` uptime, 69% wasted!**) |
| **F34 Del'lynar** | `2:39.5` (*2:08.9*) | **599.9** (**95**) | `896.8` (*Only Blast*) | `90.4%` | `96.4%` | `66.9%` / `0.0%` | `14` (*5.3*) | `12` (*4.5*) | `20` + `0` (*7.5*) | `6` / `6` / `4` | Held DW/BB/MR until `2:09.92`; **5 frontal Parries + 1 Block**; missed 1st Mighty Rage; `9.6s` Time Stop |
| **F37 Torment** | `2:13.9` (*1:39.5*) | **702.3** (**95**) | `1,325.9` (*Tarcin*) | ~95%+ | **0.0%** | `79.6%` / `26.9%` | `16` (*7.2*) | `12` (*5.4*) | `14` + **`0`** (*6.3*) | `8` / `2` / **`11`** | **`0.0%` Battle Shout**; bosses tanked apart (**`0` Cleaves** vs `#1`'s `28` Cleaves for `46.2k`!); DW `@1:55.74` (`11.9s` clipped); `11` Sunders |
| **F41 Sonya** | `4:32.2` (*5:21.2*) | **592.4** (**90**) | `806.0` (*Wayners*) | **80.2%** | `100%` | `64.1%` / `8.9%` | `24` (*5.3*) | `16` (*3.5*) | `31` + `7` (*8.3*) | `16` / `5` / **`8`** | **`53.9s` downtime** losing Sonya in 3 `Enveloping Shadows` phases; WW fell to `3.5` CPM; no pull `Blackhand's Breadth` |
| **ALL TRASH (34x)** | `29:13` | **552.0** (`#3`) | — | `79.4%` | **`60.2%`** | `65.7%` / `10.1%` | `161` (*5.5*) | `152` (*5.2*) | `27` + `151` (*6.1*) | `14` / `31` / `30` | **`0` Death Wishes & `0` Blackhand's Breadths** in `29:13` of trash; `39.8%` missing Battle Shout; `0` Sappers |

*\*On F10 Khalith, Vro Vro had `100.0%` Battle Shout while alive (`172.7s / 172.7s`), dropping to `76.43%` of fight duration upon dying at `2:52.71`.*

---

### Table 1B: Complete Cooldown, Potion & Active Trinket Timing Audit

Cooldown parameters verified directly from report events: **`Death Wish [12328]`** = `30.0s` buff, `3:00` CD; **`Mighty Rage Potion [17528]`** = `20.0s` `+60 Str` + `45–75 Rage`, **`2:00` CD** (verified on F26: `0:32.78 -> 2:37.20`); **`Blackhand's Breadth [1318944]`** = `20.0s` active enemy debuff; **`Elune's Light [1259799]`** = `15.0s` racial; **`Recklessness [1719]`** = `15.0s` buff, `30:00` CD; **`Bloodrage [2687]`** = `10.0s` buff, `1:00` CD.

| Fight (Duration) | `Death Wish` Timestamp(s) (*Active / Max*) | `Mighty Rage` Timestamp(s) (*Uses / Max*) | `Blackhand's Breadth` Timestamp(s) | `Recklessness` / `Elune's Light` | `1st Bloodrage` (*Total / Max*) | Forensic Verdict & Wasted Value |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **F4 Well** (`2:07.7`) | `1:36.44` (*30.0s / 30s*) | `1:39.78` (**1 / 2**) | `1:37.49` (**1 / 1–2**) | Reck `@1:51.44` (`15.0s`), Elune (`15.0s`) | `0:20.80` (`2 / 3`) | **Missed 1st Mighty Rage (`0:00` pull + `2:00` Exec)**; Battle Shout expired `1:47.4–2:00.44` right inside DW+MR+Reck! |
| **F10 Khalith** (`3:46.0`) | `2:19.71` (**`5.0s` active** / *60s across 2 uses!*) | `2:20.08` (**1 / 2**, *`4.6s` active!*) | `2:18.46` (**1 / 2**, *`6.2s` active!*) | Elune (`15.0s`, *paralyzed!*) | `0:01.80` (`3 / 4`) | **Worst CD disaster of raid:** Held 2m20s -> missed 2-use fight (`0:05` + `3:05` DW, `0:05` + `2:05` MR) -> trapped `@2:24.69` (`55.0s` active DW lost + killed him!). |
| **F18 Amethrax** (`2:11.4`) | `1:44.75` (*26.7s / 30s* — **3.3s clipped**) | `1:46.12` (**1 / 2**) | `1:46.48` (**1 / 1–2**) | Elune (`15.0s`) | **`0:54.43`** (`2 / 3`) | **Clipped `3.3s` of DW**; **missed 1st Mighty Rage** (`0:00` + `2:00`); held 1st Bloodrage `54.4s` (`1` cast lost). |
| **F21 Tangleclaw** (`2:28.2`) | `1:37.46` (*30.0s / 30s*, ends `2:07.46`) | **`2:09.09`** (**1 / 2**, *19.1s — **0.9s clipped***) | **`2:07.15`** (**1 / 2**) | Reck `@1:51.97` (ends `2:06.97`), Elune (`15.0s`) | `0:08.69` (`3 / 3`) | **Severe Desync + Missed Pot:** Pressed `Blackhand's Breadth` (`2:07.15`) & `Mighty Rage` (`2:09.09`) **AFTER Recklessness & Death Wish expired**! Missed pull MR. |
| **F26 Chillhowl** (`2:43.6`) | **`2:34.34`** (**`9.3s` / 30s — 20.7s WASTED!**) | `0:32.78` (*on trash Seer!*) & **`2:37.20`** (*`6.4s` / 20s!*) | `2:21.62` (*20.0s*) | Elune (**`9.3s` / 15s — 5.7s clipped**) | **`0:59.64`** (`2 / 3`) | **69% of DW (`20.7s`) & 68% of MR#2 (`13.6s`) wasted** at boss death; MR#1 burned on 0-credit `Deepscar Seer`; held Bloodrage `59.6s`. |
| **F34 Del'lynar** (`2:39.5`) | `2:09.92` (*29.6s / 30s* — **0.4s clipped**) | `2:11.90` (**1 / 2**) | `2:09.94` (**1 / 2**) | Elune (`15.0s`) | `0:32.81` (`2 / 3`) | **Missed 1st Mighty Rage** (`0:05` + `2:11`); held Bloodrage `32.8s` (`1` cast lost). |
| **F37 Torment** (`2:13.9`) | **`1:55.74`** (**`18.1s` / 30s — 11.9s WASTED!**) | **`1:57.73`** (**1 / 2**, *`16.1s` — **3.9s clipped***) | `1:55.89` (*18.0s — 2.0s clipped*) | Elune (`15.0s`) | `0:39.19` (`2 / 3`) | **40% of DW (`11.9s`) & 20% of MR (`3.9s`) wasted** at boss death; **missed 1st Mighty Rage** (`0:00` + `1:58`); held Bloodrage `39.2s`. |
| **F41 Sonya** (`4:32.2`) | `0:05.46` & `3:32.54` (**2 / 2**, *60.0s / 60s!*) | `0:06.42` & `3:54.07` (**2 / 2**, *40.0s / 40s*) | `3:32.53` (**1 / 2 — missed pull cast!**) | Reck `@3:48.81` (`15.0s`), Elune **2x** (`30.0s`) | **`1:09.75`** (`3 / 5`) | **Finally popped DW+MR on pull (`0:05`) -> got 2 full sets!** Forgot pull `Blackhand's Breadth`; delayed MR#2 `21.5s` past DW#2; lost `2` Bloodrages. |
| **ALL TRASH** (`29:13`) | **0 casts** (*0 / 6–8 free windows*) | **0 casts** | **0 casts** (*0 / 8+*) | **0 Elune's Light** | `29` casts (`1.0` CPM) | Left **6–8 free `Death Wish` + `Blackhand's Breadth` + `Elune's Light` windows** completely unused across 29 minutes of trash! |

---

### Table 1C: Trash Output & Target Priority Breakdown (`ALL_TRASH_COMBINED` — 34 Pulls, `1,753s`)

| Ability | Total Damage | % of Trash | Casts (*CPM*) | Landed Hits (*Hits/Cast*) | Crit % | Dodge / Parry / Miss | Top Trash Targets Hit & Forensic Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Melee (Auto)** | `296,988` | `30.71%` | `1,044` | `880` (`333` Hit, `306` Crit, `235` Glance, `6` Block) | `34.8%` | `5.9%` D / `1.1%` P / `8.6%` M | `Vor'danaar Sentinel` (`29.5k`), `Vor'danaar Huntress` (`29.0k`), `Jailer` (`19.6k`), `Frost Elemental` (`19.3k`), `Blackmaw Shaman` (`18.0k`) |
| **Whirlwind (MH `[1680]` + OH `[462891]`)** | **`249,199`** (`153.2k` + `96.0k`) | **`25.77%`** | `152` (*5.2*) | `366` MH + `371` OH (**`2.41`–`2.44` targets/cast**) | `29.8%` / `29.6%` | `8.5%` / `7.9%` (D+P) | `Vor'danaar Huntress` (`34.1k`), `Frost Elemental` (`31.2k`), `Sentinel` (`25.8k`), `Jailer` (`17.9k`), `Blackmaw Shaman` (`14.1k`) |
| **Cleave `[20569]`** | `137,447` | `14.21%` | `151` (*5.2*) | `283` (**`1.87` targets/cast**) | `28.6%` | `4.71%` (`12` D, `2` P) | `Huntress` (`22.2k`), `Sentinel` (`16.5k`), `Frost Elemental` (`14.3k`), `Deathvenom Crawler` (`10.3k`), `Jailer` (`10.2k`) |
| **Bloodthirst `[23894]`** | `106,520` | `11.01%` | `161` (*5.5*) | `146` | `30.1%` | `9.32%` (`11` D, `4` P) | `Huntress` (`12.0k`), `Sentinel` (`12.0k`), `Jailer` (`8.8k`), `Fel Pollutant` (`7.4k`), `Fungal Abomination` (`7.0k`) |
| **Windfury Totem `[10610]`** | `69,776` | `7.22%` | — | `145` | `31.7%` | `3.97%` (`4` D, `2` P) | `Sentinel` (`8.4k`), `Huntress` (`7.1k`), `Oghma` (`5.8k`), `Frost Elemental` (`5.7k`), `Vor'danaar Priestess` (`5.2k`) |
| **Deep Wound `[412613]`** | `33,381` | `3.45%` | — | `616` ticks | — | — | `Huntress` (`4.9k`), `Sentinel` (`3.2k`), `Blackmaw Shaman` (`2.4k`), `Priestess` (`2.3k`), `Fel Pollutant` (`2.1k`) |
| **Shadow Bolt `[1305398]`** *(Deathbringer)* | `23,414` | `2.42%` | — | `139` procs | `16.5%` | `0%` | `Huntress` (`2.9k`), `Frost Elemental` (`2.1k`), `Priestess` (`2.0k`), `Sentinel` (`1.9k`), `Crystal Revenant` (`1.6k`) |
| **Overpower `[11584]`** | `20,464` | `2.12%` | `31` (*1.1*) | `31` (`27` Crits!) | **`87.1%`** | `0%` | `Fungal Abomination` (`4.8k`), `Wildkin` (`2.1k`), `Deepscar Wendigo` (`2.0k`), `Blackmaw Shaman` (`1.6k`) |
| **Heroic Strike `[11567]`** | `16,090` | `1.66%` | `27` (*0.9*) | `25` | `24.0%` | `7.41%` (`2` D) | Correctly reserved almost exclusively for single-target mini-bosses: `Ze'flaera` (`4.7k`), `Fungal Abomination` (`4.2k`), `Oghma` (`3.8k`)! |
| **Execute `[20647]` + Utility** | `13,787` | `1.43%` | `14` Exec, `13` Pummel, `6` VR | `14` Exec | `21.4%` | — | `1,753s` total: **#1 on `F32 Vor'danaar Jailer` (`654.3 DPS`)**, strong on `F28` (`728.8 DPS`) & `F35 Oghma` (`715.2 DPS`); slow start on `F1` (`48.5%` active, `380.1 DPS`). |

---

## 2. What Vro Vro Does Legitimately Well

1. **99th-Percentile Multi-Target & Totem-Switching Mastery on `F21 Elder Tangleclaw` (`1,023.1 DPS` — #1 in the Raid by +150.6 DPS):**
   * On `Elder Tangleclaw` (`2:28.2`), `Whirlwind` registered **`53` `Immune` hits** because Tangleclaw's summoned `Wind/Earth/Fire/Water Totems` are immune to AoE Whirlwind (`Whirlwind` only damaged `Raging Rumbler` `11.9k`, `Elder Tangleclaw` `7.9k`, and `Crushing Waters` `1.5k`).
   * Vro Vro recognized this immediately: he stayed `100.00%` in `Berserker Stance`, pivoted his rage dump into **`16` `Cleaves` that landed `32` hits (`2.00` hits/cast — 100% 2-target efficiency, `53.1%` crit, `23,446` damage / `158.2 DPS`)**, and directly targeted `Wind Totem` (`3,604` BT + `5,813` Cleave + `1,373` WF), `Water Totem` (`1,910` BT + `756` WF), `Fire Totem` (`1,167` Execute + `1,245` BT + `1,520` Cleave), and `Earth Totem` (`970` BT + `1,734` Cleave + `959` WF). Riding `87.79%` Flurry and `59.90%` Enrage uptime, he parsed a **99 (`1,023.1 DPS`)** despite missing **Battle Shout (`0%`)**, **Trueshot Aura (`0%`)**, and **Retribution Aura (`0%`)**!
2. **Raid-Leading Interrupt & Healer-Mob Lockdown (`10 / 25` Raid Interrupts = `40.0%` of the Entire Raid):**
   * Across the full report, Vro Vro cast `Pummel [6554]` `16` times and landed **`10` confirmed interrupts** — more than any other player or Warlock pet in the raid:
     * Shut down `Blackmaw Shaman` *Healing Wave* twice on the 4m17s `F20 Blackmaw Ursa` marathon (`2:27.32`, `3:47.35`), `Legashi Warlock` *Shadow Bolt* on `F19` (`1:19.01`), `Deepscar Seer` *Regrowth* on `F26 Chillhowl` (`0:29.30`), `Vor'danaar Priestess` *Prayer of Healing* three times (`F27 @0:27.26`, `F32 @0:18.69`, `F40 @0:21.70`), `Hungering Felhound` *Plague Mind* twice on `F33` (`0:23.51`, `0:34.88`), and both `Oghma` *Tranquility* channels on `F35` (`0:25.08`, `0:41.37`).
   * On trash, his target distribution (`Vor'danaar Huntress`, `Sentinel`, `Priestess`, `Blackmaw Shaman`) also shows disciplined focus on dangerous casters/archers while cleaving rather than mindless pad-swapping, and he cleanly switched between `Cleave` on packs (`151` casts) and `Heroic Strike` on single-target mini-bosses (`Ze'flaera`, `Oghma`, `Fungal Abomination`).
3. **Instant `1.48s` Teammate Rescue on `F10 Khalith`'s First `Coiled Gallows`:**
   * When Khalith trapped tank `Dingyy Il` in the raid's first `Coiled Gallows` at `1:04.38`, Vro Vro reacted in **`1.48 seconds`**: `1:05.86 Intercept -> Coiled Gallows[Enemy] | 1:06.84 Sunder Armor -> Coiled Gallows[Enemy]`, followed by `2` Heroic Strikes (`725`), a `Bloodthirst` crit (`894`), `1,035` white melee, and Cleave/WW splash (`3,386` total damage — `#3` in the raid despite dying 35 seconds before the last two Gallows even spawned!).
4. **Clockwork 30-Minute `Recklessness` Tracking & Crisp `1.0s` `Overpower` Stance-Dancing:**
   * Vro Vro squeezed **all 3 possible `Recklessness` casts** into a `1:12:13` boss clear by firing Cast #1 on `F4 Well` at report time `09:13.30` and Cast #2 on `F21 Tangleclaw` at `39:13.24` — literally **`30 minutes and 0.0 seconds` later** — plus Cast #3 on `F41 Sonya` at `78:51.91`.
   * His `Improved Tactical Mastery 3/3` + `Improved Overpower 2/2` stance-weaving is mechanically crisp (~`0.95s–1.40s` total round-trip in `Battle Stance`, e.g., `F34`: `0:10.00 Battle Stance -> 0:10.13 Overpower -> 0:10.98 Berserker Stance`), converting **`6/6` Overpower crits (`100%`, `5,762` dmg) on `Del'lynar`**, `4/5` (`80%`) on `Amethrax`, and `27/31` (`87.1%`) on trash without clipping `Bloodthirst` or `Whirlwind`.
5. **High Primary-Rotational Cadence When Planted (`F4 Well` & `F18 Amethrax`):**
   * On `F4 Well of Sorrow`, Vro Vro hit **`8.5` Bloodthirst CPM (`18` casts)** and **`6.1` Whirlwind CPM (`13` casts)** — actually out-casting `#1 Lil Peep`'s `17` Bloodthirsts (`8.1` CPM). On `F18 Amethrax` (`131.4s`), he leveraged `Improved Whirlwind 2/2` to fire **`15` Whirlwinds (`6.8` CPM — one every `8.76s`)** alongside `16` Bloodthirsts (`7.3` CPM).
6. **Baseline Weapon & Elixir Discipline:**
   * Maintained **double `Crusader`** + **double `Elemental Sharpening Stone` (`Critical +2%`)** on `Deathbringer` (`ilvl 70`) and `Dreadmire Hatchet` (`ilvl 70`), `100%` uptime on `Winterfall Firewater`, `Elixir of Giants` (`Greater Strength`), `Elixir of the Mongoose`, `Well Fed`, and `Tier 1 2P Haste [1300968]` on every boss.

---

## 3. Forensic Autopsies: Hit Table, Rage Economy, `Khalith` Death & `Chillhowl`/`Sonya` Downtime

### 3A. Hit-Table, Glancing Blow, Frontal-Parry & Heroic Strike Queueing Forensics

Reconstructing Vro Vro's exact per-swing hit popups across the 6 boss encounters with complete white-swing detail (`539` boss white swings) plus all 34 trash pulls (`1,044` trash white swings) and all yellow abilities across all 8 bosses reveals four critical mechanical facts:

| Dataset (*Swings*) | Normal Hit % | Crit % | Glancing % (*Glance / Hit Ratio*) | White Miss % | Dodge % | **Parry + Block %** | `HS + Cleave` Casts |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F34 Del'lynar** (`88`) | `11.4%` | `33.0%` | `44.3%` (*`215.8 / 266.3` = `81.0%`*) | **`4.5%`** (`4`) | `1.1%` (`1`) | **`5.7%` (`4` P, `1` B!)** | `20` (*8.3 CPM pre-Exec*) |
| **F4 Well of Sorrow** (`93`) | `8.6%` | `34.4%` | `39.8%` (*`199.9 / 291.8` = `68.5%`*) | **`7.5%`** (`7`) | `8.6%` (`8`) | **`1.1%` (`1` P)** | **`37`** (*17.4 CPM*) |
| **F18 Amethrax** (`92`) | `15.2%` | `26.1%` | `41.3%` (*`199.2 / 221.1` = `90.1%`*) | `9.8%` (`9`) | `6.5%` (`6`) | **`1.1%` (`1` P)** | `28` (*12.8 CPM*) |
| **F26 Chillhowl*** (`72`) | `18.1%` | `31.9%` | `30.6%` (*`199.7 / 293.4` = `68.1%`*) | `11.1%` (`8`) | `8.3%` (`6`) | `0.0%` | `20` (*on boss*) |
| **F37 Torment** (`93`) | `18.3%` | `32.3%` | `32.3%` (*`189.8 / 299.6` = `63.4%`*) | **`12.9%`** (`12`) | `3.2%` (`3`) | **`1.1%` (`1` B)** | **`12`** (*5.4 CPM*) |
| **F10 Khalith** (`101`) | `10.9%` | `19.8%` | `44.6%` (*`193.6 / 247.4` = `78.3%`*) | **`13.9%`** (`14`) | `8.9%` (`9`) | **`2.0%` (`2` P)** | **`17`** (*5.9 CPM alive*) |
| **6-Boss White Total (`539`)** | **`13.54%`** (`73`) | **`29.31%`** (`158`) | **`39.15%`** (`211`) | **`10.02%`** (`54`) | **`6.12%`** (`33`) | **`1.85%`** (`8` P, `2` B) | `134` |
| **All Trash White (`1,044`)** | `31.90%` (`333`) | `29.31%` (`306`) | `22.51%` (`235`, *`98.2%` ratio*) | `8.62%` (`90`) | `5.94%` (`62`) | `1.72%` (`12` P, `6` B) | `178` |

1. **Zero Physical Yellow Misses Raid-Wide (Massively Over-Capped on Hit):** Across all 8 bosses, `Bloodthirst`, `Whirlwind` (MH & OH), `Heroic Strike`, `Cleave`, `Execute`, `Overpower`, and `Windfury Totem` recorded **`0` physical `Miss` events** (only `Dodge`, `Parry`, or `Immune`; the only `Miss` lines in his tables are spell-hit misses on `Deathbringer`'s `Shadow Bolt [1305398]`). Between `Furious Precision 3/3` (`+3%` hit), `Truestrike Shoulders` (`2%`), `Devilsaur` 2P (`2%`), `Omokk's Girth Restrainer` (`1%`), `Cutthroat's Signet` (`1%`), and `Blackcrow` (`1%`), Vro Vro already sits at **`~10%` physical hit BEFORE drinking `Flask of Natural Accuracy [1293740]`**!
2. **Heroic Strike Queueing Directly Controls Off-Hand White Miss %:** Notice the inverse staircase in the table above: when Vro Vro queued `Heroic Strike` heavily (`F4 Well` `17.4` CPM, `F34 Del'lynar` `20` casts), his dual-wield white miss rate plummeted to **`4.5%–7.5%`** because a queued `Heroic Strike`/`Cleave` removes the `-19%` dual-wield hit penalty from Off-Hand swings. When he starved his HS/Cleave queue by dumping rage into `11–12` `Sunder Armors` (`F37 Torment` `5.4` HS CPM, `F10 Khalith` `5.9` HS+CL CPM), his white miss rate **doubled/tripled to `12.9%–13.9%`**, cutting Flurry procs (`Flurry` crashed to `43.73%` on Khalith!) and rage generation in a downward spiral.
3. **300 Weapon Skill Glancing Penalty (`39.15%` Glances at `~65–70%` Damage):** As a Night Elf dual-wielding Axes (`Deathbringer` + `Dreadmire Hatchet`) with `300` weapon skill vs level 63 bosses, `39.15%` of white swings glanced for `~63.4%–70%` of normal hit damage (plus `6.12%`–`8.9%` boss dodge). That makes **yellow conversion (`Heroic Strike`/`Cleave`) and Attack Speed haste enchants** doubly valuable because yellow attacks cannot glance!
4. **21 Frontal-Arc Boss Parries & Blocks:** Across the 8 bosses, Vro Vro suffered **`8` White Parries, `9` Yellow Parries** (`F10`: 1 WW MH + 1 WW OH; `F18`: 1 HS + 1 WF; `F26`: 1 WW OH; `F34`: 1 Bloodthirst; `F37`: 1 WW OH; `F41`: 1 Cleave + 1 WW MH + 2 WF), and **`4` Blocked Hits** (`F21` 1 Cleave + 1 WW on adds, `F34` 1 Melee, `F37` 1 Melee, `F41` 1 WF). Bosses cannot parry or block from behind — standing in the front 180° arc on `Del'lynar` (`5` parries + `1` block!), `Sonya`, `Amethrax`, and `Khalith` deleted **~`10,000+` direct damage** and parry-hasted the bosses onto his tanks.

---

### 3B. `F10 Khalith the Dreadspinner` Death Autopsy (`2:52.71` — How Holding `Death Wish` Amplified `Coiled Gallows` by `+20%`)

Why did Vro Vro parse a **22 (`369.4 DPS`, `65.45%` active)** and die **first in the raid at `2:52.71`** when the Death Summary table strangely says `Last3 = Ruinous Blight | Dmg = 243 | Heal = 8,904`? Here is the exact `0.01s` forensic chain:

1. **0:00–2:18 (Heroic Start, Starved Rage, Held CDs):** Vro Vro skipped popping `Death Wish`, `Mighty Rage`, and `Blackhand's Breadth` on the pull (when `Khalith` and `Broodweaver Arrax` were both healthy for massive 2-target `Cleave` + `Whirlwind` value), instead burning **12 globals (`180` rage!) on `Sunder Armor`**. At `1:04.38`, `Khalith` trapped tank `Dingyy Il` in `Coiled Gallows #1`, and Vro Vro heroically `Intercept`ed it `1.48s` later (`1:05.86`), dealing `3,386` damage to help break him free.
2. **2:18.46–2:24.69 (The Fatal Cooldown Pop Into `Coiled Gallows #2`):** After holding his cooldowns for **2 minutes and 18 seconds**, Vro Vro finally pressed:
   * `2:18.46` — `Blackhand's Breadth -> Khalith`
   * `2:19.71` — `Death Wish` (`+20%` physical damage dealt, **`+20%` ALL damage taken for `30.0s`**)
   * `2:20.08` — `Mighty Rage Potion`
   * **`2:20.55` (`0.47s` later!)** — `Khalith` cast `Fixate [1308207] -> Vro Vro`, began casting `Coiled Gallows [1308194]` at `2:20.70`, and **landed `Coiled Gallows @ Vro Vro` at `2:24.69`!**
3. **2:24.69–2:52.71 (`28.02s` Paralyzed Strangle + Self-Inflicted `708 HP/sec` Drain):**
   * Once hung in `Coiled Gallows` at `2:24.69`, Vro Vro was **completely stunned/incapacitated for `28.02` consecutive seconds (`0` casts after `2:20.08`)** — wasting **`25.0s` of `Death Wish`**, **`15.4s` of `Mighty Rage`**, and **`13.8s` of `Blackhand's Breadth`**.
   * Worse, `Coiled Gallows [1292098]` ticks every `1.0s` as unlogged environmental damage (visible when `Power Word: Shield` absorbed `424` and `396` from `Coiled Gallows (1292098)` on `Dingyy Il` at `3:27.24` and `3:28.24`). Subtracting Vro Vro's logged heals from his exact HP column proves `Death Wish` (`+20%` damage taken) amplified `Coiled Gallows` from **`~590 HP/sec` (seen on `Mega Pìnt` right after him: `5,743 HP -> 0` in `10.0s`) up to `708.0 HP/sec`**:
     * `2:40.93`: `HP = 5,171 / 7,494` -> `2:43.91`: `+429` Renew tick, yet `HP = 3,477` (`5,171 + 429 - 3,477 = 2,123` lost in `3.0s` = **`707.7 HP/sec`**!)
     * `2:46.92`: `HP = 3,454 / 7,494` -> `2:49.93`: `+341` Regrowth tick, yet `HP = 1,671` (`3,454 + 341 - 1,671 = 2,124` lost in `3.0s` = **`708.0 HP/sec`**!)
     * `Death Wish` added **`+118/sec` × `25s` = `+2,950` extra self-inflicted strangle damage**, overpowering `8,904` healing from `Jet Lagg` and `Maes Tro` (`Swiftmend` + `Regrowth` + `2x PoM` + `Renew`) and killing him at **`2:52.71`** (`28.02s` after trap)!
4. **Why Nobody Saved Him:** A `Coiled Gallows` add only has **`~11,635` HP** (verified from `<Progress>`'s `113.1s` kill, where they saw **1** `Coiled Gallows` all fight and deleted its `11,635` HP in `7.0s`). Because our raid held cooldowns and dragged the fight past `2:20`, `Khalith` chained **6 `Coiled Gallows` in 33 seconds** (`2:24.69` Vro Vro -> `2:30.78` Mass Totems -> `2:36.85` Claude Pal -> `2:42.94` Mega Pìnt -> `2:50.24` Dingyy Il -> `2:57.54` Eg Bert), trapping **all 4 melee DPS simultaneously** while the entire raid dealt only `37,641` total damage across 7 spawns (`Mega Pìnt` dealt `1,772` before getting trapped, `Claude Pal` `2,872`, `Mass Totems` `3,382`), causing all 4 melee to die within `4.16` seconds of each other (`2:52.71`–`2:56.87`).

---

### 3C. `F26 Chillhowl` (`489.6 DPS`, 48 Parse) — The Hidden `40.3-Second` `Deepscar Seer` WCL Penalty

Vro Vro had **`92.21%` active time** on `F26 Chillhowl` (`163.6s`), `100%` Battle Shout, `58.13%` Crusader uptime, and `0` deaths — yet every melee/ranged DPS in the raid parsed **8 to 51** (`Vro 48`, `Syntak 51`, `Claude 45`, `Mass 30`, `Mega 9`, `Dis 8`). Cross-checking `Section 1A` (`F25` vs `F26`), `Section 7B`, and Vro Vro's cast timestamps reveals why:
* At report timestamp `2522974`, the raid pulled a trash mob **`Deepscar Seer` (`F25`, `2.6s`)** and **accidentally body-pulled/chained `Chillhowl` `2.6 seconds` later (`2525846`)** while `Deepscar Seer` (`149,293` HP, casting `Regrowth` and `286` stacks of `Fury of the Deep Scar`) was still at full health!
* Vro Vro spent the **first `40.3 seconds` (`0:00.00`–`0:40.33`) killing `Deepscar Seer`**:
  * `0:17.88 Pummel -> Deepscar Seer` | `0:29.30 Pummel -> Deepscar Seer` | **`0:32.78 Mighty Rage #1`** | `0:35.25 Overpower -> Deepscar Seer` | **`0:40.78` FIRST touch on `Chillhowl` (`Sunder Armor -> Chillhowl`)**!
* **Warcraft Logs strips 100% of damage dealt to `Deepscar Seer` (`149,293` raid damage) from Chillhowl rankings while keeping all `163.6s` in the DPS denominator!** Look at Vro Vro's F26 table: `96` Melee casts logged, but only `58` hits + `14` misses = `72` swings credited (`24` swings deleted); `18` Bloodthirst casts logged, only `14` hits credited (`4` BTs deleted); `3` Overpowers cast, `2` credited (`1` deleted); `5` Cleaves cast, `3` hits credited!
* On `Chillhowl` itself (`0:40.78`–`2:43.60` = `122.8s`), Vro Vro actually dealt `80,105 / 122.8s` = **`652.3 DPS`**, and then cost himself another **`~60 DPS`** by holding `Death Wish` + `Elune's Light` until **`2:34.34`** (**`9.3s` before the kill — wasting `20.7s` / 69% of Death Wish!**) and `Mighty Rage #2` until **`2:37.20`** (**`6.4s` before the kill — wasting `13.6s` / 68% of Mighty Rage!**).

---

### 3D. `F41 Sonya Darkhallow` (`592.4 DPS`, 90 Parse) — Why Active Time Dropped to `80.21%` (`53.9s` Downtime)

On `Sonya Darkhallow` (`272.2s`), Vro Vro parsed a **90 (`592.4 DPS`)** and led the entire raid in priority add damage on `Avatar of Vengeance` (**`55,391` damage = `24.2%` of the add's `228.8k` HP pool!**) — despite losing **`53.9 seconds` (`19.79%`) of active combat time**! Where did those `53.9` seconds go?
* Sonya casts **`Enveloping Shadows [1292989]` -> `Deepening Shadows [1293002]`** (a `22.0s` darkness/vision-reduction + `Traps of Night` + `3x Shadow Barrage` phase) **three times**:
  1. **Darkness #1 (`0:41.66` – `1:04.32`):** Vro Vro's last offensive event is `0:40.61 Reckless Swings` -> `26.28s` gap (only pressing `Battle Shout` in the dark at `0:54.99`) -> **`1:06.89 Intercept -> Sonya Darkhallow`** right after darkness lifts!
  2. **Darkness #2 (`1:44.86` – `2:07.50`):** Last event `1:40.90 Berserker Stance` -> `28.63s` gap (only pressing `Battle Shout` at `1:55.18`) -> **`2:09.53 Intercept -> Sonya Darkhallow`** right after darkness lifts!
  3. **Darkness #3 (`2:49.23` – `3:11.91`):** Gap from `2:32.31` -> `3:01.88 Battle Shout` -> `3:18.72 Sunder Armor -> Avatar of Vengeance`!
* **Crucial Proof from Our Own Log & `<Progress>`:** Sonya **never despawns or goes immune** during `Enveloping Shadows`! In **our own kill**, Rogue `Mega Pìnt` maintained **`94.58%` active time** (`39.2s` more melee uptime than Vro Vro!), and in `<Progress>`'s `222.8s` kill (which had the **exact same 3 `Enveloping Shadows` phases** at `0:33.26`, `1:20.57`, and `2:12.04`), their Fury Warrior `Shindig Ww` maintained **`99.16%` active time (`738.2 DPS`)**! Staying glued to the tank/Sonya through the 3 darkness phases instead of backing out for ~18s per phase recovers **`~32,000` damage (`+118 DPS` -> `~710 DPS`, 98–99 parse!)**.

---

## 4. Ten Ultra-Specific, Numbers-Backed Coaching Tips to Reach 99s Raid-Wide

### Tip #1: Break the "Hold Everything for Execute" Habit — Pop `Death Wish` + `Mighty Rage #1` + `Blackhand's Breadth` + `Elune's Light` on Pull (`0:05`) and Double-Pot `Mighty Rage #2` in Execute
* **The Evidence:** On **7 straight bosses (`F4` through `F37`)**, Vro Vro held `Death Wish`, `Mighty Rage Potion`, `Blackhand's Breadth`, and `Elune's Light` until **`1:36.44` to `2:34.34` into the fight**. Only on `F41 Sonya` (`0:05.46` DW + `0:06.42` MR) did he finally pop on pull — and immediately got **2 full `Death Wishes` (`60.0s`) and 2 full `Mighty Rage Potions` (`40.0s`)**!
* **Exact Cost of Holding Cooldowns:**
  1. **6 Missed `Mighty Rage Potions`:** Every single boss lasted **`2:07.7` to `4:32.2`**, and `Mighty Rage Potion` has a **`2:00` (`120s`) cooldown** (proven by his F26 casts at `0:32.78` and `2:37.20`). Popping `Mighty Rage #1` at `0:00–0:05` (once 5 Sunders land) puts `Mighty Rage #2` off cooldown at **`2:00–2:05` right inside Execute phase on ALL 8 BOSSES** (`16` possible potions vs `10` used = **6 full potions left in his bags**).
  2. **`101.3 Seconds` of Lost Active Boss `Death Wish` Uptime:** Out of `300.0s` possible across 10 boss windows (2 on `3:46` Khalith + 2 on `4:32` Sonya + 1 each on the other 6), Vro Vro only attacked during **`198.7s`** of `Death Wish` — losing `55.0s` on Khalith (`25s` paralyzed + missed 2nd cast), `20.7s` on Chillhowl (`2:34.34` cast, `9.3s` uptime!), `11.9s` on Torment (`1:55.74` cast, `18.1s` uptime!), and `3.3s` on Amethrax (`1:44.75` cast).
  3. **Zero Multiplicative Sync on `F21 Tangleclaw` & `F41 Sonya`:** On `F21 Tangleclaw`, `Death Wish` ran `1:37.46–2:07.46` and `Recklessness` ran `1:51.97–2:06.97`, yet he pressed `Blackhand's Breadth` at **`2:07.15`** and `Mighty Rage` (`+120 AP` + rage) at **`2:09.09` — AFTER both Recklessness and Death Wish had already expired!** On `F41 Sonya`, he forgot `Blackhand's Breadth` on the `0:05` pull (`1` cast in `4:32`) and delayed `Mighty Rage #2` (`3:54.07`) `21.5s` past `Death Wish #2` (`3:32.54`).
  4. **Zero Trash Cooldowns:** `0` `Death Wish`, `0` `Blackhand's Breadth`, and `0` `Elune's Light` casts across **`29:13` of trash** despite 6.5m–11.5m gaps between bosses (`F10->F18` 9m12s, `F18->F21` 7m57s, `F26->F34` 11m28s, `F34->F37` 7m15s, `F37->F41` 6m37s).
* **The Fix & Gain:** Press `Death Wish` + `Blackhand's Breadth` + `Elune's Light` + `Mighty Rage #1` **together on pull at `~0:05`** (as soon as Sunder/Faerie Fire land and `Crusader` procs) on any fight `< 3:10` where kill speed can clip Execute (or `< 2:15` to guarantee `Mighty Rage #2` at `2:05` Execute!), and *always* on `> 3:15` fights (`Khalith`, `Sonya`) for **2 full uses**; fire `Death Wish` + `Blackhand's Breadth` on the first trash pack after every boss whenever the next boss is `> 3:15` away. **Estimated Gain: `+28,000–33,000` Boss Damage (`+60–110 DPS` on clipped fights) + `+35,000` Trash Damage.**

---

### Tip #2: Eliminate the `0%` `Battle Shout` Disasters (`Amethrax`, `Tangleclaw`, `Torment` + `Well` Execute Drop + Trash)
* **The Evidence:** Buff-removal events on `F10` (`Vro Vro -> Vro Vro, Mass Totems, Claude Pal, Eg Bert, Dis Enchanting, Maes Tro`) prove Forever Classic+'s `Battle Shout [11551]` is **raid-wide (10-man) within shout radius**, granting **`+193` Melee Attack Power** (empirically verified directly from Vro Vro's `Bloodthirst` normal hits: `571.6` avg hit with `0%` Battle Shout on `F18 Amethrax` vs `657.8` avg hit with `96.4%` Battle Shout on `F34 Del'lynar` = **`+86.2` per normal BT hit**, matching `193 AP × 0.45 × (1 - 0.0615 armor) = +81.5`).
* **Where It Dropped:**
  * **`F21 Elder Tangleclaw` (`2:28.2`):** **`0.00%` raid-wide** (`0` casts by Vro Vro or Dingyy Il — cost `~65–80` personal DPS on Vro Vro's 99 parse and **`~31,100` raid damage** across 4 melee + 2 tanks!).
  * **`F37 Torment of the Sayaad` (`2:13.9`):** **`0.00%` raid-wide** (`0` casts — cost `~45` personal DPS and **`~24,800` raid damage**).
  * **`F18 Amethrax` (`2:11.4`):** **`0.00%` personal uptime on Vro Vro!** (`Dingyy Il` shouted out of Vro Vro's range while Vro Vro cast `0` Battle Shouts — costing Vro Vro `~45 DPS` / `~5,900` damage, the difference between his `90` parse and a `95+`!).
  * **`F4 Well of Sorrow` (`2:07.7`):** Pre-pull shout expired at `1:47.4`, leaving Vro Vro **unbuffed for `13.0 seconds` right inside `Death Wish` + `Mighty Rage` + `Recklessness`** until he shouted at `2:00.44`!
  * **All Trash (`29:13`):** Only **`60.23%` uptime** (`697.8s` unbuffed = **`~132,500` lost raid trash damage**).
* **The Fix & Gain:** Treat **your own `Battle Shout` as 100% self-owned**: shout during `Bloodrage` `3s` before every boss pull (so everyone in the melee/tank clump gets a fresh `2:00` duration) and refresh once at `1:45` *before* Execute phase starts (never spend an Execute-phase Recklessness GCD at `2:00.44` on Battle Shout like on `F4`!). Also drop 1 `Demoralizing Shout` on lethal physical bosses when `Dingyy Il` misses it (`0%` Demo Shout on `F4`, `F10 Khalith` where Broodweaver Arrax melee wiped the raid, and `F34`). **Estimated Gain: `+45–80` Personal DPS on 3 bosses (`~23,000` personal boss damage) + `~58,500` Raid Boss Damage + `~132,500` Raid Trash Damage.**

---

### Tip #3: Respec `17/34/0` → `18/33/0` for `Spearing Strike 1/1` AND Weave Critting `Rend [11574]` (You Already Spent `3/3` in `Improved Rend` for `0` Casts!)
* **The Evidence:** Out of the **40 Top-5 Fury Warrior parses** across all 8 bosses (and **8 out of 8 `#1` parses!**), **`33/40` run `18 / 33 / 0`** with **`Spearing Strike 1/1`** in Arms! Look at Vro Vro's current `17/34/0` tree:
  * He already spent **`3/3 Improved Rend`** in Arms — yet cast **`Rend` `0` times in the entire 80-minute report**!
  * Meanwhile, **7 out of 8 `#1` Fury Warriors actively weave `Rend [11574]` + `Spearing Strike [1310222]`** whenever they swap to `Battle Stance` for `Overpower` (or during low-rage windows), because on **Forever Classic+, `Rend` ticks can CRIT (`Critical Tick`, scaling with `Impale 2/2`!)**:
    * `#1 Lil Peep` (Well): `3` Rends (`20` ticks, **`55.0%` crit ticks**, `2,344` dmg = `781` dmg per 10-rage cast!) + `2` `Spearing Strikes` (`577` dmg) = **`23.2 DPS`**.
    * `#1 Davix` (Amethrax): `5` Rends (`74.7%` uptime, `2,370` dmg) + `4` `Spearing Strikes` (`2,582` dmg, `645.5` avg) = **`46.6 DPS`**.
    * `#1 Only Blast` (Del'lynar): `3` Rends (`21` ticks, **`47.6%` crit ticks**, `2,260` dmg) + `3` `Spearing Strikes` (`1,465` dmg) = **`28.9 DPS`**.
    * `#1 Wayners World` (Sonya): `3` Rends (`2,153` dmg) + `6` `Spearing Strikes` (`2,500` dmg) = **`14.5 DPS`**.
* **The Fix & Gain:** Move **2 points out of `Enrage` (`5/5 -> 3/5`, since `Enrage` had `0.0%` uptime on 4/8 bosses and `<10%` on 2 others!)**: put **1 point into `Spearing Strike 1/1`** (`18` Arms) and **1 point into `Improved Berserker Rage 2/2`** (`33` Fury — matching `#1 Lil Peep`, `#1 Bobin Deck`, `#1 Only Blast`, and `#1 Tarcin Protfury` for `+5` extra instant rage on every `Berserker Rage` cast!). Whenever you swap to `Battle Stance` for an `Overpower` proc (while BT & WW are on CD), fire `Spearing Strike` / apply `Rend` (`10` rage for `~780` damage = **78 damage per rage**, higher DPR than `Bloodthirst` or `Heroic Strike`!) before returning to `Berserker Stance`. **Estimated Gain: `+25–45 DPS` every single boss.**

---

### Tip #4: Stack `Darlissa` + `Ravus` on `F37 Torment of the Sayaad`, Swap `Heroic Strike` → `Cleave`, and Stop Overpowering Mind-Controlled Teammates!
* **The Evidence:** Vro Vro parsed a **95 (`702.3 DPS`)** on `Torment of the Sayaad` (`133.9s`) purely single-targeting `Darlissa` (`0` damage to `Ravus`), while `#1 Tarcin Protfury` dealt **`1,325.9 DPS`** (`+623.6 DPS` higher!). Look at the damage breakdown difference:
  * Our 2 tanks split `Darlissa` and `Ravus` apart (Vro Vro took `6` *Passion Novas* from `Darlissa` and only `1` from `Ravus`), forcing Vro Vro into **`14` `Heroic Strikes`, `0` `Cleaves`, and `11` single-target `Whirlwind` hits (`12` casts)**.
  * `#1 Tarcin Protfury`'s raid stacked `Darlissa` + `Ravus` together: he cast **`28` `Cleaves` (`55` hits = `1.96` hits/cast, `50.9%` crit) for `46,205` damage (`464.2 DPS` — 35.0% of his entire parse!)** and **`10` `Whirlwinds` (`18` MH + `18` OH hits) for `23,187` damage (`232.9 DPS`)** — generating **`697.1 DPS` from Cleave + Whirlwind alone**!
  * Also check Vro Vro's F37 timestamps & targets: when `Jet Lagg` and `Mega Pìnt` got charmed, Vro Vro cleaved `3,372` Melee + `1,986` Windfury + `110` Hamstring into `Dis Enchanting` and `Jet Lagg`, and **actively stance-danced into `Battle Stance` twice to `Overpower -> Jet Lagg(Druid)` at `0:30.36` (`339` dmg) and `Overpower -> Mega Pìnt(Rogue)` at `1:11.01`**!
* **The Fix & Gain:** Have the tank(s) stack `Darlissa` and `Ravus` within 8 yards so melee can replace `100%` of `Heroic Strikes` with **`Cleave`** and double every `Whirlwind`, and watch target plates during charms so you don't stance-dance to `Overpower` your own Resto Druid and Rogue. **Estimated Gain: `+350–500` Personal DPS on Torment (instant 99–100 parse territory).**

---

### Tip #5: Stop Paying a 46-Cast `Sunder Armor` Tax in a 2-Tank Raid — Channel That `690` Rage Into `Heroic Strike` Queueing
* **The Evidence:** Every Top-10 speedrun runs **1 Tank + 7 DPS**, so their Fury Warriors pitch in 1–2 opening Sunders (`#1 Lil Peep`: `2` Sunders). Our raid already sacrificed a 7th DPS slot to run **TWO full-time tanks** (`Dingyy Il` Prot Warrior + `Eg Bert` Prot Paladin) — yet Vro Vro STILL cast **`46` Boss `Sunder Armors` (`690` rage + `46` GCDs!)** plus `30` Trash Sunders (`76` total):
  * **`F10 Khalith`:** **`12` Sunders** (`180` rage — `3.2` CPM, nearly matching his `13` Bloodthirsts!), resulting in only `2` Heroic Strikes (`13.9%` white miss rate, `43.7%` Flurry!).
  * **`F37 Torment`:** **`11` Sunders** (`165` rage — `4.9` CPM!), including **5 consecutive Sunders by himself on the pull (`0:02.57`, `0:04.07`, `0:05.58`, `0:07.08`, `0:08.58`)** — delaying his **first `Bloodthirst` and `Whirlwind` past `0:10.0`**!
  * **`F41 Sonya`:** **`8` Sunders**, including **6 consecutive Sunders solo on `Avatar of Vengeance` (`3:18.72` through `3:28.04`)** — wasting `9.3 seconds` of prime add uptime before popping `Death Wish` at `3:32.54`!
* **The Fix & Gain:** Coordinate **1 opening Sunder each** across `Dingyy Il` + `Vro Vro` (plus `Faerie Fire` from `Jet Lagg`, which had **0% uptime on `F4`, `F37`, `F41`** and only `19%–49%` on `F10–F34`, vs `100.0%` on every `<Progress>` kill!), then let `Dingyy Il` maintain the stack. Redirecting ~35 redundant boss Sunders (`525` rage + `35` free GCDs) into **`~43` queued `Heroic Strikes`** (`12` rage each w/ `3/3 Imp HS`) adds `~43 × ~420` net bonus damage over white swings **plus** cuts Off-Hand white misses from `~13%` down to `~5–7%`. **Estimated Gain: `+45–90 DPS` across Khalith, Torment, Sonya, and Del'lynar.**

---

### Tip #6: Fix Missing Enchants, T1 2-Piece Slot Routing & Trinkets vs the 40 Top-5 Fury Parses
Comparing Vro Vro's `F4`/`F41` gear (`0` gear swaps all raid!) against all **40 Top-5 Fury Warrior parses** exposes **`+2%` missing Haste, empty enchant slots, and a massive trinket proc gap**:

| Slot | Vro Vro's Current Setup | Top-5 Fury Meta (*n = 40 Parses*) | Exact Actionable Upgrade |
| :--- | :--- | :--- | :--- |
| **Head** | `Helm of Glory` (`ilvl 70`, **`ench=NONE`**) | **`39/40` `Lionheart Helm`**; **`38/40` `Attack Speed +1%` (`[2543]`)** | **Enchant Head with `Libram of Rapidity` (`+1%` Attack Speed)** immediately; move T1 2P to **`Shoulders of Glory` + `Greaves of Glory`** so you can wear **`Lionheart Helm`**! |
| **Neck** | `Imperial Jewel` (`ilvl 60`, **`ench=NONE`**) | **`36/40` `Strength +5` (`[856]`)** (*3/40 `+5 Agi [904]`*) + `Mark of Fordring` / `Onyxia` | **Enchant Neck with `+5 Strength [856]`** (free `+11 AP` w/ Kings — teammates `Dingyy`, `Mega`, `Syntak` already have neck enchants!). |
| **Legs** | `Devilsaur Leggings` (`AP +10 / Armor +40 [8491]`) | **`34/40` `Attack Speed +1%` (`[2543]`)** | Replace leg armor kit with **`Libram of Rapidity` (`+1%` Attack Speed)** — completes **`+2%` permanent Haste** with Head! |
| **Chest** | `Timbermaw Tunic` (`All Stats +3 [928]`) | **`28/40` `All Stats +4` (`[1891]`)** | Upgrade chest enchant to **`Greater Stats (+4)`**. |
| **Feet** | `Greaves of Glory` (`Agility +7 [1887]`) | **`17/40` `Speed Increase` (`[8737]`)** / `16/40` `+7 Agi` | Put **`Minor Speed [8737]`** on boots (or carry a 2nd boot pair for `Sonya`, `Chillhowl`, `Del'lynar`, `Khalith` movement). |
| **Hands / Rings / Bow** | `Devilsaur` (`+10 Str [8207]`), `Magni's Will`, `Blackcrow` | `+15 Str [2563]` (once upgrading gloves), **`Don Julio's Band` (`38/40`)**, **`Bloodseeker` (`28/40`)** | Farm **`Don Julio's Band`** (replaces `Magni's Will`) & AV **`Bloodseeker`** (replaces `Blackcrow` since you're already hit-overcapped!). |
| **Trinkets** | `Hand of Justice` + `Blackhand's Breadth` | **`35/40` `Heart of Wyrmthalak` (`[22321]`)** + **`15/40` `DMC: Maelstrom` (`[19289]`)** (`7/40` `Battle Chicken`) | **Farm `Heart of Wyrmthalak` (UBRS)!** Four of your teammates (`Mass`, `Mega`, `Claude`, `Syntak`) already wear it — its **`Flame Lash [27655]` proc deals `21–48 DPS` (`1.5%–3.2%` of `#1` parses)**, crushing `Hand of Justice`! |

* **Estimated Gain from Enchants + Trinket Swap Alone:** **`+35–55 DPS` passively on every pull.**

---

### Tip #7: Swap `Flask of Natural Accuracy` → `Flask of Natural Aggression` & Add the `#1` Fury Consumable/Sapper Stack
* **The Evidence:** Vro Vro ran `Flask of Natural Accuracy [1293740]` all night despite already having **`0` physical yellow misses** from `~10%` gear+talent hit, whereas **6 of the 8 `#1` Fury Warriors** ran **`Flask of Natural Aggression [1293741]`**! Look at what else `#1` Fury Warriors stacked that Vro Vro didn't use (`0` casts/auras all night):
  1. **`Flask of Natural Aggression [1293741]`** instead of redundant `Natural Accuracy`.
  2. **`Juju Might [16329]`** (stacks with `Winterfall Firewater` on `#1 Lunky` Chillhowl & `#1 Tarcin` Torment!) and **`Juju Power [16323]`** (`+30 Str`, used by `#1 Maerka`, `#1 Bobin`, `#1 Lunky`, `#1 Only Blast`, `#1 Tarcin`, `#1 Wayners`!).
  3. **`Rumsey Rum Black Label [25804]`** (`+15 Stam`) + **`Dragonbreath Chili [15851]`** (`2.1–5.3` free proc DPS on `#1` parses) + **`Elixir of Fire Power [7844]`** (scales `Dragonbreath Chili`, `Goblin Sapper Charge`, and `Heart of Wyrmthalak`'s `Flame Lash`!).
  4. **`Goblin Sapper Charge [13241]`** (Vro Vro used **`0` Sappers/Dynamite all raid**, while `Mega Pìnt` Sappered on Khalith, Chillhowl, Del'lynar, and Sonya! On `F21 Tangleclaw`, `#1 Bobin Deck`'s single `Goblin Sapper Charge` crit 6 targets for **`4,869` instant off-GCD damage = `68.5 DPS`**; on `F4 Well`, `#1 Lil Peep`'s Sapper hit 3 targets for `2,798` = `22.2 DPS`; on `F37 Torment`, `#1 Tarcin`'s Sapper dealt `1,588` = `16.0 DPS`!).
  5. **Slayer Elixirs/Potions:** Credit to Vro Vro for running `Potion of Beast Slaying [1252559]` on `F10 Khalith` — extend that habit by popping **`Potion of Demon Slaying [11406]` (`+265 AP vs Demons`) on `F37 Torment of the Sayaad`** like `#1 Tarcin Protfury` (`100%` uptime, `1,325.9 DPS`)!
* **Estimated Gain:** **`+55–95 DPS` single-target (`+110–140 DPS` on multi-target/Demon bosses).**

---

### Tip #8: Fix Melee Positioning — Zero Frontal Parries (`21` Boss Parries/Blocks) & Stay Inside `Windfury Totem` Radius (`F4 Well` Lost `~120 DPS`!)
* **The Evidence:**
  1. **Missing `Windfury Totem` on `F4 Well of Sorrow`:** On `F18, F21, F34, F37, F41`, `Mass Totems`'s `Windfury Totem [10610]` gave Vro Vro **`15`–`23` extra attacks (`75.9–98.0 DPS`, ~10%–12.5% of his damage)**. On `F4 Well of Sorrow`, Vro Vro got **ONLY `1` Windfury proc (`729` dmg, `5.7 DPS`)** across `2:07.7`, whereas `#1 Lil Peep` got **`24` Windfury procs (`16,881` dmg, `133.9 DPS`)**! That single totem-range/uptime disconnect cost Vro Vro **`~115–125 DPS`** on `Well of Sorrow` (pushing his `941.9 DPS` 81-parse straight to **`~1,065 DPS`, 95+ parse**!).
  2. **21 Frontal-Arc Boss Parries/Blocks:** Especially on `F34 Del'lynar` (`4` White Parries + `1` Bloodthirst Parry + `1` Block = `6.8%` of his swings attacked from the front during `Inexorable Advance` movement!) and `F41 Sonya` (`4` Parries + `1` Block).
* **The Fix & Gain:** Stand strictly in the boss's rear 180° hemisphere even while rotating around ground mechanics (`Inexorable Advance` / `Arcane Orb`), and hug `Mass Totems`'s Windfury Totem within 20 yards on large-hitbox bosses like `Well of Sorrow`. **Estimated Gain: `+115–125 DPS` on `F4 Well` + `+15–30 DPS` on `Del'lynar`/`Sonya`/`Khalith`.**

---

### Tip #9: Pre-Pop `Bloodrage` (`-6s` Pre-Pull), Never Drift `Whirlwind` Below `5.0+` CPM, and Stick to `Sonya` Through `Enveloping Shadows`
* **The Evidence:**
  * **Late `Bloodrage` Openers:** On 6 of 8 bosses, Vro Vro didn't press his first `Bloodrage` until **`0:20.80` (`F4`), `0:32.81` (`F34`), `0:39.19` (`F37`), `0:54.43` (`F18`), `0:59.64` (`F26`), and `1:09.75` (`F41`)**! That starved his opening globals and cost **1–2 full `Bloodrage` casts per boss** (`30–60` free rage).
  * **`F41 Sonya` Darkness Drift:** Backing out during Sonya's three `22s` `Enveloping Shadows` phases (`80.21%` active time vs `Mega Pìnt`'s `94.58%` and `<Progress>` Fury `Shindig Ww`'s `99.16%`) caused Vro Vro's `Whirlwind` cadence to collapse from `6.8` CPM (`F18`) down to **`3.5` CPM (`16` casts in `4:32` vs `#1 Wayners World`'s `4.9` CPM)** and `Flurry` to drop to `64.07%` (vs `#1`'s `84.45%`).
  * **Over-Spamming `Reckless Swings [1329555]` in Low-Rage Windows:** Notice Vro Vro casts `Reckless Swings` **`1.9–3.2` CPM (`15%–27%` uptime)** across bosses, whereas `#1` parses (`#1 Lil Peep` `1.0` CPM / `4.5%`, `#1 Bobin` `0.8` CPM / `4.3%`, `#1 Only Blast` `1.9` CPM / `9.5%`, `#1 Wayners` `1.3` CPM / `8.6%`) use it selectively around burst/high-rage windows rather than letting it delay `Bloodthirst` or `Whirlwind`.
* **The Fix & Gain:** Hit `Bloodrage` + `Battle Shout` `5–6s` before pull (dropping combat/rage decay doesn't occur while Bloodrage ticks!), prioritize `Bloodthirst` (6s CD) > `Whirlwind` (`Improved WW 2/2` 8s CD) on cooldown above `20%` HP, and stay locked on the tank's marker on `Sonya` through all three `Enveloping Shadows` phases. **Estimated Gain: `+115–145 DPS` on `Sonya Darkhallow` + `+20–35 DPS` raid-wide.**

---

### Tip #10: Pop Offensive `Retaliation` on `F21 Elder Tangleclaw` & Never Pull `F26 Chillhowl` With `Deepscar Seer` Alive
* **The Evidence:**
  1. **`#1` Secret on `Elder Tangleclaw` — Offensive `Retaliation [20230]`:** Vro Vro already took `31` melee hits from Tangleclaw/adds on `F21` (`59.9%` Enrage uptime) while parsing a **99 (`1,023.1 DPS`)**, and his `30:00` shared cooldown wasn't needed after `F21`'s `Recklessness` until `39m 38s` later on `F41 Sonya` (or on runs where `Recklessness` is down on `F21`, pop **`Retaliation`**!). Look at `#1 Bobin Deck` (`1,596.4 DPS` on Tangleclaw): he popped `Challenging Shout [1161]` + `Retaliation [20230]` on the add wave and got **`15` instant counter-attacks (`73.3%` crit!) for `8,635` damage = `121.4 DPS` from a single button**!
  2. **Clean `Chillhowl` Pull Discipline:** Killing `F25 Deepscar Seer` *before* engaging `Chillhowl` removes `40.3 seconds` of 0-parse-credit dead time from the `F26` clock — instantly jumping Vro Vro's recorded `489.6 DPS` (`48` parse) to **`652.3 DPS` (`85+` parse)** before even adding his fixed `Death Wish` timing!

---

## Summary Priority Checklist for Next Raid

| Priority | Action Item | Expected Personal / Raid Impact |
| :---: | :--- | :--- |
| **1** | **Pop `Death Wish` + `Blackhand's Breadth` + `Elune's Light` + `Mighty Rage #1` at `0:05` on pull**, then **`Mighty Rage #2` at `2:05` Execute** (`2` pots/fight; `2` DWs on Khalith & Sonya; `6–8` free DWs on trash) | **`+60–110 DPS`** on clipped fights + **`+35k`** trash dmg |
| **2** | **Pre-pull `Bloodrage` + `Battle Shout` (`-5s`) & refresh at `1:45`** (fix `0%` personal Battle Shout on `Amethrax`, `Tangleclaw`, `Torment`, `13s` `Well` drop, & `60%` trash uptime) | **`+45–80` Personal DPS** + **`~191k`** raid-wide damage |
| **3** | **Stick to `Sonya` through all 3 `Enveloping Shadows` phases** (`80.2% -> 95%+` active) + **finish `Deepscar Seer` before pulling `Chillhowl`** + **hard-swap all melee to `Coiled Gallows` (`11.6k` HP) on `Khalith`** | **`+118 DPS`** on Sonya, **`+163 DPS`** on Chillhowl, **`+400+ DPS`** on Khalith |
| **4** | **Enchant Head & Legs with `+1% Attack Speed [2543]`, Neck with `+5 Str [856]`, Chest `+4 Stats [1891]`, Boots `Minor Speed [8737]`**; swap T1 2P to `Shoulders + Greaves` for **`Lionheart Helm`**; farm **`Heart of Wyrmthalak`** | **`+35–55 DPS`** passive every fight |
| **5** | **Respec `17/34/0` → `18/33/0` (`Spearing Strike 1/1` + `2/2 Imp Berserker Rage`, `3/5 Enrage`)** & weave critting **`Rend [11574]`** during `Overpower` stance swaps; let tanks handle `Sunder Armor` after global 1 | **`+55–100 DPS`** + halves Off-Hand white misses |
| **6** | **Swap `Flask of Natural Accuracy` → `Flask of Natural Aggression`** + add **`Juju Power/Might`, `Goblin Sapper Charges`, `Dragonbreath Chili`, `Demon Slaying` (Torment)**; stack `Darlissa + Ravus` for `Cleave` & hug `Windfury Totem` | **`+55–140 DPS`** (`+350+` on stacked Torment, `+120` on Well) |
