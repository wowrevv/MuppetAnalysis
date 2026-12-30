# Dingyy Il — Protection Warrior Raid Performance & Forensic Review

**Report:** `GDajkbXBRAv4wfgd` — *The Barrow Deeps (10-Man, Classic+ Forever)*  
**Player:** **Dingyy Il** (`sourceId=8`, Protection Warrior, Talents `3 / 16 / 32`, Gear `ilvl 61` on F1–F10 → `ilvl 65` on F14–F41)  
**Co-Tank Context:** **Eg Bert** (`sourceId=7`, Protection Paladin, `0 / 35 / 16`, `ilvl 61`) | **Fury Warrior Peer:** **Vro Vro** (`sourceId=10`, `17 / 34 / 0`, `ilvl 63`)  
**Raid Outcome:** `8/9` Bosses Killed (`0` boss wipes; `Umbrinoth` skipped) | `1:12:13` First Boss Pull → Final Boss Kill (`22:42` boss combat, `29:13` trash combat, `26:12` idle/travel; `1` death for Dingyy Il all raid, on Trash `F27` @ `0:12.12`)  
**Wiki & Sim Calibration:** [Classic+ Forever Warrior Protection Wiki Brain](../../wiki/classes/warrior-protection.html) · [Synced Sim APLs](../../wiki/apls/README.html) · [Barrow Deeps Boss Meta](../../wiki/bosses/barrow-deeps.html) · [Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html) · [Forever Global Mechanics](../../wiki/mechanics/forever-global-mechanics.html)

> **Officer Verdict:** Five `88–99` boss parses, `#1` tank damage and `90.21%` activity across 34 trash pulls, and a textbook `Shield Wall → Berserker Stance → Recklessness → 8× 100%-crit Execute` finisher on Well of Sorrow prove you have genuine solo-tank speedrun hands. Which makes it twice as funny that you spent the rest of the night firing **`608` zero-damage `Sunder Armors`**, leaving `Shield Block` parked for up to `87` seconds, pressing your `15s`-CD Fury capstone **`Reckless Swings` twice in 52 minutes**, zoning in with an `ilvl 1` PvP Insignia, and saving your one combat potion until `32.7s` before the final boss died. Clean up the openers, cut the Sunder spam in half, and you are more than ready to solo-tank a Top-10 `9/9` clear.

---

## 1. Executive Scorecard (All 8 Bosses + Combined Bosses + All 34 Trash Pulls)

### 1A. Throughput, Activity, Mitigation & Incoming Melee Attack Table

