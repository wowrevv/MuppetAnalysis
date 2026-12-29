# Eg Bert — Protection Paladin Raid Performance & #1 Benchmark Review
**Report:** `GDajkbXBRAv4wfgd` (`forever.warcraftlogs.com` — Classic+ Forever) | **Zone:** The Barrow Deeps (10-Man, Zone 3003 — 8/9 Bosses Cleared, Umbrinoth Skipped)  
**Player:** `Eg Bert` (Source ID `7`) | **Class / Spec:** Protection Paladin (`0 / 35 / 16`) | **Item Level:** `61`  
**Co-Tank:** `Dingyy Il` (Source ID `8`, Protection Warrior, `3 / 16 / 32`) | **Raid Clear Time (Boss 1 Pull → Sonya Kill):** `1:12:13` (`22:42` boss combat, `29:13` trash combat across 34 pulls)

---

## 1. Executive Scorecard: Bosses, Trash & Tanking Split vs. `Dingyy Il`

Across all 8 boss kills, Eg Bert posted a **76 overall boss DPS parse (`282.4 DPS`, `384,743` total damage, `27.3 CPM`)** and split raid boss damage taken almost evenly with Protection Warrior co-tank `Dingyy Il` (`412,744` [`21.95%` of raid, `55.64%` mitigated] vs. `409,617` [`21.78%` of raid, `53.31%` mitigated]). Across all 34 trash pulls (`29:13` combat), Eg Bert added **`589,481` damage (`336.5 DPS`, `8.40%` of raid)** while absorbing **`444,274` damage (`29.20%` of raid, `62.81%` mitigated, `1,067` melee swings tanked)**.

However, looking beneath total damage taken reveals the central structural truth of this log: **on 6 of the 8 bosses, Eg Bert barely tanked the boss at all.** He either tanked weak add waves (`F4 Well`, `F21 Tangleclaw`) while `Dingyy Il` solo-tanked 100% of boss swings, or split a single-boss encounter (`F18 Amethrax`, `F26 Chillhowl`, `F34 Del'lynar`, `F41 Sonya`) where he took an average of **1 boss melee swing every 8.2 seconds** (`89` boss melee swings across `12m 06s` combined). Only **F10 Khalith (`Broodweaver Arrax`)** and **F37 Torment of the Sayaad (`Darlissa`)** featured true, sustained two-tank boss melee workloads — and on F10, a mana/mitigation collapse in the final 40 seconds killed Eg Bert at `3:21.93` and triggered 4 cascading raid deaths.

### Master Raid Scorecard (All 8 Bosses + Trash)

| Fight | Encounter (Kill Time) | Eg Bert DPS | WCL Parse | Active % (CPM) | Boss Melee Swings Taken (`Eg` vs `Dingyy`) | Add Melee Swings (`Eg` vs `Dingyy`) | Damage Taken Share (`Eg` vs `Dingyy`) | Eg Bert Actual Tanking Role | #1 Prot Pal Benchmark (Ratio) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| **F4** | **Well of Sorrow** (`2:08`) | `412.0` | **85** | `88.7%` (`33.4`) | **`0`** vs `52` (+`6` *Hydraulic Press*) | **`83`** vs `15` (*Corrupted Tear*) | `35.0k` (`28.6%`) vs `87.2k` (`71.4%`)* | Pure Add Off-Tank (0 boss swings) | `1,096.9` — *Holy Cheese* (**2.66x**) |
| **F10** | **Khalith** (`3:46`, *Died 3:21.9*) | `297.2` | **70** | `78.5%` (`27.6`) | **`102`** vs `0` (*Arrax* + `14` *Pierce*) | `0` vs `0` | `109.3k` (`87.7%`) vs `15.3k` (`12.3%`)* | Solo MT on *Broodweaver Arrax* | `814.9` — *Sir Yuh* (**2.74x**) |
| **F18** | **Amethrax** (`2:11`) | `288.7` | **91** | `94.2%` (`31.5`) | **`19`** vs `26` (+`3` vs `2` *Breaker*) | `0` vs `0` | `31.3k` (`48.5%`) vs `33.3k` (`51.5%`)* | Tank-Swap OT (`8.7` swings/min) | `638.4` — *Sir Yuh* (**2.21x**) |
| **F21** | **Elder Tangleclaw** (`2:28`) | `436.5` | **74** | `92.5%` (`29.6`) | **`0`** vs `73` | **`196`** vs `2` (*Raging Rumbler*) | `24.4k` (`31.6%`) vs `52.8k` (`68.4%`)* | Pure Add Off-Tank (0 boss swings) | `1,502.0` — *Golgamesh* (**3.44x**) |
| **F26** | **Chillhowl** (`2:44`) | `171.9` | **34** | `88.7%` (`26.8`) | **`23`** vs `24` (+`8` vs `4` *Rime Slam*) | **`15`** vs `14` (*Deepscar Seer*) | `49.0k` (`50.8%`) vs `47.5k` (`49.2%`)* | Split Tank (`8.4` boss swings/min) | `712.3` — *Sir Yuh* (**4.14x**) |
| **F34** | **Del'lynar Songwood** (`2:39`) | `194.5` | **86** | `75.5%` (`21.4`) | **`21`** vs `44` | `0` vs `0` | `24.7k` (`42.5%`) vs `33.4k` (`57.5%`)* | Tank-Swap OT (`7.9` swings/min) | `490.4` — *Flexi Pala* (**2.52x**) |
| **F37** | **Torment of Sayaad** (`2:14`) | `371.9` | **91** | `95.2%` (`33.2`) | **`63`** (*Darlissa*) vs `55` (*Ravus*) | `0` vs `0` | `50.3k` (`49.3%`) vs `51.6k` (`50.7%`)* | Dedicated *Darlissa* Tank (`9` *Ravish*) | `998.8` — *Sir Yuh* (**2.69x**) |
| **F41** | **Sonya Darkhallow** (`4:32`) | `196.2` | **82** | `84.6%` (`21.6`) | **`26`** vs `40` (+`5` vs `4` *Shadow Strike*) | **`9`** vs `9` (*Avatar of Vengeance*) | `88.8k` (`50.1%`) vs `88.6k` (`49.9%`)* | Tank-Swap OT (`5.7` boss swings/min) | `409.9` — *Sir Yuh* (**2.09x**) |
| **ALL** | **All Bosses (`22:42`)** | **`282.4`** | **76** | `86.1%` (`27.3`) | **`254`** vs **`314`** boss swings | **`303`** vs **`40`** add swings | `412.7k` (`21.95%` raid) vs `409.6k` (`21.78%`) | 2 active MT fights, 6 OT/add fights | Top-10 clears run **1 Tank** |
| **TRASH** | **34 Trash Pulls (`29:13`)** | **`336.5`** | — | `90.0%` (`26.0`) | **`1,067`** melee swings (`667` hits, `370` blk) | `0` crushes, `3` crits (`0.45%`) | `444.3k` (`29.20%` raid) vs `545.2k` (`35.83%`) | Co-Tank (`15` HoJs, **only `1` Cleanse**) | `Dingyy Il`: `375.2 DPS` (`42.1 CPM`) |

