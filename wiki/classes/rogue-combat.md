# Combat Rogue — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 Meta:** `2026-12-30` (Hyjal Summit 20m & The Barrow Deeps 10m) | **Last Updated:** `2026-12-31` *(Alliance `<Muppets>` & 180-Log Live Consumable Audit)*
> **APLs:** [default.apl.json](../apls/rogue/dps/default.apl.json)
> **Cross-Links:** [Subtlety Rogue](./rogue-subtlety.md) · [Assassination Rogue](./rogue-assassination.md) · [Global Mechanics & Racials](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit (3002)](../bosses/hyjal-summit.md) · [The Barrow Deeps (3003)](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Combat Rogue in Classic+ Forever is the **cleave, speedrun-trash, and immunity-resilient Rogue specialization**, ranking **#12 overall DPS in Hyjal Summit (20m)** (`1,059.1` avg Top-20 median, `1,161.4` avg `#1`) and **#7 overall DPS in The Barrow Deeps (10m)** (`1,002.3` avg Top-20 median, `1,155.1` avg `#1`). Across Phase 1 raid bosses, Combat trails [Subtlety Rogue](./rogue-subtlety.md) (`#2` Hyjal at `1,229.5` med; `#1` Barrow at `1,192.9` med) on all 22 encounters and trails [Assassination Rogue](./rogue-assassination.md) (`#8` Hyjal at `1,098.0` med; `#4` Barrow at `1,074.5` med) on 20 of 22 bosses — outperforming Assassination on cleave-heavy `Council of Thorns` (`1,091.1` vs. `1,037.0`) and `Torment of the Sayaad` (`972.0` vs. `954.6`) while peaking at `#4` overall DPS on `Well of Sorrow` (`1,688.9` median / `1,799.8` `#1`).

Combat's raid value rests on four pillars:
1. **Only Rogue Spec with Native Melee Cleave:** `Blade Flurry [sp=13877]` (2m CD, 15s dur, `+20%` attack speed + 100% armor-recomputed cleave copy) dominates stacked trash clears and 2-target boss windows (`Bandalar`, `Council of Thorns`, `Torment of the Sayaad`, `Umbrinoth`).
2. **Synergistic `Shank` + `Venom` Engine (`21/30/0`):** Combining `5/5 Flash of Steel [sp=1329284]` (`Shank` CD `10s → 8s`, `+40` Energy generated) with `Venom [sp=1329328]` (`+30%` Poison damage and `+20%` Poison proc chance for `6s` after `Shank`) yields up to **`75%` Venom uptime** and turns Combat into a hybrid physical + poison powerhouse — completely reshaping the Vanilla `19/32/0` `Adrenaline Rush` paradigm.
3. **Weapon-Type Flexibility (`Hack and Slash` + Axe Proficiency):** Rogues can equip **One-Handed Axes** (`Deathbringer`, `Dreadmire Hatchet`, `Amalgamation Splitter`, `Flurry Axe`), and `Hack and Slash [sp=13960]` unifies Sword/Axe, Dagger/Fist, and Mace specializations into a single talent.
4. **High Trash Mobility & Utility:** `2/2 Endurance [sp=13742]` cuts `Sprint [sp=11305]` and `Evasion [sp=5277]` cooldowns by **60%**, and Combo Points now persist on your previous target when tab-interrupting with `Kick [sp=1769]`.

---

### Major Classic+ Forever Discrepancies (Guide vs. Sim vs. Live Top-20)

| Topic | Wowhead Forever Guide (`1.60.1`) | Wowsims Forever (`3fd7059`) | Live Top-20 Meta (`2026-12-30`) | Analyst Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **`21/30/0` Combat Venom vs. `16/35/0` Adrenaline Rush** | Lists `16/35/0` (`Combat Sinister Strike`) as Tab 1 default; claims *"The Venom build and deep Combat are both very on par with one another"*. | Defaults to `16/35/0` (`TALENTS_COMBAT_SS`); **`SINISTER_VENOM_BIS_GEAR` is commented out** in `ui/specs/rogue/dps/presets.ts`. | **`21/30/0` Combat Venom dominates `343/428 (80.1%)`** overall (`210/260 = 80.8%` Hyjal; `133/168 = 79.2%` Barrow) and holds **`#1` on 20/22 bosses** (`11/13` Hyjal, `9/9` Barrow). `16/35/0` is only `81/428 (18.9%)` (`#1` on `Gharalis` & `Nythus`). | **Audit `21/30/0` Combat Venom as the default raid spec.** `5/5 Flash of Steel` + `Venom` (`~70%` uptime on `+30%` poison dmg & `+20%` apply chance) beats a 5m-CD `Adrenaline Rush` on real 1:30–3:30 kills. |
| **Combat Backstab (`13/33/5`)** | Features full `Combat Backstab` talent tab, opener, and BiS dagger section. | Ships full `TALENTS_COMBAT_BS` + `backstab.gear.json` presets. | **Dead in live raids:** **`0/260 (0.0%)` in Hyjal**, only **`3/168 (1.8%)` in Barrow** (all 3 on `Well of Sorrow`: two `13/33/5`, one `12/34/5`). | Never recommend Combat Backstab; dagger rogues belong in [Assassination](./rogue-assassination.md) or [Subtlety](./rogue-subtlety.md). |
| **Flask Choice (`Aggression` / `Accuracy` vs. `Precision`)** | Lists `Flask of Natural Precision [item=274275]` (`+2%` Expertise) first. | `DefaultConsumables` defaults to `Flask of Natural Precision [item=274275 / sp=1293742]`. | Across **180 live endgame logs**, **`Flask of Natural Aggression [item=274274 / sp=1293741]` (`30/180`)** (`+2%` ALL Crit — incl. `#1` Bandalar & `#1` Wild King!) and **`Flask of Natural Accuracy [item=274273 / sp=1293740]` (`6/180`)** (`+2%` Hit — incl. `#1` Council!) dominate, while `Natural Precision` / `Swiftness` have **`0/180` live sightings**! | **Live BiS in Hyjal & Barrow Deeps:** Default to **`Flask of Natural Aggression [item=274274 / sp=1293741]`** (`+2%` Melee & Poison Crit) once Hit-comfortable, or **`Flask of Natural Accuracy [item=274273 / sp=1293740]`** (`+2%` Melee & Poison Hit) when chasing Hit/Poison Hit cap *(no zone bonus in Onyxia's Lair!)*. |
| **Poison Hand Assignment** | Rotation page says `IP MH / DP OH`; Consumables page corrects: **`IP MH / DP OH` with `Venom`, flip to `DP MH / IP OH` without `Venom`**. | `presets.ts` uses **`IP VI MH / DP IV OH`** for `Combat Venom` (`IP_MH_Settings`) and **`DP IV MH / IP VI OH`** for `16/35/0` `Combat SS` (`DP_MH_Settings`). | All 3 `#1` deep-dives (`21/30/0` Venom) deal `12.8%–16.4%` combined poison DPS (`8.2%–9.9%` `Deadly Poison IV` + `4.5%–6.6%` `Instant Poison VI`) with `65.7%–72.7%` Venom uptime. | **Enforce spec-matched poison hands:** `21/30/0` Venom = **`IP VI` MH + `DP IV` OH** (50% OH DP proc rate under Venom); `16/35/0` AR = **`DP IV` MH + `IP VI` OH** (unless fast `1.5s` OH keeps 5-stack DP without dropping). |
| **Weapon Stones (`Elemental` vs. `Dense`)** | Recommends `Elemental Sharpening Stone [18262]` (`+2%` Crit) with `Dense Sharpening Stone [12404]` (`+8` dmg) as fallback. | Defaults to double `Elemental Sharpening Stone` (`+2%` Crit MH & OH). | `#1` Council & `#1` Wild King ran **double `Elemental` (`+2%` Crit)**; `#1` Bandalar (`Vis'kag` + `Rumination`) ran **`Dense (+8 dmg)` MH + `Elemental (+2% Crit)` OH**. | Both are strong; MH `Dense (+8 dmg)` is a valid swap on slow MH setups approaching crit cap or heavy `Sinister Strike`/`Windfury` cleave. Flag **missing stones** (since stones stack with Poisons + Windfury!). |
| **`Blade Flurry` Pre-Pull vs. Cleave Hold** | Advises `Major Frenzy Potion` → `Blade Flurry` on opener unless saving for adds. | `default.apl.json` casts `Blade Flurry` at **`-3s` pre-pull** (to regenerate Energy to 100 before pull). | Live `#1`s on `Bandalar` (`14.93%` BF up, `117.5` BF DPS) and `Council` (`17.28%` BF up, `128.7` BF DPS) **hold `Blade Flurry` for live 2-target cleave windows**, NOT `-3s` pre-pull! | Only pre-pull `Blade Flurry` on pure 1-target fights where you get an extra cast or no adds exist; on any add/council fight, **sync `Blade Flurry` with 2-target uptime**. |
| **Conditional / AoE Trinket Swaps** | Lists `Heart of Wyrmthalak` + `DMC: Maelstrom` as BiS; briefly mentions `Royal Seal`, `Seal of the Dawn`, `Chained Essence`. | `sinister_ar.gear.json` equips `Wyrmthalak [item=22321]` + `DMC: Maelstrom [item=19289]`; `sinister_venom.gear.json` pairs `Wyrmthalak` + Alliance Forest/Grassland equivalent `Cleansed Vilebranch Medallion [item=270275]`. | `Wyrmthalak` leads **`332/428 (77.6%)`**, but situational swaps crush `DMC: Maelstrom` (`141/428 = 32.9%`) on matching fights: **`Seal of the Dawn` `38/40 (95.0%)`** on Undead, **`Royal Seal` `103/428 (24.1%)`** (`#1` on 8 bosses!), **`Cleansed Vilebranch Medallion [item=270275]` `66/260 (25.4%)`** Forest/Grassland slot in Hyjal, **`Chained Essence` `5/8 (62.5%)`** on `Umbrinoth` & `#1` on `Bandalar`! | **Always audit encounter-matched trinket swaps** (Undead, Humanoid, Forest/Grassland, Beast, Stacked AoE, Engineering `Battle Chicken`). Static `DMC: Maelstrom` leaves `30–80+ DPS` on the table. |
| **4pc `Darkmantle` Staying Power** | Treats `Darkmantle 4pc` strictly as Pre-Raid BiS. | Models `Darkmantle 4pc` (`[sp=27787]`, `0.8 PPM`, `+20` Energy) & `Grimstitch 5pc` (`[sp=1301708]`, `-5` Energy Eviscerate). | **`#1` Council (`1,162.9`) & `#1` Wild King (`1,166.7`) wore 4pc `Darkmantle` + 2pc `Devilsaur`**, while `#1` Bandalar (`1,357.8`) wore **5pc `Grimstitch`**. | Never break `4pc Darkmantle` for 1–3 random off-pieces; swap directly into **5pc `Grimstitch`** (unlocking `15`-Energy Eviscerates with `Flawless Execution`). |

---

### Core Engine Mechanics & Forever Changes (Verified from `wowsims/forever` Go Code)

1. **Smooth Energy Regeneration & 80% Miss Refund (`sim/core/energy.go`, `sim/core/spelldata/resolve_spell.go`):**
   - Vanilla's 2-second `20`-Energy tick is **gone**. Forever ticks **`1.0` Energy every `0.10s`** (`EnergyTickDuration = 100ms`, `EnergyPerTick = 1.0` = `10.0` Energy/sec baseline; `20.0` Energy/sec during `Adrenaline Rush`). Energy pooling for "tick timing" is obsolete — pool only for cooldown alignment (`Eureka!`), `Slice and Dice` safety, or target-swap uptime.
   - All physical combo builders and finishers with `ATTR_EX_1_DISCOUNT_POWER_ON_MISS` (`Sinister Strike`, `Backstab`, `Eviscerate`, `Garrote`, `Expose Armor`, `Feint`) **refund `80%` of their Energy cost** (`MissRefund() = 0.8`) when missed, dodged, or parried (`sinister_strike.go`, `eviscerate.go`, `garrote.go`).
   - **Combo Point Persistence:** Combo Points remain stored on your previous target when switching targets (e.g., tab-casting `Kick [sp=1769]`) as long as you do not generate a new Combo Point on another enemy.

2. **Poison AP Scaling, Spell Crits, & Triple-Stacking (`sim/rogue/poisons.go`, `sim/core/spell_outcome.go`):**
   - **Poisons, Sharpening/Weightstones, and `Windfury Totem [sp=10614]` ALL STACK SIMULTANEOUSLY** on both weapons! (`Windfury Totem` is a raid aura in Forever, not a weapon imbue; Poison imbues occupy a separate weapon slot from Sharpening/Weightstones.)
   - **Exact Poison Formulas (`poisons.go`, Patch 1.60.1 / Build 71309):**
     - **Deadly Poison IV `[sp=11354]`** (`item=8985`, `30%` base proc chance per landed melee hit, 12s duration / 4 ticks × 3s, stacks to 5):
       ```text
       Tick Damage (per stack) = 24 + 0.011867 × AP     (0.0089 × 24/18 = 0.011867 per tick per stack)
       At 5 stacks:            = 120 + 0.05933 × AP    per 3s tick
       ```
     - **Instant Poison VI `[sp=11337]`** (`item=8928`, `20%` base proc chance per landed melee hit):
       ```text
       Hit Damage = 106 (avg, ±27.7% variance) + 0.01205 × AP   (0.0100 × 1.205)
       ```
   - **Poison Hit & Crit Rules:** Both `Instant Poison VI` and `Deadly Poison IV` ticks roll against the **Spell Hit table (`17%` cap vs. lvl 63 bosses; `Precision [sp=13705]` and gear Hit Rating contribute!)** and **CAN CRIT at the `150%` Spell Crit multiplier!** Critically, **Agility does NOT grant Spell/Poison Crit** — only flat Crit Rating / Crit % buffs (`Elixir of the Mongoose [item=13452 / sp=17538]`, `Flask of Natural Aggression [item=274274 / sp=1293741]`, gear Crit Rating, `Moonkin Aura [sp=24907]` / `Leader of the Pack [sp=24932]` [`+3%` ALL Crit]) boost Poison Crit! (Live `#1` Bandalar `Deadly Poison IV` ticked at `25.0%` crit; `#1` Wild King `Deadly Poison IV` ticked at `22.7%` crit and `Instant Poison VI` at `21.3%` crit!)

3. **Key Custom & Reworked Combat / Assassination Abilities & Talents (`sim/rogue/` & `spells_auto_gen.go`):**

| Ability / Talent | Spell ID(s) | Exact Forever Mechanics & Scaling (`wowsims/forever`) |
| :--- | :---: | :--- |
| **`Shank` (Rank 2)** *(New Baseline)* | `[sp=1329549]` *(R1 `[1329283]`)* | **5 Energy, 10s base CD, 1.0s GCD.** Instant off-hand strike for `50%` OH weapon damage that **generates `25` Energy** (`+20` net). **Cannot Miss, Dodge, or Parry** (`OutcomeMeleeSpecialCritOnly`). Does **not** grant Combo Points (unless Sub's `Boot Knife`), so `Seal Fate` ignores it. **Triggers `Venom` BEFORE its own OH strike lands (`shank.go`).** |
| **`Flash of Steel`** *(New Combat T6, 5 pts)* | `[sp=1329284]` | Raises `Shank` Energy generated by **`+3/6/9/12/15`** (to `40` generated / **`+35` net Energy**) AND reduces `Shank` CD by **`-0.4/-0.8/-1.2/-1.6/-2.0s`** (to **`8.0s` CD**). Worth `+4.375` Energy/sec passive equivalent + lifts `Venom` max uptime from `60% → 75%`! |
| **`Venom`** *(New Assa T5, 1 pt)* | `[sp=1329328]` *(buff `[1310703]`)* | Casting `Shank` grants **`Venom [sp=1310703]` for `6.0s`**: **`+30%` Poison damage AND `+20%` flat chance to apply Poisons** (`IP VI: 20% → 40%`, `DP IV: 30% → 50%`). Up to **`75%` uptime** with `5/5 Flash of Steel`! |
| **`Poised` + `Composure`** *(New Passive + Combat T3)* | `[sp=1328825]` / `[1328826]` · `[sp=1329265]` | While out of combat at maximum Energy, reduces the Energy cost of your next Energy ability by **`10`** (`+5/+10` with `1/2–2/2 Composure` = **`-20` Energy total**). Consumed on cast completion (even on `Blade Flurry` or `Slice and Dice`). |
| **`Flawless Execution`** *(New Combat T4, 1 pt)* | `[sp=1310711]` | Permanently reduces the Energy cost of `Eviscerate` by **`15`** (`35 → 20` Energy). Stacks with **`5pc Grimstitch Armor [sp=1301708]` (`-5` Energy)** to produce **`15`-Energy Eviscerates**! |
| **`Hack and Slash`** *(Unified Combat T5, 5 pts)* | `[sp=13960]` | Combines all weapon specs (`200ms` ICD on Sword/Axe procs; extra attacks **do NOT reset swing timers**!):<br>• **Sword / Axe:** `1/2/3/4/5%` chance on landed hits by that weapon to trigger an extra **MH** white swing.<br>• **Dagger / Fist:** `+1/2/3/4/5%` Crit chance **strictly for the hand holding the Dagger/Fist** (`critMask`).<br>• **Mace:** Ignores **`3/6/9/12/15%` target armor globally across ALL attacks** as long as **either hand** holds a Mace (`armorIgnoreOn = MH || OH`)! |
| **`Dual Wield Specialization`** *(Compressed, 2 pts)* | `[sp=13715]` | Compressed from 5 pts to **2 pts**: **`+50% / +100%` off-hand weapon damage** (bringing OH white/Shank scaling from `50% → 100%` base weapon damage!). Mandatory 2/2. |
| **`Aggression`** *(Buffed, 3 pts)* | `[sp=18427]` | Increases `Sinister Strike` and `Eviscerate` damage by **`+10% / +20% / +30%`** (massive jump from Vanilla's `2/4/6%`!). |
| **`Coup de Grace`** *(Moved to Combat T1, 3 pts)* | `[sp=14162]` | Renamed `Improved Eviscerate`, moved to Combat Tier 1: **`+7% / +13% / +20%`** `Eviscerate` damage (and `Death Mark` storage/dmg). |
| **`Efficient Strikes`** *(Combat T1, 2 pts)* | `[sp=13732]` | Renamed `Improved Sinister Strike`: **`-3 / -5` Energy** cost on `Sinister Strike` (`45 → 40` Energy) and `Hemorrhage`. |
| **`Precision`** *(Compressed, 3 pts)* | `[sp=13705]` | Compressed from 5 pts to **3 pts**: **`+1% / +2% / +3%` Hit Chance** (applies to melee AND poisons). |
| **`Weapon Expertise`** *(Reworked, 2 pts)* | `[sp=30919]` | No longer grants Weapon Skill; instead grants **`+1% / +2%` Expertise** directly (reduces enemy Dodge and Parry chance by `1%/2%`). |
| **`Endurance`** *(Doubled, 2 pts)* | `[sp=13742]` | Reduces `Sprint` and `Evasion` cooldowns by **`30% / 60%`** (up from 15/30% in Vanilla). |
| **`Blade Flurry`** *(Combat T5, 1 pt)* | `[sp=13877]` *(copy `[1230700]`)* | **25 Energy, 2m CD, 15s dur, 1.0s GCD.** `+20%` melee attack speed (multiplicative with SnD & Haste!) and copies every landed melee hit (`ProcMaskMelee`) to 1 nearby target. Copy strips primary armor and re-applies secondary target's armor, **always hits** (`OutcomeAlwaysHit`), and cannot trigger procs. |
| **`Adrenaline Rush`** *(Combat T7, 1 pt)* | `[sp=13750]` | **0 Energy, 5m CD, 15s dur, 1.0s GCD.** `+100%` Energy regeneration (`10 → 20` Energy/sec = `+150` bonus Energy over 15s). Skipped in `21/30/0` Combat Venom. |
| **`Eviscerate` (R8 / Book R9)** *(Buffed AP Scaling)* | `[sp=11300]` / `[sp=31016]` | **35 base Energy** (`20` w/ `Flawless Execution`; **`15`** w/ `5pc Grimstitch`). **R8:** `107 + 168×CP + 0.03228×CP×AP` (`0.029 × 1.113`). **R9 (`Manual of Eviscerate IX`):** `120 + 189×CP + 0.03228×CP×AP` (`+12.5%` base damage per CP). |
| **`Garrote` (R6) + `Blood Splatter`** | `[sp=11290]` · `[sp=1329256]` | **50 Energy, 1 CP, Stealth-only, behind target.** `18s` (6 ticks × 3s), **`24s` (8 ticks)** with `1/1 Blood Splatter` (`+6s` Garrote / `+4s` Rupture). **`109 + 0.03448×AP` per tick** (`0.0291 × 1.185`), ignores armor, and **ticks CAN CRIT!** Worth casting via `Vanish [sp=1857]` mid-fight. |
| **`Slice and Dice` (R2) + `Imp SnD`** | `[sp=6774]` · `[sp=14165]` | **25 Energy, `+30%` melee attack speed** (multiplicative with `Blade Flurry` & Haste). Base `6s + 3s×CP`, multiplied by **`1.45×`** at `3/3 Improved Slice and Dice`: **1 CP = `13.05s`**, **2 CP = `17.40s`**, **3 CP = `21.75s`**, **4 CP = `26.10s`**, **5 CP = `30.45s`**. |
| **`Lethality` / `Vigor` / `Vile Poisons`** | `[14128]` / `[14983]` / `[16513]` | `Lethality` (2 pts): `+10/20%` crit damage bonus on SS/BS/Hemo/Gouge/Muti/GS (`200% → 220%`). `Vigor` (2 pts): `+5/10` max Energy (`105/110` max Energy). `Vile Poisons` (5 pts): `+4/8/12/16/20%` Poison damage. |
| **`Rogue Passive (DND)`** | `[sp=21184]` | Baseline **`-29%` threat modifier** (`0.71×` threat on all damage), plus reworked high-threat-drop `Feint [sp=1966]` and full reset `Vanish [sp=1857]`. |

---

### Best Alliance Races for Combat Rogue ([Full Racial Breakdown](../mechanics/forever-global-mechanics.md))

Weapon-skill racials were **removed** in Classic+ Forever; all Alliance PvE races sit within `~0.5%–1.5%`:
- **Alliance #1 (Burst & Energy Efficiency) — Gnome:** `Eureka! [sp=1259812]` (`-10%` Energy cost + `+10%` non-periodic ability damage for `8s`, 2m CD — align with `90+` Energy & `Blade Flurry` / `Thistle Tea`!) + `Expansive Mind [sp=20591]` (`+5%` max Energy, reducing `Thistle Tea` overcap waste!) + `Engineering Specialization [sp=20593]` (`-20%` Engineering misfire) + `Escape Artist [sp=20589]`. `#1` Council of Thorns (`Ellie Vate`) is Gnome.
- **Alliance #2 (On-Demand Crit) — Night Elf:** `Elune's Light [sp=1259799]` (`+10%` ALL Crit for `15s`, 3m CD, off-GCD, usable in Stealth without breaking it — **never cast `Cold Blood` during `Elune's Light`**, as `default.apl.json` enforces) + `Quickness [sp=20582]` (`+1%` Dodge & `+2%` movespeed) + `Shadowmeld [sp=20580]`.
- **Alliance #3 (Sustained Haste & Elementals) — High Order Skyborne:** Passive `Wind Blessed [sp=1259710]` (`+2%` melee haste, scaling multiplicatively with SnD & BF + speeding up poison/Crusader/WF procs!) + `Elemental Insight [sp=1259707]` (`+5%` dmg vs. Elementals — massive on `Bandalar`, `Well of Sorrow`, `Amethrax`).
- **Strong Alliance Alternatives:** **Human** (`Ruthless [sp=20597]` `+1%` ALL Crit + `Will to Survive [sp=1259718]` stun removal), **Dwarf** (`Artisan's Precision [sp=1259719]` `+1%` ALL Hit + `Big Game Hunter [sp=1259721]` `+5%` vs. Beasts + `Stoneform [sp=20594]` `-10%` physical damage taken & Bleed/Poison/Disease cleanse).

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype | Hyjal Summit (20m, `N=260`) | Barrow Deeps (10m, `N=168`) | Combined (`N=428`) | `#1` Parses Won | Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`21/30/0`** | **Combat Venom** (`5/5 Flash of Steel` + `Venom`, no AR) | **`210 / 260` (`80.8%`)** | **`133 / 168` (`79.2%`)** | **`343 / 428` (`80.1%`)** | **`20 / 22` (`90.9%`)** | **Uncontested Raid Meta BiS** |
| **`16/35/0`** | **Deep Combat AR** (`5/5 Hack and Slash` + `Adrenaline Rush`) | `50 / 260` (`19.2%`) | `31 / 168` (`18.5%`) | `81 / 428` (`18.9%`) | `2 / 22` (`9.1%`) *(Gharalis, Nythus)* | Situational burst/no-poison alt |
| **`13/33/5` / `12/34/5`** | **Combat Backstab** (`Puncturing Wounds` + `Opportunity`) | `0 / 260` (`0.0%`) | `3 / 168` (`1.8%`) *(all on Well of Sorrow)* | `3 / 428` (`0.7%`) | `0 / 22` (`0.0%`) | **Deprecated** — play Assa/Sub w/ daggers |
| *Unparsed (`?`)* | *Missing talent snapshot* | `0 / 260` | `1 / 168` (`0.6%`) | `1 / 428` (`0.2%`) | — | — |

---

### Build A (Meta BiS — `80.1%` Top-20): `21/30/0` Combat Venom

**Wowsims/Guide Reference String:** `00530320241001-320013220201232115`

- **Assassination (21 points):**
  - Core (14 pts): `5/5 Malice [sp=14138]`, `3/3 Ruthlessness [sp=14156]`, `3/3 Improved Slice and Dice [sp=14165]`, `2/2 Lethality [sp=14128]`, **`1/1 Venom [sp=1329328]`**.
  - **7 Flex Points in Tiers 3–4 (3 proven `#1` live variants!):**
    1. **Standard Balanced (`#1` Council — `Ellie Vate` & Wowsims Preset):** `2/2 Vigor [sp=14983]` + `4/5 Vile Poisons [sp=16513]` + `1/1 Cold Blood [sp=14177]`. Best all-rounder for 2–3 minute fights and Gnome `Eureka!` / `Thistle Tea` pooling.
    2. **Garrote / Riposte Cleave (`#1` Bandalar — `Pry Malice`):** `1/2 Vigor` + **`1/1 Blood Splatter [sp=1329256]`** (`+6s` Garrote = 24s / 8 ticks!) + `4/5 Vile Poisons` + `1/1 Cold Blood`. Maximizes `Vanish → Garrote` damage on bosses with add phases (`4,573` Garrote dmg on `#1` Bandalar).
    3. **Long-Fight Sustained Poison (`#1` The Wild King — `Zul Gani`, `4:27` kill):** `2/2 Vigor` + **`5/5 Vile Poisons`** + **`0/1 Cold Blood`**. On `4m+` fights, the 5th point in `Vile Poisons` (`+4%` permanent poison damage across `~180` poison hits/ticks) outperforms `Cold Blood` (only 1–2 guaranteed crits).
- **Combat (30 points):**
  - Core (25 pts): `3/3 Coup de Grace [sp=14162]`, `2/2 Efficient Strikes [sp=13732]`, `3/3 Precision [sp=13705]`, `2/2 Endurance [sp=13742]`, `1/1 Flawless Execution [sp=1310711]`, `2/2 Weapon Expertise [sp=30919]`, `3/3 Aggression [sp=18427]`, `2/2 Dual Wield Specialization [sp=13715]`, `1/1 Blade Flurry [sp=13877]`, **`1/5 Hack and Slash [sp=13960]`**, **`5/5 Flash of Steel [sp=1329284]`**.
  - **5 Pathing / Utility Points in Tiers 2–3:**
    - *Sim / `#1` Council / `#1` Wild King:* `1/3 Deflection [sp=13713]` + `2/2 Improved Sprint [sp=13743]` + `2/2 Composure [sp=1329265]` (`-20` Energy `Poised` opener + root-break Sprint!).
    - *`#1` Bandalar Variant:* `3/3 Deflection` + `1/1 Riposte [sp=14251]` + `1/2 Composure` (off-GCD `150%` weapon-dmg Riposte proc if tanking/cleaving stray adds).

### Build B (Alternative — `18.9%` Top-20): `16/35/0` Deep Combat (`Adrenaline Rush`)

**Wowsims/Guide Reference String:** `00530320201-3200132202012321551`

- **Assassination (16 points):** `5/5 Malice`, `3/3 Ruthlessness`, `3/3 Improved Slice and Dice`, `2/2 Vigor`, `2/2 Lethality`, `1/1 Cold Blood`.
- **Combat (35 points):** Same 30 points as Build A, PLUS **`+4` points in `Hack and Slash` (`5/5` total: `5%` Sword/Axe extra swing, `5%` Fist/Dagger crit, `15%` Mace ArPen)** and **`1/1 Adrenaline Rush [sp=13750]`**.
- **When to Swap to `16/35/0`:**
  - **Poison-immune encounters** (where `Venom` + `Vile Poisons` lose all value!).
  - **Ultra-fast sub-90s speedkills or burst-burn fights** (`Gharalis the Abyssal` `3345`, `Nythus the Dreambound` `3348`, `Old Gloomlurker` `3338` where `16/35/0` rises to `40%` adoption, and `Umbrinoth` `3488` where `16/35/0` ties `21/30/0` at `4/8` each due to 8:26 duration allowing **2× `Adrenaline Rush`**!), OR if dual-wielding a **Mace** (`Persuader`, `Deepscar Knucklebreaker`) to unlock the full **`15%` global armor ignore** from `5/5 Hack and Slash`.

### Utility Flex: `2/2 Improved Expose Armor [sp=14168]`
- Only take `2/2 Improved Expose Armor` (dropping `2/2 Vigor` or `2` pts of `Vile Poisons`) if your 10-man Barrow Deeps raid has **zero Warriors** applying `Sunder Armor [sp=11597]` (`-2,250` armor = identical to 5-CP `Expose Armor [sp=11198]`). At 2/2, `Expose Armor` drops from `25 → 15` Energy and refunds **2 Combo Points** when cast at 5 CP!

---

## 3. Rotation, Cooldowns & Translated Sim APL

**Authoritative Sim APL:** [`wiki/apls/rogue/dps/default.apl.json`](../apls/rogue/dps/default.apl.json) *(shared across all Rogue specs via `valueVariables`; for Combat, `Use Slice and Dice = true`, `Use Backstab = false` [SS] or `true` [BS], `Start In Stealth = false`, `Use Vanish for Damage = true`, `Use Expose Armor = false`)*.

### A. Pre-Pull & Opener

| Timing | Wowsims Forever APL (`default.apl.json`) | Live `#1` Raid Execution (`21/30/0` Combat Venom) |
| :--- | :--- | :--- |
| **`-3.0s`** | Cast `Blade Flurry [sp=13877]` *(pre-pull to refill Energy to 100 & regain `Poised`)* | **Pure ST only:** Pre-pull `Blade Flurry` at `-2.5s` to `-3.0s`. **Any add/cleave fight (`Bandalar`, `Council`, `Wild King`, `Umbrinoth`):** **HOLD `Blade Flurry`** for actual 2-target uptime! |
| **`-1.0s`** | Drink `Major Frenzy Potion [item=250943]` *(or on pull with BF)* | Pop `Major Frenzy Potion [sp=1251940]` (`+80` AP, 30s) or pre-buff `Potion of Beast Slaying [sp=1252559]` (on Beast bosses). Start at full Energy with **`Poised [sp=1328826]` active** (`-15` to `-20` Energy cost on first cast!). |
| **`0.0s` (Pull)** | `Sinister Strike [sp=11294]` (`40 → 20` Energy via `Poised`+`Composure`) | **`Sinister Strike [sp=11294]`** (1 CP, consumes `Poised` discount!) → immediately **`Shank [sp=1329549]`** (`+35` net Energy + activates **`Venom [sp=1310703]`** for `6s`!) |
| **`+1.5s–2.5s`** | `Slice and Dice [sp=6774]` (1–2 CP = `13.05s–17.40s`) | **`Slice and Dice [sp=6774]`** at **1–2 CP** (never delay SnD to 5 CP!) |
| **`+3.0s–5.0s`** | `Vanish [sp=1857]` → `Garrote [sp=11290]` *(when `Garrote` not active, CP `<5`, Energy `≥50`, `t ≥ 1s`)* | **`Vanish [sp=1857]` → `Garrote [sp=11290]`** (free `1` CP + `18s–24s` armor-ignoring critting bleed; safe once tanks establish initial snap threat!). If `16/35/0`: cast **`Adrenaline Rush [sp=13750]`** once SnD is active and Energy `≤50` (paired with `Elune's Light [sp=1259799]`). |
| **`+5.0s+`** | Build to `5 CP` → `Cold Blood [sp=14177]` + `Eviscerate [sp=11300]` | Build to `5 CP` with `Sinister Strike` (weaving `Shank` every `8.0s`!), fire **`Cold Blood [sp=14177]` + `Eviscerate [sp=11300]`** (costs only `15–20` Energy!), then `Thistle Tea [item=7676]` when Energy `≤15` (or `≤25` under `Eureka!`). |

### B. Translated Single-Target Priority List (`default.apl.json` — Combat Path)

1. **`Expose Armor [sp=11198]`** *(ONLY if raid has zero Sunder Armor)*: Refresh at `5 CP` when remaining duration `≤16s` (blocks other finishers while low).
2. **Offensive `Vanish [sp=1857]` → `Garrote [sp=11290]`**: Once `t ≥ 1.0s`, `Garrote` is not active on target, CP `< 5`, and Energy `≥ 50` (cast `Garrote` immediately out of `Vanish` so auto-attacks resume on the same beat). *Caution: Never burn `Vanish` on pull if you will need it for threat drop or mechanic immuning!*
3. **`Blade Flurry [sp=13877]`**: Cast on CD on pure single target (or hold briefly for guaranteed 2-target cleave windows); align with **`Elune's Light [sp=1259799]`**, **`Eureka! [sp=1259812]`**, and **`Major Frenzy Potion [item=250943 / sp=1251940]`**!
4. **On-Use Trinkets & `Major Frenzy Potion [sp=1251940]`**: Autocast on-use trinkets once `Slice and Dice [sp=6774]` is active; align `Major Frenzy Potion` with `Blade Flurry` (2m CD sync!).
5. **Gnome `Eureka! [sp=1259812]` Pooling Gate**: When `Eureka!` is ready (and aligned with `Adrenaline Rush` if `16/35/0`, or ready anytime in `21/30/0`), **pool Energy to `≥90`** before firing `Eureka!` so you cram 3–4 discounted, `+10%` amplified casts into the 8s window.
6. **`Shank [sp=1329549]` on Cooldown (`≤80` Energy)**: Cast EVERY `8.0s` whenever Energy `≤80` (prevents capping `+35` net Energy and maximizes **`Venom [sp=1310703]` uptime toward `70–75%`**!). Never delay `Shank` at low Energy.
7. **`Adrenaline Rush [sp=13750]` (`16/35/0` only)**: Cast when `Slice and Dice` is active and Energy `≤50` (strict-sequence with `Elune's Light [sp=1259799]` if ready).
8. **`Thistle Tea [item=7676 / sp=9512]`**: Drink when Energy `≤15` (`≤25` during `Eureka!` or final `20s` of fight) and CP `<5` (or `Eureka!` active). **Never drink `Thistle Tea` during `Adrenaline Rush`** (guaranteed Energy cap!) — wait until right after AR fades or sync with `Blade Flurry` + `Major Frenzy Potion` in `21/30/0`.
9. **`Slice and Dice [sp=6774]` (Rank 2 — Highest Finisher Priority)**:
   - Refresh at **`1+ CP`** when remaining duration reaches `≤0s` (`At or Below SnD Clipping Threshold`) and `remainingTime > 6s`.
   - **Why 1–2 CP SnD beats 5 CP SnD:** Because `Slice and Dice` gives `6s` base + `3s/CP` (`×1.45` with `3/3 Imp SnD`), **1 CP buys `13.05s` (`13.05s/CP`)**, whereas each additional CP only adds `4.35s`! Spending `1–2 CP` on SnD frees far more Combo Points for `15–20`-Energy `5-CP Eviscerates` — especially when `Ruthlessness [sp=14156]` (`60%`) refunds 1 CP immediately after your `Eviscerate`!
   - *Safety Guard (`SnD Fall Imminent`):* Hold `Eviscerate` if `SnD ≤ 2s` and you lack Energy to both finish and immediately rebuild SnD.
10. **`Cold Blood [sp=14177]` + `Eviscerate [sp=11300]` (or Book Rank 9 `[sp=31016]`):**
    - Fire `Cold Blood` (off-GCD) strictly on a **`5 CP` `Eviscerate`** (never while Night Elf `Elune's Light` is active, and never when SnD is about to drop).
    - Cast `Eviscerate` at **`5 CP`** (or **`4+ CP`** if Combat Backstab, or **`3+ CP`** in the final `6s` before boss death!). With `Flawless Execution` (`20` Energy) + `5pc Grimstitch` (`15` Energy), `Eviscerate` is extraordinarily Energy-efficient.
11. **`Sinister Strike [sp=11294]` (Rank 8 — Filler Builder)**: Cast whenever CP `< 5` (unless pooling for Gnome `Eureka!` or holding for imminent `Slice and Dice` refresh). Never cap Energy (`≥75` Energy = dump immediately!).

### C. 2–3 Target Cleave & Trash Priority

- **2 Targets (`Bandalar` + Sapling, `Council of Thorns`, `Torment` twins, Trash duos):** Execute your exact single-target rotation while standing within melee range of both targets with **`Blade Flurry [sp=13877]`** active (`25` Energy, `15s` dur). Target the **lowest-armor** (or `Sunder Armor`-stacked) primary mob — because `Blade Flurry` strips the primary target's armor multiplier and re-applies the secondary target's armor, hitting a `Sundered` target boosts primary damage while still cleaving cleanly.
- **3+ Stacked Targets (Trash Packs, `Bandalar` Saplings, `Umbrinoth` Imps, `Council` Treants):** Rogues have **no native 3+ target AoE ability**, so Engineering and AoE trinkets are mandatory for speedruns and top parses:
  1. **`Blade Flurry [sp=13877]`** + **`Major Frenzy Potion [sp=1251940]`**
  2. **`Chained Essence of Eranikus [item=10455 / sp=12766]`** (`140` Nature AoE every `2s` for `20s` — `52.8 DPS` on `#1` Bandalar!)
  3. **`Goblin Sapper Charge [item=10646 / sp=13241]`** (off-GCD burst — `5,135` dmg on `#1` Bandalar!)
  4. **`Dense Dynamite [item=18641 / sp=23063]`** or **`SAF-T Clever Dynamite [item=260814 / sp=1269282]`** (`1m` CD)
  5. **`Oil of Immolation [item=8956 / sp=11350]`** (`50` Fire AoE every `3s` for `15s`, separate cooldown category `79`, does NOT share Potion CD! Used by `#1` Bandalar for `655` free AoE damage!)
  6. **`Smokey's Lighter [item=13171 / sp=17283]`** (`210` Fire cone, **2× vs Plants** on `Council of Thorns`!)

### D. Live `#1` Deep-Dive Benchmark Reference (`2026-12-30`)

| Metric | `#1` Bandalar (`Pry Malice`, `100.6s`, `1,357.8 DPS`) | `#1` Council (`Ellie Vate`, `173.7s`, `1,162.9 DPS`) | `#1` Wild King (`Zul Gani`, `266.8s`, `1,166.7 DPS`) |
| :--- | :---: | :---: | :---: |
| **Spec / Tier** | `21/30/0` (Blood Splatter) · **5pc Grimstitch** | `21/30/0` (2/2 Vigor, Gnome) · **4pc Darkmantle** | `21/30/0` (5/5 Vile, 0 CB) · **4pc Darkmantle** |
| **Weapons + Stones** | `Vis'kag` (`+8` Dense) / `Rumination` (`+2%` Elem) | `Deathbringer` (`+2%`) / `Stormwraith's Talon` (`+2%`) | `Dal'Rend's` (`+2%`) / `Felstriker` (`+2%`) |
| **Melee Auto Share** | `28.72%` (`389.9 DPS`, `43.7%` crit) | `29.58%` (`344.0 DPS`, `42.7%` crit) | `32.05%` (`374.0 DPS`, `47.0%` crit) |
| **Sinister Strike `[11294]`** | `17.99%` (`35` casts, **`20.9 CPM`**, `45.2%` crit) | `17.07%` (`56` casts, **`19.3 CPM`**, `37.5%` crit) | `19.04%` (`81` casts, **`18.2 CPM`**, `38.8%` crit) |
| **Eviscerate `[11300]`** | `10.44%` (`6` casts, `3.6 CPM`, `80.0%` crit) | `11.06%` (`13` casts, `4.5 CPM`, `38.5%` crit) | `14.79%` (`22` casts, **`4.9 CPM`**, `50.0%` crit) |
| **Deadly IV + Instant VI** | `8.29% + 4.53% =` **`12.82%`** (`174.0 DPS`) | `8.19% + 6.60% =` **`14.79%`** (`171.9 DPS`) | `9.94% + 6.41% =` **`16.35%`** (`190.7 DPS`) |
| **Windfury Totem `[10610]`** | `4.29%` (`58.2 DPS`) | `8.65%` (`100.6 DPS`) | `8.83%` (`103.0 DPS`) |
| **Blade Flurry `[1230700]`** | **`8.65%`** (`1` cast, `117.5 DPS`, `14.9%` up) | **`11.06%`** (`2` casts, `128.7 DPS`, `17.3%` up) | `1.34%` (`1` cast, `15.6 DPS`, `5.6%` up) |
| **Shank `[1329549]` & Venom Up** | `11` casts (**`6.6 CPM`**) · **`65.7%` Venom** | `20` casts (**`6.9 CPM`**) · **`69.2%` Venom** | `33` casts (**`7.4 CPM`**) · **`72.7%` Venom** |
| **Slice and Dice `[6774]`** | `4` casts (`2.4 CPM`) · **`84.5%` uptime** | `12` casts (`4.1 CPM`) · **`86.5%` uptime** | `20` casts (`4.5 CPM`) · **`94.9%` uptime** |
| **Vanish + Garrote `[11290]`** | `2` Garrotes (**`53.7%` up**, `45.5 DPS`, `55.6%` crit!) | `1` Garrote (`10.4%` up, `6.2 DPS`) | `1` Garrote (`6.8%` up, `4.1 DPS`) |
| **Explosives / Extra AoE** | `Sapper` (`51.1 DPS`) + `Chained Essence` (`52.8 DPS`) + `Oil of Immolation` (`6.5 DPS`) | `Dense Dynamite` ×2 (`16.7 DPS`) + `Sapper` (`14.0 DPS`) | `Sapper` (`15.0 DPS`) + `Dense Dynamite` ×2 (`9.6 DPS`) |

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Stat Priority & Wowsims EP Weights (`presets.ts`, `AP = 1.00`)

| Priority | Stat | Combat Sinister EP | Combat Daggers EP | Level-60 Conversion & Notes (`base_stats_auto_gen.go`) |
| :---: | :--- | :---: | :---: | :--- |
| **1** | **Main-Hand Weapon DPS** | **`10.57`** | `10.18` | Slow `2.6–2.9s` MH maximizes `Sinister Strike`, `Windfury`, and `Blade Flurry` hits. |
| **2** | **Hit Chance (to `8%` Ability Cap)** | **`2.42` / rating** | `2.35` | **`10` Hit Rating = `1%` Hit.** `3/3 Precision` supplies `3%` → need **`5%` (`50` Rating)** from gear (`4%` if Dwarf or 2pc Grimstitch!). |
| **3** | **Expertise (to `6.5%` Dodge Cap)** | **`2.55` / rating** | `2.21` | **`10` Expertise Rating = `1%` Expertise.** `2/2 Weapon Expertise` supplies `2%` → need **`4.5%` (`45` Rating)** from gear/flask to remove all boss dodges from behind. |
| **4** | **Weapon Skill (to `308` Soft Cap)** | *Huge* | *Huge* | Base `300` = `35%` glancing penalty on `40%` of white swings; **`305` = `15%`**, **`308` = `5%` floor** (`sim/core/target.go`). Rare in Phase 1 (racial weapon skills removed!). |
| **5** | **Hit Chance (`8% → 17%` Poison Cap)** | **`3.06` / `%` (`0.31`/r post-cap?)** → **`2.42` pre-cap** | `2.35` | Poisons roll on the **17% Spell Hit table**, and white auto hits benefit all the way to **`27%` DW cap** (also pushing up your White Crit Cap!). |
| **6** | **Flat Physical Damage** | **`7.97`** | `9.90` | `+1` flat weapon damage (`Elixir of Minor Force`, `Dense Sharpening Stone` `+8`). |
| **7** | **Off-Hand Weapon DPS** | **`2.93`** | `2.97` | `2/2 DW Spec` gives `100%` OH damage + `Shank` scales off OH weapon damage; faster OH (`1.5–2.1s`) boosts Deadly Poison + Crusader uptime. |
| **8** | **Agility** | **`1.96`** | `1.95` | `1 Agi = 1 AP + 0.0345% Melee Crit` (`28.99 Agi = 1%` Crit; **does NOT grant Poison Crit!**) + `2` Armor + Dodge. Scales with `Kings (+10%)`. |
| **9** | **Haste Rating** | **`1.72` / rating** | `1.70` | **`10` Haste Rating = `1%` Haste.** Multiplicative with `Slice and Dice (1.30×)` and `Blade Flurry (1.20×)`; accelerates autos, Poisons, WF, Crusader (does **NOT** increase Energy regen!). |
| **10** | **Crit Rating** | **`1.70` / rating** | `1.68` | **`14` Crit Rating = `1%` Crit.** Unlike Agility, **Crit Rating applies to BOTH Melee (200%/220% crit) AND Poisons (150% spell crit)!** |
| **11** | **Strength / Attack Power** | **`1.10` / `1.00`** | `1.10` / `1.00` | `1 Str = 1 AP` (`1.1 AP` with `Blessing of Kings`). |
| **12** | **Armor Penetration / Spell Piercing** | `0.41` / `0.19` | `0.43` / `0.21` | `5.92` ArPen = `1%` Armor ignored. |

### Exact Combat Table Caps & Crit Cap Formula (`sim/core/target.go`, `character_sheet.go`)

- **Yellow Ability Hit Cap:** **`8.0%`** (`5.0%` / `50` Hit Rating from gear after `3/3 Precision`; `4.0%` with `2pc Grimstitch` or Dwarf `Artisan's Precision`).
- **Expertise Soft Cap (Boss Dodge from Behind):** **`6.5%`** (`4.5%` / `45` Expertise Rating after `2/2 Weapon Expertise`). Never stack beyond `6.5%` (bosses cannot parry from behind).
- **Poison (Spell) Hit Cap:** **`17.0%`** (`14.0%` / `140` Hit Rating after `3/3 Precision`). With `5pc Grimstitch` + raid gear + `Accuracy` flask, Combat Rogues push close to `12–17%` Hit, massively amplifying `Venom` poison throughput.
- **Dual-Wield White Auto Hit Cap:** **`27.0%`** (`8%` base + `19%` DW penalty).
- **Boss Crit Suppression & White Crit Cap:**
  - Against Level 63 bosses (`baseSkillDiff = 15`), you suffer **`4.8%` Melee Crit Suppression** (`3.0%` base skill suppression + `1.8%` aura crit suppression).
  - `40%` of white swings are **Glancing Blows** (cannot crit). Thus your **White Crit Cap** is:
    ```text
    WhiteCritCap = 100% − 40% (Glance) − RemainingWhiteMiss% − RemainingDodge% + 4.8% (Suppression)
    ```
    At `10%` Hit and `6.5%` Expertise (capped): `WhiteCritCap = 100 − 40 − 17 − 0 + 4.8 = 47.8%` sheet crit! Pushing Hit past `8%` directly raises your White Crit Cap (crucial during `Elune's Light`, `Blackhand's Breadth`, or `Felstriker`!).

---

### Set Bonuses (`sim/common/forever/item_sets_auto_gen.go` & `items_sets.go`)

| Set | Pieces | Exact Forever Bonus & Spell IDs | Value Assessment |
| :--- | :---: | :--- | :--- |
| **`Grimstitch Armor`** *(Tier 1, 6-slot set: Head, Shoulder, Chest, Hands, Legs, Feet)* | **2pc** | **`+1.0%` Hit Chance** `[sp=1300956]` | Mandatory core stepping stone. |
| | **3pc** | Reduces `Kidney Shot` CD by `3s` `[sp=1301047]` | PvP / niche interrupt utility only. |
| | **4pc** | **`+24` AP** `[sp=1335843]` + **`+36` AP vs. Humanoids** `[sp=1301088]` (`+60` AP vs. Humanoids!) | Massive on the 9 Humanoid Phase 1 raid bosses! |
| | **5pc** | **Reduces `Eviscerate` and `Death Mark` Energy cost by `5`** `[sp=1301708]` | **BiS Endgame Target!** Stacks with `Flawless Execution` for **`15`-Energy Eviscerates**! Pair with off-piece `Thaloruun` (Head) or `Gloves of Stolen Divinity` (Hands). |
| **`Darkmantle Armor`** *(Dungeon Set 2 Reissue)* | **4pc** | **`Rogue Armor Energize [sp=27787 / 27788]`:** **`0.8 PPM`** on landed white swings (and **Windfury hits!**) to restore **`+20` Energy**. | **Exceptional Pre-BiS!** Holds up against partial T1 (used by `#1` Council & `#1` Wild King!) — keep `4pc Darkmantle` until you can equip **5pc `Grimstitch`**! |
| **`Devilsaur Armor`** *(Pre-Raid Crafted)* | **2pc** | `+2%` Hit + high Crit/AP on Hands `[15063]` + Legs `[15062]` | Pairs cleanly with `4pc Darkmantle` (Head/Shoulders/Wrist/Feet or Chest). |

---

### Phase 1 Raid BiS vs. Pre-Raid BiS Highlights (`db.json`, `sinister_ar.gear.json`, `sinister_venom.gear.json`, `#1` Logs)

| Slot | Phase 1 Raid BiS (5pc Grimstitch Core) | Pre-Raid BiS (4pc Darkmantle Core) | Key Notes / Swaps |
| :--- | :--- | :--- | :--- |
| **Head** | **Thaloruun, Crown of the Wild King `[278488]`** (`28` Str, `20` Agi, `21` Crit, `10` Exp) | Darkmantle Cap `[226829]` | Off-piece BiS! If missing `Thaloruun`, wear **`Grimstitch Mask [280877]`** + off-piece `Gloves of Stolen Divinity [280209]` (`#1` Bandalar setup!). |
| **Neck** | **Locket of Forbidden Love `[279498]`** (`10` Agi, `21` Crit, `10` Exp — Darlissa) | Mark of Fordring `[15411]` | Massive Expertise + Crit upgrade; chase ASAP. |
| **Shoulders** | **Grimstitch Spaulders `[280876]`** (`13` Str, `19` Agi, `14` Crit — Kathris) | Darkmantle Spaulders `[226826]` | `Spaulders of Lost Paths [278421]` swap vs. Elementals. |
| **Back** | **Eskhandar's Pelt `[18204]`** (`16` AP, `10` Hit, `14` Crit, `+15` AP vs. Humanoids) / **Omenfur Pelt `[278962]`** (`18` Agi, `13` Hit) | Cape of the Black Baron `[13340]` / Howler's Furs `[272414]` | `Eskhandar's Pelt` wins on Humanoids; `Omenfur Pelt` edges out non-Humanoids. |
| **Chest** | **Grimstitch Chestpiece `[280879]`** (`29` Agi, `16` Hit, `14` Crit — Valdrus) | Dawn Armor `[252483]` / Darkmantle Tunic `[226825]` | `Scarletfang Vest [278935]` is strongest non-tier chest. |
| **Wrist** | **Nightwarden Bindings `[278977]`** (`19` Agi, `15` Hit) / **Destructive Bindings `[278948]`** (`12` Str, `11` Agi, `11` Hit, `11` Haste) | Darkmantle Bracers `[226830]` | `Bands of the Abyss [278435]` swap on Undead (`Gharalis`, `Kathris`). |
| **Hands** | **Grimstitch Gloves `[280875]`** (`14` Str, `16` Agi, `14` Crit — Ravus) | Devilsaur Gauntlets `[15063]` | Off-piece BiS if wearing Tier Helm: `Gloves of Stolen Divinity [280209]` or `Talons of the Iron Raven [279503]`. |
| **Waist** | **Moonsplitter Cord `[278308]`** (`24` Agi, `10` Hit, `14` Crit — Anara) | Assassin's Waistguard `[272395]` | Tiny margin over `Assassin's Waistguard` (`Lover's Guile [278965]` close 2nd). |
| **Legs** | **Grimstitch Pants `[280872]`** (`19` Str, `22` Agi, `17` Hit — Sonya) | Devilsaur Leggings `[15062]` | `Dusksong Dungarees [278294]` if skipping 5pc (rare). |
| **Feet** | **Grimstitch Boots `[280878]`** (`24` Agi, `13` Hit — Stillwind) | Darkmantle Footpads `[226831]` | `Stillwater Striders [278930]` (conditional water boost on `Well of Sorrow`!). |
| **Rings** | **Band of Fallen Ambition `[280212]`** (`16` Str, `14` Agi, `16` Hit) + **The Uncertain Circle `[278945]`** (`20` Agi, `9` Exp) / **Loop of Lingering Echoes `[278433]`** (`38` AP, `14` Crit) | Don Julio's Band `[19325]` + Cutthroat's Signet `[272408]` | `The Uncertain Circle` is huge for hitting `6.5%` Expertise cap; `Loop of Lingering Echoes` gains bonus power in Haunted areas (`Kathris`). |
| **Main-Hand** | **Deathbringer `[17068]`** (`2.9s`, `51.6` DPS, `105–175` Shadow Bolt proc — Onyxia) / **Vis'kag `[17075]`** (`2.6s`, Fatal Wound) / **Yjn'raathma `[278224]`** (`2.6s`, `11` Hit, Snowy proc) | Persuader `[22384]` (`2.8s` Mace) / Dal'Rend's Sacred Charge `[12940]` (`2.8s` Sword) | **Slow MH (`2.6–2.9s`) is king!** Situational BiS swaps: **`Deepscar Knucklebreaker [278555]`** (`2.7s` Mace, `+42` AP vs. Humanoids + Mace ArPen!) and **`Dreadmire Hatchet [278227]`** (`2.7s` Axe, `+42` AP vs. Elementals!). |
| **Off-Hand** | **Rumination `[278218]`** (`2.5s` Sword, `24` AP, 50% miss retry!) / **Stormwraith's Talon `[278220]`** (`2.1s` Fist, `11` Exp, `7` Crit) / **Eskhandar's Left Claw `[18202]`** (`1.5s` Fist, bleed proc) | Flurry Axe `[871]` (`1.5s` Axe) / **Felstriker `[12590]`** (`1.7s` Dagger, 3s 100% hit+crit proc!) | **Fast OH (`1.5–2.1s`) shines in `21/30/0` Venom** (`sinister_venom.gear.json` uses `Eskhandar's Left Claw`; `#1` Council used `Stormwraith's Talon`; `#1` Wild King used `Felstriker` OH!). `Rumination` excels in `16/35/0` & slow-OH `Shank` bursts (`#1` Bandalar). |
| **Ranged** | **Crystalstring Hornbow `[278666]`** (`14` AP, `11` Hit — Chillhowl) / **Wraithfang Knives `[278260]`** (`10` AP, `11` Hit, `+9` AP vs. Undead) | Satyr's Bow `[18323]` / Blackcrow `[12651]` / Precisely Calibrated Boomstick `[2100]` | `Dragonslayer's Javelin [228165]` vs. Dragonkin (Onyxia). |

---

### Live Top-20 Trinket Adoption Table (`2026-12-30` — Hyjal `N=260` & Barrow Deeps `N=168`)

| Trinket | Item ID | Forever Effect (`db.json` & `tooltips.json`) | Hyjal (`N=260`) | Barrow (`N=168`) | Combined (`N=428`) | Best Bosses / Swap Trigger |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **Heart of Wyrmthalak** | `[22321]` | `1.95 PPM` `Flame Lash [sp=27655]` (`112–168` Fire dmg) + `13` FR | **`195` (`75.0%`)** | **`137` (`81.5%`)** | **`332` (`77.6%`)** | **Default Slot 1 BiS** across nearly all 22 bosses (`20/20` on Time-Lost Battalion!). |
| **Darkmoon Card: Maelstrom** | `[19289]` | `1.0 PPM` `200–300` Nature dmg (`2×` vs. Aquatic) | `76` (`29.2%`) | **`65` (`38.7%`)** | **`141` (`32.9%`)** | Default Slot 2 on non-Humanoid/non-Undead bosses (`Well of Sorrow`, `Old Gloomlurker`, `Nythus`, `Amethrax`, `Torment`). |
| **Royal Seal of Eldre'Thalas** | `[18465]` | `+10` Hit Rating (`1%`), `+15` NR, **`+45` AP vs. Humanoids** *(Rogue-only!)* | **`73` (`28.1%`)** | `30` (`17.9%`) | **`103` (`24.1%`)** | **Mandatory Swap on all 9 Humanoid bosses** (`50–65%` adoption; `#1` on **8 bosses** incl. `Bandalar`, `Council`, `Wild King`, `Tangleclaw`, `Sonya`!). |
| **Cleansed Vilebranch Medallion** *(Alliance Hinterlands Quest)* | `[270275]` | `+14` AP, `+7` Hit Rating, **`+28` AP in Forest/Grasslands** (`42` AP total!) | **`66` (`25.4%`)** *(Forest/Grassland slot)* | `7` (`4.2%`) | **`73` (`17.1%`)** | **Outdoor Hyjal Forest/Grassland bosses** (`Sylvestris` `12/20`, `#1` on `Sylvestris`, `Ala'ro`, `Stillwind`, `Kathris`, `Nythus`!). |
| **Blackhand's Breadth** | `[13965]` | `+1%` Crit + Use (5m CD): `+5%` Crit debuff on target for `20s` | `24` (`9.2%`) | `31` (`18.5%`) | `55` (`12.9%`) | Short burst kills (`Ancient of Decay`, `Amethrax`, `Del'lynar`, `Well of Sorrow`, `Nythus`). |
| **Hand of Justice** | `[11815]` | `+12` AP + `1%` (`3%` vs. Dwarves, `2s` ICD) extra MH swing | `15` (`5.8%`) | `29` (`17.3%`) | `44` (`10.3%`) | Strong pre-BiS / fallback (`Khalith` `#1`, `Torment`, `Umbrinoth`). |
| **Seal of the Dawn** | `[13209]` | **`+78` AP vs. Undead** | **`38` (`14.6%`)** | `0` (`0.0%`) | `38` (`8.9%`) | **Mandatory BiS on Undead:** **`18/20` (`90%`) on `Gharalis`** and **`20/20` (`100%`) on `Kathris`** (`#1` on both!). |
| **Highborne Research Tablet** | `[260205]` | `2.95 PPM` `69–81` Arcane dmg (`2×` vs. Naga/Satyrs) | `14` (`5.4%`) | `14` (`8.3%`) | `28` (`6.5%`) | Strong fast-proc swap (`#1` on `Khalith`!). High proc synergy with `Blade Flurry` / fast OH. |
| **Chained Essence of Eranikus** | `[10455]` | Use (10m CD): `140` Nature AoE every `2s` for `20s` | `8` (`3.1%`) | `5` (`3.0%`) | `13` (`3.0%`) | **AoE Parse King!** `#1` on **`Bandalar`** (`5/20`), `Council` (`3/20`), and **`Umbrinoth`** (**`5/8 = 62.5%`**, `#1`!). |
| **Wild God's Favor** | `[278487]` | **`+90` AP vs. Beasts** + `+20` NR *(drops off Valdrus Blackthorne)* | `1` (`0.4%`) | **`7` (`4.2%`)** | `8` (`1.9%`) | **BiS vs. Beasts (`Chillhowl` `6/20 = 30%`)**; adoption capped only by Valdrus drop rarity. |
| **Behemoth Bones** | `[280065]` | `+34` AP + Use (5m CD): `480–530` self + ally heal | `5` (`1.9%`) | `2` (`1.2%`) | `7` (`1.6%`) | Solid static AP + progression survivability fallback. |
| **Gnomish Battle Chicken** | `[10725]` | Use (30m CD): Summons chicken that casts **`+5%` party attack speed** (`Battle Squawk [sp=23060]`) | `3` (`1.2%`) | `1` (`0.6%`) | `4` (`0.9%`) | **Raid Speedrun & `#1` Tech (`12/180` live logs)!** Won `#1` on `Priestess of the Eclipse` (`1,235.2 DPS`). |
| **Right Tusk of Umbrinoth** | `[280573]` | `+11` Expertise Rating (`1.1%`) + **`368–416` Shadowflame proc vs. Demons** | `0` (`0.0%`) | `2` (`1.2%`) | `2` (`0.5%`) | **Demon Boss BiS (`Umbrinoth` `#1`!)** & Expertise cap piece on `Torment`. |
| **Smokey's Lighter** | `[13171]` | Use (90s CD): `210` Fire cone (**`2×` vs. Plants!**) | `2` (`0.8%`) | `0` (`0.0%`) | `2` (`0.5%`) | Niche AoE swap on **`Council of Thorns`** (`2/20`, 2× dmg vs. Plant treants!). |
| **The Hanging Thread** | `[278939]` | `+30` AP, `+10` Sta, `+15` SR + Use: negates next Knockback | `0` (`0.0%`) | `2` (`1.2%`) | `2` (`0.5%`) | Anti-knockback uptime tech (`Well of Sorrow`, `Del'lynar`). |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (`db.json` & Verified `#1` Gear Logs)

| Slot | BiS Enchant | Enchant ID / Spell ID | Alternative / Notes |
| :--- | :--- | :---: | :--- |
| **Head** | **Lesser Arcanum of Voracity** (`+8` Agi) or **Arcanum of Rapidity** (`+1%` Attack Speed) | `[ench=1508]` / `[ench=2543]` | `#1` Bandalar & `#1` Council ran `+8 Agi [1508]`; `#1` Wild King ran **double `Attack Speed +1% [2543]`** (Head + Legs) — very close, `Rapidity` shines with `21/30/0` Venom + `Felstriker`/WF! |
| **Neck** | **Enchant Necklace - Agility** (`+5` Agi) | `[ench=904 / sp=1249059]` | New Classic+ Forever neck enchant — **100% of `#1` logs have it!** Flag empty neck slots. |
| **Shoulders** | *(No DPS shoulder enchant in Phase 1)* | — | `#1` Council ran `+5` Shadow Resistance `[ench=2487]` (free mitigation). |
| **Back** | **Enchant Cloak - Agility** (`+5` Agi) | `[ench=7667 / sp=1219587]` | Forever vendor recipe (`+5` Agi beats Vanilla `+3` Agi). **3/3 `#1` logs run `[ench=7667]`.** |
| **Chest** | **Enchant Chest - Greater Stats** (`+4` All Stats) | `[ench=1891 / sp=20025]` | Budget: `Stats +3 [ench=928]` or `Forceful Rugged Armor Kit [ench=8491]` (`+10` AP, `+40` Armor — also usable on Legs!). |
| **Wrist** | **Enchant Bracer - Superior Agility** (`+9` Agi) | `[ench=7656 / sp=1248599]` | Forever custom bracer enchant — **3/3 `#1` logs run `[ench=7656]`.** |
| **Hands** | **Enchant Gloves - Greater Agility** (`+10` Agi) | `[ench=8206 / sp=20012]` | Buffed from `+7` to **`+10` Agi** in Forever! **3/3 `#1` logs run `[ench=8206]`.** |
| **Legs** | **Lesser Arcanum of Voracity** (`+8` Agi) or **Arcanum of Rapidity** (`+1%` Speed) | `[ench=1508]` / `[ench=2543]` | Budget: `Forceful Rugged Armor Kit [ench=8491]` (`+10` AP, `+40` Armor — used by `#1` Council on pre-BiS Devilsaur legs). |
| **Feet** | **Enchant Boots - Speed** (`+8%` Run Speed) | `[ench=8737 / sp=1328948]` | **3/3 `#1` logs AND Wowsims BiS run `Speed [ench=8737]`!** Uptime beats `+7 Agi [ench=1887]` on real raid movement. |
| **Main-Hand** | **Enchant Weapon - Crusader** (`1.0 PPM`, `+100` Str + heal, 15s) | `[ench=1900 / sp=20034]` *(buff `[20007]`)* | **Mandatory MH BiS** (`51.7%–57.0%` `Holy Strength` uptime across all 3 `#1` logs!). |
| **Off-Hand** | **Enchant Weapon - Crusader** (preferred) or **Enchant Weapon - Agility** (`+15` Agi) | `[ench=1900]` / `[ench=2564 / sp=23800]` | **3/3 `#1` logs ran Double `Crusader [ench=1900]`** (MH + OH procs stack independently to `+200` Str!). `+15` Agi (`[ench=2564]`) is a close OH alternative on fast `1.5s` Fist/Daggers (`sinister_venom.gear.json`). |

---

### Weapon Imbues: Poisons + Stones + Windfury Stacking Rules

1. **ALL THREE STACK SIMULTANEOUSLY ON BOTH WEAPONS:**
   - **Slot A (Temporary Weapon Stone):**
     - **Standard BiS:** **`Elemental Sharpening Stone [item=18262 / ench=2506]`** (`+2%` Crit — works on Swords, Axes, Daggers, Fists, **AND Maces** in Classic+ Forever!).
     - **Slow-MH / High-Crit Alternative:** **`Dense Sharpening Stone [item=12404 / ench=1643]`** (`+8` weapon dmg, bladed weapons — used on MH `Vis'kag` by `#1` Bandalar!) or **`Dense Weightstone [item=12643 / ench=1703]`** (`+8` weapon dmg, Maces).
   - **Slot B (Rogue Poison Imbue):**
     - **`21/30/0` Combat Venom (Meta):** **MH = `Instant Poison VI [item=8928 / sp=11337]`** · **OH = `Deadly Poison IV [item=8985 / sp=11354]`**. *(Why: `Venom` lifts OH Deadly proc rate to `50%` so 5-stack DP never drops, while MH's extra attacks from SS/Evis/WF/Sword-Axe procs trigger `40%`-chance Instant Poisons!)*
     - **`16/35/0` Deep Combat AR:** **MH = `Deadly Poison IV`** · **OH = `Instant Poison VI`** *(unless wielding a `1.5s` OH like `Eskhandar's Left Claw` that never drops 5-stack DP)*.
   - **Slot C (Raid Aura):** **`Windfury Totem [sp=10614 / hit 10610]`** — raid aura, never overwrites stones or poisons!

---

### Full Consumables Matrix (Cross-Checked Against `#1` Raid Buffs — [Global Consumables Guide](../mechanics/consumables-and-enchants.md))

| Category | BiS Consumable(s) | Item ID / Exact Buff Spell ID | Effect & Stacking Rules |
| :--- | :--- | :---: | :--- |
| **Raid Flask** *(Hyjal & Barrow ONLY!)* | **Flask of Natural Aggression** *(Live BiS — `30/180` logs!)*<br>**Flask of Natural Accuracy** *(Hit/Poison-Hit BiS — `6/180` logs!)*<br>*DB/Sim-only (`0/180` live):* `Natural Precision` / `Natural Swiftness` | `[item=274274 / sp=1293741]`<br>`[item=274273 / sp=1293740]`<br>`[item=274275 / sp=1293742]` · `[item=274276 / sp=1293743]` | All give `+30` Sta + raid-only rating (`2h`) inside **Mount Hyjal, Hyjal Summit & The Barrow Deeps**:<br>• **`Aggression` (`30/180` live):** **`+2%` ALL Crit (Melee, Ranged & Poison Crit)** *(used by `#1` Bandalar & `#1` Wild King)*<br>• **`Accuracy` (`6/180` live):** **`+2%` Physical & Spell/Poison Hit** *(used by `#1` Council)*<br>• *`Precision` (`+2%` Expertise) & `Swiftness` (`+2%` Haste) exist in game DB / sim presets (`0/180` live sightings — live top parses overwhelmingly run `Aggression` or `Accuracy`!)*<br>*(Note: Natural Flasks do **NOT** grant combat rating in Onyxia's Lair — Stamina only there; `Flask of the Titans [item=13510 / sp=17626]` is strictly tank survivability.)* |
| **Agility Elixir** | **Elixir of the Mongoose** | `[item=13452 / sp=17538]` | `+25` Agi + **`+2%` Melee AND Spell/Poison Crit** (1h). Mandatory (`3/3` `#1` logs). |
| **Strength Buff** | **Juju Power** or **Elixir of Greater Strength** | `[item=12451 / sp=16323]`<br>`[item=9206 / sp=11405]` | `Juju Power`: `+30` Str (30m, `#1` Council). `Greater Strength`: `+25` Str (1h, `#1` Bandalar & `#1` Wild King). Do not stack with each other. |
| **AP Buff** | **Juju Might** or **Winterfall Firewater** | `[item=12460 / sp=16329]`<br>`[item=12820 / sp=17038]` | `Juju Might`: `+40` AP (10m). **`Winterfall Firewater`: `+35` AP (30m) — used by `3/3` `#1` logs** for duration reliability. |
| **Blasted Lands** | **Ground Scorpok Assay** (or **R.O.I.D.S.**) | `[item=8412 / sp=10669]`<br>`[item=8410 / sp=10667]` | `+25` Agi (`Strike of the Scorpok`, `#1` Bandalar) or `+25` Str (exclusive 1h buff). |
| **Flat Dmg Elixir** | **Elixir of Minor Force** | `[item=247755 / sp=1245249]` | `+1` Physical Damage (1h, non-conflicting `Physical Damage` elixir slot — in Wowsims `DefaultConsumables`!). |
| **Defensive Elixir** | **Elixir of the Phalanx** / **Greater Fortitude** | `[item=250329 / sp=1250920]`<br>`[item=250335 / sp=1250931]` | `Phalanx`: `+400` HP + `+500` Armor (1h, `#1` Bandalar & `#1` Wild King). Non-conflicting `Health` slot. |
| **Stat Food** | **Swiftstrike Steak** / **Flank au Poivre** (`+20` Agi)<br>*Alt:* **Mightfish Steak** / **Poached Sunscale Salmon** (`+40` AP) | `[item=250072 / 250069]` → **`Well Fed [sp=1248420]`**<br>`[item=13934 / 13932]` | **`+20` Agi (`Well Fed [sp=1248420]`) is universal BiS (`3/3` `#1` logs!)** (`+22` Agi w/ Kings = `22` AP + `0.76%` Crit > `40` AP). **Audit trap:** Never confuse `Well Fed XP Boost [sp=1243969]` with stat food! |
| **Bonus Food Proc** | **Dragonbreath Chili** | `[item=12217 / sp=15852]` *(dmg `[15851]`)* | Stacks with Stat Food! Free Fire breath procs on melee hits (`3/3` `#1` logs: `2.2–7.7 DPS`). |
| **Combat Potions** *(2m shared CD)* | **Major Frenzy Potion** (Default)<br>**Potion of Beast Slaying** (Beast bosses)<br>**Potion of Demon Slaying** (Demon bosses) | `[item=250943 / sp=1251940]`<br>`[item=250955 / sp=1252559]`<br>`[item=9224 / sp=11406]` | `Major Frenzy`: `+80` AP for `30s` (`20/180` live logs; `3/3` `#1` logs — 2× on `>2m` fights!).<br>`Beast Slaying`: **`+180` AP vs. Beasts for `5m`** (`3/180` live; pre-pot on `Chillhowl` & `Wild King`!).<br>`Demon Slaying`: **`+180` AP vs. Demons for `5m`** (`6/180` live; tuned from Vanilla 265 — `Torment`, `Umbrinoth`, `Vaelorian` trash). |
| **Energy Conjured** | **Thistle Tea** | `[item=7676 / sp=9512]` | Instant `+100` Energy (`5m` personal CD, `2m` conjured cat CD — **`3/3` `#1` logs**). |
| **Explosives & AoE** | **Goblin Sapper Charge** (`5m` CD)<br>**Dense Dynamite** / **SAF-T Clever Dynamite** (`1m` CD)<br>**Oil of Immolation** (`Fire Shield`, cat `79`!) | `[item=10646 / sp=13241]`<br>`[item=18641 / sp=23063]` · `[260814 / 1269282]`<br>`[item=8956 / sp=11350]` | `Sapper` + `Dynamite` used by **`3/3` `#1` logs** (even single target!). `Oil of Immolation` (`[sp=11350]`, separate CD from Potions!) adds free melee-range AoE on stacked add pulls (`#1` Bandalar). |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Table 6A: Hyjal Summit (20m, Zone 3002) — All 13 Bosses (`2026-12-30`)

| ID | Boss | `#1` DPS (`Player`, Split) | Top-20 Med (`Min`) | Med Dur | Combat Rank *(vs. Sub / Assa)* | Talent Split (`N=20`) | Top Trinkets (`Top-20 Count`) | Fight-Specific Tips, Tricks & Swaps |
| :-: | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| `3337` | **Bandalar, Summit Guardian** | **`1,357.8`** (`Pry Malice`, `21/30/0`) | `1,183.2` (`1,148.1`) | `2:01` | `#17` *(Sub `#6`, Assa `#16`)* | `21/30/0` **16**, `16/35/0` 4 | `Wyrmthalak` 12, `Royal Seal` 10, `Maelstrom` 6, **`Chained Essence` 5** | **Humanoid + Sapling Cleave!** Equip `Royal Seal [18465]` + **`Chained Essence [10455]`** (`#1` combo!). **Hold `Blade Flurry`**, `Sapper`, and `Oil of Immolation [8956]` for the sapling wave (`117.5` BF DPS + `52.8` Essence DPS + `51.1` Sapper DPS on `#1`!). |
| `3344` | **Ancient of Decay** | **`1,228.3`** (`Blueguin Mogar`, `21/30/0`) | `1,119.6` (`1,092.7`) | `1:16` | `#9` *(Sub `#1`, Assa `#6`)* | `21/30/0` **15**, `16/35/0` 5 | `Wyrmthalak` 16, `Vilebranch` 8, `Maelstrom` 6, `Blackhand's` 4 | **Short `1:16` Burn!** Pre-pull `Blade Flurry` at `-3s` and pop `Major Frenzy` + `Thistle Tea` + `Blackhand's Breadth [item=13965]` (`#1`) in the opening burst. Forest/Grassland zone: **`Cleansed Vilebranch Medallion [item=270275]`** shines (`8/20`). |
| `3339` | **Time-Lost Battalion** | **`961.0`** (`Shard Monkey`, `21/30/0`) | `903.5` (`887.5`) | `3:02` | `#7` *(Sub `#1`, Assa `#4`)* | `21/30/0` **17**, `16/35/0` 3 | **`Wyrmthalak` 20 (`100%`!)**, `Maelstrom` 7, `Vilebranch` 3, `Highborne` 3, `Blackhand's` 3 | **Multi-Wave Endurance (`3:02`).** `Wyrmthalak` is `100%` adopted. `2× Blade Flurry` + `2× Major Frenzy` — sync both BF windows with stacked mobs; use `Endurance` Sprint to minimize target-travel downtime. |
| `3340` | **Sylvestris and Stormwraith** | **`1,185.8`** (`Sly Runic`, `21/30/0`) | `1,096.4` (`1,081.0`) | `2:35` | `#7` *(Sub `#2`, Assa `#6`)* | `21/30/0` **17**, `16/35/0` 3 | `Wyrmthalak` 16, **`Vilebranch` 12**, `Royal Seal` 4, `Maelstrom` 4 | **Outdoor Forest/Grassland + Dual-Target!** **`Cleansed Vilebranch Medallion [item=270275]`** hits **`12/20 (60%)`** (`#1` ran `Vilebranch` + `Wyrmthalak`). Save `Blade Flurry` whenever Sylvestris & Stormwraith overlap in melee range! |
| `3341` | **Priestess of the Eclipse** | **`1,235.2`** (`Doordash Eater`, `21/30/0`) | `1,107.8` (`1,077.0`) | `1:38` | `#7` *(Sub `#1`, Assa `#3`)* | `21/30/0` **16**, `16/35/0` 4 | `Wyrmthalak` 13, **`Royal Seal` 12**, `Maelstrom` 5, `Blackhand's` 4, `Battle Chicken` 1 | **Humanoid Sprint (`1:38`)!** Equip `Royal Seal [item=18465]` (`60%`, `#1`). **`Gnomish Battle Chicken [item=10725]` won `#1`** (`1,235.2`) by buffing full melee group haste during the sub-100s burn. Pre-pull `Blade Flurry` (`1` cast total). |
| `3342` | **The Restoration of Ala'ro** | **`1,035.0`** (`Sly Runic`, `21/30/0`) | `869.2` (`840.7`) | `3:12` | `#13` *(Sub `#2`, Assa `#11`)* | `21/30/0` **17**, `16/35/0` 3 | `Wyrmthalak` 16, **`Royal Seal` 12**, `Maelstrom` 5, `Vilebranch` 2, `HoJ` 2 | **Humanoid + Forest/Grassland (`#1` wore `Royal Seal` + `Vilebranch`!).** Long `3:12` add/intermission fight: hold `Blade Flurry` for paired Humanoid adds, refresh `SnD` right before target transitions, and save `Sprint` + `Speed` boots to chain targets. |
| `3343` | **Tracker Stillwind** | **`1,043.8`** (`Pry Malice`, `21/30/0`) | `1,023.9` (`1,001.2`) | `2:16` | `#8` *(Sub `#1`, Assa `#3`)* | `21/30/0` **15**, `16/35/0` 5 | `Wyrmthalak` 14, **`Royal Seal` 9**, **`Vilebranch` 4**, `Highborne` 3, `Maelstrom` 3 | **Humanoid + Forest/Grassland (`#1` wore `Royal Seal` + Forest/Grassland trinket — equip **`Cleansed Vilebranch Medallion [item=270275]`**!).** Keep `2/2 Improved Sprint [sp=13743]` ready to instantly break traps/snares without losing auto-attack uptime. `2×` `Blade Flurry` on `2:16` kills if used on opener! |
| `3338` | **Old Gloomlurker** | **`1,180.7`** (`Shard Monkey`, `21/30/0`) | `1,112.4` (`1,073.9`) | `2:01` | `#11` *(Sub `#4`, Assa `#10`)* | `21/30/0` **12**, **`16/35/0` 8** | `Wyrmthalak` 17, **`Maelstrom` 11**, `Vilebranch` 5, `Blackhand's` 4 | **Highest `16/35/0` AR share in Hyjal (`40%`)** due to `2:01` cleave/burn rhythm, though `21/30/0` still wins `#1` (`1,180.7`). Pair `Wyrmthalak` + `Maelstrom`; save `Blade Flurry` + `Sapper` for stacked adds! |
| `3345` | **Gharalis the Abyssal** | **`1,010.8`** (`Bubbi Blast`, **`16/35/0`**) | `938.3` (`914.6`) | `2:29` | `#7` *(Sub `#1`, Assa `#3`)* | `21/30/0` **15**, `16/35/0` 5 | **`Seal of the Dawn` 18 (`90%`!)**, `Wyrmthalak` 11, `Maelstrom` 6, `Vilebranch` 3 | **Undead Boss — Equip `Seal of the Dawn [item=13209]` (`+78` AP)!** One of only 2 bosses where `16/35/0` AR took `#1` (`Maelstrom` + `Seal of the Dawn`). Swap in `Wraithfang Knives [item=278260]` + `Bands of the Abyss [item=278435]` if owned. |
| `3346` | **Kathris the Haunted** | **`1,162.6`** (`Pry Malice`, `21/30/0`) | `969.0` (`934.9`) | `2:03` | `#14` *(Sub `#1`, Assa `#8`)* | `21/30/0` **19 (`95%`!)**, `16/35/0` 1 | **`Seal of the Dawn` 20 (`100%`!)**, `Wyrmthalak` 14, `Vilebranch` 5, `Maelstrom` 1 | **Undead + Haunted Outdoor Zone (`100%` `Seal of the Dawn`!).** `#1` paired `Seal of the Dawn` + Forest/Grassland trinket — equip **`Cleansed Vilebranch Medallion [item=270275]`** (`Forest/Grassland` works here!). Equip `Loop of Lingering Echoes [item=278433]` (Haunted bonus!) + `Tunic of the Restless [item=278449]` if available. |
| `3347` | **Council of Thorns** | **`1,162.9`** (`Ellie Vate`, `21/30/0`) | `1,091.1` (`1,041.1`) | `2:50` | `#19` *(Sub `#17`, **beats Assa `#20`!**)* | `21/30/0` **16**, `16/35/0` 4 | `Wyrmthalak` 14, **`Royal Seal` 10**, `Maelstrom` 7, `Chained Essence` 3, `Vilebranch` 3, **`Smokey's Lighter` 2** | **Best Combat-vs-Assassination Boss in Hyjal!** Equip `Royal Seal [item=18465]` (`#1`), maximize **`2× Blade Flurry`** (`11.06%` / `128.7 DPS` on `#1`!) during stacked council/treant windows + `Dense Dynamite` ×2 + `Sapper`. `Smokey's Lighter [item=13171]` hits 2× on Plant treants! |
| `3348` | **Nythus the Dreambound** | **`1,367.0`** (`Juice Noober`, **`16/35/0`**) | `1,252.2` (`1,235.7`) | `3:05` | `#7` *(Sub `#1`, Assa `#5`)* | `21/30/0` **16**, `16/35/0` 4 | `Wyrmthalak` 18, `Maelstrom` 10, `Vilebranch` 6, `HoJ` 3, `Blackhand's` 2 | **Highest Combat Median DPS in Hyjal (`1,252.2`)!** Second boss where `16/35/0` took `#1` (`Blackhand's` + `Vilebranch`). `3:05` duration supports `2× Blade Flurry` + `2× Major Frenzy`; stay glued to boss during dream transitions with `Endurance` Sprint. |
| `3349` | **The Wild King** | **`1,166.7`** (`Zul Gani`, `21/30/0`) | `1,101.1` (`1,065.0`) | `3:41` | `#7` *(Sub `#1`, Assa `#3`)* | `21/30/0` **19 (`95%`!)**, `16/35/0` 1 | `Wyrmthalak` 14, **`Royal Seal` 13 (`65%`)**, `Maelstrom` 5, `Vilebranch` 4, `HoJ` 2 | **Long `3:41–4:27` Humanoid + Beast Phases!** `#1` ran `21/30/0` (`5/5 Vile Poisons`, `0/1 Cold Blood`) + `Royal Seal` + `Wyrmthalak` AND stacked **`Potion of Beast Slaying [sp=1252559]`** (`+180` AP vs. Beast phase/wolves) with **`2× Major Frenzy Potion`**! Save `Blade Flurry` + `Sapper`/`Dynamite` for add overlaps. |

---

### Table 6B: The Barrow Deeps (10m, Zone 3003) — All 9 Bosses (`2026-12-30`)

| ID | Boss | `#1` DPS (`Player`, Split) | Top-20 Med (`Min`) | Med Dur | Combat Rank *(vs. Sub / Assa)* | Talent Split (`N=20`, *`n=8` on 3488*) | Top Trinkets (`Top-20 Count`) | Fight-Specific Tips, Tricks & Swaps |
| :-: | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| `3483` | **Well of Sorrow** | **`1,799.8`** (`Lapis Reaper`, `21/30/0`) | **`1,688.9`** (`1,659.8`) | `2:12` | **`#4`** *(Assa `#1`, Sub `#3`)* | `21/30/0` **14**, `16/35/0` 3, `13/33/5` 2, `12/34/5` 1 | `Wyrmthalak` 15, **`Maelstrom` 12**, **`Blackhand's` 9**, `HoJ` 3, `Hanging Thread` 1 | **Combat's #1 Parse Boss (`1,688.9` med)!** Elemental/water encounter: `Wyrmthalak` + `Maelstrom` (`#1`) dominate; **High Order Skyborne** gains `+5%` Elemental damage; `Stillwater Striders [item=278930]` get their water bonus; `Hanging Thread [item=278939]` negates knockbacks. Only boss where Backstab appeared (`3/20`). |
| `3489` | **Khalith the Dreadspinner** | **`1,122.2`** (`Harlo Rogue`, `21/30/0`) | `982.0` (`958.0`) | `2:26` | `#14` *(Sub `#2`, Assa `#8`)* | `21/30/0` **14**, `16/35/0` 6 | `Wyrmthalak` 17, `Maelstrom` 8, **`HoJ` 7**, `Highborne` 2, `Vilebranch` 2, `Blackhand's` 2 | **Spider Cleave/Movement (`2:26`).** `#1` ran `HoJ [11815]` + `Highborne Research Tablet [260205]`. Hold `Blade Flurry` for stacked spiderlings; use `2/2 Improved Sprint` (`[sp=13743]`) to instantly clear web roots! |
| `3484` | **Amethrax** | **`1,066.5`** (`Begrip Rogue`, `21/30/0`) | `953.9` (`933.7`) | `2:05` | `#10` *(Sub `#1`, Assa `#4`)* | `21/30/0` **17**, `16/35/0` 2, `?` 1 | `Wyrmthalak` 17, `Maelstrom` 9, `Blackhand's` 6, `HoJ` 4, `Battle Chicken` 1 | **Elemental Crystal Boss (`2:05`).** `Wyrmthalak` + `Blackhand's Breadth` (`#1`) or `Maelstrom`. Equip `Dreadmire Hatchet [278227]` (`+42` AP vs. Elementals) & `Spaulders of Lost Paths [278421]` if owned; cleave crystals with `Blade Flurry` (`2` casts if used early). |
| `3486` | **Elder Tangleclaw** | **`1,274.5`** (`Moist Fingers`, `21/30/0`) | `997.6` (`941.2`) | `2:03` | `#14` *(Sub `#3`, Assa `#13`)* | `21/30/0` **16**, `16/35/0` 4 | `Wyrmthalak` 16, **`Royal Seal` 10 (`50%`)**, `Maelstrom` 8, `HoJ` 2, `Highborne` 2 | **Humanoid Furbolg + Cleave!** Equip **`Royal Seal [18465]` + `Wyrmthalak [22321]`** (`#1` combo — `276 DPS` ahead of median!). Hold `Blade Flurry` + `Sapper`/`Dynamite` for add overlaps! |
| `3491` | **Chillhowl** | **`1,145.4`** (`Lost Dammy`, `21/30/0`) | `1,035.7` (`988.5`) | `1:31` | `#7` *(Sub `#1`, Assa `#4`)* | `21/30/0` **18 (`90%`!)**, `16/35/0` 2 | `Wyrmthalak` 18, `Maelstrom` 9, **`Wild God's Favor` 6 (`30%`)**, `Blackhand's` 2 | **Beast Boss (`1:31` Short Burn)!** Equip **`Wild God's Favor [278487]`** (`+90` AP vs. Beasts!) if owned + `Godhunter Grips [278390]` AND drink **`Potion of Beast Slaying [item=250955 / sp=1252559]`** (`+180` AP vs. Beasts, 5m — massive on a `91s` fight!). Pre-pull `Blade Flurry` at `-3s`! |
| `3485` | **Torment of the Sayaad** | **`1,173.2`** (`Moist Fingers`, `21/30/0`) | `972.0` (`926.1`) | `1:45` | `#8` *(Sub `#2`, **beats Assa `#12`!**)* | `21/30/0` **15**, `16/35/0` 5 | `Wyrmthalak` 16, `Maelstrom` 8, `HoJ` 7, `Blackhand's` 5, `Right Tusk` 1 | **Demon Boss — Combat Beats Assassination!** Drink **`Potion of Demon Slaying [item=9224 / sp=11406]`** (`+180` AP vs. Demons!), equip `Vaelorian's Clutches [item=278264]` & `Right Tusk of Umbrinoth [item=280573]` if owned, and save `Blade Flurry` for paired targets! |
| `3487` | **Del'lynar Songwood** | **`825.8`** (`Kura Mer`, `21/30/0`) | `792.9` (`770.1`) | `2:39` | `#7` *(Sub `#1`, Assa `#2`)* | `21/30/0` **18 (`90%`!)**, `16/35/0` 2 | `Wyrmthalak` 17, **`Royal Seal` 10 (`50%`)**, `Maelstrom` 5, `Highborne` 3, `Blackhand's` 2 | **High-Movement Humanoid (`2:39`).** Equip `Royal Seal [18465]` (`50%`) + `Wyrmthalak` (`85%`). Use `Endurance` Sprint + `Speed` boots (`[ench=8737]`) to stick to Del'lynar; refresh `SnD` right before disengage windows. |
| `3490` | **Sonya Darkhallow** | **`850.2`** (`Woozle Nightstriker`, `21/30/0`) | `754.0` (`721.1`) | `4:44` | **`#5`** *(Sub `#1`, Assa `#2`)* | `21/30/0` **17 (`85%`!)**, `16/35/0` 3 | `Wyrmthalak` 18, **`Royal Seal` 9 (`45%`)**, `Maelstrom` 6, `Blackhand's` 3, `Highborne` 2 | **Long Downtime Humanoid (`4:44`, Combat's #2 relative rank `#5`!).** Equip `Royal Seal [18465]` + `Wyrmthalak` (`#1`). `4:44` allows **`2× Blade Flurry`**, **`2× Major Frenzy`**, and **`1–2× Thistle Tea`**. `Venom` + `5/5 Vile Poisons` shines over long uptime! |
| `3488` | **Umbrinoth** *(End Boss, `n=8`)* | **`1,138.6`** (`Rick Slick`, `21/30/0`) | `843.6` (`749.3`) | `8:26` | `#17` *(Sub `#2`, Assa `#9`)* | `21/30/0` **4**, **`16/35/0` 4** *(50/50 split)* | **`Chained Essence` 5 (`62.5%`!)**, `Wyrmthalak` 3, `HoJ` 3, `Blackhand's` 2, **`Right Tusk` 1** | **8:26 Demon Marathon + Imp Waves!** `#1` (`1,138.6` — nearly `+300` DPS above median!) ran **`Chained Essence [10455]` + `Right Tusk of Umbrinoth [280573]`** (`368–416` Shadowflame vs. Demons!). Use **`Potion of Demon Slaying [9224]`** (refresh at 5m!), sync `3–4× Blade Flurry` + `Sapper`/`Dynamite` on stacked imps, and `16/35/0` gains parity here from `2× Adrenaline Rush`. |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

When auditing a Combat Rogue's Warcraft Logs report, inspect these **10 high-signal failure modes** first:

1. **Wrong Talent Build (`16/35/0` or `13/33/5` without Justification, or Missing `5/5 Flash of Steel`):**
   - Check decoded talents immediately: **`21/30/0` Combat Venom (`[sp=1329328]` + `5/5 Flash of Steel [sp=1329284]`)** is `80.1%` of Top-20 and `#1` on 20/22 bosses. Flag any Combat Backstab (`13/33/5`) rogue (`0%` Hyjal) to swap to [Assassination](./rogue-assassination.md) or [Subtlety](./rogue-subtlety.md), and flag `16/35/0` rogues who underperform on poison-vulnerable `2m–4m` fights without a Mace or `Umbrinoth`-length justification.
2. **Low `Shank [sp=1329549]` CPM & `Venom [sp=1310703]` Uptime (`<6.5 CPM` / `<62%` Venom):**
   - With `5/5 Flash of Steel`, `Shank` has an **`8.0s` CD** (`7.5` theoretical max CPM, `75.0%` max Venom uptime). Live `#1` parses hit **`6.6–7.4 CPM` and `65.7%–72.7%` `Venom` uptime**. Every missed `Shank` throws away `+35` net Energy AND `6s` of `+30%` poison damage / `+20%` poison proc rate!
3. **`Slice and Dice [sp=6774]` Drops (`<88%` on Patchwerk / `<84%` on Movement) or Over-CP Refreshing:**
   - Auto-attacks + Windfury + Poisons represent **`50–57%`** of Combat Rogue DPS! Inspect `0.01s` buff timelines for gaps in `Slice and Dice [sp=6774]` AND check if the rogue is burning `4–5 CP` on `SnD` instead of `1–2 CP` refreshes (`Eviscerate` CPM drops below `3.5–4.5 CPM` when SnD hogs Combo Points!).
4. **Missing Weapon Stones or Wrong Poison Hand Assignment:**
   - On Classic+ Forever, **Poisons + Sharpening/Weightstones + Windfury Totem ALL STACK**. Check Gear `[enchants]` on both MH and OH for `Critical +2%` (`Elemental Sharpening Stone [18262]`) or `Sharpened +8` (`Dense Sharpening Stone [12404]` / `Weightstone [12643]`) — missing stones on either hand is a free DPS leak!
   - Also check Damage Done for **`Deadly Poison IV [sp=11354]`** + **`Instant Poison VI [sp=11337]`** (should total **`12–17%`** of boss DPS in `21/30/0`). Flag flipped hands if `Deadly Poison IV` stacks drop mid-fight or if Instant Poison VI is missing on MH in `21/30/0`.
5. **Wasted `Blade Flurry [sp=13877]` (Unused on Cleave Windows or Never Cast on Trash):**
   - Check `Blade Flurry [sp=1230700]` damage share on `Bandalar` (`#1`: `8.65%` / `117.5 DPS`), `Council of Thorns` (`#1`: `11.06%` / `128.7 DPS`), `Elder Tangleclaw`, `Torment`, `Umbrinoth`, and **`ALL_TRASH_COMBINED`**. If a Combat Rogue averages `<1` BF cast per 2.5 minutes of trash combat or casts BF during pure single-target phases right before adds spawn, they forfeit Combat's single biggest raid advantage.
6. **Skipped `Vanish [sp=1857]` → `Garrote [sp=11290]` & Wasted `Poised [sp=1328826]` Pull Discount:**
   - All 3 live `#1` parses use offensive `Vanish → Garrote` (critting `18–24s` armor-ignoring bleed + 1 CP). Check casts for `0` `Garrote [sp=11290]` on safe fights AND check the `0.00s` opener log to confirm `Poised [sp=1328826]` wasn't wasted before pull on a non-combat ability.
7. **Zero `Thistle Tea [sp=9512]`, Missing Potions, or `Thistle Tea` Inside `Adrenaline Rush`:**
   - Every single `#1` parse casts `Restore Energy [sp=9512]` (`Thistle Tea`) + `Major Frenzy Potion [sp=1251940]` (2× on `>2:00` fights!) + `Goblin Sapper Charge [sp=13241]` / `Dense Dynamite [sp=23063]`. Flag `0` `Thistle Tea`, `0` offensive potions (especially missing `Potion of Beast Slaying [sp=1252559]` on `Chillhowl`/`Wild King` or `Demon Slaying [sp=11406]` on `Torment`/`Umbrinoth`), or Energy-capping `Thistle Tea` during `Adrenaline Rush [sp=13750]`.
8. **Missing / Wrong Flask, Stat Food Trap (`XP Boost`), or Missing Neck/Wrist/Cloak Forever Enchants:**
   - Verify active raid Flask by exact `sp=`: **`Flask of Natural Aggression [item=274274 / sp=1293741]`** (`30/180` live logs — `+2%` ALL Crit!) or **`Flask of Natural Accuracy [item=274273 / sp=1293740]`** (`6/180` live logs — `+2%` Hit!) in Hyjal & Barrow Deeps *(note `Precision [sp=1293742]` / `Swiftness [sp=1293743]` have `0/180` live sightings, and Natural Flasks grant Stamina only in Onyxia's Lair!)*.
   - Check for **`Well Fed [sp=1248420]`** (`+20` Agi) — **NEVER accept `Well Fed XP Boost [sp=1243969]` alone** as valid food! Also check `Elixir of the Mongoose [sp=17538]`, `Winterfall Firewater [sp=17038]` / `Juju Might [sp=16329]`, `Juju Power [sp=16323]` / `Greater Strength [sp=11405]`, and `Dragonbreath Chili [sp=15851]`.
   - Flag missing Forever-specific enchants: `Neck +5 Agi [ench=904]`, `Cloak +5 Agi [ench=7667]`, `Bracer +9 Agi [ench=7656]`, `Gloves +10 Agi [ench=8206]`, and `Boots Speed [ench=8737]`.
9. **Static Trinkets (Missing Boss-Type Swaps):**
   - Flag any Combat Rogue wearing static `DMC: Maelstrom` / `HoJ` / `Blackhand's` on:
     - **Undead (`Gharalis`, `Kathris`):** Missing **`Seal of the Dawn [13209]`** (`95%` Top-20 adoption!).
     - **Humanoids (9 bosses):** Missing **`Royal Seal of Eldre'Thalas [18465]`** (`#1` on 8 bosses!).
     - **Outdoor Hyjal (`Sylvestris`, `Stillwind`, `Ala'ro`, `Kathris`):** Missing **`Cleansed Vilebranch Medallion [item=270275]`**.
     - **Heavy AoE (`Bandalar`, `Umbrinoth`):** Missing **`Chained Essence of Eranikus [10455]`** (`62.5%` on Umbrinoth!).
10. **Downranked Spells, Fast MH Weapons, or Breaking `4pc Darkmantle` Early:**
    - Verify max trainer ranks: **`Sinister Strike` R8 `[sp=11294]`**, **`Eviscerate` R8 `[sp=11300]`** (or Book R9 `[sp=31016]`), **`Shank` R2 `[sp=1329549]`** (never R1 `[1329283]` which gives `10` less Energy!), **`Slice and Dice` R2 `[sp=6774]`**, **`Garrote` R6 `[sp=11290]`**.
    - Flag any fast (`<2.4s`) Main-Hand weapon in Sinister Strike Combat (crushes SS/WF/BF damage!) or breaking **`4pc Darkmantle Armor`** (`0.8 PPM` `+20` Energy) before assembling **`5pc Grimstitch Armor`** (`-5` Energy Eviscerates).
