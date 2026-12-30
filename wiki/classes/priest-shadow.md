# Shadow Priest — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 WCL Meta:** `2026-12-30`  
> **Synced APL:** [`defaults.siml`](../apls/priest/dps/defaults.siml) | **Sibling Specs:** [Holy Priest](./priest-holy.md) · [Discipline Priest](./priest-discipline.md)  
> **Cross-References:** [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit Boss Brain](../bosses/hyjal-summit.md) · [Barrow Deeps Boss Brain](../bosses/barrow-deeps.md) · [2026-12-30 Weekly Meta](../meta/2026-12-30-weekly-meta.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

In Classic+ Forever, Shadow Priest is rebuilt from a 2004 OOM-prone Warlock debuff bot into a **self-sustaining DoT/channel DPS with mandatory party utility**. On the `2026-12-30` Top-20 leaderboards, Shadow averages **`957.2` median DPS** across Hyjal Summit (`#18` of 23 specs; ahead of Destruction Warlock `923.5` and Frost Mage `840.5`) and **`892.5` median DPS** across The Barrow Deeps (`#17`; ahead of Balance Druid `884.7`, Destruction Warlock `846.2`, and Frost Mage `705.0`), while scaling into a **`1,215+` DPS** monster on multi-DoT cleave fights (`Bandalar`, `Council of Thorns`, `Old Gloomlurker`). Every competitive raid runs at least one Shadow Priest for **`Dark Inspiration [sp=1326159]`** (`+15%` party Spirit to healer or Arcane Mage groups) plus passive **`Vampiric Embrace [sp=15286]`** party healing.

### Critical Forever Reworks vs. 2004 Vanilla & TBC (Verified in `sim/priest/`)

| Mechanic / Spell | Exact Spell ID(s) | Classic+ Forever Behavior (`wowsims/forever` Verified) | Critical Difference vs. Vanilla/TBC |
| :--- | :--- | :--- | :--- |
| **Shadowform** | `[sp=15473]` | `+10%` Shadow damage, **`-50%` Mana cost** on all Shadow spells, **`+100%` critical strike damage bonus (`200%` crits!)** on `SW:P`, `DP`, `Mind Flay`, `Mind Blast`, and `SW:D`, and `-15%` Physical damage taken. Only healing spells break form — Holy damage/utility (`Dispel Magic`, `PW:S`, `Fear Ward`, `Abolish Disease`) work inside Shadowform! | Down from `+15%` Shadow dmg, but `-50%` mana cost fixes Vanilla OOM and `200%` crits + **critting DoTs/channels** completely rewrite stat weights. |
| **DoT & Channel Crits** | `[sp=10894]`, `[sp=19280]`, `[sp=18807]` | **`Shadow Word: Pain`**, **`Devouring Plague`**, and **`Mind Flay`** periodic ticks **all critically strike** and inherit Shadowform's `200%` crit multiplier (`15–24%` tick crit in `#1` logs). | Massive upgrade over 2004/TBC where Shadow DoTs/Flay could not crit. |
| **Shadow Word: Death** | Rank 4 `[sp=1309636]` (base `[sp=1309595]`) | Baseline Priest spell: instant, `18s` CD (`15s` w/ 5pc T1 `[sp=1301706]`), `340` base mana (`170` in Shadowform), `458` avg base + `42.9%` SP coeff. If it does not kill the target, deals **`30%` of your Max HP** in Shadow backlash (reduced by Shadow Resistance; healed by `Vampiric Embrace`). | New to Classic; backlash scales off **Max HP** (not damage dealt!), so high-Stamina buffs increase self-damage. |
| **Devouring Plague** | Rank 6 `[sp=19280]` (base `[sp=2944]`) | **Baseline for ALL races** (no longer Undead-only!). `24s` duration (`8` ticks × `3s`), **`24s` cooldown**, `985` base mana (`106`/tick + `10%` SP/tick = `80%` SP total), heals caster for `100%` of damage dealt. Carries `SpellFlagFullResistanceTicks` (full Spell Pierce bonus!). | Previously 3-min Undead-only CD. Now a core rotational DoT every `24s`. |
| **Devouring Contagion** | `[sp=1309950]` (`2/2`) | Reduces `Devouring Plague` mana cost by `-50%` (`-25%` per rank). When a target dies with your `DP` active, it **jumps to `2` nearby enemies within `10 yds`** for the remaining duration. | Brand-new Forever talent; enables cleave chain-reactions on add waves. |
| **Improved Mind Flay** | `[sp=1225139]` (`2/2`) | Each tick of `Mind Flay` deals **`+20%` multiplicative** damage over the prior tick (`mind_flay.go`: `Tick 1 = 1.00×`, `Tick 2 = 1.20×`, **`Tick 3 = 1.44×`**; total `3.64×` over 3s vs. `2.20×` if clipped at 2 ticks!). | Clipping tick 3 loses **`39.6%` of the entire channel's damage** AND prevents `Dark Inspiration` refresh! |
| **Dark Inspiration** | Talent `[sp=1326159]` (`5/5`) · Buff `[sp=1326168]` | `Mind Blast` hits and **fully channeled `Mind Flay`** (specifically tick 3 where `RemainingTicks() == 0` in `talents_shadow.go`) grant you and your **party `+15%` Spirit for `10s`** (players only, not pets). | Brand-new Forever party buff; guarantees Shadow's raid slot in healer/caster groups. |
| **Shadow Weaving** | Talent `[sp=15257]` (`3/3`) · Debuff `[sp=15258]` | `100%` proc chance at `3/3` on any landed Shadow spell (can proc from procs). Stacks to `5` (`+3%` per stack = **`+15%` Shadow damage** for `15s`) — **PERSONAL ONLY** (`A_MOD_SCHOOL_MASK_DAMAGE_FROM_CASTER`). | No longer buffs Warlocks! 3-point talent instead of 5; purely personal DPS. |
| **Vampiric Embrace** | Cast `[sp=15286]` · Heal `[sp=15290]` | `30s` duration, `30s` CD, `40` mana (`20` in Shadowform). Heals party for `10%` of all Shadow spell damage (including racials/item procs, excluding Shadow wands) and **heals the Priest for `20%` (`+100%` self-heal bonus)**. Enemy death while afflicted **guarantees `Spirit Tap [sp=15271]`** (`+100%` Spirit, `50%` in-combat regen for `15s`) if talented — no killing blow needed! | Reworked from 1-min 20% debuff to 30s CD/duration + reliable raid `Spirit Tap` activator. |
| **Early Demise** | `[sp=1310076]` (`2/2`) | Increases `Shadow Word: Death` crit chance by **`+30%`** (`+15%`/pt) against targets at or below **`20%` HP** (evaluated per-target on each cast). | Brand-new Forever execute talent; skipped by Wowhead/Sim, favored by `#1` parses. |
| **Twin Disciplines** | `[sp=1225132]` (`5/5`) | Increases instant-cast AND periodic damage/healing by **`+5%`**. Bitmask verified to buff **`SW:P`, `Devouring Plague`, `SW:Death`, AND `Mind Flay`** (every Shadow spell except `Mind Blast`!). | Mandatory 5/5 in Tier 1 Discipline for every Shadow build. |
| **Inner Focus** | `[sp=14751]` (`1/1`) | Off-GCD, `3m` CD: `-100%` mana cost and **`+25%` crit** on next spell. **DBC Bitmask Trap:** `+25%` crit applies ONLY to **`Mind Flay [sp=18807]`** (all 3 ticks!) and **`Mind Blast [sp=10947]`** — **NOT** `Devouring Plague [sp=19280]`, `SW:P [sp=10894]`, or `SW:Death [sp=1309636]` (those only get `-100%` mana)! | Huge Forever trap: combo `Inner Focus` with **`Mind Flay`** (3 ramped crittable ticks!), NEVER `DP` or `SW:D`. |
| **Silent Resolve** | `[sp=14523]` (`3/3`) | Reduces spell threat by **`-30%`** (`-10%`/pt) AND reduces Stun/Fear/Silence durations on you by **`-15%`**. | Buffed from `-20%` (5 pts) to `-30%` (3 pts) + CC duration reduction. |
| **Mental Strength** | `[sp=18551]` (`5/5`) | Increases total **Intellect by `+15%`** (`+3%`/pt) instead of max Mana. | Scales Spell Crit (`59.2 Int = 1% Crit`) + Max Mana, making extra Disc points actual DPS! |
| **Meditation** | `[sp=14521]` (`3/3`) | Allows **`50%`** of Spirit mana regeneration to continue while casting (up from `15%` in Vanilla!). | Massive buff; synergizes with `Dark Inspiration` (`+15%` Spirit) and `Prayer of Spirit`. |
| **Twilight Focus** | `[sp=14913]` (`3/3`, Holy T1) | **`70%` spell pushback resistance** on **ALL spells** (Shadow and Holy, including `Mind Flay` and `Mind Blast`!). | Replaces Healing Focus; why `14/3/34` & `15/3/33` invest 3 points in Holy. |

### Core Shadow Spell Coefficients & Ranks (Level 60, `spells_auto_gen.go`)

| Spell (Max Rank) | Spell ID | Cast / CD | Base Mana (In Shadowform) | Base Damage | SP Coeff | Resist / Spell Pierce Category (`EV-0142`) |
| :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| **Shadow Word: Pain** (R8) | `[sp=10894]` | Instant / `0s` | `470` (`235`) | `127`/tick × `8` ticks (`24s` w/ Imp SW:P) = `1,016` | `20%`/tick (`160%` total!) | **Category 3 (`1/10th` resist):** **Zero** negative-resist Spell Pierce bonus. |
| **Mind Flay** (R6) | `[sp=18807]` | `3.0s` ch. (`20 yd` base, `24 yd` w/ Reach) | `205` (`102.5`) | `130`/tick × `3` (`1.0× / 1.2× / 1.44×` = `473.2` w/ Imp MF) | `16.7%`/tick (`60.8%` effective w/ ramp) | **Category 1 (`SpellFlagFullResistanceTicks`):** Full negative-resist Spell Pierce bonus on every tick! |
| **Mind Blast** (R9) | `[sp=10947]` | `1.5s` / `6.0s` (`4/5` Imp MB) | `350` (`175`) | `~501` avg (`485` + `2.6`/lvl) | `42.9%` | **Category 2 (Full resist):** Full negative-resist Spell Pierce bonus; high threat. |
| **Devouring Plague** (R6) | `[sp=19280]` | Instant / `24s` | `985` (heavily cut by Shadowform + Contagion) | `106`/tick × `8` ticks (`24s`) = `848` | `10%`/tick (`80%` total) | **Category 2 (`SpellFlagFullResistanceTicks`):** Full negative-resist Spell Pierce bonus on every tick! |
| **Shadow Word: Death** (R4) | `[sp=1309636]` | Instant / `18s` (`15s` w/ 5pc T1) | `340` (`170`) | `~458` avg (`448` + `2.5`/lvl) | `42.9%` | **Category 1 (Full resist):** Full negative-resist Spell Pierce bonus; `30%` Max HP backlash. |

### Racial Breakdown (Sim `TestShadowPriest.results` Full-Buffs ST & Multi-Target)

- **Undead (`1,023.5` Long ST / `1,017.7` Short ST / `1,420.5` Multi — Sim `#1` ST):** **`Touch of the Grave [sp=1260201]`** (`30%` proc, `15s` ICD, drains up to `4%` max HP as Shadow damage — **triggers `Vampiric Embrace`!**) + **`Dark Sacrifice [sp=1277324]`** (`10m` CD, trades HP for Mana + Spirit over `15s` — huge on `Umbrinoth`/`Sonya`) + `Will of the Forsaken [sp=7744]`.
- **Human (`1,017.5` Long ST / `1,425.3` Multi — Sim `#1` Multi-Target):** **`Ruthless [sp=20597]`** (`+1%` Spell Crit — scales `200%` crits on multi-DoT SW:P!) + `The Human Spirit [sp=20598]` (`+10%` Spirit).
- **Gnome (`1,016.2` Long ST / `1,418.0` Multi):** **`Eureka! [sp=1259823]`** (`+10%` damage + reduced mana cost for `8s`) + `Expansive Mind [sp=20591]` + `Contingency Plan [sp=1277462]` (usable in Shadowform!).
- **Night Elf (`1,015.5` Long ST / `1,016.7` Short ST / `1,420.8` Multi — Used by `#1` Wild King):** **`Elune's Light [sp=1259799]`** (`+10%` Spell Crit for `15s` — insane burst alignment!) + `Starshards [sp=10797]` (`6s` Arcane channel, `30s` CD, benefits from Spell Pierce) + `Shadowmeld [sp=20580]` (in-combat aggro drop!).
- **Dwarf (`1,012.8` Long ST / `1,419.3` Multi):** **`Artisan's Precision [sp=1259719]`** (`+1%` Spell Hit) + **`Big Game Hunter [sp=1259721]`** (`+5%` vs. Beasts: `Stormwraith`, `Khalith`, `Chillhowl`!) + `Stoneform [sp=20594]`.
- **Troll (`1,010.2` Long ST / `1,419.0` Multi):** `Berserking [sp=20554]` (`+10%` cast speed `15s` — watch Mind Blast cycle drift!) + `Beast Slaying [sp=20557]` (`+5%` vs. Beasts) + `Shadowguard [sp=19312]` (pre-pull free Shadow procs on raid AoE).

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

> **Key Discrepancy — `Silence 1/1` vs. `Early Demise` vs. Dropping `Twilight Focus 3/3`:**  
> Both the Wowhead Raid Guide and Wowsims [`defaults.siml`](../apls/priest/dps/defaults.siml) prescribe **`14/3/34`** (`00530200103-3-50042201251312051`) with **`Silence 1/1`** and **`0/2 Early Demise`**, explicitly dismissing `Early Demise` as "negligible." Live Top-20 logs (`2026-12-30`) **partially overturn this**: while **`14/3/34`** is the clear plurality (`162/260 = 62.3%` in Hyjal, `117/180 = 65.0%` in Barrow), top `#1` parsers either **swap `Silence 1/1` → `Early Demise 1/2`** inside `14/3/34` (`Jake Pr`, `#1` Wild King), shift that point into **`Mental Strength 3/5`** as **`15/3/33`** (`45/260 = 17.3%` Hyjal, `26/180 = 14.4%` Barrow), or **drop `Twilight Focus 3/3` entirely** on low-pushback fights to run **`16/0/35`** (`Mental Strength 5/5` + `Early Demise 2/2`, **`Jroo Xd` `#1` Bandalar, `#1` Sylvestris, `#1` Sayaad**; `Era One` `#1` Kathris) and **`14/0/37`** (`Spirit Tap 4/5` for nonstop multi-DoT mana on **`#1` Council of Thorns**)!

### Talent Distribution Comparison (Guide vs. Sim vs. Live Top-20)

| Build Split | Wowhead / Sim | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Exact Key Talent Differences | Best Use Case |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **`14/3/34`** | **Guide & Sim Default** (`00530200103-3-50042201251312051`) | **`162/260 (62.3%)`** | **`117/180 (65.0%)`** | **Disc (14):** `Twin Disc 5/5`, `Silent Resolve 3/3`, `Mental Strength 2/5`, `Inner Focus 1/1`, `Meditation 3/3`. **Holy (3):** `Twilight Focus 3/3`. **Shadow (34):** `Shadow Focus 5/5`, `Imp MB 4/5`, `Imp SW:P 2/2`, `Shadow Reach 2/2`, `Mind Flay 1/1`, `Imp MF 2/2`, `Dark Insp 5/5`, `VE 1/1`, `Shadow Weaving 3/3`, `Dev Contagion 2/2`, `Darkness 5/5`, `Shadowform 1/1` + **1 flex pt** (`Early Demise 1/2` in `#1` logs OR `Silence 1/1` in Guide/Sim). | **Default all-rounder** for progression & raid-damage bosses (pushback protection on `Mind Flay`!). |
| **`15/3/33`** | Not listed | **`45/260 (17.3%)`** | **`26/180 (14.4%)`** | Drops `Silence 1/1` (`34 → 33` Shadow) → puts point into **`Mental Strength 3/5`** (`+9%` Int vs. `+6%`). | **Pure raid-ST upgrade** over Guide `14/3/34` when neither `Silence` nor `Early Demise` is desired; `#1` on `Gharalis`, `Del'lynar`, `Sonya`. |
| **`16/0/35`** | Not listed | **`16/260 (6.2%)`** | **`13/180 (7.2%)`** | Drops `Twilight Focus 3/3`, `Silence 1/1`, and `Silent Resolve 3/3 → 2/3` to take **`Mental Strength 5/5` (`+15%` Int)** + **`Early Demise 2/2` (`+30%` SW:D execute crit)**. | **Speedrun / parse-ceiling build** (`Jroo Xd` `#1` Bandalar `1,217.4`, `#1` Sylvestris `1,004.9`, `#1` Sayaad `1,005.9`; `Era One` `#1` Kathris `1,006.8`) when healers/positioning prevent pushback. |
| **`13/3/35`** | Not listed | `8/260 (3.1%)` | **`12/180 (6.7%)`** | Drops `Mental Strength 2/5 → 1/5` to fit `Early Demise 2/2` while keeping `Twilight Focus 3/3` + `Silent Resolve 3/3`. | Safe execute-heavy variant for Barrow Deeps (`Umbrinoth` 3/20, `Well of Sorrow` 2/20). |
| **`14/0/37`** | Not listed | `4/260 (1.5%)` (`#1` Council!) | `1/180 (0.6%)` | Drops `Twilight Focus 3/3`, `Silent Resolve 3/3`, `Silence 1/1` → keeps `Mental Strength 5/5` (`14` Disc) + takes **`Spirit Tap 4/5`** (`37` Shadow). | **Heavy add-death multi-DoT cleave (`Council of Thorns` `#1` `1,218.6` DPS, `Ala'ro`)** where dying adds proc `Spirit Tap` (`8.2%` uptime on `#1` Council!). |
| **`17/0/34`** | Not listed | `1/260` (`Kathris`) | `1/180` (`#1` Umbrinoth!) | Drops `Twilight Focus 3/3` → maxes **`Mental Strength 5/5` + `Silent Resolve 3/3` + `Meditation 3/3` + `Inner Focus 1/1` + `Twin Disc 5/5`** (`17` Disc) + `Early Demise 1/2` (`34` Shadow). | **Marathon mana/threat endurance** (`Jroo Xd` `#1` `Umbrinoth` `1,034.2` DPS across `7:59`!). |
| **`13/0/38`** | Wowhead Dungeon (`00530200003--40542201251312051`) | `3/260 (1.2%)` | `2/180 (1.1%)` | `Shadow Focus 4/5`, **`Spirit Tap 5/5`**, drops `Inner Focus 1/1` & `Twilight Focus 3/3`. | 5-man dungeons & trash-farming; **never drop `Shadow Focus 5/5` in raids** unless Hit-capped (`17%` total). |

### Mandatory Talent Rules (Never Break These!)
1. **`Improved Mind Blast [sp=15273]` MUST be `4/5` (NEVER `5/5`!):** `4/5` gives a `6.0s` cooldown = **exactly `4 GCDs` (`2× full Mind Flay`)** between casts. `5/5` (`5.5s` CD) cannot fit cleanly into `1.5s` GCDs without either idling `1.0s`, delaying `Mind Blast` by `0.5s` (zero gain over `4/5`), or clipping `Mind Flay` tick 3 (`-39.6%` channel damage!).
2. **`Shadow Focus [sp=15260]` `5/5` (`+5%` Shadow Hit):** Drops boss hit cap from `17%` to `12%` (`120` Hit Rating; `110` for Dwarf).
3. **`Twin Disciplines 5/5`, `Improved Mind Flay 2/2`, `Dark Inspiration 5/5`, `Shadow Weaving 3/3`, `Devouring Contagion 2/2`, `Darkness 5/5`, `Shadowform 1/1`:** 100% locked across every viable Shadow Priest build.

---

## 3. Rotation, Cooldowns & Translated Sim APL

Full machine-readable rotation synced from `wowsims/forever`: [`wiki/apls/priest/dps/defaults.siml`](../apls/priest/dps/defaults.siml).

### Pre-Pull & Opener Sequence
1. **`-120s` (Elemental bosses only — `Ancient of Decay`, `Old Gloomlurker`, `Well of Sorrow`):** Pre-pot **`Potion of Elemental Purging [item=250954]`** (`[sp=1252558]`, **`+105` SP vs. Elementals for `5 min`**!) so the `2m` potion CD resets before pull!
2. **`-60s`:** Verify **`Shadowform [sp=15473]`** and **`Inner Fire [sp=10952]`** active, plus `Wizard Oil` applied.
3. **`-3s`:** Party-coordinate **`Headmaster's Charge [item=13937]`** (`+20` Int party buff for `15m`; note: swapping off your own staff cancels your self-copy, so coordinate with a healer/support holding it or keep it on a party buffer). **Trolls:** cast **`Shadowguard [sp=19312]`**. Optional: cast **`Fade [sp=586]`** right before pull on threat-sensitive pulls.
4. **`-1.5s`:** Pre-cast **`Mind Blast [sp=10947]`** so it lands at `0.0s` (instant `Dark Inspiration` + `Shadow Weaving` stack 1).
5. **Opener GCDs (`0.0s → 6.0s`):**
   - Pop **`Major Spellblasting Potion [item=250937]`** (`+47` SP `30s`) + **`Eye of the Beast [item=13968]`** (`+7%` Spell Hit `20s` — prevents opener `DP`/`SW:P` misses!).
   - **`0.0s`:** **`Shadow Word: Pain [sp=10894]`** (stack 2 SW).
   - **`1.5s`:** **`Devouring Plague [sp=19280]`** (stack 3 SW — high mana + `24s` CD, benefits from `Eye of the Beast` hit!).
   - **`3.0s`:** **`Shadow Word: Death [sp=1309636]`** (stack 4 SW — or hold until after `VE` if tank threat is tight).
   - **`4.5s`:** **`Vampiric Embrace [sp=15286]`** (if party healing or `Spirit Tap` add procs are needed; skipped on zero-damage pure-parse fights like `Bandalar`!) OR start `Mind Flay` if skipping `VE`.
   - **`6.0s`:** **`Mind Blast [sp=10947]`** (stack 5 `Shadow Weaving`!).
   - **`7.5s` (Post-`Mind Blast` window):** Pop **`Weakness Analyzer [item=272438]`** (`Analyzing Weaknesses [sp=1291101]`, `+5%` crit until next non-periodic crit!) + **`Inner Focus [sp=14751]`** → **`Mind Flay [sp=18807]`** (full 3 ticks!).

### Single-Target Priority (Translated from `defaults.siml`)

| Priority | Action | Exact Trigger / Mechanics Condition |
| :---: | :--- | :--- |
| **1** | **Off-GCD Cooldowns & Potions** | See Cooldown Alignment below (`Eureka!`, `Elune's Light`, `Dark Sacrifice`, `Weakness Analyzer`, `Eye of the Beast`, `Major Spellblasting Potion` / `Potion of Elemental Purging` / `Major Mana Potion`). |
| **2** | **`Shadow Word: Pain [sp=10894]`** | Cast immediately when **inactive** (`max_overlap = 0ms` — **NEVER clip the final tick**!). |
| **3** | **`Devouring Plague [sp=19280]`** | Cast immediately when **inactive** and off `24s` CD (only cast if target lives `≥ 15s` or will die near `≤ 10 yd` adds for `Devouring Contagion` jump!). |
| **4** | **`Mind Blast [sp=10947]`** | Cast on `6.0s` CD (`4/5` Imp MB). Keeps `Dark Inspiration` (`10s`) at `100%` uptime. |
| **5** | **`Shadow Word: Death [sp=1309636]`** | Cast on `18s` CD (`15s` w/ 5pc T1). **Safety rule:** Check HP before pressing during raid AoE (`30%` Max HP backlash!). |
| **6** | **`Vampiric Embrace [sp=15286]`** | Cast on `30s` CD when party healing is needed OR on dying adds when running `Spirit Tap` (`defaults.siml` leaves it commented out for pure personal ST DPS; `#1` Bandalar cast `0×`, `#1` Wild King cast `3×`). |
| **7** | **`Starshards [sp=10797]`** *(Night Elf only)* | Cast ONLY when `expected_dpet > Mind Flay expected_dpet` AND `Mind Blast time_to_ready ≥ 4s` (do not delay Mind Blast!). |
| **8** | **`Inner Focus [sp=14751]` → `Mind Flay [sp=18807]`** | `strict_sequence(cast inner_focus, cast mind_flay)` — gives **`+25%` crit + `0` mana across ALL 3 ramped ticks** (`1.0× / 1.2× / 1.44×`)! *(Never spend on `DP`, `SW:P`, or `SW:D` — none of them get the `+25%` crit!)* |
| **9** | **`Mind Flay [sp=18807]` (Full 3 Ticks)** | **NEVER clip early (`channel mind_flay until $MF3`)!** Tick 3 is `1.44×` base damage and refreshes `Dark Inspiration`. Even if `Mind Blast` comes off CD during tick 2, finish tick 3 first! |

### 2–5 Target Cleave & AoE / Trash Priority
Shadow Priest has **no Shadow AoE spell** — multi-target damage is driven by **zero-overlap `SW:P` multi-DoTing**, **`Devouring Contagion` chain-jumps**, and **Engineering explosives / AoE trinkets**:
1. **Multi-DoT `Shadow Word: Pain [sp=10894]`** up to **`5` targets** (`multidot(shadow_word_pain, max_dots=5, max_overlap=0ms)`) on anything living `≥ 9–12s`. Look at Jroo Xd's `#1` **Council of Thorns (`1,218.6` DPS)**: **`50` `SW:P` casts (`16.3` CPM)** = **`61.5%` of total damage (`749.8` DPS!)**, and `#1` **Bandalar (`1,217.4` DPS)**: **`19` `SW:P` casts (`10.1` CPM)** = **`43.5%` (`529.6` DPS!)**.
2. **`Devouring Contagion [sp=1309950]` Sniping:** Put `Devouring Plague` on a **low-HP add** standing within `10 yds` of 2 other enemies — when it dies, `DP` **splits into 2 full-power copies** for its remaining duration (free double-DP DPS!).
3. **Engineering Explosives & AoE Trinkets:** **`Goblin Sapper Charge [item=10646]`** (`[sp=13241]`, `41.5` DPS on `#1` Bandalar, `24.0` DPS on `#1` Council) + **`Dense Dynamite [item=18641]`** (`[sp=23063]`, `1.5s` cast **while moving**, `32.8–35.5` DPS on `#1` logs; non-Engineers use **`SAF-T Clever Dynamite [item=260814]`**) + **`Chained Essence of Eranikus [item=10455]`** (`Cloud of Chained Essence [sp=1300240]` = **`47.2` DPS** on `#1` Council!).
4. **`Vampiric Embrace` + `Spirit Tap` Fuel:** On `Council` / `Ala'ro` / trash, tag dying adds with `VE` (or land `SW:D` killing blows) for `15s` of `+100%` Spirit + `50%` regen (`8.17%` uptime on `#1` Council).

### Major Cooldown, Trinket & Potion Alignment
- **`Weakness Analyzer [item=272438]` (`Analyzing Weaknesses [sp=1291101]`, `6m` CD):** Grants `+5%` ALL crit for `20s` **OR until you deal a non-periodic crit** (`Mind Blast`, `SW:D`, explosives). **Pro Trick:** Pop it immediately **after** `Mind Blast` + `SW:D` when entering a `SW:P` / `DP` / `2× Mind Flay` periodic window — periodic crits do NOT consume the charge! On `#1` Wild King, Jake Pr got the **full `20.0s` (`10.21%` uptime)** vs. burning it in `4.8s` (`4.27%`) on Bandalar!
- **`Eye of the Beast [item=13968]` (`[sp=1287840]`, `5m` CD):** `+7%` Spell Hit for `20s` (`20s` shared on-use trinket CD). Pop at `0:00` before `SW:P`/`DP` to eliminate opener misses.
- **Racial Burst (`Elune's Light [sp=1259799]`, `Eureka! [sp=1259823]`):** Per `defaults.siml`, ONLY pop when `GCD` is ready and BOTH `SW:P` and `DP` have `≥ 8–10s` remaining (or `DP` CD `≥ 8s`) so you spend the entire burst window on `Mind Blast` + `SW:D` + ramped `Mind Flay` without wasting burst GCDs refreshing DoTs!
- **Potion Timing (`2m` CD):**
  - **Elemental Bosses:** Pre-pot **`Potion of Elemental Purging [item=250954]`** (`+105` SP for `5m`!) at `-120s`, then pop **`Major Spellblasting Potion [item=250937]`** (`+47` SP `30s`) on pull (both buffs stack!!). Refresh `Purging` if fight > `5m`.
  - **Non-Elemental Bosses:** **`Major Spellblasting Potion [item=250937]`** on pull (`0:00`) and again at `2:05` on `≥ 2:30` fights (`Ala'ro`, `Council`, `Nythus`, `Wild King`, `Sonya`, `Umbrinoth`). Only substitute **`Major Mana Potion [item=13444]`** (`Restore Mana [sp=17531]`) if `< 25%` mana ST (`< 50%` multi-target) after burning **`Demonic/Dark Rune [item=12662]/[item=20520]`** (`2m` CD, shared with Healthstones) — and for Undead, **`Dark Sacrifice [sp=1277324]`** below `2,000` mana.

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Exact Caps, Rating Conversions & Sim EP Weights (`presets.ts` & `sim/core/`)

In Classic+ Forever, secondary ratings convert globally at **`10 Hit Rating = 1% Hit`**, **`14 Crit Rating = 1% Crit`**, and **`10 Haste Rating = 1% Haste`**, while **`59.2 Intellect = 1% Spell Crit`** (`+15` Mana per Int).

> **CRITICAL DISCREPANCY — Spell Piercing & Haste (Wowhead vs. Wowsims Forever Engine):**
> 1. **Spell Piercing is Shadow's `#1` point-for-point stat (`2.49 EP`!), NOT #4:** Wowhead downplays Spell Pierce as inferior to Hit and Crit. In `wowsims/forever` (`sim/core/spell_resistances.go`), negative resistance (`R / (|R| + 499)` at Level 60) activates once you hold **`≥ 6 Spell Piercing`** above target resistance (`-6/505 = -1.19%` crosses the `1%` threshold; `≤ 5` does **ZERO** against `0`-resist bosses!). Because **`Mind Flay`**, **`Devouring Plague`** (both `SpellFlagFullResistanceTicks`!), **`Mind Blast`**, and **`SW:Death`** all roll bonus `+10%/20%/30%` negative-resist damage, `presets.ts` measures **`Spell Piercing = 2.49 EP`** — **`2.5×` Spell Power!**
> 2. **Spell Haste has NEGATIVE EP (`-0.09`) on Shadow Priest!** Haste shrinks `Mind Flay`'s `3.0s` channel and `Mind Blast`'s `1.5s` cast without reducing `Mind Blast`'s fixed `6.0s` cooldown or `SW:P`/`DP`'s `3.0s` tick period. Finishing `2× Mind Flay` slightly early (e.g., `5.8s < 6.0s`) forces an awkward 3rd channel that delays `Mind Blast` or clips tick 3 (`1.44×`), losing DPS! **Never gem/gear/buff for Haste.**

| Stat | Exact Forever Cap / Threshold | Sim EP (`presets.ts`, Pre-Raid BiS) | Audit / Gearing Rule |
| :--- | :--- | :---: | :--- |
| **Spell Piercing** | **Minimum `6` rating** (`≥ 6` above boss Shadow Resist; `5` = `0%` gain!) | **`2.49`** | **Highest value stat once `≥ 6`!** Never stop at `3–5` Pierce; aim for `15–22+` in Phase 1 BiS (`Neck 3 + Helm 3 + Back 5 + Chest 5 + Wrist 3 + Ring 3 = 22`). |
| **Spell Hit Rating** | **`17%` vs. Level 63 bosses** (`5%` `Shadow Focus` → **`12%` / `120` rating** needed; **`11%` / `110` Dwarf**; `4%` dungeons) | **`1.20`** *(12.0 per 1%)* | Unreachable naturally in Phase 1 (~`8–10%` gear); missing `DP` (`24s` CD) or `Mind Blast` is catastrophic — why `Eye of the Beast` (`+7%` Hit) dominates Barrow Deeps! |
| **Spell Power / Shadow Damage** | Uncapped | **`1.00`** | Universal bread-and-butter scaling across all 5 Shadow spells (`160%` coeff on `SW:P`, `80%` on `DP`). |
| **Spell Crit Rating** | Uncapped (`14` rating = `1%` Crit) | **`0.99`** *(13.9 per 1%)* | Elite scaling thanks to `Shadowform`'s **`200%` crit damage** on **ALL** Shadow spells including DoT/Flay ticks. |
| **Intellect** | Uncapped (`59.2` Int = `1%` Crit, `+15` Mana) | **`0.26`** | Scales further with `Mental Strength` (`+6%` to `+15%`) + `Blessing of Kings` (`+10%`). |
| **MP5 / Spirit** | Sustain only (`Spirit/4 + 12.5` per `2s`, `50%` while casting w/ `Meditation`) | **`0.01`** | Never sacrifice Spell Pierce/Hit/SP/Crit for Spirit; `Meditation` + `Dark Inspiration` + `Shadowform` (`-50%` cost) cover ST mana. |
| **Spell Haste Rating** | **AVOID** | **`-0.09`** | Actively desyncs the `6.0s` (`4/5 Imp MB`) `Mind Blast` + `2× Mind Flay` cadence! |

### Phase 1 Raid BiS vs. Sim Discrepancies & Set Bonuses

> **Gear Discrepancy (Wowhead BiS vs. Wowsims `defaults.siml` vs. Live `#1` Logs):**  
> - **Chest & Bracers (Spell Pierce Stacking):** Wowhead recommends `Robe of Withered Boughs [item=278236]` (`+30` SP, `+20` Hit) + `Moonwake Bands [item=278210]` (`+15` SP, `+10` Hit). **Wowsims `defaults.siml`** overrides BOTH for **`Vest of Unshackled Beasts [item=278541]`** (`+30` SP, **`+5` Spell Pierce**, `+21` SP vs. Humanoids) + **`Bracers of the Unmade King [item=280208]`** (`+18` SP, **`+3` Spell Pierce**) to maximize `2.49 EP` Spell Piercing!  
> - **Tier 1 `Raiments of Conviction` (`item-set=2105`) & Tier 0.5 `Vestments of the Virtuous` (`item-set=1675`):** Live `#1` (`Jroo Xd` on Bandalar & Council) ran **2pc T1 (`Crown` + `Garb of Conviction`, `+1%` Spell Hit `[sp=1300955]`)** + **4pc T0.5 Virtuous** (`2pc` Resistances, `3pc` MP5, **`4pc` `5%` chance on cast to restore `200` mana `[sp=450576]`** — immense on 50-cast multi-DoT Council!).
> - **Full T1 Shadow Bonuses (`Raiments of Conviction`):** **2pc:** `+1%` Spell Hit `[sp=1300955]` · **3pc:** `+10s` `Shackle Undead` · **4pc:** `+14` SP `[sp=1335846]` + **`+21` SP vs. Undead `[sp=1301087]`** (`+35` total on `Gharalis`/`Kathris`!) · **5pc:** **`-3s` `Shadow Word: Death` CD** (`18s → 15s`, `[sp=1301706]`).

| Slot | Phase 1 Raid BiS (`Wowhead` / `defaults.siml`) | Pre-Raid BiS (`pre_raid.gear.siml`) | Key Swap / Note |
| :--- | :--- | :--- | :--- |
| **Head** | **Crown of the Hollow Queen** `[item=278615]` (`29` SP, `10` Hit, **`3` Pierce**) | Spellweaver's Turban `[item=22267]` | **Crown of Conviction** `[item=280924]` (`28` SP, `13` Hit) enables 2pc T1 (`+1%` Hit)! |
| **Neck** | **Shockseed Amulet** `[item=278546]` (`15` SP, `14` Crit, **`3` Pierce**) | Nacreous Shell Necklace `[item=22403]` | **King's Covenant** `[item=278495]` (`27` SP, `11` Hit) ties when below Hit cap. |
| **Shoulders** | **Deepburn Mantle** `[item=278946]` (`26` SP, `15` Hit, `14` Crit) | Virtuous Epaulets `[item=226955]` | `Dreamless Sky Epaulets [item=278441]` / T1 `Mantle [item=280923]` for 4pc vs. Undead. |
| **Back** | **Decayer's Drape** `[item=278270]` (`16` SP, `10` Hit, **`5` Pierce**) | Arcanoweave Cloak `[item=272411]` (`75` Reals) | `Astral Veil [item=278539]` if Spell Pierce `< 6` total. |
| **Chest** | **Vest of Unshackled Beasts** `[item=278541]` *(Sim BiS: `30` SP, `5` Pierce, `+21` vs. Hum)* / **Robe of Withered Boughs** `[item=278236]` *(Wowhead: `30` SP, `20` Hit)* | Robe of Winter Night `[item=14136]` / Alanna's Embrace `[item=13314]` | **Garb of Conviction** `[item=280919]` (`24` SP, `19` Hit) pairs with Crown for 2pc T1. |
| **Wrist** | **Bracers of the Unmade King** `[item=280208]` *(Sim BiS: `18` SP, `3` Pierce)* / **Moonwake Bands** `[item=278210]` *(Wowhead: `15` SP, `10` Hit)* | Tearfall Bracers `[item=13409]` *of Shadow Wrath* / Virtuous Wraps `[item=226953]` | `Bracers of the Unmade King` drops from Wild King (`+3` Pierce!). |
| **Hands** | **Gloves of Distant Self** `[item=278971]` (`25` SP, `21` Crit) | Gloves of Spell Mastery `[item=14146]` / Felcloth Gloves `[item=18407]` | `Mirewoven Mitts [item=278413]` strong raid runner-up. |
| **Waist** | **Belt of the Archmage** `[item=18405]` (`20` SP, `14` Crit — Tailoring BoP) | Belt of the Archmage `[item=18405]` / Ban'thok Sash `[item=11662]` | `Cincture of Possession [item=278428]` (`15` SP, `5` Pierce) close 2nd; `Webwoven Sash [item=278659]` vs. Beasts. |
| **Legs** | **Leggings of Overwhelming Power** `[item=279495]` (`54` Shadow SP, `10` Hit, ilvl 75!) | Master's Leggings `[item=10252]` *of Shadow Wrath* / Leggings of Torment `[item=22342]` | Chase drop from `Well of Sorrow` (Barrow Deeps); `Dreadspun Legwraps [item=278934]` adds Shadow Res for `SW:D`. |
| **Feet** | **Shriekstep Slippers** `[item=278463]` (`36` Shadow SP, `13` Hit) | Master's Boots `[item=10247]` *of Shadow Wrath* / Virtuous Slippers `[item=226959]` | `Treads of Conviction [item=280921]` for T1 set bonuses. |
| **Rings** | **Signet of Darkhallow** `[item=278981]` (`16` SP, `12` Hit, `3` Pierce) + **Warden's Signet of Brilliance** `[item=275982]` (`18` SP, `14` Crit, Watchers Exalted) | Don Rodrigo's Band `[item=21563]` (`5` Pierce!) + Songstone `[item=12543]` / Eye of Orgrimmar `[item=12545]` | **Band of the Bound Wyrm** `[item=278395]` shines on Demon bosses (`Torment of the Sayaad`, `Umbrinoth`). |
| **Weapon (2H)** | **Soulrip Staff** `[item=278229]` (`98` SP, `28` Crit, Shadow+Mana proc **`3×` vs. Undead!**) | **Key to the Kingdom** `[item=228166]` (`98` SP, `14` Crit, **`5` Pierce!**) / Headmaster's Charge `[item=13937]` | **2H Staves beat 1H+OH** because of **`+65` SP `Spellblasting` enchant**! `Key to the Kingdom` was used by ALL 3 `#1` deep dives! (`1H` alt: `Dream's Divide [item=279513]` / `Astralthorn Dagger [item=278454]` vs. Elementals + `Ancient Cornerstone Grimoire [item=17067]`). |
| **Wand** | **Wand of Forgotten Wails** `[item=278226]` (`14` SP, `7` Int) | Skul's Ghastly Touch `[item=13396]` | **Sorrow's Reflection** `[item=278667]` (`8` SP, `7` Crit) used by `#1` Bandalar/Council. |

### Live Top-20 Trinket Adoption Table (`2026-12-30` — Hyjal `n=260` vs. Barrow Deeps `n=180`)

> **TRINKET DISCREPANCY (Guide & Sim vs. Live Top-20):**  
> Wowhead & `defaults.siml` pair **`Weakness Analyzer [item=272438]`** + **`Prism of Duality [item=278304]`**. In live Top-20 logs, **`Prism of Duality` is only `3.8%` in Hyjal and `5.0%` in Barrow** (rare drop off Anara Chillwind, though it already took `#1` on Elf bosses `Ala'ro` & `Stillwind`!). Instead, live meta is governed by **ZONE BIOME & MOB-TYPE SWAPS**:
> - **Hyjal Summit = `Forest/Grassland` Biome (`areaType=1`):** **`Cleansed Vilebranch Icon [item=270276]` (A)** / **`Jewel of the Guard Captain [item=270225]` (H)** jump from `+8` SP to **`+24` SP + `7` Crit (`0.5%`)**, achieving **`74.6%` combined adoption (`194/260`)**! Even **`Rune of Perfection [item=21565]`** jumps from `+3` to **`+10` Spell Pierce** (`23/260 = 8.8%`)!
> - **Barrow Deeps = NOT Forest/Grassland:** Biome Icons drop back to `+8` SP, so **`Eye of the Beast [item=13968]` (`+7%` Hit `20s`) surges from `16.2%` → `60.6%` (`109/180`)** and **`Weakness Analyzer` hits `88.3%` (`159/180`)**!

| Trinket (`Item ID`) | Effect & Mechanics | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Exact Swap Rule |
| :--- | :--- | :---: | :---: | :--- |
| **Weakness Analyzer** `[item=272438]` | `+18` SP; Use (`6m` CD): `+5%` Crit for `20s` or until non-periodic crit (`[sp=1291101]`). | **`182 (70.0%)`** | **`159 (88.3%)`** | **Core BiS Slot 1** on almost every fight; pop entering periodic windows (`SW:P`/`DP`/`2× MF`). |
| **Cleansed Vilebranch Icon** `[item=270276]` (A) / **Jewel of the Guard Captain** `[item=270225]` (H) | `+8` SP, `7` Crit; **`+16` bonus SP (`+24` total!) in Forest/Grassland**. | **`194 (74.6%)`** *(110 A + 84 H)* | `42 (23.3%)` *(16 A + 26 H)* | **Auto-equip on all non-Undead Hyjal bosses**; **UNEQUIP in Barrow Deeps!** |
| **Eye of the Beast** `[item=13968]` | Use (`5m` CD): **`+7%` Spell Hit for `20s`** (`[sp=1287840]`). | `42 (16.2%)` | **`109 (60.6%)`** | **Barrow Deeps BiS Slot 2** (plus short Hyjal burns like `#1` `Ancient of Decay` & `#1` `Nythus`). |
| **Rune of the Dawn** `[item=19812]` | Passive **`+46` Spell Power vs. Undead**. | **`36 (13.8%)`** *(**87.5%** on Undead!)* | `0 (0.0%)` | **MANDATORY** on **`Gharalis` (`16/20`, `#1`)** and **`Kathris` (`19/20`, `#1`)**! |
| **Briarwood Reed** `[item=12930]` | `+15` SP (`+30` SP in Swamp `areaType=5`). | `5 (1.9%)` | **`22 (12.2%)`** | Reliable passive Barrow Deeps filler (`#1` `Chillhowl`, `#1` `Sonya`, `#1` `Old Gloomlurker`). |
| **Rune of Perfection** `[item=21565]` | `+3` Spell Pierce; **`+7` bonus (`+10` total!) in Forest/Grassland**. | **`23 (8.8%)`** | `1 (0.6%)` | **Sleeper Hyjal BiS swap** (`2.49 EP` × `10` = `~25` SP value!) when crossing `6+` Pierce (`5/20` Decay, `4/20` Eclipse). |
| **Prism of Duality** `[item=278304]` | `+12` Hit Rating; proc `123–185` Nature/Arcane dmg (**`3×` vs. Elves!**). | `10 (3.8%)` | `9 (5.0%)` | **True Raid BiS** once obtained — especially on **Elf bosses** (`#1` `Ala'ro`, `#1` `Stillwind`, `3/20` `Del'lynar`). |
| **Draconic Infused Emblem** `[item=22268]` | `+15` Fire Res; proc `+35` SP `10s` (**`+70` SP vs. Dragonkin!**). | `6 (2.3%)` | `7 (3.9%)` | Swap on **`Nythus`** (`4/20`, Dragonkin) & **`Umbrinoth`** (`3/20`, Fire Res + multi-proc). |
| **Wild God's Blessing** `[item=291869]` | `+20` Nature Res; **`+53` SP vs. Beasts**. | `4 (1.5%)` | `6 (3.3%)` | Swap on **Beast bosses**: `Sylvestris/Stormwraith` (`4/20`), `Chillhowl` (`4/20`), `Khalith` (`2/20`). |
| **Old Gloomlurker Eye** `[item=278419]` | `+15` Nature Res; **`+35` SP vs. Elementals**. | `6 (2.3%)` | `3 (1.7%)` | Swap on **Elemental bosses**: `Ancient of Decay` (`4/20`), `Old Gloomlurker` (`2/20`), **`Well of Sorrow` (`3/20`, `#1`!)**. |
| **Chained Essence of Eranikus** `[item=10455]` | Use (`10m` CD): `140` Nature AoE every `2s` for `20s` (`[sp=1300240]`, can crit!). | `4 (1.5%)` | `2 (1.1%)` | **Parse-cheese weapon** on dense add waves: **`#1` `Council of Thorns`** (`47.2` DPS!), `Bandalar`, `Umbrinoth`. |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Verified Against `defaults.siml` & `#1` WCL Logs)