*\*Per-boss tank share % compares Eg Bert vs. Dingyy Il combined tank damage taken; All Bosses / All Trash rows show % of total 10-man raid damage taken.*

---

## 2. What Eg Bert Does Well

1. **Carrying Early-Fight Raid Dispels While Main-Tanking `Broodweaver Arrax` (F10 Khalith):**
   - Between `0:23.13` and `2:38.72` on F10, Eg Bert cast **`Cleanse` 19 times (`18.27%` of all his casts, `5.0 CPM`)**, stripping `Ruinous Blight [sp=1292328]` off `Maes Tro` (5x), `Mega Pìnt` (5x), `Dis Enchanting` (4x), `Vro Vro` (3x), and `Jet Lagg` (2x) — all while solo-tanking 100% of `Broodweaver Arrax`'s melee and `Dreadful Pierce` hits. After Ret Paladin `Claude Pal` stopped cleansing entirely at `0:27.87` (4 casts total), Eg Bert and Resto Druid `Jet Lagg` (`14` `Abolish Poison`s) single-handedly kept the raid alive for over two minutes.
2. **Clutch Defensive & Crowd-Control Reactions on F34 Del'lynar and F37 Torment of the Sayaad:**
   - **F34 Del'lynar Songwood (86 parse):** Placed `Blessing of Sacrifice [sp=20729]` on Holy Priest `Maes Tro` to smooth incoming burst, and immediately after `Maes Tro` died at `1:51.90`, pressed `Divine Shield [sp=1020]` at **`1:52.35`** to immune **5 consecutive `Arcane Orb` hits** (`Misses[Immune:5]`) while solo healer `Jet Lagg` stabilized the raid.
   - **F37 Torment of the Sayaad (91 parse — tied for his highest parse):** Stunned mind-controlled Enhancement Shaman `Mass Totems` with `Hammer of Justice [sp=10308]` at **`0:27.82`**, and wove **5 `Exorcism [sp=10314]` casts (`4,621` dmg, `9.28%` of his output)** plus `Holy Wrath [sp=10318]` (`652` dmg) into demon boss `Darlissa` without dropping tanking control. Across the 34 trash pulls, he also contributed **15 `Hammer of Justice` stuns (`71.9s` of stun uptime)**.
3. **Disciplined `Holy Strike` → `Shieldsworn` / `Iron Creed` Uptime & `Swift Judgement` Usage:**
   - On Forever Classic+, every `Holy Strike [sp=10333]` (6s cooldown) triggers 6-second defensive buffs `Shieldsworn [sp=1328551]` and `Iron Creed [sp=1311033]`. On active uptime fights, Eg Bert maintained **`89.50%`** `Shieldsworn` uptime on F4 Well (`20` casts), **`85.21%`** on F37 Sayaad (`19` casts), **`84.13%`** on F18 Amethrax (`19` casts), and **`81.00%`** on F21 Tangleclaw (`20` casts). He also pressed his 1-minute Protection talent `Swift Judgement [sp=1310994]` on cooldown across F18 (`0:04.21`, `1:04.21`), F21 (`0:15.32`, `1:17.64`, `2:17.64`), F26 (`0:10.69`, `1:11.66`, `2:13.23`), F34 (`0:23.57`, `1:25.23`, `2:26.31`), and F41 (`0:18.14`, `1:24.12`, `2:24.41`, `3:24.40`).
4. **Thorough Baseline Pre-Raid Consumable & Engineering Prep:**
   - Maintained **100% uptime** on `Flask of the Titans [sp=17626]`, `Elixir of the Phalanx [sp=1250920]`, `Greater Arcane Elixir [sp=17539]`, `Elixir of the Mongoose [sp=17538]`, `Gift of Arthas [sp=11371]` (keeping the `+8` physical-damage-taken debuff `sp=11374` at **`92.6%–99.6%` uptime** on 7 of 8 bosses!), `Rumsey Rum Black Label` (F4–F37), `Wizard Oil`, `Dragonbreath Chili`, `Superior Spellblasting Potion [sp=1251931]` on F10/F21/F37, and threw **33 `Solid Dynamite`s** (`15` on bosses, `18` on trash for `20,774` trash AoE damage) + `1` `Goblin Sapper Charge` + `3` `Smokey's Lighter` casts.

---

## 3. Forensic Deep Dives

### A. Khalith the Dreadspinner (F10) — Exact Death Reconstruction (`3:21.93`) & Wipe Cascade

Eg Bert's death at **`3:21.93`** on F10 was the turning point that nearly wiped the raid: within 15.6 seconds of his death, untanked `Broodweaver Arrax` slaughtered `Dis Enchanting` (`3:25.54`, `4,874` melee one-shot), `Maes Tro` (`3:29.55`, `3,384` + `77` melee), and `Jet Lagg` (`3:37.50`, `2,419` + `2,418` + `1,881` melee) before `Syntak Arrow` and `Dingyy Il` barely finished the kill at `3:46`.

