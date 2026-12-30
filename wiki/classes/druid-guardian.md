# Guardian Bear Druid — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Sim Baseline:** `wowsims/forever` commit `3fd7059` | **Live WCL Meta Snapshot:** `2026-12-30` (Hyjal Summit 20m `n=260` + The Barrow Deeps 10m `n=180` Top-20 + `#1` Deep-Dives)  
> **APLs:** [Bear Adaptive APL](../apls/druid/feralbear/adaptive.apl.siml) · [Cat-Weave Adaptive APL](../apls/druid/feralcat/adaptive.apl.siml)  
> **Cross-Links:** [Feral Cat](./druid-feral.md) · [Balance](./druid-balance.md) · [Restoration](./druid-restoration.md) · [Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit](../bosses/hyjal-summit.md) · [Barrow Deeps](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)

---

## Executive Snapshot: Guide vs. Sim vs. Live Top-20 Discrepancies

Guardian Bear Druid is the **#1 tank DPS spec across both Phase 1 raids** (`776.5` avg Top-20 median DPS / `909.8` avg `#1` in Hyjal Summit; `734.8` median / `871.0` `#1` in The Barrow Deeps — roughly **+100 DPS ahead** of Protection Warrior and Protection Paladin overall). However, the Wowhead guide, the Wowsims presets, and live Top-20 logs diverge sharply on **five critical axes** that every raid analyst must know before auditing a Bear log:

| Topic | Wowhead Guide (`1.60.1`) | Wowsims Preset (`3fd7059`) | Live Top-20 Meta (`2026-12-30`) | Hard Data Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Default Talent Split** | Recommends `9/32/10` Dual-Capstone Hybrid (`4/5` Rend & Tear); warns against `0/41/10` | Default `BearTalents` = **`0/41/10`** (`Natural Reaction 5/5`, `0` Balance); `HybridTalents` = `8/33/10` | **`9/32/10` dominates: `192/260` (`73.8%`) Hyjal, `120/180` (`66.7%`) Barrow**; `8/33/10` is #2 (`60/260 = 23.1%` Hyjal, `54/180 = 30.0%` Barrow) | **`0/41/10` is nearly extinct (`3/260 = 1.2%` Hyjal, `4/180 = 2.2%` Barrow).** Dropping `Nature's Reach` (`-4%` melee & spell hit) ruins Growl reliability and tank DPS. |
| **Two Distinct `9/32/10` Archetypes** | Treats `9/32/10` as a single mono-build (Dual-Capstone) | Only models mono-Bear in `feralbear` sim | Live `9/32/10` splits into **(A) Pure MT Bear** (`Primal Bite + Thick Hide + Feral Instinct`, e.g. Council `#1`) and **(B) Cat-Weaving OT** (`Shifting Power + Shredding Attacks + Furor`, `81.4%` Cat Form, e.g. Wild King `#1`) | Always check **form uptime (`Cat [sp=768]` vs `Dire Bear [sp=9634]`)** before judging a Guardian parse or gear set. |
| **Trinket Meta** | Lists `Glimmering Mithril Insignia [10418]` & `Seed of Eternity [278208]` as BiS; explicitly dismisses `Blackhand's Breadth [13965]` for Bears; never mentions `Behemoth Bones [280065]` | Default equips `Glimmering Mithril Insignia [10418]` + `Adaptive Combat Assistant [272437]` | **Neither `[10418]` nor `[278208]` appears in Top-15 of either raid!** Live top 4: **`Adaptive Combat Assistant [272437]`** (`116/260 = 44.6%` Hyjal, `85/180 = 47.2%` Barrow), **`Blackhand's Breadth [13965]`** (`105/260 = 40.4%` Hyjal, **`90/180 = 50.0%` #1 Barrow**), **`Heart of Wyrmthalak [22321]`** (`101/260 = 38.8%` Hyjal, `62/180 = 34.4%` Barrow), **`Behemoth Bones [280065]`** (`49/180 = 27.2%` Barrow, `28/260 = 10.8%` Hyjal) | Reworked Forever `Blackhand's Breadth` (`+1%` crit + on-use `+5%` crit / `+10%` vs Orcs & Ogres) and `Behemoth Bones` (`+34` AP + instant self-heal) dominate Cat-weave OT fights, while `Adaptive Combat Assistant` (`+11` Exp + AoE shield-break) + `Heart of Wyrmthalak` dominate MT fights. |
| **Weapon & Enchant** | `Halberd of Regret [278228]` BiS; `Unyielding Maul [18531]` defensive; `Enchant Weapon - Recovery [sp=1248760]` defensive / `Crusader [sp=20034]` offensive | Preset equips `Unyielding Maul [18531]` + `Recovery`; `adaptive.apl.siml` still supports prepull `MCP [9449]` swap | Live `#1`s abandon `Unyielding Maul` (`53.09` DPS) and `MCP` for `67.13` DPS raid 2Hs: `Halberd of Regret` + **`Crusader` + `Dense Sharpening Stone (+8)`** (MT) or `Sorlandris [278477]` + **`+9 Weapon Damage` + `Dense Weightstone (+8)`** (OT) | All four ilvl 70 raid 2Hs share identical `67.13` base weapon DPS — never sacrifice `14.0` weapon DPS on `Unyielding Maul` unless surviving lethal unmitigated melee spikes. |
| **Flask, Food & AoE Tech** | Recommends `Flask of the Titans` or `Flask of Natural Precision [274275]`; treats `Juju Might` & `Firewater` as alternatives | Preset uses `Flask of Natural Precision` (`+20` Exp) + `+20` Stam food (`Savory Turtle Stew`) | Live `#1` OT runs **`Flask of Natural Accuracy [274273]`** (`[sp=1293740]`, `+20` Hit) + `+20` Agi food + **BOTH `Juju Might [sp=16329]` & `Winterfall Firewater [sp=17038]` simultaneously** + `Mighty Rage Potion`; Live `#1` Council MT uses `+20` Str food + **`Oil of Immolation [sp=11350]`** + `Dragonbreath Chili` + **High-SP external `Thorns [sp=9910]` (`294.4 DPS`)** + `Retribution Aura` (`267.4 DPS`) | Always verify exact `Flask of Natural X` spell ID (`1293740`–`1293743`), exact `Well Fed` stat spell ID, and external high-SP `Thorns` on add/council bosses. |

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Classic+ Forever fundamentally rebuilds Feral Tank Druids from 2004 Vanilla's "Manual Crowd Pummeler auto-attack sponge" into a weapon-scaling, high-threat, hybrid-capable frontline juggernaut. Every scaling constant below is verified directly against `wowsims/forever` (`sim/druid/` + `spells_auto_gen.go`).

### 1.1 Dire Bear Form Paw, Armor, Threat & Rage Math
- **Weapon DPS Scaling (`forms.go`):** Dire Bear Form (`[sp=9634]`) attacks on a fixed **`2.5s`** base swing speed with **`0.4`** damage variance (`[0.8 × mean, 1.2 × mean]`), where `mean = weapon_unrounded_DPS × 2.5`. Equipped weapon speed is irrelevant to paw swing speed.
- **Flat Weapon Damage Enchants & Stones (`imbue_test.go`):** Both permanent `+Weapon Damage` enchants (`Enchant 2H Weapon - Superior Impact`, `+9`) and temporary weaponstones (`Dense Weightstone [12643]` / `Dense Sharpening Stone [12404]`, `+8`) add directly to `BaseDamageMin` and `BaseDamageMax` **once per paw swing**, completely independent of weapon speed.
- **Windfury & Flametongue Totem Stacking (`imbue_test.go`):** Unlike 2004 Vanilla, **both `Windfury Totem [sp=10610]` and `Flametongue Totem [sp=16387]` proc on Bear and Cat paws AND stack with main-hand weaponstones (`Dense Weightstone` / `Dense Sharpening Stone`)!** In live `#1` logs, `Windfury Totem` alone accounts for **`8.5%` of total Guardian DPS** (`105.9 DPS` on Council `#1`; `84.0 DPS` on Wild King `#1`).
- **Dire Bear Armor Scaling (`Dire Bear Form (Passive) [sp=9635]`):** Grants **`+360%` (`4.6×`)** scaling to **both** base item Armor AND item Bonus Armor (`A_MOD_BONUS_ARMOR_PCT` + `A_MOD_BASE_RESISTANCE_PCT`), plus `+600` base HP (`+32`/lvl) and `+120` base AP (`+3`/lvl). Note that consumable armor (`Elixir of the Phalanx [sp=1250920]` `+500`, `Greater Stoneshield Potion [sp=17540]` `+2,000`) uses `A_MOD_ARMOR_NO_MODS` and is **not** multiplied by `4.6×`.
- **Two-Handed Rage Formula (`mechanics_test.go`):** Bear white swings use the Two-Handed rage factor (`BearRageIsTwoHanded = true`): **`4.5` Rage/sec × `2.5s` = `11.25` Rage per white hit** and **`22.5` Rage per white crit**.
- **Passive Form Threat (`Bear Form (Passive2) [sp=21178]`):** Dire Bear and Bear Form grant **`+115%` Threat (`2.15×` passive threat multiplier)** across all schools (`A_MOD_THREAT BasePoints: 115`).
- **Shapeshifted Consumables & Defensives:** Bear/Dire Bear Form allows drinking potions, Healthstones, `Barkskin [sp=22812]`, `Nature's Grasp [sp=16689]`, and **`Goblin Sapper Charge [item=10646]` (`[sp=13241]`) without leaving form, dropping rage, or triggering GCD** (`TestSapperPreservesFormsAndResources`).

### 1.2 Core Guardian Abilities & Verified Threat / Scaling Table

| Ability (Max Rank) | Spell ID (`sp=`) | Base Cost (w/ Talents + Idol) | CD / GCD | Verified Forever Formula & Scaling (`wowsims/forever`) | Threat Mult (× `2.15` Form) |
| :--- | :---: | :---: | :---: | :--- | :---: |
| **Primal Bite (R3)** | `1238070` *(R1 talent `407995`)* | `20` Rage (`15` w/ `5/5` Ferocity) | `6.0s` / `1.5s` | `100%` weapon dmg `+ 77`, scaled by `Rend and Tear` (`+15%`) & `Naturalist` (`+10%`). Refunds rage on miss/dodge/parry. | **`2.10×`** (`4.52×`) |
| **Lacerate (R5)** | `1235827` *(Hit: `414647`)* | `15` Rage (`12` w/ `3/3` Shredding Attacks) | None / `1.5s` | **Direct Hit (`414647`):** `20%` weapon dmg × stacks (`20–100%`, counts stack just applied!) × `Rend and Tear`; **cannot be blocked**, rolls crit w/ `Natural Instinct` (`220%`). **Bleed (`1235827`):** `15` base/stack every `3s` for `15s` (`5` stacks = `75` base/tick), **0% AP scaling**, scales w/ `Genesis` + `Naturalist` + `Rend and Tear`, **can crit** w/ `Natural Instinct`. Refreshing **preserves the tick grid** (no tick clipping). **Deals `0` dmg on bleed-immune targets!** | Hit: **`1.50×`** (`3.23×`)<br>Tick: **`2.30×`** (`4.95×`) |
| **Maul (R7)** | `9881` | `15` Rage (`10` Ferocity / **`8`** + `Idol of Brutality`) | Next Swing / Off-GCD | Replaces next MH auto (`50ms` realism queue ICD); `100%` weapon dmg `+ 128`, scaled by `Savage Fury` (`+10%`) & `Rend and Tear` (`+15%`). Spends rage at swing; falls back to white swing if unaffordable. **Procs Omen of Clarity at full special rate.** | **`1.20×`** (`2.58×`) |
| **Swipe (R5)** | `9908` | `20` Rage (`15` Ferocity / **`13`** + `Idol of Brutality`) | None / `1.5s` | Hits up to **3 targets**: `83 + 3% AP`, scaled by **`Feral Instinct` (`+30%`)**, `Savage Fury` (`+10%`), `Rend and Tear` (`+15%`). **Each enemy hit rolls on-hit trinket procs** (`Heart of Wyrmthalak`, `DMC: Maelstrom`), funneling proc damage onto your primary target! | **`1.75×`** (`3.76×`) |
| **Faerie Fire (R4)** | `9907` *(base `770`)* | `0` Rage in Bear (`115` Mana caster) | `6.0s` in Form / `1.5s` | `-505` Armor (`40s`). **Does NOT stack with `Curse of Recklessness`** (`[sp=16231]`). Generates `2 × level` (`120`) flat threat × `2.15×` in Bear (`0` in Cat). **Nerfed Oct 15: NO LONGER procs `Omen of Clarity` in Bear/Cat Form!** | Flat `120 × 2.15` |
| **Demoralizing Roar (R5)** | `9898` | `10` Rage | None / `1.5s` | `-193` base AP (`-1.4`/lvl), `30s` duration. **Magic defense type** (cannot be dodged!) and **uncapped target count**. Overlaps with Paladin `Vindication`. | Flat `42 + 0.8/lvl` |
| **Feral Charge (Bear)** | `16979` *(talent `1238122`)* | `5` Rage | `15s` / **Off-GCD** | `8–25 yd` range; triples run speed into melee with **zero landing swing delay** + interrupts/immobilizes (`19675`). Also unlocks Cat Charge. | `1.0×` |
| **Barkskin** | `22812` | Free | `60s` (**`40s`** w/ T1 5pc) / `1.5s` | `-20%` Physical damage taken for `15s` + `100%` cast pushback immunity. **Usable in Bear/Cat Form without unshifting.** | — |
| **Frenzied Regeneration** | `22842` | Up to `10` Rage/sec | `180s` / `1.5s` | Converts up to `10` Rage/sec for `10s` into **`1%` Max HP per Rage spent** (up to **`100%` Max HP** total!). Drops if leaving Bear Form. | `1.0×` heal threat |
| **Enrage** | `5229` | Free | `60s` / Off-GCD | `+10` Rage instant (`+15` w/ `Wolfshead Helm`) + `+2` Rage/sec for `10s` (`+30` total; **`+40` w/ `Enraged Idol [272428]`**). **Armor penalty:** reduces item Armor, Bonus Armor, and Agility Armor by **`16%` in Dire Bear** (`27%` in Bear) for `10s` (`Thick Hide` armor is untouched). | Base rage threat |
| **Growl / Challenging Roar** | `6795` / `5209` | `0` / `15` Rage | `8s` / `10m` (**`5m`** w/ T1 3pc) | **Magic hit roll** (benefits from `Nature's Reach` `+4%` spell hit!). Neither procs `Omen of Clarity`. | Taunt |
| **Bash (R3)** | `8983` | `10` Rage | `60s` (`30s` w/ `2/2` Brutal Impact) / `1.5s` | `4s` stun (`5s` w/ `2/2` Brutal Impact); melee hit roll, refunds rage if dodged/missed. | — |
| **Thorns (R6)** | `9910` *(base `467`)* | Caster buff | `10m` duration | **Scales with the caster's current Spell Power in Forever!** Always have a high-SP Balance/Resto Druid apply Thorns to the Bear tank on multi-mob/council fights (generated **`294.4 DPS` / `23.7%` of total damage** on Council `#1`!). | Reflect threat |

### 1.3 Critical Forever Reworks vs. 2004 Vanilla / TBC
1. **Omen of Clarity (`[sp=16864]` → Clearcasting `[sp=16870]`):** Now a **baseline passive** for all Druids (`2.0 RPPM`). Proc chance per landed melee auto or special (including `Maul`) is `2.0 × swingSpeed / 60` (`8.33%` in Bear at `2.5s`, `3.33%` in Cat at `1.0s`), **unscaled by Haste**. Feral `Faerie Fire` was explicitly removed from its proc table.
2. **Feral Instinct (`[sp=16947]`) Rework:** No longer a flat Bear threat talent! In Forever, `3/3 Feral Instinct` increases **Swipe damage by `+10% / +20% / +30%`** (plus `+5/+10/+15` stealth level in Prowl).
3. **Thick Hide (`[sp=16929]`) Rework:** Grants `level × rank` (`180` at lvl 60, 3/3) base armor **PLUS `1 / 2 / 3` base armor per point of bonus Defense** above 300 — all multiplied `×4.6` in Dire Bear Form = **`+828` flat Armor + `13.8` Armor per bonus Defense at 3/3**!
4. **Heart of the Wild (`[sp=17003]`) & Furor (`[sp=17056]`) Swapped Trees:** `Heart of the Wild` (5/5: `+20%` Bear Stamina, `+10%` Cat Strength, `+10%` Int) moved to **Tier 1 Restoration**, alongside Tier 2 `Naturalist` (`+10%` all damage), locking in the universal `10`-point Resto floor. `Furor` moved to Tier 1 Feral: grants `20–100%` chance for `+10` Rage on Bear shift AND retains `20–100%` of Cat Energy (plus out-of-Bear regen at `10`/s) when shifting back to Cat.
5. **Shifting Power (`[sp=1322605]`) & Poised (`[sp=1328829]`/`[sp=1328827]`):** Powershifting is replaced by the 31-pt Feral capstone `Shifting Power` (`8s` CD, `1.0s` GCD, converts shapeshift mana into `40` Energy in Cat Form; **cannot be cast at 100 Energy** since the Oct 8 hotfix). `Poised` is a baseline Feral passive granting `-10` Energy cost on your first Cat ability after entering combat at max Energy (preserved if Clearcasting makes that cast free).
6. **Leader of the Pack (`[sp=17007]` → `[sp=24932]`):** Moved to 21 points in Feral and upgraded to a **45-yard RAID-WIDE `+3%` Melee, Ranged, AND Spell Crit Aura**. *(Audit trap: `Leader of the Pack` and `Moonkin Aura [sp=24907]` occupy the same raid-crit buff slot and do not stack on the same player!)*
7. **Blood Frenzy (`[sp=16958]` → `[sp=16959]`):** `50%/100%` chance on Bear crit to generate `+5` Rage (whose rage threat is **unscaled** by Dire Bear's `2.15×` multiplier) and `50%/100%` chance on Cat builder crit to award `+1` combo point.
8. **Races for Guardian (`general-racials`):**
   - **Tauren (Horde):** Best pure EHP MT race (`Endurance [sp=20550]` `+5%` Total Health; `War Stomp [sp=20549]` AoE stun; `Plainsrunning [sp=1259918]` persists through shapeshifts).
   - **Night Elf (Alliance):** Best threat/avoidance hybrid (`Quickness [sp=20582]` `+1%` Dodge & `+2%` speed; `Elune's Light [sp=1259799]` `+10%` Crit for `15s` active burst CD; `Shadowmeld [sp=20580]` combat drop/swap tech).
   - **Skyborne (Both Factions):** Best offensive haste/Elemental race (`Wind Blessed [sp=1259710]` passive `+2%` Haste; `Elemental Insight [sp=1259707]` `+5%` damage vs Elementals; `Walk on Air [sp=1259416]` glide).

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### 2.1 Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Hyjal Summit Top-20 (`n=260`) | Barrow Deeps Top-20 (`n=180`) | Combined (`n=440`) | Source Alignment & Role |
| :--- | :---: | :---: | :---: | :--- |
| **`9/32/10`** | **`192` (`73.8%`)** | **`120` (`66.7%`)** | **`312` (`70.9%`)** | **Dominant live meta** (encompasses Pure MT Bear, Dual-Capstone Hybrid, AND Cat-Weave OT!) |
| **`8/33/10`** | **`60` (`23.1%`)** | **`54` (`30.0%`)** | **`114` (`25.9%`)** | **Wowsims `HybridTalents` preset** (`1/2` Nature's Majesty + `5/5` Rend & Tear + Dual Capstones) |
| **`0/41/10`** | `3` (`1.2%`) | `4` (`2.2%`) | `7` (`1.6%`) | **Wowsims `BearTalents` default / Wowhead "Bear-Brained"** — almost completely abandoned live! |
| **Other (`7/34/10`, `0/40/11`, `9/33/9`, `9/34/8`, `7/37/7`)** | `5` (`1.9%`) | `2` (`1.1%`) | `7` (`1.6%`) | Niche boss/prog variants |

### 2.2 Exact Decoded Talent Allocations (All 5 Archetypes)

> **Why `9/32/10` Crushes `8/33/10` by ~3:1 in Hyjal:** In Forever's talent curves (`spells_auto_gen.go`), **`Nature's Majesty [sp=1223082]` gives `+2%` Melee & Spell Crit PER POINT (`2/2 = +4%` Crit)**, whereas **`Rend and Tear [sp=1223246]` gives `+3%` damage per point (`5/5 = +15%`)**. Dropping the 2nd point of `Nature's Majesty` (`-2%` Crit + lost `Blood Frenzy` procs) just to take `5/5` Rend and Tear over `4/5` is a net loss unless you are running the Dual-Capstone Hybrid without cutting `Primal Bite` or `Shifting Power`.

| Talent (Max Ranks) | Effect at Max Rank (`spells_auto_gen.go`) | **1. Pure MT Bear (`9/32/10`)**<br>*(Council `#1` Live)* | **2. Cat-Weave OT (`9/32/10`)**<br>*(Wild King `#1` Live)* | **3. Dual-Capstone Hybrid (`9/32/10`)**<br>*(Wowhead Rec)* | **4. Sim Hybrid (`8/33/10`)**<br>*(Wowsims Hybrid)* | **5. Bear-Brained (`0/41/10`)**<br>*(Wowsims Default)* |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Genesis** `[1223081]` (5) | `+10%` periodic dmg & healing | **5** | **5** | **5** | **5** | 0 |
| **Nature's Majesty** `[1223082]` (2) | **`+4%` Melee & Spell Crit** (`2%`/pt) | **2** | **2** | **2** | 1 | 0 |
| **Nature's Reach** `[16819]` (2) | **`+4%` Melee & Spell Hit** (`2%`/pt) | **2** | **2** | **2** | **2** | **0 (!)** |
| **Ferocity** `[16934]` (5) | `-5` Rage Maul/Swipe/Primal Bite; `-5` Energy Claw/Rake | **5** | **5** | **5** | **5** | **5** |
| **Furor** `[17056]` (5) | `20–100%` Bear `+10` Rage & Cat Energy retention | 0 | **3** | 0 | 0 | 0 |
| **Feral Swiftness** `[17002]` (2) | `+4%` Dodge all forms; `+30%` Cat speed indoors | **2** | **2** | **2** | **2** | **2** |
| **Feral Instinct** `[16947]` (3) | **`+30%` Swipe dmg**; `+15` stealth lvl | **3** | 0 | **3** | **3** | **3** |
| **Thick Hide** `[16929]` (3) | `+828` Armor + `13.8` Armor/Def in Dire Bear | **3** | 0 | **3** | **3** | **3** |
| **Shredding Attacks** `[16966]` (3) | `-18` Energy Shred; `-3` Rage Lacerate | 0 | **3** | 0 | 0 | **3** |
| **Savage Fury** `[16998]` (2) | `+10%` dmg Maul/Swipe/Claw/Rake | **2** | **2** | **2** | **2** | **2** |
| **Feral Charge** `[1238122]` (1) | Off-GCD Bear/Cat gap-closer + interrupt | **1** | 0 | **1** | **1** | **1** |
| **Sharpened Claws** `[16942]` (2) | `+6%` Feral Crit | **2** | **2** | **2** | **2** | **2** |
| **Predatory Strikes** `[16972]` (3) | `+90` AP (`150%` lvl) in feral forms | **3** | **3** | **3** | **3** | **3** |
| **Lacerate** `[1328617]` (1) | Stacking Bear bleed + high-threat filler | **1** | 0 | **1** | **1** | **1** |
| **Predatory Discipline** `[1328613]` (1) | Excess-Energy Ferocious Bite scaling | 0 | **1** | **1** | **1** | **1** |
| **Blood Frenzy** `[16958]` (2) | `50%/100%` `+5` Rage on Bear crit / `+1` CP on Cat crit | **1** | **2** | 0 | 0 | 0 |
| **Leader of the Pack** `[17007]` (1) | `+3%` Raid-Wide Melee & Spell Crit (`45 yd`) | **1** | **1** | **1** | **1** | **1** |
| **Natural Instinct** `[1223242]` (2) | `+20%` melee special crit dmg (`220%` crits) | **2** | **2** | **2** | **2** | **2** |
| **Rend and Tear** `[1223246]` (5) | `+15%` melee/Lacerate dmg vs bleeding targets | **5** | **5** | 4 | **5** | **5** |
| **Natural Reaction** `[417051]` (5) | `+10%` Dodge; `+5` Rage on dodge | 0 | 0 | 0 | 0 | **5** |
| **Primal Bite** `[407995]` (1) | 6s CD high-threat Bear strike (`2.1×` threat) | **1** | 0 | **1** | **1** | **1** |
| **Shifting Power** `[1322605]` (1) | `8s` CD `+40` Energy in Cat Form | 0 | **1** | **1** | **1** | **1** |
| **Heart of the Wild** `[17003]` (5) | `+20%` Bear Stamina; `+10%` Cat Str; `+10%` Int | **5** | **5** | **5** | **5** | **5** |
| **Naturalist** `[17069]` (5) | `+10%` ALL damage; `-0.5s` Healing Touch | **5** | **5** | **5** | **5** | **5** |

### 2.3 When to Run Which Build
- **Full-Time Main Tank (Hyjal 20m / Barrow Deeps Solo-Tank):** Run **Pure MT Bear `9/32/10`** (`1/2 Blood Frenzy`, `5/5 Rend & Tear`, `2/2 Nature's Majesty`, `2/2 Nature's Reach`, `3/3 Thick Hide`, `3/3 Feral Instinct`, `Primal Bite`). If you ever need to Cat-weave on a specific single-tank boss without respeccing, run **Dual-Capstone Hybrid `9/32/10`** (or **`8/33/10`** if prioritizing `5/5` Rend & Tear for pure Cat damage on `Amethrax`/`Del'lynar`/`Wild King`).
- **Off-Tank / Cat-Weave Speedrun Flex (`Wild King`, `Nythus`, `Amethrax`, `Tracker`, `Del'lynar`, `Sonya`):** Run **Cat-Weave OT `9/32/10`** (or **`8/33/10` Hybrid** if you must tank a lethal burst phase and need `Thick Hide` + `Primal Bite` + `Lacerate`). Never drop `Nature's Reach 2/2` (`+4%` Melee & Spell Hit) — **every boss swap relies on `Growl [sp=6795]` not resisting!**
- **Hard-Progression Survival Only (`0/41/10`):** Only justifiable if under-geared and progressing `Umbrinoth` or `Council` while wearing `8%+` Hit on gear (`Natural Accuracy` flask + Hit pieces) so `Growl` still lands reliably. In farm/speedrun logs, `0/41/10` is a red flag (`-7.6%` Bear DPS / `-8.7%` Cat DPS for `+2.7%` avoidance).

---

## 3. Rotation, Cooldowns & Translated Sim APL

> **Source APLs:** [Bear Adaptive APL](../apls/druid/feralbear/adaptive.apl.siml) · [Cat-Weave Adaptive APL](../apls/druid/feralcat/adaptive.apl.siml)

### 3.1 Pre-Pull & Opener (`adaptive.apl.siml` Translated)
1. **`-10.0s`:** Cast **`Enrage [sp=5229]`** (ideally with **`Enraged Idol [272428]`** equipped, then swap back to `Idol of Brutality [23198]` before pull!). Because `Enrage`'s `10s` armor penalty (`-16%` in Dire Bear) expires right at `0.0s`, you pull with **`30–40` Rage and ZERO armor penalty** (`TestBearPrepullEnrage`)!
   - *Sim-Only Optional Tech:* `adaptive.apl.siml` still includes a `-33s` `Manual Crowd Pummeler [9449]` equip → activate on pull → swap back to main weapon at `30s` right after a Bear swing (`<=0.1s`). Live Top-20 raid tanks do **not** run MCP over ilvl 70 (`67.13` DPS) weapons.
2. **`-0.15s`:** Queue **`Maul [sp=9881]`** so your very first melee swing at `0.0s` is a Maul (never a white hit!).
3. **`0.00s` (Pull):** Cast **`Feral Charge (Bear) [sp=16979]`** (**off-GCD**, `8–25 yd`) to close immediately with zero landing swing delay.
4. **First 6 GCDs:** Apply `Faerie Fire [sp=9907]` (if unassigned) + `Demoralizing Roar [sp=9898]` (if no Warrior Demo Shout / Paladin Vindication) → **`Primal Bite [sp=1238070]`** → stack **`Lacerate [sp=1235827]`** to 5 while queueing **`Maul`** whenever Rage stays above Primal Bite's cost (`15` Rage).

### 3.2 Single-Target Priority (Mono-Bear)
1. **Defensive & Utility Checks (Off-GCD / Reactive):**
   - `Barkskin [sp=22812]` at `<=60%` HP or ahead of scripted boss busters (`Breath of Decay`, `Shadow Strike`, `Dreadful Pierce`, `Umbrinoth` spikes). **Never unshift to cast Barkskin!**
   - `Greater Stoneshield Potion [13455]` on cooldown when physical mitigation is needed; otherwise `Mighty Rage Potion [13442]` when `Rage < 20` (never waste MRP at `>40` Rage!).
   - `Goblin Sapper Charge [10646]` off-GCD in Bear Form (does not break form or cost Rage).
   - `Elune's Light [sp=1259799]` (Night Elf) on cooldown; reactive trinkets (`Adaptive Combat Assistant` at `<=20%` HP or pre-spike for AoE shield-break; `Vigilance Charm` `<=40%` HP avoiding Barkskin overlap above `30%`).
   - `Frenzied Regeneration [sp=22842]` at `<=28%` HP (or sustained heavy tank damage with high Rage).
   - **NEVER cast `Enrage [sp=5229]` mid-fight while actively tanking lethal bosses** unless you are completely Rage-starved and safe from a spike (`TestAdaptiveBearKeepsEnragePrepull` explicitly forbids mid-fight Enrage due to the `-16%` armor penalty!).
2. **Raid Debuffs:** Maintain **`Faerie Fire [sp=9907]`** (if no Balance/Resto/Feral covers it and no `Curse of Recklessness` conflict) and **`Demoralizing Roar [sp=9898]`** (if no Warrior Demo Shout / Paladin Vindication).
3. **`Primal Bite [sp=1238070]`** on cooldown (`6.0s` CD — highest single-target damage & `4.52×` threat!).
4. **`Lacerate [sp=1235827]`** as your primary GCD filler (builds to 5 stacks, then keeps refreshing — **preserving the tick grid with zero clipping** — because at 5 stacks every Lacerate direct hit deals `100%` weapon damage + `3.23×` threat while maintaining `4.95×` threat bleed ticks!).
5. **`Swipe [sp=9908]` ONLY if `Lacerate` is untalented OR the target is Bleed-Immune** (at `>=30` Rage so Primal Bite isn't delayed).
6. **Queue `Maul [sp=9881]` (Off-GCD):** Queue on every swing **provided `Primal Bite` is `>1.5s` away OR `CurrentRage - MaulCost >= PrimalBiteCost`** (`>=23–25` Rage). Never starve a `Primal Bite` GCD by over-queueing Maul!

### 3.3 Multi-Target Cleave (2 Targets) & AoE / Trash Priority (`3+` Targets)
- **Exactly 2 Targets (`adaptive.apl.siml`):**
  1. `Primal Bite` on cooldown.
  2. Build and maintain **5 stacks of `Lacerate` on Target 1** (refresh when `<7s` remaining).
  3. Build and maintain **5 stacks of `Lacerate` on Target 2** (refresh when `<7s` remaining) — gives `Rend and Tear` (`+15%`) + double 5-stack bleeds!
  4. Queue `Maul` on every swing with excess Rage. *(Sim note: `adaptive.apl.siml` does NOT Swipe on 2 targets!)*
- **3+ Targets (Sim APL vs. Live Council/AoE Meta):**
  - **Sim APL (`3+` targets):** Keep 5 stacks of `Lacerate` on the primary target (refresh `<7s`), `Primal Bite` on CD, then spam **`Swipe [sp=9908]`** on every remaining GCD + queue **`Maul`** with excess Rage.
  - **Live Council / Heavy-Pack `#1` Optimization (`Spyder Xyz`, `1,241.3 DPS` on Council of Thorns):** When tanking 3–4 bosses + Treants with **infinite Rage** and high external reflect (`Thorns` + `Retribution Aura`), drop `Lacerate` almost completely (`3` casts total) and maximize **`Swipe` (`32.6 CPM` = `102` casts in `187s`) + `Maul` (`18.6 CPM` = `58` casts) + `Goblin Sapper Charge` + `Oil of Immolation [sp=11350]` + `Dragonbreath Chili` + `Adaptive Combat Assistant` (`Sigmoid Revenge` AoE break)**! Swipe hits 3 targets every `1.5s` and rolls `Heart of Wyrmthalak` / `Maelstrom` 3× per GCD.

### 3.4 Cat-Weaving Off-Tank Tech (`Wild King`, `Nythus`, `Amethrax`, `Del'lynar`, `Sonya`)
On bosses where you only hold a mob for `15–40%` of the fight (add pickup or tank-swap window), **staying in Dire Bear Form when not being hit is a massive raid DPS loss (`~250–350 DPS` thrown away!)**. Look at the `#1` Wild King Guardian parse (`Mo Pawz`, `985.5 DPS`, `81.37%` Cat Form / `18.52%` Dire Bear Form):
1. **Start in Cat Form (or Prowl → Ravage `[sp=9867]` opener)** when the Main Tank pulls; weave full Cat rotation (`Shred [sp=9830]` / `Claw [sp=9850]` if no `Shredding Attacks`, maintain `Rake [sp=9904]` + `Rip [sp=9896]` at 4–5 CP, `Shifting Power [sp=1322605]` at `<=48–53` Energy, `Ferocious Bite [sp=22829]` when `Rip >= 4s` left and Energy funded; see [Feral Cat Spec Brain](./druid-feral.md) & [Cat APL](../apls/druid/feralcat/adaptive.apl.siml)).
2. **Swap to Dire Bear Form `1 GCD` before your tank window:** `Furor` grants `+10` Rage on shift, and you can immediately pop **`Mighty Rage Potion [sp=17528]`** (`+45–75` Rage + `+60` Str) + `Growl [sp=6795]` → `Primal Bite` / `Maul` / `Swipe` + `Barkskin [sp=22812]` / `Frenzied Regeneration [sp=22842]` to snap-hold threat and survive the swap window.
3. **Shift back to Cat Form immediately once the MT taunts back:** With `Furor` (and/or `Feralheart 4pc`), your Cat Energy pool is preserved/regenerated across the swap so you resume `Shred` + `Shifting Power` with zero dead time!

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### 4.1 Hard Caps & Wowsims Forever EP Weights (`ui/specs/druid/feralbear/ep.ts` & `feral_ep.ts`)

| Milestone / Cap | Exact Classic+ Forever Value | Practical Guidance for Raiders & Analysts |
| :--- | :--- | :--- |
| **Melee Hit Cap (vs Boss)** | **`8%`** (`4%` from `2/2 Nature's Reach` → **`4%` from gear/flask**) | Mandatory for threat consistency. `Flask of Natural Accuracy [274273]` grants `+20` Hit in raids! |
| **Spell Hit / Taunt Cap** | `Nature's Reach 2/2` grants **`+4%` Spell Hit** | Crucial for `Growl`, `Challenging Roar`, `Faerie Fire`, and `Demoralizing Roar` reliability. |
| **Expertise Soft Cap (Dodge)** | **`6.5%`** reduced chance to be dodged/parried | **#1 offensive/threat stat below soft cap (`EP = 2.15`!)** — cuts boss dodge AND parry-haste simultaneously! |
| **Expertise Hard Cap (Parry)** | **`14.0%`** reduced chance to be parried | Still valuable past `6.5%` for front-facing tanks (stops boss parry-haste spikes!). |
| **Defense Crit-Immunity Cap** | **`440` Defense Skill** (`+140` Defense from gear/T1 2pc/enchants) | Eliminates boss crits (`-0.04%` crit, `+0.04%` dodge, `+0.04%` miss per Def). With `3/3 Thick Hide`, each bonus Def also yields **`+13.8` Dire Bear Armor** (`EP = 1.87`!). |
| **Armor Hard Cap (vs Lvl 63)** | **`17,265` Armor** (`75%` physical mitigation cap) | Linear EHP value all the way to cap (`4.6×` Dire Bear scaling on item + bonus armor). |
| **Stamina Scaling** | `15` HP/Stam (`>20` Stam) × `1.20` (`Heart of the Wild`) × `1.10` (`Kings`) = **`19.8` HP/Stam** (`+20.8` Tauren!) | Zero diminishing returns; protects against both physical and magic spikes (`EP = 1.11`). |
| **Feral Combat Skill** | Reduces boss glancing blow penalty & miss/dodge/parry | High EP on white swings (`6.77` pure Bear, `2.18` Hybrid), lower value when Rage lets you queue `Maul` on nearly every swing (yellow attacks never glance). |

- **Wowsims Pure Bear EP (`BearEp`, balanced DPS + DTPS + TMI):** `Feral Combat Skill (6.77) > Weapon DPS (2.92) > Expertise Rating (2.15) > Defense Rating (1.87) > Stamina (1.11) > Physical Damage (1.05) > Hit Rating (0.73) > Strength (0.46) > Agility (0.44) > Crit Rating (0.35) > Dodge Rating (0.22) > Attack Power (0.21) > Item/Bonus Armor (0.20) > Haste Rating (0.15) > Armor Pen (0.07) > Unscaled Armor (0.04)`.
- **Hybrid / Cat-Weave OT EP (`HybridEp`):** `Weapon DPS (2.43) > Feral Skill (3.51) > Physical Damage (1.53) > Expertise (1.02) > Hit (0.67) > Stamina (0.51) > Agility (0.51) > Strength (0.51) > Crit (0.43) > Haste (0.25) > Defense (0.22) > AP (0.22)`.

### 4.2 Tier 1 (`Grovekeeper Rage`, Set `2113`) & T0.5 (`Feralheart Raiment`) Set Bonuses
- **Tier 1 — Grovekeeper Rage (6-Piece Pool: Helm `[280986]`, Shoulders `[280987]`, Chest `[280988]`, Legs `[280989]`, Boots `[280990]`, Gloves `[280991]`):**
  - **2-Piece (`[sp=1300942]`):** `+7` Defense Skill (`+96.6` Armor w/ `Thick Hide 3/3` in Dire Bear!).
  - **3-Piece (`[sp=1301005]`):** Reduces **`Challenging Roar`** cooldown by **5 minutes** (`10m → 5m`).
  - **4-Piece (`[sp=1301076]`):** **`+12` Expertise Rating** (massive single-target threat/parry-haste spike!).
  - **5-Piece (`[sp=1301249]`):** Reduces **`Barkskin`** cooldown by **20 seconds** (`60s → 40s` — guarantees Barkskin for nearly every boss tank-swap cycle!).
- **Dungeon Set 2 — Feralheart Raiment (Pre-Raid / T0.5):** High bonus armor (`Faceguard +70`, `Pauldrons +50`, `Armor +120` — all × `4.6` in Dire Bear!). **Special Synergy:** Its energize proc (`[sp=450608]`) generates **Energy ticks while swinging in Bear Form** (`items_sets.go`), which carry over into Cat Form via `Furor` when weaving!

### 4.3 Phase 1 Raid BiS & Pre-Raid BiS Gear Highlights

| Slot | Phase 1 Defensive / MT BiS | Phase 1 Offensive / Cat-Weave OT BiS | Pre-Raid BiS |
| :--- | :--- | :--- | :--- |
| **Weapon** | **Halberd of Regret** `[278228]` (`67.13` DPS, `31` Stam, `11` Def, `17` Str, `10` Agi — Gharalis) *(Swap: **Drazhuul** `[278678]` `+75` AP vs Demons; **Abysswalker Greathammer** `[280206]` vs Undead; **Unyielding Maul** `[18531]` max armor; **Flame Wrath** `[11809]` heavy AoE)* | **Sorlandris, Branch of a Thousand Shapes** `[278477]` (`67.13` DPS, `25` Agi, `17` Str, `19` Stam, `16` Int — Wild King) | **Unyielding Maul** `[18531]` (`53.09` DPS, `+240` Bonus Armor, `11` Def) |
| **Head** | **Grovekeeper Headdress** `[280986]` (T1) or **Thaloruun, Crown of the Wild King** `[278488]` (`28` Str, `20` Agi, `21` Crit, `10` Exp) | **Thaloruun, Crown of the Wild King** `[278488]` | **Feralheart Faceguard** `[226801]` (T0.5) |
| **Neck** | **Great Bear's Mark** `[278323]` (`10` Exp, `5` Def, `16` Stam) / **Gorget of Remorse** `[278475]` (`11` Exp, `5` Hit, `17` Str) | **Gorget of Remorse** `[278475]` / **Amulet of the Darkmoon** `[19491]` | **Horn of Ve'han** `[275736]` / **Amulet of the Darkmoon** `[19491]` |
| **Shoulders** | **Grovekeeper Spaulders** `[280987]` (T1) | **Grovekeeper Spaulders** `[280987]` / **Twin Fang Mantle** `[278660]` (`5` Hit) | **Feralheart Pauldrons** `[226798]` / **Highlander's** `[20059]` |
| **Back** | **Cloak of the Verdant Conclave** `[278446]` (`16` Exp, `7` Def — Council) | **Cloak of the Unerring** `[278412]` / **Phantom Commander Cloak** `[278259]` | **Stalwart Cloak** `[272415]` / **Cloak of Warding** `[18413]` |
| **Chest** | **Grovekeeper Armor** `[280988]` (T1, `+1` Feral Skill!) | **Grovekeeper Armor** `[280988]` / **Vest of the Lightless Sky** `[278509]` | **Feralheart Armor** `[226804]` (`+120` Bonus Armor) |
| **Wrist** | **Astral Bindings** `[278300]` (`9` Exp, `6` Def — Anara) *(Undead: **Bands of the Abyss** `[278435]`)* | **Astral Bindings** `[278300]` / **Feralheart Bands** `[226788]` | **Feralheart Wristguards** `[226796]` / Rank 8 Bracers |
| **Hands** | **Grovekeeper Gauntlets** `[280991]` (T1, `11` Exp, `9` Def) / **Talons of the Iron Raven** `[279503]` | **Godhunter Grips** `[278390]` (`+24` AP vs Beasts) / **Grovekeeper Gauntlets** `[280991]` | **Feralheart Grips** `[226802]` / **Slaghide Gauntlets** `[13258]` |
| **Waist** | **Lover's Guile** `[278965]` (`12` Hit, `21` Agi, `16` Stam) / **Cord of Ancient Burden** `[278497]` (`12` Def) | **Lover's Guile** `[278965]` / **Shifter's Belt** `[272396]` | **Feralheart Waistguard** `[226797]` / **Warden's** `[252475]` |
| **Legs** | **Grovekeeper Leggings** `[280989]` (T1) / **Greatbear Legguards** `[278958]` (`10` Exp, `10` Def) | **Nightsaber Leggings** `[279488]` (`28` Agi, `29` Stam, `10` Hit) / **Grovekeeper Leggings** `[280989]` | **Feralheart Legguards** `[226799]` / WSG Exalted |
| **Feet** | **Grovekeeper Treads** `[280990]` (T1, `8` Hit, `8` Def) / **Ashleaf Treads** `[278409]` (`12` Hit) | **Ashleaf Treads** `[278409]` / **Grovekeeper Treads** `[280990]` | **Feralheart Treads** `[226803]` |
| **Rings** | **Ring of Root and Star** `[278506]` (`11` Exp + Thorns shield!) + **Nordrassil's Ward** `[279518]` (`+80` Bonus Armor) / **Warden's Signet of Vigilance** `[275984]` (`10` Exp, `8` Def) | **Ring of Root and Star** `[278506]` + **Ring of Last Light** `[278311]` / **Warden's Signet of Ferocity** `[275981]` / **Don Julio's Band** `[19325]` | **Ouroboros Ring** `[260216]` + **Ring of Protection** `[15855]` |
| **Idol** | **Idol of Brutality** `[23198]` (`-2` Rage Maul & Swipe — beats `Idol of the Ursine Twins [279251]` `10%` Primal Bite reset!) + **Enraged Idol** `[272428]` (`+10` Enrage Rage pre-pull swap!) | **Idol of Primal Attraction** `[278969]` (`Shred` extends `Rake` `+1s` / `+3s` vs Demons) or **Idol of the Dream** `[220606]` (`+2s` Rip) when Cat-weaving | **Idol of Brutality** `[23198]` + **Enraged Idol** `[272428]` |

### 4.4 Live Top-20 Trinket Adoption Table (`2026-12-30`)

> **Trinket Swap Rule:** Hyjal Summit (`zone=16597`) is tagged as **Forest/Grasslands (`areaTypes: [1, 2]`)**, unlocking the full **`+42` AP + `7` Hit** on `Cleansed Vilebranch Medallion [270275]` (Alliance) and `Rune of the Guard Captain [19120]` (Horde). The Barrow Deeps (`zone=16871`) is **underground (`areaTypes: [7, 8]`)**, cutting those trinkets to just `+14` AP + `7` Hit — which is why their adoption plunges from `34.6%` in Hyjal to `12.2%` in Barrow Deeps!

| Trinket | Item ID | Verified Classic+ Forever Effect (`db.json` + `items_trinkets.go`) | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Primary Use Case |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **Adaptive Combat Assistant** | `272437` | `+11` Expertise; Use (`5m` CD, `15s` dur): `450` Absorb shield (`[sp=1291097]`) that explodes for **`Sigmoid Revenge` (`[sp=1291099]`, `~100` AoE dmg)** when broken early! | **`116` (`44.6%`)** *#1* | **`85` (`47.2%`)** *#2* | **All-purpose MT BiS** (`18/20` Decay, `17/20` Torment, `16/20` Khalith/Tangleclaw/Chillhowl, `14/20` Council) |
| **Blackhand's Breadth** | `13965` | `+1%` Crit; Use (`5m` CD, `20s` dur): Marks target for **`+5%` Crit (`[sp=1318944]`, `+10%` vs Orcs/Ogres!)** | **`105` (`40.4%`)** *#2* | **`90` (`50.0%`)** *#1* | **Cat-weave OT BiS** (`20/20` Amethrax, `19/20` Wild King, `17/20` Del'lynar & Sonya, `15/20` Nythus) |
| **Heart of Wyrmthalak** | `22321` | `+13` Fire Res; `1.95 PPM` proc (`Flame Lash [sp=27655]`, `~140` Fire dmg, 2× vs Orcs). **Rolls per target hit by Swipe!** | **`101` (`38.8%`)** *#3* | **`62` (`34.4%`)** *#3* | **MT Offensive & Cleave BiS** (`14/20` Ala'ro, `13/20` Gloomlurker, `12/20` Sylvestris & Tangleclaw) |
| **Behemoth Bones** | `280065` | **`+34` AP**; Use (`5m` CD): Instant self-heal (`~505` HP, `[sp=1315849]`) | `28` (`10.8%`) | **`49` (`27.2%`)** *#4* | **Barrow Deeps Cat-Weave OT BiS** (`13/20` Amethrax & Sonya, `10/20` Del'lynar, `7/20` Well & Tracker) |
| **Cleansed Vilebranch Medallion** *(A)* / **Rune of the Guard Captain** *(H)* | `270275` / `19120` | `+14` AP, `+7` Hit, **`+28` extra AP (`+42` total) in Forest/Grasslands (Hyjal!)** | **`90` (`34.6%`)** *(50 A / 40 H)* | `22` (`12.2%`) *(11 A / 11 H)* | **Hyjal Forest Biome Passive BiS** (drop in Barrow Deeps unless Hit-starved!) |
| **Seal of the Dawn** | `13209` | **`+78` AP vs Undead** | **`33` (`12.7%`)** | `0` (`0.0%`) | **Mandatory swap on Hyjal Undead bosses:** `16/20` (`80%`) Gharalis & `16/20` (`80%`) Kathris! |
| **Chained Essence of Eranikus** | `10455` | Use (`10m` CD, `20s` dur): AoE poison cloud (`140` Nature/2s to all active mobs; 2× vs Trolls) | `7` (`2.7%`) | **`13` (`7.2%`)** | **Heavy AoE/Add Swap:** `9/20` (`45%`) Umbrinoth, `4/20` Council of Thorns! |
| **Darkmoon Card: Maelstrom** | `19289` | `1.0 PPM` proc (`Lightning Strike [sp=23687]`, `~250` Nature dmg, 2× vs Aquatic). Rolls per Swipe target! | `4` (`1.5%`) | `11` (`6.1%`) | Strong Bear proc alternative (`#1` Elder Tangleclaw used it!) |
| **The Hanging Thread** | `278939` | `+10` Stam, `+30` AP, `+15` Shadow Res; Use (`3m` CD, `10s`): Knockback/forced-movement immunity (`[sp=17330]`) | `10` (`3.8%`) | `3` (`1.7%`) | **Sonya Darkhallow (`#1` equipped!)** & knockback/Shadow fights |
| **Flamebreak Talisman** | `280071` | `+17` Fire Res; Use (`5m` CD, `30s`): `+33` Agi (**`+66` Agi if an Elemental is nearby!**) | `5` (`1.9%`) | `2` (`1.1%`) | **`#1` Nythus the Dreambound** (`1,084.4 DPS`) & Elemental fights |
| **Wild God's Favor** | `278487` | `+20` Nature Res; **`+90` AP vs Beasts** (Wild King drop) | `0` (`0.0%`) | `6` (`3.3%`) | Beast bosses (`3/20` Khalith, `3/20` Chillhowl) |
| **Highborne Research Tablet** | `260205` | `2.95 PPM` proc (`69–81` Arcane dmg, **2× vs Naga & Satyrs**) | `0` (`0.0%`) | `1` (`0.6%`) | **`#1` Well of Sorrow (`1,607.6 DPS`!)** Naga/Satyr cheese |
| **Right Tusk of Umbrinoth** | `280573` | `+11` Exp; `1.75 PPM` proc (`368–416` Shadowflame vs Demons) | `0` (`0.0%`)* | `0` (`0.0%`)* | **Phase 1 BiS vs Demons** (rare Umbrinoth drop — scarce in early logs) |
| **Glimmering Mithril Insignia** / **Seed of Eternity** | `10418` / `278208` | `[10418]`: `+100` Bonus Armor (`+460` Dire Bear!) + Fear immunity; `[278208]`: `+10` Stam, `+10` Def, Use `+252` healing received | **`0` in Top-15** | **`0` in Top-15** | **Pure progression EHP/Fear-check swaps only** (not competitive for speed/parse slots) |

---

## 5. Enchants, Weapon Imbues & Consumables

Cross-checked against `wowsims/forever` (`db.json` + `enchants_auto_gen.go`), Wowhead `1.60.1`, and both `#1` live WCL deep-dives (`Council` MT + `Wild King` OT). See also [Consumables & Enchants Reference](../mechanics/consumables-and-enchants.md).

### 5.1 Slot-by-Slot Enchants (With Verified Effect/Spell IDs)

| Slot | Pure MT / Defensive BiS | Offensive / Cat-Weave OT BiS | Notes & Live `#1` Verification |
| :--- | :--- | :--- | :--- |
| **Head** | **Lesser Arcanum of Voracity (`+8` Stam)** `[item=11646]` (`eff=1507`) | **Lesser Arcanum of Voracity (`+8` Str / `+8` Agi)** `[11645]`/`[11647]` (`eff=1506`/`1508`) | Council `#1` ran `+8` Stam (`1507`); Wild King `#1` ran `+8` Str (`1506`). |
| **Neck** *(NEW in Forever!)* | **Enchant Necklace - Deflection (`+5` Def)** `[sp=1249060]` (`eff=925`) | **Enchant Necklace - Agility (`+5` Agi)** `[sp=1249059]` (`eff=904`) or **Strength (`+5` Str)** `[sp=1249019]` (`eff=856`) | **Never leave Neck unenchanted!** Council `#1` used `+5` Agi (`904`); Wild King `#1` used `+5` Str (`856`). |
| **Shoulders** | **Chromatic Mantle of the Dawn (`+5` All Res)** `[18182]` (`eff=2488`) | **Chromatic Mantle** (`2488`) or fight-specific `+5` Nature Res (`2486`, Council `#1`) | Mandatory Argent Dawn shoulder enchant. |
| **Back** | **Superior Defense (`+70` Armor)** `[sp=20015]` (`eff=1889`) | **Agility (`+5` Agi)** `[sp=1219587]` (`eff=7667`) | Council `#1` ran `+70` Armor (`1889`, scales to `+322` in Dire Bear!); Wild King `#1` ran `+5` Agi (`7667`). |
| **Chest** | **Rugged Armor Kit (`+5` Stam, `+40` Bonus Armor)** `[15564]` (`eff=8490`) or **Wild Leather Armor Kit (`+10` Stam, `+4` Def)** `[279258]` (`eff=8719`) | **Greater Stats (`+4` All Stats)** `[sp=20025]` (`eff=1891`) or **Forceful Rugged Armor Kit (`+10` AP, `+40` Armor)** `[252488]` (`eff=8491`) | Note `Rugged Armor Kit` `+40` Bonus Armor = **`+184` Dire Bear Armor**; `Wild Leather Armor Kit` (`+10` Stam, `+4` Def) = `+198` HP + `+55.2` Dire Bear Armor! |
| **Wrists** | **Superior Deflection** `[sp=1248665]` or **Superior Stamina (`+9` Stam)** `[sp=20011]` | **Superior Strength (`+9` Str)** `[sp=20010]` (`eff=1885`) or **Superior Agility (`+9` Agi)** `[sp=1248599]` (`eff=7656`) | Council `#1` ran `+9` Str (`1885`); Wild King `#1` ran `+9` Agi (`7656`). |
| **Hands** | **Rugged Armor Kit (`+5` Stam, `+40` Bonus Armor)** (`eff=8490`) or **Wild Leather Armor Kit** (`eff=8719`) | **Superior Strength** `[sp=1248640]` / **Greater Agility (`+10` Agi)** (`eff=8206`) / **Threat (`+2%` Threat)** (`eff=2613`) | Council `#1` ran `Rugged Armor Kit` (`8490`); Wild King `#1` ran `+10` Agi (`8206`). |
| **Legs** | **Rugged Armor Kit** (`eff=8490`) / **Wild Leather Armor Kit** (`eff=8719`) | **Lesser Arcanum of Voracity (`+8` Str / `+8` Agi)** (`eff=1506`/`1508`) | Council `#1` ran `Rugged Armor Kit` (`8490`); Wild King `#1` ran `+8` Agi (`1508`). |
| **Feet** | **Rugged Armor Kit** (`eff=8490`) / **Enchant Boots - Speed** `[sp=1328948]` (`eff=8737`) | **Agility (`+5` Agi)** (`eff=904`) / **Forceful Rugged Armor Kit** (`eff=8491`) / **Speed** (`eff=8737`) | Movement speed is huge on `Del'lynar`, `Sonya`, `Khalith`, `Ala'ro`. |
| **Weapon** | **Enchant Weapon - Crusader** `[sp=20034]` (`eff=1900`) — *or* **Recovery** `[sp=1248760]` (`eff=8721`, heals `5%` max HP on Dodge/Parry, `10s` ICD) for prog EHP | **2H Superior Impact (`+9` Weapon Dmg)** `[sp=20030]` (`eff=1896`) or **Crusader** (`eff=1900`) *(AoE trash/Council alt: **Fiery Blaze** `[5421]`)* | **Both live `#1`s skip Recovery:** Council `#1` ran `Crusader` (`1900`) on `Halberd of Regret`; Wild King `#1` ran `+9` Weapon Damage (`1896`) on `Sorlandris` (adds `+9` flat damage per `1.0s` Cat paw!). |

### 5.2 Temporary Weapon Imbues, Flasks, Elixirs & Combat Consumables
- **Weapon Imbues (MANDATORY & STACKS WITH TOTEMS!):**
  - **Polearms (`Halberd of Regret`, `Drazhuul`):** **`Dense Sharpening Stone [12404]`** (`+8` flat Weapon Damage per Bear/Cat swing).
  - **Staves & Maces (`Sorlandris`, `Unyielding Maul`, `Abysswalker`):** **`Dense Weightstone [12643]`** (`+8` flat Weapon Damage per swing).
  - **Stacking Rule (`imbue_test.go`):** Weaponstones **work in Bear/Cat Form AND stack with `Windfury Totem` / `Flametongue Totem`**. Missing a stone is a pure `8`-damage-per-swing loss (`~3.2+` raw weapon DPS + Maul/Primal Bite/Lacerate/Shred scaling!).
- **Flasks (Classic+ Forever "Natural" Raid Flask Family — Verify Exact `sp=`!):**
  - **`Flask of Natural Accuracy [274273]` (`[sp=1293740]`):** `+30` Stamina + **`+20` Hit Rating** in raids *(used by `#1` Wild King!)*.
  - **`Flask of Natural Precision [274275]` (`[sp=1293742]`):** `+30` Stamina + **`+20` Expertise Rating** in raids *(Wowsims default — BiS for MT once Hit-capped!)*.
  - **`Flask of Natural Aggression [274274]` (`[sp=1293741]`):** `+30` Stamina + **`+28` Crit Rating** in raids *(BiS for Cat-weave OT once Hit-capped!)*.
  - **`Flask of Natural Swiftness [274276]` (`[sp=1293743]`):** `+30` Stamina + **`+20` Haste Rating** in raids.
  - **`Flask of the Titans [13510]` (`[sp=17626]`):** `+1,200` Max HP *(pure prog survival only; no offensive stats)*.
- **Elixirs & Jujus (Verify Stacking!):**
  - **`Elixir of the Phalanx [250329]` (`[sp=1250920]`):** `+400` HP + `+500` unscaled Armor (1h; consolidates Fortitude + Defense elixirs — `100%` uptime on BOTH live `#1`s!).
  - **`Elixir of the Mongoose [13452]` (`[sp=17538]`):** `+25` Agi + `+2%` Crit (`100%` uptime on BOTH `#1`s).
  - **`Juju Power [12451]` (`[sp=16323]`):** `+30` Str (or `Elixir of Greater Strength [9206]` `[sp=11405]` `+25` Str).
  - **`Juju Might [12460]` (`[sp=16329]`, `+40` AP) + `Winterfall Firewater [12820]` (`[sp=17038]`, `+35` AP):** **Stacking note!** In `db.json`, `Juju Might` has `countsWithElixirs: true` and no AP `groupKey`, while `Firewater` uses `groupKey: 99/0` — and live `#1` Wild King maintained **BOTH `Juju Might [sp=16329]` AND `Winterfall Firewater [sp=17038]` at `100.00%` uptime simultaneously!**
  - **`Gift of Arthas [9088]` (`[sp=11371]`):** Mandatory tank debuff (`+8` physical damage taken by boss) — `100%` uptime on BOTH `#1`s.
  - **`Rumsey Rum Black Label [21151]` (`[sp=25804]`):** `+15` Stamina (`+297` Raid Bear HP!) — `100%` uptime on BOTH `#1`s.
  - **`Lung Juice Cocktail [8411]`** (`+25` Stam) / **`R.O.I.D.S. [8410]`** (`+25` Str) / **`Ground Scorpok Assay [8412]`** (`+25` Agi) — Blasted Lands (limit 1).
- **Stat Food (`Well Fed`) & `Dragonbreath Chili` (ALWAYS Check Exact `sp=`!):**
  - Never confuse `Well Fed XP Boost [sp=1243969]` with actual stat food! Verify one of:
    - **`[sp=1248406]` (`+20` Stamina):** `Clam Linguine [250081]` / `Savory Turtle Stew [250068]` *(or `Dirge's Kickin' Chimaerok Chops [21023]` `[sp=25660]` `+25` Stam)*.
    - **`[sp=1248422]` (`+20` Strength):** `Bear Bruscitti [250070]` / `Steaming Stag Steak [250071]` / `Smoked Desert Dumplings [20452]` *(used by Council `#1`!)*.
    - **`[sp=1248420]` (`+20` Agility):** `Flank au Poivre [250069]` / `Swiftstrike Steak [250072]` *(used by Wild King `#1`!)*.
  - **`Dragonbreath Chili [12217]` (`[sp=15851]`):** **Stacks ON TOP of `Well Fed`!** Dealt **`10.3k` damage (`54.8 DPS` / `4.41%` of total!)** on Council `#1` and `3.3 DPS` single-target on Wild King `#1`.
- **Combat Potions, Oils & Explosives:**
  - **Potions (`2m` shared CD):** **`Greater Stoneshield Potion [13455]`** (`[sp=17540]`, `+2,000` unscaled Armor for `2m` — `93.6%` uptime on Council `#1`!) for heavy MT damage; **`Mighty Rage Potion [13442]`** (`[sp=17528]`, `+45–75` Rage + `+60` Str — `2` casts on Wild King `#1`!) for snap-threat swaps & DPS.
  - **AoE Oil Tech:** **`Oil of Immolation [8956]`** (`Fire Shield [sp=11350]` → `[sp=11351]`, `50` Fire AoE every `3s` for `15s`) — used by Council `#1` (`2.3k` dmg / `41` hits)!
  - **Explosives (`1m` CD) & Resource (`2m` CD):** **`Goblin Sapper Charge [10646]`** (`[sp=13241]`, usable in Bear/Cat Form off-GCD! `12.8k` dmg on Council `#1` and `4.5k` on Wild King `#1`); **`Thistle Tea [7676]`** (`Restore Energy [sp=9512]`, used on Wild King `#1`!) or **`Major Healthstone [9421]`**.

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

> **Data Basis:** Public `2026-12-30` WCL Top-20 leaderboards (`Druid/Guardian`, metric = DPS). Notice the clear two-lane pattern: **MT/AoE bosses** favor `Adaptive Combat Assistant` + `Heart of Wyrmthalak` (or `Seal of the Dawn` / `Chained Essence`), while **OT Cat-Weave bosses** (`Amethrax`, `Wild King`, `Nythus`, `Tracker`, `Del'lynar`, `Sonya`, `Time-Lost Battalion`) shift heavily to `Blackhand's Breadth` + `Behemoth Bones` and push `8/33/10` adoption to `35–55%`!

### 6.1 Hyjal Summit (20-Man — All 13 Bosses)

| # | Boss (`ID`) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents (`n=20`) | Top Trinkets (`n=20`) | Role Meta & Fight-Specific Tips / Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | `991.9` | `881.1` | `1:52` | `9/32/10` (14), `8/33/10` (6) | ACA (8), Heart (7), BHB (6), Vilebranch (6), Guard Capt (4) | **Hyjal Forest biome:** Equip `Vilebranch`/`Guard Captain` (`+42` AP + `7` Hit). Cleave Treant adds with `Swipe` + `Sapper` + high-SP `Thorns`; OT Cat-weaves between Treant waves (`#1` ran `8/33/10` + BHB/Heart). |
| 2 | **Ancient of Decay** (`3344`) | `913.5` | `794.9` | `1:13` | **`9/32/10` (17)**, `8/33/10` (2), `0/41/10` (1) | **ACA (18)**, Heart (11), Guard Capt (3), BHB (2) | **Pure MT Bear sprint (`1:13`!):** Pre-pull `Enrage` at `-10s` + `Mighty Rage Potion` on pull; pop `ACA` early so shield-break hits adds. `90%` ACA adoption proves mono-Bear tanking dominates here. |
| 3 | **Time-Lost Battalion** (`3339`) | `778.3` | `648.1` | `2:39` | `9/32/10` (12), `8/33/10` (7), `0/40/11` (1) | **BHB (13)**, Vilebranch (7), ACA (5), Heart (5), Behemoth (4) | **Multi-boss / OT weave:** Keep `Basaltus` & `Vaelorian` locked off healers (`Challenging Roar` / `Feral Charge` snap pickup); OT Cat-weaves on non-melee windows (`#1` ran `8/33/10` + BHB/Vilebranch). |
| 4 | **Sylvestris and Stormwraith** (`3340`) | `904.8` | `751.8` | `2:36` | **`9/32/10` (17)**, `8/33/10` (3) | **Heart (12)**, **ACA (12)**, BHB (5), Vilebranch (5) | **2-Target Bear Cleave Dream:** Maintain **5-stack `Lacerate` on BOTH bosses** per `adaptive.apl.siml` (never Swipe on 2 targets!) while queueing `Maul`; `Heart of Wyrmthalak` + `ACA` tie at `60%` each. |
| 5 | **Priestess of the Eclipse** (`3341`) | `890.7` | `796.6` | `1:30` | **`9/32/10` (17)**, `8/33/10` (3) | **BHB (11)**, Heart (8), ACA (7), Guard Capt (5), Vilebranch (4) | **Fast `1:30` burn:** Single-tankable or brief swap; pop `Blackhand's Breadth` on pull + `Elune's Light`, keep `Faerie Fire` at `100%`, and Cat-weave whenever off-tanking. |
| 6 | **The Restoration of Ala'ro** (`3342`) | `710.7` | `606.5` | `3:11` | **`9/32/10` (17)**, 3× flex (1 ea) | **Heart (14)**, **ACA (10)**, BHB (5), Guard Capt (4) | **Multi-phase add tanking:** Hold `Huntress Sylandris` cleanly during `Lunar Rage` (`Barkskin` + `Stoneshield`), maintain `Demoralizing Roar` on `Elder Minderel` & `Druids of the Talon`, and push hard to skip 2nd `Crystallize`. |
| 7 | **Tracker Stillwind** (`3343`) | `931.1` | `827.1` | `2:07` | `9/32/10` (10), **`8/33/10` (9)**, `7/34/10` (1) | **BHB (14)**, Behemoth (7), Vilebranch (6), Heart (5) | **Heavy Cat-Weave OT boss:** Nearly 50/50 `9/32/10` vs `8/33/10` (`#1` ran `8/33/10` + BHB/Vilebranch). Cat-weave on single target and swap Bear immediately for Beast/companion pickups. |
| 8 | **Old Gloomlurker** (`3338`) | `889.8` | `823.0` | `1:54` | **`9/32/10` (18)**, `8/33/10` (2) | **Heart (13)**, **ACA (11)**, BHB (5), Vilebranch (3) | **Pure MT Bear tank & spank (`90%` `9/32/10`):** Full ST Bear priority (`Primal Bite` > `5x Lacerate` > `Maul`), maintain `100%` `Demo Roar` + `Faerie Fire`, pop `ACA` on heavy hits. |
| 9 | **Gharalis the Abyssal** (`3345`) | `759.0` | `666.4` | `2:31` | **`9/32/10` (17)**, `8/33/10` (3) | **Seal of the Dawn (16)**, **ACA (13)**, Heart (5), BHB (3) | **UNDEAD BOSS SWAP (`80%` `Seal of the Dawn [13209]`!):** Mandatory `+78` AP Undead trinket swap (+ `Bands of the Abyss [278435]` / `Abysswalker Greathammer [280206]` if owned). Keep `Demo Roar` up on physical hits. |
| 10 | **Kathris the Haunted** (`3346`) | `746.6` | `675.1` | `2:07` | **`9/32/10` (16)**, `8/33/10` (4) | **Seal of the Dawn (16)**, **ACA (10)**, BHB (5), Heart (4) | **UNDEAD BOSS SWAP (`80%` `Seal of the Dawn [13209]`!):** Identical Undead trinket swap as Gharalis; use `Feral Charge (Bear)` / `Bash` as backup interrupt on Shriek if assigned. |
| 11 | **Council of Thorns** (`3347`) | **`1,241.3`** | `846.8` | `2:44` | `9/32/10` (14), `8/33/10` (3), `0/41/10` (2), `7/37/7` (1) | **ACA (14)**, **Heart (10)**, **Chained Essence (4)**, Vilebranch (3) | **REFLECT + SWIPE CHEESE KING (`#1` Deep-Dive!):** Get high-SP Balance/Resto **`Thorns [sp=9910]` (`294.4 DPS`)** + **`Retribution Aura` (`267.4 DPS`)** + **`Swipe` (`32.6 CPM`)** + **`Maul` (`18.6 CPM`)** + **`Sapper` (`12.8k`)** + **`Dragonbreath Chili` (`10.3k`)** + **`Oil of Immolation` (`2.3k`)** + **`Stoneshield` (`93.6%` uptime)**! Stack `Chained Essence` / `ACA` on Treant waves; `Bash`/`Charge` interrupts `Tranquility`. |
| 12 | **Nythus the Dreambound** (`3348`) | **`1,084.4`** | **`910.8`** | `2:47` | `9/32/10` (12), **`8/33/10` (8)** | **BHB (15)**, Guard Capt (5), Vilebranch (5), ACA (4), Flamebreak (#1!) | **Cat-Weave OT + Breath Survival:** `#1` Guardian median in Hyjal (`+300 DPS` over Prot War/Pal!). **MT alert:** `Breath of Decay` hits for `~6,431` + `Crushing Brambles` (`1,733`) = `8.8k` spike — pair `Barkskin` + `Stoneshield` + stay topped to `10.5k+` HP! OT Cat-weaves and swaps instantly to kill `Crushing Brambles`. Note `#1` (`1,084.4`) ran `Flamebreak Talisman`! |
| 13 | **The Wild King** (`3349`) | `985.5` | `866.1` | `3:08` | `9/32/10` (11), **`8/33/10` (9)** | **BHB (19!)**, Vilebranch (6), Behemoth (6), Heart (4), Guard Capt (3) | **THE CAT-WEAVING OT SHOWCASE (`#1` Deep-Dive!):** `95%` `Blackhand's Breadth`! `#1` (`Mo Pawz`) spent **`81.37%` in Cat Form** (`36 Shreds`, `16 Rakes`, `8 Rips`, `16 Shifting Powers`, `Thistle Tea`) and **`18.52%` in Dire Bear Form** (`Growl`, `7 Mauls`, `17 Swipes`, `Barkskin`, `Frenzied Regen`, `2x Mighty Rage Potions`) wearing `Sorlandris` + `Idol of the Dream` + `Flask of Natural Accuracy`! |

### 6.2 The Barrow Deeps (10-Man — All 9 Bosses)

| # | Boss (`ID`) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents (`n=20`) | Top Trinkets (`n=20`) | Role Meta & Fight-Specific Tips / Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **`1,607.6`** | **`1,077.3`** | `2:15` | `9/32/10` (15), `8/33/10` (5) | **BHB (14)**, Heart (8), Behemoth (7), ACA (4) | **Highest Guardian DPS boss in Phase 1!** Constant Naga/Satyr/add cleave: `#1` (`1,607.6 DPS`!) ran **`Highborne Research Tablet [260205]`** (`2×` Arcane proc vs Naga/Satyrs!) + **`Mark of the Chosen [17774]`** (`+21` All Stats proc from constant hits!). Spam `Swipe` + `Maul` + `Sapper` + high-SP `Thorns` + `Chili`. |
| 2 | **Khalith the Dreadspinner** (`3489`) | `792.9` | `730.9` | `2:12` | **`9/32/10` (18)**, `8/33/10` (2) | **ACA (16)**, BHB (7), Heart (6), Wild God's Favor (3) | **Solo-tank `Broodweaver Arrax`!** Khalith does NOT melee — park solo Bear on `Arrax` (`Dreadful Pierce` hits hard: keep `Demo Roar` + `Stoneshield` + `Barkskin` rolling). **If `Fixated`, kite Khalith out immediately** so you never get cocooned in `Coiled Gallows` (which leaves the raid with zero tanks!); `Wild God's Favor [278487]` (`+90` AP vs Beasts) shines here! |
| 3 | **Amethrax** (`3484`) | `845.7` | `749.4` | `2:01` | **`8/33/10` (11!)**, `9/32/10` (7), `0/41/10` (1) | **`BHB (20/20 = 100%!)`**, **Behemoth (13)**, Heart (2) | **#1 Cat-Weave / Hybrid Boss in Barrow Deeps:** The ONLY boss where **`8/33/10` beats `9/32/10` (`55%` vs `35%`)** and **`Blackhand's Breadth` hits `100%` adoption (`20/20`)** alongside `65%` `Behemoth Bones`! Cat-weave aggressively when not tanking; Bear-swap for add/debuff windows. |
| 4 | **Elder Tangleclaw** (`3486`) | `843.7` | `793.6` | `1:55` | **`9/32/10` (17)**, `8/33/10` (3) | **ACA (16)**, **Heart (12)**, BHB (4), Maelstrom (2, `#1`!) | **Heavy MT Bear AoE/Cleave (`80%` ACA, `60%` Heart):** `#1` ran `ACA` + `DMC: Maelstrom` (both scale off multi-target Swipe procs!). Keep `Demo Roar` up on all bears/adds and burn `Sapper` + `Chili`. |
| 5 | **Chillhowl** (`3491`) | `807.0` | `754.1` | `1:25` | `9/32/10` (14), `8/33/10` (6) | **ACA (16)**, Heart (8), BHB (5), Wild God's Favor (3), Behemoth (3) | **Fast `1:25` Beast Burn (`80%` ACA):** **Kill `Deepscar Seer` BEFORE pulling Chillhowl!** Pop `Barkskin` for `Furious Smash` + `Snowdrift` combo, dodge `Stalagmite Upheaval`, and swap in `Wild God's Favor [278487]` (`+90` AP vs Beasts) if owned. |
| 6 | **Torment of the Sayaad** (`3485`) | `811.1` | `740.4` | `1:51` | `9/32/10` (15), `8/33/10` (5) | **ACA (17)**, **Heart (10)**, BHB (4), Maelstrom (2) | **Multi-Demon Cleave (`85%` ACA):** Equip **`Drazhuul, Harvester of Empires [278678]`** (`+75` AP vs Demons) / **`Right Tusk of Umbrinoth [280573]`** if owned! `#1` ran `ACA` + `Chained Essence of Eranikus` for multi-Sayaad AoE. |
| 7 | **Del'lynar Songwood** (`3487`) | `715.7` | `540.3` | `2:27` | `9/32/10` (10), **`8/33/10` (10)** | **BHB (17)**, **Behemoth (10)**, Heart (4), Guard Capt (3) | **Mobility + `1:43` 1-Cycle Push (`85%` BHB, `50%` `8/33/10`):** Huge Cat-weave boss (`+122 DPS` over other tanks!). Use `Feral Charge` + `Enchant Boots - Speed` to stay `97%+` active through `Arcane Orbs` and `Inexorable Advance` — never touch `Overflowing Mana` puddles! |
| 8 | **Sonya Darkhallow** (`3490`) | `613.2` | `538.5` | `4:31` | `9/32/10` (12), `8/33/10` (7), `0/41/10` (1) | **BHB (17)**, **Behemoth (13)**, Heart (4), **Hanging Thread (3, `#1`!)** | **Solo-Tankable w/ Grounding Totem + Pillar LoS (`85%` BHB, `65%` Behemoth):** Tank Sonya **directly beside a pillar** so melee break `Mark of the Raven` LoS in 1 step (`98%+` uptime!). Pair `Barkskin` (`40s` w/ T1 5pc!) on `Forceful Kick → Shadow Strike` (`~9.2k` Shadow combo); **`The Hanging Thread [278939]`** (`#1` equipped!) adds `+15` Shadow Res + knockback immunity! |
| 9 | **Umbrinoth** (`3488`) | `801.8` | `688.6` | `7:45` | `9/32/10` (12), `8/33/10` (5), `0/41/10` (2), `7/34/10` (1) | **ACA (13)**, **Chained Essence (9)**, **Heart (8)**, Thaelemaches (2) | **Endurance Demon Boss (`7:45`, `~660–688` DTPS solo-tank!):** **Swap in `Drazhuul [278678]`** (`+75` AP vs Demons) & **`Right Tusk of Umbrinoth [280573]`** once acquired; **`Chained Essence [10455]`** jumps to `45%` for add phases! Keep `Stoneshield` + `Phalanx` + `Demo Roar` at `100%`, rotate `Barkskin` (T1 5pc `40s` CD shines!), and **never mid-fight `Enrage`** into a lethal Demon burst! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Every weekly raid analyst reviewing a Guardian Bear Druid combat log MUST check these **10 concrete, high-signal failure modes**:

1. **Running `0/41/10` ("Bear-Brained") Without `Nature's Reach` (`+4%` Melee & Spell Hit):**
   - **Check:** Talent split `0/41/10` (`-50230332123110125511-055`) + `Growl [sp=6795]` misses/resists or sub-`8%` melee hit.
   - **Fix:** Only `1.2%` of Hyjal and `2.2%` of Barrow Deeps Top-20 run `0/41/10`. Switch to `9/32/10` (MT Bear or Dual-Capstone) or `8/33/10` Hybrid to lock `Nature's Reach 2/2`, `Nature's Majesty`, and `Genesis`.
2. **Stuck in Dire Bear Form (`>80%` Uptime) While Off-Tanking Single-Target / Swap Fights:**
   - **Check:** Form buff uptimes (`Dire Bear Form [sp=9634]` vs `Cat Form [sp=768]`) on `Wild King`, `Nythus`, `Amethrax`, `Tracker`, `Del'lynar`, `Sonya`. If an OT takes `<25%` of boss melee hits yet stays in Dire Bear all fight, they are throwing away `250–350` raid DPS.
   - **Fix:** Weave Cat Form (`Shred`/`Claw`/`Rake`/`Rip`/`Shifting Power`) between tank windows; shift Dire Bear 1 GCD before swap + `Mighty Rage Potion` + `Growl`.
3. **Starving `Primal Bite [sp=1238070]` by Over-Queueing `Maul [sp=9881]` (Low Primal Bite CPM):**
   - **Check:** On a mono-Bear single-target fight, `Primal Bite` (`6.0s` CD) should sit near **`8.5–9.5 CPM`**. If `Primal Bite` averages `>7.5s` between casts while `Maul` casts drain Rage to `<15`, the tank is blindly macroing Maul onto every swing and starving their highest-threat (`4.52×`) button!
   - **Fix:** Hold `Maul` whenever `Primal Bite` CD `< 1.5s` and `Rage < 25` (`adaptive.apl.siml` rule).
4. **Casting `Lacerate [sp=1235827]` on Bleed-Immune Targets — OR Dropping 5-Stack Lacerate on Single Target / 2-Target Cleave:**
   - **Check:** Look for `Immune` ticks on `Lacerate` (deals **0** hit damage and **0** bleed on bleed-immune mobs — must swap to `Swipe`!). Conversely, on bleedable ST/2-target fights (`Gloomlurker`, `Sylvestris`, `Umbrinoth`), check that `Lacerate` reaches 5 stacks within `~9s` and maintains `>90%` uptime without letting stacks fall off (remember: refreshing early **never clips ticks**!).
5. **Casting `Enrage [sp=5229]` Mid-Fight While Actively Tanking — OR Failing to Pre-Pull `Enrage` at `-10s`:**
   - **Check:** Combat timeline for `Enrage` cast timestamps. Casting `Enrage` at `0:30` while actively tanking a hard-hitting boss (`Nythus`, `Umbrinoth`, `Council`) deletes **`16%` of Dire Bear item/bonus/Agility armor** (`~1,800–2,200` Armor!) for `10s` and frequently precedes MT deaths. Meanwhile, failing to cast `Enrage` at `-10s` prepull leaves the opener Rage-starved.
6. **Zero `Barkskin [sp=22812]` / `Frenzied Regeneration [sp=22842]` Usage — OR Unshifting to Humanoid Form to Cast `Barkskin` / Consumables:**
   - **Check:** `Barkskin` casts (`60s` CD base, **`40s` w/ T1 5pc!**) and deaths without `Barkskin`/`Stoneshield`/`Healthstone` active. Also audit form drops (`Dire Bear Form` expiring mid-tank) — in Classic+ Forever, `Barkskin`, potions, Healthstones, and `Goblin Sapper Charge` are ALL usable in Dire Bear Form!
7. **Missing Main-Hand Weaponstone (`Dense Sharpening Stone` / `Dense Weightstone`) or Wearing `Unyielding Maul` on Farm:**
   - **Check:** Inspect Weapon enchant string (`Weighted +8` / `Sharpened +8` MUST be present alongside `Crusader` or `+9` Weapon Damage — remember stones stack with `Windfury Totem` in Forever!). Flag `Unyielding Maul [18531]` (`53.09` DPS) if the tank owns any `67.13` DPS raid 2H (`Halberd`, `Sorlandris`, `Drazhuul`) and isn't dying to raw physical melee.
8. **Wrong/Missing Consumables, Unenchanted Neck, or `Well Fed XP Boost` False Positive:**
   - **Check exact `sp=` IDs:** Verify a real raid flask (`Natural Precision [1293742]`, `Natural Accuracy [1293740]`, `Natural Aggression [1293741]`, or `Titans [17626]`), `Elixir of the Phalanx [1250920]`, `Mongoose [17538]`, `Gift of Arthas [11371]`, `Rumsey Rum [25804]`, `Dragonbreath Chili [15851]` (stacks with food!), and an actual stat `Well Fed` (`1248406` Stam / `1248422` Str / `1248420` Agi — **NOT** just `Well Fed XP Boost [1243969]`!). Check that **Neck is enchanted** (`Deflection`/`Agility`/`Strength`).
9. **Missing Free Biome/Creature-Type Trinket & Weapon Swaps (or Wearing `Glimmering Mithril` / `Seed of Eternity` on Farm):**
   - **Check:** Did the tank equip **`Seal of the Dawn [13209]`** on `Gharalis` & `Kathris` (`80%` Top-20 adoption!)? Did they equip `Vilebranch`/`Guard Captain` in **Hyjal** (Forest biome `+42` AP) and **swap it OFF in Barrow Deeps** (underground `+14` AP)? Did they equip `Drazhuul` / `Right Tusk` on Demon bosses (`Torment`, `Umbrinoth`) and `Adaptive Combat Assistant` + `Heart of Wyrmthalak` / `Chained Essence` on heavy AoE (`Council`, `Umbrinoth`, `Well of Sorrow`)?
10. **Dropping `Demoralizing Roar [sp=9898]` / `Faerie Fire [sp=9907]` — OR Spamming `Faerie Fire` for Omen of Clarity Procs:**
    - **Check:** If no Warrior maintains `Demoralizing Shout` (or Paladin `Vindication`), Bear MUST keep `Demoralizing Roar` at `>95%` uptime (uncapped AoE, cannot be dodged!). Conversely, check for wasted `Faerie Fire` spam (`>2–3 CPM`) when the debuff is already active — **Feral `Faerie Fire` was nerfed on Oct 15 and NO LONGER procs `Omen of Clarity`!**
11. **Missing High-SP External `Thorns [sp=9910]` & Form Uptime for Raid-Wide `RaidCrit`:**
    - **Check:** On AoE/Council fights (`Council of Thorns`, `Well of Sorrow`, `Bandalar`, `Elder Tangleclaw`), check `Thorns` average hit damage (`~60+` avg from a Spell Power Balance/Resto Druid vs `~18` from self-cast Bear Thorns — worth **`200–300 DPS`** on Council!). For crit buffs, remember **`Leader of the Pack [sp=24932]` and `Moonkin Aura [sp=24907]` are BOTH `45 yd` raid-wide and grant the EXACT SAME `+3%` Melee, Ranged, AND Spell Crit** (`RaidCrit` `SingleAura`) — swapping between them loses **zero** crit for anyone; only verify that at least one Feral/Balance Druid stays in form within `45 yd`!