| Slot | BiS Enchant (`Spell / Item ID`) | WCL Enchant ID | Exact Effect & Alternative Notes |
| :--- | :--- | :---: | :--- |
| **2H Weapon** | **Enchant 2H Weapon - Spellblasting** `[sp=1219580]` | `ench=7662` | **`+65` Spell Power** (reason 2H staves beat 1H+OH). Budget/mana alt: `Enchant Weapon - Insight [sp=1248757]` (Spirit proc). |
| **1H Weapon** | **Enchant Weapon - Spell Power** `[sp=22749]` | — | `+30` Spell Power (only if using `Dream's Divide` / `Astralthorn` + `Cornerstone Grimoire`). |
| **Off-Hand** | **Enchant Off-Hand - Wisdom** `[sp=1219579]` | — | Mana/Spirit off-hand enchant (if using 1H+OH). |
| **Head** | **Arcanum of Focus** `[item=18330]` (`[sp=22843]`) | `ench=2544` | **`+8` Spell Power** (Dire Maul libram). |
| **Neck** | **Enchant Necklace - Spell Power** `[sp=1249057]` | `ench=8218` | **`+6` Spell Power** (custom Forever Enchanting recipe — mandatory!). |
| **Shoulders** | **Shadow Mantle of the Dawn** `[item=18173]` / **Chromatic** `[item=18182]` | `ench=2488` | `+5` Shadow Res (mitigates `SW:D` backlash) or `+5` All Res (`ench=2488`, `#1` Bandalar) / `+5` Nature Res (`ench=2486`, `#1` Wild King). |
| **Back** | **Enchant Cloak - Lesser Shadow Resistance** `[sp=13522]` / **Greater Resistance** `[sp=20014]` | `ench=1888` | **`+10` Shadow Res** (`defaults.siml` pick — shrinks `SW:D` backlash!) or **`+5` All Res** (`ench=1888`, `#1` Bandalar). |
| **Chest** | **Mystic Rugged Armor Kit** `[item=252487]` (`[sp=1254770]`) | `ench=8492` | **`+6` Spell Power & `+40` Armor** (custom Forever Leatherworking kit — replaces Vanilla `+4` Stats!). |
| **Wrist** | **Enchant Bracer - Greater Spellpower** `[sp=1220624]` | `ench=7665` | **`+16` Spell Power** (custom Forever recipe). |
| **Hands** | **Mystic Rugged Armor Kit** `[item=252487]` (`[sp=1254770]`) | `ench=8492` | **`+6` Spell Power & `+40` Armor**. |
| **Legs** | **Arcanum of Focus** `[item=18330]` (`+8` SP) | `ench=2544` | **`+8` SP** (`#1` Wild King) beats `Mystic Rugged Armor Kit` (`+6` SP, `ench=8492`, cheaper alt). |
| **Feet** | **Mystic Rugged Armor Kit** `[item=252487]` (`+6` SP) OR **Enchant Boots - Speed** `[sp=1328947]` | `ench=8492` / `ench=8737` | **`+8%` Run Speed (`ench=8737`)** used by **`Jroo Xd` (`#1` Bandalar & Council)** for movement uptime; `+6` SP kit (`ench=8492`) on low-movement fights (`#1` Wild King). |