#### Why Eg Bert Died: A 40-Second Mana & Mitigation Blackout (`2:39.54 → 3:21.93`)
1. **Self-Inflicted OOM (Zero Mana Sustain):** In the first `2:51` of F10, Eg Bert cast **16 full-rank `Consecration`s, 19 `Cleanse`s, 13 `Holy Shield`s, 23 `Holy Strike`s, 17 `Judgement`s, and 6 `Seal`s**, while judging `Seal of Wisdom` early at `0:08.08` and only sitting in **`Seal of Wisdom` himself for `5.4 seconds` (`2.39%` uptime)** all fight (`Seal of Righteousness` was active `66.75%`). Worse, he burned his potion cooldown at `0:15.71` on a **`Superior Spellblasting Potion`** and again at `2:56.73` on a **`Healing Potion` (`+2,091` HP)** — using **0 `Major Mana Potions`, 0 `Dark/Demonic Runes`, and locking himself out of `Greater Stoneshield Potion`**.
2. **Complete Rotational Freeze & Loss of `Holy Shield` + `Devotion Aura`:**
   - **`2:38.72`:** Last `Cleanse` cast (`-> Vro Vro`).
   - **`2:39.54`:** Last `Judgement` cast (`42.4s` before death).
   - **`2:42.07`:** Last `Holy Shield` cast (`39.9s` before death — **`Holy Shield` expired at `2:52.07`**, leaving him with **0% Holy Shield for the final `29.9 seconds`** against Arrax!).
   - **`2:51.57`:** Last `Consecration` cast (`30.4s` before death).
   - **`2:52.71 – 2:56.87`:** Four melee (`Vro Vro`, `Mega Pìnt`, `Mass Totems`, `Claude Pal`) die to `Coiled Gallows` + `Ruinous Blight`. At **`2:56.86`**, `Claude Pal`'s death strips **`Devotion Aura [sp=10293]` (`-735` Armor)** and `Greater Blessing of Might` off Eg Bert because the Ret Paladin was running `Devotion Aura` while the Prot Paladin was running `Retribution Aura`!
   - **`2:56.73`:** Eg Bert drinks a `Healing Potion` (`2,091` heal) — **his final action of the fight**. For the last **`25.20 seconds` (`2:56.73 → 3:21.93`)**, Eg Bert recorded **ZERO spell or cooldown casts**.
   - **`3:05.02`:** `Redoubt [sp=20128]` falls off. With neither `Holy Shield` nor `Redoubt` active, Eg Bert cannot push crushing blows off the table (he ate **11 Crushing Blows for `18,445` damage [`1,602–1,809` each]** on F10, including an unblocked **`1,809` hit at `3:15.06`**).

#### Tick-by-Tick Fatal Window (`3:15.06 → 3:21.93`)

| Timestamp | Source → Target | Ability / Event | Amount (Mitigated) | Eg Bert HP (`9,826` Max) | Missing Mitigation / Available Save |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `3:15.06` | `Broodweaver Arrax` → `Eg Bert` | **Melee** (Unblocked Crush) | `-1,809` (`1,370` mit) | `4,942 / 9,826` (`50.3%`) | No `Holy Shield` (down 23s), no `Devotion Aura` |
| `3:15.73–3:18.72` | `Jet Lagg` & `Maes Tro` → `Eg Bert` | HoTs + `Prayer of Mending` (`+946`) | `+2,624` total healed | `6,301 / 9,826` (`64.1%`) | `Arrax` begins `2.0s` **`Dreadful Pierce`** cast at **`3:17.76`** |
| `3:19.07` | `Broodweaver Arrax` → `Eg Bert` | **Melee** (Unblocked Hit) | `-1,223` (`2,000` mit) | `5,078 / 9,826` (`51.7%`) | `Renew` ticks `+429` at `3:19.64` → `5,189 HP` |
| `3:19.78` | `Broodweaver Arrax` → `Eg Bert` | **`Dreadful Pierce`** (`sp=1292327`) | **`-2,965`** (`4,850` mit) | **`2,224 / 9,826` (`22.6%`)** | Unblocked (`4/7` Pierces were blocked earlier when HS was up) |
| `3:21.03` | `Jet Lagg` → `Eg Bert` | `Regrowth` tick | `+341` | `2,247 / 9,826` (`22.9%`) | **`Lay on Hands` (0 mana cost!) AVAILABLE & NOT PRESSED** |
| `3:21.08` | `Broodweaver Arrax` → `Eg Bert` | **Melee** (Unblocked Hit) | **`-1,188`** (`1,945` mit) | **`1,059 / 9,826` (`10.8%`)** | `Arrax` casts `Ruinous Blight` at `3:21.41`; `Rejuv` `+404` at `3:21.72` → `1,145 HP` |
| `3:21.92` | `Broodweaver Arrax` → `Eg Bert` | **`Ruinous Blight`** (`sp=1292328`) | **`-1,145`** (`547` overkill) | **`0 / 9,826` — DEAD (`3:21.93`)** | Exact lethal hit; `Arrax` immediately kills 3 casters/healers (`3:25–3:37`) |

#### Why Cooldowns Weren't Used — The `Lay on Hands` Oversight
- `Templar's Bulwark [sp=1311015]` (`8.0s` buff, `6,808` healed across 5 hits) and `Defender's Grip Stabilizer` (`Stabilized [sp=1291105]`, `15.0s` buff) had already been spent earlier in the fight.
- **Crucially, `Forbearance [sp=25771]` (`50.0s` duration on Forever, triggered by `Templar's Bulwark`) had ALREADY EXPIRED prior to `3:03`** — it does not appear in `[ALL_PLAYER_EVENTS_LAST_20S]` nor in Eg Bert's `3:21.92` death aura removals.
- Even if Eg Bert was at **0 mana** at `3:19.78` when `Dreadful Pierce` dropped him to `22.6%` HP, **`Lay on Hands` costs 0 base mana (drains whatever mana remains, working at 0 mana)** and instantly heals for his full `9,826` max HP! Pressing `Lay on Hands` in the **2.14-second window between `3:19.78` and `3:21.92`** (or using a `/cast Divine Shield` + instant `/cancelaura Divine Shield` macro at `3:19.5` to immune `Dreadful Pierce` + clear stacks before Arrax took a step) would have saved his life and prevented 4 post-death raid casualties.

---

### B. Mid-Raid Gear Swap Audit (`F4 → F41`) & Fight-by-Fight Trinket Shuffle

