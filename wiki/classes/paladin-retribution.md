# Retribution Paladin — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Sim Commit:** `3fd7059` | **Live Meta Snapshot:** `2026-12-30` (`Hyjal Summit 20m` & `The Barrow Deeps 10m`)
> **Synced Sim APLs & Builds:** [`default.apl.siml`](../apls/paladin/retribution/default.apl.siml) · [`holy_shock.apl.siml`](../apls/paladin/retribution/holy_shock.apl.siml) · [`uw_sor_sof.apl.siml`](../apls/paladin/retribution/uw_sor_sof.apl.siml) · [`build_unsealed_wrath.siml`](../apls/paladin/retribution/build_unsealed_wrath.siml) · [`build_holy_shock.siml`](../apls/paladin/retribution/build_holy_shock.siml) · [`buffs.siml`](../apls/paladin/retribution/buffs.siml) · [`defaults.siml`](../apls/paladin/retribution/defaults.siml)
> **Cross-References:** [Protection Paladin](./paladin-protection.md) · [Holy Paladin](./paladin-holy.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit Bosses](../bosses/hyjal-summit.md) · [Barrow Deeps Bosses](../bosses/barrow-deeps.md) · [Weekly Meta (`2026-12-30`)](../meta/2026-12-30-weekly-meta.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

In **World of Warcraft: Forever (Patch 1.60.1)**, Retribution Paladin is transformed from Vanilla's low-DPS auto-attack support spec into a **competitive hybrid Physical/Holy melee DPS** (**#7/23 DPS** across Hyjal Summit at `1,104.4` avg Top-20 median / `1,245.2` avg `#1`; **#11/23 DPS** across Barrow Deeps at `986.7` avg Top-20 median / `1,102.4` avg `#1`) with elite raid utility (1-hour baseline Blessings, raid-wide Resistance Auras, global Judgement refreshing via `Sacred Arbiter`, Cleanse, Blessing of Protection, Lay on Hands, and immune-soaking via `Divine Shield`).

Retribution has **two distinct talent archetypes** that cannot coexist in 51 points:
1. **Unsealed Wrath Retribution (`12/8/31` or `14/6/31`)** — The overwhelming live raid meta (**95.4% of Hyjal Top-20; 96.7% of Barrow Deeps Top-20**). Pools 3 stacks of `Echo of Command [sp=1311703]` on slow 2H swings, then swaps to `Seal of Righteousness [sp=20293]` to unleash all 3 stored Command rolls simultaneously alongside Righteousness.
2. **Holy Shock / "Shockadin" (`23/0/28` or `21/0/30`)** — A niche Holy-tree hybrid (**3.8% Hyjal; 3.3% Barrow**) trading `Unsealed Wrath` and `Divine Intellect`/`Precision` for `Holy Shock [sp=20930]` (10s CD), `Divine Favor [sp=20216]`, `Consecrated Ground [sp=1310905]` (+10% Holy damage to first 4 Consecration targets), `Divine Precision [sp=1310904]` (+8% Holy spell hit), and `Purifying Power [sp=429144]` (-33% Exorcism/Holy Wrath CD).

### Core Forever Mechanics & Engine-Verified Formulas (`wowsims/forever`)

| Mechanic / Spell | Exact Spell ID(s) | Classic+ Forever Behavior (Verified from Go Engine & DBC) |
|---|---|---|
| **Unsealed Wrath** | Talent `[sp=1310735]`<br>Echoes: Command `[sp=1311703]`, Righteousness `[sp=1311704]`, Fury `[sp=1311701]`, Justice `[sp=1311705]`, Light `[sp=1328198]`, Wisdom `[sp=1328206]` | **Replaces Vanilla/TBC swing-window twisting.** Each landed white MH swing stores 1 Echo stack of your active Seal (`15s` duration, max `3` stacks, `100ms` ICD). Landing a swing under a **different** Seal consumes all stored Echo stacks after a spell batch and rolls the stored Seal once per stack (`3` stacks of Echo of Command = 3 independent `7 PPM` SoC rolls on the swap swing).<br>**CRITICAL ENGINE RULES:**<br>1. Stored `Echo of Command` rolls **ignore** SoC's `1.0s` ICD and do **not** start it.<br>2. **Windfury Totem `[sp=10610]`** hits and **extra attacks** (`Hand of Justice [sp=15600]`) **NEVER store or consume Echo stacks** (`HearsCountedSwings = false`, `100ms` ICD), even though Windfury hits *do* proc active Seals and refresh Judgement debuffs.<br>3. **Swapping your main-hand weapon immediately clears all Echo stacks.** |
| **Holy Strike (Rank 8)** | `[sp=10333]` | **New Forever primary melee strike:** `20` mana, `10s` CD, `1.5s` GCD, instant. Deals **50% normalized weapon damage + 97–121 flat Holy damage** as 100% Holy school on the **melee special hit/crit table (200% crit)**. Own Spell Power scales at `0.429` **through the 50% weapon multiplier** (~`0.2145` effective own SP), while `Judgement of the Crusader` adds at the full `0.429` coefficient. |
| **Sacred Arbiter** | `[sp=1311087]` | Increases `Holy Strike` damage by **+20%** and causes landed `Holy Strike` hits to **refresh ALL active Judgement debuffs on the target** (including Judgements applied by other Paladins). |
| **Judgement** | Cast `[sp=20271]`<br>JoC R5 `[sp=20966]`<br>JoR R8 `[sp=20286]`<br>JotC R6 `[sp=20303]`<br>JoF R7 `[sp=20414]` | **Off the GCD**, `6%` base mana, `10s` base CD (`8.0s` w/ 2/2 `Improved Judgement [sp=25956]`; **`7.5s`** w/ 5pc T1 `Justice Battlegear`). **No longer consumes your active Seal.**<br>• **JoC `[sp=20966]`**: `194–211` (`388–422` if stunned/incapacitated) + `0.429` SP. **Melee hit/crit table (200% crit, 8% hit cap, cannot be dodged/parried/blocked, benefits from `Conviction`)**.<br>• **JoR `[sp=20286]`**: `187–203` + `0.429` SP. **Ranged hit/crit table (200% crit, 8% hit cap, cannot be blocked — BUGGED with `Conviction`, see below!)**.<br>• **JotC `[sp=20303]`**: `40s` debuff, `+161` Holy damage taken (`+194` with `Libram of Fervor [item=23203]`); improved SotC bonus is baseline. Refreshed by white swings, Windfury strikes, and `Sacred Arbiter` Holy Strike. |
| **Seal of Command (Rank 5)** | Seal `[sp=20920]`<br>Proc `[sp=20424]` | `210` base mana (`189` w/ 5/5 Benediction), `30s` dur. **`7 PPM`** (`proc% = 7 / (60 / weaponSpeed)` → `43.2%` on 3.7s weapon, `44.3%` on 3.8s), `1.0s` ICD on normal swings. Deals **`70%` unnormalized weapon damage (`80.5%` w/ 5/5 `Improved Seals [sp=20224]`) + `0.29` SP** (own SP multiplied by weapon %; JotC & creature-type SP at full `0.29`). Counts as a **real melee special hit** (`Not a Proc`): triggers weapon enchants, Crusader, Windfury? (no, MH special triggers Crusader/HoJ/Wyrmthalak/Chili). |
| **Seal of Righteousness (Rank 8)** | Seal `[sp=20293]`<br>Proc `[sp=25713]` | `200` base mana (`180` w/ 5/5 Benediction), `30s` dur. Guaranteed proc on every landed white swing & Windfury strike; **cannot miss** (`OutcomeMeleeSpecialCritOnly`, **200% melee crit multiplier**!). **Triggers weapon "Chance on hit" procs** (Crusader, Wyrmthalak, Dragonbreath Chili, HoJ). 2H formula: `(17.86 × weaponSpeed × 1.2) + 0.12 × (SP + JotC)` (1H: `0.10` SP coeff). Buffed +15% by 5/5 `Improved Seals [sp=20224]`. |
| **Consecration (Rank 5)** | Cast `[sp=20924]`<br>Tick `[sp=1280349]` | **Baseline at lvl 20** (no longer a Holy talent). `565` base mana (reduced `-40%` by 2/2 `Holy Conduit [sp=1237268]` and `-10%` by 5/5 `Benediction [sp=20101]`), `8s` CD, `8` ticks over `8s`. Deals `12`/tick (`96` base) to all enemies **PLUS an additional `27`/tick (`216` base) + `0.042`/tick (`0.336` total) SP scaling to the first 4 enemies**! **Every tick rolls spell hit (17% cap) AND CAN CRIT (150% spell crit)!** Its initial landing also rolls per-enemy proc triggers. |
| **Hammer of Wrath (Rank 3)** | `[sp=24239]` | `425` base mana (`-40%` Holy Conduit; `-10%` Benediction when instant), `6s` CD, **`1.0s` GCD** (shorter than standard `1.5s` GCD!), `1.0s` base cast time (**INSTANT** with 5/5 `Champion of the Light`; `0.4s` cast with 3/5 in Shockadin — resets swing timer if non-instant!). `489–538` + `0.429` SP, usable `≤20%` HP. **Ranged hit/crit table (200% crit, BUGGED with `Conviction`)**. |
| **Champion of the Light** | `[sp=1311084]` | **5-rank Retribution Tier 6 talent** *(note: Wowhead's Stats page erroneously mentions "3/3")*: converts **12/24/36/48/60% of total Intellect into Spell Power** AND reduces `Hammer of Wrath` cast time by `0.2/0.4/0.6/0.8/1.0s`. Makes `Arcane Brilliance [sp=23028]`, `Divine Intellect [sp=20257]`, and gear Intellect direct DPS stats! |
| **Vengeance** | Talent `[sp=20049]`<br>Buff `[sp=20050]` | 3 ranks (requires `Seal of Command`): **+1/2/3% Physical & Holy damage per stack**, stacking up to **5 times (+15% total)** for `30s` after **any non-periodic critical strike** (including items, trinkets, and explosives). The stack gained from a crit queues *after* Seal procs triggered by that same swing. |
| **Two-Handed Weapon Spec** | `[sp=20111]` | **+2/4/6% ALL Physical AND Holy damage** while wielding a 2H weapon (includes magic-defense and ranged-defense Holy spells: Consecration, Judgements, Exorcism, HoW, Holy Shock) AND **-7/14/20% all threat generated**. |
| **Sanctified Judgement** | `[sp=1311074]` | `33/66/100%` chance on any Judgement to refund **`20/40/60%`** of the active Seal's *current discounted mana cost* (post-Benediction), even if the Judgement misses. Core mana engine for Seal twisting. |
| **Exorcism (R6) & Holy Wrath (R2)** | Exorcism `[sp=10314]`<br>Holy Wrath `[sp=10318]` | Undead & Demon targets only. `Exorcism`: `345` base mana (`-40%` Holy Conduit, `-10%` Benediction), `15s` CD (`10s` w/ 2/2 Purifying Power), instant, `491–545` + `0.429` SP (magic hit/crit). `Holy Wrath`: `805` base mana, `60s` CD, `2.0s` cast (resets swing timer), `498–584` + `0.190` SP + `2s` AoE stun (AoE cap counts Undead/Demons only). |
| **Holy Shock (Rank 4) & Divine Favor** | Cast `[sp=20930]` / Dmg `[sp=25902]`<br>DF `[sp=20216]` | `Holy Shock`: `325` base mana, **`10s` CD** (down from 30s in Vanilla), instant, `334–362` + `0.429` SP (magic hit/crit, 150% crit). `Divine Favor`: `2 min` CD, **off the GCD**, guarantees 100% crit on next Holy Shock/heal (charge consumed even if resisted). |
| **Divine Shield (Rank 2)** | `[sp=1020]`<br>Forbearance `[sp=25771]` | `5 min` CD, `12s` full immunity. **Forever change:** reduces **all damage dealt by 50%** instead of Vanilla's attack speed penalty. **Pro Tech:** Pair with a **`/cancelaura Divine Shield`** macro to immune/cleanse a lethal boss mechanic (e.g., `Crushing Brambles`, Council debuffs, Ala'ro burst) and cancel within `1–2s` (`#1` Council held Divine Shield for just `0.69%` = `1.9s`!). |
| **Removed / Reworked Utility** | Blessings `[sp=20217]`/`[sp=25291]`/`[sp=25290]`<br>Voice of Truth `[sp=1310897]` | `Blessing of Salvation` and `Sanctity Aura` are **REMOVED**. `Blessing of Kings` is baseline (lvl 20); all Blessings last **1 hour**. Fire/Frost/Shadow Resistance Auras are **raid-wide** (30 yd). `Lay on Hands [sp=10310]` CD reduced to **20 min**. `Voice of Truth [sp=1310897]` (3m CD) grants 6s silence/interrupt immunity. `Retribution Aura [sp=10301]` base 20 Holy dmg (known live bug: currently scales off the *target's* SP rather than the Paladin's). |

> [!WARNING]
> **Engine-Verified Live Bug — `Conviction [sp=20117]` Misses Ranged-Table Holy Spells:**
> In Patch `1.60.1` (`forever-bugs #643`, verified in `sim/paladin/talents_retribution.go`), `Conviction` (+6% crit while wielding a melee weapon) **fails to apply to `Judgement of Righteousness [sp=20286]`, `Hammer of Wrath [sp=24239]`, and `Judgement of Fury [sp=20414]`** because all three roll on the ranged defense table! Meanwhile, **`Judgement of Command [sp=20966]`** rolls on the melee table and **DOES** receive the full `+6%` crit from Conviction. **Practical takeaway:** Always time `Judgement` to unleash `Seal of Command` rather than `Seal of Righteousness` whenever possible!

### Races (Alliance & New Horde Undead Paladin)

Weapon-skill racials are gone in Forever; **Undead Paladin** is newly available for Horde. All three races sim within ~`0.3%` of each other:
- **Undead (Horde — only option):** `Touch of the Grave [sp=1260189]` (proc `[sp=1260198]`: 20% chance on Paladin spells/attacks to drain up to 5% max HP, `15s` ICD — adds ~`11–14 DPS` + passive self-healing, edges out Human by `~2–3 DPS` in Pre-BiS sim), `Will of the Forsaken [sp=7744]` (fear/charm/sleep break — huge on fear bosses like Gharalis/Kathris/Umbrinoth), `Cannibalize [sp=20577]` (7% HP & Mana per 2s for 10s between trash pulls).
- **Human (Alliance):** `Ruthless [sp=20597]` (+1% unified melee/spell crit), `The Human Spirit [sp=20598]` (+10% Spirit — pairs nicely with `Reverence`), `Will to Survive [sp=1259718]` (3m stun break).
- **Dwarf (Alliance):** `Artisan's Precision [sp=1259719]` (+1% unified melee/spell hit — frees 10 Hit Rating or 1 pt in `Precision`), `Big Game Hunter [sp=1259721]` (+5% damage vs Beasts — massive on `Old Gloomlurker`, `Chillhowl`, `Elder Tangleclaw`, `Tracker Stillwind`'s pets), `Stoneform [sp=20594]` (bleed/poison/disease immunity + -10% physical dmg taken for 8s).

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

> [!IMPORTANT]
> **Guide vs. Sim vs. Live Top-20 Discrepancy — Unsealed Wrath Crushes Shockadin:**
> - **Wowhead Guide:** Presents `12/8/31` Unsealed Wrath and `23/0/28` Holy Shock as close peer options.
> - **Wowsims Forever:** In Pre-BiS with a **Manual Crowd Pummeler (`[item=9449]`)** weapon-swap, `23/0/28` Shockadin sims slightly ahead (`954.3` vs `928.0` ST; `1,800.0` vs `1,676.7` Multi-Target), *but* in Phase 1 Raid BiS (`Drazhuul`/`Wyr'raendor`), MCP swapping becomes a DPS loss and `Unsealed Wrath` pulls ahead. Note also that Wowsims' `TestRetribution` suite runs `14/6/31` (2/2 Reverence, 1/3 Precision) while `build_unsealed_wrath.siml` runs `12/8/31`.
> - **Live Top-20 Meta (`2026-12-30`):** **Unsealed Wrath owns `95.4%` (`248/260`) of Hyjal Summit Top-20 and `96.7%` (`174/180`) of Barrow Deeps Top-20!** Pure `12/8/31` alone accounts for **`224/260` (`86.2%`)** in Hyjal and **`164/180` (`91.1%`)** in Barrow Deeps. Holy Shock (`23/0/28` + `21/0/30`) represents only **`10/260` (`3.8%`)** in Hyjal and **`6/180` (`3.3%`)** in Barrow Deeps — though `23/0/28` did claim **`#1` on Elder Tangleclaw (`1,428.1 DPS`)**!

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype | Hyjal Summit Top-20 (`N=260`) | Barrow Deeps Top-20 (`N=180`) | Guide / Sim Status & Key Difference |
|---|---|---:|---:|---|
| **`12/8/31`** | **Unsealed Wrath (Standard)** | **224 / 260 (86.2%)** | **164 / 180 (91.1%)** | **Dominant Live Meta + Wowhead + Sim Default (`build_unsealed_wrath.siml`).** `5/5 Divine Intellect`, `3/3 Precision` (+3% hit), `0/2 Reverence`. |
| **`14/6/31`** | **Unsealed Wrath (Mana/Reverence)** | **20 / 260 (7.7%)** | **7 / 180 (3.9%)** | **Sim Test Suite (`UnsealedWrathTalents`) + `#1` Bandalar (`1,461.9`) & `#1` Umbrinoth (`1,232.1`)!** Trades 2 pts `Precision` → `2/2 Reverence [sp=1310899]` (30% in-combat Spirit regen) when hit-capped via gear or on marathon fights (`Umbrinoth` 7:50 med). |
| **`13/7/31`** | **Unsealed Wrath (Hybrid Precision)** | **4 / 260 (1.5%)** | **3 / 180 (1.7%)** | Gear-exact hit-cap split: `1/2 Reverence` + `2/3 Precision` (+2% hit). |
| **`23/0/28`** | **Holy Shock ("Shockadin")** | **8 / 260 (3.1%)** | **3 / 180 (1.7%)** | **Wowhead & Sim (`build_holy_shock.siml`) alternate; `#1` Elder Tangleclaw (`1,428.1`)!** Takes `Holy Shock`, `Consecrated Ground` (+10% Holy dmg on 4 targets), `Divine Precision` (+8% Holy hit), `Purifying Power`, `3/5 Champion of the Light`. |
| **`21/0/30`** | **Holy Shock (5/5 CotL Variant)** | **2 / 260 (0.8%)** | **3 / 180 (1.7%)** | Drops 2 Holy utility pts (e.g., `Purifying Power`/`Infusion`/`Reverence` depending on fight) to reach `5/5 Champion of the Light` (instant HoW + 60% Int→SP) while keeping `Holy Shock`. Seen on `Ala'ro`, `Khalith`, `Tangleclaw`. |
| **`0/21/30`** | **Off-Tank / Hybrid Prot-Ret** | **1 / 260 (0.4%)** | **0 / 180 (0.0%)** | Niche Council of Thorns (`3347`) hybrid build (`Swift Judgement`/`Holy Shield` utility without `Unsealed Wrath`). |

### Decoded Point-by-Point Talent Builds

#### 1. Standard Unsealed Wrath (`12/8/31`) — `050050002-503-05233011201301351`
- **Holy (12):** `Divine Strength 5/5 [sp=20262]` (+10% Str), `Improved Seals 5/5 [sp=20224]` (+15% Seal/Judgement dmg), `Holy Conduit 2/2 [sp=1237268]` (-40% mana cost on Consecration, Holy Wrath, Exorcism, Hammer of Wrath).
- **Protection (8):** `Divine Intellect 5/5 [sp=20257]` (+10% Int → feeds Mana & `Champion of the Light` SP), `Precision 3/3 [sp=20189]` (+3% unified Melee/Ranged/Spell Hit).
- **Retribution (31):** `Benediction 5/5 [sp=20101]` (-10% instant mana cost), `Improved Judgement 2/2 [sp=25956]` (-2s Judgement CD → 8s), `Conviction 3/3 [sp=20117]` (+6% crit, melee/magic), `Sanctified Judgement 3/3 [sp=1311074]` (100% chance to refund 60% judged Seal cost), `Seal of Command 1/1 [sp=20375]`, `Pursuit of Justice 2/2 [sp=26022]` (+15% run speed), `Sacred Arbiter 1/1 [sp=1311087]` (+20% Holy Strike dmg & refreshes all Judgements), `Two-Handed Weapon Specialization 3/3 [sp=20111]` (+6% Phys/Holy dmg, -20% threat), `Repentance 1/1 [sp=20066]`, `Vengeance 3/3 [sp=20049]` (5×3% = +15% Phys/Holy dmg), `Champion of the Light 5/5 [sp=1311084]` (60% Int→SP, instant HoW), `Unsealed Wrath 1/1 [sp=1310735]`.
- **1 Flex Point in Ret Tree (Row 1–4):** Put your 1 filler point into **`1/3 Vindication [sp=9452]`** (if raid lacks AP debuff; used by `#1` Wild King & `#1` Bandalar), **`1/2 Unyielding Faith [sp=9453]`** (fear/disorient duration cut; Wowhead/Sim default), **`1/5 Deflection [sp=20060]`** (used by `#1` Council), or **`1/2 Eye for an Eye [sp=9799]`** (boss crit reflect).

#### 2. Mana / Hit-Capped Unsealed Wrath (`14/6/31`) — `050250002-501-05233011201301351`
- Identical to `12/8/31` except move **2 points from `Precision` (`3/3 → 1/3`) into `Reverence 2/2 [sp=1310899]`** (30% Spirit mana regen while casting).
- **When to Swap:** Whenever your gear already provides **≥7% Hit** (or **≥6% Hit as Dwarf**), OR on sustained 4–8 minute Consecration marathons (`Umbrinoth`, `Ala'ro`, `Sonya Darkhallow`, `Bandalar` with Hexcalibur).

#### 3. Holy Shock / "Shockadin" (`23/0/28`) — `05025210221021--0523300121130133`
- **Holy (23):** `Divine Strength 5/5`, `Reverence 2/2`, `Improved Seals 5/5`, `Purifying Power 2/2 [sp=429144]` (-33% Exorcism/Holy Wrath CD), `Divine Favor 1/1 [sp=20216]`, `Holy Conduit 2/2`, `Divine Precision 2/2 [sp=1310904]` (+8% Holy spell hit), `Infusion of Light 1/2 [sp=426065]`, `Consecrated Ground 2/2 [sp=1310905]` (+10% Holy damage to first 4 enemies in Consecration), `Holy Shock 1/1 [sp=1311606]`.
- **Protection (0):** *Warning: loses `Divine Intellect 5/5` AND `Precision 3/3` — you must gear the full `8%` (80 rating) melee hit cap (70 as Dwarf)!*
- **Retribution (28):** Same core as `12/8/31`, dropping `Unsealed Wrath` and reducing `Champion of the Light` to **`3/5`** (`36%` Int→SP; `HoW` has a **`0.4s` cast time** that resets your swing timer!). Sim takes `1/2 Eye for an Eye` + `1/1 Repentance`; Wowhead takes `2/3 Vindication` (`0/1 Repentance`).
- **When to Swap:** Burst 2–4 target cleave fights where `Consecrated Ground` (+10% Holy dmg to first 4 targets) shines (`Elder Tangleclaw`, `Bandalar`), heavy Undead/Demon spam (`Purifying Power` 10s Exorcism), or hybrid off-healing roles.

---

## 3. Rotation, Cooldowns & Translated Sim APL

All live rotation priorities below are translated directly from the synced `wowsims/forever` APLs: [`default.apl.siml`](../apls/paladin/retribution/default.apl.siml), [`holy_shock.apl.siml`](../apls/paladin/retribution/holy_shock.apl.siml), and [`uw_sor_sof.apl.siml`](../apls/paladin/retribution/uw_sor_sof.apl.siml).

### A. Unsealed Wrath (`12/8/31` / `14/6/31`) — Translated `default.apl.siml`

#### Pre-Pull & Opener
1. **`-20s`**: Activate assigned Aura (`Retribution Aura [sp=10301]` or assigned raid-wide Resistance Aura).
2. **`-1.5s`**: Cast **`Seal of the Crusader [sp=20308]`** (if assigned `Judgement of the Crusader`; otherwise pre-cast `Seal of Command [sp=20920]`).
3. **Pull (`0.0s`, running in at 10 yd)**: Cast **`Judgement [sp=20271]`** (off-GCD, applies `JotC [sp=20303]`), immediately swap to **`Seal of Command [sp=20920]`**, pop on-use trinket (`Blackhand's Breadth [sp=1318944]` / `Chained Essence [sp=12766]`) + **`Major Spellblasting Potion [sp=1251932]`** (within `0:02–0:05` so a second potion comes up at `2:05`!), and open in melee with auto-attack → **`Holy Strike [sp=10333]`** → **`Consecration [sp=20924]`**.

#### Single-Target Priority (3-Stack SoC ↔ 1-Stack SoR Echo Twisting)
The APL maintains a **`3:1` Echo Twist cadence**: pool **`3` stacks of `Echo of Command [sp=1311703]`**, swap to `Seal of Righteousness [sp=20293]` for **1 swing** (unleashing `SoR` + `3x` `SoC` rolls!), then immediately swap back to `Seal of Command [sp=20920]` once `1` stack of `Echo of Righteousness [sp=1311704]` lands:

1. **`Judgement [sp=20271]` (OFF-GCD)** — Cast strictly on cooldown (`8.0s` / `7.5s` w/ 5pc T1). Target **7.0–7.8 CPM**. *Crucial:* Never judge while `Seal of Fury` is active (taunts). Try to ensure `Seal of Command` is active when Judgement comes ready (so you unleash `JoC` with `+6%` Conviction crit instead of bugged `JoR`).
2. **Major Cooldowns / Combat Potion / Explosives** — `Major Spellblasting Potion [sp=1251932]` (2m CD, 30s dur), on-use trinkets, `Goblin Sapper Charge [sp=13241]` / `SAF-T Clever Dynamite [sp=1269282]` / `Holy Hand Grenade of Alterac [sp=1317268]`.
3. **`Hammer of Wrath [sp=24239]` (`≤20%` HP)** — Cast on cooldown (`6s` CD, **`1.0s` GCD**). Instant with `5/5 Champion of the Light` (zero swing-timer loss!).
4. **`Holy Strike [sp=10333]`** — Cast on cooldown (`10s` CD; target **5.5–6.1 CPM**). Deals heavy Holy damage AND refreshes all raid Judgements via `Sacred Arbiter`.
5. **Swap to `Seal of Command [sp=20920]` (`$should_refresh_soc`)** — Cast as soon as you land **1 melee swing under `Seal of Righteousness`** (`Echo of Righteousness >= 1` stack) OR if `SoC` will expire before your next swing OR if both Seals/Echoes have stalled (`$twist_has_stopped`).
6. **Swap to `Seal of Righteousness [sp=20293]` (`$should_refresh_sor`)** — Cast **ONLY WHEN BOTH** conditions hold:
   - You have **`3` stacks of `Echo of Command [sp=1311703]`**, **AND**
   - **`$judgement_outlasts_the_swap`:** `Judgement.time_to_ready >= swing_timer_remaining + 1.5s GCD`! *(Why? So you don't accidentally force Judgement to sit unused or fire a weaker, Conviction-bugged `Judgement of Righteousness` instead of `Judgement of Command`! If Judgement is about to come off CD, hold `SoC`, Judge `SoC` off-GCD, then immediately swap to `SoR`!)*
7. **`Consecration [sp=20924]` (if `Mana >= 10%`)** — **Cast nearly on cooldown even on Single-Target!** Forever Consecration deals bonus damage + `0.336` SP scaling to the first 4 targets AND every tick can crit. Live `#1` pure single-target parses (`The Wild King`) sustain **`84.5%` uptime (`6.1 CPM`, `9.3%` of total DPS)**. Drop Consecration *only* if dropping below `10%` mana (to preserve Seal-swap mana).
8. **`Exorcism [sp=10314]` (if `Mana >= 10%` & target is Undead or Demon)** — High-value filler (`15s` CD) on `Gharalis`, `Kathris`, `Torment of the Sayaad`, `Umbrinoth`, `Sonya Darkhallow`, and Undead/Demon trash.

> [!CAUTION]
> **Guide vs. Sim/Live Discrepancy — Consecration on Single-Target:**
> Wowhead's rotation guide labels `Consecration` as *"(Optional)... doesn't add a substantial amount of damage in single-target scenarios."* **This is wrong for Forever Patch `1.60.1`.** Both `default.apl.siml` (priority line above Exorcism, active whenever `mana >= 10%`) and live `#1` logs confirm Consecration is **~9.3% of ST DPS** (`104.7 DPS` on `The Wild King`), **26.0%** on light cleave (`Bandalar`), and **42.3%** on heavy AoE (`Council of Thorns`).

#### 2–3 Target Cleave & AoE / Trash Priority
- **Consecration `[sp=20924]` jumps to Priority #1** (keep **`85–90%+` uptime, `6.5–7.2 CPM`**; never delay it for Seal swaps on 3+ targets).
- **Dragonbreath Chili `[item=12217]` (`[sp=15851]`)** is mandatory — position facing the pack so every `10s`-ICD frontal cone hits all targets (hit for **`442.5 DPS = 18.8%`** of `#1` Council of Thorns!).
- **Stack Engineering & AoE Trinkets:** Pop `Chained Essence of Eranikus [item=10455]` when ALL adds are active (it only tags targets present at activation!), `Smokey's Lighter [item=13171]` on Plant packs (`Council`, `Bandalar`), `Goblin Sapper Charge [sp=13241]`, and `SAF-T Clever Dynamite [sp=1269282]` / `Dense Dynamite [sp=23063]` on cooldown.
- **Avoid hard-casting `Holy Wrath [sp=10318]` on 1–2 targets** (`2.0s` cast resets your swing timer and costs `805` base mana); only cast it on 4+ Undead/Demon trash pulls right after a white swing for the AoE burst + `2s` stun.
- **Keep twisting 3-stack SoC → SoR** on the highest-HP priority mob in between Consecration and Holy Strike GCDs (remember `SoC` procs and `SoR` procs both roll `Dragonbreath Chili` and `Crusader`!).

### B. Holy Shock ("Shockadin" `23/0/28`) — Translated `holy_shock.apl.siml`
- **Seal Choice:** Uses `Seal of Command [sp=20920]` with slow 2H weapons (≥3.4s) OR `Seal of Righteousness [sp=20293]` with fast weapons (≤2.8s) or during `Manual Crowd Pummeler` Haste windows. Refreshes Seal only when `≤10s` remain and no major cooldown (`Consecration`, `Holy Shock`, `Holy Strike`, `Exorcism`) comes ready within 1 GCD.
- **Priority Order:**
  1. `Judgement [sp=20271]` (off-GCD, on CD)
  2. **`Consecration [sp=20924]`** (mandatory on CD — activates `Consecrated Ground [sp=1310905]` for **+10% Holy damage** to the first 4 enemies!)
  3. Refresh active Seal (only in free GCD gap)
  4. `Holy Strike [sp=10333]` (on CD)
  5. `Divine Favor [sp=20216]` (off-GCD, immediately before `Holy Shock` on CD — 2m CD)
  6. **`Holy Shock [sp=20930]`** (on CD, `10s` CD)
  7. `Hammer of Wrath [sp=24239]` (`≤20%` HP) — **SWING-TIMER TRAP:** With `3/5 Champion of the Light`, HoW has a **`0.4s` cast time** that resets your swing timer! Cast **ONLY within `0.2s` after a white melee swing** (`auto_time_since_last < 0.2s`) unless running `21/0/30` (5/5 CotL).
  8. `Exorcism [sp=10314]` (`10s` CD with 2/2 `Purifying Power` on Undead/Demons).

### C. Niche Fast-Weapon / MCP Twisting (`uw_sor_sof.apl.siml`)
- If running `Unsealed Wrath` with a fast weapon (e.g., Pre-BiS `Manual Crowd Pummeler [item=9449]` 50% haste opener), `SoC` proc chance collapses; the APL instead twists **`3` stacks `Echo of Righteousness [sp=1311704]` → `1` stack `Echo of Fury [sp=1311701]`**, **strictly gating `Judgement` so it NEVER fires under `Seal of Fury` (taunts!)** and requiring mana to pay for both swaps (`SoF` + back to `SoR`) plus `$judgement_outlasts_the_swap`.
- **Important Sim Finding:** In Phase 1 Raid gear (`Drazhuul`/`Wyr'raendor`/`Hexcalibur`), swapping to MCP **loses DPS** (`HolyShockSettings` disables `enableItemSwap` for P1 BiS) and weapon-swapping **wipes all stored Unsealed Wrath Echo stacks**. Stick to standard `SoC ↔ SoR` twisting in raids.

### D. Cooldown, Potion, Mana & Cancelled Divine Shield Alignment
- **Potions (`2m` CD):** Drink **`Major Spellblasting Potion [item=250937]` (`[sp=1251932]`, +47 SP for 30s)** at `0:02–0:05` so you get a full 30s opener AND a guaranteed 2nd potion at `2:05` (beats `Major Frenzy Potion` for both builds). On >4 min fights where mana runs dry, use **`Demonic Rune [item=12662]` / `Dark Rune [item=20520]`** first (shares CD with Healthstones, NOT potions!), and only substitute `Major Mana Potion [item=13444]` if runes + `Judgement of Wisdom` + `Mana Spring Totem` cannot sustain Consecration.
- **Cancelled `Divine Shield [sp=1020]` Macro:** Because Forever Divine Shield cuts damage dealt by `-50%`, never sit in a full 12s bubble unless dying is otherwise guaranteed. Use a double-tap macro:
  ```macro
  #showtooltip Divine Shield
  /cancelaura Divine Shield
  /cast Divine Shield
  ```
  Tap once to purge/immune a lethal root, debuff, or boss AoE (`Crushing Brambles`, `Council`, `Ala'ro`), tap again 1–2s later to resume 100% DPS!

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Exact Classic+ Forever Rating Conversions & Caps (`sim/core/base_stats_auto_gen.go`)

Forever merges Melee, Ranged, and Spell **Hit** and **Crit** into unified stats, introduces **Expertise** and **Haste** ratings, and dramatically shrinks gear Weapon Skill (`Edgemaster's` is only `+1`).

| Stat / Cap | Forever Conversion | Boss (Lvl 63) Cap | Retribution Paladin Notes |
|---|---|---|---|
| **Melee / Ranged Hit** | **`10 Hit Rating = 1%`** | **`8.0%` (`80` rating)** | **`50` rating** with `3/3 Precision` (`40` for Dwarf); **`70` rating** with `1/3 Precision` (`14/6/31`); **`80` rating** for Shockadin (`0/3 Precision`). Covers white swings, Windfury, Holy Strike, SoC, JoC, JoR, HoW. |
| **Spell Hit (Holy)** | **`10 Hit Rating = 1%`** | **`17.0%` (`170` rating)** | Applies to Consecration ticks, Exorcism, Holy Wrath, Holy Shock. Never gear specifically to 17% as UW Ret, though excess hit past 8% still retains partial value (`~0.39` EP/pt). Shockadin gets `+8%` free from `2/2 Divine Precision`. |
| **Expertise (Soft — Dodge)** | **`10 Expertise Rating = 1%`** | **`6.5%` (`65` rating)** | Highest-value stat after Melee Hit cap. A dodged 2H swing loses the swing, its Seal proc, AND its Unsealed Wrath Echo stack! |
| **Expertise (Hard — Parry)** | **`10 Expertise Rating = 1%`** | **`14.0%` (`140` rating)** | Attack **from behind**! Wowsims `TestRetribution-SwitchInFrontOfTarget` drops from `928.0` → `806.6 DPS` (**`-13.1%` DPS loss** from frontal parries!). |
| **Critical Strike** | **`14 Crit Rating = 1%`**<br>`20 Agi = 1%` Melee Crit<br>`~54 Int = 1%` Spell Crit | None (soft-capped only by table) | Melee/Ranged crits deal **`200%`** damage (Autos, Holy Strike, SoC, SoR proc, JoC, JoR, HoW); Spell crits deal **`150%`** (Consecration, Exorcism, Holy Shock). Feeds 5-stack `Vengeance` (`+15%` damage). |
| **Haste** | **`10 Haste Rating = 1%`** | None | Scales auto-attacks, Windfury procs, SoR procs, Echo stacking speed, and GCD floor (`1.0s`). |
| **Intellect → Spell Power** | `1 Int = 0.60 SP` (`5/5 CotL`) | — | Also grants `15` Mana + `~0.0185%` spell crit per point, scaled by `+10%` `Divine Intellect` & `+10%` `BoK`. |

### Wowsims Forever EP Weights (`ui/specs/paladin/retribution/presets.ts`, `1 AP = 1.00`)

| Stat | Unsealed Wrath (`12/8/31`) EP | Holy Shock (`23/0/28`) EP | Notes |
|---|---:|---:|---|
| **Weapon Skill (+1)** | **31.70** | **27.80** | Below cap; rare in Forever |
| **Main-Hand Weapon DPS (+1)** | **14.25** | **14.36** | Single biggest slot upgrade; prefer `3.6–3.8s` for UW |
| **Hit Rating (per 1 rating / per 1%)** | **6.73 / 67.3** | **5.96 / 59.6** | Below 8% melee cap (drops to `~0.39` / `~1.02` Holy spell hit past cap) |
| **Expertise Rating (per 1 rating / per 1%)** | **5.34 / 53.4** | **4.61 / 46.1** | Below 6.5% dodge cap |
| **Crit Rating (per 1 rating / per 1%)** | **2.46 / 34.4** | **2.46 / 34.4** | Unified melee + spell crit (`14` rating = `1%`) |
| **Strength (+1)** | **2.40** | **2.40** | `2 AP` × `1.10` Divine Strength × `1.10` Kings |
| **Haste Rating (per 1 rating / per 1%)** | **2.07 / 20.7** | **1.60 / 16.0** | Stronger for UW (faster Echo cycles & SoC/WF swings) |
| **Agility (+1)** | **1.79** | **1.64** | `0.05%` melee crit per Agi (×1.10 Kings) |
| **Spell / Holy Damage (+1)** | **1.46** | **1.76** | Scales higher on AoE/Consecration & Shockadin |
| **Intellect (+1)** | **1.11** | **0.97** | `0.60 SP` (UW) vs `0.36 SP` (Shockadin 3/5 CotL) |
| **Attack Power (+1)** | **1.00** | **1.00** | Baseline |
| **Armor Penetration / Spell Piercing / MP5** | `0.25` / `0.17` / `0.03` | `0.24` / `0.17` / `0.30` | MP5 matters far more for Shockadin |

### Key Set Bonuses (Tier 1 vs. Pre-Raid T0.5 Soulforge)

- **Tier 1 — Justice Battlegear (`[item-set=2106]`, 6 pieces; crafted BoE variants count toward set, Unique-Equipped 1, raised to 2 via `Rousing Seed Pod [item=274379]`):**
  - **2pc (`[sp=1300951]`):** +1% Attack & Casting Speed.
  - **3pc (`[sp=1301036]`):** -5s `Hammer of Justice` CD.
  - **4pc (`[sp=1301084]` / `[sp=1335843]`):** +24 AP (+36 additional AP vs Undead).
  - **5pc (`[sp=1301702]`):** **-0.5s `Judgement` cooldown (`8.0s → 7.5s`)** — strong sustained ST bonus.
- **Pre-Raid T0.5 — Soulforge Armor (`[item-set=1673]`):**
  - **2pc:** +8 All Resistances | **3pc:** +8 MP5
  - **4pc (`[sp=450625]` → `[sp=27499]`):** `Crusader's Wrath` — `1 RPPM` proc granting **`+65` Spell Damage & Healing for `10s`** (used by BOTH `#1` Bandalar & `#1` Council!).
  - **6pc (`[sp=14047]`):** **`+23` Spell Damage & Healing** (worn by `#1` Council of Thorns!).

> [!NOTE]
> **Guide vs. Sim Discrepancy — 5pc Tier 1 vs. Full High-ilvl Offpieces:**
> - **Wowhead Guide & Sim `P1 Realistic` (`p1_realistic_unsealed_wrath.gear.siml`):** Wear **5pc Justice Battlegear** (skipping `Justice Crown` on Wowhead or `Justice Leggings` in Sim Realistic) + `Wyr'raendor, the Rotcleaver [278217]` to capture `-0.5s` Judgement CD without contesting rare ilvl 75 offpieces.
> - **Sim `P1 BiS` (`p1_unsealed_wrath.gear.siml`):** Drops **all 5pc T1 (`0/5`)** in favor of raw ilvl 72–75 offpieces (`Thaloruun [278488]`, `Pauldrons of Shattered Summits [278915]`, `Warplate of Burden [278452]`, `Destructive Bindings [278948]`, `Talons of the Iron Raven [279503]`, `Worldbreaker Belt [278989]`, `Undertow Legplates [278932]`, `Direclaw Greaves [278459]`) + `Drazhuul [278678]`.
> - **Shockadin (`23/0/28`):** **Never chases Ret T1 5pc** (or Holy T1 5pc `-1s` Holy Shock CD, whose caster-heal stats waste too much melee budget); wears 0pc T1 offpieces (`Scarletfang Vest [278935]` / `Convergence Plate [278500]`, `Deepburn Mantle [278946]`, `Talons of the Iron Raven [279503]`, `Undertow Legplates [278932]`, `Direclaw Greaves [278459]`, `King's Covenant [278495]`).

### Phase 1 Raid BiS & Pre-Raid Gear Highlights

| Slot | Sim P1 BiS (0pc T1 — UW) | Wowhead / P1 Realistic (5pc T1 — UW) | Pre-Raid BiS (4–6pc Soulforge) |
|---|---|---|---|
| **Head** | `Thaloruun, Crown of the Wild King [item=278488]` (Valdrus; ilvl 75) | `Thaloruun [278488]` (or `Justice Crown [280930]` if keeping Undertow Legs) | `Lionheart Helm [item=12640]` (UW) / `Stalwart Helm [item=250599]` (Shock/AoE) |
| **Neck** | `Locket of Forbidden Love [item=279498]` (Darlissa; ilvl 75) | `Gorget of Remorse [item=278475]` (Nythus) / `King's Covenant [278495]` (Shock) | `Nacreous Shell Necklace [item=22403]` / `Mark of Fordring [item=15411]` |
| **Shoulder** | `Pauldrons of Shattered Summits [item=278915]` (Umbrinoth) | `Justice Spaulders [item=280929]` (Kathris; T1) / `Deepburn Mantle [278946]` (Shock) | `Soulforge Spaulders [item=226969]` (T0.5) |
| **Back** | `Cloak of the Verdant Conclave [item=278446]` (Council; 16 Exp) | `Cloak of the Verdant Conclave [278446]` / `Astral Veil [278539]` (Shock) | `Arcanoweave Cloak [item=272411]` (75 Badges) |
| **Chest** | `Warplate of Burden [item=278452]` (Hyjal) / `Convergence Plate [278500]` | `Justice Breastplate [item=280928]` (Valdrus; T1) / `Scarletfang Vest [278935]` (Shock) | `Soulforge Breastplate [item=226973]` / `Timbermaw Tunic [item=252484]` |
| **Wrist** | `Destructive Bindings [item=278948]` (Umbrinoth; Hit/Haste) | `Vambraces of Echoing Stone [item=279494]` (Amethrax) / `Bracers of Borrowed Power [280211]` | `Soulforge Bracers [item=226970]` (T0.5) |
| **Hands** | `Talons of the Iron Raven [item=279503]` (Barrow; 20 Exp!) | `Justice Gauntlets [item=280925]` (Darlissa; T1) / `Huntmaster's Gauntlets [278277]` | `Soulforge Gauntlets [item=226975]` (T0.5) |
| **Waist** | `Worldbreaker Belt [item=278989]` (Umbrinoth) | `Moonsplitter Cord [item=278308]` / `Warbelt of the Wildlord [279497]` / `Winterhide Cinch [278616]` | `Soulforge Belt [item=226971]` (T0.5) |
| **Legs** | `Undertow Legplates [item=278932]` (Well of Sorrow; 26 Holy, 21 Crit!) | `Justice Leggings [item=280927]` (Sonya; T1) or `Undertow Legplates [278932]` | `Pristine Scorpid Leggings [item=252606]` (LW) |
| **Feet** | `Direclaw Greaves [item=278459]` (Council; 23 Holy, 14 Crit!) | `Justice Greaves [item=280926]` (Stillwind; T1) | `Soulforge Warboots [item=226974]` (T0.5) |
| **Rings** | `Ring of Violet Diamonds [item=278921]` + `Band of Fallen Ambition [item=280212]` | Same pair (`Signet of Darkhallow [278981]` #3) | `Don Julio's Band [item=19325]` + `Channeler's Ring [item=272406]` |
| **Weapons** | **ST:** `Drazhuul, Harvester of Empires [item=278678]` (`3.8s`, 67.1 DPS, 16 Hit, +AP vs Demons) or **`Wyr'raendor, the Rotcleaver [item=278217]`** (`3.7s`, 67.1 DPS, `2 PPM` 2-target Nature cleave `[sp=1306622]`, bonus vs Plants & Undead)<br>**AoE/Consecrate:** **`Hexcalibur [item=278661]`** (`3.4s`, 67.1 DPS, 28 Str/16 Int/13 Holy, `2.1 PPM` `+50 SP` proc `[sp=1308843]` — **68.2% uptime** on `#1` Bandalar!)<br>**Undead/Demons:** `Abysswalker Greathammer [item=280206]` (`3.6s`, `1.5 PPM` Holy proc `[sp=1307940]`, 3x vs Undead/Demons) | Same top 4 + R14 `Premier Grand Marshal's Demolisher [272858]` / `Premier High Warlord's Destroyer [272682]` (`3.8s`, 64.8 DPS, 25 SP) | `Destiny [item=647]` (`3.6s`, `1 PPM` `+200 Str [sp=17152]` — worn on `#1` Council!) / `Blackblade of Shahram [12592]` / Shockadin fast: `Blade of Hanna [2801]` (`2.0s`) or `MCP [9449]` |
| **Libram** | **`Libram of Fervor [item=23203]`** (`+33` JotC Holy dmg taken, `+48` SotC AP — worn by `#1` Wild King!) | **`Libram of Law [item=272435]`** (`+4%` Judgement damage, 50 Badges — worn by `#1` Bandalar & `#1` Council!) | `Libram of Fervor [23203]` / `Libram of Law [272435]` / `Libram of Infusion [279248]` (+6% Holy Shock crit) / `Libram of the Wild Sky [278278]` (-1s Holy Strike CD on Judgement vs Beasts!) |

### Live Top-20 Trinket Adoption Table (`2026-12-30`)

> [!IMPORTANT]
> **Guide/Sim vs. Live Top-20 Discrepancy — `Hand of Justice` Nerf & Situational Swaps:**
> Wowhead and Sim P1 BiS place **`Hand of Justice [item=11815]`** as co-BiS, yet in live Forever logs HoJ is only **#4 (`15.8%` Hyjal / `15.6%` Barrow)**! Why? Forever nerfed HoJ to **`1%` proc chance** (`3%` vs Dwarves only), **`2.0s` ICD**, `+12 AP`, AND extra attacks **cannot store/consume Unsealed Wrath Echoes**. Meanwhile, reworked **`Blackhand's Breadth [13965]`** (`30.4%` / `42.8%`) and **`Adaptive Combat Assistant [272437]`** (`28.8%` / `33.3%`) crush HoJ in live play, and **situational swaps** (`Rune of the Dawn`, `Chained Essence of Eranikus`, `Smokey's Lighter`) directly decide `#1` parses!

| Trinket | Item ID | Hyjal Top-20 (`N=260`) | Barrow Top-20 (`N=180`) | Exact Forever Effect (Verified from `wowsims/forever`) & Usage |
|---|---:|---:|---:|---|
| **Heart of Wyrmthalak** | `22321` | **186 (71.5%)** | **139 (77.2%)** | `+13 FR` + **`Flame Lash [sp=27656]` → `[sp=27655]` (`1.95 RPPM`, 140 base Fire dmg, scales/procs off melee & seals)**. Undisputed #1 universal trinket (`14–17 DPS` on `#1` logs). |
| **Blackhand's Breadth** | `13965` | **79 (30.4%)** | **77 (42.8%)** | **Reworked in Forever:** `+1%` passive Crit + **On-Use `[sp=1318944]` (`5m` CD, `20s` dur: marks target for `+5%` Crit chance, doubled to `+10%` vs Orcs/Ogres)**. Dominant ST #2 trinket. |
| **Adaptive Combat Assistant** | `272437` | **75 (28.8%)** | **60 (33.3%)** | **`+11 Expertise Rating` (`1.1%` dodge reduction!)** + On-Use `Damage Sigmoid [sp=1291097]` (`5m` CD, `15s` `450` absorb shield + `100` Nature AoE retaliation `[sp=1291099]`). Worn on `#1` Wild King, `#1` Nythus, `#1` Priestess, `#1` Gloomlurker, `#1` Sayaad! |
| **Hand of Justice** | `11815` | **41 (15.8%)** | **28 (15.6%)** | **Nerfed in Forever:** `+12 AP`, **`1%` proc chance** (`3%` vs Dwarves), `2.0s` ICD; extra swing **does NOT interact with Unsealed Wrath**. Still solid on high-swing/AoE proc fishing (`#1` Ala'ro, `#1` Stillwind, `#1` Council). |
| **Rune of the Dawn** | `19812` | **30 (11.5%)** | **0 (0.0%)** | **`+46 Spell Damage vs Undead`**! Mandatory swap on Hyjal Undead bosses (**`14/20` Gharalis** `#1`, **`16/20` Kathris** `#1`). Crushes `Seal of the Dawn [13209]` (`+78 AP vs Undead`, only `2/260`). |
| **Darkmoon Card: Maelstrom** | `19289` | **25 (9.6%)** | **19 (10.6%)** | `Lightning Strike [sp=23686]` → `[sp=23687]` (`1.0 PPM`, `250` Nature dmg; bonus vs Aquatic). Worn by `#1` Ancient of Decay, `#1` Time-Lost Battalion, `#1` Del'lynar, `#1` Sonya. |
| **Rune / Jewel of the Guard Captain** | `19120` / `270225` | **13 (5.0%) / 9 (3.5%)** | **2 (1.1%) / 0 (0.0%)** | Horde Hinterlands equivalents (`+14 AP / +7 Hit` or `+8 SP / +7 Crit`, bonus in Grassland/Forest — active in Hyjal!). |
| **Cleansed Vilebranch Icon / Medallion** | `270276` / `270275` | **9 (3.5%) / 5 (1.9%)** | **0 (0.0%) / 2 (1.1%)** | Alliance Hinterlands biome trinkets: Icon (`+8 SP, +7 Crit`, **`+16 SP` bonus in Hyjal Forest/Grassland** — `#1` Sylvestris!); Medallion (`+14 AP, +7 Hit`, `+28 AP` bonus in Hyjal — Sim P1 Shockadin BiS!). Worthless outside Forest/Grassland. |
| **Highborne Research Tablet** | `260205` | **9 (3.5%)** | **8 (4.4%)** | `Ancient Power [sp=1318159]` → `[sp=1265634]` (`69–81` Arcane dmg, **2x vs Naga & Satyrs**). Strong swap on Satyr encounters (`Time-Lost Battalion`, `Barrow` Satyrs). |
| **Gnomish Battle Chicken** | `10725` | **8 (3.1%)** | **4 (2.2%)** | `Battle Squawk [sp=1317480]` party haste buff (`30m` CD); **must remain equipped in Forever** (cannot swap off after summon). |
| **Chained Essence of Eranikus** | `10455` | **7 (2.7%)** | **6 (3.3%)** | **GOD-TIER AoE SWAP!** `10m` CD, `20s` cloud (`[sp=12766]` → `[sp=1300240]`): `140` Nature dmg/2s to **every active enemy in range** (ticks can crit!). Produced **`91.1 DPS` on `#1` Bandalar** and **`84.2 DPS` on `#1` Council** (`#1` Elder Tangleclaw too!). |
| **Smokey's Lighter** | `13171` | **5 (1.9%)** | **0 (0.0%)** | `90s` CD, `15 yd` frontal cone `210` Fire dmg (`[sp=17283]`), **bonus multiplier vs Plants**! Used on **`5/20` Council of Thorns** parses! |
| **Smolderweb's Eye** | `13213` | **4 (1.5%)** | **5 (2.8%)** | `+10 Hit Rating` (`1%` Hit) + `+5 NR` + On-Use `Mother's Watch [sp=1308917]` (root/movement dispel). Used by `#1` Elder Tangleclaw (`23/0/28`). |
| **Left / Right Tusk of Umbrinoth** | `278990` / `280573` | **0 (0.0%)** | **0 / 1 (0.6%)** | ilvl 72 Demon-only Shadowflame procs (`368–416` dmg; Left `+11 Hit`, `2.15 RPPM` on spells; Right `+11 Exp`, `1.75 RPPM` on melee). Only competitive on pure Demon bosses (`Umbrinoth`, `Sayaad`), rarely dropped yet. |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Verified from `db.json` & `#1` Logs)

| Slot | Best (Unsealed Wrath) | Best (Shockadin / Heavy AoE) | Effect ID / Spell ID | Notes & Live `#1` Observations |
|---|---|---|---|---|
| **Weapon** | **`Enchant Weapon - Crusader`** | **`Enchant 2H Weapon - Spellblasting`** (`+65 SP`) | `eid=1900` (`[sp=20007]`) / `eid=7662` (`[sp=1219580]`) | **All 3 `#1` deep dives (`Bandalar`, `Council`, `Wild King`) ran Crusader** (`51.7%–54.0%` Holy Strength uptime!). `Iron Counterweight [item=6043]` (`+3%` haste) is strong budget option. |
| **Head** | **`Arcanum of Rapidity`** (`+1%` Attack Speed) | `Arcanum of Rapidity` (Sim) or `Arcanum of Focus` (`+8 SP`, Wowhead) | `eid=2543` (`[item=18329]`) / `eid=2544` (`[item=18330]`) | All 3 `#1` parses + ALL Sim gear sets run **`Arcanum of Rapidity`** (`+1%` haste) on both Head & Legs! |
| **Neck** | **`Enchant Necklace - Spell Power`** (`+6 SP`) or **`Strength`** (`+5 Str`) | **`Enchant Necklace - Spell Power`** (`+6 SP`) | `eid=8218` (`[sp=1249057]`) / `eid=856` (`[sp=13372]`) | New Forever slot! Sim P1 BiS uses `+5 Str` (`12.0` EP vs `8.8` EP ST), but **all 3 `#1` live parses ran `+6 Spell Power (eid=8218)`** for Consecration/AoE scaling! |
| **Shoulder** | Resistance / ZG-era unavailable in P1 | — | e.g. `+5 Fire Res (eid=2483)` | No DPS shoulder enchant in Phase 1; `#1` Bandalar ran `+5 FR`. |
| **Back** | **`Enchant Cloak - Agility`** (`+5 Agi`) | **`Enchant Cloak - Agility`** (`+5 Agi`) | `eid=7667` (`[sp=1219587]`) | Universal across Wowhead, Sim, and all 3 `#1` logs. |
| **Chest** | **`Enchant Chest - Greater Stats`** (`+4 All Stats`) | **`Enchant Chest - Greater Stats`** (`+4 All Stats`) | `eid=1891` (`[sp=19988]`) | Budget: `+3 All Stats (eid=928)` (seen on 2/3 `#1` parses on interim T0.5 chests). |
| **Wrist** | **`Enchant Bracer - Greater Spellpower`** (`+16 SP`) | **`Enchant Bracer - Greater Spellpower`** (`+16 SP`) | `eid=7665` (`[sp=1220624]`) | Beats `Superior Strength` (`+9 Str`, `eid=1885`) in Sim AND all 3 `#1` logs! |
| **Hands** | **`Enchant Gloves - Holy Power`** (`+20 Holy`) / **`Superior Strength`** (`+15 Str`) / **`Minor Haste`** (`+1% Haste`) | **`Enchant Gloves - Holy Power`** (`+20 Holy`) | `eid=7646` (`[sp=1213622]`) / `eid=2563` (`[sp=23793]`) / `eid=931` (`[sp=13928]`) | Sim P1 BiS uses `+15 Str`, Sim Realistic/Wowhead use `+20 Holy Power`, while `#1` Bandalar & `#1` Wild King ran **`+1% Haste (eid=931)`** (and `#1` Council ran `+10 Str`, `eid=8207`). `Holy Power` (`+20 Holy`) is best for Consecration/AoE. |
| **Legs** | **`Arcanum of Rapidity`** (`+1%` Attack Speed) | `Arcanum of Rapidity` (Sim) / `Arcanum of Focus` | `eid=2543` (`[item=18329]`) | Universal across Sim and all 3 `#1` logs. |
| **Feet** | **`Enchant Boots - Greater Agility`** (`+7 Agi`) | **`Mystic Rugged Armor Kit`** (`+6 SP, +40 Armor`) | `eid=1887` (`[sp=13823]`) / `eid=8492` (`[item=252487]`) | Remember `Pursuit of Justice` (+15% run speed) does **NOT** stack with Minor Speed — never enchant Minor Speed on boots! (`#1` Wild King ran `Mystic Rugged Armor Kit`, `eid=8492`.) |

### Weapon Imbues — CRITICAL 3-Way Discrepancy!

> [!CAUTION]
> **MAJOR DISCREPANCY — Wowhead Guide vs. Wowsims Forever vs. Live `#1` Logs:**
> - **All temporary weapon imbues STACK with `Windfury Totem [sp=8512]` in Forever!**
> - **Wowhead Guide (STALE/WRONG):** Recommends `Shadow Oil [item=3824]` for Single-Target and `Brilliant Wizard Oil [item=20749]` for AoE.
>   - **Why both are wrong in Phase 1:** (1) `Shadow Oil [sp=350026]` was **nerfed in Forever to a `10s` ICD** (`15%` proc, `52` base dmg), making it lose decisively; (2) **`Brilliant Wizard Oil [item=20749]` does NOT exist in Phase 1** (Zul'Gurub is not open)!
> - **Wowsims Forever (`build_unsealed_wrath.siml` & `build_holy_shock.siml`):** Uses **`Elemental Sharpening Stone [item=18262]`** (`+2%` weapon Crit `[sp=22755]`; applies to Autos, Windfury, Holy Strike, SoC, SoR proc, JoC — *not* magic-defense spells like Consecration).
> - **Live `#1` Meta (`2026-12-30`):** Splits strictly by encounter profile:
>   - **Single-Target (`#1` Wild King — `Crimm Md`):** **`Elemental Sharpening Stone [item=18262]`** (`+2%` weapon Crit) on `Drazhuul`!
>   - **Heavy Consecration / AoE (`#1` Bandalar — `He Il`; `#1` Council — `Hamburglar Eatnwalrus`):** **`Wizard Oil [item=20750]`** (`+24` Spell Power `[sp=25121]`)!

### Full Consumables Stack (Cross-Checked Against All 3 `#1` Deep Dives)

| Category | Item & Exact Buff Spell ID | Effect | Live `#1` Verification & Audit Notes |
|---|---|---|---|
| **Flask** | `Flask of Supreme Power [item=13512]` → **`Supreme Power [sp=17628]`** | `+150` Spell Power (`2h`) | **100% (`3/3`)** of `#1` logs. *Audit by exact `sp=17628`!* |
| **Spell Elixir** | `Greater Arcane Elixir [item=13454]` → **`[sp=17539]`** | `+35` Spell Power (`1h`) | **100% (`3/3`)** of `#1` logs. |
| **Holy Elixir** | `Elixir of Holy Power [item=21546]` → **`Holy Power [sp=1310077]`** | `+40` Holy Spell Damage (`1h`) | **DISCREPANCY:** Listed in Wowhead & Wowsims (`groupKey 13/2`, stacks with Greater Arcane Elixir in sim), yet **0/3 `#1` live parses** had `sp=1310077` active (scarce/costly or uncrafted in live P1). Check availability before flagging as mandatory. |
| **Agi/Crit Elixir** | `Elixir of the Mongoose [item=13452]` → **`[sp=17538]`** | `+25` Agi, `+2%` Crit (`1h`) | **100% (`3/3`)** of `#1` logs. |
| **Strength Buff** | `Juju Power [item=12451]` (`[sp=16323]`, `+30` Str, 30m) OR `Elixir of Giants` → **`Greater Strength [sp=11405]`** (`+25` Str, 1h) | `+25–30` Strength | **All 3 `#1` logs used `Greater Strength [sp=11405]`** (1h duration prevents mid-raid drops vs Juju Power's 30m!). |
| **AP Buff** | `Juju Might [item=12460]` (`[sp=16329]`, `+40` AP, 10m) OR `Winterfall Firewater [item=12820]` → **`[sp=17038]`** (`+35` AP, 30m) | `+35–40` AP | **All 3 `#1` logs used `Winterfall Firewater [sp=17038]`** (30m duration + larger melee hitbox reach). |
| **Stat Food** | `Lobster Stew [item=13933]` / `Baked Salmon [item=13935]` → **`Well Fed [sp=1249520]`** (from `[sp=1249516]`) | **`+28` Spell Power** (`15m`) | **100% (`3/3`)** of `#1` logs had `Well Fed [sp=1249520]` alongside `Well Fed XP Boost [sp=1243969]`. *Always verify `sp=1249520`, not `sp=1243969`!* |
| **Proc Food (Stacks!)** | **`Dragonbreath Chili [item=12217]`** → Buff `[sp=15852]` / Dmg **`[sp=15851]`** | `5%` on melee hit (`10s` ICD): `10 yd` frontal Fire cone (`65` base + SP scaling!) | **MANDATORY!** Eat Stat Food **FIRST**, then Chili **AFTER** (they stack!). Dealt **`442.5 DPS` (`18.8%` of total dmg!)** on `#1` Council and `12.9 DPS` on `#1` Bandalar. |
| **Combat Potion** | **`Major Spellblasting Potion [item=250937]`** → **`[sp=1251932]`** | **`+47` Spell Power for `30s`** (`2m` CD) | Used by `#1` Bandalar (`1x`, `27.9%` up) & `#1` Wild King (`2x`, `32.1%` up!). Beats `Major Frenzy Potion [250943]` (`+80` AP). |
| **Mana / Survivability** | `Demonic Rune [item=12662]` / `Dark Rune [item=20520]` · `Major Mana Potion [item=13444]` · `Elixir of the Phalanx [item=250329]` (`[sp=1250920]`, +400 HP/+500 Armor) · `Greater Mageblood Elixir [item=250341]` (`[sp=1250948]`, +20 MP5) | Mana sustain & defensive EHP | Runes share CD with Healthstones (keep potion CD free for `Major Spellblasting`). |
| **Blasted Lands** | `R.O.I.D.S. [item=8410]` (`[sp=10667]`, +25 Str) → `Ground Scorpok Assay [item=8412]` (**`Strike of the Scorpok [sp=10669]`**, +25 Agi) | `+25` Str or Agi (`1h`, stacks with all Elixirs/Jujus!) | `#1` Wild King ran `Strike of the Scorpok [sp=10669]` (100% up). Carry backups of both for post-death rebuffs. |
| **Engineering** | `Goblin Sapper Charge [item=10646]` (`[sp=13241]`) · `SAF-T Clever Dynamite [item=260814]` (`[sp=1269282]`) · `Dense Dynamite [item=18641]` (`[sp=23063]`) · `Holy Hand Grenade of Alterac [item=284868]` (`[sp=1317268]`) | Off-GCD / AoE burst (all can crit & stack `Vengeance`!) | Used in **100% (`3/3`)** of `#1` logs (`71.5 DPS` Clever Dynamite + `37.3 DPS` Sapper on `#1` Council; `38.1` Sapper + `34.9` Dense Dynamite on `#1` Bandalar). |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Live `#1` Deep-Dive Profile Benchmarks (`2026-12-30`)

| `#1` Benchmark Fight | Split / ilvl | Weapon + Imbue | Trinkets | Key Casts & Uptime | Top Damage Share |
|---|---|---|---|---|---|
| **Bandalar** (`3337`, `107.5s`) — **`1,461.9 DPS`** | `14/6/31` / `63` (4pc Soulforge) | `Hexcalibur [278661]` + Crusader + **`Wizard Oil`** | `Heart of Wyrmthalak` + **`Chained Essence of Eranikus`** | `Consecration` `88.8%` (`6.7 CPM`), `Judgement` `7.8 CPM`, `Holy Strike` `6.1 CPM`, `SoC` `80.2%` / `SoR` `19.8%`, `Vengeance` `96.0%` | Consecrate `26.0%` (`380.1`), SoC `13.2%`, Melee `12.8%`, JoC `8.8%`, Holy Strike `8.4%`, WF `8.3%`, Eranikus `6.2%` (`91.1`) |
| **Council of Thorns** (`3347`, `280.5s`) — **`2,355.2 DPS`** | `12/8/31` / `60` (6pc Soulforge) | `Destiny [647]` + Crusader + **`Wizard Oil`** | **`Chained Essence of Eranikus`** + `Hand of Justice` | `Consecration` `87.4%` (`6.6 CPM`), `Judgement` `7.5 CPM`, `Holy Strike` `5.6 CPM`, `Vengeance` `99.6%`, **Cancelled `Divine Shield` `0.69%` (`1.9s`)!** | Consecrate `42.3%` (`995.8`), **`Dragonbreath Chili` `18.8%` (`442.5`)**, SoC `7.9%`, Melee `6.8%`, JoC `5.0%`, WF `3.7%`, Eranikus `3.6%`, Dynamite+Sapper `4.6%` |
| **The Wild King** (`3349`, `186.8s`) — **`1,126.6 DPS`** | `12/8/31` / `64` (2pc Soulforge + Raid) | `Drazhuul [278678]` + Crusader + **`Elemental Sharpening Stone`** | `Adaptive Combat Assistant` + `Heart of Wyrmthalak` | `Consecration` `84.6%` (`6.1 CPM`), `Judgement` `7.4 CPM`, `Holy Strike` `5.5 CPM`, `2x Major Spellblasting` (`32.1%`), `3x Cleanse`, `Vengeance` `98.8%` | SoC `21.3%` (`240.2`), Melee `20.3%` (`228.3`), WF `16.5%` (`186.0`), Holy Strike `9.3%`, Consecrate `9.3%` (`104.7`), SoR `6.7%`, JoC `6.0%`, HoW `5.1%` |

### Table A — All 13 Hyjal Summit Bosses (20-Player, `2026-12-30` Top-20)

| # | Boss (Encounter ID) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents (`N=20`) | Top Trinkets (`# of 20`) | Retribution Tips, Swaps & Cheese |
|---|---|---:|---:|---:|---|---|---|
| 1 | **Bandalar, Summit Guardian** (`3337`) | **1,461.9** | 1,268.3 | `2:05` | `12/8/31` (16), `23/0/28` (2), `14/6/31` (1, `#1`), `13/7/31` (1) | Wyrmthalak (13), ACA (6), Blackhand (5), **Eranikus (4, `#1`)** | **Cleave/Add paradise:** Equip `Wizard Oil` + `Hexcalibur`/`Wyr'raendor` + `Chained Essence of Eranikus` (pop when adds stack!). Maintain `88%+` Consecration uptime, face pack for `Dragonbreath Chili`, drop Sapper + Dynamite on add clusters. |
| 2 | **Ancient of Decay** (`3344`) | **1,144.9** | 1,075.1 | `1:18` | `12/8/31` (19, `#1`), `13/7/31` (1) | Wyrmthalak (17, `#1`), Blackhand (10), HoJ (6), ACA (5), DMC:M (`#1`) | Fast `1:18` burn: pop `Major Spellblasting` + on-use trinkets at `0:02` (single potion window). `Wyr'raendor` Plant bonus shines; `Elemental Sharpening Stone` + `Pursuit of Justice` handles decay-zone repositioning cleanly. |
| 3 | **Time-Lost Battalion** (`3339`) | **1,003.6** | 918.8 | `2:32` | `12/8/31` (18, `#1`), `14/6/31` (2) | Wyrmthalak (15, `#1`), ACA (7), Blackhand (7), HoJ (4), DMC:M (2, `#1`) | Multi-target/wave pacing: prioritize Consecration (`85%+` uptime) and keep `Vengeance` rolling across target transitions. `Highborne Research Tablet` strong if Satyr targets present. |
| 4 | **Sylvestris and Stormwraith** (`3340`) | **1,098.5** | 1,039.2 | `2:24` | `12/8/31` (19, `#1`), `14/6/31` (1) | Wyrmthalak (17, `#1`), ACA (8), Blackhand (5), **Vilebranch Icon (3, `#1`)**, HoJ (3) | Dual-target cleave (`Sylvestris` + `Stormwraith`): keep Consecration under both when stacked (`85%+` uptime) and cleave `Dragonbreath Chili` + `Wyr'raendor`. Alliance `Cleansed Vilebranch Icon` (`+24 SP, +7 Crit` in Hyjal) took `#1`! |
| 5 | **Priestess of the Eclipse** (`3341`) | **1,082.9** | 1,034.0 | `1:29` | `12/8/31` (19, `#1`), `14/6/31` (1) | Wyrmthalak (13, `#1`), Blackhand (8), **ACA (7, `#1`)**, DMC:M (3), HoJ (3) | Short `1:29` single-target burn: `Elemental Sharpening Stone`, pre-pop Potion at `0:02`, use `Blessing of Freedom`/`Divine Shield` cancel if eclipse movement mechanics clip melee uptime. |
| 6 | **The Restoration of Ala'ro** (`3342`) | **955.0** | 911.2 | `4:19` | `12/8/31` (14, `#1`), `14/6/31` (3), `21/0/30` (2), `23/0/28` (1) | Wyrmthalak (12), **DMC:M (7)**, **Blackhand (6, `#1`)**, ACA (6), **HoJ (5, `#1`)** | **Long `4:19` mana & survival test:** Highest `14/6/31` & Shockadin (`3/20`) adoption in Hyjal. Plan **2× `Major Spellblasting Potion`** (`0:03`, `2:05`) + `Demonic Runes`. **NEVER die with `Divine Shield` ready** — bubble-cancel burst spikes! |
| 7 | **Tracker Stillwind** (`3343`) | **1,077.4** | 983.1 | `2:13` | `12/8/31` (16, `#1`), `14/6/31` (2), `13/7/31` (2) | Wyrmthalak (14, `#1`), Blackhand (7), ACA (7), **HoJ (5, `#1`)** | Beast-companion encounter: Dwarf `Big Game Hunter` (+5% vs Beasts) and `Libram of the Wild Sky [278278]` (`-1s` Holy Strike CD on Judgement vs Beasts) gain value; track `Mistrot`/debuffs with `Cleanse` when raid needs help. |
| 8 | **Old Gloomlurker** (`3338`) | **1,309.8** | 1,182.6 | `1:48` | `12/8/31` (18, `#1`), `23/0/28` (1), `14/6/31` (1) | Wyrmthalak (15, `#1`), **ACA (9, `#1`)**, HoJ (6), Blackhand (4) | High-output Beast encounter (`1:48`): Dwarf `+5%` vs Beasts shines; cleave adds with Consecration + Chili, weave `Cleanse [sp=4987]` on tank `Mistrot [sp=1293928]` if assigned without losing white swings. |
| 9 | **Gharalis the Abyssal** (`3345`) | **1,056.7** | 985.7 | `2:26` | `12/8/31` (18, `#1`), `14/6/31` (1), `23/0/28` (1) | **Rune of the Dawn (14, `#1`)**, Wyrmthalak (13, `#1`), ACA (5), Blackhand (5) | **UNDEAD BOSS:** **Mandatory `Rune of the Dawn [19812]`** (`+46 SP vs Undead`, 14/20 parses!), weave **`Exorcism [sp=10314]`** on CD, equip `Abysswalker Greathammer` / `Wyr'raendor` if owned. Undead `WotF` or `Divine Shield` cancel beats fear downtime; **stay behind hitbox** (avoid frontal parry spikes!). |
| 10 | **Kathris the Haunted** (`3346`) | **1,218.5** | 1,120.2 | `1:48` | `12/8/31` (15, `#1`), `14/6/31` (3), `23/0/28` (1), `?` (1) | **Rune of the Dawn (16, `#1`)**, Wyrmthalak (16, `#1`), Blackhand (3) | **UNDEAD BOSS:** **`Rune of the Dawn [19812]` (`16/20` parses!)** + **`Exorcism [sp=10314]`** on CD + `Holy Wrath` only if 4+ Undead adds stack. Maximize uptime (`Pursuit of Justice` + `Blessing of Freedom`) — downtime destroys parses here. |
| 11 | **Council of Thorns** (`3347`) | **2,355.2** | 1,594.5 | `4:40` | `12/8/31` (17, `#1`), `23/0/28` (1), `14/6/31` (1), `0/21/30` (1) | Wyrmthalak (7), Blackhand (6), **Smokey's Lighter (5)**, ACA (4), **Eranikus (`#1`)**, **HoJ (`#1`)** | **MASSIVE AoE PARSE FIGHT (ALL PLANTS!):** Swap to **`Wizard Oil [20750]`** + **`Chained Essence of Eranikus [10455]`** + **`Smokey's Lighter [13171]`** (Plant bonus!) + **`Dragonbreath Chili`** (`442.5 DPS` on `#1`!) + `6pc Soulforge` + `SAF-T Clever Dynamite` + `Sapper`. **SWAP OFF `Elder Sendariel` during `Barkskin [sp=1289128]`** (`-165 to -300 DPS` trap if you tunnel into Barkskin!). Use **cancelled `Divine Shield`** (`1–2s`) to survive/cleanse spikes and help `Cleanse` `Mass Insect Swarm [sp=1289133]`. |
| 12 | **Nythus the Dreambound** (`3348`) | **1,296.0** | 1,218.9 | `2:48` | `12/8/31` (17, `#1`), `14/6/31` (2), `23/0/28` (1) | Wyrmthalak (15, `#1`), **ACA (6, `#1`)**, Blackhand (5), DMC:M (4), Chicken (3) | **CRITICAL MECHANIC:** When rooted by `Crushing Brambles`, **immediately swap to kill your bramble OR press `Divine Shield [sp=1020]` + `/cancelaura` (or `BoF`)** — never tunnel Nythus and die with bubble ready! Plan 2× `Major Spellblasting` (`0:03`, `2:05`). |
| 13 | **The Wild King** (`3349`) | **1,126.6** | 1,025.7 | `3:22` | `12/8/31` (18, `#1`), `14/6/31` (2) | **Wyrmthalak (19, `#1`)**, Blackhand (8), **ACA (5, `#1`)**, Vilebranch Med (2), Guard Capt (2) | **Pure Single-Target Endgame Check (`3:22`):** **`Elemental Sharpening Stone [18262]`**, `Libram of Fervor [23203]`, **`2× Major Spellblasting Potion`** (`0:03` & `2:05`), `85%+` Consecration uptime (`6.1 CPM`), tight `3:1` SoC↔SoR Echo cadence (`7.4` Judge CPM, `5.5` Holy Strike CPM), weave `Cleanse` when required (`#1` had 3 Cleanses!). |

### Table B — All 9 Barrow Deeps Bosses (10-Player, `2026-12-30` Top-20)

| # | Boss (Encounter ID) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents (`N=20`) | Top Trinkets (`# of 20`) | Retribution Tips, Swaps & Cheese |
|---|---|---:|---:|---:|---|---|---|
| 1 | **Well of Sorrow** (`3483`) | **1,330.8** | 1,278.7 | `2:04` | `12/8/31` (18, `#1`), `13/7/31` (1), `14/6/31` (1) | Wyrmthalak (17, `#1`), **Blackhand (9, `#1`)**, ACA (5), HoJ (3), DMC:M (3) | High-throughput opener (`2:04`): `Major Spellblasting` at `0:02` (fits a tight 2nd pot if fight stretches past `2:05`), maximize Consecration & Chili uptime across adds/water spawns. |
| 2 | **Khalith the Dreadspinner** (`3489`) | **1,116.5** | 987.9 | `1:59` | `12/8/31` (16, `#1`), `14/6/31` (2), `21/0/30` (2) | Wyrmthalak (15), **ACA (9, `#1`)**, **Blackhand (9, `#1`)**, HoJ (2), Wild God's Blessing (1) | Beast/Spider encounter (`1:59`): Dwarf `+5%` vs Beasts & `Wild God's Blessing [291869]` (`+53 SP vs Beasts`) / `Wild God's Favor [278487]` (`+90 AP vs Beasts`) shine! Keep `Blessing of Freedom` / `Divine Shield` cancel ready for webs. |
| 3 | **Amethrax** (`3484`) | **1,015.4** | 921.2 | `1:43` | **`12/8/31` (20/20, `#1`)** | Wyrmthalak (18, `#1`), **Blackhand (6, `#1`)**, ACA (5), DMC:M (4), HoJ (3) | Pure ST `1:43` burn (100% `12/8/31`): `Elemental Sharpening Stone`, single `Major Spellblasting` + `Blackhand's Breadth` opener burst, tight `3:1` Echo twisting. |
| 4 | **Elder Tangleclaw** (`3486`) | **1,428.1** | 1,163.5 | `1:39` | `12/8/31` (17), **`23/0/28` (1, `#1`!)**, `14/6/31` (1), `21/0/30` (1) | Wyrmthalak (14), Blackhand (9), HoJ (5), **Eranikus (3, `#1`)**, **Smolderweb's Eye (3, `#1`)** | **ONLY BOSS WON BY SHOCKADIN (`23/0/28`)!** Heavy root/add burst (`1:39`): `Chained Essence of Eranikus` + `Smolderweb's Eye` (`Mother's Watch` root break!) + `Consecrated Ground` (+10% Holy on 4 targets) + `Wizard Oil` + `Dragonbreath Chili` + `BoF` dominate. |
| 5 | **Chillhowl** (`3491`) | **1,087.8** | 999.3 | `1:23` | **`12/8/31` (20/20, `#1`)** | Wyrmthalak (15, `#1`), **Blackhand (10, `#1`)**, ACA (7), HoJ (4), Wild God's Favor (1) | Short `1:23` Beast burn (100% `12/8/31`): run raid-wide `Frost Resistance Aura [sp=19898]` if assigned, `Elemental Sharpening Stone`, front-load all CDs + `Major Spellblasting` at `0:02`. |
| 6 | **Torment of the Sayaad** (`3485`) | **1,067.1** | 970.1 | `1:39` | `12/8/31` (19, `#1`), `14/6/31` (1) | Wyrmthalak (15, `#1`), Blackhand (9), **ACA (8, `#1`)**, HoJ (3), Chicken (2) | **DEMON BOSS:** Weave **`Exorcism [sp=10314]`** on CD! `Drazhuul` (+AP vs Demons), `Abysswalker` (3x Holy proc vs Demons), and `Right/Left Tusk of Umbrinoth` gain full Demon bonuses. Undead `WotF` / `Divine Shield` cancel counters charm/seduce. |
| 7 | **Del'lynar Songwood** (`3487`) | **864.2** | 714.3 | `2:04` | **`12/8/31` (20/20, `#1`)** | Wyrmthalak (16), **Blackhand (9, `#1`)**, ACA (6), **DMC:M (4, `#1`)**, Highborne Tablet (2) | Movement/downtime fight (`2:04`, 100% `12/8/31`): maintain `Pursuit of Justice` uptime, refresh `JotC` via `Holy Strike`, use `Judgement` (10 yd) and `Hammer of Wrath` (30 yd) during forced disengages; `Highborne Research Tablet` if Satyr adds present. |
| 8 | **Sonya Darkhallow** (`3490`) | **779.7** | 716.9 | `4:22` | `12/8/31` (17, `#1`), `13/7/31` (2), `14/6/31` (1) | Wyrmthalak (15, `#1`), Blackhand (10), ACA (8), HoJ (4), **DMC:M (2, `#1`)** | **Long `4:22` sustained fight:** Mana endurance check — bring `Demonic Runes` + `2× Major Spellblasting`, consider `14/6/31` (`2/2 Reverence`) if hit-capped, keep `Judgement of Wisdom` refreshed via `Sacred Arbiter` Holy Strike, weave `Exorcism` on Undead/Demon targets. |
| 9 | **Umbrinoth** (`3488`) | **1,232.1** | 1,128.0 | `7:50` | `12/8/31` (17), `23/0/28` (2), **`14/6/31` (1, `#1`!)** | Wyrmthalak (14, `#1`), ACA (9), **Blackhand (6, `#1`)**, DMC:M (3), Eranikus (2) | **MARATHON `7:50` DEMON BOSS:** **`#1` (`He Il`) swapped to `14/6/31` (`2/2 Reverence`)** for mana sustainability! Plan **3–4× `Major Spellblasting Potion`** (`0:05`, `2:05`, `4:05`, `6:05`) + `Demonic Runes` on CD, weave **`Exorcism [sp=10314]`** on CD, equip `Drazhuul` / `Abysswalker` / `Tusks of Umbrinoth` (Demon bonuses!), and use `Chained Essence` + `Consecration` + `Chili` on add waves! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

When auditing Retribution Paladin combat logs on `forever.warcraftlogs.com`, inspect these **11 high-signal failure modes** first:

1. **Broken `Unsealed Wrath [sp=1310735]` Seal Twisting (`SoC` vs `SoR` Ratio & `JoR` Drift):**
   - Check buff uptimes: healthy `3:1` twisting logs **`~68–81%` `Seal of Command [sp=20920]`** and **`~19–30%` `Seal of Righteousness [sp=20293]`**, with `Echo of Command [sp=1311703]` procs roughly `2.5–3.0×` `Echo of Righteousness [sp=1311704]` counts.
   - **Red Flag:** `0%` `Seal of Righteousness` uptime (never twisting!) OR twisting at `1` Echo stack (burning mana for no gain) OR excessive `Judgement of Righteousness [sp=20286]` casts (`>30%` of total Judgements — wasting `Conviction`'s bugged `+6%` crit that only works on `JoC [sp=20966]`!).
2. **`Consecration [sp=20924]` Neglect or Drift (`<75%` Uptime / `<5.8` CPM):**
   - Live `#1` benchmarks hold **`84.5%–88.8%` Consecration uptime (`6.1–6.7 CPM`)** even on pure single-target (`The Wild King`). Falling below `75%` uptime bleeds `35–90 DPS` on ST and **`250–600+ DPS`** on `Bandalar` / `Council of Thorns` / `Elder Tangleclaw`.
3. **Late or Missing `Major Spellblasting Potion [sp=1251932]` (or Drinking `Frenzy Potion`):**
   - Check first cast timestamp: must fire at **`0:02–0:05`** so a 2nd potion lands on any boss `>2:15` (and 3–4 potions on `Ala'ro`/`Council`/`Sonya`/`Umbrinoth`). Drinking a single potion at `1:30+` wastes an entire `30s` `+47 SP` window!
4. **Missing `Dragonbreath Chili [sp=15851]` & Engineering Explosives:**
   - Zero `Dragonbreath Chili` damage lines on cleave/AoE bosses (`Bandalar`, `Council`, `Tangleclaw`, `Umbrinoth`) leaves **`150–450 DPS`** on the floor! Also check for missing `Goblin Sapper Charge [sp=13241]` and `SAF-T Clever Dynamite [sp=1269282]` / `Dense Dynamite [sp=23063]`.
5. **Wrong Weapon Imbue (`Shadow Oil` / None) or Missing `Windfury Totem [sp=10610]`:**
   - Flag **any** Paladin using `Shadow Oil [sp=350026]` (`10s` ICD nerf) or missing an imbue entirely (imbues stack with Windfury in Forever!). Expect **`Elemental Sharpening Stone`** (`+2%` Crit) on ST and **`Wizard Oil [item=20750]`** (`+24 SP`) on heavy AoE. Also audit `Windfury Totem [sp=10610]` melee hit share (should be **`8–17%`** of boss DPS — if `0%`, fix party comp/totem twisting!).
6. **Dying With `Divine Shield [sp=1020]` Ready — OR Sitting Full `12s` in Bubble (`-50%` Damage):**
   - Check death recaps (`Ala'ro`, `Nythus` `Crushing Brambles`, `Council`, `Umbrinoth`): dying while `Divine Shield [sp=1020]` or `Lay on Hands [sp=10310]` is off CD (or burned earlier on trivial trash!) is a catastrophic parse killer. Conversely, holding `Divine Shield` for `>4s` instead of `/cancelaura`ing after `1–2s` halves all damage unnecessarily.
7. **Missing `Arcane Brilliance [sp=23028]` / `Arcane Intellect` Post-Death & Exact-`sp=` Consumable Audit:**
   - Because `Champion of the Light [sp=1311084]` converts **`60%` of Intellect into Spell Power**, forgetting `Arcane Brilliance` (or `Greater Blessing of Kings [sp=25898]`) after a wipe/death directly guts Holy damage!
   - Always inspect exact `[BUFFS]` spell IDs: `Supreme Power [sp=17628]`, `Greater Arcane Elixir [sp=17539]`, `Elixir of the Mongoose [sp=17538]`, `Greater Strength [sp=11405]` (or `Juju Power [sp=16323]`), `Winterfall Firewater [sp=17038]` (or `Juju Might [sp=16329]`), `Well Fed [sp=1249520]` (do **not** confuse with `Well Fed XP Boost [sp=1243969]`!), and Blasted Lands (`[sp=10667]` / `[sp=10669]`).
8. **Standing in Front of the Boss (Parry Spikes = `-13%` DPS) or Below 8% Hit Cap:**
   - Any boss with `>2%` Melee Parry or `>1%` Melee Miss (without `0/3 Precision` gear gap) signals frontal positioning or broken hit cap (`80` rating total; `50` with `3/3 Precision`). Remember: every parried/dodged/missed white swing also forfeits its Seal proc and Unsealed Wrath Echo stack!
9. **Zero Boss-Specific Swaps (`Rune of the Dawn`, `Chained Essence`, `Smokey's Lighter`, `Exorcism`):**
   - Flag missing **`Rune of the Dawn [item=19812]`** on `Gharalis` (`3345`) and `Kathris` (`3346`), zero **`Exorcism [sp=10314]`** casts on Undead/Demon bosses (`Gharalis`, `Kathris`, `Sayaad`, `Umbrinoth`), and missing **`Chained Essence [10455]`** / **`Smokey's Lighter [13171]`** on `Council of Thorns` / `Bandalar` / `Tangleclaw`.
10. **Target-Swap & Mechanic Traps (Council `Barkskin`, Dropped `JotC` / `Sacred Arbiter` Drift):**
    - On `Council of Thorns`, check damage into `Elder Sendariel` while `Barkskin [sp=1289128]` is active (tunneling costs `165–300 DPS`).
    - Across all bosses, check `Holy Strike [sp=10333]` CPM (target **`5.5–6.1 CPM`**) and `Judgement [sp=20271]` CPM (target **`7.0–7.8 CPM`**); drifting `Holy Strike` risks dropping raid `Judgement of the Crusader [sp=20303]` / `Judgement of Wisdom [sp=20355]` on target swaps.
11. **Shockadin-Specific `0.01s` Traps (Only If Running `23/0/28`):**
    - Check for **`Hammer of Wrath [sp=24239]` swing-timer resets** (with `3/5 CotL`, casting `0.4s` HoW mid-swing resets a 3.6s swing timer!) and check `Divine Favor [sp=20216]` usage (must be cast on 2m CD strictly before `Holy Shock [sp=20930]`, never wasted on a flash heal unless saving a wipe). Also verify `Minor Speed` is **not** enchanted on boots (does not stack with `Pursuit of Justice`).