### Weapon Imbue & Consumables Checklist (Cross-Checked Against `#1` WCL Buffs!)

> **CRITICAL FOREVER CONSUMABLE RULES (Verified in `db.json` & `#1` Logs):**
> - **Permanent Enchant + Temp Weapon Oil STACK:** Apply **`Wizard Oil [item=20750]`** (`[sp=25121]` → `+24` SP for `30m`) ON TOP OF `Enchant 2H Weapon - Spellblasting` (`+65` SP) — WCL displays `+65 Spell Power Wizard Oil (7662)`. *(Note: `Brilliant Wizard Oil [sp=25122]` is NOT yet available in Phase 1; standard `Wizard Oil` is Phase 1 BiS!)*
> - **Crit Elixir Equivalence (`Elixir of the Mongoose` = `Elixir of the Owl` for Spell Crit!):** In Classic+ Forever, BOTH **`Elixir of the Owl [item=250337]`** (`[sp=1250940]`: `+25` Int + `2%` ALL Crit) AND **`Elixir of the Mongoose [item=13452]`** (`[sp=17538]`: `+25` Agi + **`2%` Spell/Melee/Ranged Crit!**) occupy the `Critical Strike` elixir slot! Both `#1` Bandalar/Council (`Jroo Xd`) and `#1` Wild King (`Jake Pr`) ran **`Elixir of the Mongoose [sp=17538]`** because it is cheaper while delivering the same `2%` Spell Crit + armor/dodge! *(Owl is `+0.42%` extra crit from `25` Int if cost is no object.)*
> - **Exact Flask & Well Fed Spell IDs:** Always check **`Supreme Power [sp=17628]`** (`+150` SP, NOT `Distilled Wisdom [sp=17627]`) and stat **`Well Fed [sp=1249520]`** (`+28` SP from `Baked Salmon [item=13935]` / `Lobster Stew [item=13933]`) separately from `Well Fed XP Boost [sp=1243969]`!