Between F4 and F41, Eg Bert changed two slots (keeping `Sanctified Orb [id=20512, ilvl 52]` locked in Trinket 2 all raid):
- **Finger 2:** `Naglering (ilvl 59, id=11669)` → `Don Mauricio's Band of Domination (ilvl 63, id=22433)`
- **Trinket 1:** `Chained Essence of Eranikus (ilvl 60, id=10455)` → `Defender's Grip Stabilizer (ilvl 65, id=272440)`
- **Net Character-Sheet Delta (`F4 → F41`):** **`-17 Stamina` (`475 → 458`, ~`-206` raid-buffed HP)**, **`-64 Armor` (`7,597 → 7,533`)**, **`+14 Crit` (`0 → 14`, ~`+1.0%` crit)**; `Str (210)`, `Agi (116)`, `Int (209)`, `Spi (158)`, `Parry (12)`, `Block (11)` unchanged.

Tracking his active trinket casts across all 8 bosses reveals he actually **swapped trinkets back and forth mid-raid — and got zero active value on 4 of the 8 bosses**:

| Fight | Active Trinket Equipped / Cast | Active Result in Logs | Verdict on Swap & Usage |
| :--- | :--- | :--- | :--- |
| **F4 Well** | `Chained Essence of Eranikus` (`1` cast) | `2,030` AoE Nature/Poison dmg (`14` ticks on *Corrupted Tears*) | **Good** — AoE add fight with 0 boss swings taken. |
| **F10 Khalith** | Swapped to `Defender's Grip Stabilizer` (`1` cast) | `15.0s` `Stabilized` mitigation buff on *Arrax* | **Right trinket, wrong timing** — popped early; empty during final 40s collapse. |
| **F18 Amethrax** | **0 active trinket casts** | `0` dmg / `0s` `Stabilized` (`19` boss swings taken) | **Wasted trinket slot** — neither trinket pressed. |
| **F21 Tangleclaw** | **0 active trinket casts** | `0` dmg / `0s` `Stabilized` (`196` *Rumbler* swings, `0` boss swings) | **Major miss** — unpressed/unequipped `Chained Essence` cost ~`3,500–4,500` AoE dmg on 10+ adds! |
| **F26 Chillhowl** | Swapped **back** to `Chained Essence` (`1` cast) | **`0` damage ticks!** (`Cloud of Chained Essence [sp=12766]` missed/immune) | **0 value** — active cast produced zero `sp=1300240` ticks. |
| **F34 Del'lynar** | **0 active trinket casts** | `0` dmg / `0s` `Stabilized` (`21` boss swings taken) | **Wasted trinket slot** — neither trinket pressed. |
| **F37 Sayaad** | Swapped **back** to `Defender's Grip Stabilizer` (`1` cast) | `15.0s` `Stabilized` while tanking *Darlissa* (`63` swings + `9` *Ravish*) | **Good** — legitimate active mitigation window. |
| **F41 Sonya** | Kept `Defender's Grip Stabilizer` (`1` cast) | `15.0s` `Stabilized` (`5.51%` uptime) while taking only **`26` boss swings in `272s`** | **Backwards swap** — gave up `-17 Stam / -64 Armor` while running a pure tank cooldown trinket on a `5.7 swings/min` OT fight! |

**Contrast with Co-Tank & #1 Prot Paladins:** Co-tank `Dingyy Il` did the exact opposite on F41 — swapping *into* **`Adaptive Combat Assistant (ilvl 65, id=272437)`**, the exact Barrow Deeps DPS/threat trinket worn by **almost every #1–#5 Protection Paladin in Zone 3003** (`Sir Yuh`, `Holy Cheese`, `Flexi Pala`, `Kalluto Ashbound`, `Xnm Pal`). Its passive `Split [sp=1308463]` + `Damage Sigmoid` proc adds **`1,533–2,483` free damage (`14–21 DPS`) every boss fight** with zero GCD cost, vastly outperforming `Sanctified Orb` (ilvl 52) and unpressed/low-swing `Defender's Grip Stabilizer`.

---

### C. Holy Shield, Crit-Immunity & Mitigation Audit

