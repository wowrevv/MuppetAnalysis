# Holy Paladin — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Last Updated:** `2026-12-31` *(Alliance `<Muppets>` & 180-Log Live Consumable Audit)* | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 Meta Snapshot:** `2026-12-30` ([Weekly Meta](../meta/2026-12-30-weekly-meta.md))
> **APL & Sim Reference:** [`holy_testing.apl.json`](../apls/paladin/holy/holy_testing.apl.json) | **Sibling Specs:** [Protection Paladin](./paladin-protection.md) · [Retribution Paladin](./paladin-retribution.md)
> **Healer Benchmarks & Guides:** [Restoration Druid](./druid-restoration.md) · [Holy Priest](./priest-holy.md) · [Discipline Priest](./priest-discipline.md) · [Restoration Shaman](./shaman-restoration.md) | **Mechanics:** [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) | **Raids:** [Hyjal Summit (20m)](../bosses/hyjal-summit.md) · [The Barrow Deeps (10m)](../bosses/barrow-deeps.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Holy Paladin in **Classic+ Forever** is a **high-crit, single-target tank-anchor and party-burst healer** built around two brand-new signature mechanics — **Oath of Light `[sp=1328548]`** and **Light's Vigil `[sp=1311595]`** — paired with a reworked **Infusion of Light `[sp=426065]` / `[sp=437063]`** loop and **1-hour Blessings** that eliminate 2004 Vanilla's 5-minute buff babysitting.

> [!IMPORTANT]
> **No Beacon of Light in Classic+ Forever:** Unlike WotLK/SoD, Classic+ Forever Holy Paladins do **not** have Beacon of Light. Instead, **Oath of Light `[sp=1328548]`** replaces Blessing of Light as a dedicated single-target tank healing amplifier, while **Light's Vigil `[sp=1311595]` → Holy Shock `[sp=20930]`** supplies AoE party burst healing without consuming Holy Shock's cooldown.

### Live Meta Positioning (2026-12-30)

| Raid | Holy Paladin Top-20 Median HPS | Holy Paladin Top-1 Avg HPS | Healer Rank | Why |
| :--- | :---: | :---: | :---: | :--- |
| **[Hyjal Summit (20m)](../bosses/hyjal-summit.md)** | **820.2 HPS** | **954.5 HPS** | **#4 / 5** *(beats Disc Priest `785.4`; trails Resto Druid `1,175.5`, Holy Priest `1,062.8`, Resto Shaman `884.8`)* | Party-locked Light's Vigil hits 25% of a 20m raid; shines on single-target/NPC heal checks (`#2` healer on **The Restoration of Ala'ro** at `1,049.1` median HPS, `#3` on **Gharalis** at `897.1`). |
| **[The Barrow Deeps (10m)](../bosses/barrow-deeps.md)** | **919.4 HPS** | **1,091.4 HPS** | **#3 / 5** *(beats Resto Shaman `881.6` & Disc Priest `816.4`; beats Resto Shaman on 6/9 bosses)* | In 10m (2 parties of 5), every **Light's Vigil** covers **50% of the entire raid**, and **Oath of Light** + `1.5s` **Holy Light** owns a huge share of total incoming tank + spot damage. |

Every raid still prioritizes Holy Paladins for **irreplaceable raid utility**: 1-hour Greater Blessings (**Greater Blessing of Kings `[sp=25898]`**, **Greater Blessing of Wisdom `[sp=25918]`**, **Greater Blessing of Might `[sp=25916]`**), resistance/pushback Auras (**Fire Resistance Aura `[sp=19900]`**, **Concentration Aura `[sp=19746]`**), **Cleanse `[sp=4987]`** (simultaneous Poison + Disease + Magic dispel), **Blessing of Protection `[sp=10278]`**, **Blessing of Freedom `[sp=1044]`**, **Divine Shield `[sp=1020]`**, and maintaining **Judgement of Wisdom `[sp=20355]`** or **Judgement of Light `[sp=20346]`** via melee refreshes without consuming active Seals.

### Forever-Specific Abilities, Talents & Verified Sim Mechanics (`wowsims/forever`)

All formulas, durations, coefficients, and edge cases below are verified directly against `wowsims/forever` Go code (`sim/paladin/*.go`, `sim/paladin/holy/*.go`, `sim/common/forever/enchants.go`, `sim/core/`):

| Mechanic / Spell | Exact Spell ID(s) | Classic+ Forever Behavior (Verified in Sim Code) | Critical Difference vs. 2004 Vanilla / TBC |
| :--- | :--- | :--- | :--- |
| **Oath of Light** *(Holy Tier 4 talent)* | `[sp=1328548]` | Instant, 40 yd, **1 hour** duration, 1 active per Paladin. Adds flat healing **only to your own casts** on that target: **`+600` Holy Light**, **`+350` Flash of Light**, **`+600` Holy Shock** (scales down via `SpellLevelShare` on low ranks — see downranking table below). | Replaces Blessing of Light; **does NOT occupy a Blessing slot**, so your MT keeps Kings/Might/Wisdom AND Oath of Light simultaneously. |
| **Light's Vigil** *(Holy Tier 7 capstone)* | Cast: `[sp=1311595]` (R3)<br>Buff: `[sp=1311597]` (30s)<br>Heal: `[sp=1311596]` (R3) | **1,070 Mana**, **1.5s cast**, **6s CD**, 40 yd. Marks 1 ally per party for 30s (`1` Vigil active per Paladin at a time; casting a new one replaces the old). Your next **Holy Shock** on that ally **resets Holy Shock's cooldown (`0s` CD)** and blasts the target + all party members (and party pets!) within 40 yds for **`684–724 + 0.143 × Healing Power`** each. | Brand-new Forever AoE capstone. Hits up to 5 players (+ pets: `#1` Wild King averaged **`5.67` hits/cast** across 15 Vigils!). Lower ranks: R1 `[sp=1310911]` (`585` Mana, `326–344` base), R2 `[sp=1311590]` (`800` Mana, `487–514` base). |
| **Holy Shock** *(Holy Tier 5 talent)* | Cast: `[sp=20930]` (R4)<br>Heal: `[sp=25903]` (R4) | **325 Mana** (`292` w/ 5/5 Benediction), Instant, **10s CD** (`9s` w/ T1 5pc), 40 yd friendly / 20 yd enemy. Heals for **`738–798 + 0.429 × Healing Power`** (`+12%` from Healing Light). Base heal is doubled vs. 2004 Vanilla. | Cooldown dropped from 30s → **10s** (`0s` when popping Light's Vigil!), friendly range buffed to **40 yd**, and base healing massively increased. |
| **Boundless Light** *(Holy Tier 5, 2/2)* | `[sp=1328550]` | Increases **Holy Shock** crit chance by **`+15% / +30%`** **ONLY when cast on allies WITHOUT your Oath of Light**. On your Oath target, `Boundless Light` gives `0%` bonus crit (you get `+600` flat heal from Oath instead). | Brand-new Forever talent. Creates the core target-splitting loop: shock a **non-Oath** ally for `~55–65%` crit → proc **Infusion of Light** → bomb your **Oath** tank with `1.5s` Holy Lights. |
| **Infusion of Light** *(Holy Tier 4, 2/2)* | Talent: `[sp=426065]`<br>Buff: `[sp=437063]` | Crits with **Holy Shock** or **Flash of Light** grant a **15.0 sec** buff reducing **Holy Light** cast time by **`-0.5s / -1.0s`** (`2.5s → 1.5s`!). **NO CHARGES — NOT CONSUMED ON CAST!** Every Holy Light cast during the 15s window is `1.5s`. | **Massive divergence from WotLK & Wowhead wording:** Wowhead implies only your "next" Holy Light is faster, but `sim/paladin/talents_holy.go` (`437063`) and live `#1` logs (`95.84%` uptime on Council; 51 HL casts from 28 procs on Wild King) prove it lasts the full 15s with unlimited casts. |
| **Illumination** *(Holy Tier 3, 5/5)* | Talent: `[sp=20210]`<br>Proc: `[sp=18350]` | `100%` chance on **Flash of Light**, **Holy Light**, **Holy Shock heal**, or **Light's Vigil** crit to refund **`70%` of base mana cost**. *(Sim note: `wowsims/forever` currently masks HL/FoL/HS heal in `SpellMaskHealingSpells`; live tooltip also includes Light's Vigil's `160` base-cost triggered heal.)* | Nerfed from 2004 Vanilla's `100%` refund to **`70%`** (still stronger than TBC's `60%`). Base-cost refund means `Libram of Economy` (`-5%` HL cost) increases net refund ratio! |
| **Holy Power** *(Holy Tier 6, 5/5)* | `[sp=5923]` | Increases the **critical strike healing bonus** of Holy spells by `+10%..+50%`. Verified in `holy_power_test.go` (EV-0290): scales **only the bonus portion**, turning `1.50×` heal crits into **`1.75×`** (`1 + 0.5 × 1.5`), NOT `2.00×`. | Reworked from 2004 Vanilla's `+5%` Holy crit chance! Spell crit moved to **Conviction `[sp=20117]`** (`+6%` all crit in Ret Tier 2). |
| **Reverence** *(Holy Tier 2, 2/2)* | `[sp=1310899]` | Allows **`15% / 30%`** of Spirit mana regeneration to continue while casting. Spirit regen formula in Forever (`sim/core/mana.go`): `0.25 × min(Spirit, 50) + 0.125 × max(Spirit - 50, 0)` mana/sec (same for all classes). | Vanilla Paladins had `0%` in-cast Spirit regen. Still weaker than Priests/Druids, but makes **Insight (`+100%` Spirit)** and **Serenity Field (`+72` Spirit)** genuinely impactful. |
| **Conviction** *(Ret Tier 2, 3/3)* | `[sp=20117]` | **`+2% / +4% / +6%`** crit chance with **all spells and attacks** (requires a melee weapon equipped). | Moved to Tier 2 Retribution (`8` total points to max!) and applies to **healing spells** (replacing old Holy Power). Mandatory for every Holy raid build. |
| **Benediction** *(Ret Tier 1, 5/5)* | `[sp=20101]` | Reduces mana cost of **all instant-cast spells and abilities by `10%`** — affects **Holy Shock** (`325 → 292`), **Cleanse** (stacks with Purifying Power `20%`), **Seals**, and **Judgement**. | Reworked from Vanilla's Seal/Judgement-only cost cut to **all instant spells**, making it mandatory for Holy Shock + Cleanse economy. |
| **Divine Favor** *(Holy Tier 3, 1/1)* | `[sp=20216]` | Instant, **2 min CD**, `4%` base mana, off-GCD. Next **Flash of Light**, **Holy Light**, or **Holy Shock** has **`+100%` crit chance** (`1.75×` heal + `70%` Illumination refund!). Charge is spent on `CallbackOnApplyEffects` even if a Light's Vigil Shock fires. | Unchanged core burst/mana-efficiency CD; pair with **Holy Light Rank 8** (`10329`) or a critical tank save. |
| **Lay on Hands** *(Baseline, R3)* | `[sp=10310]` | Instant, 40 yd, **20 min CD**. Heals for `100%` of Paladin's max HP, **restores `550` mana to target**, drains all remaining Paladin mana **without triggering the 5-second rule** (`lay_on_hands.go`). **CAN CRIT for `1.75×`!** (`#1` Council crit for **`10,674`**!). | Cooldown slashed from 60 min → **20 min** (usable once per wing/progression boss) and scales with healing crits! |
| **Judgement & Seals** | `[sp=20271]`, `[sp=20357]`, `[sp=20349]` | **Judgement no longer consumes your active Seal.** Any melee auto-attack refreshes your active Judgement debuff (`40s` duration) without spending mana or resetting FSR. **Consecration `[sp=26573]`** is baseline; **Holy Strike `[sp=10333]`** is a new baseline instant strike. | Massive QoL: judge assigned debuff (`JoW` / `JoL` / `JoC`) once, swap to **Seal of Wisdom `[sp=20357]`**, and auto-attack during downtime for free mana + 100% debuff uptime. |
| **Quarter Healing Threat** | — | Verified in `heal_threat_test.go` (EV-0057/0058): **Holy Light**, **Flash of Light**, and **Holy Shock (heal)** generate **`0.25` threat per effective point healed** (`50%` of normal healer threat). | Built-in threat safety on add-spawn encounters (e.g., *Time-Lost Battalion*, *Restoration of Ala'ro*, *Umbrinoth* portals). |
| **Downranking Penalty (`SpellLevelShare`)** | — | Verified in `sim/core/aura_helpers.go`: `SpellLevelShare(60, spellLvl) = clamp((spellLvl + 32 - 60) / 20, 0, 1)`. Applies to **Oath of Light flat bonus** AND **weapon enchant proc chances (`Insight`/`Revelation`)**. `+Healing` coefficient uses `MaxLevel` via `max(SpellLevelShare(60, maxLvl), 0.1)`. | **Kills `Flash of Light Rank 1` spam (`0%` Oath, `0%` proc, `10%` SP coeff)**, while making **`Holy Light Rank 7 [sp=10328]`** (`90%` Oath, `90%` proc, **`100%` SP coeff**, `-115` Mana) the Phase 1 raid workhorse! |

### Alliance Race Choices (Forever Patch 1.60.1)

On Alliance (`<Muppets>`), Paladin is available to **Human** and **Dwarf** (raiding alongside Alliance Dwarf Shamans):
- **Human (Alliance BiS):** **Ruthless `[sp=20597]`** (`+1%` spell & melee crit — directly fuels Illumination + Infusion of Light) + **The Human Spirit `[sp=20598]`** (`+10%` Spirit — scales Reverence + Insight) + **Will to Survive `[sp=1259718]`** (3m stun break).
- **Dwarf (Alliance Defensive):** **Stoneform `[sp=20594]`** (clears Bleeds/Poisons/Diseases + `-10%` physical damage taken for 8s); **Artisan's Precision `[sp=1259719]`** (`+1%` hit) has zero healing value.

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### Mandatory Discrepancy Callout: Guide vs. Sim vs. Live Top-20

> [!WARNING]
> **Major Sim vs. Live/Guide Divergence:** The `wowsims/forever` default preset (`StandardTalents = 35/16/0`) skips the **Retribution** tree completely (`0%` adoption across all 440 Hyjal + Barrow Top-20 parses!), sacrificing **`+6%` Spell Crit (`Conviction [sp=20117]`)**, **`-10%` Instant Mana Cost (`Benediction [sp=20101]`)**, and **`+15%` Move Speed (`Pursuit of Justice [sp=26022]`)** for useless melee/tank stats (`Divine Strength 5/5`, `Precision 3/3`, `Toughness 5/5`). **NEVER use the Wowsims talent string for raid coaching.**
>
> Meanwhile, live Top-20 raiders refine the Wowhead `31/7/13` template into **`31/7/13` (`47.7%` Hyjal / `52.8%` Barrow)** and **`32/7/12` (`13.5%` Hyjal / `13.3%` Barrow)**, with top logs frequently swapping **Sacred Duty `[sp=1224697]`** ↔ **Guardian's Favor `[sp=20174]`** (2-min shorter BoP CD!) and flexing **1 point from `Sanctified Judgement` into `Purifying Power 2/2`** (`-20%` Cleanse cost) or **`Divine Precision 2/2`** (`-20%` Silence duration).

### Core Skeleton & Variant Comparison

All serious Phase 1 Holy Paladin raid builds share the same **44-point mandatory core**:
- **Holy (30 mandatory):** `Spiritual Focus 5/5 [20205]`, `Healing Light 3/3 [20237]`, `Reverence 2/2 [1310899]`, `Divine Favor 1/1 [20216]`, `Illumination 5/5 [20210]`, `Infusion of Light 2/2 [426065]`, `Oath of Light 1/1 [1328548]`, `Holy Shock 1/1 [1311606]`, `Boundless Light 2/2 [1328550]`, `Holy Power 5/5 [5923]`, `Light's Vigil 1/1 [1310911]`, plus `1/2` `Divine Precision [1310904]` or `Purifying Power [429144]` to unlock Tier 7.
- **Protection (5 mandatory):** `Divine Intellect 5/5 [20257]` (`+10%` total Intellect).
- **Retribution (8 mandatory):** `Benediction 5/5 [20101]` (`-10%` instant mana cost), `Conviction 3/3 [20117]` (`+6%` spell crit!).

The remaining **8 flex points** define every competitive build on the leaderboard:

| Build Split | Source / Role | Key Flex Points Taken | Hyjal 20m Top-20 (`n=260`) | Barrow 10m Top-20 (`n=180`) | Best Use Case |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`31/7/13`** | **Wowhead Raid Guide & Live #1 Meta** *(e.g., `#1` Council of Thorns)* | **Holy (31):** `Purifying Power 2/2` + `Divine Precision 1/2` *(or 1/2 + 2/2)*<br>**Prot (7):** `Divine Intellect 5/5` + **`Sacred Duty 2/2`** *or* **`Guardian's Favor 2/2`**<br>**Ret (13):** `Benediction 5/5`, `Conviction 3/3`, `Sanctified Judgement 3/3`, **`Pursuit of Justice 2/2`** | **124 / 260 (47.7%)** | **95 / 180 (52.8%)** | **Universal Raid BiS.** `Pursuit of Justice 2/2` (+15% run speed) frees boot enchant for `Mystic Rugged Armor Kit`. Swap `Sacred Duty 2/2` (`-60s` DS CD, `-10s` Forbearance) ↔ `Guardian's Favor 2/2` (`-2m` BoP CD, `+6s` Freedom) based on physical-immunity/dispel needs. |
| **`32/7/12`** | **Live #2 Variant** *(e.g., `#1` The Wild King)* | **Holy (32):** **BOTH `Purifying Power 2/2` AND `Divine Precision 2/2`** (`-20%` Cleanse cost + `-20%` Silence duration + `+8%` Holy spell hit)<br>**Prot (7):** `Divine Intellect 5/5`, `Sacred Duty 2/2`<br>**Ret (12):** drops `Sanctified Judgement` from `3/3 → 2/3` | **35 / 260 (13.5%)** | **24 / 180 (13.3%)** | **Heavy Dispel / Silence Encounters** (*The Wild King*, *Council of Thorns*, *Time-Lost Battalion*, *Tracker Stillwind*, *Well of Sorrow*). `Sanctified Judgement 2/3 → 3/3` is near-zero value when refreshing Judgements via melee swings. |
| **`32/11/8`** | **Defensive / Utility Prot Variant** *(e.g., `#1` Khalith, `#1` Torment, `#1` Sonya)* | **Holy (32):** `Purifying Power 2/2` + `Divine Precision 2/2`<br>**Prot (11):** `Divine Intellect 5/5`, `Sacred Duty 2/2`, `Guardian's Favor 2/2` + `Templar's Bulwark 1/1` / `Toughness`<br>**Ret (8):** stops at `Benediction 5/5` + `Conviction 3/3` (drops `Pursuit of Justice`, uses **Enchant Boots - Speed**!) | **21 / 260 (8.1%)** | **17 / 180 (9.4%)** | **High-lethality 10m bosses & double-utility assignments** where you want **both** `Sacred Duty` (faster Bubble) AND `Guardian's Favor` (3m BoP) plus `Templar's Bulwark`, while getting `+8%` move speed from boot enchant. |
| **`32/5/14`** | **Anti-Fear Variant** *(e.g., `#1` Bandalar)* | **Holy (32):** `Purifying Power 2/2` + `Divine Precision 2/2`<br>**Prot (5):** `Divine Intellect 5/5`<br>**Ret (14):** `Benediction 5/5`, `Conviction 3/3`, `Sanctified Judgement 2/3`, **`Unyielding Faith 2/2`** (`-30%` Fear/Disorient duration), `Pursuit of Justice 2/2` | **16 / 260 (6.2%)** | **3 / 180 (1.7%)** | **Fear-heavy Hyjal bosses** (*Gharalis*, *Kathris*, *The Wild King*) — cuts Fear/Disorient duration by `30%` alongside Priest `Fear Ward` and Shaman `Tremor Totem`. |
| **`31/8/12`** / **`31/5/15`** / **`33/5/13`** | **Minor Flex Splits** | Varying splits between `Guardian's Favor`, `Unyielding Faith`, `Improved Judgement`, and `Holy Conduit`. | **43 / 260 (16.5%)** | **22 / 180 (12.2%)** | Marginal preference variants; keep all 44 core points intact. |
| **`34/5/12`** | **Wowhead Dungeon / DPS-Hybrid** | Drops `Purifying Power` & `Sacred Duty` to pick `Holy Conduit 2/2` + `Consecrated Ground 2/2` (`+10%` Holy dmg on first 4 Consecration targets) + `Improved Judgement 2/2`. | **8 / 260 (3.1%)** | **5 / 180 (2.8%)** | Dungeons, farm speedclears where healers weave `Consecration` on trash, or hybrid off-healing. |
| **`35/16/0`** | **Wowsims Preset (`StandardTalents`)** | Drops Retribution entirely (`0%` Conviction, `0%` Benediction) for `Divine Strength 5/5` + Prot tank filler. | **0 / 260 (0.0%)** | **0 / 180 (0.0%)** | **DO NOT USE.** Placeholder sim preset only; strictly inferior in every raid scenario. |

---

## 3. Rotation, Cooldowns & Translated Sim APL

### Exact Translated Wowsims Forever APL ([`holy_testing.apl.json`](../apls/paladin/holy/holy_testing.apl.json))

The synced Wowsims Forever Holy Paladin APL is a minimalist raid-healing benchmark script (`10m` raid dummy model, `444.8 HPS` in blue placeholder gear). Here is its exact logic translated line-by-line, followed by the **live `#1` raid priority** that corrects the sim's major omissions:

**Sim Pre-Pull (`-2.0s`):**
1. Cast **Oath of Light `[sp=1328548]`** on Primary Tank (`Player index 1`).

**Sim Priority List (Top → Bottom):**
1. **Major Mana Potion `[item=13444]`** when `Current Mana <= 50%`.
2. **Dark Rune `[item=20520]`** *(if configured)* or **Demonic Rune `[item=12662]`** when `Current Mana <= 50%`.
3. **Light's Vigil R3 `[sp=1311595]` → Holy Shock R4 `[sp=25903]`** (`strictSequence` on `Player index 1`) whenever `Holy Shock` is ready AND `Current Mana > 50%`.
4. **Holy Shock R4 `[sp=25903]`** on a random friendly target off cooldown.
5. **Divine Favor `[sp=20216]` → Holy Light R8 `[sp=10329]`** (`strictSequence`) on cooldown.
6. **Holy Light R8 `[sp=10329]`** whenever `Current Mana > 80%`.
7. **Flash of Light R6 `[sp=19943]`** as default filler.

> [!CAUTION]
> **Critical Sim APL Blind Spots vs. Live `#1` Play:**
> 1. **Sim ignores `Infusion of Light [sp=437063]`:** The APL casts `Holy Light R8` strictly by `Mana > 80%`, never checking whether `Infusion of Light` (`1.5s` Holy Light!) is active. Live `#1` Paladins maintain **`66%–96%` Infusion uptime** and convert nearly every Infusion window into **`1.5s` Holy Light R7/R8 bombs**!
> 2. **Sim ignores `Boundless Light [sp=1328550]` targeting:** In line 3, the sim puts `Light's Vigil` AND `Holy Shock` on `Player index 1` — **who already has `Oath of Light`!** That throws away **`+30%` Holy Shock crit chance** from `Boundless Light` (which fails if the target has your Oath!). Always put `Light's Vigil` on a **non-Oath** member of the tank's party (or any damaged party) so the triggering `Holy Shock` gets **`+30%` crit** AND triggers `Infusion of Light`!
> 3. **Sim never downranks to `Holy Light Rank 7 [sp=10328]`:** Live `#1` parses heavily use **HL R7** (`465` Mana, `100%` SP coeff, `90%` Oath = `+540`) to sustain rapid `1.5s` Infusion casts without going OOM.

---

### Authoritative Live Raid Priority & Healing Loop

#### Pre-Pull (`-10s` to `0.0s`)
1. **Verify 1-hour Blessings & Aura:** Assigned Greater Blessing up on all classes; appropriate Aura active (**Concentration Aura `[sp=19746]`** for caster/healer pushback, **Fire Resistance Aura `[sp=19900]`** on *Umbrinoth*, **Shadow Resistance Aura `[sp=19896]`** on *Sonya* / *Kathris* if no Priest shadow buff, **Devotion Aura `[sp=10293]`** in tank group).
2. **Apply Oath of Light `[sp=1328548]`** to the Main Tank (or primary heal target such as the NPC on *The Restoration of Ala'ro*!). Lasts 1 hour — reapply immediately if tank swaps or dies!
3. **Activate assigned Seal** (**Seal of Wisdom `[sp=20357]`** default; or **Seal of Light `[sp=20349]`** if assigned `JoL` — judge on pull then swap to `Seal of Wisdom`).
4. **Pre-stage Light's Vigil `[sp=1311595]`** (`30s` buff, `1.5s` cast) at `-2s` on a **non-Oath** melee/party member if raid AoE hits within the first 25s, then drink a tick if needed. *(Optional: on fights with immediate heavy tank hits, pre-cast `Flash of Light` on pull for an instant `Infusion of Light` fishing roll.)*

#### Core Combat Priority (Single-Target Tank + Raid Spot Healing)
1. **Maintain Assigned Judgement (`0` mana after pull):** Judge your assigned Seal (**Judgement of Wisdom `[sp=20355]`** or **Judgement of Light `[sp=20346]`**) at pull, then stand near boss hitboxes when safe and weave a melee auto-attack every `<40s` to refresh it for free while swinging with **Seal of Wisdom `[sp=20357]`** for mana procs (`#1` Wild King maintained `67.9%` Seal of Wisdom uptime and 11 melee swings during lulls!).
2. **Urgent Dispels (`Cleanse [sp=4987]`):** Cleanse priority magic/poison/disease debuffs before throughput heals whenever lethal or CC-inducing (*Time-Lost Battalion*, *Tracker Stillwind*, *Khalith*, *Well of Sorrow*, *Council of Thorns*).
3. **Party AoE Burst (`Light's Vigil [sp=1311595]` → `Holy Shock [sp=20930]`):**
   - When a 5-man party has **3+ injured members** (or pre-staged ahead of scripted raid AoE like *Bandalar*, *Old Gloomlurker*, *Chillhowl*, *The Wild King*, *Umbrinoth*), cast **Light's Vigil R3 `[sp=1311595]`** (`1.5s`) on a **non-Oath** member of that party, then immediately **Holy Shock R4 `[sp=20930]`** that same player.
   - **Result:** Instant `~1,800` ST heal (at **`+30%` Boundless Light crit!**) + `~3,200–3,600` effective party heal across 5+ targets + **Holy Shock CD resets to `0s`** + high chance to trigger/refresh **`15s` Infusion of Light `[sp=437063]`**!
   - **Warning:** At `1,070` Mana per cast, **do NOT spam Light's Vigil into light damage** (`>35%` overheal bleeds your mana bar dry!). Notice `#1` Council used only `3` Vigils (`3.7%` of healing) while `#1` Wild King used `15` Vigils (`23.7%` of healing) when party-wide damage was relentless.
4. **Proc & Maintain `Infusion of Light [sp=437063]` via `Holy Shock` / `Flash of Light`:**
   - Use **Holy Shock R4 `[sp=20930]`** on **non-Oath** injured targets whenever off cooldown and `Infusion of Light` is down or `<3s` remaining (also your #1 movement/emergency instant heal).
   - Use **Flash of Light R6 `[sp=19943]`** (`140` Mana, `1.5s`, `+350` Oath) as your fast, mana-positive filler to spot-heal raiders, smooth tank damage, and fish `Infusion of Light` crits.
5. **Spend `Infusion of Light [sp=437063]` Windows on `1.5s` `Holy Light` Bombs:**
   - While **Infusion of Light** is active (full `15s` — **not consumed on cast!**), **Holy Light** drops from `2.5s` to **`1.5s`** (GCD-capped!).
   - **Choose Rank by Fight Length & Tank Deficit (Verified via `SpellLevelShare`):**
     - **Holy Light Rank 8 `[sp=10329]`** (`580` Mana / `551` w/ Libram of Economy, `1,177–1,309` base + `+600` Oath + `71.4%` SP): Use during heavy tank spikes, short `<2:30` fights, **Burst of Knowledge** (`-150` Mana), **Divine Favor**, or **Revelation** procs.
     - **Holy Light Rank 7 `[sp=10328]`** (`465` Mana / `442` w/ Libram of Economy, `873–971` base + **`+540` (`90%`) Oath** + **`100%` of `71.4%` SP coeff**): **The Phase 1 efficiency king!** Saves `115` base Mana (`-19.8%`) per cast with negligible throughput loss (`2.2k` avg heal vs R8 `2.2k` on `#1` Bandalar due to lower overheal; `51` casts / `43.6%` of total healing at `6.57%` overheal on `#1` Wild King!).
     - **NEVER cast `Holy Light Rank 6 [sp=3472]` or lower** (`50%` Oath penalty + `75%` SP coeff cliff) and **NEVER spam `Flash of Light Rank 1 [sp=19750]`** (`0%` Oath + `10%` SP coeff + `0%` proc chance)!
6. **DPS Weaving (Zero-Healing Windows & Speedrun Trash):**
   - Priority: **Holy Shock `[sp=20930]`** → **Judgement `[sp=20271]`** *(with Seal of Righteousness `[sp=20293]` — does not overwrite Crusader/Wisdom/Light debuffs!)* → **Exorcism `[sp=10314]`** *(Undead/Demons only — e.g., Barrow Deeps / Umbrinoth adds!)* → **Holy Strike `[sp=10333]`** → **Consecration `[sp=26573]`** *(4+ targets on trash only if mana permits)* → **Hammer of Wrath `[sp=24239]`** (`<20%` HP).

#### Spell Rank & Downranking Reference (Level 60 Forever Math)

| Spell & Rank | Spell ID | Base Mana *(w/ Lib. Economy)* | Cast / CD | Base Heal | `+Healing` Coeff *(Actual)* | Oath of Light Bonus | Enchant Proc Share | Raid Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Holy Light R9** *(Phase 2 AQ20)* | `[sp=25292]` | `660` (`627`) | `2.5s` / `1.5s`* | `1,495–1,665` | `71.4%` (`100%`) | `+600` (`100%`) | `100%` | Unavailable in Phase 1 |
| **Holy Light R8** *(Phase 1 Max)* | `[sp=10329]` | **`580`** (`551`) | `2.5s` / `1.5s`* | `1,177–1,309` | **`71.4%` (`100%`)** | **`+600` (`100%`)** | **`100%`** | **Burst / Tank Spikes / DF / BoK** |
| **Holy Light R7** *(Workhorse)* | `[sp=10328]` | **`465`** (`442`) | `2.5s` / `1.5s`* | `873–971` | **`71.4%` (`100%`)** | **`+540` (`90%`)** | **`90%`** | **Phase 1 Sustain BiS (`-19.8%` mana!)** |
| **Holy Light R6** | `[sp=3472]` | `365` (`347`) | `2.5s` / `1.5s`* | `629–701` | `53.6%` (`75%`) | `+300` (`50%`) | `50%` | **TRAP — Do NOT use** |
| **Flash of Light R6** *(Max)* | `[sp=19943]` | **`140`** | `1.5s` | `292–325` | **`42.9%` (`100%`)** | **`+350` (`100%`)** | **`100%`** | **Primary Fast Filler / Infusion Fisher** |
| **Flash of Light R5** | `[sp=19942]` | `115` | `1.5s` | `221–247` | **`42.9%` (`100%`)** | **`+350` (`100%`)** | **`100%`** | Viable mana-saver (`-25` mana, full Oath!) |
| **Flash of Light R4** | `[sp=19941]` | `90` | `1.5s` | `152–169` | `40.8%` (`95%`) | `+245` (`70%`) | `70%` | Suboptimal vs R5/R6 |
| **Flash of Light R1** | `[sp=19750]` | `35` | `1.5s` | `48–54` | **`4.3%` (`10%`)** | **`+0` (`0%`)** | **`0%`** | **TRAP — Dead in Forever** |
| **Holy Shock R4** *(Max)* | `[sp=20930]` / `[sp=25903]` | **`325`** *(292 w/ Ben.)* | Instant / `10s`† | `738–798` | **`42.9%` (`100%`)** | `+600` *(0% Boundless)* | `100%` | **Instant / Vigil Trigger / Boundless Crit** |
| **Light's Vigil R3** *(Max)* | `[sp=1311595]` / `[sp=1311596]` | **`1,070`** | `1.5s` / `6s` | `684–724` ×5+ | **`14.3%` ×5+** | N/A | `100%` | **5-Man Party AoE Burst** |

*\*Cast time is `1.5s` during `Infusion of Light [sp=437063]`. †Holy Shock CD is `0s` when consuming Light's Vigil, and `9s` with Tier 1 5-piece.*

#### Major Cooldown, Mana & Trinket Timing
- **Divine Favor `[sp=20216]` (`2 min CD`):** Always macro/pair with **Holy Light R8 `[sp=10329]`** (never Flash of Light unless preventing a death) for a guaranteed `1.75×` crit + `406` mana Illumination refund! On `>2:05` fights, cast early (`0:05–0:15`) so you get a 2nd cast (`#1` Council got `2` casts in `187.7s`).
- **Mana Potions & Runes (Separate `2 min` CDs):** Pop your first **Major Mana Potion `[item=13444]`** (`1,350–2,250` Mana) and **Dark Rune `[item=20520]` / Demonic Rune `[item=12662]`** (`900–1,500` Mana) as soon as you drop **`2,200+` Mana below max** (`~65–70%` Mana, NOT waiting until `20%`!) so their 2-minute CDs cycle 2–4× on long bosses (*Ala'ro*, *Council*, *Nythus*, *Wild King*, *Sonya*, *Umbrinoth*).
- **Burst of Knowledge `[item=11832]` (`[sp=15646]`, `-150` Mana cost for `10s`, `6m CD`):** Pop during heavy throughput windows and chain **`1.5s` `Holy Light R8`** (`580 → 430` Mana while Illumination still refunds `70%` of `580` = **`406` Mana** — making critting HL R8 cost **`24` net mana**!!) OR chain `Flash of Light R6` for **0 mana**!
- **Second Wind `[item=11819]` (`[sp=15604]`, `15m CD`) & Mindtap Talisman `[item=18371]` (`[sp=1302205]`, `7m CD`):** Pop `Second Wind` early (`630` Mana base; **`1,260` Mana in Mountainous Hyjal!**) during high-burn bosses. Pop `Mindtap` (`1,250` Mana over 10s, `-60` Int for 2 min) **only once you've burned `1,250+` Mana** and ideally near the final 2 minutes of a boss so the `-60` Int (`-900` max mana / `-1%` crit) debuff doesn't gimp your max pool.
- **Serenity Field `[item=272439]` (`[sp=1291103]`, `+72` Spirit for `15s`, `6m CD`):** Pop early alongside **Insight `[sp=1299796]`** (`+100%` Spirit!) or **Innervate `[sp=29166]`** (`sim/paladin/holy/innervate_test.go` verifies Innervate multiplies ALL Spirit regen + gear MP5 at `100%` in-cast rate — though NOT Greater Blessing of Wisdom / Mana Spring Totem!).
- **Lay on Hands `[sp=10310]` (`20m CD`):** Emergency tank save (can crit for `10k+`!) OR self-cast at `<200` Mana to gain `+550` free mana without triggering the 5-second rule.
- **Divine Shield `[sp=1020]` (`5m CD`, `4m` w/ Sacred Duty):** You heal at **100% full efficiency** inside Bubble (only damage is halved)! Use proactively to ignore lethal raid mechanics, break CCs/silences, and keep casting uninterrupted.

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Stat Priority & Exact Classic+ Forever Conversions

1. **Healing Power** *(Best raw throughput stat; scales HL at `71.4%`, FoL & HS at `42.9%`, Vigil at `14.3% × 5+`)*
2. **Spell Critical Strike** *(Dual throughput + mana stat: triggers `1.75×` Holy Power crits, `70%` Illumination refunds, and `15s` Infusion of Light windows!)*
   - **Exact Level 60 Conversion (`base_stats_auto_gen.go`):** **`14` Crit Rating = `1.0%` Crit**; **`~59.9` Intellect (`0.0167%` per Int) = `1.0%` Spell Crit**.
3. **Intellect** *(Double-dips: `15` Max Mana + `0.0167%` Spell Crit per point, amplified by `+10%` `Divine Intellect` and `+10%` `Kings` = **`1.21×` scaling**!)*
4. **Haste** *(**`10` Haste Rating = `1.0%` Casting Speed**; valuable on `2.5s` Holy Light and `1.5s` Light's Vigil/FoL, though scarce in Phase 1 gear — e.g. `Felbrand` has `18` Haste Rating = `1.8%`.)*
5. **MP5 ≈ Spirit** *(Reverence lets `30%` of Spirit regen tick in combat; Spirit surpasses raw MP5 slightly when running **Insight `[8216]`** or receiving **Innervate**; raw MP5 never depends on FSR.)*
6. **Spell Hit:** **`0%` required for healing** (heals cannot miss; `Divine Precision 2/2` already gives `+8%` Holy spell hit if weaving DPS).

### Phase 1 BiS Gear, Pre-Raid Standouts & Key Set Bonuses

> [!NOTE]
> **Armor Type Rule:** Holy Paladins freely mix **Cloth, Leather, Mail, and Plate** for maximum `Healing Power + Crit + Intellect`. Only **2 of 9** armor slots in Wowhead's Phase 1 Raid BiS are Plate (`Broodweaver's Sabatons` and `Evergreen Shield`)!

| Slot | Phase 1 Raid BiS | Key Raid / Tier 1 / PvP / Pre-Raid Alternatives |
| :--- | :--- | :--- |
| **Head** | **Hood of Twisted Renewal `[item=278247]`** *(Ancient of Decay — 22 Int, 16 Spi, 29 Heal, **28 Crit Rating = 2% Crit**)* | **Justice Headpiece `[item=280936]`** (T1 — Onyxia token), **Soulforge Crown `[item=226981]`** (T0.5 — 33 Heal, 14 Crit; worn by `#1` Bandalar & `#1` Council!), **Living Crown `[item=252561]`** (LW) |
| **Neck** | **Umbrinoth's Heart `[item=278913]`** *(Umbrinoth — 12 Sta, 10 Int, 11 Spi, **40 Heal**)* | **Whisperchain Amulet `[item=278453]`** *(Kathris — worn by `#1` Wild King)*, **Animated Chain Necklace `[item=18723]`** *(Stratholme — worn by `#1` Bandalar & `#1` Council!)* |
| **Shoulders** | **Spritewing Mantle `[item=278263]`** *(Vaelorian — 26 Int, 31 Heal, 14 Crit)* | **Justice Epaulets `[item=280935]`** (T1 — 29 Heal, 14 Crit), **Sunken Spaulders `[item=278442]`** (Gharalis), **Premier Luminous Shoulders `[item=272855]`** (Rare PvP 2pc = **`+44 Healing Power`**!) |
| **Back** | **Hide of the Wild `[item=18510]`** *(Crafted LW BoE — 10 Int, **42 Heal**; worn by `#1` Council)* | **Shroud of Vitality `[item=278317]`** (Elder Minderel), **Cloak of Wild Majesty `[item=280205]`** (`#1` Bandalar), **Drape of the Black March `[item=278917]`** (`#1` Wild King), **Drape of Recovery `[item=272413]`** (badge) |
| **Chest** | **Gloomhide Chestguard `[item=278422]`** *(Old Gloomlurker — 21 Int, 15 Spi, **68 Heal**, 14 Crit; worn by `#1` Wild King)* | **Justice Tunic `[item=280934]`** (T1 — 22 Int, 37 Heal, 15 Crit), **Crownroar Chestplate `[item=280027]`** *(Shaper's Terrace — 40 Heal, 21 Spi, 14 Crit; easy Pre-BiS, worn by `#1` Bandalar)* |
| **Wrist** | **Snowdrift Bindings `[item=278321]`** *(Elder Minderel — 19 Int, 18 Heal, 7 Crit)* | **Dawnbloom Bracers `[item=278545]`** *(Gharalis — `+18` Heal, **doubled to `+36` Heal during Daytime!**)*, **Loomguard Armbraces `[item=13969]`** *(Scholo — 29 Heal, 3 MP5; `#1` Bandalar)*, **Spiritbound Wristguards `[item=278257]`** (`#1` Wild King) |
| **Hands** | **Gloves of Flourishing Grace `[item=278407]`** *(Mave Whisperwind — 14 Int, 31 Heal, 14 Crit)* | **Premier Luminous Gauntlets `[item=273363]`** *(Rare PvP — **`+2% Flash of Light Crit`** `[sp=1293544]` + 2pc `+44 Heal`! Worn by `#1` Bandalar & `#1` Council!)*, **Premier Lamellar Gloves `[item=274250]`** (Epic PvP `+2% FoL Crit`), **Justice Gloves `[item=280931]`** (T1) |
| **Waist** | **Grovemender's Cinch `[item=278392]`** *(Mave Whisperwind — 19 Int, **44 Heal**, 14 Crit)* | **Girdle of Soothing Winds `[item=278295]`** *(Sylvestris — 21 Int, 37 Heal, 14 Crit; worn by `#1` Bandalar & `#1` Council)*, **Belt of Restorative Gales `[item=278272]`**, **Redeemer's Waistcord `[item=272405]`** (badge; `#1` Wild King) |
| **Legs** | **Kilt of Eternal Devotion `[item=278967]`** *(Darlissa / Barrow — 27 Int, 12 Spi, **44 Heal**, 14 Crit)* *(Note: Wowhead gear planner lists `Miststalker Leggings [278414]` 2% Crit / 36 Heal, while text recommends `Kilt of Eternal Devotion`)* | **Justice Legplates `[item=280933]`** (T1 — 19 Int, 16 Spi, 37 Heal, 14 Crit), **Legplates of Mourning `[item=278474]`** *(26 Int, 40 Heal, 8 MP5; `#1` Council)*, **Padre's Trousers `[item=18386]`** *(DM West; `#1` Bandalar)* |
| **Feet** | **Broodweaver's Sabatons `[item=279496]`** *(Khalith chase drop — 14 Int, **66 Heal**)* | **Justice Treads `[item=280932]`** (T1 — 13 Int, 29 Heal, 14 Crit, 5 MP5), **Fallen Grove Sabatons `[item=278253]`** (`#1` Wild King), **Soulforge Treads `[item=226983]`** (`#1` Bandalar & `#1` Council) |
| **Rings** | **Darkened Apotheosis Signet `[item=280213]`** *(Hyjal — 40 Heal, `-5%` Fear hit!)* + **Astraea's Promise `[item=278498]`** *(Vaelorian — 11 Int, 14 Spi, 40 Heal)* | **Warden's Signet of Resolve `[item=275983]`**, **Votive Ring `[item=278519]`**, **Fordring's Seal `[item=16058]`** *(EPL quest — worn by `#1` Bandalar & `#1` Council)*, **Band of Mending `[item=22334]`** |
| **Main Hand** | **Felbrand `[item=278985]`** *(Umbrinoth — **184 Heal**, `14` Crit Rating, `18` Haste Rating, `-10` Spi)* | **Matron's Call `[item=278551]`** *(Onyxia — 184 Heal, 11 Spi, summons Onyxia Whelpling on heals; Holy Shock rolls 2×, Vigil Shock 3×!)*, **Hammer of the Grand Crusader `[item=18717]`** *(Stratholme — 135 Heal, 26 Int, 17 Spi; `#1` Wild King)*, **Masterwork Crimson Hammer `[item=276404]`** (`#1` Council), **Hammer of Revitalization `[item=22315]`** (`#1` Bandalar) |
| **Off Hand / Shield** | **Evergreen Shield `[item=279262]`** *(BS Crafted — 23 Heal, **14 Crit Rating = 1% Crit**, + takes **`+1% Crit` shield enchant `[7664]`** = **`2%` total Crit**! Worn by `#1` Council)* | **Lei of the Lifegiver `[item=19312]`** *(AV Exalted — 37 Heal, 5 MP5; `#1` Bandalar)*, **Despair's End `[item=278405]`** *(Nythus — 13 Int, 33 Heal)*, **Penelope's Rose `[item=15805]`** *(Scholo quest)* |
| **Libram (Relic)** | **Libram of Economy `[item=272436]`** *(Badge vendor — **`-5%` Holy Light Mana Cost** `[sp=1291089]`; **worn by 3/3 `#1` Holy Paladins!**)* | **Libram of Infusion `[item=279248]`** *(Crafted — `+6%` Holy Shock Crit `[sp=1306429]`; strong on short speedkills / minimal HL fights)*, **Libram of Holy Alacrity `[item=228175]`** *(Holy Shock cuts next HL cast by `0.2s`)*, **Libram of Divinity `[item=23201]`** *(Judgement heals party for 25)*. *(Note: `Libram of Light [23006]` is Phase 2!)* |

**Key Set Bonuses (`sim/paladin/item_sets.go` & `tooltips.json`):**
- **Tier 1 — Justice Armor (Holy, `set=2107`):** `2pc`: `+10` Spirit (`[sp=1300948]`) · `3pc`: `-30s` Blessing of Protection CD (`[sp=1301014]`) · `4pc`: `+26` Healing / `+9` SP (`[sp=1301080]`) · **`5pc`: `-1.0s` Holy Shock CD (`10s → 9s`, `[sp=1301694]`)** — strong if you already hold 4–5 pieces, though pure off-set Crit BiS edges it out slot-for-slot.
- **Rare PvP 2-Piece (`Lieutenant Commander's Aegis`):** **`2pc`: `+44` Healing Power / `+15` SP (`[sp=467550]`)** + Gloves carry **`+2%` Flash of Light Crit (`[sp=1293544]`)** — why `#1` Bandalar ran Rare PvP Shoulders + Gloves!
- **Tier 0.5 — Soulforge Armor (`set=1673`):** `2pc`: `+8` All Res · `3pc`: `+8` MP5 · **`4pc`: Crusader's Wrath proc (`+65` Healing/SP for 10s, `[sp=27499]`, `26.7%` uptime on `#1` Council!)** — `#1` Council wore 4pc Soulforge (Head, Chest, Wrist, Feet)!

---

### Live Top-20 Trinket Meta & Biome Discrepancy Analysis

> [!IMPORTANT]
> **MAJOR GUIDE vs. LIVE TOP-20 DISCREPANCY — `Serenity Field` & Zone Biomes:**
> 1. **Wowhead ranks `Serenity Field [272439]` only 4th ("Good")**, behind `Burst of Knowledge`, `Royal Seal of Eldre'Thalas`, and `Second Wind`. Yet in **Live Top-20 logs (`2026-12-30`), `Serenity Field [272439]` is the `#1` MOST-EQUIPPED TRINKET IN BOTH RAIDS (`45.4%` Hyjal, `47.8%` Barrow)** because it combines **`+21` passive Healing Power** with a **`+72` Spirit on-use** (great with Reverence + Insight) and is deterministically buyable for badges!
> 2. **Classic+ Forever Zone Biome Bonuses Drive Raid-Specific Trinket Swaps (`db.json` `areaTypes`):**
>    - **Hyjal Summit (`zone=16597`)** is tagged **`Forest/Grassland` + `Mountainous`** → **`Second Wind [11819]` DOUBLES (`630 → 1,260` Mana!)**, and **`Cleansed Vilebranch Icon [item=270276]` TRIPLES (`+8 → +24` Healing/SP + `7` Crit Rating!)**. Meanwhile `Royal Seal of Eldre'Thalas` gets **NO Haunted bonus** in Hyjal!
>    - **The Barrow Deeps (`zone=16871`)** is tagged **`Haunted` + `Cavernous`** → **`Royal Seal of Eldre'Thalas [18472]` UNLOCKS `+9` MP5** (jumping from `26.5%` → `34.4%` adoption!), **`Sanctified Orb [20512]` DOUBLES (`340 → 680` Mana per 1m CD!)**, and **`Second Wind` drops `-10.3%`** (`33.1%` → `22.8%`) because Barrow Deeps is NOT Mountainous!

| Rank | Trinket & Item ID | Exact Classic+ Forever Stats & Effect | Biome Bonus | Hyjal 20m (`n=260`) | Barrow 10m (`n=180`) | Verdict |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **1** | **Serenity Field `[item=272439]`** | `+21` Heal, `+7` SP; **Use (`6m`):** `+72` Spirit for `15s` `[sp=1291103]` | None | **118 (45.4%)** | **86 (47.8%)** | **#1 Live Trinket (Both Raids).** Best all-around badge throughput + Spirit CD. |
| **2** | **Burst of Knowledge `[item=11832]`** | `+8` MP5; **Use (`6m`):** `-150` Mana cost on all spells for `10s` `[sp=15646]` | None | **97 (37.3%)** | **74 (41.1%)** | **Best Mana-Efficiency Active.** Makes `FoL R6` free and `HL R8` crits `24` net mana! |
| **3** | **Second Wind `[item=11819]`** | `+15` Heal, `+5` SP; **Use (`15m`):** `630` Mana over `10s` `[sp=15604]` | **2× (`1,260` Mana) in Mountainous (Hyjal!)** | **86 (33.1%)** | **41 (22.8%)** | **Hyjal BiS Pair** (doubled in Mountainous); downgrade in Barrow Deeps. |
| **4** | **Royal Seal of Eldre'Thalas `[item=18472]`** | `+22` Heal, `+7` SP, `+15` NR | **`+9` MP5 in Haunted (Barrow!)** `[sp=1318477]` | **69 (26.5%)** | **62 (34.4%)** | **Barrow Deeps BiS Pair** (`+22` Heal + `9` MP5 passive!); solid stat stick in Hyjal. |
| **5** | **Mindtap Talisman `[item=18371]`** | `+6` MP5; **Use (`7m`):** `1,250` Mana over `10s` (`-60` Int for `2m`) `[sp=1302205]` | None | **27 (10.4%)** | **17 (9.4%)** | Heavy sustain tech (`#1` Bandalar & `#1` Umbrinoth `8:04` marathon!). |
| **6** | **Cleansed Vilebranch Icon `[item=270276]`** | `+8` Heal/SP, `+7` Crit Rating (`0.5%` Crit) | **3× (`+24` Heal/SP) in Forest (Hyjal!)** | **26 (10.0%)** | **10 (5.6%)** | **Alliance Hinterlands BiS passive throughput/crit stick in Hyjal Forest** (`+24` Heal/SP + `0.5%` Crit!); solid on short Barrow fights. |
| **7** | **Eye of the Beast `[item=13968]`** | `+1.0%` Spell Crit `[sp=1318956]`; **Use (`5m`):** `+7%` Spell Hit `20s` | None | **26 (10.0%)** | **19 (10.6%)** | Pure Crit stick for short burst fights (`#1` Priestess, `#1` Tangleclaw, `#1` Chillhowl). |
| **8** | **Sanctified Orb `[item=20512]`** | `+15` Heal/SP; **Use (`5m` item / `1m` cat):** `319–361` Mana `[sp=24865]` | **2× (`~680` Mana) in Haunted (Barrow!)** | **16 (6.2%)** | **13 (7.2%)** | Underrated Barrow Deeps mana trinket (`#1` Chillhowl). |
| **9** | **Darkmoon Card: Blue Dragon `[item=19288]`** | `3%` proc on spellcast: `+150` Spirit for `15s` `[sp=23688]` | None | 3 (1.2%) | 2 (1.1%) | Niche RNG regen; loses to deterministic `Serenity Field` / `Burst`. |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Guide vs. Live `#1` Reality Check)

> [!CAUTION]
> **Two Massive Enchant Traps Caught by Sim + Live Logs:**
> 1. **Weapon Enchant — `Insight [8216]` vs. `Revelation [8217]` (Bugged on Holy Shock!):** Wowhead recommends **Revelation `[sp=1248805]` (`ench=8217`)** (`8%` base chance on non-crit, diminishing with crit, for `+100%` crit on next spell). **HOWEVER**, `sim/paladin/holy/revelation_test.go` (EV-0149) proves a massive Forever quirk: **Revelation (`[sp=1323419]`) does NOT grant `+100%` crit to `Holy Shock (heal)` OR `Light's Vigil (heal)` — YET casting `Holy Shock (heal)` STILL CONSUMES the Revelation charge!** Meanwhile, **2 of 3 `#1` Holy Paladins** (`Bandalar` & `The Wild King`) ran **`Enchant Weapon - Insight [sp=1248758]` (`ench=8216`, `35%` proc, `45s` ICD → `+100%` Spirit for `10s` `[sp=1299796]`, `20%–23%` uptime!)** for superior mana sustain across long bosses. If you run `Revelation`, **ALWAYS spend the proc on `Holy Light` (or `Flash of Light`), NEVER `Holy Shock`!**
> 2. **Glove Enchant — Phase 2 Error in Wowhead BiS Tab:** Wowhead's BiS tab lists `Enchant Gloves - Healing Power [sp=25079]` (`+35` Heal), which is **Phase 2 (`AQ20/AQ40`) and unavailable in Phase 1!** Live `#1` healers run **`Mystic Rugged Armor Kit [item=252487]` (`ench=8492`, `+6` SP, `+40` Armor)** or **`Enchant Gloves - Minor Haste [sp=13948]` (`ench=931`, `+1%` Cast Speed)**.

| Slot | Phase 1 BiS Enchant | Spell / Effect ID | Stat Gain & Live `#1` Verification |
| :--- | :--- | :---: | :--- |
| **1H Weapon** | **Enchant Weapon - Insight** *(Sustain / Long Fights)*<br>**Enchant Weapon - Revelation** *(Burst / Short Fights — watch HS bug!)*<br>*Alt:* **Enchant Weapon - Healing Power** *(Phase 1 raid drop)* | `ench=8216` (`[sp=1299796]`)<br>`ench=8217` (`[sp=1323419]`)<br>`ench=2505` (`[sp=22748]`) | **Insight:** `35%` proc, `45s` ICD, `+100%` Spirit for `10s` (**2/3 `#1` Paladins**!).<br>**Revelation:** `+100%` next non-periodic spell crit (**1/3 `#1` Paladins**; never waste charge on Holy Shock!).<br>**+55 Healing** (`2505`): drops in Hyjal/Barrow; solid static alternative. |
| **2H Weapon** *(if ever used)* | **Enchant 2H Weapon - Mighty Healing Power** | `ench=8212` (`[sp=1248636]`) | `+100` Healing, `+34` SP. Still loses to BiS 1H (`Felbrand`) + `Evergreen Shield` (`+2%` total Crit). |
| **Shield** | **Enchant Shield - Critical Strike** | `ench=7664` (`[sp=1220623]`) | **`+1%` Critical Strike Chance** (`#1` Council on `Evergreen Shield`). |
| **Off-Hand** *(non-shield)* | **Enchant Off-Hand - Wisdom** | `ench=7661` (`[sp=1219579]`) | **`+6` Intellect, `+5` Spirit** (`#1` Bandalar on `Lei of the Lifegiver`). |
| **Head** | **Arcanum of Focus** `[item=18330]` *(or Lesser Arcane Amalgamation)* | `ench=2544` (`[sp=22844]`)<br>*Alt:* `ench=1509` | `+8` Healing & Spell Damage (`#1` Council) *or* `+8` Intellect (`#1` Wild King). |
| **Neck** | **Enchant Necklace - Healing Power** | `ench=8219` (`[sp=1249058]`) | **`+11` Healing, `+4` SP** (**3/3 `#1` Paladins**!). |
| **Shoulders** | **Chromatic Mantle of the Dawn** `[item=18182]` | `[sp=22599]` | `+5` All Resistances (Argent Dawn Exalted). |
| **Back** | **Enchant Cloak - Greater Resistance** | `ench=1888` (`[sp=20014]`) | `+5` All Resistances (`#1` Wild King). |
| **Chest** | **Enchant Chest - Major Intellect** *(budget: Superior Intellect)* | `ench=1893` (`[sp=20028]`)<br>*Budget:* `ench=913` | **`+10` Intellect** (`#1` Wild King; budget `+8` Int on `#1` Bandalar & `#1` Council). |
| **Wrists** | **Enchant Bracer - Healing Power** *(budget: Lesser Healing Power)* | `ench=2566` (`[sp=23802]`)<br>*Budget:* `ench=8209` (`[sp=1248498]`) | **`+24` Healing, `+8` SP** (`#1` Bandalar & `#1` Wild King); budget `+16` Heal (`#1` Council). |
| **Hands** | **Mystic Rugged Armor Kit** `[item=252487]` *or* **Minor Haste** | `ench=8492` (`[sp=1254770]`)<br>`ench=931` (`[sp=13948]`) | `+6` SP + `+40` Armor (`#1` Bandalar & `#1` Council) *or* **`+1%` Cast Speed** (`#1` Wild King). |
| **Legs** | **Arcanum of Focus** `[item=18330]` *or* **Mystic Rugged Armor Kit** | `ench=2544` / `ench=8492` | `+8` Healing/SP (BiS) or `+6` SP + `+40` Armor (`#1` Bandalar & `#1` Council). |
| **Feet** | **Mystic Rugged Armor Kit** `[item=252487]` *(if `Pursuit of Justice`)*<br>**Enchant Boots - Speed** *(if `32/11/8` without Pursuit!)* | `ench=8492` (`[sp=1254770]`)<br>`ench=8737` (`[sp=1328948]`) | `+6` SP + `+40` Armor (`#1` Bandalar & `#1` Council). **Pursuit of Justice (`+15%`) does NOT stack with Speed (`+8%`)!** |

### Weapon Imbues & Consumables (Verified Stacking & `#1` Buff Audit)

Classic+ Forever allows **1 Flask + multiple Elixirs (1 per `groupKey`) + 1 Stat Food/Tea + 1 Rum + 1 Weapon Oil** simultaneously! See [Consumables & Enchants](../mechanics/consumables-and-enchants.md) for full stacking tables.

| Category | Phase 1 BiS Consumable | Exact Item / Buff ID | Effect & Guide vs. Sim vs. Live `#1` Notes |
| :--- | :--- | :---: | :--- |
| **Flask** | **Flask of Distilled Wisdom** *(BiS)*<br>*Sprint Alt:* **Flask of Natural Aggression** | `[item=13511]` / **`[sp=17627]`**<br>`[item=274274]` / **`[sp=1293741]`** | **`+2,000` Max Mana** (2 hrs, persists through death; **`30/180` live logs**, **3/3 `#1` Paladins!**). *Sprint Alt:* **`Natural Aggression [sp=1293741]`** (`30/180` live logs) grants `+30` Stamina + **`+2%` ALL Crit (incl. Spell Crit)** inside **Mount Hyjal, Hyjal Summit & The Barrow Deeps** (Stamina-only in Onyxia's Lair; viable only on `<2m` mana-solved speedkills). *(NEVER drink `Flask of Supreme Power [item=13512 / sp=17628]` — `+150` Spell Damage ONLY, `0` Healing Power!)* |
| **Weapon Oil** | **Lesser Mana Oil** *(BiS)*<br>*Sprint Alt:* **Wizard Oil** | `[item=20747]` / `[sp=25120]`<br>`[item=20750]` / `[sp=25121]` | **`+10` MP5, `+20` Healing** (30 min; **`34/180` live logs**, **3/3 `#1` Paladins!**). *Sprint Alt:* **`Wizard Oil [item=20750]`** (`+24` SP/Heal, `60/180` live logs) only on sub-90s zero-mana speedkills. |
| **Crit Elixir** *(group `290/0`)* | **Elixir of the Mongoose** *(Live Meta!)*<br>*Alt:* **Elixir of the Owl** | `[item=13452]` / **`[sp=17538]`**<br>`[item=250337]` / `[sp=1250940]` | **Mongoose (`164/180` live logs, 3/3 `#1` Paladins!):** `+25` Agi + **`+2%` ALL Crit (INCLUDES SPELL CRIT in Forever!)** — cheap and effective.<br>**Owl (`4/180` live logs):** `+25` Int *(overwritten by Arcane Intellect)* + **`+2%` All Crit**. |
| **Healing Elixir** *(group `135/126`)* | **Greater Cleric's Elixir** | `[item=250333]` / `[sp=1250926]` | **`+40` Healing Power** (1 hr; `5/180` live logs) — stacks with Crit elixir & Mageblood! |
| **Mana Regen Elixir** *(group `85/0`)* | **Greater Mageblood Elixir** | `[item=250341]` / `[sp=1250948]` | **`+20` MP5** (1 hr; `7/180` live logs) — stacks with Crit elixir & Cleric's! |
| **Defensive Elixir** *(optional)* | **Elixir of the Phalanx** | `[item=250329]` / `[sp=1250920]` | **`+400` HP, `+500` Armor** (1 hr; **`68/180` live logs**) — worn by `#1` Bandalar (`groupKey` separate from Healing/Crit/MP5!). |
| **Stat Drink / Food** | **Sage's Tea** *(BiS Healing)*<br>*Alt:* **Soaring Pamplona** *(Int)* | `[item=249870]` / **`[sp=1249927]`**<br>`[item=250066]` / **`[sp=1248421]`** | **Sage's Tea (`1249927`, `20/180` live logs):** **`+44` Healing Power** (2/3 `#1` Paladins!).<br>**Soaring Pamplona (`1248421`, `5/180` live logs):** `+20` Intellect (`#1` Council + Sim).<br>*Audit Rule:* Always check exact `sp=` — `Well Fed XP Boost [sp=1243969]` grants **0 stats**! |
| **Alcohol** *(group `Rum`)* | **Kreeg's Stout Beatdown** *(Regen)*<br>*Survival Alt:* **Rumsey Rum Black Label** | `[item=18284]` / `[sp=22790]`<br>`[item=21151]` / `[sp=25804]` | **`Kreeg's` (`13/180` live logs):** `+25` Spirit, `-5` Int (15 min) — worn by `#1` Bandalar for extra Reverence/Insight regen. **`Rumsey Rum` (`53/180` live logs):** `+15` Stamina for progression HP checks. |
| **Combat Potion** *(`2m` CD)* | **Major Mana Potion** | `[item=13444]` / **`[sp=17531]`** | **`1,350–2,250` Mana** (**`69/180` live logs**, **3/3 `#1` Paladins** — `1–3` uses/boss!). Always use `Major Mana Potion` on progression & raid kills. |
| **Rune** *(separate `2m` CD)* | **Dark Rune / Demonic Rune** | `[item=20520]` (`[sp=27869]`)<br>`[item=12662]` (`[sp=16666]`) | **`900–1,500` Mana** for `600–1,000` self-Shadow dmg (**`42/180` Dark / `25/180` Demonic live logs**, **3/3 `#1` Paladins** — `1–2` uses/boss!). **Never overlap** with lethal boss AoE! |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (20-Man — All 13 Bosses, `2026-12-30` Live Top-20)

*Zone Biome Tags: **`Forest/Grassland` + `Mountainous`** → `Second Wind` DOUBLES (`1,260` Mana), `Cleansed Vilebranch Icon [item=270276]` TRIPLES (`+24` Heal/SP + `0.5%` Crit), `Royal Seal` gets NO Haunted MP5.*

| # | Boss (`ID`) | `#1` HPS | Top-20 Med HPS | Med Kill | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3 / 20`) | Holy Paladin Fight-Specific Tips, Assignments & Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | **920.4** | **752.8** | `2:06` | `31/7/13` (50%)<br>`32/7/12` (15%) | `Serenity Field` (13)<br>`Second Wind` (8)<br>`Burst` / `Icon` / `Royal` (3) | **#1 Deep-Dive Blueprint (`98.9s`):** Balanced `HL R7` (32%) + `HL R8` (27%) + `FoL R6` (14%) + `Light's Vigil` (14%, 4 casts) + `HS` (14%). Pre-stage **Light's Vigil** before party AoE bursts, pop **BoP `[10278]`** to save over-aggroing casters/bleed targets, and cycle `Major Mana + Dark Rune` early. |
| 2 | **Ancient of Decay** (`3344`) | **751.4** | **680.3** | `1:35` | `31/7/13` (60%)<br>`32/7/12` / `32/11/8` (15%) | `Serenity Field` (10)<br>`Second Wind` (8)<br>`Royal` / `Burst` (6) | Short `~1:35` burn; high poison/disease pressure. **Cleanse `[4987]`** priority targets immediately while keeping `Oath of Light` on MT. Because kill time is `<2m`, aggressively burn mana with `HL R8` + `Light's Vigil` during decay pulses — no need to conserve. |
| 3 | **Time-Lost Battalion** (`3339`) | **935.5** | **781.6** | `2:34` | `31/7/13` (45%)<br>`32/11/8` / `32/6/13` (10%) | `Burst of Knowledge` (11)<br>`Second Wind` (8)<br>`Serenity Field` (7) | Heavy multi-mob tank damage + **massive dispel load** (`Purifying Power 2/2` shines!). Keep `Oath` on the main multi-add tank; your **quarter heal threat (`0.25×`)** lets you pump `HL R7/R8` immediately on add spawns without ripping aggro off tanks. |
| 4 | **Sylvestris and Stormwraith** (`3340`) | **848.5** | **765.1** | `2:30` | `31/7/13` (50%)<br>`32/11/8` / `31/8/12` (10%) | `Burst of Knowledge` (8)<br>`Serenity Field` (7)<br>`Royal` / `Second Wind` (5) | Split-boss tank healing + heavy movement/AoE (`Ruination`). Use **Holy Shock `[20930]`** on the move to fish `Infusion`, then plant and fire `1.5s` `HL R7/R8`. **Divine Shield `[1020]`** lets you turret-heal straight through dangerous movement windows. |
| 5 | **Priestess of the Eclipse** (`3341`) | **985.8** | **841.2** | `1:45` | `31/7/13` (45%)<br>`32/7/12` (30%) | `Royal Seal` (8)<br>`Burst of Knowledge` (6)<br>`SW` / `SF` (5) | Fast `~1:45` high-throughput check (note `#1` ran double passive Crit/SP: `Eye of the Beast` + the `+24` Heal / `+0.5%` Crit Forest trinket slot — Alliance: **`Cleansed Vilebranch Icon [item=270276]`**!). Keep `Cleanse` sharp on priority debuffs and dump mana aggressively with `Infusion` → `HL R8` + `Light's Vigil` on eclipse bursts. |
| 6 | **The Restoration of Ala'ro** (`3342`) | **1,122.3** | **1,049.1** | `3:23` | `31/7/13` (55%)<br>`32/5/14` / `33/5/13` (10%) | `Serenity Field` (11)<br>`Burst of Knowledge` (10)<br>`Second Wind` (7) | **HOLY PALADIN SIGNATURE BOSS (`#2` Healer overall, beating Holy Priest & Resto Shaman!).** **Swap `Oath of Light [1328548]` onto the Ala'ro NPC** (if assigned NPC duty) for massive `+600` HL R8 / `+540` HL R7 bombs with near-`0%` overheal! Maintain `Infusion` via non-Oath raid `Holy Shock`/`FoL` and chain `1.5s` `HL R7/R8` into Ala'ro while cycling `Burst + Major Mana + Rune` on CD. |
| 7 | **Tracker Stillwind** (`3343`) | **952.7** | **873.8** | `2:17` | `31/7/13` (40%)<br>`32/7/12` (25%) | `Serenity Field` (10)<br>`Burst of Knowledge` (9)<br>`Royal` / `Second Wind` (6) | Heavy tank spikes + Freezing Traps/snares. Use **Blessing of Freedom `[1044]`** and **Cleanse `[4987]`** to unstick trapped melee/tanks instantly; `Light's Vigil` shines when stacked groups eat cleave/trap splash. |
| 8 | **Old Gloomlurker** (`3338`) | **1,113.7** | **973.4** | `2:01` | `31/7/13` (45%)<br>`33/5/13` / `32/7/12` (15%) | `Serenity Field` (9)<br>`Royal` / `Second Wind` (7)<br>`Burst of Knowledge` (6) | Highest non-Ala'ro Hyjal HPS fight! Relentless raid + tank damage across `2:00`. Pre-stage **Light's Vigil** on the melee group every `6–10s`, weave `1.5s` `HL R7/R8` on your Oath MT, and pop `Second Wind` (`1,260` Mana) + `Major Mana + Dark Rune` early. |
| 9 | **Gharalis the Abyssal** (`3345`) | **1,065.2** | **897.1** | `1:35` | `31/7/13` (50%)<br>`32/11/8` (20%) | `Serenity Field` (11)<br>`Second Wind` (8)<br>`Royal Seal` (7) | **Holy Paladin ranks `#3` healer (`897.1` med, beating Resto Shaman!)** — fast `1:35` burn with **Fear** mechanics. Use **Divine Shield `[1020]`**, Priest `Fear Ward`, Shaman `Tremor Totem`, or `Unyielding Faith 2/2` (`32/5/14`) to prevent healing blackouts during fear + heavy raid splash. |
| 10 | **Kathris the Haunted** (`3346`) | **990.6** | **735.8** | `2:38` | `31/7/13` (40%)<br>`32/7/12` (20%) | `Second Wind` (8)<br>`Burst of Knowledge` (7)<br>`Serenity` / `Royal` (6) | Heavy movement/Soul Tether transitions + Fear/Shadow damage. Use **Holy Shock** while running tethers, **Divine Shield** to break dangerous mechanics safely, and **Shadow Resistance Aura `[19896]`** if Shadow Protection isn't covering your party. |
| 11 | **Council of Thorns** (`3347`) | **881.3** | **809.8** | `3:49` | `31/7/13` (45%)<br>`32/5/14` (20%) | `Serenity Field` (15!)<br>`Second Wind` / `Burst` (6)<br>`Royal Seal` (4) | **#1 Deep-Dive Blueprint (`187.7s`):** **75% of Top-20 ran `Serenity Field`!** Heavy multi-tank focus: `#1` ran `FoL R6` (`41.9%`, 69 casts) + `HL R8` (`39.4%`, 24 casts) with **`95.84%` Infusion uptime** + `2× Divine Favor` + `2× Mana Pot` + `2× Dark Rune` + clutch **`10.7k` critting Lay on Hands**! Keep `Cleanse` ready and **Divine Shield** if targeted by lethal bursts. |
| 12 | **Nythus the Dreambound** (`3348`) | **1,109.9** | **845.9** | `3:14` | `31/7/13` (45%)<br>`32/7/12` (15%) | `Burst of Knowledge` (11)<br>`Second Wind` (8)<br>`Serenity Field` (7) | High-damage `3:14` marathon with lethal raid mechanics. Prioritize **`Burst of Knowledge` + `Second Wind` (`1,260` Mana)**; switch to **`HL R7 [10328]`** after the first minute to sustain high HPS through the final phase, and NEVER die with **Divine Shield `[1020]`** off cooldown! |
| 13 | **The Wild King** (`3349`) | **731.0** | **657.2** | `3:42` | `31/7/13` (50%)<br>`32/11/8` / `31/8/12` (15%) | `Burst of Knowledge` (9)<br>`Serenity Field` (7)<br>`Royal Seal` (6) | **#1 Deep-Dive Blueprint (`308.8s`):** Long endurance + **Fear (`Dreadful Screech`)**. `#1` cast **`51× HL R7 [10328]` (`43.6%` heal, `6.57%` OH, ZERO HL R8!)** + **`15× Light's Vigil` (`23.7%` heal, `85` hits!)** + `57× FoL R6` + **`3× Mana Pot` + `2× Demonic Rune`** + `Innervate` + melee `Seal of Wisdom` swings (`67.9%` uptime) + **Insight `[8216]`** (`22.7%` uptime)! |

---

### The Barrow Deeps (10-Man — All 9 Bosses, `2026-12-30` Live Top-20)

*Zone Biome Tags: **`Haunted` + `Cavernous`** → `Royal Seal of Eldre'Thalas` UNLOCKS `+9` MP5, `Sanctified Orb` DOUBLES (`~680` Mana), `Second Wind` is NOT doubled (`630` Mana only).*

| # | Boss (`ID`) | `#1` HPS | Top-20 Med HPS | Med Kill | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3 / 20`) | Holy Paladin Fight-Specific Tips, Assignments & Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **1,615.5** | **1,434.0** | `3:08` | `31/7/13` (35%)<br>`32/7/12` (30%) | `Serenity Field` (11)<br>`Royal Seal` (10)<br>`Burst of Knowledge` (6) | **Highest HPS encounter in Phase 1 (`1,615.5` `#1`!)** — relentless raid-wide AoE + debuffs. **Light's Vigil `[1311595]` → Holy Shock** on BOTH 5-man parties on cooldown (covers 50% of the 10m raid per cast!), `Purifying Power 2/2` (`32/7/12`) for cheap Cleanses, and `HL R7` during Infusion windows. |
| 2 | **Khalith the Dreadspinner** (`3489`) | **1,107.4** | **877.0** | `2:31` | `31/7/13` (60%)<br>`31/8/12` (15%) | `Serenity Field` (10)<br>`Burst of Knowledge` (7)<br>`Second Wind` / `Royal` (6) | Dual-target (`Arrax` + `Khalith`) + poison + **`Fixate → Coiled Gallows`**. Stay spread away from Khalith melee; **Cleanse `[4987]`** poisons instantly; **Divine Shield `[1020]`** breaks/prevents lethal Fixate/Gallows traps; `BoP` can save a fixated physical target! |
| 3 | **Amethrax** (`3484`) | **1,054.2** | **871.3** | `2:12` | `31/7/13` (65%)<br>*(6-way tie 5%)* | `Serenity Field` (12)<br>`Burst of Knowledge` (7)<br>`Royal Seal` (6) | Heavy sustained tank + raid cleave (`#3` healer overall, beating Resto Shaman!). Keep `Oath of Light` on solo-tank (10/10 top speedclears 1-tank Bosses 1–8), cycle `Light's Vigil` on the melee group, and chain `1.5s` `HL R7/R8` on tank spikes. |
| 4 | **Elder Tangleclaw** (`3486`) | **1,070.1** | **885.0** | `2:04` | `31/7/13` (60%)<br>`32/7/12` (10%) | `Serenity Field` (13)<br>`Burst of Knowledge` (6)<br>`Royal Seal` (5) | High tank burst + party AoE (`#3` healer by `+97 HPS` over Resto Shaman!). Fast `~2:04` kill lets you pair `Serenity Field` with `Burst` or a passive Crit stick (`Eye of the Beast` + `Cleansed Vilebranch Icon [item=270276]`) and spam `HL R8` during `Infusion` windows. |
| 5 | **Chillhowl** (`3491`) | **1,185.4** | **946.9** | `1:32` | `31/7/13` (65%)<br>`31/5/15` (15%) | `Burst of Knowledge` (10)<br>`Serenity Field` (9)<br>`Royal` / `Second Wind` (6) | Short, intense Frost AoE burn (`1:32` med; **#3 healer by `+137 HPS` over Resto Shaman!**). Run **Frost Resistance Aura `[sp=19898]`**, pre-stage **Light's Vigil** on both parties for Frost AoE pulses, and burn 100% of your mana bar aggressively with `HL R8`! |
| 6 | **Torment of the Sayaad** (`3485`) | **1,231.0** | **1,008.3** | `1:53` | `31/7/13` (45%)<br>`32/11/8` / `32/7/12` (20%) | `Burst of Knowledge` (8)<br>`Royal` / `Serenity` (7)<br>`Eye of the Beast` (4) | Fast `1:53` multi-target/AoE + Charm/CC pressure (`32/11/8` rises to 20% for extra survivability/utility). Use **Divine Shield `[1020]`** (plus Priest `Fear Ward` / Shaman `Tremor Totem`) to stay un-CC'd during peak damage, **Cleanse** debuffs fast, and pump **Light's Vigil** + `HL R8`. |
| 7 | **Del'lynar Songwood** (`3487`) | **786.5** | **730.3** | `2:45` | `31/7/13` (40%)<br>`32/7/12` (20%) | `Serenity Field` (12)<br>`Burst of Knowledge` (10)<br>`Royal Seal` (6) | Positional/wave movement (`Inexorable Advance`) + **#3 healer** (`+50 HPS` over Resto Shaman). Save **Holy Shock `[20930]`** for forced movement ticks, keep **Pursuit of Justice (`+15%`)** or boot speed for clean dodging, and `BoF` snared melee. |
| 8 | **Sonya Darkhallow** (`3490`) | **824.1** | **724.4** | `4:36` | `31/7/13` (55%)<br>`32/11/8` (15%) | `Burst of Knowledge` (11)<br>`Royal Seal` (7)<br>`Serenity` / `Second Wind` (5) | **4:36 endurance + lethal `Forceful Kick → Shadow Strike` tank-busters & `Fan of Knives`!** Keep `Oath of Light` on MT and **pre-cast `HL R7/R8` into `Shadow Strike`** (`Shadow Resistance Aura` if needed!). Use **Effigy Pillar LoS** cleanly while staying in range of MT; swap to `Burst` + `Royal Seal` (`+9` MP5 Haunted!) and pop `Major Mana + Dark Rune` 2×+. |
| 9 | **Umbrinoth** (`3488`) | **948.4** | **797.0** | **`8:04`** | `31/7/13` (50%)<br>`32/7/12` (20%) | `Burst of Knowledge` (9)<br>`Royal Seal` (9)<br>`Serenity Field` (7)<br>*(#1: `Burst` + `Mindtap`)* | **Ultimate 8-Minute Mana & Throughput Marathon (`2,500+` Raid DTPS; top guilds run 3 Healers — often flexing a Ret/Prot Paladin to Holy!).** **Mandatory Fire Resistance Aura `[sp=19900]`!** Pure sustain loadout: **`Burst of Knowledge` + `Royal Seal` (`+9` MP5 Haunted) / `Mindtap Talisman`**, **`Insight [8216]`** weapon enchant, **`Libram of Economy`**, **`HL R7 [10328]`** primary bomb, **`Seal of Wisdom`** melee weaves during safe windows, `Light's Vigil` during **Fel Imp** waves (`1:31` & `6:25`), and **4× Major Mana Potions + 4× Dark/Demonic Runes** on strict `2m` CD! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Future raid analysts auditing a Holy Paladin report MUST check these **10 concrete, high-signal failure modes**:

1. **Missing or Dropped `Oath of Light [sp=1328548]` (`<95%` Boss Uptime):**
   - Check casts/buffs on the Main Tank (or the Ala'ro NPC on *The Restoration of Ala'ro*!). Missing `Oath of Light` forfeits **`+600` flat on every HL R8 (`+540` HL R7), `+350` on every FoL, and `+600` on HS** — an instant **`-20%` to `-30%` tank HPS loss**. Re-flag immediately if the MT dies/brezzes and the Paladin forgets to re-apply Oath.
2. **Wasting `Boundless Light [sp=1328550]` (`+30%` HS Crit) by Shocking the Oath Target:**
   - Cross-check `Holy Shock [sp=25903]` target breakdown against the `Oath of Light` target. Repeatedly casting `Holy Shock` or staging `Light's Vigil` on the **Oath target** throws away `+30%` crit chance, starving both **Illumination** and **Infusion of Light** procs.
3. **Low `Infusion of Light [sp=437063]` Uptime (`<55%`) or Casting Slow `2.5s` Holy Lights:**
   - `#1` logs hold **`66%–96%` Infusion uptime** and chain multiple `1.5s` Holy Lights per 15s proc. Flag Paladins who hard-cast `2.5s` Holy Lights without Infusion up OR who never convert Infusion procs into `Holy Light R7/R8` (sticking blindly to `FoL` spam during tank spikes).
4. **Rank-Selection Traps (`HL R6` / `FoL R1` Spam OR Going OOM on `HL R8`):**
   - Flag any **Holy Light Rank 6 `[sp=3472]`** (`50%` Oath penalty, `75%` SP coeff) or **Flash of Light Rank 1 `[sp=19750]`** (`0%` Oath, `0%` proc, `10%` SP coeff) casts.
   - Conversely, on `>3:00` fights (*Ala'ro*, *Council*, *Nythus*, *Wild King*, *Sonya*, *Umbrinoth*), if the Paladin runs OOM casting `100%` **Holy Light Rank 8 `[sp=10329]`** (`580` Mana) with `0` **Holy Light Rank 7 `[sp=10328]`** (`465` Mana, `100%` SP coeff, `90%` Oath), prescribe HL R7 immediately!
5. **`Light's Vigil [sp=1311595]` Misuse (`0` Casts on AoE Bosses OR `>45%` Overheal / Unpopped Vigils):**
   - Check `casts` of `[sp=1311595]` vs `hits` of `[sp=1311596]`. If `casts > triggered_casts`, the Paladin let Vigil expire without popping it with `Holy Shock` (`1,070` Mana lit on fire!). On AoE bosses (*Old Gloomlurker*, *The Wild King*, *Well of Sorrow*, *Chillhowl*, *Umbrinoth*), `0` Vigils leaves `15%–25%` of total HPS on the table; on single-target tank fights, excessive Vigil casting with `>45%` overheal destroys mana.
6. **`Revelation [sp=1323419]` Charge Wasted on `Holy Shock` Heal:**
   - If the Paladin wears `Enchant Weapon - Revelation` (`ench=8217`), check `0.01s` cast timestamps right after gaining `[sp=1323419]`. Casting `Holy Shock` heal immediately after a Revelation proc **consumes the charge while receiving `0%` bonus crit** (Forever engine quirk!). Also compare against `Insight [8216]` on `>3:00` endurance bosses.
7. **`Divine Favor [sp=20216]` Drift or Wasted on `Flash of Light`:**
   - Check `casts` of `[sp=20216]` (`2m` CD): must be `1` on `<2:05` fights, `2+` on `2:15–4:15` fights, `4` on *Umbrinoth*. Flag any `Divine Favor` spent on `Flash of Light` (except an emergency sub-`1.5s` tank save) instead of `Holy Light R8`.
8. **Mana Consumable Neglect & Late First Pop (`Major Mana Potion` + `Dark/Demonic Rune`):**
   - Check casts of `Restore Mana [sp=17531]` AND `Dark Rune [sp=27869]` / `Demonic Rune [sp=16666]`. Waiting until `<20%` Mana loses an entire second/third rotation on `3–8` minute bosses. Flag **zero runes** or **missing `Flask of Distilled Wisdom [sp=17627]`** (or mistakenly drinking `Flask of Supreme Power [sp=17628]`, which gives `0` Healing Power!).
9. **Wrong Consumables / Missing Stat Food / Biome-Mismatched Trinkets:**
   - Verify exact buff IDs: must have **`Well Fed [sp=1249927]`** (`+44` Heal) or **`[sp=1248421]`** (`+20` Int) — NOT just **`Well Fed XP Boost [sp=1243969]`**! Check for **`Lesser Mana Oil`** on weapon, a **Crit Elixir** (`Elixir of the Owl [1250940]` or budget `Elixir of the Mongoose [17538]`), plus `Greater Cleric's [1250926]` & `Greater Mageblood [1250948]` on progression.
   - Check biome trinket swaps: wearing `Second Wind` over `Royal Seal` in Haunted **Barrow Deeps** (or vice versa in Mountainous **Hyjal**) leaves free mana on the table.
10. **Talent / Enchant Non-Stacking & Unused Defensive Utility:**
    - Flag **Pursuit of Justice `2/2`** paired with **`Enchant Boots - Speed` (`ench=8737`)** (they do NOT stack — wasted boot slot!), **0/3 Conviction** (e.g., copying the broken Wowsims `35/16/0` preset!), **0% assigned Judgement uptime** (never judging `JoW`/`JoL` or letting it drop without melee refreshes), or **dying with `Divine Shield [sp=1020]` or `Lay on Hands [sp=10310]` off cooldown**!