| Category | Mandatory BiS Item (`Item ID`) | Exact WCL Buff Spell ID | Effect & Stacking Notes |
| :--- | :--- | :---: | :--- |
| **Weapon Oil** | **Wizard Oil** `[item=20750]` | `[sp=25111]` / `[sp=25121]` | **`+24` Spell Power** (`30m`, stacks with `Spellblasting` `+65` SP). |
| **Flask** | **Flask of Supreme Power** `[item=13512]` | **`[sp=17628]`** | **`+150` Spell Power** (`2h`, persists through death; stacks with all Elixirs!). |
| **SP Elixirs** | **Elixir of Shadow Power** `[item=9264]` + **Greater Arcane Elixir** `[item=13454]` | **`[sp=11474]`** + **`[sp=17539]`** | **`+40` Shadow SP** + **`+35` All SP** (different groups — BOTH stack with Flask!). |
| **Crit Elixir** | **Elixir of the Owl** `[item=250337]` OR **Elixir of the Mongoose** `[item=13452]` | `[sp=1250940]` / **`[sp=17538]`** | **`+2%` Spell Crit** (`Owl` adds `+25` Int; `Mongoose` adds `+25` Agi — `#1` logs use `Mongoose`!). |
| **Health / Regen Elixirs** | **Elixir of the Phalanx** `[item=250329]` *(or Greater Fortitude `[item=250335]`)* + **Greater Mageblood Elixir** `[item=250341]` | **`[sp=1250920]`** / `[sp=1250931]` + `[sp=1250948]` | **`+400` HP + `500` Armor** (`Phalanx`, used by `#1` logs!) + **`20` MP5** (`Mageblood`). Optional: `Gift of Arthas [sp=11371]` (`+10` Shadow Res!). |
| **Zanza / Blasted Lands** | **Cerebral Cortex Compound** `[item=8423]` | **`[sp=10692]`** (*Infallible Mind*) | **`+25` Intellect** (`1h`; `100%` uptime on `#1` Bandalar & Council!). |
| **Stat Food** | **Baked Salmon** `[item=13935]` / **Lobster Stew** `[item=13933]` | **`[sp=1249520]`** *(stat Well Fed)* | **`+28` Spell Power** (distinct from `Well Fed XP Boost [sp=1243969]`!). *(Skip `Dragonbreath Chili [item=12217]` — melee-proc only, zero value for ranged casters!)* |
| **Combat Potions** | **Major Spellblasting Potion** `[item=250937]` · **Potion of Elemental Purging** `[item=250954]` | **`[sp=1251932]`** · **`[sp=1252558]`** | `+47` SP (`30s`, `2m` CD) · **`+105` SP vs. Elementals (`5m`!)** — pre-pot at `-120s` and stack with `Spellblasting`! |
| **Mana Recovery** | **Demonic Rune** `[item=12662]` / **Dark Rune** `[item=20520]` · **Major Mana Potion** `[item=13444]` | `[sp=16666]` / `[sp=27869]` · `[sp=17531]` | `900–1500` mana (`2m` CD, separate from potions!). Use Runes before Mana Pots to preserve `Spellblasting` CD. |
| **Explosives** | **Goblin Sapper Charge** `[item=10646]` + **Dense Dynamite** `[item=18641]` *(or `SAF-T Clever Dynamite [item=260814]`)* | **`[sp=13241]`** + **`[sp=23063]`** | **`+55–75` DPS** on multi-target fights (`Bandalar`, `Council`, `Umbrinoth`) — dynamite casts **while moving**! |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (20-Man — All 13 Bosses, `2026-12-30` Top-20)

