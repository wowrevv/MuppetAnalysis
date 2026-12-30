# The Barrow Deeps (Zone 3003 — 10-Man, 9 Bosses) — Boss Meta, Mechanics & Speedrun Encyclopedia

> **Data Snapshot:** `2026-12-30` (`forever.warcraftlogs.com` Zone `3003` Top-20 across all 28 Classic+ Forever specs × 9 bosses + Top-10 speedrun log forensics).  
> **Related Wiki Pages:** [Hyjal Summit (20-Man, Zone 3002)](./hyjal-summit.md) · [Weekly Cross-Spec Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md)

---

## 1. Zone Overview & Top-10 Speedrun Meta

**The Barrow Deeps (`Zone 3003`)** is Classic+ Forever's flagship **10-man, 9-boss** raid tier. Unlike 20-man [Hyjal Summit](./hyjal-summit.md) (where casters like Arcane Mage hold Top-4 overall dominance), Barrow Deeps is an intensely **melee-favored, tight-pacing sprint** through Bosses 1–8 (`Sonya Darkhallow`) capped by a **7.5–8.0 minute final progression wall (`Umbrinoth`)** that demands an explicit roster flex, Fire Resistance mitigation, and disciplined multi-phase add execution.

### A. Top-10 Speedrun Leaderboard & Pace Benchmarks (`9/9` Full Clear)

| Speed Rank & Guild | Full `9/9` Clear | Boss 1 → `Sonya` (8/9) | Boss Combat (B1–B8) | Trash Combat (B1–B8) | Out-of-Combat Idle (B1–B8) | `Umbrinoth` Prep + Kill | Roster Comp & Route Highlight |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`#1` Progress** (`KZ3RCLbBNnmYaAkW`) | **`1:04:00`** | **`49:44`** *(52:51 w/ entrance)* | `15:41` (`941s`) | `20:56` (`1,257s`, 25 pulls) | **`13:06`** (`786s`) | `6:45` prep + **`7:31.5`** | **`1T / 2H / 7D`** → **`1T / 3H / 6D`** Umbrinoth flex (`Torment 6th → Del'lynar 7th`) |
| **`#2` Vexillum** (`XdPGRn9xVkhftjcW`) | **`1:06:31`** | **`52:12`** *(55:23 w/ entrance)* | `16:55` (`1,015s`) | **`20:05`** (`1,205s`, 24 pulls) | `15:12` (`912s`) | `5:48` prep + **`7:31.2`** | **`1T / 2H / 7D`** → **`1T / 3H / 6D`** Umbrinoth flex (skips `Stone Giant` & 2 `Blackmaw Warriors`) |
| **`#3` TØXIC** | **`1:08:51`** | **`58:14`** | `17:30` (`1,050s`) | `22:00` (`1,320s`) | `18:44` (`1,124s`) | `~3:05` + kill | **`1T / 2H / 7D`** — routes **`Chillhowl` 2nd** (`1:17` kill right after Well!) |
| **`#10` ONSLAUGHT** *(Top-10 Cutoff)* | **`1:24:22`** | `~1:10:00` | — | — | — | `~8:00` kill | **Top-10 Speed Cutoff** (`9/9` one-shot Umbrinoth with zero extended downtime) |

### B. Mandatory Speedrun Composition: `1T / 2H / 7D` → `1T / 3H / 6D` Umbrinoth Flex

