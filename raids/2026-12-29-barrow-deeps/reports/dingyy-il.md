# Dingyy Il — Protection Warrior Raid Performance & Forensic Review
**Report:** `GDajkbXBRAv4wfgd` — *The Barrow Deeps (10-Man, Classic+ Forever)*  
**Player:** **Dingyy Il** (`sourceId=8`, Protection Warrior, Talents `3 / 16 / 32`, Gear `ilvl 61` on F1–F10 → `ilvl 65` on F14–F41)  
**Co-Tank Context:** **Eg Bert** (`sourceId=7`, Protection Paladin, `0 / 35 / 16`, `ilvl 61`) | **Fury Warrior Peer:** **Vro Vro** (`sourceId=10`, `17 / 34 / 0`, `ilvl 63`)  
**Raid Outcome:** `8/9` Bosses Killed (`0` boss wipes; `Umbrinoth` skipped) | `1:12:13` First Boss Pull → Final Boss Kill (`22:42` boss combat, `29:13` trash combat, `26:12` idle/travel; `1` death for Dingyy Il all raid, on Trash `F27` @ `0:12.12`)

---

## 1. Executive Scorecard (All 8 Bosses + Combined Bosses + All 34 Trash Pulls)

### 1A. Throughput, Activity, Mitigation & Incoming Melee Attack Table

| Fight (Duration) | DPS | WCL Parse | #1 Prot War DPS (Dur) | Active % | Casts (CPM) | DTPS (Total Taken) | Total Mit % | Melee Swings | Avoid % (M/D/P) | Blocks (%) | Crits (%) | Crushes (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F4 Well of Sorrow** (`2:08` / `127.7s`) | **851.2** | **99** | `1,029.9` (`1:50`) | `~98%+` | `151` (`70.9`) | `682.8` (`87,198`) | `~53%` | `67` (`52` boss / `15` add) | `16.4%` (`3/8/0`) | `20` (`29.9%`) | **`1` (`1.5%`)** | **`7` (`10.4%`)** |
| **F10 Khalith** (`3:46` / `226.0s`) | **180.5** | **12** | `889.4` (`1:44`) | **`55.28%`** | `61` (`16.2`) | `67.7` (`15,291`)* | `9.43%` | **`0`** | — | `0` | `0` | `0` |
| **F18 Amethrax** (`2:11` / `131.4s`) | **395.3** | **97** | `709.4` (`1:49`) | `~95%+` | `106` (`48.4`) | `253.4` (`33,297`) | `~58%` | `26` | `30.8%` (`2/5/1`) | `13` (`50.0%`) | **`1` (`3.8%`)** | **`3` (`11.5%`)** |
| **F21 Elder Tangleclaw** (`2:28` / `148.2s`) | **491.5** | **93** | `1,053.2` (`1:24`) | `~96%+` | `140` (`56.7`) | `686.0` (`101,672`)** | `~57%` | `75` | `33.3%` (`3/15/7`) | `23` (`30.7%`) | **`1` (`1.3%`)** | **`5` (`6.7%`)** |
| **F26 Chillhowl** (`2:44` / `163.6s`) | **247.2** | **66** | `812.4` (`1:15`) | `81.30%` | `106` (`38.9`) | `290.4` (`47,507`) | `~52%` | `38` | `18.4%` (`2/4/1`) | `9` (`23.7%`) | `0` (`0.0%`) | **`1` (`2.6%`)** |
| **F34 Del'lynar Songwood** (`2:39` / `159.5s`) | **272.3** | **96** | `466.6` (`2:46`) | `75.72%` | `78` (`29.3`) | `209.4` (`33,406`) | `~56%` | `44` | `40.9%` (`2/9/7`) | `7` (`15.9%`) | `0` (`0.0%`) | `0` (`0.0%`) |
| **F37 Torment of Sayaad** (`2:14` / `133.9s`) | **311.6** | **59** | `1,005.4` (`1:51`) | `~97%+` | `124` (`55.6`) | `385.2` (`51,579`) | `~54%` | `55` (`Ravus` only) | `25.5%` (`1/9/4`) | `21` (`38.2%`) | **`1` (`1.8%`)** | **`4` (`7.3%`)** |
| **F41 Sonya Darkhallow** (`4:32` / `272.2s`) | **251.2** | **88** | `485.7` (`3:28`) | `73.09%` | `163` (`35.9`) | `325.4` (`88,576`) | `~52%` | `49` (`40` boss / `9` Avatar) | `36.7%` (`5/9/4`) | `14` (`28.6%`) | **`2` (`4.1%`)** | **`5` (`10.2%`)** |
| **ALL BOSSES (`22:42` / `1,362.5s`)** | **343.7** | **76** | — | **`81.66%`** | `929` (`40.9`***) | **`300.6`** (`409,617`) | **`53.31%`** | **`354`** | **`28.0%`** (`18/59/22`) | **`107` (`30.2%`)** | **`6` (`1.7%`)** | **`25` (`7.1%`)** |
| **ALL TRASH (`34` pulls / `1,752s`)** | **375.2** | **#1 Tank** | — | **`90.21%`** | `1,230` (`42.1`) | **`311.2`** (`545,178`) | **`59.71%`** | **`1,006`** | **`29.5%`** (`80/120/97`) | **`189` (`18.8%`)** | **`20` (`2.0%`)** | `0` (`0.0%`) |

*\*On F10 Khalith, Dingyy Il took zero melee swings; all `15,291` damage taken was `Ruinous Blight` AoE.*  
*\*\*F21 includes environmental/totem/spell entries inside the per-fight raw breakdown (`355.3` boss-table DTPS).*  
*\*\*\*Note: WCL's raid-level `casts` summary (`40.9 CPM`) excludes off-GCD `Heroic Strike`/`Cleave`/`Shield Block` queues that appear in per-fight `[CASTS]` totals.*

### 1B. Stance Split, Shield Block Discipline & Raid Debuff / Shout Uptimes

| Fight | Stance Uptime (Def / Battle / Zerk) | Shield Block Casts (CPM / Uptime) | Sunder Casts (CPM) | Enemy Sunder % | Enemy Demo Shout % | Enemy Thunder Clap % | Self Battle Shout % | Execute Casts (Dmg) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F4 Well of Sorrow** | `87.0%` / `0%` / `13.0%` | `8` (`3.8` / `33.4%`) | `23` (`10.8`) | **98.1%** | **0.0%** (`0` casts) | `72.5%` (`8` casts) | `89.8%` (`0` self) | **8** (`18,146`) |
| **F10 Khalith** | **`8.6%`** / `0%` / **`91.4%`** | **`0`** (`0.0` / `0.0%`) | `17` (`4.5`) | **99.4%** | **0.0%** (`0` casts) | **`13.3%`** (`1` cast) | **`58.0%`** (`0` self) | `1` (`1,032`) |
| **F18 Amethrax** | `100.0%` / `0%` / `0%` | `8` (`3.7` / `28.5%`) | `29` (`13.2`) | **98.2%** | `79.4%` (`3` casts) | `80.9%` (`4` casts) | **`0.0%`** (`0` self)* | **`0`** (`0`) |
| **F21 Elder Tangleclaw** | `92.2%` / `0%` / `7.8%` | `8` (`3.2` / `25.0%`) | `36` (`14.6`) | **98.6%** | **`30.4%`** (`1` cast) | `76.0%` (`6` casts) | **`0.0%`** (`0` self) | **6** (`8,108`) |
| **F26 Chillhowl** | `99.4%` / `0.6%` / `0%` | `6` (`2.2` / `16.4%`) | `31` (`11.4`) | **100.0%** | **`58.2%`** (`3` casts) | `63.1%` (`4` casts) | **`56.1%`** (`1` self) | **`0`** (`0`) |
| **F34 Del'lynar Songwood** | `100.0%` / `0%` / `0%` | **`2` (`0.8` / `7.1%`)** | `29` (`10.9`) | **99.5%** | **0.0%** (`0` casts) | **`37.6%`** (`2` casts) | `96.4%` (`0` self) | **`0`** (`0`) |
| **F37 Torment of Sayaad** | `100.0%` / `0%` / `0%` | `12` (`5.4` / `46.1%`) | **`40` (`17.9`!)** | **98.1%** | `65.9%` (`2` casts) | **`51.4%`** (`5` casts) | **`0.0%`** (`0` self) | **`0`** (`0`) |
| **F41 Sonya Darkhallow** | `95.8%` / `0%` / `4.2%` | `13` (`2.9` / `28.1%`) | **`44` (`9.7`)** | **99.2%** | **`44.9%`** (`4` casts) | `68.8%` (`10` casts) | **100.0%** (`0` self) | `3` (`4,682`) |
| **ALL TRASH (`34` pulls)** | Mostly Def (`13` Charges) | **`58` (`2.0` / `13.6%`)** | **`359` (`12.3`)** | High | **`~8%`** (`11` casts) | Moderate (`67` casts) | **`53.0%`** (`1` self) | **`0`** (`0`) |