> **Zone Rule:** Hyjal Summit is a **Forest/Grassland** zone — equip **`Cleansed Vilebranch Icon [item=270276]` (A)** / **`Jewel of the Guard Captain [item=270225]` (H)** (`+24` SP + `7` Crit, **`74.6%`** adoption) on all 11 non-Undead bosses, and swap to **`Rune of the Dawn [item=19812]`** (`+46` SP) on **`Gharalis`** (`80%`) and **`Kathris`** (`95%`)!

| Boss (`WCL ID`) | `#1` DPS (`Player`, Split) | Top-20 Med | Med Dur | Dominant Talents (`n/20`) | Top Trinkets (`n/20`) | Fight-Specific Tips, Cheese & Swap Notes |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Bandalar, Summit Guardian** (`3337`) | **`1,217.4`** (`Jroo Xd`, `16/0/35`) | `1,126.5` | `2:13` | `14/3/34` (`9`), `15/3/33` (`3`), `17/3/31` (`2`), `13/3/35` (`2`) | `Weakness` (`19`), `Forest Icon` (`14`), `Prism` (`2`), `Draconic` (`2`) | **Multi-DoT + Sapper showcase!** `#1` (`16/0/35`, `0× VE`) cast `19× SW:P` (`43.5%` dmg, `529.6` DPS), `1× Sapper` (`41.5` DPS), `1× Dense Dynamite` (`32.8` DPS), and `17× Mind Flay` (`51` ticks = exact `3.0` ticks/cast — zero clips!). Watch `Devouring Contagion` jumps on dying adds. |
| **Ancient of Decay** (`3344`) | **`1,065.2`** (`Mushy Xd`, `14/3/34`) | `999.6` | `1:11` | `14/3/34` (`11`), `15/3/33` (`5`), `16/0/35` (`2`) | `Weakness` (`14`), `Forest Icon` (`13`), **`Rune of Perf.` (`5`)**, `Eye` (`4`), **`Gloomlurker Eye` (`4`)** | **Short `~71s` ELEMENTAL burn!** Pre-pot **`Potion of Elemental Purging`** at `-120s` + stack `Major Spellblasting Potion` at `0:00`! Equip **`Old Gloomlurker Eye [item=278419]`** (`+35` SP vs. Elementals) or **`Rune of Perfection`** (`+10` Pierce). Zero mana issues — skip `VE` if healers allow. |
| **Time-Lost Battalion** (`3339`) | **`882.1`** (`넣기 넣기`, `14/3/34`) | `849.8` | `2:47` | **`14/3/34` (`14`)**, `15/3/33` (`3`) | `Forest Icon` (`19`), `Weakness` (`14`), `Eye` (`4`), `Rune of Perf.` (`2`) | **Wave gauntlet!** Multi-DoT `SW:P` on long-lived elites (`Basaltus`, `Vaelorian`), drop `DP` on adds about to die beside others for **`Devouring Contagion`** jumps, and use `2× Major Spellblasting Potion` (`0:00` & `2:05`). |
| **Sylvestris and Stormwraith** (`3340`) | **`1,004.9`** (`Jroo Xd`, `16/0/35`) | `954.9` | `2:37` | **`14/3/34` (`13`)**, `15/3/33` (`3`), `#1 = 16/0/35` | `Forest Icon` (`17`), `Weakness` (`11`), **`Wild God's Blessing` (`4`)**, `Eye` (`3`) | **2-target cleave dream!** Maintain `~100%` `SW:P` uptime on **BOTH** Sylvestris (Elf) and Stormwraith (Beast). Equip **`Wild God's Blessing [item=291869]`** (`+53` SP vs. Beast) or **`Prism of Duality`** (`3×` proc vs. Elf). `2×` Combat Potions across `2:37`. |
| **Priestess of the Eclipse** (`3341`) | **`914.3`** (`Buff Discipline`, `12/3/36`) | `870.1` | `1:35` | `14/3/34` (`11`), `15/3/33` (`5`), `16/0/35` (`2`) | `Forest Icon` (`16`), `Weakness` (`15`), **`Rune of Perf.` (`4`)**, `Eye` (`3`), `Prism` (`2`) | **Fast `~95s` ELF sprint (`Anara Chillwind`)!** **`Prism of Duality`** (`3×` vs. Elves) & **`Rune of Perfection`** (`+10` Pierce) shine. Refresh instant `SW:P`/`DP`/`SW:D` while dodging `Lunar Cascade`; assist `Dispel Magic` on `Lunar Mark` without dropping Shadowform! |
| **The Restoration of Ala'ro** (`3342`) | **`950.9`** (`Mushy Xd`, `14/3/34`) | `878.3` | `3:03` | `14/3/34` (`12`), `15/3/33` (`3`), `14/0/37` (`2`) | `Forest Icon` (`17`), `Weakness` (`16`), `Eye` (`4`), **`Prism` (`1`, `#1`!)** | **Multi-phase + ELF adds (`Sylandris`)!** **`Prism of Duality`** took `#1` here! Multi-DoT `SW:P` on adds living `≥ 9s`, pop `2× Major Spellblasting Potion` (`0:00` & `2:05`), and keep `Twilight Focus 3/3` (or `Spirit Tap` in `14/0/37`) for sustained `3:03` pace. |
| **Tracker Stillwind** (`3343`) | **`931.0`** (`Youls Smile`, `14/3/34`) | `882.9` | `2:09` | **`14/3/34` (`15`)**, `16/0/35` (`3`) | `Weakness` (`16`), `Forest Icon` (`15`), `Eye` (`6`), **`Prism` (`2`, `#1`!)** | **ELF + Pet 2-target cleave!** **`Prism of Duality`** took `#1` again (`3×` vs. Elf!). Keep `SW:P` rolling on boss + pet; move cleanly around `Freezing Trap` during instant GCDs so you never clip `Mind Flay` tick 3. |
| **Old Gloomlurker** (`3338`) | **`1,215.2`** (`Youls Smile`, `14/3/34`) | `1,063.1` | `1:52` | **`14/3/34` (`13`)**, `15/3/33` (`4`), `14/2/35` (`2`) | `Weakness` (`17`), `Forest Icon` (`17`), `Eye` (`2`), **`Gloomlurker Eye` (`2`)**, `Briarwood` (`#1`) | **High-uptime ELEMENTAL + add cleave (`1,063` med)!** Pre-pot **`Potion of Elemental Purging`** at `-120s` + stack `Major Spellblasting Potion`! Multi-DoT durable adds + drop `Sapper`/`Dense Dynamite` on stacks; `Old Gloomlurker Eye` (`+35` SP vs. Elementals) is strong. |
| **Gharalis the Abyssal** (`3345`) | **`878.5`** (`Kodaga Seline`, `15/3/33`) | `840.1` | `2:36` | `14/3/34` (`10`), **`15/3/33` (`6`, `#1`!)** | **`Rune of the Dawn` (`16/20`, `#1`!)**, `Weakness` (`10`), `Forest Icon` (`6`) | **UNDEAD BOSS — MANDATORY `Rune of the Dawn [item=19812]` (`80%` adoption)!** Also equip **`Soulrip Staff`** (`3×` proc vs. Undead) and **`4pc T1 Raiments of Conviction`** (`+35` total SP vs. Undead!). Use `Fear Ward [sp=6346]` pre-pull + `Shadow Reach` (`36 yd`) positioning. |
| **Kathris the Haunted** (`3346`) | **`1,006.8`** (`Era One`, `16/0/35`) | `923.1` | `1:54` | **`14/3/34` (`15`)**, `16/0/35` (`2`, `#1`!), `15/3/33` (`2`) | **`Rune of the Dawn` (`19/20`, `#1`!)**, `Forest Icon` (`13`), `Weakness` (`5`) | **UNDEAD BOSS — `95%` `Rune of the Dawn` adoption!** Pair with `Soulrip Staff` + `4pc T1`. Use instant `SW:P`/`DP`/`SW:D` while breaking `Soul Tether`; `16/0/35` (`Early Demise 2/2`) shines on fast `1:54` kills. |
| **Council of Thorns** (`3347`) | **`1,218.6`** (`Jroo Xd`, `14/0/37`) | `1,152.0` | `2:55` | `14/3/34` (`11`), `15/3/33` (`4`), **`#1 = 14/0/37`** | `Weakness` (`16`), `Forest Icon` (`16`), **`Chained Essence` (`3`, `#1`!)**, `Prism` (`2`) | **Shadow's `#1` Hyjal parse (`1,218.6` DPS)!** `#1` ran **`14/0/37`** (`Spirit Tap 4/5`, `8.2%` uptime) + **4pc T0.5 Virtuous** mana proc + **`Chained Essence of Eranikus`** (`47.2` DPS!) + `2× Dense Dynamite` (`35.5` DPS) + `1× Sapper` (`24.0` DPS) + **`50× SW:P` (`16.3` CPM = `749.8` DPS, `61.5%` of total!)**. |
| **Nythus the Dreambound** (`3348`) | **`1,019.3`** (`Stark Spelare`, `14/3/34`) | `985.8` | `2:54` | **`14/3/34` (`16`)**, `15/3/33` (`2`) | `Weakness` (`14`), `Forest Icon` (`13`), `Eye` (`5`), **`Draconic Emblem` (`4`)** | **DRAGONKIN BOSS (`2:54`)!** Swap **`Draconic Infused Emblem [item=22268]`** (`+70` SP proc vs. Dragonkin!). Move immediately out of `Crushing Brambles [sp=1271000]` during instant GCDs (or use `Speed` boots); plan `2× Major Spellblasting Potion` + `1× Demonic Rune`. |
| **The Wild King** (`3349`) | **`961.7`** (`Jake Pr`, `14/3/34`) | `917.8` | `3:28` | `14/3/34` (`12`, `#1`!), `15/3/33` (`4`), `13/3/35` (`2`) | `Forest Icon` (`18`), `Weakness` (`15`), `Eye` (`4`), `Rune of Perf.` (`3`) | **Sustained `~3:28` ST + adds!** `#1` kept `98.6%` `SW:P` + `93.9%` `DP` uptime (`23` `SW:P`, `20` `MB`, `10` `SW:D`, `31` `MF`, `3` `VE`), popped **`Weakness Analyzer` for the full `20.0s` (`10.21%`)**, used `1× Dark Rune` + `1× Major Mana Pot` + `1× Sapper`. **Spread for `Chain Lightning [sp=1269904]`** and check HP before `SW:D`! |