| Fight (Duration) | DPS | WCL Parse | Zone 3003 Top-20 Med / `#1` (Dur) | Active % | Casts (CPM) | DTPS (Total Taken) | Total Mit % | Melee Swings | Avoid % (M/D/P) | Blocks (%) | Crits (%) | Crushes (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F4 Well of Sorrow** (`2:08` / `127.7s`) | **851.2** | **99** | `961.9` / `1,029.9` (`1:50`) | `~98%+` | `151` (`70.9`) | `682.8` (`87,198`) | `~53%` | `67` (`52` boss / `15` add) | `16.4%` (`3/8/0`) | `20` (`29.9%`) | **`1` (`1.5%`)** | **`7` (`10.4%`)** |
| **F10 Khalith** (`3:46` / `226.0s`) | **180.5** | **12** | `741.7` / `889.4` (`1:44`) | **`55.28%`** | `61` (`16.2`) | `67.7` (`15,291`)* | `9.43%` | **`0`** | — | `0` | `0` | `0` |
| **F18 Amethrax** (`2:11` / `131.4s`) | **395.3** | **97** | `581.4` / `709.4` (`1:49`) | `~95%+` | `106` (`48.4`) | `253.4` (`33,297`) | `~58%` | `26` | `30.8%` (`2/5/1`) | `13` (`50.0%`) | **`1` (`3.8%`)** | **`3` (`11.5%`)** |
| **F21 Elder Tangleclaw** (`2:28` / `148.2s`) | **491.5** | **93** | `847.2` / `1,053.2` (`1:24`) | `~96%+` | `140` (`56.7`) | `686.0` (`101,672`)** | `~57%` | `75` | `33.3%` (`3/15/7`) | `23` (`30.7%`) | **`1` (`1.3%`)** | **`5` (`6.7%`)** |
| **F26 Chillhowl** (`2:44` / `163.6s`) | **247.2** | **66** | `681.6` / `812.4` (`1:15`) | `81.30%` | `106` (`38.9`) | `290.4` (`47,507`) | `~52%` | `38` | `18.4%` (`2/4/1`) | `9` (`23.7%`) | `0` (`0.0%`) | **`1` (`2.6%`)** |
| **F34 Del'lynar Songwood** (`2:39` / `159.5s`) | **272.3** | **96** | `418.2` / `488.3`*** | `75.72%` | `78` (`29.3`) | `209.4` (`33,406`) | `~56%` | `44` | `40.9%` (`2/9/7`) | `7` (`15.9%`) | `0` (`0.0%`) | `0` (`0.0%`) |
| **F37 Torment of Sayaad** (`2:14` / `133.9s`) | **311.6** | **59** | `845.0` / `1,005.4` (`1:51`) | `~97%+` | `124` (`55.6`) | `385.2` (`51,579`) | `~54%` | `55` (`Ravus` only) | `25.5%` (`1/9/4`) | `21` (`38.2%`) | **`1` (`1.8%`)** | **`4` (`7.3%`)** |
| **F41 Sonya Darkhallow** (`4:32` / `272.2s`) | **251.2** | **88** | `389.0` / `485.7` (`3:28`) | `73.09%` | `163` (`35.9`) | `325.4` (`88,576`) | `~52%` | `49` (`40` boss / `9` Avatar) | `36.7%` (`5/9/4`) | `14` (`28.6%`) | **`2` (`4.1%`)** | **`5` (`10.2%`)** |
| **ALL BOSSES (`22:42` / `1,362.5s`)** | **343.7** | **76** | — | **`81.66%`** | `929` (`40.9`****) | **`300.6`** (`409,617`) | **`53.31%`** | **`354`** | **`28.0%`** (`18/59/22`) | **`107` (`30.2%`)** | **`6` (`1.7%`)** | **`25` (`7.1%`)** |
| **ALL TRASH (`34` pulls / `1,752s`)** | **375.2** | **#1 Tank** | — | **`90.21%`** | `1,230` (`42.1`) | **`311.2`** (`545,178`) | **`59.71%`** | **`1,006`** | **`29.5%`** (`80/120/97`) | **`189` (`18.8%`)** | **`20` (`2.0%`)** | `0` (`0.0%`) |

*\*On F10 Khalith, Dingyy Il took zero melee swings; all `15,291` damage taken was `Ruinous Blight` AoE.*  
*\*\*F21 includes environmental/totem/spell entries inside the per-fight raw breakdown (`355.3` boss-table DTPS).*  
*\*\*\*`488.3` is the `2026-12-30` `#1` Del'lynar mark (`Shunar Exiled`); `Baldur Tank` (`466.6` in `2:46`) is referenced below for Execute/Rend cast ratios.*  
*\*\*\*\*Note: WCL's raid-level `casts` summary (`40.9 CPM`) excludes off-GCD `Heroic Strike`/`Cleave`/`Shield Block` queues that appear in per-fight `[CASTS]` totals.*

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

*\*On Classic+ Forever, `Battle Shout [sp=11551]` is **raid-wide (`20–30 yd`, `3m` duration)** — on F18 Amethrax, `Vro Vro` refreshed it out of radius of Dingyy Il, leaving Dingyy at `0.0%` while other melee had `89%`.*

---

## 2. What Dingyy Il Already Does Legitimately Well

1. **Legitimate 93–99 Boss Ceiling & Textbook Decoupled-CD Finisher on Well of Sorrow (`F4`):**
   - Five `88–99` parses out of 8 bosses: **99** on Well of Sorrow (`851.2 DPS`), **97** on Amethrax (`395.3 DPS`), **96** on Del'lynar Songwood (`272.3 DPS`), **93** on Elder Tangleclaw (`491.5 DPS`), and **88** on Sonya Darkhallow (`251.2 DPS`).
   - His `F4 Well of Sorrow` finisher (`1:50.58`–`2:07.7`) was pure textbook Classic+ Forever Protection Warrior craft: taking full advantage of Forever's decoupled major cooldowns, he popped **`Shield Wall [sp=871]` at `1:50.58`** *before* swapping to **`Berserker Stance [sp=2458]` at `1:51.12`** (covering both Berserker's `+10%` and Recklessness's `+20%` damage-taken penalties), hit **`Bloodrage` (`1:51.79`) → `Recklessness [sp=1719]` (`1:52.73`) → `Berserker Rage` (`1:58.74`)**, and detonated **8 `Execute [sp=20662]` casts (`7` hits, `100%` crit rate, `2,592` avg = `18,146` damage / `142.0 DPS`)** while closing with `Last Stand` at `2:06.63`.
2. **Exact `#1` Meta Talent Framework (`3/16/32`) & Smart Forever T1 Mixing (`2P DPS + 2P Tank`):**
   - Across `180` Top-20 Barrow Deeps Prot Warrior parses (`2026-12-30`), Enrage Deep Prot holds **`98.9%` (`178/180`)**, and Dingyy's exact **`3/16/32`** split is the **`#1` most-played build in both raids** (`33.9%` Barrow / `26.5%` Hyjal — see [Protection Warrior Spec Brain](../../wiki/classes/warrior-protection.html)).
   - Instead of wearing 4P tank Tier 1 blindly, he paired **`Greathelm of Glory` (`id=280910`) + `Gauntlets of Glory` (`id=280899`)** with **`Breastplate of Glory` (`id=280902`) + `Sabatons of Glory` (`id=280906`)**, activating **`Tier 1 Arms/Fury 2P Bonus - Haste [sp=1300968]`** (`+1%` Haste) AND **`Tier 1 Protection 2P Bonus - Defense [sp=1300970]`** (`+7` Defense) simultaneously at `100%` uptime all night.
3. **Rock-Solid `Sunder Armor` Coverage (`98.1%–100.0%` on All 8 Bosses):**
   - Physical DPS (`Syntak Arrow`, `Mega Pìnt`, `Vro Vro`, `Mass Totems`, `Claude Pal`) enjoyed **`98.1%` to `100.0%` Sunder Armor uptime** across every boss — including `99.43%` on `Broodweaver Arrax`/`Khalith` during a 9-death disaster and `100.00%` on `Chillhowl`. (Now we just need to keep that exact `98%+` uptime with half as many casts!)
4. **High-Pace Trash Engine (`375.2 DPS`, `90.21%` Active, `42.1 CPM`):**
   - Led the tank duo across `29:13` of trash (`657,388` vs. Eg Bert's `589,481`), posted **`90.21%` active time** (highest of any melee/tank in the raid on trash), soaked `35.83%` of all raid trash damage (`545,178`), and pumped **`207` Cleaves (`124.3k`) + `191` Shield Slams (`152.6k`) + `136` Revenges (`83.7k`) + `67` Thunder Claps (`28.8k`)**.
5. **Already Knows Forever's Weapon-Stone + `Windfury Totem` Rule (And Avoided Post-Nerf `Shadow Oil`!):**
   - Classic+ Forever separates temporary weapon stones from the `Windfury Totem [sp=10610]` raid aura (`30 yd` raid-wide — see [Forever Global Mechanics](../../wiki/mechanics/forever-global-mechanics.html)). Dingyy properly stacked **`Crusader [ench=1900]` + `Elemental Sharpening Stone [item=18262]` (`+2%` Crit)** on `Amalgamation Splitter` (`id=280207`) while collecting `46,201` boss WF damage + `47,612` trash WF damage — and correctly stayed far away from post-nerf `Shadow Oil` (`10s` ICD, `0%` SP scaling).
6. **A+ Passive Flask & Elixir Stack (`100%` Uptime on All 8 Bosses):**
   - Maintained **`Flask of the Titans [sp=17626]`**, **`Elixir of the Phalanx [sp=1250920]`**, **`Elixir of the Mongoose [sp=17538]`**, **`Gift of Arthas [sp=11371]`**, **`Juju Power [sp=16323]`**, **`Winterfall Firewater [sp=17038]`**, and **`Rumsey Rum Black Label [sp=25804]`** across virtually 100% of boss combat (missing only Rumsey on F26 and letting Firewater expire `78.2s` into F41).
7. **High-Value `Shield Slam` Offensive Magic Dispels & `Shield Bash` Interrupts:**
   - Used `Shield Slam [sp=23925]`'s `50%` Magic dispel to strip **`Bloodlust [sp=1299956]`** off `Legashi Spiritcaller` (`F20 @ 1:51.98`), **`Regrowth [sp=1300581]`** off `Deepscar Seer` (`F26 @ 0:18.98`), and **`Renew [sp=1300352]`** twice off `Vor'danaar Jailer` (`F30 @ 0:24.72`, `F32 @ 0:21.82`), plus landed **4 clean `Shield Bash [sp=1672]` kicks** (`F19` `Shadow Bolt`, `F26` `Regrowth`, 2× `F33` `Plague Mind`).

---

## Opener Audit (Barrow Deeps Openers vs. Wowsims Forever APL)

There is a hilarious split personality in this combat log: **Dingyy Il is an `A+` closer trapped inside a `C-` opener.** His Well of Sorrow `<20%` finish belongs in a museum; his `-6.0s → 0:15` pull habits, meanwhile, quietly donate hundreds of DPS, thousands of threat, and a trash death before the fight has even warmed up.

### Textbook `wowsims/forever` Pre-Pull & Opener (`warrior/protection/default.apl.json`)

Cross-referenced against our [Synced Sim APLs](../../wiki/apls/README.html) (`warrior/protection/default.apl.json`) and [Protection Warrior Spec Brain](../../wiki/classes/warrior-protection.html):

| Pull Timer | `wowsims/forever` APL Action | Spell / Item | What Dingyy Actually Did Across Barrow Deeps (`GDajkbXBRAv4wfgd`) |
| :---: | :--- | :--- | :--- |
| **`-1:45` / `-1.5s`** | **Pre-Pot** (`5m` Slaying at `-1:45` OR `Greater Stoneshield` / `Major Frenzy` at `-1.5s`) | `[sp=11406]` / `[sp=1252559]` / `[sp=17540]` | **`0` pre-pots on all 8 bosses.** Literally `1` combat potion in 80 minutes (`Greater Stoneshield` at **`3:59.52` on F41 Sonya** — `32.7s` before the raid ended!). |
| **`-6.0s`** | **`Bloodrage`** *(does NOT trigger combat on Forever!)* | `[sp=2687]` | Not used to pre-fund Battle Shout pre-pull; left `Battle Shout` entirely on `Vro Vro`. |
| **`-5.0s`** | **`Battle Shout`** *(`3m` duration, raid-wide `20–30 yd`!)* | `[sp=11551]` | **`0` self-casts on 7 of 8 bosses** (`1` boss cast all night at `1:11.79` on F26). Result: **`0.0%` Battle Shout** on `F18 Amethrax`, `F21 Tangleclaw`, and `F37 Torment`! |
| **`-4.0s → -1.5s → -1.0s`** | **`Battle Stance` → `Retaliation` (`15m` independent CD!) → `Defensive Stance`** | `[sp=2457]` → `[sp=20230]` → `[sp=71]` | **`0` `Retaliation` casts in 80 minutes.** Left `4–5` free `15m`-CD windows untouched (including `F21 Tangleclaw` & `F37 Torment`, worth `+70` to `+96 DPS`!). |
| **`0.0s`** | **`Charge` (`Vanguard`) + OFF-GCD `Shield Block`** before boss swing #1 | `[sp=11578]` + `[sp=2565]` | **`F34 Del'lynar`: `68.15s` (`0:00 → 1:08.15`)** to first `Shield Block`! **`F27` fatal trash pull:** ate `9` hits down to `57.3%` HP before pressing `Shield Block #1` at **`0:03.43`**! **`F10 Khalith`:** `0` `Shield Blocks` all fight (`91.4%` Berserker w/ shield). |
| **`0:00 – 0:06`** | **GCD 1–4:** `Shield Slam` → `Revenge` → `Sunder` / `Thunder Clap` → `Demo Shout` + off-GCD `Damage Sigmoid` / `Reckless Swings` | `[sp=23925]` / `[11601]` / `[11581]` / `[11556]` / `[1291097]` / `[1329555]` | **`Demo Shout` delayed to `0:44.41` (F21), `1:02.56` (F26), `1:20.04` (F41)** — and **`0` casts on F4, F10, F34, & F27!** `TC` delayed to **`0:40.83`** on F10 (`0` on F27). **`Damage Sigmoid` pressed `1` time all raid** (and `ilvl 1` PvP Insignia worn through F1–F10!); **`Reckless Swings` pressed `2` times all raid** (`F21`, `F41`). |

### **Opener Grade: `C-`** *(Good Snap `Shield Slam`, Missing 80% of the Pre-Pull & `0:00–0:15` Toolkit)*

### 4 Concrete Opener Fixes for Next Reset
1. **Run the `-6s → -1s` Pre-Pull Routine on Every Boss Pull Timer:** At `-6s` press **`Bloodrage`** (zero combat pull on Forever!) → `-5s` press **`Battle Shout`** (covers `100%` of every `<3m` boss raid-wide — never trust `0%` shout RNG again!) → `-1.5s` pre-pot **`Greater Stoneshield Potion`** (or pre-pot `5m` **`Beast Slaying` / `Demon Slaying`** at `-1:45` so your potion CD resets in combat!) + **`Retaliation`** whenever off its `15m` CD (`Well`, `Tangleclaw`, `Torment`).
2. **Press Off-GCD `Shield Block [sp=2565]` at `0:00.0` — Before Boss Swing #1 Lands:** Never wait `3.43s` (`F27`) or `68.15s` (`F34`) for your first `Shield Block`. Pressing it at `0:00` eliminates opener crits/crushes, instantly triggers `Shield Specialization [sp=1310318]` (`+5` Rage), and opens `Revenge` for GCD #2.
3. **Lock Down `Thunder Clap` (`30s`) + `Demoralizing Shout` (`45s`) Inside Your First 4 GCDs:** Open `Shield Slam → Revenge → Thunder Clap → Demoralizing Shout` (with DPS Warriors helping stack Sunder on GCD 1). Stopping `0:44`–`1:20` late first Demo Shouts protects your healers during the exact window when DPS are dumping opener threat.
4. **Fire `Damage Sigmoid` (`ACA`) & `Reckless Swings` Inside `0:02–0:10`:** Zone in with **`Adaptive Combat Assistant [item=272437]`** equipped from Trash Pull #1 (leave `Greater Insignia` in your bank!), pop `Damage Sigmoid` on heavy-opener damage (`450` absorb + `~100` AoE reflect with **zero Rage loss**!), and press `Reckless Swings` on pull once HP is steady to fuel early `Heroic Strike`/`Cleave` snap threat.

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
- **`0:00.00` – `0:03.14` (`10,419` → `5,967` HP / `57.3%`):** Dingyy takes an opening `460` Glaive + `496` Shoot (`0:01.69`), `487` Melee (`0:01.76`), `498` Shoot (`0:02.10`), and a 5-hit `0:02.98–0:03.14` burst (`511` Melee + `433` Priestess Melee + `574` Glaive + `497` Shoot + `496` Melee). Offensively he presses **`Revenge` (`0:01.05`)** and **`Shield Slam` (`0:02.77`)** — with no `0:00` `Shield Block`, `TC`, or `Demo Shout`.
- **`0:03.43` (`5,967` HP):** Casts **`Shield Block #1 [sp=2565]`**. Notice a critical Forever combat-table mechanic verified directly in both the log and our [Protection Warrior Spec Brain](../../wiki/classes/warrior-protection.html): **his two `Shield Block` charges blocked `Vor'danaar Sentry`'s ranged `Shoot` at `0:04.38` (`383` dmg, `953` mitigated vs `~498` normal — saving `115` HP) and `Vor'danaar Huntress`'s `Glaive` at `0:06.75` (`457` dmg, `1,079` mitigated vs `~574` normal — saving `117` HP)**, consuming stack 2 and removing `Shield Block` at `0:06.75`. Meanwhile he casts single-target `Sunder Armor` (`0:04.33`), `Taunt` (`0:05.73`), `Sunder Armor` (`0:06.08`), and `Revenge` (`0:07.70`).
- **`0:08.43` (`3,252` HP / `31.2%`) — THE FATAL DECISION POINT:** `Shield Block` (`5.0s` cooldown from `0:03.43`) **comes off cooldown at `0:08.43`**. Dingyy is swimming in Rage (taking nonstop hits + `Master of Defense [sp=23602]` proc at `0:08.76` + `Unbridled Wrath` at `0:09.19`). Instead of pressing off-GCD `Shield Block #2` at `0:08.43`, **he dumps `32+` Rage into `Heroic Strike [sp=11567]` (`0:09.17`) + `Shield Slam [sp=23925]` (`0:09.21`)**!
- **`0:09.44` – `0:12.12` (`3,252` → `0` HP):** With `Shield Block` never re-cast, he eats unblocked `597` Glaive (`0:09.44`), `498` Shoot (`0:09.59`), `377` Melee (`0:10.16`), `565` Glaive (`0:10.35`), presses `Concussion Blow` on 1 Huntress (`0:10.71`), then eats `496` Shoot (`0:10.86`), `359` Melee (`0:11.49`), and dies to `Shoot` (`360` + **`140` overkill**) at `0:12.11`.

### Cooldown Audit — What Was Legitimately On CD vs. What Would Have Saved Him

> [!NOTE]
> **Fairness Receipt:** **`Shield Wall`** and **`Last Stand`** were **BOTH legitimately on cooldown** on F27 (`Shield Wall` used on F26 Chillhowl at `2:12.93`, `71.1s` earlier; `Last Stand` at `2:40.83`, `43.2s` earlier), and pulling `28.33s` after Chillhowl with `Jet Lagg` dead meant zero heals landed in `12.12s`. You don't wear all the blame for this pull — **you only wear the last `140` HP of it.**

Four off-cooldown buttons sitting right in his bars/bags each individually erased that **`140` HP overkill** and bought the `1.5–3.0s` `Maes Tro` needed to land a heal:
1. **`Shield Block #2 [sp=2565]` at `0:08.43` (instead of `0:09.17 Heroic Strike`):** Off cooldown for the final **`3.69s`** of his life. Blocking just 2 of the final 7 attacks (`Shoot`/`Glaive`/`Melee`) saves **`~230–240` HP** — **beating the `140` overkill single-handedly** while feeding Rage back via `Shield Specialization`.
2. **`Adaptive Combat Assistant` (`Damage Sigmoid [sp=1291097]`, off-GCD):** Equipped in Trinket Slot 2 and **completely off cooldown** (last pressed **`340s` earlier** on F21 Tangleclaw, where it absorbed **`450`** + dealt `95` AoE `Sigmoid Revenge`). Pressing `Damage Sigmoid` at `<35%` HP (`0:08.4s`) puts up a **`450` all-school absorb (`3.2×` the `140` overkill!)** with zero GCD, zero Rage cost, and **zero Rage starvation** (Forever calculates damage-taken Rage *before* absorbs!).
3. **`Major Healing Potion` (`1,050–1,750` HP) / `Greater Stoneshield Potion [sp=17540]` (`+2,000` Armor) + Warlock `Major Healthstone` (`1,200+` HP):** Dingyy used **zero potions and zero Healthstones across all 34 trash pulls** (despite Affliction Warlock `Dis Enchanting` being in the raid; co-tank `Eg Bert` used both). Note Potion (`Cat 4`) and Healthstone (`Cat 1153`) sit on **separate cooldowns** — pressing both plus `Damage Sigmoid` off-GCD injects **`~2,700–3,400` instant effective HP** (`+33%` of his max health bar).
4. **Opening `Thunder Clap` + `Demoralizing Shout` (Instead of `0:04.33` & `0:06.08` Single-Target Sunders):** `Vor'danaar Huntress` + `Priestess` melee/Glaive hits accounted for `6,189` (`59.4%`) of his damage taken, and he cast **`0` Demo Shouts and `0` Thunder Claps** on F27. *(Wiki Warning: Do NOT channel a `1.0s` `Thorium`/`Iron Grenade` while sub-`60%` HP on a multi-mob pack — hardcasting sets Dodge, Parry, and Block to **`0%`** during the cast bar! Use off-GCD `Goblin Sapper Charge` or instant `TC`/`Demo` instead.)*

---

## 4. Forensic Deep Dive #2 — Khalith the Dreadspinner (`F10`) Collapse (`180.5 DPS`, Parse 12, `55.28%` Active)

Here is the cosmic irony of your `GDajkbXBRAv4wfgd` log: according to our [Barrow Deeps Boss Meta](../../wiki/bosses/barrow-deeps.html), **Protection Warrior is literally the `#1` DPS tank spec on the server on BOTH `Khalith the Dreadspinner` (`741.7` Top-20 med / `889.4` `#1`) AND `Torment of the Sayaad` (`845.0` med / `1,005.4` `#1`)** — and those exact two bosses were your **two lowest parses of the entire night (`12` and `59`)**! Not because you forgot how to tank, but because raid positioning starved your kit dry.

### 1. Why "Tanking" Khalith Collapse-Starved Dingyy From `0:00` to `2:50`
- **`Khalith the Dreadspinner` has ZERO melee swings and NO standard threat table.** Khalith spams `Fixate [sp=1308207]` (`21` casts across random raid members) and wraps melee-range targets in **`11,635` HP `Coiled Gallows [sp=1308194]`** cocoons (`~396–590` HP/sec drain `[sp=1292098]` until broken, then instant `Environment [sp=0]` execution).
- **`Broodweaver Arrax` (`463.1k` HP — 50% larger than Khalith's `308.4k`!)** is the **only actual melee boss** in the encounter (`108` melee swings + `15` `Dreadful Pierce [sp=1292327]`).
- Because the raid assigned `Eg Bert` to solo-tank `Arrax` (`102` melee swings, `85.85%` of Eg Bert's damage on Arrax) while sending Dingyy to chase `Khalith` (`76.30%` of Dingyy's damage on Khalith, `18.40%` Arrax, `5.31%` Coiled Gallows):
  1. Dingyy took **ZERO melee swings all fight** (`0` damage-taken Rage, **`0%` `Enrage [sp=12880]` uptime** vs. `81–90%` on real tank fights, **`0` `Revenge` procs**, **`0` `Shield Spec`/`Master of Defense` Rage**).
  2. He spent **`91.42%` of the fight (`206.6s`) in `Berserker Stance` while still holding a 1H Axe + `The Immovable Object` shield** (`51` white swings averaging `265.8` dmg, casting `10` `Hamstrings` for `49.5` avg dmg praying for `Windfury Totem` procs).
  3. Meanwhile, `Broodweaver Arrax` — who hammered Eg Bert for `78,532` melee damage including `11` Crushing Blows — enjoyed **`0.0%` `Demoralizing Shout`** and **`13.28%` `Thunder Clap`** (Dingyy cast `Thunder Clap` **once** at `0:40.83` and never refreshed it for the remaining `3:05`!).

### 2. Why Active Time Dropped to `55.28%` AND Why Dingyy Couldn't Taunt Arrax at `3:21.93`
When `Khalith` lives past `2:20` (`#1 Tj Swedog` killed it in `1:44`; `#1 Progress` killed it in `1:53.1` with **`0` deaths and only `1` `Coiled Gallows`**), Khalith chain-casts **`Coiled Gallows` every `~6.1s`** on clumped melee:
- `2:24.69` → `Coiled Gallows` wraps **Vro Vro** (dies `2:52.71`)
- `2:30.78` → `Coiled Gallows` wraps **Mass Totems** (dies `2:56.81`)
- `2:36.85` → `Coiled Gallows` wraps **Claude Pal** (dies `2:56.87`)
- `2:42.94` → `Coiled Gallows` wraps **Mega Pìnt** (dies `2:53.97`)
- **`2:50.24` → `Coiled Gallows` wraps Dingyy Il** (his second cocoon; he had already burned his `ilvl 1` `PvP Trinket [sp=438273]` earlier!)
- `2:57.54` → `Coiled Gallows` wraps **Eg Bert** (dies to `Ruinous Blight` + `Arrax` at **`3:21.93`**)

**The Smoking Gun in the Combat Log:** With all four melee dead by `2:56.87` and surviving ranged tunneling the bosses (`Dis Enchanting` tossed a few DoTs at `3:11–3:25`, nowhere near enough to pop `11.6k` HP), **nobody ever broke Dingyy out of his `2:50.24` cocoon!** Death forensics lines `4530` & `4537`:
- `3:27.24` — `Maes Tro -> Dingyy Il | Power Word: Shield absorbed 424 extra=Coiled Gallows(1292098)`
- `3:28.24` — `Maes Tro -> Dingyy Il | Power Word: Shield absorbed 396 extra=Coiled Gallows(1292098)`

Healers literally kept Dingyy alive **gift-wrapped inside the unbroken piñata for the final `55.8 seconds` (`2:50.24` → `3:46.0`)**! That single unbroken cocoon accounts for almost all of his `44.72%` inactive time AND explains why he was physically incapacitated when `Eg Bert` died at `3:21.93` (letting `Arrax` run loose and delete `Dis Enchanting` at `3:25.56`, `Maes Tro` at `3:29.56`, and `Jet Lagg` at `3:37.51` before `Syntak Arrow` solo-finished the kill).

### How `#1 Tj Swedog` (`889.4 DPS`, `1:44`) Plays Khalith
- **1-Tank It Stacked:** `Tj Swedog` solo-tanks **`Broodweaver Arrax` dragged directly on top of `Khalith`** (`86.1%` Defensive Stance, `14` `Shield Blocks` = `8.1 CPM` / `55.0%` uptime, `20/20 = 100%` Top-20 Prot Warriors run `ACA` here!), soaking `Arrax`'s swings for infinite Rage + `80%+` `Enrage` + `29` `Thorium Shield Spike` hits, and spams **`33` `Cleaves` (`19.0 CPM` = `31,246` dmg / `300.4 DPS`)** across both Beasts simultaneously (with a pre-potted **`Potion of Beast Slaying [item=250955 / sp=1252559]`** `+180` AP for `5m`!).
- If your raid ever 2-tanks F10 again, **Dingyy MUST either tank `Arrax` stacked on `Khalith` OR equip Dual-Wield / 2H DPS weapons** — never cosplay as a DPS in Berserker Stance wearing a shield while taking `0` swings! — and hard-swap immediately to break teammates' cocoons (`2,165` cocoon damage pre-`2:50` was far too low).

---

## 5. Mitigation, Attack-Table & Rotation Audit (`wowsims/forever` APL Cross-Check)

### 1. Why Dingyy Took `25` Boss Crushing Blows (`7.1%`) AND `26` Melee Crits (`6` Boss + `20` Trash)
Across `354` boss melee swings and `1,006` trash melee swings, Dingyy ate **`26` melee critical strikes**:
- **Boss Melee Crits (`6`):** `F4 Well` (`3,006` dmg!), `F18 Amethrax` (`1,931`), `F21 Tangleclaw` (`2,007`), `F37 Torment` (`1,146`), and `F41 Sonya` (`2` crits for `2,600` & `2,701` = `5,301` dmg).
- **Trash Melee Crits (`20`):** `20,457` damage (up to `1,889` max hit).
- **Boss Crushing Blows (`25`):** `7` on `F4 Well` (`1,497` avg), `3` on `F18 Amethrax` (`1,613` avg), `5` on `F21 Tangleclaw` (`1,521` avg), `1` on `F26 Chillhowl` (`1,556`), `4` on `F37 Torment` (`991` avg), and `5` on `F41 Sonya` (`2` from Sonya + `3` Shadow-melee crushes from `Avatar of Vengeance`).

**Root Cause (Verified in [Forever Global Mechanics](../../wiki/mechanics/forever-global-mechanics.html) & [Protection Warrior Spec Brain](../../wiki/classes/warrior-protection.html)):**
With `Anticipation 2/5` (below passive `440` Defense crit immunity), **do NOT gut your threat/Stamina gear chasing 440 passive Defense** (`wowsims/forever` shows full 440-Def sets lose `~9%` DPS/TPS for only `~4.5%` DTPS). Instead, **`Shield Block [sp=2565]` (`+75%` Block, `2` charges, off-GCD, `5s` CD, `7s` duration) instantly pushes BOTH Crits and Crushing Blows off the `102.4%` single-roll combat table** — AND costs `10` Rage while refunding `5–10` Rage via `Shield Specialization 5/5 [sp=12298]`, making it **Rage-neutral**!
- **Dingyy Il:** `0.8` to `5.4 CPM` (`7.1%` Del'lynar, `16.4%` Chillhowl, `25.0%` Tangleclaw, `28.1%` Sonya, `28.5%` Amethrax, `33.4%` Well, `46.1%` Torment; **`2.0 CPM` / `13.64%` on Trash**).
- **`#1` Prot Warriors:** **`6.9` to `10.2 CPM`** (`9.3` Well, `8.1` Khalith, `7.7` Amethrax, `9.2` Tangleclaw, `8.7 / 71.4%` Chillhowl, `10.2` Torment, `6.9 / 60.0%` Sonya).
- Every time `Shield Block` naps for `44–87s` (`0:26.58 → 1:10.56` on Well; `0:00 → 1:08.15` on Del'lynar; `0:39.05 → 2:06.47` on Chillhowl!), you invite `2,600–3,006` crits and `1,500+` crushes **while cutting off your own `Revenge` procs and `Shield Specialization` Rage faucet**.

### 2. The `#1` GCD & Rage Leak: **`608` Zero-Damage `Sunder Armors`** (`249` Boss + `359` Trash!)

| Ability (`Phase 1 Rank`) | Dingyy Il Bosses (`22.7m`) | Dingyy Il Trash (`29.2m`) | `#1` Prot Warriors (Avg Boss CPM) | `wowsims/forever` APL Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **`Sunder Armor [sp=11597]`** | **`249` casts (`11.0 CPM`; `17.9 CPM` on F37!)** | **`359` casts (`12.3 CPM`)** | **`4.3 – 7.9 CPM`** (`7–21` casts/boss) | **Deals `0` damage! Massive `2×–3×` over-cast** — burns `~130+` boss GCDs & `~1,200+` Rage for nothing. |
| **`Shield Slam [sp=23925]`** | `136` casts (`6.0 CPM`) | `191` casts (`6.5 CPM`) | **`7.0 – 9.2 CPM`** (Max: `10.0`) | Delayed `2–3s` per CD because Sunder filler violates the APL's **`1.5s` `Delay Check`**! |
| **`Revenge [sp=11601]`** | `73` casts (`3.2 CPM`) | `136` casts (`4.7 CPM`) | **`6.5 – 9.5 CPM`** (Max: `12.0`) | **Under-cast by `~50%`** (highest DPR/TPR button at `2` Rage w/ `Focused Rage`) — starved by low `Shield Block`! |
| **`Shield Block [sp=2565]`** | `57` casts (`2.5 CPM`) | `58` casts (`2.0 CPM`) | **`6.9 – 10.2 CPM`** | **Must triple** (`7+ CPM` bosses, `6+ CPM` trash). Off-GCD, Rage-neutral, erases crits/crushes. |
| **`Heroic Strike [sp=11567]`** | `214` casts (`9.4 CPM`) | `115` casts (`3.9 CPM`) | `8 – 18 CPM` (excess Rage only) | Remember HS suppresses MH white Rage (`~20–28` true Rage cost); queue **only** above `30–35` Rage when SB is on CD. |
| **`Cleave [sp=20569]`** | `51` casts (`2.2 CPM`; **`0` on F37!**) | `207` casts (`7.1 CPM`) | **`19.0 CPM` Khalith / `26.9 CPM` Torment** | Massive 2-target ceiling unlocked the second we stack `Khalith+Arrax` & `Ravus+Darlissa`. |
| **`Execute [sp=20662]`** | `18` casts (`4` bosses; **`0` on F18/F26/F34/F37!**) | **`0` casts** | **`4–12` casts on EVERY boss (`100%`)** | **Left `<20%` Execute weave unused on half the raid!** (`16–20%` of `#1` total boss DPS!) |
| **`Reckless Swings [sp=1329555]`** | **`2` casts ALL NIGHT** (`1` F21, `1` F41) | **`0` casts** | **`2.5 – 3.5 CPM` (`23%–29%` uptime)** | **Your 16th Fury point (`+20` Rage / `15s` CD) is currently decorative wallpaper.** |

> [!IMPORTANT]
> **Wiki Myth Busted — `Split [sp=1308463]` Is Your Axe, NOT `Sunder Armor`!**
> Classic+ Forever (`Patch 1.60.1`) has **no `Devastate`** and **`Sunder Armor [sp=11597]` deals literally `0` damage**. That `Split [sp=1308463]` Shadow DoT (`457` damage / `3.4 DPS` on `F37 Torment`) is **`Amalgamation Splitter [item=280207]`'s `2.25 PPM` weapon proc** (`70` Shadow/5s, `3×` = `210` from the front!), **NOT** a Sunder Armor bleed! Casting `40` Sunders in `133.9s` on `F37 Torment` (`17.9 CPM` — refreshing a `30s` armor debuff every `3.3s` like the boss might suffer short-term memory loss) produced **`0` ability damage**, burned `~360` Rage, and violated the `wowsims/forever` APL **`Delay Check`** (`time_to_ready(Shield Slam) >= 1.5s`). Once 5 stacks are up, refresh Sunder **only at `<=10s` remaining** (`5–7 CPM`) and spend free GCDs on `Shield Slam`, `Revenge`, `Thunder Clap`, `Demo Shout`, and critting `Rend`!

*(Phase 1 Rank Guard: Your `Revenge R5 [sp=11601]`, `Heroic Strike R8 [sp=11567]`, and `Battle Shout R6 [sp=11551]` are 100% current Phase 1 trainer ranks — AQ20 skill books are not available in Phase 1.)*

---

## 6. Raid Debuff & Shout Responsibility Audit (Forever Durations & Scope)

With two Warriors (`Dingyy Il` + Fury `Vro Vro`) and **no Curse of Weakness, no Vindication, and no Feral Demoralizing Roar**, physical boss mitigation and melee AP shouts rested squarely on you two — and Forever's actual buff durations make maintaining them far easier than 2004 Vanilla:

1. **`Demoralizing Shout [sp=11556]` (`45s` Duration, `-204` Enemy AP!) — `0%` on 3 Bosses, `<60%` on 3 Bosses, `~8%` on Trash:**
   - **`0.0%` uptime** on **F4 Well of Sorrow** (`67` swings, `682.8 DTPS`), **F10 Khalith / Arrax** (`108` Arrax swings — Eg Bert died!), and **F34 Del'lynar Songwood**.
   - Delayed until **`0:44.41`** on **F21 Tangleclaw** (`30.4%` uptime — 1 cast all fight!), **`1:02.56`** on **F26 Chillhowl** (`58.2%`), and **`1:20.04`** on **F41 Sonya** (`44.9%`).
   - Cast **only `11` times across `34` trash pulls (`0.4 CPM`)** — including **`0` casts on `F27`**.
   - **Forever APL Fix:** `Demoralizing Shout` lasts **`45s`** (not Vanilla's `30s`!) and **does generate real AoE threat (`43 + 0.8/lvl` per target, scaled by `2.07×` Def Stance + Defiance)**. Press it inside the first 4 GCDs of every boss and multi-mob trash pack, then refresh at `<=6s` remaining (`~1.4 CPM`, `3` casts on a 2-minute fight!).
2. **`Thunder Clap [sp=11581]` (`30s` Duration, `-20%` Swing Speed, Usable in Defensive Stance!) — Over-Cast Early, Dropped Late:**
   - Great uptime on F18 (`80.9%`), F21 (`76.0%`), F4 (`72.5%`), and F41 (`68.8%`), **but `13.3%` on F10 Arrax (`1` cast @ `0:40.83`), `37.6%` on F34 Del'lynar (`2` casts), and `51.4%` on F37 Torment (`5` casts)**.
   - On `F4 Well`, you clustered **`4` casts inside `21s` (`0:29`, `0:38`, `0:44`, `0:50`)** (`8` casts in `127s`!) and still only hit `72.5%` uptime! Match the `wowsims/forever` APL: refresh on single target at **`<=6s` remaining (`~2.2 CPM`)**, and only spam on `6s` CD at `>=3` targets (`Raging Rumblers`, trash packs).
3. **`Battle Shout [sp=11551]` (`3m` Duration, RAID-WIDE `20–30 yd`!) — `0.0%` on THREE Bosses (`F18`, `F21`, `F37`) + `47%` of Trash:**
   - Dingyy pressed `Battle Shout` **only `2` times in 80 minutes** (`1` on `F26 @ 1:11.79`, `1` on trash), outsourcing it completely to `Vro Vro`.
   - When `Vro Vro` forgot it on **F21 Tangleclaw** & **F37 Torment** (and shouted out of `20–30 yd` range on **F18 Amethrax**), **Dingyy fought three entire bosses without `+116–145` Attack Power**, costing both personal DPS and `Shield Slam`/melee threat across the melee camp.
   - **Forever APL Fix:** `Battle Shout` lasts **`3 full minutes`** on Forever! Pressing **`-6s Bloodrage → -5s Battle Shout`** pre-pull covers **7 of 8 Barrow Deeps bosses for `100%` of the fight** in a single pre-pull GCD (plus one refresh around `2:50` on `4:32` Sonya) — and generates free AoE buff threat when cast in combat!

---

## 7. Mid-Raid Gear Swap (`F4` → `F41`), Enchants & Consumables vs. Forever Wiki & `#1` Meta

### 1. The Mid-Raid Trinket Timeline (`F1` → `F14` → `F16` → `F41`) & Barrow Deeps Top-20 Adoption
According to our `2026-12-30` Barrow Deeps Top-20 Tank Census (`n = 180` Prot Warrior parses — see [Protection Warrior Spec Brain](../../wiki/classes/warrior-protection.html)):
- **`Adaptive Combat Assistant [item=272437]`:** **`155/180` (`86.1%`)** — mandatory Slot 1 everywhere (`20/20 = 100%` on Khalith, `18/20` on Well, Torment, & Umbrinoth!).
- **`Royal Seal of Eldre'Thalas [item=18466]`:** **`92/180` (`51.1%`)** — `+30` Block Value (`+60` Shield Slam base damage!) + `+15` Nature Res (`70%` on Torment, `65%` on Sonya!). Dingyy already runs it!
- **`Heart of Wyrmthalak [item=22321]`:** **`43/180` (`23.9%`)** — `+13` Fire Res + `1.95 PPM` `Flame Lash [sp=27655]` (`140` avg Fire dmg, `0%` SP scaling post-nerf, still BiS pure-DPS Slot 2 on non-prog fights).
- **`Chained Essence of Eranikus [item=10455]`:** **`10/180` (`5.6%` overall)** — **explodes to `45%` (`9/20`, `+39pp`!) on Boss 9 `Umbrinoth`**!

Now compare that against Dingyy's actual raid night:
- **Fights `F1` – `F10` (`ilvl 61`):** Zoned into Barrow Deeps wearing **`Greater Insignia of the Alliance` (`id=274445`, `ilvl 1` PvP trinket)**! Zero combat stats on F1–F3 trash and `F4 Well` (`0` uses), and burned once on `F10 Khalith` before getting re-cocooned at `2:50.24` anyway.
- **Fight `F16` (`Frost Elemental` trash):** Smartly swapped in **`Chained Essence of Eranikus` (`id=10455`)** for `1` cast of `Cloud of Chained Essence [sp=12766]` (**`5,358` AoE Nature damage** across `41` ticks / `7` targets — `Eg Bert` used it `18` times for `14,763` dmg!). Keep that exact trinket hot for trash packs and **`Umbrinoth`**!
- **Fights `F14` – `F41` (`ilvl 65`):** Equipped **`Adaptive Combat Assistant` (`id=272437`, `ilvl 65`)** alongside `Royal Seal` (and `F41` Armor jumped `7,968 → 9,968` when WCL snapshotted his single `Greater Stoneshield Potion` at `3:59.52`). **The Catch:** Despite wearing `ACA` for **6 bosses and ~25 trash pulls**, Dingyy clicked its off-GCD **`Damage Sigmoid [sp=1291097]` ONLY ONCE ALL NIGHT** (`F21 Tangleclaw`, absorbing `450` + `95` `Sigmoid Revenge`), while **`100%` of `#1` Prot Warriors press it every single boss!**

### 2. Slot-by-Slot Gear & Enchant Audit (Calibrated to [Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html))

| Slot | Dingyy Il Item (`ilvl`) | Dingyy Il Enchant | Forever Phase 1 `#1` / Sim BiS Standard | Actionable Upgrade / Fix |
| :--- | :--- | :--- | :--- | :--- |
| **Shoulder** | `Thundercrest Pauldrons` (`70`, `id=278297`) | **NONE (Naked!)** | `+5` Nature (`[2486]`), Fire (`[2483]`), or Chromatic (`[2488]`) Mantle | **Enchant immediately!** Free mitigation (`+5` NR or `+5` All Res; `+5` FR shines on Umbrinoth). |
| **Off-Hand Shield** | `The Immovable Object` (`60`, `id=19321`) | `Stamina +9` (`1886`) | **`Thorium Shield Spike (20–30)` (`[ench=1704]`, `100%` of `#1` logs & Sim BiS!)** | **Swap `+9 Stam` → `Thorium Spike`!** Adds `20–47` hits/boss (`515–1,649` dmg) + massive trash DPS. *(Note: `Immovable Object`'s `66` BV is still Phase 1 BiS for Shield Slam scaling — worn by `#1` Wild King! If ever going pure EH, `Excellent Stamina [7663]` is `+12` Stam, not `+9`.)* |
| **Main-Hand** | `Amalgamation Splitter` (`70`, `id=280207`) | `Crusader` + `+2% Crit Stone` | **`Crusader [1900]` + `Elemental Sharpening Stone [2506]`** (`Sim BiS MH!`) | **100% BiS-enchanted.** Keep `Elemental Sharpening Stone` active (`+2%` Crit stacks with `Windfury Totem` — never touch post-nerf `Shadow Oil`!). |
| **Feet** | `Sabatons of Glory` (`id=280906`) | `Minor Speed` *(verify ID!)* | **`Enchant Boots - Speed [ench=8737]` (`+8%` Speed — sold by Beneris!)** | **CRITICAL FOREVER TRAP:** Old `Minor Speed [ench=911]` was **NERFED to `+4%`**! Verify your boots carry **`Speed [ench=8737]` (`+8%`)**, NOT old `[911]`! |
| **Hands** | `Gauntlets of Glory` (`id=280899`) | `+10 Agi` (`[8206]`) | **`Superior Strength [ench=2563]` (`+15` Str — Sim BiS & `#1` Wild King!)** or `Wild Leather Kit [8719]` (`+10` Sta/`+4` Def) | **Upgrade to `+15` Strength (`[2563]`, available in Phase 1!)** for AP + Block Value, or `Wild Leather [8719]` for pure mitigation. |
| **Neck / Wrist** | `Horn of Ve'han` / `Battleborn` | `+5 Agi` / `+9 Stam` | **`+5 Str [856]` / `+9 Str [1885]`** (`100%` of `#1` deep-dives!) | Cheap direct AP + Block Value swap (`Shield Slam` scales `2:1` with Block Value!). *(Defensive Wrist alt: Forever's `+9 Defense [8214]`.)* |
| **Head / Legs** | `Greathelm of Glory` (`70`) / `Handcrafted Mastersmith` (`60`) | `HP +100` (`[1503]`) ×2 | `HP [1503]` / `Wild Leather [8719]` (safe) OR **`+8 Str [1506]` / `+1% All Haste [2543]`** (`#1` parses) | `[1503]` is rock-solid for solo-tanking; swap to `+8 Str [1506]` or `+1% All Haste [2543]` when chasing `99–100` speed parses (and hunt `Mortal King Legguards [278486]` for Legs!). |
| **Chest / Back** | `Breastplate of Glory` / `Howler's Furs` | `Wild Leather (+4 Def/+10 Sta)` / `+5 Agi [7667]` | `Wild Leather [8719]` or `+4 Stats [1891]` / **`+5 Agi [7667]`** | **Already BiS-enchanted.** (`Breastplate of Glory` is uncontested Phase 1 BiS chest!) |
| **Trinket 1 & 2** | `Royal Seal` (`62`) + `Insignia` (`1`) → `ACA` (`65`) | — | **`ACA [272437]` (`86.1%`)** + **`Royal Seal [18466]` (`51.1%`)** / **`Wyrmthalak [22321]` (`23.9%`)** / **`Chained Essence [10455]` (`45%` Umbrinoth!)** | Banish `Greater Insignia` to your bags, keep `ACA` locked in Slot 1, use `Wyrmthalak` (or `DMC: Maelstrom`) on farm bosses, and swap `Chained Essence` on trash + `Umbrinoth`. |

### 3. Consumables & Explosives Calibration (1 Combat Potion in 80 Minutes!)
Your passive Flask/Elixir prep is elite — **now match it with active Forever combat consumables** (see [Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html)):
- **Flask Flexibility:** **`Flask of the Titans [sp=17626]` (`+1,200` HP)** is awesome for progression/solo-tanking safety. Once comfortable on farm, **`Flask of Natural Precision [item=274275, sp=1293742]`** (`+30` Stam + **`+2%` Expertise** inside Barrow Deeps & Hyjal!) is **Wowsims BiS** — cutting boss Dodge AND frontal Parry-Haste simultaneously!
- **Pre-Pot `5-Minute` Slaying Potions (`Cat 4`, `-1:45` Pre-Pull!):**
  - **`Potion of Demon Slaying [item=9224, sp=11406]` (`+180` AP vs. Demons for `5m` — tuned from Vanilla `265`):** Pre-pot `-1:45` before **`F37 Torment`** (`Ravus` + `Darlissa` are both Demons!) and **`Umbrinoth`** (refresh at `5:00`), so `+180` AP runs all fight **AND** your `2m` potion CD is ALREADY back up for `Mighty Rage Potion` in `<20%` Execute!
  - **`Potion of Beast Slaying [item=250955, sp=1252559]` (`+180` AP vs. Beasts for `5m`):** Same `-1:45` pre-pot trick on **`F10 Khalith`** and **`F26 Chillhowl`** (both Beasts!).
- **`Greater Stoneshield Potion [sp=17540]` (`+2,000` Armor, `2m`) + `Mighty Rage Potion [sp=17528]` (`+45–75` Rage + `+60` Str, `20s`):** On non-Beast/Demon bosses (`Well`, `Amethrax`, `Tangleclaw`, `Del'lynar`, `Sonya`), pre-pot `Greater Stoneshield` at `-1.5s`, then pop **`Mighty Rage Potion`** as you swap stances at `<20%` HP! Stop saving your lone Stoneshield for `3:59.52` on Boss 8!
- **Free Stackables You Left in Town:**
  - **`Dragonbreath Chili [item=12217, sp=15852 / sp=15851]`:** **Stacks ON TOP of stat `Well Fed`** (`sp=1248422` `+20` Str or `sp=1248406` `+20` Stam — never confuse with `Well Fed XP Boost [sp=1243969]`!). Even post-nerf (`SPCoef = 0`, `10s` ICD), its `10 yd` frontal Fire cone is free damage on every stacked/cleave pull (`~10 DPS` on multi-target bosses).
  - **`R.O.I.D.S. [item=8410, sp=10667]` (`+25` Str, `1h`) or `Lung Juice Cocktail [item=8411, sp=10668]` (`+25` Stam, `1h`):** Stacks on top of `Juju Power`, Flasks, and all Elixirs!
  - **`Juju Might [item=12460, sp=16329]` (`+40` AP)** > `Winterfall Firewater` (`+35` AP), plus **`Elixir of Minor Force [item=247755, sp=1245249]`** (`+1` flat phys dmg, `1h`).
- **Explosives (`Cat 24`, `60s` CD — Separate From Potions!):** Engineers pop off-GCD **`Goblin Sapper Charge [item=10646, sp=13241]`** (`+15–28 DPS` + snap AoE threat). **Not an Engineer?** Carry **`SAF-T Clever Dynamite [item=260814, sp=1269282]`** (`340–460` Fire AoE, **zero Engineering required**, boss-safe — unlike stun grenades `Thorium Grenade`/`Dark Iron Bomb`, which deal **`0` damage** to stun-immune raid bosses under `EV-0088`!). Throw `1.0s` dynamite strictly right after a melee swing when HP is safe.

---

## 8. `#1` Prot Warrior Benchmark & 1-Tank Speed-Clear Meta Assessment

### Side-by-Side: Dingyy Il vs. Eg Bert vs. `#1` Solo-Tank Prot Warrior vs. `#1` Speed Guild `<Progress>` (`49:44` to Sonya / `1:04:00` `9/9`)

| Boss | Dingyy Il (DPS / DTPS) | Eg Bert (DPS / DTPS) | What Our 2-Tank Comp Did | `#1` Prot War (Solo-Tank Strategy) | `<Progress>` (`49:44` — Solo Tank `Visp Druid` + `7 DPS`) |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **F4 Well** | `851.2` / `682.8` | `412.0` / `274.0` | Dingyy tanked boss (`52` swings); Eg Bert chased `Corrupted Tears` (`83` add swings). | `Tj Swedog` (`1,029.9`, `1:50`): Solo-tanks Boss + Tears stacked (`Cleave` + `Sapper` + `Thorium Spike`). | Solo-tanked Boss + Tears (`7` DPS melt boss in `1:59`). |
| **F10 Khalith** | **`180.5`** / `67.7` | `297.2` / `483.7` | Eg Bert solo-tanked Arrax; Dingyy hit 0-melee Khalith in Zerk w/ shield (`9` deaths, `3:46`). | `Tj Swedog` (`889.4`, `1:44` — **`#1` Tank Spec!**): **Solo-tanks Arrax stacked on Khalith** (`33` Cleaves = `300.4 DPS`). | `1:53` kill (`0` deaths, only `1` `Coiled Gallows` cast!). |
| **F18 Amethrax** | `395.3` / `253.4` | `288.7` / `238.1` | Tank-swapped (`26` swings Dingyy, `19` Eg Bert), starving both tanks of Rage/Blocks. | `세홍 세홍` (`709.4`, `1:49`): Solo-tanks + weaves Zerk for `12` `Executes` (`25.1k` dmg!). | `1:49` solo-tank kill with `7` DPS. |
| **F21 Tangleclaw** | `491.5` / `686.0` | `436.5` / `164.6` | Dingyy tanked boss (`75` swings); Eg Bert tanked `Raging Rumblers` (`196` tiny `103`-dmg swings). | `Gillas Vibes` (`1,053.2`, `1:24`): **Solo-tanks Boss + Rumblers + pops `Retaliation` (`8,129` dmg / `96.3 DPS`)**! | `1:30` solo-tank Boss + Rumblers AoE burn. |
| **F26 Chillhowl** | `247.2` / `290.4` | `171.9` / `299.5` | Chain-pulled `0.25s` after F25 with `Deepscar Seer` alive (`Seer` buffed Chillhowl ×5!) + split tanked (`38` vs `38`). | `Gillas Vibes` (`812.4`, `1:15`): Clean pull, solo-tanks (`71.4%` SB), `6` `Executes` (`14.1k`). | `1:18` clean kill (`0` `Deepscar Seers`, `1` tank took all `7` `Rime Slams`). |
| **F34 Del'lynar** | `272.3` / `209.4` | `194.5` / `154.5` | Split `65` total boss swings across 2 tanks (`44` Dingyy, `21` Eg Bert) — only `209` + `154` DTPS! | `Shunar Exiled` (`488.3`) / `Baldur Tank` (`466.6`, `2:46`): Solo-tanks + `30.4%` Zerk weave for `10` `Executes` (`10.4k`). | `1:54` kill (skipped Wall #2! Solo-tanked all `53` swings & all `3` `Arcane Orbs`). |
| **F37 Torment** | **`311.6`** / `385.2` | `371.9` / `375.1` | **Split-tanked `Ravus` (`Dingyy`) outside `30 yd` `Windfury Totem` range (`1` WF proc!) & `0` Cleaves!** | `Dowser War` (`1,005.4`, `1:51` — **`#1` Tank Spec, exact same MH/shield/`3/16/32`!**): **Solo-tanks Ravus + Darlissa STACKED** (`50` Cleaves `43.9k` + `Retaliation` `7.9k`)! | `1:35` stacked 2-boss cleave burn (`1` tank + `7` DPS, routed 6th!). |
| **F41 Sonya** | `251.2` / `325.4` | `196.2` / `326.5` | Split `66` boss swings (`40` Dingyy, `26` Eg Bert) + `Avatar of Vengeance`. | `Tj Swedog` (`485.7`, `3:28`): Solo-tanks (`60.0%` SB, `27.8%` `Reckless Swings`). | `3:43` kill (solo-tanked all `53` Sonya swings + `6` `Forceful Kicks` w/ `Grounding Totem` + `Avatar`). |

### Strategic Verdict: Should Dingyy Il Solo-Tank Barrow Deeps (`9/9`)?
**YES.** Every single Top-10 Barrow Deeps speed clear (`10/10`) runs **`1 Tank / 2 Healers / 7 DPS` through Sonya Darkhallow**, then flexes a hybrid DPS into a **3rd Healer (`1T / 3H / 6D`) for Boss 9 `Umbrinoth`** (see [Barrow Deeps Boss Meta](../../wiki/bosses/barrow-deeps.html)). Your own log proves why 2-tanking hurts *both* tanks AND safety:
1. **Bosses 1–8 melee damage is tuned for ONE tank:** Combined tank DTPS on single-boss fights was only `491` (`Amethrax`), `590` (`Chillhowl`), `364` (`Del'lynar`), and `652` (`Sonya`). Your two healers posted `50–58%` overhealing on Amethrax and comfortably kept you upright at `683 DTPS` alone on F4 Well.
2. **Splitting swings actively nerfs a `3/16/32` Protection Warrior:** Your Rage (`Shield Spec` + `Master of Defense`), `Revenge` procs, `Enrage` uptime, `Thorium Shield Spike`, `Cleave`, and `Retaliation` all scale **upward** when you take 100% of the swings.
3. **Optimal Roster Move:**
   - **Option A (Top-10 Speed Meta — `1T / 2H / 7D` → `1T / 3H / 6D` Umbrinoth):** **Dingyy Il solo-tanks all 9 bosses** (with `7–9 CPM` `Shield Block` + pre-pot `Greater Stoneshield`), while **`Eg Bert` flexes Retribution DPS on Bosses 1–8 and Holy Paladin (3rd Healer + `+60` `Fire Resistance Aura`!) on `Umbrinoth`**! Adding a 7th DPS slashes boss timers by `15–25%` — automatically deleting the `2:20+` `Coiled Gallows` wipe cascade on Khalith and the 2nd `Inexorable Advance` immunity wall on Del'lynar!
   - **Option B (If Both Stay Tank-Specced):** (1) **Stack `Khalith + Arrax` (F10) and `Ravus + Darlissa` (F37) inside `Windfury Totem`'s `30 yd` radius** so melee and tanks cleave; (2) On 1-target bosses (`F10`, `F18`, `F26`, `F34`), the off-tank **must swap to Dual-Wield / 2H DPS weapons** — never swing 1H + Shield in Berserker Stance taking `0` hits!

---

## 9. 10 Ultra-Specific, Wiki-Calibrated Coaching Tips ("Things Dingyy Won't Spot Without `0.01s` Receipts")

### Tip 1: Kill the `608`-Cast `Sunder Armor` Habit (`11–18 CPM` → `5–7 CPM`) — `Sunder` Deals `0` Damage (`Split` Is Your Axe!), Respect the `1.5s` `Shield Slam` Delay Check, and Triple `Shield Block`
- **The Math:** You cast **`249` boss Sunders (`17.9 CPM` on F37, `14.6 CPM` on F21, `13.2 CPM` on F18)** and **`359` trash Sunders (`12.3 CPM`) = `608` Sunders total**. `#1` Prot Warriors (`Tj Swedog`, `Gillas Vibes`, `Dowser War`) hold `96%–98%` Sunder uptime with **`4.3–7.9 CPM`** (`7` casts on Tangleclaw vs. your `36`; `14` on Torment vs. your `40`; `21` on Sonya vs. your `44`).
- **Wiki Truth:** Classic+ Forever has **no `Devastate`** and **`Sunder Armor [sp=11597]` deals `0` damage** (`Split [sp=1308463]` is **`Amalgamation Splitter`'s weapon proc**, not Sunder!). Cutting `120+` redundant boss Sunders refunds **`~1,080+` Rage and `180 seconds` of GCDs**, stops violating the `wowsims/forever` APL **`Delay Check`** (`never cast Sunder/Rend filler when Shield Slam CD < 1.5s`), lets you **triple `Shield Block`** (`2.5` → `7.5+ CPM`, erasing `6` boss crits and `25` crushes), and **doubles `Revenge`** (`3.2` → `7.5+ CPM`, your highest DPR/TPR ability at `2` Rage!).

### Tip 2: Stop Leaving Your `99`-Parse `<20%` `Execute` Weave in the Locker on **4 of 8 Bosses** (`F18`, `F26`, `F34`, `F37`) — Worth `+120` to `+230 DPS` Per Fight!
- **The Receipts:** You already proved you know how to do this at a `99`-parse level on **F4 Well** (`8` Executes = **`18,146` dmg / `142.0 DPS`**). Yet on **F18 Amethrax (`0`), F26 Chillhowl (`0`), F34 Del'lynar (`0`), and F37 Torment (`0`)**, you stayed glued to `99.4%–100%` Defensive Stance straight through `<20%`!
- **Benchmark Proof:** On those exact 4 bosses, `#1 세홍 세홍` pulled **`25,123` dmg (`229.4 DPS`)** from `12` Executes on Amethrax; `#1 Gillas Vibes` pulled **`14,117` (`186.2 DPS`)** from `6` Executes on Chillhowl; `#1 Baldur Tank` pulled **`10,419` (`62.5 DPS`)** from `10` Executes on Del'lynar; and `#1 Dowser War` pulled **`9,299` (`83.3 DPS`)** from `4` Executes on Torment.
- **How to Do It Safely Every Boss:** On Forever, **`Shield Wall [sp=871]` is a decoupled `4m` CD** (`2/2 Imp. Shield Wall`) — save it (or `Last Stand` / fresh `Greater Stoneshield`) for `18–20%`, swap to **`Battle Stance [sp=2457]`** (`10%` less damage taken than Berserker when `Recklessness` is on CD!) or **`Berserker Stance [sp=2458]`** (when `Recklessness` is up), drink **`Mighty Rage Potion [sp=17528]`**, and slam `Execute`! *(Don't swap stances while sitting on `>40` Rage — dump Rage first since baseline `Tactical Mastery` retains `10` Rage.)*

### Tip 3: Either Press `Reckless Swings [sp=1329555]` on Its `15s` CD (`2.5–3.5 CPM`) or Refund the Point — `2` Casts in `52` Minutes Wastes the `#1` Meta Build!
- **The Log Proof:** Your `3/16/32` tree (`33.9%` `#1` meta in Barrow Deeps) spends its 16th Fury point specifically for Forever's custom **`Reckless Swings 1/1`** (`cast [sp=1329555]`, `buff [sp=1337215]`, `15s` CD: next `4` MH swings/HS/Cleave grant `+5` Rage each = **`+20` total Rage**). Across `51:55` of combat (`8` bosses + `34` trash pulls), you pressed it **twice** (`1` on F21 for `4.34%` uptime, `1` on F41 for `4.86%`, `0` on trash).
- **`#1` Benchmark:** `#1 Tj Swedog` pressed it **`7` times on Sonya (`28.8%` uptime)** and **`3` times on Khalith (`23.0%`)**; `#1 Gillas Vibes` pressed it **`3` times on Chillhowl (`27.1%`)** and **`10` times on The Wild King**. Put it on a prime keybind next to `Shield Slam` and press it on cooldown whenever HP is stable — otherwise `4/15/32` (`Deflection 4/5`) strictly outperforms an unpressed talent!

### Tip 4: Keybind `Damage Sigmoid [sp=1291097]` (`Adaptive Combat Assistant`) — `450` Off-GCD Absorb With ZERO Rage Starvation (And Never Zone In With a PvP Insignia Again!)
- **`86.1%` (`155/180`) of Top-20 Barrow Deeps Prot Warriors** lock **`Adaptive Combat Assistant [item=272437]`** into Slot 1 from Pull #1 — yet you wore an **`ilvl 1` `Greater Insignia`** through `F1–F10`, and once you finally equipped `ACA` on `F14`, you pressed **`Damage Sigmoid`** **once in the next 68 minutes** (`F21`, absorbing `450` + dealing `95` AoE Nature `Sigmoid Revenge`)!
- **Why Tanks Love It on Forever:** `Damage Sigmoid` is an off-GCD **`450` all-school damage absorb** (`15s` duration, `5m` CD), and because Forever computes damage-taken Rage **before absorbs**, it gives you `450` free effective HP + AoE threat with **zero Rage penalty**. On **`F27`**, pressing `Damage Sigmoid` + `Shield Block #2` at `0:08.43` turns a `140`-overkill death into a clean walk-away with `500+` HP to spare!

### Tip 5: Forever Combat-Log Gem — `Shield Block` Blocks Ranged `Shoot [sp=1300398]`, `Glaive [sp=1300342]`, & `Poisoned Knife` (While Hardcast Grenades Set Defenses to `0%`!)
- Most Warriors assume `Shield Block` only works on melee swings. Your own **`F27` log** (`0:04.38` & `0:06.75`) proves Classic+ Forever rolls physical ranged attacks against your frontal Block table: `Vor'danaar Sentry`'s `Shoot` (`383` dmg, `953` mitigated vs `~498` normal) and `Huntress`'s `Glaive` (`457` dmg, `1,079` mitigated vs `~574` normal) BOTH consumed `Shield Block`, mitigated damage, **triggered `Shield Specialization [sp=1310318]` (`+5` Rage)**, AND opened `Revenge` — just like your `4` blocked `Poisoned Knife [sp=1300347]` hits on trash!
- **Counter-Warning (`warrior-protection.md` §7.8):** Never channel a `1.0s` cast-bar grenade (`Thorium`/`Iron Grenade`) below `60%` HP on Vor'danaar or heavy melee packs — **hardcasting disables Dodge, Parry, and Block (`0%`)** for the full `1.0s` cast! Stick to off-GCD `Shield Block`, `Goblin Sapper Charge`, `Damage Sigmoid`, and instant `TC`/`Demo`.

### Tip 6: Swap `+9 Stamina` → `Thorium Shield Spike [ench=1704]` (`100%` of `#1` Logs), Enchant Your Naked Shoulders, and Audit Your Boots (`+8% Speed [8737]`!)
- **`100%` (`8/8`) of `#1` Protection Warrior parses and `wowsims/forever` BiS** enchant shields with **`Thorium Shield Spike [item=12645, ench=1704]`**, never `+9 Stamina`. Paired with `7–10 CPM` `Shield Block`, it adds `20–47` reactive hits per boss (`515–1,330` free damage, and up to `1,649` / `19.6 DPS` on multi-add fights like Tangleclaw via `sp=16624` / `sp=1308777`!) plus thousands of damage across `189+` trash blocks.
- In the same trip to town: enchant your bare **`Thundercrest Pauldrons`** (`+5` Res), upgrade Gloves `+10 Agi` → **`+15 Strength [ench=2563]`**, Wrist `+9 Stam` → **`+9 Strength [1885]`**, Neck `+5 Agi` → **`+5 Strength [856]`**, and **double-check `Sabatons of Glory` has Forever's `+8% Speed [ench=8737]`** (sold by Beneris), NOT Vanilla's `Minor Speed [911]` which was nerfed to `+4%`!

### Tip 7: Decoupled `15-Minute` `Retaliation [sp=20230]` Sat Idle for `80` Minutes (`0` Casts) — Pre-Pop It on `Well`, `Tangleclaw` (`+96 DPS`), and `Torment` (`+71 DPS`)!
- On Classic+ Forever, **`Retaliation [sp=20230]`** is on an **independent `15-minute` cooldown** — it no longer shares a cooldown with `Shield Wall` (`4m`) or `Recklessness` (`30m`)! That means across an `80-minute` raid you didn't miss 2 uses, you left **`4–5` entire `Retaliation` windows** sitting unused!
- **Copy the `wowsims/forever` APL Pre-Pull (`-4.0s Battle Stance → -1.5s Retaliation → -1.0s Defensive Stance`):**
  - **`#1 Gillas Vibes` on F21 Elder Tangleclaw:** `19` `Retaliation [sp=20240]` counter-attacks against boss + `Raging Rumblers` = **`8,129` damage (`+96.3 DPS`)**!
  - **`#1 Dowser War` on F37 Torment of the Sayaad:** `12` counter-attacks (`75%` crit!) against stacked `Ravus + Darlissa` = **`7,875` damage (`+70.5 DPS`)**! With a `15m` CD, you can easily fire it on **`F4 Well`, `F21 Tangleclaw`, `F37 Torment`, AND `Umbrinoth`** in the same run!

### Tip 8: Unlock Forever's Critting `Rend [sp=11574]` & Know the Exact `3/16/32` (`33.9%`) vs. `1/18/32` (`7`-Rage Execute!) Trade-Off
- In 2004 Vanilla, `Rend` is a dead button. **On Classic+ Forever, `Rend R7 [sp=11574]` scales with AP AND its ticks critically strike (`26.5%–34.8%` tick crit on `#1` logs!)**: `#1 Gillas Vibes` got `2,035` damage (`26.8 DPS`, `91.9%` uptime) on Chillhowl, and the `wowsims/forever` APL maintains `Rend` whenever threat is secure and `Shield Slam` CD `>=1.5s` (`Delay Check`).
- **Talent Tuning Option:** Your **`3/16/32`** (`33.9%` Barrow Top-20) is the best all-around solo-tank spec once you actually press `Reckless Swings`. If you start chasing Rank `#1` speed parses once solo-tanking feels effortless, **`1/18/32`** (`20.0%` Barrow Top-20, winning `9/22` `#1` boss ranks!) adds `Improved Rend 1/3` + **`Improved Execute 2/2`** — cutting `Execute` all the way down to **`7` Rage** (`15 - 3 Focused Rage - 5 Imp. Execute`)! Just note `1/18/32` trims `Deflection`/`Anticipation`, making `60%+` `Shield Block` uptime non-negotiable.

### Tip 9: Stack `Ravus + Darlissa` Inside `Windfury Totem`'s `30-Yard` Radius on `F37 Torment` — Plus Pre-Pot `5m` `Demon`/`Beast Slaying` (`+180` AP), `Chili`, & `SAF-T Clever Dynamite`!
- On every normal boss, `Windfury Totem [sp=10610]` (`30 yd` raid-wide!) fed you **`15–31` extra strikes (`4,486` to `11,901` damage = `8.6%–14.1%` of your DPS)**. Pulling `Ravus` away from `Darlissa` and `Mass Totems`'s totem camp collapsed your WF procs to **`1` hit (`182` damage, `0.44%`)** and **`0` `Cleaves`** — turning Protection Warrior's `#1` tank boss (`845.0` med / `1,005.4` `#1`) into a `59` parse!
- Stack both Demons right inside `Windfury Totem`, **pre-pot `Potion of Demon Slaying [item=9224, sp=11406]` (`+180` AP for `5m`) at `-1:45`** (so `Mighty Rage Potion` is STILL off CD for `<20%` Execute!), do the same `-1:45` pre-pot with **`Potion of Beast Slaying [item=250955, sp=1252559]` (`+180` AP for `5m`)** on **Khalith & Chillhowl**, keep **`Dragonbreath Chili`** + **`R.O.I.D.S.`** rolling, throw **`Goblin Sapper Charge` / `SAF-T Clever Dynamite`** (zero Engineering needed!), and swap your `34` `Heroic Strikes` + `26` redundant `Sunders` on Torment into **`50` `Cleaves`** like `#1 Dowser War`!

### Tip 10: Clean Up the `0.25s` `Deepscar Seer` Chain-Pull on `Chillhowl`, & Pack `Chained Essence of Eranikus` (`45%` Meta!) for Next Reset's `9/9` `Umbrinoth` Push
- Your `66` parse (`247.2 DPS`) on **F26 Chillhowl** wasn't bad tanking — `F25` ended at `2525.59s` and `F26` started **`0.25s` later (`2525.84s`)** with `Deepscar Seer` still alive! Your raid poured **`149,293` damage (`21.94%`, stripped to `0` by WCL)** into the Seer while you burned `0:17–0:40` on `Taunt` ×2 / `Mocking Blow` / `Shield Bash` / `Shield Slam` dispel (`0:18.98` `Regrowth`) — AND the surviving Seer still cast **`Fury of the Deep Scar [sp=1300595]` directly onto Chillhowl 5 times (`0:18.81+`)**! Kill `Deepscar Seer` `100%` dead before pulling Chillhowl, and pause 10 seconds after Chillhowl so healers aren't mid-res when you enter `F27`.
- **Preview for Boss 9 `Umbrinoth` (`7:31–8:02` Solo-Tank Demon Wall):** When we push `9/9` next reset, swap your Slot 2 trinket to **`Chained Essence of Eranikus [item=10455]`** (`45%` Top-20 Prot Warrior adoption on Umbrinoth for Portal 1 `Fel Imps` & Portal 3 `Felhunters`!), bring **`Greater Fire Protection Potions`** (`-2:00` pre-pot!) + **`Juju Ember`** + **`2× Potion of Demon Slaying`** (`-1:45` & `5:00`), rotate your **`4m` `Shield Wall` (`2` uses)** and **`3m` `Last Stand` (`2–3` uses)** cleanly through Portal 4's `6:25` burn, and lock `60%+` `Shield Block` + `Demo` + `TC`!

---

## 10. Pre-Next-Raid Quick Checklist for Dingyy Il
1. **Town Fixes Before Pull 1:** Enchant naked `Thundercrest Pauldrons` (`+5` Res), replace `+9 Stam` on `The Immovable Object` with **`Thorium Shield Spike [1704]`**, verify `Sabatons of Glory` has **`+8% Speed [8737]`** (not nerfed `+4% Minor Speed [911]`), upgrade Gloves → **`+15 Str [2563]`** + Neck/Wrist → `+5/+9 Str`, and keep **`Adaptive Combat Assistant [272437]`** equipped from Pull 1 (leave `Greater Insignia` in bags; keep `Chained Essence of Eranikus` ready for big trash + `Umbrinoth`, and farm `Heart of Wyrmthalak` for farm bosses).
2. **Bag Consumables to Add:** `10× Mighty Rage Potion` (`<20%` Execute), `10× Greater Stoneshield Potion` (`-1.5s` pre-pot), `2× Potion of Beast Slaying` (Khalith/Chillhowl `-1:45` pre-pot), `3× Potion of Demon Slaying` (Torment + Umbrinoth), `2× Greater Fire Protection Potion` + `Juju Ember` (Umbrinoth), `10× Major Healing Potion` + Warlock `Major Healthstone` (trash saves), `20× Dragonbreath Chili`, `2× R.O.I.D.S.`, `Juju Might` + `Elixir of Minor Force`, and `Goblin Sapper Charges` / **`SAF-T Clever Dynamite`** (boss-safe, no Eng req!).
3. **In-Fight Habits (`wowsims/forever` APL Locked In):**
   - **Pre-pull every boss:** `-6s Bloodrage` → `-5s Battle Shout` (`3m` raid-wide!) → `-1.5s Retaliation` (`15m` decoupled CD!) + Pre-Pot → `-1s Def Stance` → **`0.0s` off-GCD `Shield Block`**.
   - **Hold `Shield Block` at `7+ CPM` (`60%+` uptime)** on bosses & Vor'danaar ranged trash → kills crits/crushes and doubles `Revenge`.
   - **Cap `Sunder Armor` at `5–7 CPM`** (`0` dmg! Never clip `Shield Slam`'s `<1.5s` Delay Check), open with **`TC` (`30s`) + `Demo Shout` (`45s`)** in the first 4 GCDs, weave critting **`Rend`**, press **`Reckless Swings` (`15s` CD)** + **`Damage Sigmoid` (`450` absorb, `0` Rage loss)** every fight, and **stance-weave `<20%` `Execute` on all 8 bosses**!