- **Bosses 1–8 (`1 Tank / 2 Healers / 7 DPS`):** **10 out of 10** Top-10 speed clears **solo-tank every boss through Sonya Darkhallow**. Combined tank damage across Bosses 1–8 averages only `~490–605` DTPS—lower than a single solo tank absorbs on `Well of Sorrow` (`683` DTPS) or `Umbrinoth` (`660–688` DTPS). Replacing a 2nd tank (`~280–340` DPS) with a 7th DPS (`~750–1,100` DPS) adds **`+10–16%` Raid DPS**, cutting **`3m 25s – 6m 10s`** off boss and trash combat while skipping entire lethal phases (e.g., 2nd `Inexorable Advance` on Del'lynar, `Blizzard` #2–#3 on Chillhowl, and `Coiled Gallows` cascades on Khalith).
- **The `1T / 3H / 6D` Umbrinoth Flex:** Boss 9 (`Umbrinoth`) outputs **`2,530–2,580` effective Raid DTPS** for 7.5 straight minutes (`1.15M+` post-mitigation damage). Both `#1 Progress` and `#2 Vexillum` take a planned **`5:45–6:45` staging break** after Sonya to **flex a hybrid DPS** ([Balance](../classes/druid-balance.md)/[Feral](../classes/druid-feral.md) Druid, [Retribution](../classes/paladin-retribution.md) Paladin, or [Enhancement](../classes/shaman-enhancement.md)/[Elemental](../classes/shaman-elemental.md) Shaman) into a **3rd Healer**, while keeping a **[Shadow Priest](../classes/priest-shadow.md)** in the roster for **`240–249` passive `Vampiric Embrace` HPS** plus `+15% Shadow Weaving`!
- **Core Healer Pair:** **[Restoration Druid](../classes/druid-restoration.md)** (`#1` HPS on `9/9` bosses) + **`20/31/0` [Holy Priest](../classes/priest-holy.md)** (`#2` HPS on `9/9` bosses, `Soul Warding` instant `PW:Shield` spam + `Prayer of Mending`) or **[Restoration Shaman](../classes/shaman-restoration.md)** (`Chain Heal` + `Grounding Totem`).

### C. Speedrun Routing, Exact Trash Skips & Pacing Rules

```mermaid
flowchart LR
    ENT["Entrance Trash<br/>1 Chained Pull (2:21)"] --> B1["1. Well of Sorrow (3483)<br/>~1:55 | Power Overwhelming"]
    B1 -->|"Standard / Progress Route"| B2["2. Khalith (3489)<br/>Skip 4x Fungal Aboms"]
    B1 -->|"TØXIC Speed Branch"| C2["Alt 2nd: Chillhowl (3491)<br/>1:17 w/ 3m CDs Fresh"]
    B2 -->|"Skip Stone Giant (-56s)"| B3["3. Amethrax (3484)<br/>~1:50 Clean Burn"]
    B3 -->|"Skip Augur/Warlock + 2x Warriors<br/>Split Ursas into 3x 45s pulls"| B4["4. Elder Tangleclaw (3486)<br/>~1:30–1:59 | Kill Water Totem"]
    B4 -->|"Kill Deepscar Seer FIRST!"| B5["5. Chillhowl (3491)<br/>~1:18–1:25 | Frost Res Aura"]
    B5 -->|"Progress Vor'danaar Loop<br/>(Skips ~126k Sentinels)"| B6["6. Torment of the Sayaad (3485)<br/>~1:35–1:45 | Stack Both Demons"]
    B6 --> B7["7. Del'lynar Songwood (3487)<br/>Push <1:43 to Skip Wall #2"]
    B7 --> B8["8. Sonya Darkhallow (3490)<br/>~3:43–4:32 | Pillar + Grounding"]
    B8 -->|"5–6m Prep: Flex 3rd Healer<br/>+ GFPP + Demon Slaying"| B9["9. Umbrinoth (3488)<br/>7:31–8:00 | 1T / 3H / 6D"]
```

#### Exact Trash Skips & Kill-Order Rules (`-500k` to `-550k` Trash HP = `-5:00+` Combat Saved!)

| Corridor / Mob Type | Single-Mob HP | Full Clear vs. Top-2 Skip | Exact Speedrun Skip & Trash Execution Rule |
| :--- | :---: | :---: | :--- |
| **Pre-Well Entrance Trash** | — | `3` pulls (`3:17`) → **`1` chained pull (`2:21`)** | Chain all entrance packs into one AoE pull; stage `<45s` before Well of Sorrow. |
| **`Fungal Abomination`** *(Well ↔ Khalith ↔ Amethrax)* | `~53.0k` | `7` killed (`369k`) → **`3` killed (`160k`, Progress)** | Hug cavern walls to skip **4 optional Abominations (`-209k` HP)** and **1 `Deepscar Wendigo` (`-41.5k` HP)** after Khalith. Drop **`Poison Cleansing Totem`** on `Poison Charge` packs. |
| **`Stone Giant`** *(Pre-Amethrax)* | `~96.8k` | `1` killed → **`0` killed (`Vexillum` skip!)** | Hug the wall around the lone `Stone Giant` before Amethrax for a free **`56.3s` save** (`33.6s` combat + `22.7s` transition). |
| **`Blackmaw Augur` + `Legashi Warlock` + `Felhunter`** | `90.2k` pack | `1` pack → **`0` killed (`100%` skip!)** | Both `#1 Progress` and `#2 Vexillum` **skip this caster pack 100%** right after Amethrax, plus skip the 6th `Frost Elemental` (`-87.1k` HP). |
| **`Blackmaw Warriors` & `Blackmaw Ursa` Pack** | `68k` / `125k` | `4` Warriors + 1 mega-pull → **`2` Warriors + 3 fast pulls** | Skip **2 `Blackmaw Warriors` (`-136.4k` HP, Vexillum)** and 2nd `Legashi Spiritcaller` (`-60.2k`, Progress). **Split `Blackmaw Ursas` into 3 clean 40–60s pulls** (never chain all 3 in low-AoE comps). Kill order: **Skull = `Blackmaw Shaman`** (`Healing Wave [sp=1299958]` `9.2k` heal + `Bloodlust [sp=1299956]` purge!) → **Cross = `Blackmaw Totemic`** (`Fire Nova Totem` / `Healing Ward`) → **`Legashi Spiritcaller`** (`Curse of Doom [sp=1308856]` / `Banish [sp=1308855]`). |
| **`Deepscar Seer`** *(Pre-Chillhowl)* | `~151.0k` | **NEVER pull into Chillhowl!** | Kill `Deepscar Seer` **100% dead** in its own `~33s` trash pull before pulling Chillhowl (see Boss 5 WCL Strip Trap below!). |
| **Vor'danaar Wing Route (`Sentinels` & `Priestesses`)** | `~83.7k` | Del'lynar-first (`7.5` Sentinels) → **`Torment 6th → Del'lynar 7th` (`6` Sentinels)** | Progress's **`Chillhowl → Oghma → Torment (6th) → Ze'flaera → Felhound → Del'lynar (7th) → Sonya (8th)`** loop eliminates courtyard backtracking and skips **`~126k` HP** of `Vor'danaar Sentinels`. **ALWAYS Skull = `Vor'danaar Priestess`** (`Renew [sp=1300352]` heals `~2,050`/tick; kick `Prayer of Healing [sp=1334652]`), drop **`Poison Cleansing Totem`** for `Poisoned Knife [sp=1300347]`, and note **`Shield Block` blocks ranged `Sentry` `Shoot [sp=1300398]` & `Huntress` `Glaive [sp=1300342]`**! |
| **Out-of-Combat Idle Discipline** | — | Target **`<15s`** pack chains / **`<25–45s`** post-boss | Master Looter loots while 9 raiders run forward immediately. Never pull ranged Vor'danaar packs while a healer is mid-10s `Resurrection` or drinking out of LoS. |

#### Zone-Wide Raid Buff, Debuff & Shared-Trinket Checklist
- **Armor Shred Mandatory (`-3,395` Armor):** Keep **`Sunder Armor`** (`-2,250`), **`100%` `Faerie Fire [sp=9907]`** (`-505`, 1 Resto/Feral/Balance GCD every `38s` = `+160–200` free Raid DPS!), and choose Warlock Curse by comp: **`Curse of the Elements [sp=1311680]`** when running a **Shadow Priest / Mage / Elemental** core (Progress & Vexillum standard), OR **`Curse of Recklessness`** (`-640` Armor) if running a heavy physical 1-caster comp!
- **Stagger Shared `Blackhand's Breadth [sp=1318944]` (`item=13965`):** On Classic+ Forever, activating `Blackhand's Breadth` places a **shared 20.0s enemy debuff** that overwrites when multiple players pop it simultaneously. Assign a fixed **20s rotation (`0:05 → 0:25 → 0:45 → 1:05`)** across physical users for `60–80s` of continuous raid burst!
- **Consumable Discipline:** Stack **`Dragonbreath Chili [sp=15851]`** *on top of* stat `Well Fed` (`sp=1248406–1249927`, never `Well Fed XP Boost [sp=1243969]`), run **`Flask of Natural Aggression [sp=1293741]`** on hit-capped physical DPS (never redundant Hit or Wisdom flasks), and lock all 5 melee/tank physical swingers in Group 1 with your `Windfury Totem` Shaman (`Battle Shout [sp=11551]`, `Trueshot Aura [sp=20906]`, and Paladin Auras are raid-wide within radius on Forever). See [Consumables & Enchants](../mechanics/consumables-and-enchants.md).

---

## 2. Overall Barrow Deeps (10-Man) Spec Dominance Table (All 28 Specs)

> **Key Contrast vs. [Hyjal Summit (20-Man)](./hyjal-summit.md):** In 10-man Barrow Deeps, **ALL 7 of the Top-7 overall DPS specs are melee**—led by **[Subtlety Rogue](../classes/rogue-subtlety.md)** (`1,192.9` Avg Top-20 Median, **Top-3 on all 9/9 bosses** and `#1` on 4/9!). Among ranged specs, **[Affliction Warlock](../classes/warlock-affliction.md)** (`#8`, `992.2`) narrowly edges **[Marksmanship Hunter](../classes/hunter-marksmanship.md)** (`#9`, `989.8`) and **[Arcane Mage](../classes/mage-arcane.md)** (`#10`, `986.8`). Among healers, **[Restoration Druid](../classes/druid-restoration.md)** (`#1` on `9/9`) and **[Holy Priest](../classes/priest-holy.md)** (`#2` on `9/9`) sweep every single encounter.

### A. DPS & Tank Specs (All 23 Ranked by Avg Top-20 Median Across Zone 3003)

| Rank | Spec | Role | Avg Top-20 Median | Avg `#1` | Bosses (`n>0`) | `#1` / Top-3 / Top-5 | Best Boss (Rank & Med) | Worst Boss (Rank & Med) | `Umbrinoth` Sample (`n`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| **1** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | Melee DPS | **`1,192.9`** | **`1,300.6`** | `9/9` | **4 / 9 / 9** | `#1` Chillhowl (`1,280.1`) | `#3` Tangleclaw (`1,213.2`) | `20` |
| **2** | **[Fury Warrior](../classes/warrior-fury.md)** | Melee DPS | **`1,141.1`** | `1,279.7` | `9/9` | **2 / 5 / 8** | `#1` Torment (`1,242.2`) | `#6` Sonya (`742.0`) | `20` |
| **3** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | Melee DPS | **`1,123.7`** | `1,257.3` | `9/9` | **2 / 5 / 7** | `#1` Tangleclaw (`1,434.2`) | `#7` Well (`1,472.5`) | `20` |
| **4** | **[Assassination Rogue](../classes/rogue-assassination.md)** | Melee DPS | **`1,074.5`** | `1,191.8` | `9/9` | **1 / 3 / 5** | `#1` Well (`1,926.4`) | `#13` Tangleclaw (`1,013.6`) | `20` |
| **5** | **[Arms Warrior](../classes/warrior-arms.md)** | Melee DPS | **`1,038.2`** | `1,224.6` | `9/9` | `0 / 2 / 4` | `#3` Amethrax (`1,047.1`) | `#12` Del'lynar (`763.3`) | `20` |
| **6** | **[Feral Druid](../classes/druid-feral.md)** | Melee DPS | **`1,025.0`** | `1,172.0` | `9/9` | `0 / 1 / 2` | `#2` Well (`1,721.8`) | `#15` Tangleclaw (`984.6`) | `20` |
| **7** | **[Combat Rogue](../classes/rogue-combat.md)** | Melee DPS | **`1,002.3`** | `1,155.1` | `9/9` | `0 / 0 / 2` | `#4` Well (`1,688.9`) | `#17` Umbrinoth (`843.6`) | **`8` *(Sparse)*** |
| **8** | **[Affliction Warlock](../classes/warlock-affliction.md)** | Caster DPS | **`992.2`** | `1,086.9` | `9/9` | `0 / 1 / 2` | `#3` Del'lynar (`826.4`) | `#18` Well (`1,215.0`) | `20` |
| **9** | **[Marksmanship Hunter](../classes/hunter-marksmanship.md)** | Ranged DPS | **`989.8`** | `1,132.8` | `9/9` | `0 / 0 / 1` | `#5` Khalith (`1,092.5`) | `#12` Umbrinoth (`963.1`) | `20` |
| **10** | **[Arcane Mage](../classes/mage-arcane.md)** | Caster DPS | **`986.8`** | `1,163.9` | `9/9` | `0 / 0 / 1` | `#4` Tangleclaw (`1,209.1`) | `#14` Torment (`867.5`) | `20` |
| **11** | **[Retribution Paladin](../classes/paladin-retribution.md)** | Melee DPS | **`986.7`** | `1,102.4` | `9/9` | `0 / 1 / 2` | `#3` Umbrinoth (`1,128.0`) | `#16` Well (`1,278.7`) | `20` |
| **12** | **[Elemental Shaman](../classes/shaman-elemental.md)** | Caster DPS | **`959.8`** | `1,072.4` | `9/9` | `0 / 0 / 2` | `#4` Khalith (`1,105.2`) | `#19` Del'lynar (`630.7`) | `20` |
| **13** | **[Survival Hunter](../classes/hunter-survival.md)** | Hybrid DPS | **`957.3`** | `1,145.7` | `9/9` | `0 / 0 / 0` | `#7` Tangleclaw (`1,086.1`) | `#17` Well (`1,253.6`) | `20` |
| **14** | **[Fire Mage](../classes/mage-fire.md)** | Caster DPS | **`921.8`** | `1,044.1` | `9/9` | `0 / 0 / 0` | `#10` Tangleclaw (`1,032.2`) | `#19` Torment (`804.4`) | `20` |
| **15** | **[Beast Mastery Hunter](../classes/hunter-beast-mastery.md)** | Ranged DPS | **`912.8`** | `1,075.0` | `9/9` | `0 / 0 / 0` | `#9` Del'lynar (`781.3`) | `#18` Umbrinoth (`840.8`) | `20` |
| **16** | **[Demonology Warlock](../classes/warlock-demonology.md)** | Caster DPS | **`902.9`** | `1,014.8` | `9/9` | `0 / 0 / 0` | `#6` Well (`1,497.3`) | `#18` Torment (`820.7`) | **`14` *(Sparse)*** |
| **17** | **[Shadow Priest](../classes/priest-shadow.md)** | Caster DPS | **`892.5`** | `964.9` | `9/9` | `0 / 0 / 0` | `#13` Khalith (`986.1`) | `#19` Well (`1,108.0`) | `20` |
| **18** | **[Balance Druid](../classes/druid-balance.md)** | Caster DPS | **`884.7`** | `955.8` | `9/9` | `0 / 0 / 0` | `#12` Well (`1,334.1`) | `#19` Tangleclaw (`860.1`) | `20` |
| **19** | **[Destruction Warlock](../classes/warlock-destruction.md)** | Caster DPS | **`846.2`** | `961.8` | **`8/9`** | `0 / 0 / 0` | `#11` Well (`1,342.8`) | `#22` Tangleclaw (`816.5`) | **`0` *(No Kills!)*** |
| **20** | **[Guardian Druid](../classes/druid-guardian.md)** | **Tank (`#1`)** | **`734.8`** | `871.0` | `9/9` | `0 / 0 / 0` | `#20` Well (`1,077.3`) | `#23` Tangleclaw (`793.6`) | `20` |
| **21** | **[Frost Mage](../classes/mage-frost.md)** | Caster DPS | **`705.0`** | `884.2` | `9/9` | `0 / 0 / 0` | `#20` Tangleclaw (`858.9`) | `#23` Torment (`585.4`) | **`8` *(Sparse)*** |
| **22** | **[Protection Warrior](../classes/warrior-protection.md)** | **Tank (`#2`)** | **`677.0`** | `794.2` | `9/9` | `0 / 0 / 0` | `#17` Torment (`845.0`) | `#22` Sonya (`389.0`) | `20` |
| **23** | **[Protection Paladin](../classes/paladin-protection.md)** | **Tank (`#3`)** | **`643.8`** | `840.6` | `9/9` | `0 / 0 / 0` | **`#11` Tangleclaw (`1,016.0`)** | `#23` Sonya (`339.1`) | `20` |

### B. Healer Specs (All 5 Ranked by Avg Top-20 Median HPS Across Zone 3003)

| Rank | Spec | Avg Top-20 Median HPS | Avg `#1` HPS | `#1` / Top-2 Finishes | Peak HPS Boss (Med / `#1`) | `Umbrinoth` Sample (`n`) | Primary 10-Man Speedrun Role |
| :---: | :--- | :---: | :---: | :---: | :--- | :---: | :--- |
| **1** | **[Restoration Druid](../classes/druid-restoration.md)** | **`1,172.0`** | **`1,322.2`** | **9 / 9 (`100%`)** | Well of Sorrow (`1,727.7` / `1,866.5`) | `20` | Mandatory anchor: `Bloom` HoT throughput, `Faerie Fire`, `Remove Curse`, `Rebirth` |
| **2** | **[Holy Priest](../classes/priest-holy.md)** | **`1,087.7`** | `1,209.1` | **0 / 9 (`100%` Top-2)** | Well of Sorrow (`1,695.5` / `1,826.2`) | `20` | Mandatory co-healer: `20/31/0` `Soul Warding` `PW:S` preempt + `PoM` + `Dispel Magic` |
| **3** | **[Holy Paladin](../classes/paladin-holy.md)** | **`919.4`** | `1,091.4` | `0 / 0` | Well of Sorrow (`1,434.0` / `1,615.5`) | `20` | Premier **3rd Healer flex on Umbrinoth**: `+60` `Fire Res Aura`, `Cleanse`, tank anchor |
| **4** | **[Restoration Shaman](../classes/shaman-restoration.md)** | **`881.6`** | `1,037.5` | `0 / 0` | Well of Sorrow (`1,501.0` / `1,747.5`) | `20` | Speedrun utility king: `Windfury Totem`, `Grounding Totem` on Sonya, `Chain Heal` |
| **5** | **[Discipline Priest](../classes/priest-discipline.md)** | **`816.4`** | `993.3` | `0 / 0` | Well of Sorrow (`1,282.2` / `1,631.1`) | **`7` *(Sparse)*** | Niche shield/PI utility; heavily eclipsed by `20/31/0` Holy (`Prayer of Mending`) |

---

## 3. All 9 Bosses — Top-20 Spec Meta, Mechanics, Death Traps & Gear Swaps

---

### Boss 1: Well of Sorrow (`3483`)

- **Creature Profile:** Elemental / Water + Naga/Satyr `Corrupted Tears` adds · **Top-20 Median Kill Time:** `1:55` (Top-10 DPS specs) · **Speed Benchmarks:** `#1 Progress` `1:59` / `#2 Vexillum` `1:46`

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Assassination Rogue](../classes/rogue-assassination.md)** | **`1,926.4`** | **`2,142.9`** (`Krølbøl Jr`) | `1:59` | `31/19/1` (`17/20`, `#1`) | `Wyrmthalak` (`14`), `DMC: Maelstrom` (`10`), `BHB` (`6`) |
| **DPS `#2`** | **[Feral Druid](../classes/druid-feral.md)** | **`1,721.8`** | **`2,000.5`** (`Teo Fang`) | `1:54` | `9/32/10` (`16/20`, `#1`) | `BHB` (`19`), `Behemoth Bones` (`11`), `Guard Capt` (`5`) |
| **DPS `#3`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`1,713.9`** | `1,819.2` (`Lenaq Xd`) | `1:55` | `12/8/31` (`16/20`, `#1`) | `Wyrmthalak` (`18`), **`DMC: Maelstrom` (`14`)**, `Vilebranch` (`4`) |
| **DPS `#4`** | **[Combat Rogue](../classes/rogue-combat.md)** | **`1,688.9`** | `1,799.8` (`Lapis Reaper`) | `2:12` | `21/30/0` (`14/20`, `#1`) | `Wyrmthalak` (`15`), **`DMC: Maelstrom` (`12`)**, **`BHB` (`9`)** |
| **DPS `#5`** | **[Fury Warrior](../classes/warrior-fury.md)** | **`1,672.2`** | `1,825.7` (`Lil Peep`) | `1:52` | `18/33/0` (`17/20`, `#1`) | `Wyrmthalak` (`16`), **`DMC: Maelstrom` (`13`)**, `BHB` (`4`) |
| *Notable `#6`* | **[Demonology Warlock](../classes/warlock-demonology.md)** | **`1,497.3`** | `1,617.9` (`Goon Ology`) | `2:20` | `2/31/18` (`20/20`, `#1`) | `Weakness Analyzer` (`13`), `Eye of the Beast` (`7`), `Royal Seal` (`6`) |
| **Tank `#1–#3`** | [Guardian](../classes/druid-guardian.md) / [Prot War](../classes/warrior-protection.md) / [Prot Pal](../classes/paladin-protection.md) | `1,077.3` / `961.9` / `849.8` | **`1,607.6`** / `1,029.9` / `1,096.9` | `1:54–2:15` | `9/32/10` (`15`) / `3/16/32` (`10`) / `0/35/16` & `23/28/0` (`6` ea) | `BHB` (`14` Bear) / `ACA` (`18` War, `12` Pal) / `Jewel` (`7` Pal) |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`1,727.7`** | **`1,866.5`** (`Hoofs Withthefur`) | `3:07` | `11/0/40` (`11/20`), `#1 = 13/0/38` | `Serenity Field` (`16`), `Blue Dragon` (`9`), `Royal Seal` (`8`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`1,695.5`** | **`1,826.2`** (`Efeles Lightborn`) | `3:02` | **`17/34/0` (`13/20`)**, `#1 = 20/31/0` | `Serenity Field` (`17`), `Royal Seal` (`13`), `Blue Dragon` (`6`) |

#### Key Mechanics & Death Traps
- **`Power Overwhelming [sp=1293537]` Haste, Energy & Pet-Scaling Explosion:** Well of Sorrow pulses constant raid-wide `Power Overwhelming` + `Merciless Flood [sp=1293569]`, flooding the raid with massive haste/resource generation and damage amplification while creating the **highest HPS requirement in Phase 1** (`1,727.7` Resto Druid / `1,695.5` Holy Priest median!). Crucially, **`Power Overwhelming` scales BOTH players AND pets**:
  - Energy/attack-speed scalers explode (`Assassination` jumps **`+79.3%`** above its zone average to `2,142.9` `#1`; `Combat` `+68.5%`; `Feral` `+68.0%` to `2,000.5` `#1`).
  - **Pet Specs Skyrocket:** **[Demonology Warlock](../classes/warlock-demonology.md)** vaults from `#16` overall to **`#6` overall (`1,497.3` med, `+65.8%` over zone avg!)**, crushing [Affliction](../classes/warlock-affliction.md) (`#18`, `1,215.0`—and `#1` Affliction literally swapped to `30/0/21` `Ruin` direct-cast!). Well of Sorrow is also the **ONLY Barrow Deeps boss where Pet Hunters beat Lone Wolf**: [Beast Mastery](../classes/hunter-beast-mastery.md) (`1,285.7` med / `1,439.0` `#1`) beats [Survival](../classes/hunter-survival.md) (`1,253.6`), `7/39/5` + `16/32/3` Cat-pet [MM](../classes/hunter-marksmanship.md) surges to `40%` (`8/20`), and **`80%` (`16/20`) of Top-20 Survival Hunters swap to `16/x/x` DW Full Melee + Pet + Hawk** (`#1` `16/8/27` at `1,415.8`)!
- **Solo-Tank `Corrupted Tears` Stacked & Rear-Arc Discipline:** Solo-tank the boss with `Corrupted Tears` stacked directly underneath for `Cleave`, `Whirlwind`, `Fire Nova`, `Hurricane`, `Thorium Shield Spike`, and `Goblin Sappers`. **Death/DPS Trap:** Swinging from Well's front arc triggers massive Parry/Block walls (costing `75+` DPS on 2H melee); stand strictly behind the hitbox and hug `Windfury Totem`.
- **Raid-Wide `Merciless Flood` Healing Trap:** Single-target `Flash Heal` spam causes massive overheal while letting groups die. `#1` Holy Priests switch heavily to **`Prayer of Healing`** (`54` casts on `#1 Efeles`!) alongside Resto Druid `Wild Growth` + `Rejuvenation` blankets.

#### Top-20 Talent, Trinket & Gear Swaps
- **`Darkmoon Card: Maelstrom [item=19289]` Surges `+21–27pp`** across melee (`70%` Subtlety, `65%` Fury, `60%` Combat, `50%` Assassination) because haste feeds rapid PPM procs + Aquatic/Water bonus damage.
- **Water & Naga/Satyr Boss Swaps:** **`Stillwater Striders [item=278930]`** (`+2%` Crit in water!) becomes BiS for Leather melee ([Feral](../classes/druid-feral.md), Rogues); **`Highborne Research Tablet [item=260205]`** (`2×` vs Naga/Satyrs) won `#1` [Guardian Druid](../classes/druid-guardian.md) (`1,607.6` DPS!); **Skyborne** `Elemental Insight [sp=1259707]` (`+5%` vs Elementals) dominates.
- **Healer Swaps:** **`17/34/0` Holy Priest** surges to **`65%` (`13/20`, `+33pp` vs zone avg)** for raw throughput; **`Dormant Heart of the Mountain [item=249473]`** won `#1` [Restoration Shaman](../classes/shaman-restoration.md) (`1,747.5` HPS); `Briarwood Reed [item=12930]` jumps to `35%` on [Balance Druid](../classes/druid-balance.md) (`+19pp`).
- **Energy Surplus Rule for Subtlety:** Spend `Power Overwhelming` excess combo points on `Slice and Dice` (never `Eviscerate` with `0%` SnD!) while keeping `Death Mark` (`10s` CD) and `Rupture` locked.

---

### Boss 2: Khalith the Dreadspinner (`3489`)

- **Creature Profile:** Dual-Boss **Beasts** — `Broodweaver Arrax` (`463.1k` HP) + `Khalith the Dreadspinner` (`308.4k` HP) · **Top-20 Median Kill Time:** `2:02` · **Speed Benchmark:** `#1 Progress` `1:53.1` (`0` deaths, only `1` `Coiled Gallows`)

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Fury Warrior](../classes/warrior-fury.md)** | **`1,202.9`** | **`1,402.5`** (`Maerka Madhara`) | `2:03` | `18/33/0` (`18/20`, `#1`) | `Wyrmthalak` (`19`), `Maelstrom` (`8`), **`Wild God's Favor` (`5`)** |
| **DPS `#2`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`1,180.5`** | `1,314.0` (`Throne Sandeepsalot`) | `1:59` | `12/8/31` (`11/20`), `#1 = 13/7/31` (`8`) | `Wyrmthalak` (`16`), `Maelstrom` (`10`), **`Wild God's Favor` (`8`)** |
| **DPS `#3`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | **`1,116.9`** | `1,234.0` (`Mr Cranka`) | `2:02` | `17/32/2` (`8/20`, `#1`), `17/31/3` (`4`) | `Wyrmthalak` (`18`), `BHB` (`12`), `Maelstrom` (`5`) |
| **DPS `#4`** | **[Elemental Shaman](../classes/shaman-elemental.md)** | **`1,105.2`** | `1,183.9` (`Lifeoff Forewer`) | `2:21` | `32/11/8` (`13/20`), `#1 = 32/8/11` | `Royal Seal` (`12`), `Weakness Analyzer` (`11`), **`Vilebranch Icon` (`6`)** |
| **DPS `#5`** | **[Marksmanship Hunter](../classes/hunter-marksmanship.md)** | **`1,092.5`** | `1,229.5` (`Ketamin Kajsá`) | `2:00` | `5/41/5` (`15/20`, `#1`) | `BHB` (`19`), `Wyrmthalak` (`13`), **`Wild God's Favor` (`6`)** |
| **Tank `#1–#3`** | [Prot War](../classes/warrior-protection.md) / [Guardian](../classes/druid-guardian.md) / [Prot Pal](../classes/paladin-protection.md) | **`741.7`** / `730.9` / `622.4` | **`889.4`** / `792.9` / `814.9` | `2:01–2:12` | `3/16/32` (`5`) / `9/32/10` (`18`) / **`23/28/0` (`8`, `#1`)** | `ACA` (`20` War, `16` Bear, `15` Pal), `Chained Essence` (`4` Pal) |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`1,200.1`** | **`1,377.6`** (`Nemnem Ceycey`) | `2:59` | `11/0/40` (`14/20`), `#1 = 13/0/38` | `Serenity Field` (`18`), `Blue Dragon` (`14`), `Royal Seal` (`5`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`1,069.7`** | `1,137.8` (`Sap Xp`) | `2:50` | **`17/34/0` (`9/20`, `#1`)**, `20/31/0` (`7`) | `Royal Seal` (`16`), `Serenity Field` (`16`), `Blue Dragon` (`4`) |

#### Key Mechanics & Death Traps
- **`Khalith` Has ZERO Melee & No Threat Table:** **`100%` of melee swings and `Dreadful Pierce [sp=1292327]` come from `Broodweaver Arrax` (`463.1k` HP — 50% larger HP pool than Khalith's `308.4k`!)**. **NEVER waste an off-tank chasing Khalith with 1H+Shield!** Solo-tank `Broodweaver Arrax` dragged right next to `Khalith` so melee cleave both (`Fury Warrior` `#1` overall; `Prot Warrior` beats Guardian here via `Cleave`!), and focus primary single-target DPS on `Arrax` first so both die together before `2:00` (cutting `Ruinous Blight` poison volleys from `8 → 4` and `Curative Spores` from `29 → 7`).
- **THE `11.6k` `Coiled Gallows` Instant-Execution Death Trap:** Every `~21s`, Khalith casts **`Fixate [sp=1308207]` (`1.0s` cast)** and chases that player. **If Khalith touches her Fixate target in melee range**, she immediately begins a `4.0s` **`Coiled Gallows [sp=1308194]`** cast, sealing the victim inside an **`11,635` HP `Coiled Gallows` cocoon** that ticks `[sp=1292098]` for `400–590/s` (`708/s` if the player popped `Death Wish`!) and **instantly executes the victim via `Environment [sp=0]` (`KB = -`) even from `90%` HP if not destroyed in time!** Worse, the instant she cocoons someone, she **immediately `Fixates` the next player `<0.25s` later**—meaning clumped melee trigger a **6-second chain-trap wipe cascade** (wrapping 5–6 players in 33 seconds, including incapacitating your tank inside an unbroken cocoon so `Arrax` one-shots clothies!).
  - **Execution Rule:** Kite every `Fixate` at range on the `1.0s` cast bar (`Dash`, `Sprint`, `Vanish`, `Divine Shield`). If anyone gets wrapped, **ALL ranged + free melee hard-swap immediately** with front-loaded direct burst (`Aimed`/`Arcane`, `Hemo + Evis`, `Shadow Bolt`—**never** waste 5m `Curse of the Elements`, 30s `Siphon Life`, or `6s`-delay `Death Mark` on an 11.6k cocoon!) to delete it in `<5s`.
- **Strict `25.5s` `Ruinous Blight` Poison Timer:** Drop **`Poison Cleansing Totem`** within `1–2s` of every `Ruinous Blight` wave (then re-cast `Totemic Call` so `Windfury` returns!) and pre-roll `Abolish Poison` `2s` ahead of each wave.

#### Top-20 Talent, Trinket & Gear Swaps
- **BEAST BOSS — Massive `Wild God's` Trinket Surge:** Both bosses are **Beasts**! **`Wild God's Blessing [item=291869]`** (`+53` SP vs Beasts) surges `+23–34pp` across casters (`45%` [Affliction](../classes/warlock-affliction.md), `35%` [Fire Mage](../classes/mage-fire.md), `30%` [Demonology](../classes/warlock-demonology.md) & [Balance](../classes/druid-balance.md)), while **`Wild God's Favor [item=278487]`** (`+90` AP vs Beasts) surges `+19–32pp` across physical DPS (`40%` [Subtlety](../classes/rogue-subtlety.md), `30%` [Arms](../classes/warrior-arms.md) & [MM](../classes/hunter-marksmanship.md), `25%` [Fury](../classes/warrior-fury.md)). Pair with **`Potion of Beast Slaying [item=250955 / sp=1252559]`** (`+180` AP vs Beasts `5m`) and Beast gloves (`Great-Horn Gauntlets [item=278537]`, `Godhunter Grips`)!
- **Talent Swaps:** [Survival Hunter](../classes/hunter-survival.md) shifts hard to `0/20/31` (`65%`, `+27pp`); [Protection Paladin](../classes/paladin-protection.md) shifts to offensive Shock-Prot **`23/28/0` (`40%`, `#1`)** + `Chained Essence of Eranikus [item=10455]` (`20%`); [Guardian Druid](../classes/druid-guardian.md) locks `Adaptive Combat Assistant [item=272437]` (`80%`, `+33pp`).

---

### Boss 3: Amethrax (`3484`)

- **Creature Profile:** Elemental / Crystal Single-Target Burn · **Top-20 Median Kill Time:** `1:50` · **Speed Benchmark:** `#1 Progress` `1:49`

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`1,166.0`** | **`1,278.8`** (`Mighty One`) | `1:44` | `12/8/31` (`13/20`), `#1 = 13/7/31` (`7`) | `Wyrmthalak` (`17`), **`DMC: Maelstrom` (`15`)**, `BHB` (`3`) |
| **DPS `#2`** | **[Fury Warrior](../classes/warrior-fury.md)** | **`1,055.7`** | `1,150.6` (`Davix Ragestarved`) | `1:46` | `18/33/0` (`17/20`, `#1`) | `Wyrmthalak` (`18`), `Maelstrom` (`8`), `BHB` (`7`) |
| **DPS `#3`** | **[Arms Warrior](../classes/warrior-arms.md)** | **`1,047.1`** | `1,162.6` (`Un Likely`) | `1:54` | `32/18/1` (`16/20`, `#1`) | **`Hand of Justice` (`17`)**, `Wyrmthalak` (`15`), `BHB` (`6`) |
| **DPS `#4`** | **[Assassination Rogue](../classes/rogue-assassination.md)** | **`1,043.6`** | `1,121.2` (`Rinrin Nightveil`) | `1:59` | `31/19/1` (`15/20`, `#1`) | `Wyrmthalak` (`20/20`), **`DMC: Maelstrom` (`13`)**, `Guard Capt` (`2`) |
| **DPS `#5`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | **`1,030.8`** | `1,071.4` (`Bricked Amex`) | `1:50` | **`17/33/1` (`9/20`)**, `#1 = 17/34/0` | `BHB` (`15`), `Wyrmthalak` (`15`), `Maelstrom` (`5`) |
| **Tank `#1–#3`** | [Guardian](../classes/druid-guardian.md) / [Prot War](../classes/warrior-protection.md) / [Prot Pal](../classes/paladin-protection.md) | **`749.4`** / `581.4` / `500.4` | **`845.7`** / `709.4` / `638.4` | `1:48–2:01` | **`8/33/10` (`11`)** / `1/18/32` (`6`) / `0/35/16` (`12`) | **`BHB` (`20/20` Bear)** + `Behemoth` (`13`), `ACA` (`17` War/Pal) |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`1,148.6`** | **`1,288.5`** (`Am Mm`) | `2:04` | `11/0/40` (`10/20`, `#1`), `13/0/38` (`6`) | `Serenity Field` (`18`), `Blue Dragon` (`16`), `Royal Seal` (`5`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`1,096.0`** | `1,213.9` (`Op Ti`) | `1:57` | `20/31/0` (`12/20`, `#1`), `17/34/0` (`7`) | `Royal Seal` (`14`), `Serenity Field` (`14`), `Blue Dragon` (`7`) |

#### Key Mechanics & Death Traps
- **Pure Single-Target Patchwerk Sprint (`~1:45–1:55`):** Amethrax is Barrow Deeps' cleanest single-target parse benchmark—zero add clutter and modest total tank damage (`~490` DTPS, completely solo-tankable). Every single melee class competes purely on uptime, cooldown alignment, and armor shred.
- **Tank `Shield Block` & `<20%` Execute Swap:** Prot Warriors can crush Amethrax (`709.4` `#1`) by keeping `7.5+ CPM` `Shield Block` through `100% → 20%` (erasing `11%` crushes), then popping `Shield Wall`/`Stoneshield` and swapping to Battle/Berserker Stance for `<20%` **`Execute`** (`#1` landed `12` Executes for `25.1k` / `229` DPS!).
- **Healer DPS Weaving & `Faerie Fire` Opportunity:** Because incoming raid damage is predictable and low-spike (often `50%+` overheal in geared runs), `20/31/0` [Holy Priests](../classes/priest-holy.md) weave `Holy Fire → SW:P → Smite` for **`240–405` bonus DPS** instead of wanding, while [Restoration Druids](../classes/druid-restoration.md) lock **`100%` `Faerie Fire [sp=9907]`** from `0:01` and downrank `Wild Growth R1 [sp=408120]` to avoid `60%+` overheal.
- **Trash Transition Caution:** Do NOT drag a lingering `Frost Elemental` (`87.8k`) or `Crystal Revenant` (`91.6k`) out of Amethrax's cave into the Blackmaw corridor immediately after the kill!

#### Top-20 Talent, Trinket & Gear Swaps
- **Pure ST Proc/Crit Loadouts Peak:** **`Darkmoon Card: Maelstrom [item=19289]`** jumps to `75%` (`+32pp`) on [Subtlety](../classes/rogue-subtlety.md) and `65%` (`+22pp`) on [Assassination](../classes/rogue-assassination.md); **`Hand of Justice [item=11815]`** spikes to `85%` (`+28pp`) on [Arms](../classes/warrior-arms.md); **`Blackhand's Breadth [item=13965]`** hits **`100%` (`20/20`, `+50pp`)** + **`Behemoth Bones [item=280065]`** `65%` (`+38pp`) on [Guardian Druid](../classes/druid-guardian.md); **`Heart of Wyrmthalak [item=22321]`** hits `100%` on [MM Hunter](../classes/hunter-marksmanship.md) and [Assassination](../classes/rogue-assassination.md); **`Draconic Infused Emblem [item=22268]`** hits `90%` on [Arcane Mage](../classes/mage-arcane.md); and **`Royal Seal [item=18467]`** hits `90%` on [Affliction](../classes/warlock-affliction.md) & [Destruction](../classes/warlock-destruction.md).
- **Elemental Racial & Pet Tech:** **Skyborne** `Elemental Insight [sp=1259707]` (`+5%` vs Elementals) and `Flamebreak Talisman [item=280071]` (`+66` Agi near Elementals) shine; `Arcanite Dragonling [item=16022]` won `#1` [Feral Druid](../classes/druid-feral.md) (`1,113.1`); **Enhancement Shamans** shift to `17/33/1` (`45%`) / `17/34/0` (`#1`) for pure single-target scaling.

---

### Boss 4: Elder Tangleclaw (`3486`)

- **Creature Profile:** High-Pace Add Cleave (`Raging Rumblers`) + 4 Elemental Totems · **Top-20 Median Kill Time:** `1:59` · **Speed Benchmark:** `#1 Progress` `1:30`

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | **`1,434.2`** | `1,699.9` (`Kluri Fix`) | `1:37` | `17/32/2` (`9/20`, `#1`), `17/33/1` (`6`) | `Wyrmthalak` (`20/20`), `BHB` (`9`), `Maelstrom` (`5`), `Eranikus` (`2`) |
| **DPS `#2`** | **[Fury Warrior](../classes/warrior-fury.md)** | **`1,243.1`** | `1,596.4` (`Bobin Deck`) | `1:33` | `18/33/0` (`16/20`, `#1`) | `Wyrmthalak` (`18`), `HoJ` (`8`), `BHB` (`6`), **`Battle Chicken` (`4`)** |
| **DPS `#3`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`1,213.2`** | `1,410.5` (`Stynkfist Prime`) | `1:41` | **`13/7/31` (`10/20`)**, `#1 = 12/8/31` (`9`) | **`Royal Seal` (`14`)**, `Wyrmthalak` (`13`), `BHB` (`4`) |
| **DPS `#4`** | **[Arcane Mage](../classes/mage-arcane.md)** | **`1,209.1`** | **`1,744.5`** (`Peew Peew`) | `2:05` | `32/16/3` (`19/20`, `#1`) | `Draconic` (`11`), `Eye` (`8`), `Weakness` (`7`), `Vilebranch` (`#1`) |
| **DPS `#5`** | **[Retribution Paladin](../classes/paladin-retribution.md)** | **`1,163.5`** | `1,428.1` (`Aa Oo`) | `1:39` | `12/8/31` (`17/20`), `#1 = 23/0/28` | `Wyrmthalak` (`14`), `BHB` (`9`), `HoJ` (`5`), **`Eranikus` (`3`)** |
| **Tank `#1–#3`** | **[Prot Pal](../classes/paladin-protection.md) (`#11` Overall!)** / [Prot War](../classes/warrior-protection.md) / [Guardian](../classes/druid-guardian.md) | **`1,016.0`** / `847.2` / `793.6` | **`1,502.0`** / `1,053.2` / `843.7` | `1:55–2:05` | `0/35/16` (`13`) / `3/16/32` (`6`) / `9/32/10` (`17`) | **`Defender's Grip` (`8` Pal)** + `Eranikus` (`3`), `ACA` (`15` War, `16` Bear) |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`1,077.0`** | **`1,171.2`** (`Hool Ovari`) | `2:14` | `11/0/40` (`13/20`, `#1`), `13/0/38` (`6`) | `Serenity Field` (`20/20`), `Blue Dragon` (`15`), `Royal Seal` (`4`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`1,007.2`** | `1,111.8` (`Twix Candy`) | `1:52` | `20/31/0` (`9/20`), `#1 = 19/32/0` (`5`) | `Royal Seal` (`15`), `Serenity Field` (`14`), `Blue Dragon` (`5`) |

#### Key Mechanics & Death Traps
- **`Water Totem` & `Crushing Waters [sp=1301177]` Priority Trap:** Elder Tangleclaw summons 4 Elemental Totems (`Water`, `Earth`, `Wind`, `Fire Totem`). **ALL 4 Totems are IMMUNE to pure AoE (`Whirlwind`, `Consecration`)**—resulting in `53` wasted `Whirlwind` `Immune` hits and `143` immune `Consecration` ticks if players blindly AoE them! Worse, leaving **`Water Totem`** alive traps raiders inside **`Crushing Waters [sp=1301177]`**—a crippling `~14.5s` stun/incapacitate pulsing `515` Frost damage per tick (`9.3k` over two CCs, interrupting long casts like `3.48s` `Sniper Shot`!).
  - **Execution Rule:** **Hard-kill `Water Totem` FIRST** using fast single-target hits/instants (`Auto Shot` + `Arcane Shot`, `Stormstrike`/`Earth Shock`, `Cleave` [which DOES hit totems at `2.00` hits/cast!], `Lightning Bolt`)—never cast slow channels while `Water Totem` is up!
- **`Raging Rumblers` AoE/Reflect Parsing Fiesta:** Unlike the totems, **`Raging Rumblers`** are fully vulnerable to AoE! Stack them directly on Elder Tangleclaw:
  - **[Protection Paladin](../classes/paladin-protection.md) rockets to `#11` OVERALL DPS (`1,016.0` med / `1,502.0` `#1`!)** via `Consecration` + `Skullflame Shield` (`175` DPS alone!) + `Retribution Aura` (`3,080` reflect damage—NEVER drop `Ret Aura` here!) + `Defender's Grip Stabilizer [item=272440]` (`40%`).
  - **Offensive `Retaliation [sp=20230]` Cheese:** Warriors ([Protection](../classes/warrior-protection.md) & [Fury](../classes/warrior-fury.md)/[Arms](../classes/warrior-arms.md)) swap to Battle Stance for `Retaliation` while tanking/cleaving Rumblers (`#1` Prot War `Gillas Vibes` gained **`+96.3` DPS / `8,129` damage** from 19 counterattacks!).
  - **Warlock/Hunter/Mage AoE Discipline:** Skip multi-tab `Curse of the Elements` (`#1` Affliction cast `1` `CoE` and dumped **`79k` `Hellfire`**!); Hunters weave **in-combat `Explosive Trap [sp=14317]` + `Volley [sp=14295]` + `Goblin Sapper`** (`#1` MM gained `82k` from Traps/Volley/Sapper; [Survival](../classes/hunter-survival.md) jumps to `#7` overall at `1,086.1` med!); [Arcane Mage](../classes/mage-arcane.md) hits the **highest `#1` parse on the boss (`1,744.5` DPS)**.
- **Cooldown Trap for Healers:** Resto Druids should **NOT** burn `Innervate` late (`>1:10`) on Tangleclaw if routing Chillhowl next—otherwise its `360s` CD stays locked out for the entire Chillhowl pull!

#### Top-20 Talent, Trinket & Gear Swaps
- **`Royal Seal of Eldre'Thalas [item=18465]` Surges `+32–38pp` Across All 3 Rogue Specs:** `70%` [Subtlety](../classes/rogue-subtlety.md), `60%` [Assassination](../classes/rogue-assassination.md), `50%` [Combat](../classes/rogue-combat.md).
- **AoE Burst Trinkets:** **`Chained Essence of Eranikus [item=10455]`** spikes on [Retribution](../classes/paladin-retribution.md) (`15%`), [Prot Paladin](../classes/paladin-protection.md) (`15%`), [Enhancement](../classes/shaman-enhancement.md) (`10%`), and `#1` [Arms](../classes/warrior-arms.md) (`1,413.9`); **`Gnomish Battle Chicken [item=10725]`** hits `20%` on [Fury](../classes/warrior-fury.md); **`Hand of Justice [item=11815]`** jumps to `80%` on Arms (`+23pp`).
- **Tank Swaps:** `Defender's Grip Stabilizer [item=272440]` hits `40%` (`+24pp`) on Prot Paladin; `Adaptive Combat Assistant [item=272437]` (`80%`, `+33pp`) + `Heart of Wyrmthalak [item=22321]` (`60%`, `+26pp`) surge on Guardian Druid.

---

### Boss 5: Chillhowl (`3491`)

- **Creature Profile:** Fast **Beast** Sprint (`531.2k` HP) · **Top-20 Median Kill Time:** **`1:22`** *(Fastest boss in Barrow Deeps!)* · **Speed Benchmarks:** `#1 Progress` `1:18.3` / `#3 TØXIC` **`1:17`** *(routed 2nd!)*

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`1,280.1`** | **`1,402.2`** (`Sqwurrell Femboy`) | `1:19` | **`13/7/31` (`10/20`, `#1`)**, `12/8/31` (`5`) | `Wyrmthalak` (`15`), `Maelstrom` (`7`), **`Wild God's Favor` (`6`)** |
| **DPS `#2`** | **[Fury Warrior](../classes/warrior-fury.md)** | **`1,169.5`** | `1,317.0` (`Kharu Worldbreaker`) | `1:20` | `18/33/0` (`18/20`, `#1`) | `Wyrmthalak` (`16`), `Maelstrom` (`7`), **`Battle Chicken` (`6`, `#1`!)**, **`Wild God's Favor` (`5`)** |
| **DPS `#3`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | **`1,107.2`** | `1,310.8` (`Benny Bomba`) | `1:22` | **`17/33/1` (`9/20`, `#1`)**, `17/31/3` (`5`) | **`BHB` (`16`)**, `Wyrmthalak` (`16`), `Maelstrom` (`3`) |
| **DPS `#4`** | **[Assassination Rogue](../classes/rogue-assassination.md)** | **`1,089.8`** | `1,162.8` (`Drema Weaver`) | `1:29` | `31/19/1` (`16/20`, `#1`) | `Wyrmthalak` (`18`), `Maelstrom` (`10`), **`Wild God's Favor` (`4`)** |
| **DPS `#5`** | **[Arms Warrior](../classes/warrior-arms.md)** | **`1,058.0`** | `1,231.8` (`Ahl Aundoh`) | `1:32` | `32/18/1` (`18/20`, `#1`) | `Wyrmthalak` (`17`), `HoJ` (`10`), `Maelstrom` (`7`) |
| **Tank `#1–#3`** | [Guardian](../classes/druid-guardian.md) / [Prot War](../classes/warrior-protection.md) / [Prot Pal](../classes/paladin-protection.md) | **`754.1`** / `681.6` / `569.6` | `807.0` / **`812.4`** / `712.3` | `1:21–1:25` | `9/32/10` (`14`) / **`1/18/32` (`5`, `#1`)** / `0/35/16` (`9`) | `ACA` (`16` across all 3 tanks!), `Wild God's Blessing` (`3` Pal) |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`1,239.2`** | **`1,534.5`** (`Bid Doublezug`) | `1:28` | `11/0/40` (`9/20`, `#1`), `13/0/38` (`7`) | **`Blue Dragon` (`18/20`)**, `Serenity Field` (`14`), `Royal Seal` (`7`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`1,094.9`** | `1,266.1` (`Daddy Doodle`) | `1:20` | `20/31/0` (`12/20`, `#1`), `17/34/0` (`4`) | `Serenity Field` (`14`), `Royal Seal` (`11`), `Blue Dragon` (`8`) |

#### Key Mechanics & Death Traps
- **THE `Deepscar Seer` WCL PARSE-STRIP TRAP (CRITICAL PULL RULE!):** Right outside Chillhowl's room stands a **`151k` HP `Deepscar Seer`**. If anyone body-pulls Chillhowl while `Deepscar Seer` is still alive:
  1. `Deepscar Seer` casts **`Fury of the Deep Scar [sp=1300595]`** repeatedly (buffing Chillhowl directly!) plus **`Regrowth [sp=1300581]`** heals, burning `~40s` of combat and 7+ kicks/purges.
  2. **Warcraft Logs EXCLUDES 100% of damage dealt to `Deepscar Seer` from Chillhowl boss parses** while leaving all `~40s` in everyone's DPS denominator—instantly erasing `~22–25%` of the raid's parse DPS and stretching the fight past `2:40`!
  - **Fix:** Always kill `Deepscar Seer` **100% dead** in its own trash fight (`~33s`), reset, then solo-pull Chillhowl cleanly.
- **Mandatory `Frost Resistance Aura [sp=19898]` & 1-Phase `<1:25` Burn:** Killing Chillhowl in `~1:18–1:25` restricts the entire encounter to **1 `Frigid Squall [sp=1302882]` / `Blizzard [sp=1311628]`** and **1 `Furious Smash [sp=1304936]`** (vs. **3× as much raid AoE** on `2:30+` pulls: `64.4k` vs `18.2k` Blizzard damage and `83.5k` vs `29.0k` `Stalagmite Upheaval`!). Turning on **`Frost Resistance Aura`** jumps raid Blizzard mitigation from **`8.1% → 22.0%`**!
- **Lethal Frost Combo (`Furious Smash → Snowdrift → Upheaval`):** `Furious Smash` (`~2.6k` AoE) applies **`Snowdrift [sp=1305338]`** `0.07s` later (`1,375`/2s Frost DoT/trap). Dodge **`Stalagmite Upheaval [sp=1305105/1302989]`** ground spikes and **`Snowlder Toss [sp=1302846]`** (`3,535` boulder) immediately—never stand in `Blizzard` channeling regen! Use **`Minor Speed`** boots, `Sprint`, `Escape Artist`, `Barkskin [sp=22812]`, and `Blessing of Freedom` to stay mobile. Tanks MUST be **crit-immune** (Chillhowl melee crits hit `1,600+`).
- **`#3 TØXIC` Speedrun Option — Routing Chillhowl 2nd (`1:17` Kill!):** Routing `Well of Sorrow (1st) → Frost Giant + Deepscar Seer → Chillhowl (2nd)` lets 3-minute cooldowns popped on Well come right back up for Chillhowl with fresh consumables and eliminates the `75–89s` Tangleclaw dead-end backtrack!

#### Top-20 Talent, Trinket & Gear Swaps
- **#1 BEAST SPRINT IN ZONE 3003:**
  - **`Wild God's Blessing [item=291869]`** (`+53` SP vs Beasts) hits **`55%` (`+44pp`!) on [Affliction Warlock](../classes/warlock-affliction.md)**, `30%` on [Balance Druid](../classes/druid-balance.md) (paired with `Idol of the Wild Court [item=278460]`), `20%` on [Shadow Priest](../classes/priest-shadow.md), `15%` on [Prot Paladin](../classes/paladin-protection.md), and won **`#1` [Fire Mage](../classes/mage-fire.md)** (`1,169.0` w/ `Arcanite Dragonling`)!
  - **`Wild God's Favor [item=278487]`** (`+90` AP vs Beasts) hits `30%` on [Combat](../classes/rogue-combat.md) & [Subtlety](../classes/rogue-subtlety.md), `25%` on [Fury](../classes/warrior-fury.md) & [MM](../classes/hunter-marksmanship.md), `20%` on [Assassination](../classes/rogue-assassination.md) & [Feral](../classes/druid-feral.md). Pair with **`Potion of Beast Slaying [item=250955 / sp=1252559]`** (`+180` AP `5m`)!
- **`Gnomish Battle Chicken [item=10725]` Peaking Across Zone 3003:** Because the `~1:20` kill gives near-100% `Battle Squawk [sp=23060]` (`+5%` party attack speed!) coverage, `Battle Chicken` surges to **`30%` (`6/20`, `#1`!) on Fury**, `20%` on Feral, `15%` on Survival, and `10%` on Subtlety, Enhancement, & Prot Paladin!
- **Healer Swaps:** `Darkmoon Card: Blue Dragon [item=19288]` surges to **`90%` (`18/20`)** on Resto Druid; `Serenity Field [item=272439]` hits `95%` (`+23pp`) on [Discipline Priest](../classes/priest-discipline.md); **`Burst of Knowledge [item=11832]`** hits `50%` on [Holy Paladin](../classes/paladin-holy.md).

---

### Boss 6: Torment of the Sayaad (`3485`)

- **Creature Profile:** Dual-Boss **Demons** — `Darlissa` + `Ravus` (BOTH Demons!) · **Top-20 Median Kill Time:** `1:40` · **Speed Benchmark:** `#1 Progress` `1:35` *(routed 6th!)*

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Fury Warrior](../classes/warrior-fury.md)** | **`1,242.2`** | `1,325.9` (`Tarcin Protfury`) | `1:34` | `18/33/0` (`17/20`, `#1`) | `Wyrmthalak` (`18`), `HoJ` (`8`), `Maelstrom` (`7`), `BHB` (`6`, `#1`) |
| **DPS `#2`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`1,193.8`** | `1,306.1` (`Sqwurrell Femboy`) | `1:36` | `12/8/31` (`11/20`), `#1 = 13/7/31` (`7`) | `Wyrmthalak` (`17`), `Maelstrom` (`7`), `Royal Seal` (`6`), `Chicken` (`3`) |
| **DPS `#3`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | **`1,088.5`** | `1,180.8` (`우직한 그대`) | `1:31` | **`17/31/3` (`7/20`, `#1`)**, `17/32/2` (`6`) | `Wyrmthalak` (`16`), `BHB` (`11`), `Maelstrom` (`7`) |
| **DPS `#4`** | **[Arms Warrior](../classes/warrior-arms.md)** | **`1,087.0`** | **`1,405.4`** (`Jelõrd Wrath`) | `1:40` | `32/18/1` (`16/20`, `#1`) | `Wyrmthalak` (`17`), `HoJ` (`8`), `Maelstrom` (`7`) |
| **DPS `#5`** | **[Affliction Warlock](../classes/warlock-affliction.md)** | **`1,029.7`** | `1,095.8` (`Dakmah Darkuk`) | `1:59` | `35/11/5` (`20/20`, `#1`) | **`Royal Seal` (`19/20`)**, **`Weakness Analyzer` (`19/20`)** |
| **Tank `#1–#3`** | **[Prot War](../classes/warrior-protection.md) (`#17` Overall!)** / [Prot Pal](../classes/paladin-protection.md) / [Guardian](../classes/druid-guardian.md) | **`845.0`** / `767.9` / `740.4` | **`1,005.4`** / `998.8` / `811.1` | `1:35–1:51` | `3/16/32` (`9`, `#1`) / `0/35/16` (`8`) & `23/28/0` (`6`, `#1`) / `9/32/10` (`15`) | `ACA` (`18` War, `17` Bear, `14` Pal), **`Royal Seal` (`14` War)** |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`1,186.4`** | **`1,309.2`** (`Absolute Yewnit`) | `2:18` | `11/0/40` (`12/20`, `#1`), `13/0/38` (`6`) | `Serenity Field` (`17`), `Blue Dragon` (`14`), `Royal Seal` (`7`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`1,126.2`** | `1,259.6` (`Gn Drückeberger`) | `1:45` | `20/31/0` (`10/20`, `#1`), `17/34/0` (`6`) | `Serenity Field` (`17`), `Royal Seal` (`13`), `Blue Dragon` (`5`) |

#### Key Mechanics & Death Traps
- **STACK `Ravus` + `Darlissa` INSIDE `Windfury Totem` RANGE (2-Target Cleave Showcase!):** Never split-tank `Ravus` and `Darlissa` across the room! Splitting `Ravus` >30y away deletes `Windfury Totem` procs on the tank and turns off every 2-target cleave ability in the raid. When stacked tightly together:
  - **[Fury Warrior](../classes/warrior-fury.md)** (`#1` med `1,242.2`) and **[Arms Warrior](../classes/warrior-arms.md)** (`#1` parse `1,405.4`!) pump `Whirlwind`, `Sweeping Strikes`, and `Cleave` (`#1` Fury `46.2k` `Cleave` damage!).
  - **[Protection Warrior](../classes/warrior-protection.md)** (`#1` tank at `845.0` med / `1,005.4` `#1`!) pumps `50` `Cleaves` (`43.9k` dmg) + **`Retaliation [sp=20230]`** (`+70.5` DPS on `#1 Dowser War`!).
  - **[Marksmanship Hunter](../classes/hunter-marksmanship.md)** (`#6`, `999.5` med / `1,214.3` `#1`) replaces **100% of `Aimed Shots` with shared-CD `Multi-Shot [sp=2643]`** (`1,973`/cast across both bosses = `+80` DPS!).
  - **[Combat Rogue](../classes/rogue-combat.md)** (`Blade Flurry`) overtakes Assassination here (`972.0` vs `#12`), and **[Affliction Warlock](../classes/warlock-affliction.md)** surges to **`#5` overall** by multi-dotting both Demons (`Bane of Doom` coexists with `Curse of the Elements`!).
- **`Primal Attraction [sp=1292376]` Mind Control Trap & Friendly-Fire Discipline:** Periodically charms raiders. Assign instant CC (`Hammer of Justice`, `Psychic Scream`, `Polymorph`) and **instant `Dispel Magic [sp=988]`** whenever a charmed Paladin lands a `6.0s` `Hammer of Justice [sp=10308]` onto your healers! **CRITICAL:** Do NOT cleave, `Overpower`, `Judge`, or `Serpent Sting` mind-controlled teammates (wasted non-scoring friendly-fire damage + lingering DoTs that force healer Cleanse GCDs after MC breaks). `Barkskin [sp=22812]` can be pressed even while charmed/incapacitated!

#### Top-20 Talent, Trinket & Gear Swaps
- **100% DEMON SLAYING BONANZA:**
  - **`Potion of Demon Slaying [item=9224 / sp=11406]` (`+265` AP vs. Demons for `5m`!):** Pre-pot on **ALL physical DPS & Warrior/Bear tanks** (`#1` Prot War, `#1` Fury, `#1` Ret, `#1` Enh, `#1` Combat all run it!).
  - **Demon-Specific Gear:** **[Retribution](../classes/paladin-retribution.md) & [Prot Paladins](../classes/paladin-protection.md)** spam **`Exorcism [sp=10314]`** from `0:00` + **`Holy Wrath [sp=10318]`**; **[Feral Druid](../classes/druid-feral.md)** equips **`Idol of Primal Attraction [item=278969]`** (`+3s` Rake per Shred vs Demons = permanent Rake!); melee equip **`Quel'Shalla, the Perfect Darkness [item=276786]`** (`+120` AP proc vs Demons), `Vaelorian's Clutches [item=278264]`, and **`Right Tusk of Umbrinoth [item=280573]`** once looted; **[Balance Druid](../classes/druid-balance.md)** swaps `Darlissa's Embrace [item=278964]` / `4pc T1` (`+35` SP vs Demons).
- **Trinket & Talent Shifts:** **`Royal Seal`** surges across casters/tanks/hunters (`95%` Affliction, `95%` Elemental, `90%` Demo, `70%` Prot War, `35%` BM & MM Hunters); **`Draconic Infused Emblem [item=22268]`** hits `95%` (`+24pp`) on Arcane Mage; **`Eye of the Beast [item=13968]`** hits `80%` on Shadow Priest; **`Survival Hunter`** locks `0/20/31` (`60%`, `#1`); **`Enhancement`** shifts to `17/31/3` (`35%`, `#1`).

---

### Boss 7: Del'lynar Songwood (`3487`)

- **Creature Profile:** Elf Boss · Strict `1:43` 1-Cycle DPS Race + Immunity & Movement Check · **Top-20 Median Kill Time:** `2:19` · **Speed Benchmark:** `#1 Progress` **`1:54.0`** *(skipped Wall #2!)*

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`959.3`** | **`1,001.8`** (`Stynkfist Prime`) | `1:52` | `12/8/31` (`11/20`, `#1`), `13/7/31` (`6`) | **`Royal Seal` (`19/20` — `+62pp`!)**, `Wyrmthalak` (`11`), `Maelstrom` (`8`) |
| **DPS `#2`** | **[Assassination Rogue](../classes/rogue-assassination.md)** | **`834.8`** | `863.9` (`Ed Ed`) | `2:30` | `31/19/1` (`14/20`, `#1`) | `Wyrmthalak` (`17`), **`Royal Seal` (`10/20`)**, `Maelstrom` (`6`) |
| **DPS `#3`** | **[Affliction Warlock](../classes/warlock-affliction.md)** | **`826.4`** | `884.3` (`Kyzny Limpbunny`) | `2:19` | `35/11/5` (`20/20`, `#1`) | `Weakness Analyzer` (`19/20`), `Royal Seal` (`16/20`), `Vilebranch` (`2`) |
| **DPS `#4`** | **[Fury Warrior](../classes/warrior-fury.md)** | **`822.8`** | `901.4` (`Worstclass Warrior`) | `1:59` | `18/33/0` (`18/20`, `#1`) | `Wyrmthalak` (`17`), `Maelstrom` (`8`), `BHB` (`8`) |
| **DPS `#5`** | **[Feral Druid](../classes/druid-feral.md)** | **`816.4`** | `943.3` (`Po Ot`) | `2:08` | `9/32/10` (`12/20`, `#1`), `8/33/10` (`6`) | `BHB` (`18`), **`Behemoth Bones` (`14/20`)**, `Chicken` (`2`) |
| **Tank `#1–#3`** | [Guardian](../classes/druid-guardian.md) / [Prot War](../classes/warrior-protection.md) / [Prot Pal](../classes/paladin-protection.md) | **`540.3`** / `418.2` / `386.0` | **`715.7`** / `488.3` / `490.4` | `2:17–2:27` | `9/32/10` (`10`) & `8/33/10` (`10`) / `3/16/32` (`8`) / **`23/28/0` (`9`)** | `BHB` (`17` Bear) + `Behemoth` (`10`), `ACA` (`16` War, `17` Pal) |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`917.4`** | `1,017.6` (`Quick Life`) | `2:49` | `11/0/40` (`8/20`), `18/0/33` (`6`), `#1 = 15/0/36` | `Serenity Field` (`15`), `Blue Dragon` (`12`), `Royal Seal` (`4`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`861.3`** | **`1,031.7`** (`Daddy Doodle`) | `2:28` | `20/31/0` (`9/20`, `#1`), `17/34/0` (`6`) | `Royal Seal` (`16`), `Serenity Field` (`15`), `Blue Dragon` (`4`) |

#### Key Mechanics & Death Traps
- **The `1:43` 1-Cycle DPS Cutoff (`Inexorable Advance` Immunity Wall!):** Del'lynar (`611k–636k` HP) runs a strict `62s` script: `Arcane Orb #1` (`0:23`) → `Runic Tempest` (`0:27`) → `Arcane Orb #2` (`0:45`) → **`Inexorable Advance` (`0:47.6–0:58.6`, 4 `Arcane Images` + boss marching across the room — BOSS IS 100% IMMUNE for `10.2s`!)** → `Arcane Orb #3` (`1:25`) → `Runic Tempest` (`1:28`). Pushing Del'lynar into his final **`Time Stop` (`1:43.0`) → `Open Portal` (`1:45.5–1:50.5`, `9.6s` stun)** **BEFORE `1:43.6`** (as `#1 Progress` did in `1:54.0`!) **skips `Arcane Orb #4` and the ENTIRE 2nd `Inexorable Advance` march (`1:49.7–2:00.0`)**, saving `~45s` of combat!
- **Immunity Waste Trap:** Never drop `Consecration`, `Magma Totem`, `Fire Nova`, or on-use trinkets (`Damage Sigmoid`, `Blackhand's Breadth`) into the `0:47` & `1:49` `10.2s` immunity phases (`34` immune Magma ticks / `12` immune Consecration ticks!). Pop opener burst at `0:02` (`20s` buffs finish cleanly before `0:47`!), refresh rolling DoTs (`Garrote`, `Rupture`, `Corruption`, `Moonfire`—why [Subtlety](../classes/rogue-subtlety.md), [Assassination](../classes/rogue-assassination.md), and [Affliction](../classes/warlock-affliction.md) sweep Top-3!), and snap back onto Del'lynar the instant `0:58.6` ends (`Intercept`, `Dash`, `Shadowstep`, `Minor Speed` boots — `#1 Progress` kept `96.7–97.8%` active time!).
- **Lethal 3.5-Second `Arcane Orb` Death Combo:** Touching `Arcane Orb [sp=1295764]` (`939` dmg) applies **`Arcane Vulnerability [sp=1298674]`**, which amplifies the `1.1s`-later detonation `[sp=1297881]` (`1,340`), an `Arcane Image`'s **`Inexorable Advance [sp=1297898]`** (`3,349`), and **`Overflowing Mana [sp=1297904/1297905]`** ground puddles (`~700` per `0.5s` tick)—erasing clothies in `3.5s`! Paladins can immunize Orb clumps with a `1.5s` cancelled `Divine Shield`.
- **Low-DTPS Tank Execute Window:** Del'lynar deals only `~365` combined tank DTPS—Prot Warriors swap to Battle/Berserker Stance for `~30%` of the fight to spam `Execute` + `Reckless Swings` (`#1` `488.3` DPS!).

#### Top-20 Talent, Trinket & Gear Swaps
- **MASSIVE `Royal Seal of Eldre'Thalas [item=18465]` Rogue Surge:** Immunity downtime severely punishes PPM melee trinkets (`DMC: Maelstrom`), causing **`Royal Seal`** to skyrocket to **`95%` (`19/20`, `+62pp`!) on [Subtlety](../classes/rogue-subtlety.md)**, `50%` (`+32pp`) on [Combat](../classes/rogue-combat.md), and `50%` (`+28pp`) on [Assassination](../classes/rogue-assassination.md)!
- **Elf Boss & Other Swaps:** Del'lynar is an **Elf**, making **`Prism of Duality [item=278304]`** (`3×` vs Elves) elite for [Balance](../classes/druid-balance.md), [Fire](../classes/mage-fire.md), and [Arcane](../classes/mage-arcane.md) casters! **`Behemoth Bones [item=280065]`** surges to `70%` on [Feral](../classes/druid-feral.md) & `50%` on [Guardian](../classes/druid-guardian.md); [Prot Paladin](../classes/paladin-protection.md) shifts to **`23/28/0` (`45%`, `+21pp`)**; `Second Wind [item=11819]` hits `40%` on [Discipline Priest](../classes/priest-discipline.md).

---

### Boss 8: Sonya Darkhallow (`3490`)

- **Creature Profile:** Elf/Humanoid Multi-Phase Endurance Boss (`~4:25`) + `Avatar of Vengeance` (`228.8k` HP) · **Top-20 Median Kill Time:** `4:25` · **Speed Benchmark:** `#1 Progress` **`3:42.8`**

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`858.1`** | **`897.2`** (`Nameless One`) | `4:19` | `12/8/31` (`11/20`, `#1`), `13/7/31` (`8`) | `Wyrmthalak` (`19`), **`Royal Seal` (`19/20` — `+62pp`!)** |
| **DPS `#2`** | **[Assassination Rogue](../classes/rogue-assassination.md)** | **`797.5`** | `861.1` (`Taykee Fdnu`) | `4:26` | `31/19/1` (`15/20`, `#1`) | `Wyrmthalak` (`15`), **`Royal Seal` (`13/20` — `+43pp`!)**, `Maelstrom` (`5`) |
| **DPS `#3`** | **[Arms Warrior](../classes/warrior-arms.md)** *(Beats Fury!)* | **`765.9`** | `809.9` (`Hayko Elem`) | `4:32` | `32/18/1` (`16/20`, `#1`) | `Wyrmthalak` (`16`), `HoJ` (`14`), `BHB` (`5`) |
| **DPS `#4`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | **`759.9`** | `812.6` (`Saluri Sael`) | `4:16` | **`17/34/0` (`6/20`)**, `#1 = 17/32/2` (`5`) | `Wyrmthalak` (`17`), `BHB` (`14`), `Maelstrom` (`6`) |
| **DPS `#5`** | **[Combat Rogue](../classes/rogue-combat.md)** | **`754.0`** | `850.2` (`Woozle Nightstriker`) | `4:44` | `21/30/0` (`17/20`, `#1`) | `Wyrmthalak` (`18`), **`Royal Seal` (`9/20`)**, `Maelstrom` (`6`) |
| **Tank `#1–#3`** | [Guardian](../classes/druid-guardian.md) / [Prot War](../classes/warrior-protection.md) / [Prot Pal](../classes/paladin-protection.md) | **`538.5`** / `389.0` / `339.1` | **`613.2`** / `485.7` / `409.9` | `4:10–4:31` | `9/32/10` (`12`) / `3/16/32` (`7`, `#1`) / `0/35/16` (`13`) | `BHB` (`17` Bear) + `Behemoth` (`13`), `ACA` (`17` War) + `Royal Seal` (`13` War) |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`947.5`** | **`1,069.9`** (`Szambo Bloom`) | `5:05` | **`18/0/33` (`7/20`)**, `11/0/40` (`6`), `#1 = 13/0/38` | `Serenity Field` (`17`), `Blue Dragon` (`14`), `Royal Seal` (`6`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`890.4`** | `979.0` (`Nych Eia`) | `4:27` | `20/31/0` (`10/20`, `#1`), `17/34/0` (`4`) | `Royal Seal` (`11`), `Serenity Field` (`11`), `Blue Dragon` (`8`) |

#### Key Mechanics & Death Traps
- **`Grounding Totem [sp=8177]` Absorbs 50% of `Shadow Strike` Tank-Busters!** Every `30–60s`, Sonya chains **`Forceful Kick [sp=1292753]`** (`0.5s`) → `0.7s` later **`Shadow Strike [sp=1292387]`** (`~1.7k` hit + `~7.7k` Shadow DoT = **`~9.2k` single-target tank-buster**!). In `#1 Progress`'s log, Shaman `Grounding Totem` **absorbed `3/6` (`50%`) of `Shadow Strikes` AND `2` `Shadow Spheres`**, slashing tank Shadow Strike damage by **`68%`** (`17.6k` vs `54.9k`) and allowing clean solo-tanking!
- **Pillar-Tanking `Guardian Effigy → Mark of the Raven` + Staying In During Darkness & `Fan of Knives`:**
  - `Guardian Effigies` cast **`Mark of the Raven [sp=1308915]`** (`3.0s` cast tracked by `[sp=1335551]`), pulsing `[sp=1310753]` for **`~1,700` Shadow/tick** on anyone who fails to break LoS.
  - **Positioning Fix:** Tank Sonya **3 yards from an Effigy LoS pillar** so melee break LoS in **1 step at `2.5s`** without losing uptime. **Stay glued to Sonya during all 3 `Enveloping/Deepening Shadows` phases** (she remains 100% hittable! `#1 Progress` melee maintained **`97.8–99.2%` active time**, whereas backing out loses `54–81s` = `~120–220` DPS!), and **heal melee straight through `Blink → Fan of Knives [sp=1292396]`** with `Prayer of Mending` + `Wild Growth`/`Chain Heal`. Ret Paladins can use a `1.5s` cancelled `Divine Shield` through `Traps of Night`.
- **`Avatar of Vengeance` (`~3:16`, `228.8k` HP) `99%` Damage Reduction Shield Trap:** When `Avatar of Vengeance` spawns, **Sonya gains `~99%` DR** until Avatar dies (`~45s`). **Hard-swap ALL single-target burst immediately**—dumping `Maelstrom Lightning Bolt`, `Stormstrike`, or `Bane of Agony` into Sonya hits for `1–26` damage!
  - **Warlock Pro Tech:** Apply **`Bane of Doom`** onto **Sonya at `~3:10`**—it ticks down through her `99%` DR phase and **detonates for full `4.4k–8.8k` at `~4:10`** right after `Avatar` dies! Keep `Avatar` stacked on Sonya while `Grounding Totem` + `Shadow Protection` soak `Spirits of Vengeance` `Shadow Spheres`. Note `Avatar` deals Shadow-melee crushes—keep `60%+` `Shield Block` + `Demo Shout` up!
- **Only Raid Boss Where [Arms](../classes/warrior-arms.md) Beats [Fury](../classes/warrior-fury.md) (`765.9` vs `742.0`):** Constant movement/LoS breaks favor 2H `Mortal Strike` / `Overpower` / bleed scaling over Fury's Flurry ramp.

#### Top-20 Talent, Trinket & Gear Swaps
- **Endurance Trinkets Dominate:** **`Royal Seal`** hits **`95%` (`19/20`, `+62pp`) on Subtlety**, `65%` (`+43pp`) on Assassination, `45%` (`+27pp`) on Combat, `90%` on Affliction, and `65%` on Prot Warrior! **`Behemoth Bones [item=280065]`** surges to **`80%` on Feral (`+31pp`)** and **`65%` on Guardian (`+38pp`)**.
- **Mana-Efficiency Pivots:** **`#1` [Enhancement Shaman](../classes/shaman-enhancement.md)** (`812.6` DPS) swaps `Magma Totem` → **`Searing Totem`** (`1/4` mana cost—`Fire Nova` still pulses identically off Searing Totem, eliminating Mana Pots so you drink offensive pots!); **`18/0/33` [Restoration Druid](../classes/druid-restoration.md)** becomes the **`#1` talent split (`35%`, `+17pp`)** for `4:30–5:05` efficiency + `Insect Swarm`.
- **Two Full `3m` Cooldown Cycles:** Pop 3-min CDs (`Death Wish`, `Rapid Fire`, `Rage of the Farseer`) at **`0:05`** AND **`3:20–3:25`** (right on `Avatar of Vengeance` burn!), and re-apply `Hunter's Mark` immediately when Phase 2 starts (`~1:05`).

---

### Boss 9: Umbrinoth (`3488`)

- **Creature Profile:** **Demon** Final Progression Boss (`2,305,255` Boss HP + `~540k` Adds = **`~2.84M` Total HP**; `2,530–2,580` Effective Raid DTPS!) · **Top-20 Median Kill Time:** **`7:50`** · **Speed Benchmarks:** `#1 Progress` **`7:31.5`** / `#2 Vexillum` **`7:31.2`** *(0 deaths in both!)*

#### Top-5 DPS, Top-2 Healers & Tank Benchmarks

| Tier / Role | Spec | Top-20 Median | `#1` Parse (`Player`) | Med Dur | Dominant Talents | Top-20 Trinkets |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **DPS `#1`** | **[Enhancement Shaman](../classes/shaman-enhancement.md)** | **`1,310.1`** | **`1,523.1`** (`Bositer Lootweaver`) | `7:49` | `17/32/2` (`9/20`, `#1`), `17/34/0` (`4`) | `Wyrmthalak` (`18`), `BHB` (`8`), `Maelstrom` (`8`) |
| **DPS `#2`** | **[Subtlety Rogue](../classes/rogue-subtlety.md)** | **`1,171.1`** | `1,275.7` (`Mighty One`) | `7:31` | `12/8/31` (`12/20`), `#1 = 13/7/31` (`7`) | `Wyrmthalak` (`19`), `Maelstrom` (`11`), **`Eranikus` (`3`)** |
| **DPS `#3`** | **[Retribution Paladin](../classes/paladin-retribution.md)** | **`1,128.0`** | `1,232.1` (`He Il`) | `7:50` | `12/8/31` (`17/20`), `#1 = 14/6/31` | `Wyrmthalak` (`14`), `ACA` (`9`), `BHB` (`6`) |
| **DPS `#4`** | **[Fury Warrior](../classes/warrior-fury.md)** | **`1,119.7`** | `1,192.2` (`Noobinours It`) | `7:48` | `18/33/0` (`19/20`, `#1`) | `Wyrmthalak` (`17`), `Maelstrom` (`6`), **`Chained Essence` (`6`)** |
| **DPS `#5`** | **[Elemental Shaman](../classes/shaman-elemental.md)** | **`1,068.0`** | `1,248.8` (`린디스 키아란`) | `8:00` | `32/11/8` (`13/20`, `#1`), `31/4/16` (`6`) | **`Royal Seal` (`17/20`)**, `Weakness` (`11`), **`Draconic` (`5`)** |
| **Tank `#1–#3`** | **[Prot Pal](../classes/paladin-protection.md) (`#1` Tank!)** / [Guardian](../classes/druid-guardian.md) / [Prot War](../classes/warrior-protection.md) | **`743.1`** / `688.6` / `627.1` | **`902.0`** / `801.8` / `674.1` | `7:45–8:02` | **`0/35/16` (`16/20`)** / `9/32/10` (`12`) / `3/16/32` (`7`) | `Defender's Grip` (`8` Pal) + `Seed` (`5`), **`Eranikus` (`9` War & `9` Bear!)** |
| **HPS `#1`** | **[Restoration Druid](../classes/druid-restoration.md)** | **`1,104.2`** | **`1,265.0`** (`Elrata Grande`) | `8:01` | **`13/0/38` (`7/20`, `#1`)**, `11/0/40` (`7`) | **`Serenity Field` (`20/20`)**, **`Blue Dragon` (`17/20`)**, `Eranikus` (`2`) |
| **HPS `#2`** | **[Holy Priest](../classes/priest-holy.md)** | **`948.3`** | `1,056.2` (`Meow Xo`) | `7:52` | `20/31/0` (`13/20`, `#1`), `17/34/0` (`5`) | **`Royal Seal` (`16/20`)**, `Serenity Field` (`15`), `Burst` (`5`) |

#### The Sparse-Spec Reality on Umbrinoth (`5 / 28` Specs Fail to Fill a Top-20 Board!)
While all 28 specs fill `n = 20` on Bosses 1–8, Umbrinoth's tight 10-man `1T / 3H / 6D` progression wall ruthlessly exposes non-meta specs:

| Sparse Spec | Logged Kills (`n`) | Median DPS / HPS | `#1` Parse | Med Dur | Why Progression Guilds Bench / Respec It on Umbrinoth |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **[Destruction Warlock](../classes/warlock-destruction.md)** | **`0 / 20` *(ZERO!)*** | — | — | — | Fire-damage resistance/immunities + inferior sustain vs. [Affliction](../classes/warlock-affliction.md) (`987.7` med, `n=20`); **0 kills server-wide**! |
| **[Discipline Priest](../classes/priest-discipline.md)** | **`7 / 20`** | `660.7` HPS | `757.6` | `8:28` | Loses `Prayer of Mending` vs. `20/31/0` [Holy Priest](../classes/priest-holy.md) (`948.3` med, `n=20`) during 14× `Rain of Chaos` waves. |
| **[Combat Rogue](../classes/rogue-combat.md)** | **`8 / 20`** | `843.6` DPS | `1,138.6` | `8:26` | Overwhelmingly outclassed by [Subtlety](../classes/rogue-subtlety.md) (`1,171.1` med, `n=20`) + `Hemorrhage` raid debuff. |
| **[Frost Mage](../classes/mage-frost.md)** | **`8 / 20`** | `721.1` DPS | `774.9` | `8:25` | Out-DPS'd by [Arcane](../classes/mage-arcane.md) (`1,023.1`, `n=20`) & [Fire](../classes/mage-fire.md) (`900.3`, `n=20`)—and even by [Prot Paladin](../classes/paladin-protection.md) (`743.1`)! |
| **[Demonology Warlock](../classes/warlock-demonology.md)** | **`14 / 20`** | `854.3` DPS | `976.2` | `8:18` | Pet survival strain under `Rain of Chaos` + `Infernal Slash`; raiders swap to [Affliction](../classes/warlock-affliction.md) (`987.7`). |

#### Full `7:31` 3-Healer Progression Blueprint (Reverse-Engineered From `#1 Progress` & `#2 Vexillum`)

1. **Pre-Pull Mandatory Checklist (`-2:00`):**
   - **Roster:** **`1 Tank`** (solo Prot Warrior w/ `Greater Stoneshield Potion [sp=17540]` OR Guardian/Prot Pal) + **`3 Healers`** + **`Shadow Priest`** (`240–249` passive VE HPS) + `5` DPS (`~6,290` Raid DPS needed for a `7:31` kill).
   - **Fire Resistance (`-200k+` Damage Mitigated!):** **`100%` Paladin `Fire Resistance Aura [sp=19900]` (`+60` FR)** + **`-2:00` pre-pot `Greater Fire Protection Potion [sp=11364]`** (`1,950–3,250` Fire absorb, freeing potion CD mid-fight!) + **`Juju Ember` (`+15` FR)**. In `#1 Progress` and `#2 Vexillum`, `+60` FR caused **`81–85%` of `Rain of Chaos` ticks and `90–96%` of `Fel Imp` `Fel Blasts` to partially resist**!
   - **Consumables:** **`Potion of Demon Slaying [item=9224 / sp=11406]`** (`+265` AP vs Demons `5m`—refresh at `5:00`!) on ALL physical DPS/tanks; **3× `Major Mana Potion [sp=17531]` + 3× `Dark/Demonic Rune`** per healer/caster (`14–24` Mana Pots + `17–18` Runes per clear in Top-2!); **`Goblin Sapper Charges` + `Dense Dynamite`** for Portal 1 Imps.

2. **Core 4-Ability Rotational Loop (`0:00 → 7:31`):**
   - **`Infernal Slash [sp=1295903 → 1295687]` (every `~18–21s`, 1st @ `0:11`):** Hits tank + cleaves `6–7` raiders (`~1,550` unmitigated; `19%` of fight damage). Keep clothies `>75%` HP before every `Rain of Chaos`.
   - **`Marks of the Legion [sp=1296016]` (every `~40s`: `0:16, 0:56, 1:41, 2:21, 3:04, 3:47, 4:27, 5:08, 5:55, 6:35, 7:15`):** Simultaneously applies **1 Curse (`Mark of Doom [sp=1295704]`**, detonates `2,000+` if left!) + **1 Magic (`Mark of Chaos [sp=1295767]`**, ticks `~260/s`). **HARD DISPEL SPLIT (`<2s`!):** Druid/Mage = instant `Remove Curse` (`Mark of Doom`); Priest/Paladin = instant `Dispel Magic`/`Cleanse` (`Mark of Chaos`).
   - **`Rain of Chaos [sp=1295719 → 1295722]` (every `~31–32s`, `53%` of ALL fight damage = `~615k`!):** `6.0s` raid-wide firestorm (`~12` ticks × `355` = `~4,300`/player every `32s`!). `5s` pre-call: Holy Priest blankets `PW:Shield` (`110` casts in Progress!) + `PoM` + `Prayer of Healing`; Resto Druid pre-rolls `Rejuv` + `Wild Growth` on tick 1; 3rd Healer spot-flashes casters.
   - **`Infernal → Hellfire [sp=1295874]` (every `40–80s`):** Shift immediately out of ground Infernal radius.

3. **Phase-by-Phase `Nether Tear` Portal Execution (`~540k` Total Add HP):**
   - **Portal 1 (`~1:18` / `80%` HP — `Nether Tear [sp=1295984]`): `Fel Imp` Swarm (`~293k` HP @ `1:31`):** Ret Paladin briefly toggles **`Righteous Fury` + `Consecration`** alongside the main tank to snap Imp threat off healers (`96%` resisted on plate!), stack on Umbrinoth, and delete before `2:08` with `Sappers`, `Dynamite`, `Fire Nova`/`Magma`, `Whirlwind`/`Cleave`, `Hurricane`, and `Explosive Trap + Volley`. **CRITICAL (`2:05–2:40`):** Interrupt/stun any surviving Imp casting **`Phase Explosion [sp=1296425]`** (`1.5s` cast, `2,400` AoE wipe burst!).
   - **Portal 2 (`~3:00` / `60%` HP — `Nether Tear [sp=1296468]`): `1× Enraged Felguard` (`~42k` HP, `~0%` Armor):** Stun (`HoJ`/`Concussion Blow`) before its `~3:08` tank **`Stun [sp=9179]`** and hard-swap delete in `<12s`. Pop 3-min DPS CDs #2 + healer `Innervate #1`/`Mana Tide` in the quiet `3:30–4:30` window.
   - **Portal 3 (`~4:35` / `40%` HP — `Nether Tear [sp=1296469]`): `4× Felhunters` (`~84k` HP):** Hit for only `~90` melee, **but channel `Fel Infusion [sp=1296695]` (`+6,000` heal EACH to Umbrinoth = `24k`!)**. Immediately stack and cleave all 4 down on top of Umbrinoth!
   - **Portal 4 — Endgame Burn (`~6:06` / `20% → 0%` — Triple `Nether Tear` + `Might of the Legion [sp=1295981]` + `Cave In [sp=1295983]` @ `~6:28`):** Spawns `1× Enraged Felguard` + `4× Felhunters` (`6:11`) + `Fel Imps` (`6:23`). **Exact Winning Call:** (1) Hard-kill **ONLY the `Enraged Felguard` (`42k` HP)** so it cannot stun the tank; (2) Fear/Frost Trap/cleave the Felhunters; (3) Dodge the `4.0s` **`Cave In`**; (4) **IGNORE the `6:25` Fel Imp wave completely**—solo tank pops `Greater Stoneshield + Last Stand + Shield Wall` holding Imp aggro with `Shout + Thunder Clap`, everyone burns 3rd 3-min CDs + `Recklessness`, and Umbrinoth dies at `~7:31` before Imp Wave #2 reaches `Phase Explosion`!

#### Top-20 Talent, Trinket & Gear Swaps (Largest Gear Shift in Barrow Deeps!)
- **`Chained Essence of Eranikus [item=10455]` (`10m` CD fits an `8m` fight!) Explodes Across 10 Specs:** **`62%` (`5/8`, `+60pp`) Combat**, **`45%` (`+39pp`) Prot Warrior**, **`45%` (`+38pp`) Guardian**, **`30%` (`+27pp`) Feral**, **`30%` (`+26pp`) Fury**, **`25%` (`+22pp`) Assassination**, **`25%` (`+21pp`) Arms**, **`20%` (`#1`!) Balance**, `15%` Subtlety, and `10%` Resto Druid!
- **`Royal Seal of Eldre'Thalas` Endurance Sweep:** Hits **`100%` (`20/20`) Affliction**, `93%` (`13/14`) Demo, `85%` Elemental, **`80%` (`+67pp`!) MM Hunter**, `80%` Holy Priest, **`50%` (`+42pp`) Survival**, and **`40%` (`+32pp`) BM Hunter**!
- **Fire Resistance + AoE Proc Trinkets:** **`Draconic Infused Emblem [item=22268]`** (`+15` FR + per-enemy AoE rolls!) surges to **`75%` (`+39pp`) Fire Mage**, **`40%` (`+27pp`) Balance**, and `25%` Elemental; **`Heart of Wyrmthalak [item=22321]`** (`+15` FR + 8m proc!) hits `95%` Subtlety, `90%` Enhancement, `85%` Fury, and surges `+24pp` to `35%` on Feral!
- **Tank & Healer Defensive Pivots:** [Prot Paladin](../classes/paladin-protection.md) snaps back to full defensive **`0/35/16` (`80%`, `+29pp`)** with `Defender's Grip Stabilizer [item=272440]` (`40%`, `+24pp`) & `Seed of Eternity [item=278208]` (`25%`); [Resto Druid](../classes/druid-restoration.md) runs **`100%` `Serenity Field` (`20/20`) + `85%` `Blue Dragon` (`17/20`)** with **`13/0/38` (`Moonglow`)** tying for `#1` (`35%`, `#1` parse!).

---

## 4. Cross-Boss Quick-Reference Swap Matrix (All 9 Bosses)

| Encounter Category | Bosses | Mandatory Consumable / Aura Swap | Top-20 Trinket & Gear Swaps |
| :--- | :--- | :--- | :--- |
| **Water / Elemental / Haste Amp** | `Well of Sorrow (3483)`, `Amethrax (3484)` | `Skyborne` `+5%` Elemental; `Flamebreak Talisman` (`+66` Agi); `Prayer of Healing` on Well | `DMC: Maelstrom` (`+21–32pp` melee); **`Stillwater Striders [278930]`** (`+2%` Crit in water on Well); **Pet builds** (`Demo`, `BM`, `16/x/x SV`) on Well! |
| **Beast Bosses** | `Khalith (3489)`, `Chillhowl (3491)` | **`Potion of Beast Slaying [250955]`** (`+180` AP `5m`); **`Frost Res Aura [19898]`** on Chillhowl | **`Wild God's Blessing [291869]`** (`+53` SP vs Beasts: `45–55%` Aff, `30%` Bal); **`Wild God's Favor [278487]`** (`+90` AP vs Beasts: `25–40%` melee/hunters); **`Battle Chicken [10725]`** (`30%` Fury on Chillhowl) |
| **Demon Bosses** | `Torment (3485)`, `Umbrinoth (3488)` | **`Potion of Demon Slaying [9224]`** (`+265` AP `5m`); **`Fire Res Aura [19900]` + `GFPP [11364]` + `Juju Ember`** on Umbrinoth | `Quel'Shalla [276786]`, `Right Tusk of Umbrinoth [280573]`, `Idol of Primal Attraction [278969]`, `Exorcism`/`Holy Wrath` spam, **`Chained Essence [10455]`** & **`Draconic Emblem [22268]`** on Umbrinoth |
| **Add-Cleave & Totem Boss** | `Elder Tangleclaw (3486)` | `100%` **`Retribution Aura`**; `Goblin Sappers` + `Explosive Trap`/`Volley` + offensive `Retaliation` | Kill **`Water Totem` FIRST** (AoE-immune!); `Chained Essence [10455]`, `Defender's Grip [272440]`, `Skullflame Shield`, `Royal Seal [18465]` (Rogues) |
| **Immunity / Multi-Phase Endurance** | `Del'lynar (3487)`, `Sonya (3490)` | **`Grounding Totem [8177]`** on Sonya `Forceful Kick`; `2×` `3m` CDs + `Searing Totem` (Enh) on Sonya | **`Royal Seal [18465]`** (`95%` Subtlety, `50–65%` Assa/Combat!), **`Behemoth Bones [280065]`** (`70–80%` Feral!), **`Prism of Duality [278304]`** (`3×` vs Elves!), `18/0/33` Resto Druid on Sonya |

---

## 5. Cross-Links to Related Guides

- **All 28 Spec Brains:** [Balance](../classes/druid-balance.md) · [Feral](../classes/druid-feral.md) · [Guardian](../classes/druid-guardian.md) · [Resto Druid](../classes/druid-restoration.md) · [BM](../classes/hunter-beast-mastery.md) · [MM](../classes/hunter-marksmanship.md) · [Survival](../classes/hunter-survival.md) · [Arcane](../classes/mage-arcane.md) · [Fire](../classes/mage-fire.md) · [Frost](../classes/mage-frost.md) · [Holy Pal](../classes/paladin-holy.md) · [Prot Pal](../classes/paladin-protection.md) · [Ret](../classes/paladin-retribution.md) · [Disc](../classes/priest-discipline.md) · [Holy Priest](../classes/priest-holy.md) · [Shadow](../classes/priest-shadow.md) · [Assassination](../classes/rogue-assassination.md) · [Combat](../classes/rogue-combat.md) · [Subtlety](../classes/rogue-subtlety.md) · [Elemental](../classes/shaman-elemental.md) · [Enhancement](../classes/shaman-enhancement.md) · [Resto Shaman](../classes/shaman-restoration.md) · [Affliction](../classes/warlock-affliction.md) · [Demonology](../classes/warlock-demonology.md) · [Destruction](../classes/warlock-destruction.md) · [Arms](../classes/warrior-arms.md) · [Fury](../classes/warrior-fury.md) · [Prot War](../classes/warrior-protection.md)
- **Companion Zone & Meta Pages:** [Hyjal Summit (Zone 3002)](./hyjal-summit.md) · [Weekly Cross-Spec Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md)