### The Barrow Deeps (10-Man — All 9 Bosses, `2026-12-30` Top-20)

> **Zone Rule:** The Barrow Deeps is **NOT** Forest/Grassland! Swap out `Cleansed Vilebranch Icon` / `Jewel of the Guard Captain` (`+8` SP only here!) for **`Weakness Analyzer [item=272438]` (`88.3%`)** + **`Eye of the Beast [item=13968]` (`60.6%`)**, `Briarwood Reed` (`12.2%`), `Prism of Duality`, or mob-type slayers (`Old Gloomlurker Eye` on `Well of Sorrow`, `Wild God's Blessing` on `Chillhowl`/`Khalith`, `Draconic`/`Chained Essence` on `Umbrinoth`).

| Boss (`WCL ID`) | `#1` DPS (`Player`, Split) | Top-20 Med | Med Dur | Dominant Talents (`n/20`) | Top Trinkets (`n/20`) | Fight-Specific Tips, Cheese & Swap Notes |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Well of Sorrow** (`3483`) | **`1,146.4`** (`Jake Pr`, `14/3/34`) | `1,108.0` | `2:01` | `14/3/34` (`12`), `13/3/35` (`2`), `15/3/33` (`2`), `16/0/35` (`2`) | `Weakness` (`13`), `Eye` (`7`, `#1`!), `Briarwood` (`5`), **`Gloomlurker Eye` (`3`, `#1`!)** | **Shadow's `#1` Barrow parse (`1,108` med) — ELEMENTAL + Multi-Add!** Pre-pot **`Potion of Elemental Purging`** at `-120s` + equip **`Old Gloomlurker Eye [item=278419]`** (`#1` used it!). Multi-DoT `SW:P`, snipe `Devouring Contagion` jumps, and `Sapper`/`Dynamite` stacked waves! |
| **Khalith the Dreadspinner** (`3489`) | **`1,046.7`** (`Oxi Umbra`, `14/3/34`) | `986.1` | `2:06` | `14/3/34` (`12`), `15/3/33` (`4`) | `Weakness` (`15`), `Eye` (`10`), `Briarwood` (`5`), **`Wild God's Blessing` (`2`)** | **BEAST + `Coiled Gallows` hard-swap!** Equip **`Wild God's Blessing [item=291869]`** (`+53` SP vs. Beasts) + **`Webwoven Sash [item=278659]`**. Keep `SW:P` on boss + `Broodweaver Arrax`; hard-swap `Mind Blast` + `SW:D` onto `Coiled Gallows` (`11.6k` HP) immediately! |
| **Amethrax** (`3484`) | **`940.5`** (`Oxford Study`, `14/3/34`) | `897.8` | `2:00` | `14/3/34` (`11`), `15/3/33` (`4`), `16/0/35` (`2`) | **`Weakness` (`20/20`!)**, `Eye` (`13`), `Draconic` (`2`), `Prism` (`2`) | **Clean `~2:00` ST burn (`100%` Weakness Analyzer)!** Pure textbook APL execution: `0%` `SW:P` clip, `100%` `MF3` completion, `Weakness Analyzer` + `Eye of the Beast` + `Major Spellblasting Potion` opener. |
| **Elder Tangleclaw** (`3486`) | **`1,078.8`** (`Mushy Xd`, `14/3/34`) | `945.9` | `2:07` | **`14/3/34` (`15`)**, `15/3/33` (`2`), `13/3/35` (`2`) | `Weakness` (`15`), `Eye` (`12`), `Briarwood` (`4`) | **High-value multi-DoT / cleave (`1,078.8` `#1`!)** Watch threat on pull (`Fade` pre-pull + `3/3 Silent Resolve`); keep `SW:P` rolling on boss + spawns and align `Inner Focus` → `Mind Flay`. |
| **Chillhowl** (`3491`) | **`970.5`** (`Kanel Stång`, `14/3/34`) | `909.9` | `1:27` | **`14/3/34` (`16`)**, `15/3/33` (`2`) | **`Weakness` (`19`)**, `Eye` (`13`), **`Wild God's Blessing` (`4`)**, `Briarwood` (`1`, `#1`!) | **Fast `~87s` BEAST sprint!** Equip **`Wild God's Blessing [item=291869]`** (`+53` SP vs. Beasts, `20%` Top-20) + `Webwoven Sash`. Zero mana stress — skip `VE` unless healers request it, full-send `Spellblasting Potion` on pull. |
| **Torment of the Sayaad** (`3485`) | **`1,005.9`** (`Jroo Xd`, `16/0/35`) | `901.5` | `1:47` | `14/3/34` (`12`), `15/3/33` (`4`), **`16/0/35` (`2`, `#1`!)** | **`Weakness` (`19`)**, **`Eye` (`16`)** | **DEMON boss (`Darlissa`)!** Swap **`Band of the Bound Wyrm [item=278395]`** (Demon bonus) & keep **`Fear Ward [sp=6346]`** on yourself/tank (Undead `WotF` + `Silent Resolve` `-15%` Fear/Silence duration shine!). `16/0/35` (`Early Demise 2/2`) smashed `#1` by `+104` DPS over median! |
| **Del'lynar Songwood** (`3487`) | **`766.9`** (`Six Sneip`, `15/3/33`) | `722.2` | `2:23` | `14/3/34` (`12`), **`15/3/33` (`4`, `#1`!)**, `16/0/35` (`2`) | **`Weakness` (`19`)**, `Eye` (`13`), **`Prism` (`3`)** | **ELF boss + phase downtime!** **`Prism of Duality`** (`3×` proc vs. Elves) peaks here (`15%`). Refresh `SW:P` + `DP` right before phase movement/downtime so DoTs tick while repositioning; pre-cast `Mind Blast` on re-engage. |
| **Sonya Darkhallow** (`3490`) | **`694.6`** (`Kodaga Seline`, `15/3/33`) | `657.2` | `4:31` | `14/3/34` (`12`), **`15/3/33` (`3`, `#1`!)**, `16/0/35` (`3`) | **`Weakness` (`20/20`!)**, `Eye` (`14`), `Briarwood` (`1`, `#1`!) | **Long `~4:31` Humanoid/Elf endurance!** Equip **`Vest of Unshackled Beasts [item=278541]`** (`+21` SP vs. Humanoids + `5` Pierce!). Plan `2× Major Spellblasting Potion` + `2–3× Demonic/Dark Rune` + `Inner Focus` twice (`0:10` & `3:15`). `Shadowform` (`-15%` Phys) + `Inner Fire` soak `Fan of Knives`; **NEVER `SW:D` right before `Fan of Knives`!** |
| **Umbrinoth** (`3488`) | **`1,034.2`** (`Jroo Xd`, `17/0/34`) | `904.3` | **`7:59`** | **`14/3/34` (`15`)**, `13/3/35` (`3`), **`#1 = 17/0/34`** | **`Weakness` (`19`)**, `Eye` (`11`), **`Draconic` (`3`)**, **`Chained Essence` (`2`)** | **`8:00` DEMON marathon + `Nether Tear` portal waves!** `#1` ran **`17/0/34`** (`Mental Strength 5/5` + `Meditation 3/3` + `Silent Resolve 3/3`) for `8m` sustain! Equip Fire Res (`Draconic Emblem`) + **`Chained Essence of Eranikus`** + `Sapper`/`Dense Dynamite` for `Fel Imp` (`1:31`), `Felhunter` (`4:42`, burn fast to stop `24k` `Fel Infusion` heals!), and `20%` triple-portal waves. Multi-DoT `SW:P` + `Devouring Contagion` + `Demonic Runes` on `2m` CD (`4×` uses!) + `Dark Sacrifice` (`Undead`). |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Every raid analyst auditing a Shadow Priest MUST verify these 10 failure modes directly in WCL (`0.01s` Casts, Buffs, Damage Taken, and Gear tabs):