*\*On F18 Amethrax, `Vro Vro` refreshed `Battle Shout` out of range of Dingyy Il, leaving Dingyy at `0.0%` Battle Shout uptime even though some melee had `89%`.*

---

## 2. What Dingyy Il Already Does Legitimately Well

1. **Legitimate 93–99 Boss Parsing Ceiling & Textbook Execute-Window Sequencing on Well of Sorrow (F4):**
   - Dingyy posted **five 88th–99th percentile parses** out of 8 bosses: **99** on Well of Sorrow (`851.2 DPS`), **97** on Amethrax (`395.3 DPS`), **96** on Del'lynar Songwood (`272.3 DPS`), **93** on Elder Tangleclaw (`491.5 DPS`), and **88** on Sonya Darkhallow (`251.2 DPS`).
   - His F4 Well of Sorrow finisher (`1:50.58`–`2:07.7`) was surgical: he popped **`Shield Wall [sp=871]` at `1:50.58`** *before* swapping to **`Berserker Stance [sp=2458]` at `1:51.12`** (offsetting Berserker Stance's `+10%` damage-taken penalty and Recklessness's `+20%` damage-taken penalty), hit **`Bloodrage` (`1:51.79`) → `Recklessness [sp=1719]` (`1:52.73`) → `Berserker Rage` (`1:58.74`)**, and landed **8 `Execute [sp=20662]` casts (`7` hits, `100%` critical hit rate, `2,592` avg hit = `18,146` damage / `142.0 DPS`)** while closing with `Last Stand` at `2:06.63`.
2. **Rock-Solid `Sunder Armor` Uptime (`98.08%–100.00%` on Every Single Boss):**
   - Physical DPS in this raid (`Syntak Arrow`, `Mega Pìnt`, `Vro Vro`, `Mass Totems`, `Claude Pal`) enjoyed **98.1% to 100.0% Sunder Armor uptime across all 8 bosses** — including `99.43%` on `Broodweaver Arrax`/`Khalith` during a 9-death chaotic kill and `100.00%` on `Chillhowl`.