#### 1. Critical Vulnerability: Eg Bert Is NOT Crit-Immune Against Level 63 Bosses!
On **F26 Chillhowl**, Eg Bert took **2 Melee Critical Hits from `Chillhowl` for `1,590` and `1,665` damage (`3,255` total = `12.50%` of Chillhowl's 16 landed melee hits!)**, plus `1` melee crit (`246`) on F21 and `3` melee crits (`681–894`) on trash.
- **Why it happened:** Although Eg Bert enchanted 5 slots with Defense (`+4 Def/+10 Stam [enchId=8719]` on Chest/Legs/Feet/Hands + `+9 Def [enchId=8214]` on Bracers = `+25 Defense`), he left **4 enchantable gear slots completely unenchanted**:
  1. **Neck (`Horn of Ve'han`, `id=275736`):** Missing **`+5 Defense (`enchId=925`)`** — look at `#1 Flexi Pala`, `#2 랑에 님`, `#3 Panduh Ret`, and `#5 Narbi Narbi`, who ALL enchant `Horn of Ve'han` with **`Defense +5 [enchId=925]`**!
  2. **Head (`Foreman's Head Protector`, `ilvl 55, id=22223`):** Unenchanted (`+100 HP [1503]`, `+8 Stam [1507]`, or `+8 Spell Damage/Healing [2544]`).
  3. **Shoulder (`Stockade Pauldrons`, `ilvl 55, id=14552`):** Unenchanted.
  4. **Back (`Arcanoweave Cloak`, `id=272411`):** Unenchanted (`+70 Armor`, `+5 All Resistances [1888]`, or `+5 Agility [7667]`).
- Adding just **1 more piece of Tier 1 `Justice` Protection gear** (`Justice Greathelm`, `Justice Sabatons`, `Justice Legguards`, or `Justice Pauldrons`) alongside his `Justice Chestguard` also unlocks the **`Tier 1 Protection 2P Bonus — Defense [sp=1300949]`** (seen on `#1 Golgamesh Forever`), closing his crit-immunity gap cleanly without sacrificing threat gear.

#### 2. `Holy Shield` Uptime & Mana Efficiency: Over-Cast When Off-Tanking, Dropped When Main-Tanking
On Forever Classic+, `Holy Shield` deals **two separate damage events**:
1. **On-cast direct strike (`sp=456544`):** `~230–248` Holy damage to current target (scales with Spell Crit `10–25%`, **checks Spell Hit** — missed `10` times + `1` immune across the 8 bosses!).
2. **Reactive block proc (`sp=1239570`):** `~195–235` Holy damage per blocked attack (4 charges / 10s).

| Fight | Swings Taken (`Hits`) | Blocks (`Block % of Hits`) | Crushes Taken | `Holy Shield` Casts (`Uptime`) | Reactive HS Block Procs (`Procs/Cast`) | Mitigation & Mana Efficiency Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4 Well** | `83` add (`59`) | `29` (`49.2%`) | `0` | `11` (`69.2%`) | `19` (`1.73/cast`) | Moderate value on adds; 0 boss swings tanked. |
| **F10 Khalith** | **`102` boss (`67`)** | `38` (`56.7%`) + `4/7` *Pierce* | **`11` (`18.4k` dmg!)** | `13` (**`59.1%`**) | **`38` (`2.92/cast`)** | **Dropped for final `29.9s` → 11 Crushing Blows & death!** |
| **F18 Amethrax** | `19` boss (`16`) | `12` (`75.0%`) + `2/3` *Breaker* | `1` (`1,358`) | **`11` (`86.8%`!)** | `16` (`1.45/cast`) | **Over-cast while OTing:** 86.8% uptime for only 19 swings! |
| **F21 Tangleclaw** | `196` add (`144`) | `49` (`34.0%`) | `0` (`1` crit) | `9` (`48.6%`) | `18` (`2.00/cast`) | Fine — `36` charges immediately stripped by 196 fast add hits. |
| **F26 Chillhowl** | `23` boss + `15` add (`25`) | `8` boss (`50.0%`) + `2` add | **`2` (+`2` Crits!)** | `9` (`60.8%`) | **`6` (`0.67/cast`!)** | **Poor timing:** 9 casts yielded only 6 block procs (`31.3s` gap `0:09→0:40`). |
| **F34 Del'lynar** | `21` boss (`13`) | `9` (`69.2%`) | `2` (`2,726`) | `7` (`43.9%`) | `7` (`1.00/cast`) | Low swing count (`1.0` proc/cast); 2 crushes landed during `30–38s` gaps. |
| **F37 Sayaad** | **`63` boss (`43`)** | ~`29` melee + `3/5` *Ravish* | `0`–low | `9` (`57.9%`) | **`26` (`2.89/cast`)** | High efficiency (`2.89` procs/cast), but `30.2s` gap (`1:32.57→2:02.72`). |
| **F41 Sonya** | `26` boss (`22`) + `9` add (`5`) | `15` boss (`68.2%`) + `3/4` *Strike* | **`5`** (`2` Sonya, `3` Avatar) | `10` (`38.8%`) | `18` (`1.80/cast`) | Ate **3/5 Crushing Blows (`4,390` dmg)** from *Avatar of Vengeance* with HS down. |

---

### D. Auras, Seals, Judgements & Raid Utility Audit

#### 1. Paladin Aura Coordination Failures (`Eg Bert` Prot + `Claude Pal` Ret)
On Forever Classic+, Paladin Auras are **raid-wide within 30 yards** (proven on F10 where both tanks shared `Claude Pal`'s `Devotion Aura` for `176.9s` until `2:56.86`). Yet aura assignments between `Eg Bert` and `Claude Pal` broke down across 6 of the 8 bosses:

| Fight | `Eg Bert` Active Aura | `Claude Pal` Active Aura | Raid-Wide Gap / Positioning Failure |
| :--- | :--- | :--- | :--- |
| **F4 Well** | `Frost Resistance Aura` (`92.7%`) | `Retribution Aura` | **`Devotion Aura` MISSING (`0%`)** while `Dingyy Il` ate `49.6k` physical melee + `7` crushes! |
| **F10 Khalith** | `Retribution Aura` (`89.4%`) | `Devotion Aura` (`78.3%`) | **Inverted assignment:** Ret died at `2:56.86`, stripping **`Devotion Aura`** off MT Eg Bert before his `3:21.93` death! |
| **F18 Amethrax** | `Retribution Aura` | `Devotion Aura` (`99.4%`) | Covered, though un-talented Prot ran `Ret Aura` (`35.3` avg hit) instead of Ret Paladin. |
| **F21 Tangleclaw** | `Retribution Aura` (`5,408` dmg)* | `Devotion Aura` (`99.2%` on Dingyy) | **Eg Bert got `0%` `Devotion Aura`** (out of 30y range tanking Rumblers); *WCL `[BUFFS]` omitted pre-pull `Ret Aura`, though `[DAMAGE_DONE]` confirms `143` + `46` ticks on tanks.* |
| **F26 Chillhowl** | `Retribution Aura` | `Devotion Aura` (`91.3%`–`96.0%`) | Covered. |
| **F34 Del'lynar** | `Retribution Aura` (`12` hits on self) | None / Out of Range of MT | **`Devotion Aura` MISSING (`0%`) AND `Dingyy Il` got `0` `Retribution Aura` procs** across `26` melee hits taken! |
| **F37 Sayaad** | `Shadow Resistance Aura` (`96.7%`) | `Retribution Aura` (Darlissa side) | **`Devotion Aura` MISSING (`0%`)**; `Dingyy Il` (>30y away on *Ravus*) got **only `9.45%` Shadow Res** and **`0` Ret Aura hits**! |
| **F41 Sonya** | `Shadow Resistance Aura` (`98.4%`) | `Retribution Aura` | **`Devotion Aura` MISSING (`0%`)** despite `69.1k` combined Sonya melee + `13.5k` Avatar melee! |

**Rule of Thumb:** **Eg Bert (the tank who stays alive and stands next to the boss/MT) should ALWAYS own `Devotion Aura`** (swapping to `Shadow/Frost Resistance Aura` *only* when magical damage exceeds physical tank intake), while `Claude Pal` owns `Retribution Aura` (or `Sanctity Aura`). On split-range 2-tank bosses (>30y apart like F37), each Paladin must cover their own tank group's highest-value defensive/threat aura.

#### 2. Persistent Seals on Forever Classic+ — Wasted Seal Recasts vs. F26 Chillhowl Debuff Collapse
- **Seals Are NOT Consumed by `Judgement`:** Unlike vanilla 1.12, casting `Judgement [sp=20271]` on Forever leaves your 30-second Seal buff active! On **F37 Sayaad**, Eg Bert played this properly: **4 `Seal of Righteousness` casts** powered **15 `Judgement of Righteousness` hits** across `133.9s`.
- **F41 Sonya Seal Spam (`18` Seal casts in `272s`!):** On Sonya, `9` Seal casts cover 100% of a `272s` fight. Instead, Eg Bert burned **18 GCDs and ~2,000+ mana** overwriting active Seals, including three zero-value back-to-back overwrites with **zero Judgements in between**:
  - `1:05.10 Seal of Fury` → **`1:06.60 Seal of Righteousness`** (`1.50s` later!)
  - `2:47.36 Seal of Righteousness` → **`2:48.86 Seal of Fury`** (`1.50s` later!)
  - `3:31.14 Seal of Fury` → **`3:33.29 Seal of Fury`** (`2.15s` later — refreshing the *exact same Seal* 2.15s after casting it!)
- **F26 Chillhowl Parse (`34`) & Raid Debuff Collapse (`48.78%` JoC / `70.81%` JoW):**
  - On 7 of 8 bosses, `Judgement of Wisdom [sp=20355]` and `Judgement of the Crusader [sp=20303]` stayed at **`90.9%–99.98%` uptime**. On **F26 Chillhowl**, `JoC` crashed to **`48.78%`** (`79.8s / 163.6s`) and `JoW` dropped to **`70.81%`** (`115.8s / 163.6s`)!
  - **Exact timestamp cause:** After judging `Chillhowl` once at `0:06.52`, Eg Bert dumped 4 straight Judgements into `Deepscar Seer` (`0:10.69`, `0:14.65`, `0:27.96`, `0:35.97`) and **did not judge `Seal of Wisdom` onto `Chillhowl` until `1:20.26`** — starving healers and casters of `JoW` mana procs for the first **80 seconds** of a fight where `Innervate` was also missed and `Jet Lagg` died at `2:37`!
- **Wasted `Consecration` Casts into Immune Targets (`151` Immune Ticks):**
  - On **F21 Elder Tangleclaw**, **`143` `Consecration` ticks (`25.7%` of all ticks) and `38` collateral `Judgement` hits were `Immune`** (`Crushing Waters` / immune water spawns sitting inside static max-rank Consecrations).
  - On **F34 Del'lynar**, **`8` `Consecration` ticks were `Immune`**, including `1:42.58 Consecration` dropped right into `Time Stop` / immunity phase.

#### 3. Trash & Raid Utility Neglect (`1` Cleanse in 34 Trash Pulls; `0` BoP / Freedom / LoH / Heals All Raid)
- **Vor'danaar `Poisoned Knife` Dispel Burden (`F28–F40`):** Across 34 trash pulls (`29:13`), Eg Bert himself was hit **29 times by `Poisoned Knife [sp=1300347]` for `32,844` Nature damage** — yet he cast **`Cleanse` only 1 time on trash all night (`0.0 CPM`)**! Ret DPS `Claude Pal` had to stop attacking to cast **`Cleanse` 39 times on trash** (including **5 consecutive Cleanses onto Eg Bert in 16.7s** on `F35 Oghma` at `0:43.78`, `0:48.58`, `0:50.02`, `0:51.50`, `0:53.21`, plus `4` more on Eg Bert on `F39 Vor'danaar Jailer`), while Enhancement Shaman `Mass Totems` even stopped DPSing at `1:20.00` and `1:21.46` on `F39` to cast `Cure Poison` on both tanks! When Eg Bert is the *off-tank* on single-target Vor'danaar pulls, his GCD costs `~150` damage whereas `Claude Pal`'s or `Mass Totems`'s GCD costs `500–900` damage.
- **Preventable Co-Tank Death on F27 (`Vor'danaar Huntress` @ `0:12.12`):** From `0:01.28` to `0:11.47`, `Dingyy Il` was focus-fired by `Vor'danaar Sentry` `Shoot [sp=1300398]` (10x) + `Vor'danaar Huntress` `Glaive [sp=1300342]` (4x) + `Melee` for **`10,559` 100%-physical damage in 12.1 seconds with `0` healing received**. Eg Bert had **`Blessing of Protection [sp=10278]`**, **`Lay on Hands`**, and **`Flash of Light` / `Holy Light`** all available and cast **0 of all four across the entire raid**. Either `BoP` or `LoH` at `0:09–0:11` saves `Dingyy Il` outright.
- **`Templar's Bulwark` → `50s Forbearance` Lockout Awareness:** Every cast of `Templar's Bulwark [sp=1311015]` applies **`50.0s Forbearance [sp=25771]`** (`F10`, `F18`, `F26`, `F37`, `F41`), locking out `Divine Shield` and `Lay on Hands` on yourself for 50 seconds. Never press `Templar's Bulwark` casually during low-damage OT windows if a lethal mechanic (`Dreadful Pierce`, `Arcane Orb`, `Shadow Strike`) is coming within 50s.

---

## 4. #1 Protection Paladin Benchmark (All 8 Bosses) & 2-Tank vs. 1-Tank Role Assessment

### Why #1 Protection Paladins Deal 2.1x to 4.1x Eg Bert's DPS

| Mechanic / Slot | `Eg Bert` (`GDajkbXBRAv4wfgd`) | Zone 3003 `#1` Protection Paladins (`Sir Yuh`, `Holy Cheese`, `Golgamesh`, `Flexi Pala`) | DPS / Survivability Impact |
| :--- | :--- | :--- | :--- |
| **Raid Tank Count** | **2 Tanks** (`89` boss swings taken across 4 single-boss fights) | **1 Solo Tank** (tanks Boss + all Adds simultaneously on every fight!) | **2x–4x more blocks (`Holy Shield` + `Spike` + `Bulwark`), `Reckoning` swings, & `Ret Aura` ticks** |
| **Dominant Talent Spec** | `0 / 35 / 16` (0 `Divine Strength`, 0 `Improved Seals`, 0 `Holy Shock`) | **`23 / 28 / 0` "Shock-Prot"** (*Sir Yuh*, #1 on **5/8 bosses**) or **`9 / 31 / 11` SoC** (*Flexi*, #1 F34) | `Holy Shock [sp=25902]` adds **`80–91 DPS` alone** (`800–875` avg hit, 0 miss w/ `Divine Precision 2/2`) + `Divine Strength 5/5` + `Improved Seals 5/5`, while keeping `Holy Shield`, `Reckoning 5/5`, `Swift Judgement`, & `Templar's Bulwark`! |
| **Main-Hand Weapon** | `Battlefell Sabre` (**ilvl 62 green**, `133–178` avg melee) | `Amalgamation Splitter` (**ilvl 70 epic**, `225–270` avg melee), `Sageblade` (SP/Pen), or `Flurry Axe` (F4 AoE SoR) | **`+70 to +110 white/Windfury/SoC DPS`** + **`Shadow Oil [sp=350026]`** procs (`5–26 DPS`) |
| **Shield** | `Draconian Deflector` (ilvl 63) + `Thorium Spike` | **`Bulwark of Lost Seasons` (`id=278216`, ilvl 70)** or **`Skullflame Shield` (`id=1168`, F21 AoE)** | `Bulwark` procs `~65` dmg on **every block** (`10–30 DPS`); `Skullflame` did **`21,556` `Flamestrike` dmg (`175.2 DPS`)** on F21! |
| **Trinkets & Relic** | `Sanctified Orb` (ilvl 52) + `Stabilizer` / `Chained Essence`; `Libram of Law` | **`Adaptive Combat Assistant` (`id=272437`)** + `Blackhand's Breadth` / `Briarwood Reed`; **`Libram of Fervor` (`id=23203`)** | `Adaptive Combat Assistant` `Split` adds **`14–21 DPS` passively**; `Libram of Fervor` + SP boosts `SoR`/`JoR` from `105`/`425` → **`157`/`750` avg hit**! |
| **Armor Enchants** | **4 empty slots** (Head, Neck, Shoulder, Cloak); Defense on Gloves/Wrists | **0 empty slots:** Gloves **`+20 Holy Damage [7646]`**, Wrists **`+16 SP [7665]`**, Neck **`+6 SP [8218]`** or **`+5 Def [925]`**, Head **`+8 SP [2544]`** | **`+50 Holy/Spell Power`** directly from enchants alone! |
| **Flask, Oil & Explosives** | `Flask of the Titans`; `Solid Dynamite` (`1–3`/boss); `0` boss Sappers; `0` `Oil of Immolation` | **`Flask of Supreme Power [sp=17628]`**; **`Oil of Immolation` (`Fire Shield [sp=11350]`, 5–9x/boss)**; **`Goblin Sapper` + `Dense Dynamite`** every boss | `Supreme Power` scales every Holy spell; `Oil of Immolation` adds **`10–17 DPS`**; Sapper + Dense Dynamite did **`13,998` dmg (`113.7 DPS`)** on F21 vs Eg Bert's `3,172`! |

### 2-Tank vs. 1-Tank Strategic Role Assessment
Every Top-10 Barrow Deeps speed clear (`#1 Progress` `49:44`, `#2 Vexillum` `52:12`, `#3 TOXIC` `58:14` vs. our `1:12:13`) runs **1 Tank + 2 Healers + 7 DPS**. In `Progress`'s log (`KZ3RCLbBNnmYaAkW`), solo Feral Tank `Visp Druid` tanked all 8 bosses alone — including **both `Khalith` and `Broodweaver Arrax` (`1:45` kill vs. our `3:46`, `0` deaths vs. our `9`)** and **all of `Chillhowl` + `Deepscar Seer` (`1:10` kill vs. our `2:44`)** because replacing an idle off-tank (`172–196 DPS`) with a 7th DPS (`700–1,100 DPS`) cuts boss fight lengths in half!

- **Best Raid-Wide Upgrade (Flex Dual-Spec on 6/8 Bosses):** Have `Eg Bert` (Ret/Holy off-spec) or `Dingyy Il` (Fury off-spec, as Dingyy already proved with **`851.2 DPS` [99 parse]** on F4!) flex to DPS on the **6 single-tankable bosses** (`F4 Well`, `F18 Amethrax`, `F21 Tangleclaw`, `F26 Chillhowl`, `F34 Del'lynar`, `F41 Sonya`), only running 2 tanks on **F10 Khalith** and **F37 Torment of the Sayaad** while learning 1-tank positioning. Note that on **F4 Well** (`#1 Holy Cheese`, `250` swings taken) and **F21 Tangleclaw** (`#1 Golgamesh Forever`, `765` swings taken), **solo-tanking as Protection Paladin is actually stronger than Protection Warrior** because `Consecration` + `Holy Shield` + `Retribution Aura` + `Thorium Spike` turn 200–700 add swings into `1,100–1,500 DPS` of unbreakable AoE threat!
- **If Staying Protection All Raid:** Respec **`23 / 28 / 0` Shock-Prot** (`Sir Yuh`'s exact build) and keep an **Offensive Holy-Threat Gear Set** (`Adaptive Combat Assistant`, `Libram of Fervor`, `+20 Holy Damage` gloves, `SoR` instead of `SoF`) macroed for every fight/phase where `Dingyy Il` holds the boss.

---

## 5. Ten Ultra-Specific, Numbers-Backed Coaching Tips for Eg Bert

1. **Enchant Your 4 Empty Slots Immediately — Starting with `+5 Defense` (`enchId=925`) on `Horn of Ve'han` to Stop Taking Boss Melee Crits:**
   - Taking **2 melee crits (`1,590` and `1,665`, `12.5%` of landed hits)** from `Chillhowl` on F26 proves you are below the Level 63 crit-immunity cap. Apply **`+5 Defense [enchId=925]`** to `Horn of Ve'han` (`id=275736`), **`+8 Spell Damage/Healing [enchId=2544]`** (or `+100 HP [1503]`) to Head, **`+5 All Resistances [enchId=1888]`** (or `+70 Armor`) to `Arcanoweave Cloak`, and any ZG/resistance enchant to Shoulders, and pair `Justice Chestguard` with **one more `Justice` Prot piece** for the `2P +Defense` set bonus (`sp=1300949`).
2. **Never Die OOM Without Pressing `Lay on Hands` — Fix F10 Khalith with `Major Mana Potion` + `Dark Rune` + 0-Mana `Lay on Hands`:**
   - On F10, you spent `25.20s` (`2:56.73 → 3:21.93`) casting zero abilities with `Holy Shield` down for `29.9s`, took **11 Crushing Blows (`18,445` dmg)**, and died to a `2.86s` `Melee (1,223) → Dreadful Pierce (2,965) → Melee (1,188) → Ruinous Blight (1,145)` combo while **`Forbearance` was already expired and `Lay on Hands` (usable at 0 mana!) was unused**. On mana-intensive cleanse/AoE fights, skip the `0:15` `Superior Spellblasting Potion` and `2:56` `Healing Potion` — carry **`Major Mana Potions` + `Dark Runes`** (or **`Greater Stoneshield Potion`** for Arrax) so `Holy Shield` never drops, and bind `Lay on Hands` as your emergency `<25% HP` button.
3. **Stop Re-Casting Active 30s Seals Early — Save 9 GCDs & ~1,000+ Mana on F41 Sonya:**
   - Because `Judgement` does **not** consume Seals on Forever Classic+, a single Seal cast covers **3–4 Judgements over 30 seconds**. Cut out double-taps like F41's `1:05.10 SoF → 1:06.60 SoR`, `2:47.36 SoR → 2:48.86 SoF`, and `3:31.14 SoF → 3:33.29 SoF`; only refresh a Seal in the final `<2s` of its 30s timer or when deliberately swapping Seal effects.
4. **Default to `Seal of Righteousness` Over `Seal of Fury` Whenever You Aren't Fighting for Main-Tank Snap Threat:**
   - Across this log, your `Seal of Righteousness` + `Judgement of Righteousness` averaged **`95–116` per swing + `391–450` per Judgement**, whereas `Seal of Fury` + `Judgement of Fury` averaged only **`58–78` per swing + `232–333` per Judgement**. Running `Seal of Fury` `68.3%` of F18, `48.2%` of F26, and `61.6%` of F41 while off-tanking cost **`35–55 DPS`** for threat you didn't need.
5. **Lock `Devotion Aura` Onto Yourself (Prot) and `Retribution Aura` Onto `Claude Pal` (Ret):**
   - `Devotion Aura` was **0% raid-wide on F4, F34, F37, and F41**, missed you completely on F21 (`0%` out of range), and dropped off you at `2:56.86` on F10 when `Claude Pal` died! Keep `Devotion Aura` permanently on the surviving tank Paladin (swapping to `Shadow Resistance Aura` on F37/F41 *only* if `Claude Pal` runs `Devotion Aura` within 30y of the active physical tank).
6. **Never Let Boss `Judgement of Wisdom` & `Judgement of the Crusader` Drop to Judge an Add (F26 Chillhowl):**
   - Diverting 4 straight Judgements (`0:10.69–0:35.97`) onto `Deepscar Seer` and waiting until **`1:20.26`** to judge `Seal of Wisdom` on `Chillhowl` crashed raid `JoC` to **`48.78%`** and `JoW` to **`70.81%`**. Always lock `JoW` + `JoC` onto the boss within the first 8 seconds before touching adds, and refresh with a single auto-attack every `<25s`.
7. **Stop Pressing `Holy Shield` on Cooldown When Off-Tanking (`19–23` Swings Taken) — Save That Mana for `Consecration`, `Cleanse`, or `Holy Shock`:**
   - Casting `Holy Shield` `11` times (`86.8%` uptime) on F18 for `16` block procs and `9` times on F26 for only **`6` block procs (`0.67/cast`)** burns ~2,500+ mana per fight for trivial return. Only press `Holy Shield` during your active tanking window (or when adds are hitting you).
8. **Stop Leaving Active Trinkets Unpressed/Mismatched — Farm `Adaptive Combat Assistant` (`id=272437`) + `Libram of Fervor` (`id=23203`):**
   - You got **0 active trinket value on 4/8 bosses** (0 casts on F18/F21/F34; 0-damage `Chained Essence` cast on F26) and wore `Defender's Grip Stabilizer` (`-17 Stam / -64 Armor` swap) on F41 where you took 1 boss swing every `10.5s`. Replace ilvl 52 `Sanctified Orb` permanently with **`Adaptive Combat Assistant` (`id=272437`)**, use **`Chained Essence`** strictly on multi-target AoE (`F4`, `F21`, trash — actually pressing it on F21!), use **`Stabilizer`** strictly on heavy-melee MT fights (`F10`, `F37`), and swap `Libram of Law` → **`Libram of Fervor`** whenever off-tanking.
9. **Help `Cleanse` `Poisoned Knife` on Vor'danaar Trash (`F28–F40`) & Put `Blessing of Protection` / `Freedom` on Active Raid-Frame Keybinds:**
   - Having **1 trash `Cleanse`** in 34 pulls while Ret DPS `Claude Pal` cast **39 trash `Cleanse`s** (including 9+ directly onto you!) and Enhancement Shaman `Mass Totems` cast `Cure Poison` on both tanks on F39 bleeds massive raid DPS. When `Dingyy Il` is main-tanking a Vor'danaar pack, spend off-tank GCDs cleansing `Poisoned Knife`, and use **`Blessing of Protection`** to save physical-focus victims like `Dingyy Il` on F27 (`0:10`, `Shoot` + `Glaive` burst) or healers when an add gets loose.
10. **Adopt the `#1` Protection Paladin Offensive Toolkit (`23/28/0` Shock-Prot, Epic MH + `+20 Holy Damage` Gloves, `Oil of Immolation`, `Goblin Sapper` + `Dense Dynamite`):**
    - Upgrading your green `Battlefell Sabre` (`id=15220`) to an ilvl 64–70 weapon (`Amalgamation Splitter`, `Sageblade`, or `Quel'Serrar` + `Shadow Oil`) with **`Bulwark of Lost Seasons` (`id=278216`)**, enchanting backup gloves with **`+20 Holy Damage [enchId=7646]`** and bracers with **`+16 Spell Power [enchId=7665]`**, upgrading `Solid Dynamite` → **`Goblin Sapper Charge` + `Dense Dynamite`**, weaving **`Oil of Immolation` (`Fire Shield [sp=11350]`)** every 15s in melee, and respeccing **`23 / 28 / 0`** (`Holy Shock` + `Divine Strength 5/5` + `Improved Seals 5/5` + `Divine Precision 2/2` while retaining `Holy Shield`, `Reckoning 5/5`, `Swift Judgement`, and `Templar's Bulwark`) is the exact blueprint `Sir Yuh` used to take Rank #1 Protection Paladin on 5 of 8 bosses (`410–999 DPS`).