1. **Clipping `Mind Flay [sp=18807]` Tick 3 (`Hits / Casts < 2.85`):**
   - **Check:** Divide `Mind Flay` `Hits` by `Casts` (`#1` Bandalar = **`51 / 17 = 3.00`**, `#1` Council = **`63 / 22 = 2.86`**).
   - **Why it kills DPS:** Because `Improved Mind Flay 2/2` ramps ticks `1.00× → 1.20× → 1.44×`, clipping tick 3 deletes **`39.6%` of the cast's damage** AND prevents `Dark Inspiration [sp=1326168]` refresh! Any raider averaging `< 2.7` ticks/cast is throwing away `60–100+` DPS.
2. **Wasting `Inner Focus [sp=14751]` on `Devouring Plague`, `SW:P`, or `SW:Death`:**
   - **Check:** Inspect the exact cast `0.01s` after every `Inner Focus [sp=14751]` activation.
   - **Why it kills DPS:** Forever's DBC bitmask ONLY grants `+25%` crit to **`Mind Flay`** (all 3 ticks!) and **`Mind Blast`** — `DP`, `SW:P`, and `SW:D` receive **ZERO crit bonus** from `Inner Focus`! Also flag `0` casts on fights `> 30s` (or `1` cast on `> 3:30` fights like `Sonya`/`Umbrinoth`).