3. **High-Pace Trash Tanking (`375.2 DPS`, `90.21%` Active, `42.1 CPM`):**
   - Across `29:13` of trash combat (`34` pulls), Dingyy led the tank duo in damage (`657,388` vs Eg Bert's `589,481`), maintained **`90.21%` active time** (highest of any melee/tank in the raid on trash), soaked `35.83%` of all raid trash damage (`545,178`), and pumped **`207` Cleaves (`124.3k`) + `191` Shield Slams (`152.6k`) + `136` Revenges (`83.7k`) + `67` Thunder Claps (`28.8k`)**.
4. **Smart Classic+ Forever Tier-1 Set Mixing (`2P Arms/Fury Glory` + `2P Prot Glory`):**
   - Instead of wearing 4P tank set blindly, Dingyy paired **`Greathelm of Glory` (`id=280910`) + `Gauntlets of Glory` (`id=280899`)** with **`Breastplate of Glory` (`id=280902`) + `Sabatons of Glory` (`id=280906`)**, simultaneously activating **`Tier 1 Arms/Fury 2P Bonus - Haste [sp=1300968]`** AND **`Tier 1 Protection 2P Bonus - Defense [sp=1300970]`** (`100%` uptime all raid).
5. **Knows the Forever `Elemental Sharpening Stone` + `Windfury Totem` Stacking Rule:**
   - Unlike vanilla 1.12 where main-hand sharpening stones block Windfury Weapon/Totem procs, Classic+ Forever allows temporary weapon stones to stack with **`Windfury Totem [sp=10610]`**. Dingyy already had **`Crusader` + `Elemental Sharpening Stone` (`Critical +2%`)** active on his `Amalgamation Splitter` (`id=280207`) while collecting `Windfury Totem` extra attacks (`46,201` boss WF damage + `47,612` trash WF damage).
6. **Full Boss Elixir/Flask Stack Discipline (`100%` Uptime on All 8 Bosses):**
   - Maintained **`Flask of the Titans [sp=17626]`**, **`Elixir of the Phalanx [sp=1250920]`**, **`Elixir of the Mongoose [sp=17538]`**, **`Gift of Arthas [sp=11371]`**, **`Juju Power [sp=16323]`**, **`Winterfall Firewater [sp=17038]`**, and **`Rumsey Rum Black Label [sp=25804]`** across virtually 100% of boss combat (missing only Rumsey on F26 and letting Firewater expire `78.2s` into F41).
7. **High-Value `Shield Slam` Offensive Magic Dispels & `Shield Bash` Interrupts:**
   - Stripped **`Bloodlust [sp=1299956]`** off `Legashi Spiritcaller` (`F20 @ 1:51.98`), **`Regrowth [sp=1300581]`** off `Deepscar Seer` (`F26 @ 0:18.98`), and **`Renew [sp=1300352]`** twice off `Vor'danaar Jailer` (`F30 @ 0:24.72`, `F32 @ 0:21.82`) with `Shield Slam [sp=23925]`, plus landed **4 clean `Shield Bash [sp=1672]` interrupts** (`Legashi Warlock` `Shadow Bolt` on F19, `Deepscar Seer` `Regrowth` on F26, and 2x `Hungering Felhound` `Plague Mind` on F33).

---

## 3. Forensic Deep Dive #1 — Trash F27 Death (`0:12.12`, Vor'danaar Huntress Pack)

### What Happened (`10,419` HP → `0` HP in `12.12s`, `0` Heals Received)
Fight `F27` started at report timestamp `2717.77s` — just **`28.33s` after `F26 Chillhowl` ended (`2689.44s`)**, where healer `Jet Lagg` (Resto Druid) had died at `2:37.53`. Over the opening `12.12s` of F27, Dingyy Il absorbed the entire pack's focus fire with **zero heals landing on him**, taking **`10,419` lethal HP damage + `140` overkill = `10,559` post-mitigation damage** (`64.05%` mitigated):

| Enemy & Ability | Attacks on Dingyy | Landed Hits (Avoided) | Post-Mitigation Damage (Overkill) | Share of Lethal Window | Avg Hit |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Vor'danaar Sentry` — `Shoot [sp=1300398]`** | `10` | `9` (`1` miss @ `0:06.28`) | **`4,230` (`+140` overkill = `4,370` raw)** | **40.6%** | `485.6` (`383` blocked vs `~498` unblocked) |
| **`Vor'danaar Huntress` — `Melee [sp=1]`** | `10` | `7` (`3` avoided @ `0:04.55`, `0:05.73`, `0:08.76`) | **`3,103`** | **29.8%** | `443.3` (`359–511`) |
| **`Vor'danaar Huntress` — `Glaive [sp=1300342]`** | `5` | `5` (`0` avoided) | **`2,653`** | **25.5%** | `530.6` (`457` blocked vs `565–597` unblocked) |
| **`Vor'danaar Priestess` — `Melee [sp=1]`** | `1` | `1` (`0` avoided) | **`433`** | **4.2%** | `433.0` |
| **TOTAL (`0:00.00` → `0:12.12`)** | **`26`** | **`22` (`4` avoided)** | **`10,419` HP (`10,559` w/ `140` overkill)** | **100.0%** | **`0` healing received** |

### Second-by-Second Reconstruction (`0:00.00` – `0:12.12`)
- **`0:00.00` – `0:03.14` (`10,419` → `5,967` HP / `57.3%`):** Dingyy takes an opening `460` Glaive + `496` Shoot (`0:01.69`), `487` Melee (`0:01.76`), `498` Shoot (`0:02.10`), and a 5-hit `0:02.98–0:03.14` burst (`511` Melee + `433` Priestess Melee + `574` Glaive + `497` Shoot + `496` Melee). Offensively he presses **`Revenge` (`0:01.05`)** and **`Shield Slam` (`0:02.77`)**.
- **`0:03.43` (`5,967` HP):** Casts **`Shield Block #1 [sp=2565]`**. Notice a critical Forever detail in the combat log: **his two `Shield Block` charges blocked `Vor'danaar Sentry`'s ranged `Shoot` at `0:04.38` (`383` dmg, `953` mitigated vs `~498` normal — saving `115` HP) and `Vor'danaar Huntress`'s `Glaive` at `0:06.75` (`457` dmg, `1,079` mitigated vs `~574` normal — saving `117` HP)**, consuming stack 2 and removing `Shield Block` at `0:06.75`. Meanwhile he casts single-target `Sunder Armor` (`0:04.33`), `Taunt` (`0:05.73`), `Sunder Armor` (`0:06.08`), and `Revenge` (`0:07.70`).
- **`0:08.43` (`3,252` HP / `31.2%`) — THE FATAL DECISION POINT:** `Shield Block` (`5.0s` cooldown from `0:03.43`) **comes off cooldown at `0:08.43`**. Dingyy has plenty of Rage (taking constant hits + `Master of Defense [sp=23602]` proc at `0:08.76` + `Unbridled Wrath` at `0:09.19`). Instead of pressing `Shield Block #2` at `0:08.43`, **he dumps `32+` Rage into `Heroic Strike [sp=11567]` (`0:09.17`) + `Shield Slam [sp=23925]` (`0:09.21`)**!
- **`0:09.44` – `0:12.12` (`3,252` → `0` HP):** With `Shield Block` never re-cast, he eats unblocked `597` Glaive (`0:09.44`), `498` Shoot (`0:09.59`), `377` Melee (`0:10.16`), `565` Glaive (`0:10.35`), presses `Concussion Blow` on 1 Huntress (`0:10.71`), then eats `496` Shoot (`0:10.86`), `359` Melee (`0:11.49`), and dies to `Shoot` (`360` + **`140` overkill**) at `0:12.11`.

### Cooldown Audit — What Was Legitimately On CD vs What Would Have Saved Him
> **Important Fairness Note:** **`Shield Wall`** and **`Last Stand`** were **BOTH ON COOLDOWN** on F27! Dingyy had used `Shield Wall` on F26 Chillhowl at `2:12.93` (`71.1s` earlier) and `Last Stand` on F26 at `2:40.83` (`43.2s` earlier). He cannot be faulted for not pressing Shield Wall or Last Stand.

However, **four off-cooldown buttons in his bars/bags** each individually or jointly erased the **`140` HP overkill** and bought the 1.5–3.0 seconds needed for `Maes Tro` to land a heal:
1. **`Shield Block #2 [sp=2565]` at `0:08.43` (instead of `0:09.17 Heroic Strike`):** Off cooldown for the final **`3.69s`** of his life. Blocking just 2 of the final 7 attacks (`Shoot`/`Glaive`/`Melee`) saves **`~230–240` HP** — **beating the `140` overkill all by itself** while holding `Shield Slam` for 10 more Rage.
2. **`Adaptive Combat Assistant` Trinket Active (`Damage Sigmoid [sp=1291097]`, off-GCD):** Equipped in Trinket Slot 2 on F27 and **completely off cooldown** (last pressed **`340s` earlier** on F21 Tangleclaw, where it healed Dingyy for **`450` instant HP**). Pressing `Damage Sigmoid` at `<35%` HP (`0:08.4s`) heals `~450` HP (**3.2x the `140` overkill**) with zero GCD or Rage cost.
3. **`Major Healing Potion` (`1,050–1,750` HP) / `Greater Stoneshield Potion [sp=17540]` (`+2,000` Armor) + Warlock `Major Healthstone` (`1,200+` HP):** Dingyy used **zero potions and zero Healthstones across all 34 trash pulls** (despite having Affliction Warlock `Dis Enchanting` in the raid; co-tank `Eg Bert` used both a Healthstone and Healing Potion). Popping Potion + Healthstone + `Damage Sigmoid` off-GCD injects **`~2,700–3,400` instant HP** (`+33%` of his max health bar).
4. **Opening `Thunder Clap` + `Demoralizing Shout` + Engineering `Dense Dynamite` / `Iron Grenade` (instead of `0:04.33` & `0:06.08` single-target Sunders):** `Vor'danaar Huntress` + `Priestess` melee/Glaive hits accounted for `6,189` (`59.4%`) of his damage taken, and he cast **0 Demo Shouts and 0 Thunder Claps** on F27. Slowing pack swing speed and cutting melee AP (or landing an AoE Engineering grenade stun at `0:03`) easily shaves `800–1,500` incoming damage.

---

## 4. Forensic Deep Dive #2 — Khalith the Dreadspinner (F10) Collapse (`180.5 DPS`, Parse 12, `55.28%` Active)

### 1. Why "Tanking" Khalith Collapse-Starved Dingyy Il from `0:00` to `2:50`
Look at the boss mechanics comparison (`F10` vs `<Progress>` `F6` and `#1 Tj Swedog`):
- **`Khalith the Dreadspinner` has NO normal melee attack and NO standard tank threat table.** Khalith spams `Fixate [sp=1308207]` (`21` casts across random raid members) and wraps players in `Coiled Gallows [sp=1308194]` cocoons (`Coiled Gallows[Enemy]`), which incapacitate the victim and drain `~396–424` HP/sec (`sp=1292098`) until teammates kill the cocoon.
- **`Broodweaver Arrax`** is the **only actual melee boss** in the encounter (`108` melee swings + `15` `Dreadful Pierce [sp=1292327]`).
- Because your raid assigned `Eg Bert` to solo-tank `Broodweaver Arrax` (`102` melee swings taken, `85.85%` of Eg Bert's damage on Arrax) while sending Dingyy Il to chase `Khalith` (`76.30%` of Dingyy's damage on Khalith, `18.40%` Arrax, `5.31%` Coiled Gallows):
  1. Dingyy took **ZERO melee swings the entire fight** (`0` rage from damage taken, **`0%` `Enrage [sp=12880]` uptime** vs `81–90%` on other bosses, **`0` `Revenge` procs**).
  2. He sat in **`Berserker Stance` for `91.42%` of the fight (`206.6s`)** while **still wearing a 1H Axe + `The Immovable Object` shield** (`51` white swings averaging `265.8` dmg, casting `10` `Hamstrings` for `49.5` avg dmg trying to fish `Windfury Totem` procs!).
  3. Meanwhile, `Broodweaver Arrax` — who hit Eg Bert for `78,532` melee damage including `11` Crushing Blows — had **`0.0%` `Demoralizing Shout` uptime** and **`13.28%` `Thunder Clap` uptime** (Dingyy cast `Thunder Clap` **once** at `0:40.83` and never refreshed it for the remaining `3:05`!).

### 2. Why Active Time Dropped to `55.28%` AND Why Dingyy Didn't Taunt Arrax When Eg Bert Died at `3:21.93`
When `Khalith` lives past `2:20` (`#1 Tj Swedog` killed it in `1:44`; `<Progress>` killed it in `1:53` with only **1** `Coiled Gallows` all fight), Khalith begins chain-casting **`Coiled Gallows` every ~6.1 seconds**:
- `2:24.69` → `Coiled Gallows` wraps **Vro Vro** (dies `2:52.71`)
- `2:30.78` → `Coiled Gallows` wraps **Mass Totems** (dies `2:56.81`)
- `2:36.85` → `Coiled Gallows` wraps **Claude Pal** (dies `2:56.87`)
- `2:42.94` → `Coiled Gallows` wraps **Mega Pìnt** (dies `2:53.97`)
- **`2:50.24` → `Coiled Gallows` wraps Dingyy Il** (his second cocoon of the fight; he had already burned `PvP Trinket [sp=438273]` earlier!)
- `2:57.54` → `Coiled Gallows` wraps **Eg Bert** (who dies to `Ruinous Blight` + `Arrax` at **`3:21.93`**)

**The Smoking Gun in the Combat Log:** Because all four melee DPS were incapacitated and dead by `2:56.87`, and the only surviving ranged DPS (`Syntak Arrow` and `Dis Enchanting`) tunnel-burned the bosses (Dis Enchanting threw a few DoTs onto `Coiled Gallows` at `3:11–3:25`, not enough to break it), **nobody ever broke Dingyy Il out of his `2:50.24` `Coiled Gallows` cocoon!** Look at lines `4530` & `4537` of the death forensics:
- `3:27.24` — `Maes Tro -> Dingyy Il | Power Word: Shield absorbed 424 extra=Coiled Gallows(1292098)`
- `3:28.24` — `Maes Tro -> Dingyy Il | Power Word: Shield absorbed 396 extra=Coiled Gallows(1292098)`

Healers kept Dingyy alive **trapped inside the unbroken cocoon for the final `55.8 seconds` (`2:50.24` → `3:46.0`)**! That single unbroken cocoon accounts for almost the entirety of his `44.72%` inactive time AND explains why he was physically incapacitated when `Eg Bert` died at `3:21.93` (allowing `Broodweaver Arrax` to run loose and melee-kill `Dis Enchanting` at `3:25.56`, `Maes Tro` at `3:29.56`, and `Jet Lagg` at `3:37.51` before `Syntak Arrow` finished the kill).

### How #1 `Tj Swedog` (`889.4 DPS`, `1:44`) Plays Khalith
- **1-Tank It:** `Tj Swedog` solo-tanks **`Broodweaver Arrax` dragged directly on top of `Khalith the Dreadspinner`** (`86.1%` Defensive Stance, `14` `Shield Blocks` = `8.1 CPM` / `55.0%` uptime), soaking `Arrax`'s swings for infinite Rage + `80%+` `Enrage` uptime + `29` `Thorium Shield Spike` hits, and spams **`33` `Cleaves` (`19.0 CPM` = `31,246` dmg / `300.4 DPS`)** across both bosses simultaneously!
- If your raid ever 2-tanks F10 again, **Dingyy MUST either tank `Arrax` on top of `Khalith` OR equip dual-wield / 2H DPS weapons (never 1H + Shield in Berserker Stance taking 0 hits!) and swap immediately to break teammates' `Coiled Gallows` (`2,165` cocoon damage before `2:50` was far too low).**

---

## 5. Mitigation, Attack-Table & Stance / Rotation Audit

### 1. Why Dingyy Took `25` Boss Crushing Blows (`7.1%`) AND `26` Melee Crits (`6` Boss + `20` Trash)
Across `354` boss melee swings and `1,006` trash melee swings, Dingyy was **critically hit by melee attacks `26` times**:
- **Boss Melee Crits (`6`):** `F4 Well` (`3,006` dmg!), `F18 Amethrax` (`1,931`), `F21 Tangleclaw` (`2,007`), `F37 Torment` (`1,146`), and `F41 Sonya` (`2` crits for `2,600` & `2,701` = `5,301` dmg).
- **Trash Melee Crits (`20`):** `20,457` damage (`up to 1,889` max hit).
- **Boss Crushing Blows (`25`):** `7` on `F4 Well` (`1,497` avg), `3` on `F18 Amethrax` (`1,613` avg), `5` on `F21 Tangleclaw` (`1,521` avg), `1` on `F26 Chillhowl` (`1,556`), `4` on `F37 Torment` (`991` avg), and `5` on `F41 Sonya` (`2` from Sonya + `3` Shadow-melee crushes from `Avatar of Vengeance`).

**Root Cause:** With `Anticipation 2/5` (instead of `5/5`) and threat/HP enchants on most slots (only Chest has `+4 Defense`), **Dingyy Il is below passive Defense crit-immunity (`440` Defense / `5.6%` crit reduction vs lvl 63 bosses)**. In Classic/Forever's single-roll attack table, **`Shield Block [sp=2565]` (`+75%` Block chance, `2` charges with `Improved Shield Block / Shield Mastery`) is what pushes BOTH Critical Hits AND Crushing Blows completely off the attack table.**
- Look at Dingyy's `Shield Block` usage vs `#1` Protection Warriors:
  - **Dingyy Il:** `0.8` to `5.4 CPM` (`7.1%` uptime on Del'lynar, `16.4%` Chillhowl, `25.0%` Tangleclaw, `28.1%` Sonya, `28.5%` Amethrax, `33.4%` Well, `46.1%` Torment; **`2.0 CPM` / `13.64%` uptime on Trash**).
  - **#1 Prot Warriors:** **`6.9` to `10.2 CPM`** (`9.3 CPM` Well, `8.1 CPM` Khalith, `7.7 CPM` Amethrax, `9.2 CPM` Tangleclaw, `8.7 CPM / 71.4%` Chillhowl, `10.2 CPM` Torment, `6.9 CPM / 60.0%` Sonya).
- Every time Dingyy lets `Shield Block` sit unpressed for `10–60s` (`0:26.58 -> 1:10.56` = `44s` gap on F4 Well; `0:00 -> 1:08.15` = `68s` gap on F34 Del'lynar; `0:39.05 -> 2:06.47` = `87s` gap on F26 Chillhowl!), he exposes himself to back-to-back `2,600–3,006` crits and `1,500+` crushes **AND** starves himself of `Revenge` procs and `Shield Specialization [sp=1310318]` bonus Rage procs!

### 2. The #1 GCD & Rage Leak: Over-Casting `Sunder Armor` (`578` Casts!)
Why didn't Dingyy have the Rage or GCDs for `7–9 CPM` `Shield Block`, `Revenge` on cooldown, `Demoralizing Shout`, and `Execute`? Look at the cast table side-by-side:

| Ability | Dingyy Il Bosses (`22.7m`) | Dingyy Il Trash (`29.2m`) | #1 Prot Warriors (Avg Boss CPM) | Coaching Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **`Sunder Armor [sp=11597]`** | **`249` casts (`11.0 CPM`; up to `17.9 CPM` on F37!)** | **`359` casts (`12.3 CPM`)** | **`5.0 – 7.9 CPM`** (`7–21` casts/boss) | **Massive over-cast (`2x–3x` needed)!** Wastes ~130+ boss GCDs & ~1,200+ Rage. |
| **`Shield Slam [sp=23925]`** | `136` casts (`6.0 CPM`) | `191` casts (`6.5 CPM`) | **`7.8 – 9.2 CPM`** (Max possible: `10.0`) | Good, but delayed `2–3s` per CD by Sunder filler. |
| **`Revenge [sp=11601]`** | `73` casts (`3.2 CPM`) | `136` casts (`4.7 CPM`) | **`6.5 – 9.5 CPM`** (Max possible: `12.0`) | **Under-cast by ~50%** because low `Shield Block` uptime = fewer blocks = fewer Revenge procs! |
| **`Shield Block [sp=2565]`** | `57` casts (`2.5 CPM`) | `58` casts (`2.0 CPM`) | **`6.9 – 10.2 CPM`** | Needs to **triple** (`7+ CPM` bosses, `6+ CPM` trash). |
| **`Heroic Strike [sp=11567]`** | `214` casts (`9.4 CPM`) | `115` casts (`3.9 CPM`) | `8 – 18 CPM` (only above SB + SS reserve) | Queue **only** when `Shield Block` is already on CD and Rage `> 35`. |
| **`Cleave [sp=20569]`** | `51` casts (`2.2 CPM`; **`0` on F37!**) | `207` casts (`7.1 CPM`) | **`19.0 CPM` Khalith / `26.9 CPM` Torment** | Huge multi-target ceiling unlocked by stacking 2-boss fights. |
| **`Execute [sp=20662]`** | `18` casts (`4` bosses only; **`0` on F18/F26/F34/F37!**) | **`0` casts** | **`4–12` casts on EVERY boss (`100%` of bosses)** | **Forgot Berserker/Battle Execute weave on 4 of 8 bosses!** |
| **`Reckless Swings [sp=1329555]`** | **`2` casts ALL NIGHT** (`1` F21, `1` F41) | **`0` casts** | **`2–7` casts PER BOSS (`17%–29%` uptime)** | **Dead 16th Fury talent point right now!** |

**Why Sunder Spam Hurts Even With Forever's `Split [sp=1308463]` DoT:** On Classic+ Forever, `Sunder Armor` applies a bonus bleed/physical DoT called `Split [sp=1308463]` (`~30–44` dmg/tick). Even counting `Split`, spamming `40` Sunders in `133.9s` on `F37 Torment` (`17.9 CPM` — literally one Sunder every `3.3s`!) yielded **only `457` total `Split` damage (`3.4 DPS`)** because refreshing `Split` constantly clips its ticks while burning `9` Rage (`15 - 3 Imp Sunder - 3 Focused Rage`) + a full `1.5s` GCD + suppressing white-swing/Revenge/Execute/Shout GCDs! Once 5 stacks of Sunder are up, **only refresh Sunder once every `18–24s` (or during genuine free GCDs when Shield Slam + Revenge + Shouts are all satisfied and Rage is high).**

---

## 6. Raid Debuff & Shout Responsibility Audit (Coordinate With `Vro Vro`)

With two Warriors in the raid (`Dingyy Il` + Fury Warrior `Vro Vro`) and **no Curse of Weakness, no Vindication, and no Feral Druid Demoralizing Roar**, physical boss mitigation and melee Attack Power buffs rested 100% on your shoulders:

1. **`Demoralizing Shout [sp=11556]` — `0%` on 3 Bosses, `<60%` on 3 Bosses, `~8%` on Trash:**
   - **0.0% uptime** on **F4 Well of Sorrow** (`67` swings, `682.8 DTPS`), **F10 Khalith / Arrax** (`108` Arrax swings, Eg Bert killed!), and **F34 Del'lynar Songwood**.
   - Dropped for **70% of F21 Tangleclaw** (`30.4%` uptime — 1 cast at `0:44.41`, never refreshed for the remaining `1:44`!), **55% of F41 Sonya** (`44.9%` uptime — first cast wasn't until `1:20.04`!), and **42% of F26 Chillhowl** (`58.2%` — first cast at `1:02.56`!).
   - Cast **only `11` times across `34` trash pulls (`0.4 CPM`)** — including **`0` casts on `F27` where Dingyy died**.
   - **Fix:** Make **`Vro Vro` responsible for `Demoralizing Shout`** if talented into `Booming Voice`, OR Dingyy presses `Demoralizing Shout` in the **first 4 GCDs of every boss and multi-mob trash pack** and refreshes every `28s`.
2. **`Thunder Clap [sp=11581]` — Usable in Defensive Stance on Forever, Yet Dropped on Key Melee Fights:**
   - On Forever, `Thunder Clap` is castable directly in **Defensive Stance** (proven by Dingyy casting it `10` times in `100%` Def Stance on F18/F34/F37).
   - Good uptime on F18 (`80.9%`), F21 (`76.0%`), F4 (`72.5%`), and F41 (`68.8%`), **but `13.3%` on F10 Arrax (1 cast at `0:40.83`), `37.6%` on F34 Del'lynar (`2` casts), and `51.4%` on F37 Torment**. Refreshing `Thunder Clap` once every `28–30s` (`2.0 CPM`) is `-10%` to `-20%` boss melee swing speed for 1 GCD — **you actually over-cast `Thunder Clap` early (`8` casts in `127s` on F4 = every `16s`) and forgot it late!** Space casts to `1` per `28s` instead of clustering `4` casts in `21s` (`0:29`, `0:38`, `0:44`, `0:50` on F4).
3. **`Battle Shout [sp=11551]` — `0.0%` Uptime on Dingyy Across THREE Entire Boss Kills (`F18`, `F21`, `F37`) + `47%` of Trash:**
   - Dingyy cast `Battle Shout` **only `2` times in the entire 80-minute raid** (`1` on `F26 Chillhowl @ 1:11.79`, `1` on trash), relying completely on `Vro Vro`.
   - When `Vro Vro` forgot `Battle Shout` on **F21 Tangleclaw** and **F37 Torment** (and stood out of range on **F18 Amethrax**), **Dingyy fought 3 entire bosses with `0%` Battle Shout**, losing `~230–290` Attack Power (`~17–21` personal DPS + significant `Shield Slam`/melee threat) — and half the melee group lost it with him!
   - **Fix:** Never outsource `Battle Shout` passively. **Cast `Battle Shout` yourself `3s` after every pull (`Bloodrage` → `Shield Slam` → `Battle Shout`)** and at `2:00`. It costs `7–10` Rage (`Focused Rage 3/3`) and generates **bonus AoE buff threat** across every friendly player it buffs!

---

## 7. Mid-Raid Gear Swap (`F4` → `F41`), Enchants & Consumables vs #1 Prot Warriors

### 1. The Mid-Raid Trinket Timeline (`F1` → `F14` → `F16` → `F41`)
- **Fights `F1` – `F10` (`ilvl 61`):** Dingyy entered the raid still wearing **`Greater Insignia of the Alliance` (`id=274445`, `ilvl 1` PvP trinket)**! That `ilvl 1` trinket contributed **zero combat stats** on F1–F3 trash and F4 Well of Sorrow (`0` uses), and was pressed once on F10 Khalith before he still got re-cocooned at `2:50.24`.
- **Fight `F16` (`Frost Elemental` trash):** Briefly swapped in **`Chained Essence of Eranikus` (`id=10455`)**, casting `Cloud of Chained Essence [sp=12766]` once for **`5,358` AoE poison damage** across `41` ticks (`7` targets) — smart trash tech that co-tank `Eg Bert` used `18` times (`14,763` dmg)!
- **Fights `F14` – `F41` (`ilvl 65`):** Equipped **`Adaptive Combat Assistant` (`id=272437`, `ilvl 65`)** alongside `Royal Seal of Eldre'Thalas` (`id=18466`, `ilvl 62`). Notice also F41 `Armor` jumped from `7,968` → `9,968` because WCL snapshotted his active **`Greater Stoneshield Potion` (`+2,000` Armor)** on Sonya.
- **The Catch:** Despite wearing `Adaptive Combat Assistant` for **6 bosses and ~25 trash pulls**, Dingyy pressed its on-use **`Damage Sigmoid [sp=1291097]` ONLY ONCE ALL NIGHT** (`F21 Tangleclaw` for `450` self-heal + `95` `Sigmoid Revenge [sp=1291099]`). Every `#1` Prot Warrior (`Tj Swedog`, `세홍 세홍`, `Gillas Vibes`, `Dowser War`) presses `Damage Sigmoid` **every single boss**!

### 2. Slot-by-Slot Gear & Enchant Audit vs `#1` Protection Warriors

| Slot | Dingyy Il Item (`ilvl`) | Dingyy Il Enchant | `#1` Prot Warrior Standard (`Tj Swedog` / `Gillas` / `Dowser`) | Actionable Upgrade / Fix |
| :--- | :--- | :--- | :--- | :--- |
| **Shoulder** | `Thundercrest Pauldrons` (`70`, `id=278297`) | **NONE (Missing!)** | `+5 Fire/Nature/Shadow Res` (`enchId=2483/2486/2488`) | **Enchant immediately** (free mitigation vs Chillhowl/Well/Sonya/Khalith). |
| **Off-Hand Shield** | `The Immovable Object` (`60`, `id=19321`) | `Stamina +9` (`1886`) | **`Thorium Spike (20-30)` (`enchId=1704`)** (`8/8` `#1` parses!) | **Swap `+9 Stam` → `Thorium Spike`!** Adds `400–1,330` free dmg/boss (`6–15 DPS`, especially on Forever where `Shield Spike [sp=1308777]` double-procs with certain setups!). |
| **Main-Hand** | `Amalgamation Splitter` (`70`, `id=280207`) | `Crusader` + `+2% Crit Stone` | Same (`Dowser War #1` uses exact same MH + enchants!) | **Already BiS-enchanted.** Keep `+2% Crit` (`Elemental Sharpening Stone`) active 100%. |
| **Trinket 1** | `Royal Seal of Eldre'Thalas` (`62`, `id=18466`) | — | **`Heart of Wyrmthalak` (`id=22321`)** (`Flame Lash sp=27655`) | Keep `Royal Seal` for high-DTPS progression; swap in **`Heart of Wyrmthalak`** (or `Darkmoon Card: Maelstrom` `id=19289`) on farm bosses for `+10–17 DPS`. |
| **Trinket 2** | `Greater Insignia` (`1`) → `Adaptive Combat Assistant` (`65`, `id=272437`) | — | **`Adaptive Combat Assistant` (`id=272437`)** (pressed every boss!) | Never zone in with PvP Insignia equipped; macro/bind `Damage Sigmoid` and use `Chained Essence` on large trash packs. |
| **Head / Legs** | `Greathelm of Glory` (`70`) / `Handcrafted Mastersmith` (`60`) | `HP +100` (`1503`) x2 | `Strength +8` (`1506`) or `Attack Speed +1%` (`2543`) (`Dowser` uses `HP +100`) | `HP +100` is solid for solo-tanking safety; if chasing 99s/100s (`389 Str` vs `#1 425–474 Str`), `+8 Str` Librams add `+16 Str` (`+32 AP` + block value). |
| **Neck / Wrist / Hands** | `Horn of Ve'han` / `Battleborn` / `Gauntlets of Glory` | `+5 Agi` / `+9 Stam` / `+10 Agi` | **`+5 Str` (`856`) / `+9 Str` (`1885`) / `+10 Str` (`8207`)** | Swapping Wrist `+9 Stam` → **`+9 Str`** and Neck `+5 Agi` → **`+5 Str`** is cheap AP + Block Value (`Shield Slam` scales with Block Value!). |
| **Chest / Back / Feet** | `Breastplate of Glory` / `Howler's Furs` / `Sabatons of Glory` | `+4 Def/+10 Stam` / `+5 Agi` / `Minor Speed` | `+4 Stats` or `+10 Stam` / `+5 Agi` / `Minor Speed` | **Great as-is** (`Minor Speed` on boots is mandatory for tank positioning). |

### 3. Missing Consumables & Profession Explosives vs `#1` Parses
Dingyy's baseline Flask/Elixir prep is A+, **but he used only `1` combat potion in `80` minutes (`1` `Greater Stoneshield` at `3:59.52` on F41 Sonya)**:
- **`Mighty Rage Potion [sp=17528]` (`+45–75` instant Rage + `+60 Strength` for `20s`):** Used by `#1 Tj Swedog`, `#1 Gillas Vibes`, and `#1 Baldur Tank` right as they enter **`Berserker Stance` @ `20%` boss HP**, fueling an instant `2,400–3,100` max-rage `Execute` + `+120 AP` for the entire Execute burn!
- **`Greater Stoneshield Potion [sp=17540]` (`+2,000` Armor for `2m`):** Pre-pot `5s` before pull on heavy physical fights (`Well`, `Khalith/Arrax`, `Tangleclaw`, `Sonya`) so your potion cooldown is **already back up** by the `20%` Execute phase for `Mighty Rage Potion`!
- **`Potion of Demon Slaying [sp=11406]` (`+265 AP vs Demons` for `5m`):** `#1 Dowser War` (`1,005.4 DPS` on `F37 Torment of the Sayaad`) popped `Potion of Demon Slaying` pre-pull because **`Ravus` and `Darlissa` are Demons** (`100%` uptime for `+265 AP`!).
- **`Dragonbreath Chili [sp=15851]`:** Used on almost every `#1` parse (`3–5 DPS` free fire breath procs scaling with high tank swing/cleave hit counts).
- **Engineering (`Goblin Sapper Charge [sp=13241]` + `Dense Dynamite [sp=23063]`):** `#1` Prot Warriors gain `11–28 DPS` on bosses (and massive snap AoE threat + stuns on trash; notice co-tank `Eg Bert` threw `Solid Dynamite` on every boss and `18` times on trash for `20.8k` dmg, while Dingyy threw `0`).

---

## 8. #1 Prot Warrior Benchmark & 1-Tank Speed-Clear Meta Assessment

### Side-by-Side: Dingyy Il vs Eg Bert vs #1 Solo-Tank Prot Warrior vs #1 Speed Guild `<Progress>` (`49:44`)

| Boss | Dingyy Il (DPS / DTPS) | Eg Bert (DPS / DTPS) | What Our 2-Tank Comp Did | #1 Prot War (Solo-Tank Strategy) | `<Progress>` (`49:44` — Solo Tank `Visp Druid` + `7 DPS`) |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **F4 Well** | `851.2` / `682.8` | `412.0` / `274.0` | Dingyy tanked boss (`52` swings); Eg Bert chased `Corrupted Tears` (`83` add swings). | `Tj Swedog` (`1,029.9`, `1:50`): Solo-tanks Boss + Tears stacked (`Cleave` + `Sapper` + `Thorium Spike`). | Solo-tanked Boss + Tears (`7` DPS melt boss in `<1:40`). |
| **F10 Khalith** | **`180.5`** / `67.7` | `297.2` / `483.7` | Eg Bert solo-tanked Arrax; Dingyy hit 0-melee Khalith in Zerk w/ shield (`9` deaths, `3:46`). | `Tj Swedog` (`889.4`, `1:44`): **Solo-tanks Arrax stacked on Khalith** (`33` Cleaves = `300.4 DPS`). | `1:53` kill (`0` deaths, only `1` `Coiled Gallows` cast!). |
| **F18 Amethrax** | `395.3` / `253.4` | `288.7` / `238.1` | Tank-swapped (`26` swings Dingyy, `19` Eg Bert), starving both tanks of Rage/Blocks. | `세홍 세홍` (`709.4`, `1:49`): Solo-tanks + weaves Zerk for `12` `Executes` (`25.1k` dmg!). | Solo-tanked with `7` DPS. |
| **F21 Tangleclaw** | `491.5` / `686.0` | `436.5` / `164.6` | Dingyy tanked boss (`75` swings); Eg Bert tanked `Raging Rumblers` (`196` tiny `103`-dmg swings). | `Gillas Vibes` (`1,053.2`, `1:24`): **Solo-tanks Boss + Rumblers + pops `Retaliation` (`8,129` dmg / `96.3 DPS`)**! | Solo-tanked Boss + Rumblers (`AoE` burn). |
| **F26 Chillhowl** | `247.2` / `290.4` | `171.9` / `299.5` | Ninja-pulled `0.25s` after F25 with `Deepscar Seer` trash alive (`Seer` buffed Chillhowl x5!) + split tanked (`38` vs `38` swings). | `Gillas Vibes` (`812.4`, `1:15`): Clean pull, solo-tanks (`71.4%` SB uptime), `6` `Executes` (`14.1k`). | `1:18` clean kill (`0` `Deepscar Seers`, `1` tank took all `7` `Rime Slams`). |
| **F34 Del'lynar** | `272.3` / `209.4` | `194.5` / `154.5` | Split `65` total boss swings across 2 tanks (`44` Dingyy, `21` Eg Bert) — only `209` + `154` DTPS! | `Baldur Tank` (`466.6`, `2:46`): Solo-tanks + `30.4%` Zerk weave for `10` `Executes` (`10.4k`). | `1:54` kill (`Visp Druid` solo-tanked all `53` swings & all `3` `Arcane Orbs`). |
| **F37 Torment** | **`311.6`** / `385.2` | `371.9` / `375.1` | **Split-tanked `Ravus` (`Dingyy`) far away from `Darlissa` (`Eg Bert`)** — Dingyy out of `Windfury Totem` range (`1` WF proc!) & `0` Cleaves! | `Dowser War` (`1,005.4`, `1:51`, **same weapon/shield/3-16-32 spec!**): **Solo-tanks Ravus + Darlissa STACKED** (`50` Cleaves = `43.9k` + `Retaliation` `7.9k`)! | Stacked 2-boss cleave burn with `1` tank + `7` DPS. |
| **F41 Sonya** | `251.2` / `325.4` | `196.2` / `326.5` | Split `66` boss swings (`40` Dingyy, `26` Eg Bert) + `Avatar of Vengeance`. | `Tj Swedog` (`485.7`, `3:28`): Solo-tanks (`60.0%` SB uptime, `27.8%` `Reckless Swings`). | `3:43` kill (`Visp Druid` solo-tanked all `53` Sonya swings + `6` `Forceful Kicks` + `Avatar`). |

### Strategic Verdict: Should Dingyy Il Solo-Tank Barrow Deeps?
**YES.** Every single Top-10 speed clear on Forever runs **1 Tank + 2 Healers + 7 DPS** — and the math in your own log proves why 2-tanking hurts *both* tanks AND raid safety:
1. **Incoming melee damage in Barrow Deeps 10-man is tuned for ONE tank:** Look at combined tank DTPS on single-boss fights — `Amethrax` (`253 + 238 = 491 DTPS`), `Chillhowl` (`290 + 300 = 590 DTPS`), `Del'lynar` (`209 + 155 = 364 DTPS`), `Sonya` (`325 + 327 = 652 DTPS`). Your two healers (`Jet Lagg` + `Maes Tro`) posted `50%–58%` overhealing on Amethrax and comfortably healed `683 DTPS` on Dingyy alone on F4 Well!
2. **Splitting swings starves a `3/16/32` Protection Warrior:** Protection Warrior DPS, threat, and mitigation scale *positively* with being hit (more blocks → `Shield Specialization` Rage + `Revenge` + `Thorium Spike`; more hits → `80–90%` `Enrage` uptime; 2 stacked bosses → `Cleave` + `Retaliation`).
3. **Best Roster Move:**
   - **Option A (Optimal Speed/Parse Meta — 1 Tank + 7 DPS):** **Dingyy Il solo-tanks all 8 bosses** (with `7–9 CPM` `Shield Block` + pre-pot `Greater Stoneshield`), while **`Eg Bert` respecs Retribution / Holy-Shock DPS** (or vice versa on heavy AoE trash if desired). Adding a 7th full DPS cuts every boss duration by `~15–25%` — completely eliminating the `2:20+` `Coiled Gallows` wipe cascade on **F10 Khalith**!
   - **Option B (If Both Stay Tank-Specced):**
     1. **Stack `Khalith + Arrax` (F10) and `Ravus + Darlissa` (F37) in `Windfury Totem` range** so both melee and tanks cleave! Look at F37: splitting `Ravus` away from the melee camp cost Dingyy **`98%` of his `Windfury Totem` procs (`182` dmg vs `5,000–11,900` on other bosses)** AND **`43,853` `Cleave` damage**!
     2. On 1-target bosses (`F10`, `F18`, `F26`, `F34`), the off-tank must **swap to Dual-Wield / 2H in Berserker Stance** — never stand in front/behind a boss with 1H + Shield taking 0 swings.

---

## 9. 10 Ultra-Specific, Non-Obvious Coaching Tips ("Things Dingyy Will Not Know")

### Tip 1: Stop Refreshing `Sunder Armor` Every `3.3–5.5s` — Cut Sunder CPM from `11–18` to `5–7` and Pour Those GCDs Into `Shield Block` (`7+ CPM`) & `Revenge`
- **The Math:** You cast **`249` boss Sunders (`17.9 CPM` on F37, `14.6 CPM` on F21, `13.2 CPM` on F18)** and **`359` trash Sunders (`12.3 CPM`)**. `#1` Prot Warriors (`Tj Swedog`, `Gillas Vibes`, `Dowser War`) maintain `96%–98%` Sunder uptime with **`5.0–7.9 CPM`** (`7` casts on Tangleclaw vs your `36`; `14` casts on Torment vs your `40`; `21` casts on Sonya vs your `44`).
- **Why You Didn't Notice:** Forever's `Split [sp=1308463]` DoT makes Sunder look like a damage button, **but clipping `Split` every 3.5s on F37 produced only `457` damage (`3.4 DPS`) for `40` GCDs and `360` Rage!** Cutting `120` redundant boss Sunders refunds **`~1,080` Rage and `180 seconds` of GCDs**, letting you triple `Shield Block` (`2.5` → `7.5+ CPM`, erasing your `6` boss crits and `25` crushes) and double `Revenge` (`3.2` → `7.5+ CPM`, your highest damage-per-rage button at `700–827` dmg for `2–5` Rage!).

### Tip 2: You Missed `Execute` Phases Completely on **4 out of 8 Bosses** (`F18`, `F26`, `F34`, `F37`) — Worth `+120` to `+230 DPS` Per Fight!
- **The Math:** On Forever, `Execute [sp=20662]` requires **Battle or Berserker Stance**. When you swapped to Berserker Stance on **F4 Well**, `8` Executes gave you **`18,146` damage (`142.0 DPS`, 99 parse)**. Yet on **F18 Amethrax (`0` Executes), F26 Chillhowl (`0`), F34 Del'lynar (`0`), and F37 Torment (`0`)**, you stayed `99.4%–100%` Defensive Stance straight through `20%` → `0%`!
- **Benchmark Proof:** On those exact 4 bosses, `#1 세홍 세홍` got **`25,123` dmg (`229.4 DPS`)** from `12` Executes on Amethrax; `#1 Gillas Vibes` got **`14,117` dmg (`186.2 DPS`)** from `6` Executes on Chillhowl; `#1 Baldur Tank` got **`10,419` dmg (`62.5 DPS`)** from `10` Executes on Del'lynar; and `#1 Dowser War` got **`9,299` dmg (`83.3 DPS`)** from `4` Executes on Torment.
- **How to Do It Safely While Tanking:** Copy your own F4 Well play — save `Shield Wall` (or `Last Stand` / fresh `Greater Stoneshield` / `Concussion Blow [sp=1324556]` self-buff) for `18–20%`, swap to **Battle Stance** (takes `10%` less damage than Berserker Stance when `Recklessness` is on CD!) or **Berserker Stance** (when `Recklessness` is up), pop **`Mighty Rage Potion [sp=17528]`**, and spam `Execute`!

### Tip 3: You Spent Your 16th Fury Talent Point on Forever's Custom `Reckless Swings 1/1` (`sp=1329555`) — and Pressed It Only **Twice All Night**!
- **The Log Proof:** Your decoded `3/16/32` tree includes **`Reckless Swings 1/1`**, an active Forever Warrior ability (`cast sp=1329555`, `buff sp=1337215`). Across `51:55` of combat (`8` bosses + `34` trash pulls), you cast `Reckless Swings` **only `2` times** (`1` on F21 Tangleclaw for `4.34%` uptime, `1` on F41 Sonya for `4.86%` uptime, `0` on trash).
- **#1 Benchmark:** `#1 Tj Swedog` cast `Reckless Swings` **`7` times on Sonya (`28.8%` uptime)** and **`3` times on Khalith (`23.0%` uptime)**; `#1 Gillas Vibes` cast it **`3` times on Chillhowl (`27.1%` uptime)**. Keybind it right next to `Shield Slam` and press it on cooldown whenever healers are stable!

### Tip 4: Bind `Damage Sigmoid [sp=1291097]` (`Adaptive Combat Assistant`) — You Left `~15–20` Free Off-GCD Heals + `Sigmoid Revenge` Procs Unused (Including Your F27 Death!)
- After swapping `Greater Insignia` → `Adaptive Combat Assistant` (`id=272437`) by F14, you activated `Damage Sigmoid` **once in the remaining 68 minutes** (`F21`, healing `450` + dealing `95` `Sigmoid Revenge`). Macro it onto an emergency defensive key (or press every boss during high-DTPS windows); on **F27**, pressing `Damage Sigmoid` + `Shield Block #2` at `0:08.43` turns a `140`-overkill death into a clean survival with `500+` HP to spare.

### Tip 5: Forever Combat-Log Discovery — `Shield Block` Blocks `Vor'danaar Sentry`'s Ranged `Shoot [sp=1300398]` AND `Huntress`'s `Glaive [sp=1300342]`!
- Most Warriors assume `Shield Block` is useless against ranged trash shooters. Look at **F27 lines `4970–4972` & `4998–5000`**: at `0:04.38`, `Vor'danaar Sentry`'s `Shoot` consumed `Shield Block` stack 1 (`amt=383, mit=953` vs `~498` unblocked) and **triggered `Shield Specialization [sp=1310318]` bonus Rage**! At `0:06.75`, `Huntress`'s `Glaive` consumed stack 2 (`amt=457, mit=1,079` vs `~574` unblocked) and triggered `Shield Specialization` Rage again! On Vor'danaar trash (`F27–F40`), keeping `Shield Block` pressed every `5.0s` mitigates ranged `Shoot` volleys, blocks `Poisoned Knife [sp=1300347]` (`4` blocked hits in your trash log!), and feeds nonstop Rage + `Revenge` procs.

### Tip 6: Replace `+9 Stamina` on `The Immovable Object` With `Thorium Spike (20-30)` (`enchId=1704`)
- **8 out of 8 `#1` Protection Warrior parses** enchant their shield with **`Thorium Spike (20-30)`** (`sp=16624`), never `+9 Stamina`. With `7–10 CPM` `Shield Block`, `Thorium Spike` lands `20–47` reactive hits per boss (`515–1,330` free damage/boss + thousands on `189+` trash blocks) — and on Forever (`Gillas Vibes` F19/F23 logs), it pairs with **`Shield Spike [sp=1308777]`** for double spike damage (`825 + 824 = 1,649` damage / `19.6 DPS` on Tangleclaw alone)!

### Tip 7: Use **`Retaliation [sp=20230]`** Offensively on `F21 Elder Tangleclaw` (+ Rumblers) and `F37 Torment of the Sayaad` (Stacked Ravus + Darlissa)
- You cast `Retaliation` **`0` times** in the entire raid (`30-minute` cooldown sat idle for `1h20m`!).
- Look at what `#1` Prot Warriors use their 30-min CD for:
  - **`#1 Gillas Vibes` on F21 Elder Tangleclaw:** Swapped to `Battle Stance` (`1.7s`), popped **`Retaliation [sp=20230]`** while tanking `Elder Tangleclaw` + `Raging Rumblers`, swapped straight back to `Defensive Stance`, and `Retaliation [sp=20240]` counter-attacked `19` times for **`8,129` damage (`96.3 DPS`)**!
  - **`#1 Dowser War` on F37 Torment of the Sayaad (`48m` later in raid — CD is back up!):** Popped **`Retaliation`** against stacked `Ravus + Darlissa` (`12` counter-attacks, `75%` crit rate with `Recklessness`/buffs = **`7,875` damage / `70.5 DPS`**)! You can hit **both** `F21` (`~09:42`) and `F37` (`~10:10`) in the same run!

### Tip 8: Forever Mechanic — **`Rend [sp=11574]` Ticks Can CRIT** (`1/18/32` Spec Option With `Improved Rend 1/3` + `Improved Execute 2/2`)
- On vanilla 1.12, `Rend` is a meme that cannot crit. **On Classic+ Forever, `Rend [sp=11574]` ticks critically strike!** Look at the `#1` logs: `#1 Gillas Vibes` (`34.8%` crit ticks on Chillhowl, `91.9%` uptime = `2,035` dmg / `26.8 DPS`), `#1 Baldur Tank` (`31.6%` crit ticks on Del'lynar), `#1 Tj Swedog` (`30.3%` Rend uptime via `Battle Stance` weaving on Sonya).
- Look at the **`1 / 18 / 32`** talent build used by `#1 Gillas Vibes` and `#1 Baldur Tank`: moving 3 points out of `Deflection 3/5` / `Improved Sunder Armor` into **`Improved Rend 1/3` + `Improved Execute 2/2` (`10`-Rage Executes!) + `Anticipation 3/5–5/5`** makes your `20%` Execute phase dramatically stronger while boosting passive Defense.

### Tip 9: Never Split `Ravus` Out of `Mass Totems`'s `Windfury Totem` Range on `F37 Torment` — And Pop `Potion of Demon Slaying [sp=11406]`!
- On every other normal boss, `Windfury Totem [sp=10610]` gave you **`15–31` extra attacks (`4,486` to `11,901` damage, `8.6%–14.1%` of your total DPS)**. On **F37 Torment**, pulling `Ravus` out of totem range collapsed your `Windfury Totem` procs to **1 single hit (`182` damage, `0.44%`)** and reduced your `Cleave` casts to **`0`**!
- Stack `Ravus` and `Darlissa` together inside `Mass Totems`'s `Windfury Totem` radius, drink a **`Potion of Demon Slaying [sp=11406]` (`+265 AP vs Demons` for `5m`)** pre-pull like `#1 Dowser War` (`1,005.4 DPS`), and replace your `34` `Heroic Strikes` + `26` excess `Sunders` with **`50` `Cleaves`**.

### Tip 10: Clean Up the `F25 -> F26 Chillhowl` Pull Transition (`0.25s` Chain-Pull Cost You ~`150+ DPS` and Buffed the Boss!)
- Your `66` parse (`247.2 DPS`) on **F26 Chillhowl** wasn't bad rotation — look at the timestamps: `F25` ended at `2525.59s` and `F26 Chillhowl` started **`0.25s` later (`2525.84s`)** with `Deepscar Seer` trash mobs still alive!
- Not only did your raid pour **`149,293` damage (`21.94%` of fight damage, excluded from WCL boss parses)** into `Deepscar Seer` while you burned `0:17–0:40` casting `Taunt` x2, `Battle Stance -> Mocking Blow -> Defensive Stance`, `Shield Bash`, and `Shield Slam` dispel on `Deepscar Seer`'s `Regrowth`, **the surviving `Deepscar Seer` actually cast `Fury of the Deep Scar [sp=1300595]` directly onto `Chillhowl` 5 times (`0:18.81+`)**! Finish `Deepscar Seers` cleanly before pulling `Chillhowl`, drink before `F27` so `Jet Lagg`/`Maes Tro` are topped and ready, and you save both your `Chillhowl` parse and your `F27` deathless streak.

---

## 10. Pre-Next-Raid Quick Checklist for Dingyy Il
1. **Gear & Enchants Before Pull 1:** Enchant `Thundercrest Pauldrons` (`+5 Resistance`), replace `+9 Stamina` on `The Immovable Object` with **`Thorium Spike (20-30)`**, keep **`Adaptive Combat Assistant`** equipped from Pull 1 (leave `Greater Insignia` in bags; swap `Chained Essence of Eranikus` on `6+` mob trash pulls and `Heart of Wyrmthalak` on farm bosses).
2. **Bag Consumables to Add:** `10x Mighty Rage Potion` (for `20%` Execute windows), `10x Greater Stoneshield Potion` (pre-pot heavy melee bosses), `2x Potion of Demon Slaying` (F37 Torment + Demon trash), `10x Major Healing Potion` + Warlock `Major Healthstone` (emergency trash survival), `20x Dragonbreath Chili`, and Engineering `Goblin Sapper Charges` / `Dense Dynamite` if Engineering.
3. **In-Fight Habits:**
   - **`Shield Block` on cooldown (`7+ CPM`)** whenever actively tanking → eliminates crits/crushes and doubles `Revenge` procs.
   - **Cap `Sunder Armor` at `5–7 CPM`** (5 stacks + refresh every `20s`, stop 3.5s Sunder-clipping).
   - **Self-cast `Battle Shout`** in the opening 5s of every boss (`100%` uptime on all 8 bosses, zero `0%` fights).
   - **Open every boss & trash pack with `Thunder Clap` + `Demoralizing Shout`** (coordinate Demo Shout with `Vro Vro`) and refresh every `28s`.
   - **Press `Reckless Swings` (`16th` Fury talent) & `Damage Sigmoid` (trinket) every fight**, and **stance-weave `Execute` at `<20%` on all 8 bosses** (paired with `Shield Wall`/`Stoneshield` + `Mighty Rage Potion`).