3. **Talenting `5/5 Improved Mind Blast [sp=15273]` OR Equipping Spell Haste Gear:**
   - **Check:** Inspect Talents tab for `Improved Mind Blast 5/5` (must be `4/5`!) and Gear tab for Haste Rating items.
   - **Why it kills DPS:** `5/5 Imp MB` (`5.5s` CD) and Haste (`-0.09` EP!) desync the clean `6.0s` (`Mind Blast` + `2× Mind Flay`) cadence, forcing idle gaps or tick-3 clips.
4. **Stranded Below the `6 Spell Piercing` Breakpoint (`1–5` Spell Pierce):**
   - **Check:** Sum Spell Piercing across all gear slots (plus `+7` in Hyjal if wearing `Rune of Perfection`).
   - **Why it kills DPS:** At Level 60, `1–5` Spell Pierce produces **`0.00%` bonus damage** on `0`-resist bosses (`-5/504 = -0.99%`, truncated to `0`!), wasting `2.49 EP`/pt budget until crossing `≥ 6`!
5. **Wrong Zone / Mob-Type Trinket Swaps (Barrow Forest Icon & Missing Undead `Rune of the Dawn`):**
   - **Check:** Flag `Cleansed Vilebranch Icon [item=270276]` / `Jewel of the Guard Captain [item=270225]` worn in **The Barrow Deeps** (`+8` SP dead weight — swap to `Eye of the Beast`/`Briarwood`/`Prism`!), AND flag missing **`Rune of the Dawn [item=19812]`** on **`Gharalis`** (`80%` Top-20) and **`Kathris`** (`95%` Top-20)!
6. **Burning `Weakness Analyzer [sp=1291101]` Immediately Before `Mind Blast` / `SW:Death`:**
   - **Check:** Inspect `Analyzing Weaknesses [sp=1291101]` uptime (`#1` Wild King = **`20.0s / 10.21%`**, vs. wasted `< 3–4s`).
   - **Why it kills DPS:** Direct crits (`Mind Blast`, `SW:D`, explosives) consume the buff immediately; popping it entering a `SW:P`/`DP`/`2× Mind Flay` window keeps `+5%` crit (`200%` crit dmg) rolling on every periodic tick for up to `20s`.
7. **Early `Shadow Word: Pain [sp=10894]` Clipping OR Low DoT / `Dark Inspiration` Uptime:**
   - **Check:** On ST bosses (`Amethrax`, `Wild King`, `Nythus`), target **`≥ 96%` `SW:P` uptime**, **`≥ 85–94%` `Devouring Plague [sp=19280]` uptime** (`#1` Wild King: `98.6%` `SW:P`, `93.9%` `DP`), and **`≥ 95%` `Dark Inspiration [sp=1326159]`** party uptime. Check `SW:P` casts vs. `duration / 24s` — recasting before expiry wastes mana and deletes the final `20%`-SP tick!
8. **Lethal `Shadow Word: Death [sp=1309636]` Suicides (`30%` Max HP Self-Damage):**
   - **Check:** Inspect Deaths tab for `Shadow Word: Death` backlash within `2.0s` of death on high-burst bosses (`Wild King` `Chain Lightning`, `Sonya` `Fan of Knives`, `Umbrinoth` `Fire` AoE). Also verify `Prayer of Shadow Protection [sp=27683]` is at `100%` uptime (mitigates backlash!).
9. **Wrong Flask, Missing Stacked Elixirs, Missing `Wizard Oil`, or Fake `Well Fed`:**
   - **Check:** Verify exact spell IDs: **`Supreme Power [sp=17628]`** (NOT `Distilled Wisdom [sp=17627]`), **`Shadow Power [sp=11474]`** + **`Greater Arcane Elixir [sp=17539]`** + **`Mongoose [sp=17538]` / `Owl [sp=1250940]`**, stat **`Well Fed [sp=1249520]`** (NOT just `Well Fed XP Boost [sp=1243969]`!), **`Wizard Oil`** on weapon (`+24` SP stacked with `Spellblasting`), and **`Potion of Elemental Purging [sp=1252558]`** pre-potted on `Ancient of Decay`, `Old Gloomlurker`, and `Well of Sorrow`!
10. **Zero Multi-DoTing / Zero Explosives on Cleave Bosses (`Bandalar`, `Council`, `Well of Sorrow`, `Umbrinoth`):**
    - **Check:** On `Council of Thorns` and `Bandalar`, `#1` Shadow Priests generate **`43–61%` of total DPS from multi-target `SW:P`** (`10–16` CPM!) plus **`60–75` DPS from `Goblin Sapper Charge [sp=13241]` + `Dense Dynamite [sp=23063]`** (and `47` DPS from `Chained Essence of Eranikus [sp=1300240]`). Tunneling `Mind Flay` on 1 target while 3+ enemies live `> 12s` leaves `300+` DPS on the floor!
