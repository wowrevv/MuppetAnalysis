# Protection Warrior — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Sim Commit:** `3fd7059` | **Live WCL Meta Snapshot:** `2026-12-30` (Hyjal Summit 20m & The Barrow Deeps 10m)  
> **Primary Sim APL:** [`warrior/protection/default.apl.json`](../apls/warrior/protection/default.apl.json)  
> **Sibling Specs & Global Refs:** [Fury Warrior](./warrior-fury.md) · [Arms Warrior](./warrior-arms.md) · [Protection Paladin](./paladin-protection.md) · [Guardian Druid](./druid-guardian.md) · [Global Forever Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit Bosses](../bosses/hyjal-summit.md) · [Barrow Deeps Bosses](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Protection Warrior in **Classic+ Forever (Patch 1.60.1)** returns to a **sword-and-board deep Protection** identity—killing off 2004 Vanilla's dual-wield Fury-Prot meta via massive shield-gated threat/damage talents, normalized Rage generation, Defensive Stance `Thunder Clap`, decoupled major cooldowns, and a heavily buffed `Revenge` / `Shield Slam` core.

### 1.1 Critical Forever Mechanical Deltas vs. 2004 Vanilla / TBC / SoD

- **No `Devastate` in Forever 1.60.1:** Although legacy SoD spell IDs (`403195`/`403196`) exist in raw client DBCs, **`Devastate` is NOT trainable, talented, or registered in Classic+ Forever**. Protection Warriors do **not** spam Sunder Armor as a damage builder; **`Shield Slam [sp=23925]`** and **`Revenge [sp=11601]`** are your core rotational nukes, while **`Sunder Armor [sp=11597]` deals 0 damage**.
- **True Defensive Stance Threat Multiplier (`2.07×` With Shield):** Verified directly in game files (`sim/warrior/stances.go` + `spells_auto_gen.go`), `Defensive Stance Passive [sp=7376]` grants **`+80%` threat (`1.80×`)** alongside `-10%` damage taken and `-10%` damage dealt. `Defiance 3/3 [sp=12792]` adds another **`+15%` threat (`1.15×`) ONLY while in Defensive Stance with a shield equipped** (`CanBlock == true`), yielding **`1.80 × 1.15 = 2.07×` total threat** (vs. `0.80×` in `Battle Stance [sp=2457]` / `Berserker Stance [sp=2458]`).
  > **Guide vs. Game-Files Discrepancy:** The Wowhead guide still quotes the old Vanilla tooltip (`+30%` Defensive Stance threat) and claims `Demoralizing Shout` generates zero threat. Game files confirm `Defensive Stance Passive [sp=7376]` is **`+80%` (`BasePoints: 80`)** and `Demoralizing Shout R5 [sp=11556]` carries `E_THREAT` (`43 + 0.8/lvl` per target hit, scaled by stance).
- **Shield-Gated Power Budget (`Bastion` + `Defiance` + `Master of Defense`):** Un-equipping a shield immediately turns off `Bastion 5/5 [sp=16538]` (`+10%` all damage), `Defiance 3/3 [sp=12792]` (`+15%` Defensive Stance threat), `Master of Defense 2/2 [sp=1310316]` (`+5` Rage on Dodge/Parry), `Shield Block [sp=2565]`, and `Shield Wall [sp=871]` (item-swapping off a shield instantly cancels active `Shield Block` and `Shield Wall` auras!).
- **Decoupled Major Cooldowns & Massive CD Reductions:** `Shield Wall [sp=871]`, `Retaliation [sp=20230]`, and `Recklessness [sp=1719]` **no longer share a cooldown**!
  - **`Shield Wall [sp=871]`:** `-60%` all damage taken for `12s`, **`15m` base CD** → **`4m` CD** with `Improved Shield Wall 2/2 [sp=12312]` (`-11m` / `-660s`).
  - **`Last Stand [sp=12975]` (`buff [sp=12976]`):** Off-GCD `+30%` max HP for `20s` (scaled by Tauren `Endurance [sp=20550]`), **`3m` base CD** (`2m` with T1 Prot 5P `[sp=1301722]`).
  - **`Retaliation [sp=20230]` (`hit [sp=20240]`):** **`15m` CD**, `15s` / `30` charges, Battle Stance only; counter-attacks every frontal melee hit for MH weapon damage. Can be pre-popped before pull or stance-danced mid-fight on cleave bosses, then swapped back to Defensive Stance.
  - **`Recklessness [sp=1719]`:** `30m` CD, `+100%` crit chance + Fear immunity + `+20%` damage taken for `15s` in Berserker Stance. **Can be stacked directly on top of `Shield Wall [sp=871]`** during `<20%` Execute phases!
- **Normalized Rage Generation + Absorb Rage + Crit Rage (`+100%`):** Verified in `sim/core/rage.go`:
  - **Outgoing MH Auto-Attacks:** `3.46 × WeaponSpeed` Rage per landed swing (`4.5 × WeaponSpeed` for 2H), **independent of damage dealt** (armor and weapon DPS no longer starve Rage). **Auto-attack crits grant `+100%` bonus Rage** (`CritRageBonus = 1.0`, `Rule of Rage [sp=1322574]`; Wowhead mistakenly quotes `+75%`).
  - **Incoming Damage Taken:** Physical melee auto hits taken generate `2.5 × (1 - A) × PreArmorDamage / c` Rage (`A = 0.40` vs. Level 63 bosses; `c ≈ 243.6` at L63) computed **before your own Armor, Block, and Absorbs**—meaning **`Power Word: Shield`, `Damage Sigmoid`, and high Armor do NOT starve Rage** (only a **full block** dealing `0` post-block damage yields `0` damage-taken Rage, while still triggering `+5` Rage from `Shield Specialization`). Non-physical spells, periodic ticks, and physical enemy specials/ranged hits grant **`2.0×`** the melee damage-taken Rage formula (`SpellDamageTakenRageMultiplier = 2.0`), though mana/energy-using attackers give ~half in-game.
  - **Rage-Gain Threat:** Every `1` Rage gained from non-damage sources (`Bloodrage` HoT ticks, `Reckless Swings`, etc.) generates **`5` threat** (`ThreatPerRageGained = 5`), split across engaged targets. `Shield Specialization [sp=1310318]`, `Master of Defense [sp=23602]`, `Unbridled Wrath [sp=12964]`, and `Bloodrage` instant Rage (`[sp=2687]`) generate `5` threat/Rage *unscaled* by stance multipliers; `Bloodrage` HoT (`[sp=29131]`) scales with Defensive Stance.
- **Ranged-Attack `Shield Block` & Spell-Batch Last-Charge Mechanics:**
  - **`Shield Block [sp=2565]`** is **OFF-GCD**, costs `10` Rage, has a `5s` CD, lasts `7s`, adds **`+75%` Block chance**, and holds **`2` charges** baseline (pushes **both Crits and Crushing Blows** off the single-roll enemy white-hit table as long as `Miss + Dodge + Parry + Block ≥ 102.4%`).
  - **Spell-Batch Last-Charge Window (`sim/warrior/shield_block.go`):** When the 2nd charge blocks an attack, `Shield Block` does **not** fall off until the end of the `10ms` spell batch window (`SpellBatchWindow`), allowing simultaneous batched swings to still be blocked.
  - **Ranged Attacks & Physical Projectiles Trigger `Shield Block`:** In Forever's combat table (`sim/core/spell_outcome.go`), enemy physical ranged attacks and thrown abilities (e.g., `Shoot`, `Glaive`, `Poisoned Knife`, archer/ranger volleys in Hyjal & Barrow Deeps) roll against the defender's **Block** table from the front! Blocking a ranged shot with `Shield Block` mitigates damage by your Block Value, consumes a charge, **triggers `Shield Specialization [sp=1310318]` (`+5` Rage)**, AND **opens the `Revenge` (`Defensive State [sp=5302]`) proc window**! However, **pure magic spells** (e.g., Nythus `Breath of Decay`, elemental casters) **cannot** be blocked by a Warrior (`CanBlockSpells == false`).
- **Tactical Mastery Baseline + Stance Snapshotting:** `Tactical Mastery [sp=1310185]` is **baseline** (`10` retained Rage on stance swap; `+15` more with `Improved Tactical Mastery 3/3 [sp=12295]`). Stances share a `1.0s` category cooldown (independent of the `1.5s` ability GCD) and exhibit a `~10ms` server aura-application delay (`StanceSnapshot`).
- **Forever `Rend [sp=11574]` Crits & Scales With AP:** `Rend R7` ticks every `3s` for `21s` (`7` ticks), deals `21 + 0.02 × AP` per tick, **and its periodic ticks can critically strike** (confirmed at `26.5%–34.8%` tick crit in live `#1` logs), making `Rend` a legitimate single-target filler once threat is secure.
- **Forever `Enrage [sp=12317]` (`buff [sp=12880]`) Rework:** Triggers off **any damaging hit taken**—`100%` chance on enemy crits taken, **`30%` chance on normal physical melee/swing hits taken**, and **`25%` chance on non-physical spell hits taken** (`12s` physical damage buff; self-damage like Goblin Sapper Charge does **not** proc Enrage). A normal-hit Enrage will **not** overwrite a stronger crit-triggered Enrage while `≥3.0s` remain on the crit Enrage. Because Enrage grants `~60–70%` ST uptime and `~100%` multi-target uptime, **5/5 Enrage is mandatory in virtually 100% of raid specs**.
- **Amalgamation Splitter `Split [sp=1308463]` vs. `Sunder Armor`:** Do **not** confuse `Split [sp=1308463]` (`70` Shadow DoT over `5s`, **`3×` = `210` damage when applied from the FRONT of the target**, `2.25 PPM`) with Sunder Armor—`Split` is **`Amalgamation Splitter [item=280207]`'s weapon proc**, not a Sunder Armor DoT!

### 1.2 Core Protection Warrior Spells & Exact Forever Mechanics Table (Phase 1 Ranks)

> **Phase 1 Rank Alert:** AQ20 skill books (`Revenge R6 [sp=25288]`, `Heroic Strike R9 [sp=25286]`, `Battle Shout R7 [sp=25289]`) are **not available in Phase 1**. Live Phase 1 logs use the trainer ranks below (`Revenge R5 [sp=11601]`, `Heroic Strike R8 [sp=11567]`, `Battle Shout R6 [sp=11551]`).

| Ability | Phase 1 Spell ID | GCD / CD | Base Cost (`Focused Rage 3/3`) | Scaling, Threat & Sim-Verified Rules (`sim/warrior/`) |
| :--- | :--- | :--- | :--- | :--- |
| **Shield Block** | `[sp=2565]` | **Off-GCD** / `5s` | `10` (`10`) | `+75%` Block for `7s` (`2` charges). Costs `10` Rage, refunds `5–10` Rage via `Shield Spec` (`+5`/block) → **Rage-neutral**. Blocks melee + physical ranged attacks; pushes Crits & Crushes off table. |
| **Revenge (R5)** | `[sp=11601]` | `1.5s` / `5s` | `5` (`2`) | `121 ± 20% + 0.25 × AP` (`×1.60` w/ `Imp. Revenge 3/3 [sp=12797]`). **`2.25×` threat multiplier** (EV-0048/0204). Requires `Defensive State [sp=5302]` proc (Block/Dodge/Parry). Highest damage & threat per Rage in kit. |
| **Shield Slam (R4)** | `[sp=23925]` | `1.5s` / `6s` | `20` (`17`) | `655 ± 4.6% + 2.0 × BlockValue` (**no AP scaling**; target Armor applies; MH weapon skill sets miss/parry). **`+254` flat threat** + damage threat. `50%` chance to **dispel 1 Magic buff** on target. |
| **Sunder Armor (R5)** | `[sp=11597]` | `1.5s` / None | `15` (`12`; `9` w/ `Imp. SA`) | **`0` damage.** Applies `-450` Armor/stack (max `5` = `-2,250` Armor, `30s`). Flat threat = **`206 + 0.05 × AP`** (scaled by `2.07×` Def Stance+Defiance). Under Rogue `Expose Armor [sp=11198]`, Sunder still deals full threat (stack refused). |
| **Thunder Clap (R6)** | `[sp=11581]` | `1.5s` / `6s` | `20` (`17`; `11` w/ `Imp. TC`) | **Usable in Defensive Stance!** Hits up to `4` targets (`8 yd`) for `103 + 0.07 × AP` + **`-20%` melee attack speed for `30s`**. Physical school but **rolls Magic hit (`17%` base miss) & Magic crit (`1.5×`)**; `1.0×` base threat mult; procs ranged-mask equip effects. |
| **Heroic Strike (R8)** | `[sp=11567]` | **Off-GCD** (Next Swing) | `15` (`12`; `9` w/ `Imp. HS`) | Replaces MH white swing (`+138` weapon dmg, **`+145` flat threat**). **Suppresses MH white Rage gain** (true cost ≈ `12` + white Rage lost ≈ `20–28` Rage). Queue only with excess Rage (`≥20–30`). |
| **Cleave (R5)** | `[sp=20569]` | **Off-GCD** (Next Swing) | `20` (`17`) | Replaces MH swing hitting `2` targets (`+50` weapon dmg). **`+100` flat threat split across landed targets**. Suppresses MH white Rage gain. Queue on `≥2` targets at `≥40` Rage. |
| **Rend (R7)** | `[sp=11574]` | `1.5s` / None | `10` (`7`) | `21 + 0.02 × AP` every `3s` for `21s` (`7` ticks). **Periodic ticks can crit** (`+15%`–`+45%` dmg w/ `Imp. Rend [sp=12286]`). Use only when threat is secure and `Shield Slam` CD `≥1.5s`. |
| **Execute (R5)** | `[sp=20662]` (`[sp=20647]` dmg) | `1.5s` / None | `15` (`12`; `7` w/ `Imp. Exe`) | Battle/Berserker Stance only (`<20%` HP). `600 + 15 × ExtraRage` damage (`1.25×` threat mult). Miss/dodge/parry consumes only base cost (extra Rage kept, no refund). |
| **Demoralizing Shout (R5)** | `[sp=11556]` | `1.5s` / None | `10` (`10`) | `-204` enemy melee AP (`10 yd`, **`45s` duration**). Rolls Magic hit; deals `43 + 0.8/lvl` AoE threat per target. **Maintain `90%+` on all physical bosses** unless covered by Vindication/Demo Roar. |
| **Battle Shout (R6)** | `[sp=11551]` | `1.5s` / None | `10` (`10`) | `+111+` base party melee AP (`20 yd`, **`3m` duration**). Buffs up to 5 party members and generates AoE buff threat. Never leave at `0%` if no DPS Warrior is in your party. |
| **Reckless Swings** | `[sp=1329555]` (`[sp=1337215]` buff) | `1.5s` / `15s` | `25%` Base HP (`~657` HP) | **Custom Forever Fury Tier-4 Talent:** Next `4` MH swings/HS/Cleave within `8s` grant **`+5` Rage each (`+20` total Rage)** (`[sp=1329554]`). Huge Rage engine when off-tanking, facing casters, or feeding HS/Execute. |
| **Bloodrage** | `[sp=2687]` (`[sp=29131]` HoT) | **Off-GCD** / `60s` | Base HP % | `+10` instant Rage + `+10` Rage over `10s` (`×1.5` = `15+15` w/ `Imp. Bloodrage 2/2 [sp=12301]`). **No longer puts you in combat in Forever**—use pre-pull at `-6s`! |
| **Concussion Blow** | `[sp=12809]` | `1.5s` / `45s` | `15` (`12`) | `5s` stun (mandatory prereq for Shield Slam). **Generates ZERO threat (EV-0048)**—use strictly for stuns/interrupts, never rotational threat. |
| **Victory Rush** | `[sp=402927]` | `1.5s` / `30s` | `0` (`0`) | **New Forever ability:** Usable within `20s` of a killing blow (`Victorious [sp=402975]`). Deals `1 + 0.15 × AP` damage and heals **`10%` max HP** for `0` Rage. Great free heal on add/trash kills. |
| **Shield Bash** | `[sp=72]` (`[sp=1672]`) | `1.5s` / `12s` | `10` (`7`) | Interrupts + `6s` school lockout (`+3s` Silence w/ `Imp. Shield Bash [sp=12311]`). |
| **Taunt / Mocking Blow / Challenging Shout** | `[sp=355]` / `[sp=694]` / `[sp=1161]` | Off-GCD (`8s`) / `1.5s` (`2m`) / `1.5s` (`10m`) | `0` / `10` / `5` | `Taunt` rolls **Spell Hit (`17%` miss vs. L63)** and copies top threat; `Mocking Blow` (Battle) & `Challenging Shout` (`5m` CD w/ T1 Prot 3P `[sp=1301071]`) only fixate temporarily without equalizing threat. |

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### 2.1 Critical Discrepancies: Guide vs. Sim vs. Live Top-20 (`2026-12-30`)

> **MAJOR META DISCREPANCY CALLOUT:**
> 1. **Enrage Deep Protection (`≥31` Prot + `15–19` Fury) Has 97–99% Monopoly on Live Raids:** Across all 440 Top-20 parses on `2026-12-30`, Enrage Deep Prot holds **252/260 (96.9%)** in Hyjal Summit and **178/180 (98.9%)** in The Barrow Deeps. Despite Wowhead devoting full sections to them, **Fury-Prot (`3/31/17`) = 0/440 (0.0%)**, **Dual-Wield Tank (`20/31/0`) = 0/440 (0.0%)**, and **Impale Prot (`17/2/32` / `18/1/32`) = just 1/440 (0.2%, single Bandalar parse)**!
> 2. **Live Top-20 Tanks Push 16–18 Points Into Fury (`Reckless Swings` + `Improved Execute`)—Both Sim Presets Stop at 15 Fury:** Wowsims' `Balanced` (`04-05050005-050530120301021351`) and `Offensive` (`103-0505000500-050032120331021351`) presets are **both `4/15/32`** and skip `Reckless Swings [sp=1329555]` and `Improved Execute [sp=20502]`. On live WCL, **`3/16/32` (`Reckless Swings 1/1`) is #1 overall in BOTH raids** (`69/260 = 26.5%` Hyjal; `61/180 = 33.9%` Barrow), and **`1/18/32` (`Reckless Swings 1/1 + Imp. Execute 2/2`) wins the most `#1` boss ranks (`9/22` bosses, including `#1` Wild King `741.3 DPS` and `#1` Council `1,027.9 DPS`)**! Why? Because the Sim defaults to Execute swapping **OFF**, whereas live `#1` tanks Execute-weave on almost every boss.
> 3. **Sim `Offensive` Drops `Anticipation` for `Imp. Sunder 3/3` + `Imp. TC 2/3`, While Live Top-20 Keeps `Anticipation 3–5/5` & `Imp. Bloodrage 2/2`:** Live logs show that `Anticipation 3–5/5` (`+12` to `+20` Defense) and `Improved Bloodrage 2/2` (`+50%` Bloodrage Rage) vastly outperform `Imp. Sunder`/`Imp. TC` in practical raid play where `Sunder` shouldn't be spammed and tank crit-safety matters.

### 2.2 Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Hyjal Summit 20m (`n=260`) | Barrow Deeps 10m (`n=180`) | Exact Core Allocation & Role |
| :--- | :---: | :---: | :--- |
| **`3/16/32`** (**Live #1 Meta**) | **`69/260` (`26.5%`)** | **`61/180` (`33.9%`)** | Arms: `Deflection 3/5` (or `Imp. HS 3/3`). Fury: `Cruelty 5/5`, `Unbridled Wrath 5/5`, `Enrage 5/5`, **`Reckless Swings 1/1`**. Prot (`32`): Core 27 + `Anticipation 5/5` (or `3/5` + `Imp. Bloodrage 2/2`). Best all-around main-tank spec. |
| **`4/15/32`** (**Sim/Guide Default**) | **`56/260` (`21.5%`)** | **`31/180` (`17.2%`)** | Arms: `Deflection 4/5` (`#1` Bandalar Blue Shout & Sim Balanced) *or* `Imp. HS 1/3 + Imp. Rend 3/3` (Sim Offensive). Fury: `Cruelty 5/5`, `Unbridled Wrath 5/5`, `Enrage 5/5`. Prot (`32`): `Anticipation 5/5` + full core. Best pure physical mitigation (`+4%` Parry feeds `Master of Defense` + parry haste). |
| **`1/18/32`** (**#1 Parse Ceiling**) | **`43/260` (`16.5%`)** | **`36/180` (`20.0%`)** | Arms: `Imp. Rend 1/3` (`#1` Wild King Gillas Vibes). Fury (`18`): `Cruelty 5/5`, `Unbridled Wrath 5/5`, `Enrage 5/5`, **`Reckless Swings 1/1`**, **`Imp. Execute 2/2`** (`-5` Rage Execute!). Prot (`32`): Core 27 + `Imp. Bloodrage 2/2` + `Anticipation 3/5`. Highest Execute-weave ceiling; requires `60%+` Shield Block uptime! |
| **`2/17/32`** | `32/260` (`12.3%`) | `25/180` (`13.9%`) | Hybrid: `Deflection 2/5` (or `Imp. HS 2/3`), Fury `17` (`Reckless Swings 1/1` + `Imp. Execute 1/2`), Prot `32`. |
| **`0/18/33`** | `18/260` (`6.9%`) | `7/180` (`3.9%`) | Drops Arms completely for `Reckless Swings 1/1 + Imp. Execute 2/2` + 1 extra Prot point (`Anticipation 4/5` + `Imp. Bloodrage 2/2`). Won `#1` Ancient of Decay & `#1` Time-Lost Battalion (`Bruss Ww`). |
| **`3/17/31` / `5/15/31` / `4/16/31`** | `27/260` (`10.4%`) | `9/180` (`5.0%`) | `31`-point Prot variants dropping `Vanguard 1/1` (for boss-only logs where Def-Stance Charge isn't needed) or trimming `Anticipation` to maximize Arms (`Deflection 4–5/5`) + Fury (`Reckless Swings`/`Imp. Execute`). |
| **Impale (`17/2/32` / `18/1/32`)** | `1/260` (`0.4%`) | `0/180` (`0.0%`) | Wowhead alternative (`Deep Wounds 3/3 + Impale 2/2`). Loses `Enrage 5/5` + `Unbridled Wrath 5/5` + `Cruelty 3/5` — decisively outperformed in live logs. |
| **Fury-Prot (`3/31/17`) / DW (`20/31/0`)** | `0/260` (`0.0%`) | `0/180` (`0.0%`) | Dead on live WCL; DW takes `+50%` DTPS and loses `Bastion`, `Defiance`, `Shield Slam`, `Master of Defense`, and `Shield Block`. Only theoretical use is a 100% unblockable pure-magic boss. |

### 2.3 Mandatory Protection Core (27 Locked Points) & Flex Points

Every single competitive Protection build locks these **27 Protection points** first:
- `Shield Specialization 5/5 [sp=12298]` (`+5%` Block + `100%` chance for `+5` Rage on Block)
- `Improved Revenge 3/3 [sp=12797]` (`+60%` Revenge damage)
- `Last Stand 1/1 [sp=12975]` (`3m` CD off-GCD `+30%` max HP)
- `Master of Defense 2/2 [sp=1310316]` (`+5` Rage on Dodge or Parry with shield equipped)
- `Defiance 3/3 [sp=12792]` (`+15%` Defensive Stance threat with shield equipped)
- `Improved Shield Wall 2/2 [sp=12312]` (`Shield Wall` CD `15m → 4m`)
- `Concussion Blow 1/1 [sp=12809]` (`5s` stun; Shield Slam prereq)
- `Focused Rage 3/3 [sp=29787]` (`-3` Rage cost on all offensive abilities)
- `Bastion 5/5 [sp=16538]` (`+10%` all damage while shield equipped)
- `Shield Slam 1/1 [sp=23922]` (core snap-threat & dispel nuke)
- Plus `Vanguard 1/1 [sp=1310317]` (Charge in Defensive Stance — huge speedrun/trash QoL; only dropped in pure boss-parse `31`-Prot trees).

**The Remaining 24 Points Decide Your Profile:**
- **Progression / Heavy Physical Mitigation (`4/15/32`, Sim Balanced):** `Deflection 4/5 [sp=16462]` + `Cruelty 5/5 [sp=12320]` + `Unbridled Wrath 5/5 [sp=12322]` + `Enrage 5/5 [sp=12317]` + `Anticipation 5/5 [sp=12297]` (`+20` Defense).
- **Speedrun / All-Rounder Meta (`3/16/32`, Live #1):** Trade 1 point of `Deflection` for **`Reckless Swings 1/1 [sp=1329555]`** (`+20` Rage every `15s` on demand). *Audit Warning:* Only run `3/16/32` or `1/18/32` if you actually press `Reckless Swings` (`2.5–3.5 CPM`); otherwise `4/15/32` strictly beats it.
- **Max Boss DPS / Parse Ceiling (`1/18/32` or `0/18/33`):** Take `Reckless Swings 1/1` + `Improved Execute 2/2 [sp=20502]` (`-5` Rage Execute, down to `7` Rage with `Focused Rage`) + `Improved Bloodrage 2/2 [sp=12301]` + `Anticipation 3–4/5`. Trade-off: lower passive Defense/Parry, making **`60%+` Shield Block uptime non-negotiable**.
- **Dungeon / Trash Cleave Respec (`28/5/18`):** Wowhead's `Sweeping Strikes [sp=12292]` + `Imp. TC 3/3` + slow MH build (`Cleave` procs `Sweeping Strikes` on both targets = `4` hits per swing). Fun for 5-man farms, never used on raid bosses (`0/440`).

---

## 3. Rotation, Cooldowns & Translated Sim APL

Source APL: [`wiki/apls/warrior/protection/default.apl.json`](../apls/warrior/protection/default.apl.json).

### 3.1 Pre-Pull Sequence & Opener (Translated From Sim APL)

| Pull Timer | Action | Spell / Item ID | Purpose |
| :---: | :--- | :--- | :--- |
| **`-6.0s`** | `Bloodrage` | `[sp=2687]` | Generates `10–15` instant + `10–15` HoT Rage **without pulling or entering combat** on Forever. |
| **`-5.0s`** | `Battle Shout` | `[sp=11551]` | Ensures 3-minute party AP buff is active before engage if assigned. |
| **`-4.0s`** | `Battle Stance` | `[sp=2457]` | Prep stance for `Retaliation` (skip if `Retaliation` is on CD or boss doesn't melee). |
| **`-1.5s`** | `Retaliation` + Pre-Pot | `[sp=20230]` + `[item=250943]` or `[item=13455]` | Pre-pop `Retaliation` (`15m` independent CD!) on heavy melee/cleave pulls (`Bandalar`, `Elder Tangleclaw`, `Torment of the Sayaad`) + Pre-Pot `Greater Stoneshield Potion` (progression) or `Major Frenzy Potion` (speed/DPS). |
| **`-1.0s`** | `Defensive Stance` | `[sp=71]` | Return to Defensive Stance (`10` Rage retained baseline via `Tactical Mastery`). |
| **`0.0s`** | `Charge` (if `Vanguard`) + **`Shield Block`** | `[sp=11578]` + `[sp=2565]` | Off-GCD `Shield Block` immediately before boss swing #1 to eliminate opener crit/crush and guarantee instant `Revenge` + `Shield Spec` Rage. |
| **GCD 1–4** | `Shield Slam` → `Revenge` → `Sunder` (to 5) / `Thunder Clap` → `Demo Shout` | `[sp=23925]` → `[sp=11601]` → `[sp=11597]` / `[sp=11581]` → `[sp=11556]` | Establish snap threat first, stack Sunder to 5 (aided by DPS Warriors on GCD 1), then lock down `-20%` swing speed (`TC`) and `-204` AP (`Demo Shout`). |

### 3.2 Single-Target Priority (Translated Sim APL + Live `#1` Overrides)

The Wowsims APL defines one crucial timing variable:
- **`Delay Check`:** `time_to_ready(Shield Slam [sp=23925]) >= 1.5s` — **NEVER spend a low-priority filler GCD (`Rend`, `Sunder` refresh, excess `Sunder`) if `Shield Slam` comes off cooldown in `<1.5s`!**

1. **Emergency Defensives & Off-GCD Cooldowns:**
   - **`Last Stand [sp=12975]`** (off-GCD) at `≤40%` HP (or proactively before scripted tank-busters like Nythus `Breath of Decay`), when no other major defensive is active.
   - **`Shield Wall [sp=871]`** at `≤35%` HP (or proactively paired with `<20%` `Berserker Stance` + `Recklessness`).
   - **Racials / Emergency Saves:** `Stoneform [sp=20594]` / `Shatter Curse [sp=1299026]` at `≤50%` HP; `Major Healthstone [item=9421]` at `≤30%`; `Defensive Potion` (`Greater Stoneshield [item=13455]` / `Major Healing`) at `≤35%`.
   - **Offensive CDs & Explosives:** `Goblin Sapper Charge [item=10646]` (off-GCD) / `SAF-T Clever Dynamite [item=260814]` (avoid hardcasting `1.0s` `Thorium Grenade` at low HP—casting disables Block/Dodge/Parry!), Offensive Trinkets (`Adaptive Combat Assistant [item=272437]` / `Blackhand's Breadth [item=13965]` / `Gnomish Battle Chicken [item=10725]`), Offensive Racials (`Blood Fury [sp=20572]`, `Berserking [sp=20554]`, `Elune's Light [sp=1259799]`, `Eureka! [sp=1259823]`), and **`Reckless Swings [sp=1329555]`** on CD (`15s`) whenever HP is safe and Rage isn't capped.
2. **`Shield Block [sp=2565]` (OFF-GCD — Highest Rotational Priority):**
   - Cast whenever **`Rage >= 40`** **OR** **`Revenge` proc (`Defensive State [sp=5302]`) is inactive AND `Revenge` CD `<= 1.5s`**.
   - Target **`6.9–9.5+ CPM` (`58%–71%` uptime)** on active melee bosses (`~7.7–7.9 CPM` on live `#1` parses). Never sacrifice `Shield Block` to queue `Heroic Strike`!
3. **`<20%` Execute Weave (Live `#1` Mandatory Override — Hidden/OFF in Default Sim APL!):**
   - When the boss reaches `<20%` HP and survivability allows (pair with **`Shield Wall [sp=871]`** and/or fresh `Greater Stoneshield`), swap to **`Berserker Stance [sp=2458]`** (if popping `Recklessness [sp=1719]` or chasing max crit) or **`Battle Stance [sp=2457]`** (`10%` less damage taken than Berserker when `Recklessness` is on CD), drink **`Mighty Rage Potion [sp=17528]`** (`+45–75` Rage + `+60` Str), and spam **`Execute [sp=20662]`**!
   - **Rule of Thumb:** Do not stance-swap while sitting on `>40` Rage (dumps Rage above `10` retained), and swap back to `Defensive Stance` immediately if `Shield Wall` expires during lethal boss hits.
4. **`Revenge [sp=11601]`:** Cast immediately whenever active (`5s` CD, `2` Rage with `Focused Rage`). Highest damage and threat per Rage in the kit.
5. **`Shield Slam [sp=23925]`:** Cast strictly on `6.0s` cooldown (`7.0–9.2 CPM` live `#1`). Never delay `Shield Slam` for `Sunder Armor`, `Rend`, or `Thunder Clap`.
6. **Maintain Mandatory Raid Debuffs & Buffs:**
   - **`Thunder Clap [sp=11581]`:** Maintain `100%` uptime on physical bosses (refresh when `<=6s` remaining, unless `Thunderfury [sp=27648]` `-20%` slow is already active).
   - **`Sunder Armor [sp=11597]`:** Stack to `5` immediately (skip if Rogue `Expose Armor [sp=11198]` is active on target—though Sunder still generates threat if needed for pure TPS). Refresh **only** when `<=10s` remain AND `Delay Check` passes (`Shield Slam` CD `>=1.5s`).
   - **`Demoralizing Shout [sp=11556]`:** Refresh with `<=6s` overlap (`45s` duration → `~1.3–1.5 CPM`).
   - **`Battle Shout [sp=11551]`:** Refresh at `<=10s` remaining if no other Warrior covers your party.
7. **`Rend [sp=11574]`:** Maintain on single target when threat is comfortable AND `Delay Check` passes (`Shield Slam` CD `>=1.5s`). Its ticks crit on Forever (`20–27 DPS` on `#1` logs).
8. **`Heroic Strike [sp=11567]` (OFF-GCD Next-Swing Dump):** Queue on single target when **`Rage >= 20–30`** (Sim queues at `>=20`; live tanks hold `>=30–35` so `Shield Block` + `Shield Slam` are never delayed).
9. **`Bloodrage [sp=2687]` (OFF-GCD):** Press whenever `Rage < 90` (`60s` CD).
10. **Filler `Sunder Armor [sp=11597]` (Lowest Priority ONLY):** Cast past 5 stacks **ONLY** if `Shield Slam` CD `>=1.5s`, `Revenge` is unavailable, all shouts/debuffs/`Rend` are up, AND you need pure threat over Rage conservation. **Never** spam Sunder at `11–18 CPM`!

### 3.3 2–3 Target Cleave & AoE / Trash Priority

- **2+ Targets (e.g., `Bandalar + Treants`, `Sylvestris & Stormwraith`, `Council of Thorns`, `Khalith + Arrax`, `Ravus + Darlissa`, Trash):**
  1. **`Retaliation [sp=20230]`** (pre-pull or Battle Stance weave) when tanking `≥2` physical attackers (`+55–96 DPS` on live `#1` parses!).
  2. **`Thunder Clap [sp=11581]`** on `6s` CD at `≥3` targets (highest GCD priority above `Revenge`/`Shield Slam` on `3+` targets; after `Shield Slam` on `2` targets).
  3. **`Shield Block [sp=2565]`** on `5s` CD — fuels nonstop `Shield Spec` Rage, `Revenge`, `Thorium Shield Spike`, and `Bulwark of Lost Seasons` procs!
  4. **`Revenge [sp=11601]`** → **`Shield Slam [sp=23925]`** (tab-target to secure threat on secondary mobs).
  5. **`Demoralizing Shout [sp=11556]`** early on every multi-mob physical trash pack (huge healer-saving mitigation + AoE pull threat).
  6. **`Cleave [sp=20569]` (OFF-GCD)** instead of `Heroic Strike` whenever **`≥2` targets AND `Rage >= 40`** (on stacked 2-boss fights like `Torment of the Sayaad` or `Khalith`, `#1` tanks reach `19–27 CPM` Cleave!).
  7. **`Goblin Sapper Charge [item=10646]`** / **`Chained Essence of Eranikus [item=10455]`** (`140` Nature/2s AoE cloud for `20s`, 2x vs Trolls) for massive snap AoE threat/damage.

### 3.4 Shield Block vs. Sunder/Split Over-Spam: Why Spamming Sunder Breaks Your Rotation

A classic audit failure mode is Protection Warriors casting `Sunder Armor` `11–18 CPM` (30–44 casts per boss!) because they assume Sunder is still their default filler or mistakenly attribute `Amalgamation Splitter`'s `Split [sp=1308463]` DoT to Sunder.
- **Hard Numbers:** Live `#1` Prot Warriors (`Blue Shout` on Bandalar, `Gillas Vibes` on Wild King) cast **`4.3–5.8 CPM` Sunder Armor** (`11–14` casts/boss, maintaining `96.7%–97.7%` uptime) while maintaining **`7.7–7.9 CPM` Shield Block** (`58%–66%` uptime) and **`7.0–7.4 CPM` Shield Slam**.
- **The Cost of Over-Spamming Sunder:** Every redundant Sunder past 5 stacks burns **`9–12` Rage** AND **`1.5s` of GCD** for **zero damage**, directly starving off-GCD `Shield Block` (causing `5%–15%` boss melee crits and `7%–11%` crushes!) and delaying `Shield Slam` (`6s` CD) and `Revenge` (`5s` CD).

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### 4.1 Level 60 Classic+ Forever Rating Conversions & Exact Caps (`sim/core/base_stats_auto_gen.go`)

| Stat | Rating per `1%` / Point (L60) | Exact Cap vs. Level 63 Boss | Forever Notes & Scaling |
| :--- | :---: | :---: | :--- |
| **Expertise** | **`10.0` Rating = `1.0%`** | **Soft Cap: `6.5%` (`65`)** (Dodge = 0%)<br>**Hard Cap: `14.0%` (`140`)** (Parry = 0%) | **#1 offensive & anti-parry-haste stat up to `6.5%`** (`1% ≈ 115 AP` pre-soft-cap; `≈ 46 AP` between `6.5%–14%`). Cuts boss parry-haste (`40%` faster boss swing when boss parries you!). |
| **Melee Hit** | **`10.0` Rating = `1.0%`** | **`8.0%` (`80`)** (Melee & Specials)<br>*(Spell Hit cap for `Taunt`/`TC`: `17.0%`)* | **#2 offensive stat to cap** (`1% ≈ 60 AP` below `8%`). Zero Dual-Wield penalty with 1H+Shield. |
| **Defense** | **`1.0` Rating = `1` Skill** | **Crit-Immune: `440` Skill (`+140` above 300)** | Each `1` Defense = `0.04%` Miss, Dodge, Parry, Block, and `-0.04%` Crit taken (`25` Defense = `1%` each). **Do NOT sacrifice huge threat/Stamina to force 440 Defense**—`Shield Block` pushes Crits & Crushes off the table! |
| **Combat Table Coverage (CTC)** | `Miss + Dodge + Parry + Block` | **`102.4%`** (Un-crittable & Un-crushable) | `Shield Block` (`+75%` Block) instantly caps CTC. Passive Block Rating (`5.0 = 1%`) simulates at **`0.00` EP** when `Shield Block` uptime is high! |
| **Block Value** | `1` BV = `1` dmg blocked (`20` Str = `1` BV) | Uncapped | **Scales `Shield Slam` damage `2:1`** (`+30` BV = `+60` Shield Slam base damage before armor/crits). High EP (`0.95–1.10` in BiS!). |
| **Crit** | **`14.0` Rating = `1.0%`** | Uncapped (`~20` Agi = `1%` Crit) | Best threat stat after Hit/Expertise soft cap (`1% ≈ 34 AP`). Auto crits yield **`+100%` Rage**. |
| **Haste** | **`10.0` Rating = `1.0%`** | Uncapped | Low offensive weight (`1% ≈ 21 AP`); increases boss parry-haste exposure if below `14%` Expertise. |
| **Dodge / Parry** | **`12.0` = `1%` Dodge / `15.0` = `1%` Parry** | Uncapped | Both trigger `Master of Defense` (`+5` Rage) and `Revenge`. Parry edges Dodge via player parry-haste (`40%` faster MH swing). |
| **Weapon Skill** | Flat skill | `+10` eliminates `30%` Glancing penalty | Reduces white glancing penalty by `3%` per point (`+0 = 30%`, `+5 = 15%`, `+10 = 0%`). Much lower value than Vanilla because yellow abilities (`Shield Slam`, `Revenge`, `HS`, `Execute`) don't glance and Rage is normalized. |
| **Stamina / Armor** | `1` Stam = `10` HP (`11` w/ Kings) | Armor cap `75%` DR (`~17,265` vs L63) | **#1 EHP survival stats.** Stamina is king against unmitigable spell burst (Nythus `Breath of Decay`, magic bosses). |

### 4.2 Mitigation vs. Balanced vs. Threat Sets (Wowsims Benchmarks & EP Weights)

| Preset (`Orc`, Full Buffs, Long ST — `TestProtectionWarrior.results`) | DPS | TPS | DTPS | Armor / Profile Summary |
| :--- | :---: | :---: | :---: | :--- |
| **Pre-BiS Balanced** (`4/15/32` Balanced) | `647.1` | `2,152.8` | `321.3` | 4P T0.5 Heroism (`Pauldrons`, `Breastplate`, `Wristguards`, `Handguards`), `Lionheart Helm`, `Ironfoe`, `The Immovable Object`, `ACA` + `Royal Seal`. |
| **Pre-BiS Offensive** (`4/15/32` Offensive) | `731.2` | `2,403.5` | `394.6` | Swaps to `Spaulders of Containment` (Mail Expertise), `Battleborn Armbraces`, `Girdle of Extracted Answers`, `Heart of Wyrmthalak` (`+84 DPS` / `+251 TPS` for `+73 DTPS`). |
| **BiS Balanced** (`4/15/32` Balanced) | `700.9` | `2,349.9` | **`302.4`** | **All-Plate.** `Helm` + `Breastplate` + `Gauntlets of Glory` (DPS T1 2P+3P), `Thundercrest Pauldrons`, `Mortal King Legguards`, `Sabatons of Glory`, `Amalgamation Splitter`, `Premier Shield Wall` / `Bulwark of Lost Seasons`, `ACA` + `Royal Seal`. |
| **BiS Offensive** (`4/15/32` Offensive) | **`771.1`** | **`2,572.8`** | `342.2` | **Leather Head/Wrist swaps:** `Thaloruun, Crown of the Wild King [item=278488]` + `Destructive Bindings [item=278948]` + `Cloak of the Unerring` + `Earthshaker Sabatons` + `Band of Fallen Ambition` (`+70 DPS` / `+223 TPS` for `+40 DTPS`). |
| **Full 440-Defense Set** (Wowhead Defensive) | `~-9%` DPS | `~-9%` TPS | `~-4.5%` DTPS | Trades `~9%` DPS/TPS for `~4.5%` lower DTPS and passive crit immunity (`+6.5%` TMI). Only justified on undergeared progression tanks who cannot keep `Shield Block` up. |

**Wowsims BiS Balanced EP Weights (Combined `0.6 × Threat + 1.15 × TMI`):**
`MH Weapon DPS: 1.32` > `Stamina: 1.15` > `Block Value: 0.95` > `Expertise Rating: 0.79` *(spikes to `3.55` pre-soft-cap!)* > `Hit Rating: 0.68` *(drops to `0.02` past `8%` cap)* > `Agility: 0.66` > `Strength: 0.63` > `Defense Rating: 0.50` > `Crit Rating: 0.49` > `Haste Rating: 0.28` > `Attack Power: 0.27` > `Parry Rating: 0.22` > `Dodge Rating: 0.20` > `Armor: 0.08` > **`Block Rating: 0.00`**.

### 4.3 Tier 1 Set Bonuses (`Battlegear of Glory` vs. `Battleplate of Glory`)

- **DPS Tier 1 — `Battlegear of Glory` (`Set 2102`, HIGHEST PRIORITY FOR PROT!):**
  - **2P `[sp=1300968]`:** **`+1%` Melee/Ranged Haste** (actively worn by **both `#1` Prot Warriors** and **both Wowsims BiS sets** via `Breastplate of Glory [item=280902]` [`1.9%` Hit + `1.7%` Expertise!] + `Gauntlets of Glory [item=280899]` [`1.2%` Expertise] or `Helm of Glory [item=280904]`).
  - **3P `[sp=1301069]`:** `-30s` `Intimidating Shout` CD.
  - **4P `[sp=1301095]` + `[sp=1335843]`:** `+24` AP (`+36` additional AP vs. Humanoids).
  - **5P `[sp=1301721]`:** `-30s` `Bloodrage` CD (`60s → 30s`).
- **Tank Tier 1 — `Battleplate of Glory` (`Set 2103`):**
  - **2P `[sp=1300970]`:** `+7` Defense skill (easy to mix alongside 2P DPS T1 using `Greathelm of Glory [item=280910]` + `Sabatons of Glory [item=280906]`).
  - **3P `[sp=1301071]`:** **`-5m` `Challenging Shout` CD** (`10m → 5m`).
  - **4P `[sp=1301096]`:** **`+12` Expertise Rating (`+1.2%`)** (strong if you lack off-set Expertise pieces, but Wowsims & live `#1` tanks drop 4P Tank T1 once they have `Mortal King Legguards` + `Breastplate/Gauntlets of Glory` + `Earthshaker Sabatons`!).
  - **5P `[sp=1301722]`:** **`-60s` `Last Stand` CD** (`3m → 2m`).

### 4.4 Phase 1 Key Gear Highlights (Weapons, Shields & Notable Slots)

- **Main-Hand Weapons:**
  - **`Amalgamation Splitter [item=280207]`** (`2.0` spd Axe, Valdrus Blackthorne): **Sim BiS** (`2.25 PPM` `Split [sp=1308463]` deals `70` Shadow/5s → **`210` Shadow/5s when applied from the FRONT**; fast `2.0` speed dumps Heroic Strike efficiently).
  - **`Ironfoe [item=11684]`** (`2.4` spd Mace, BRD Emperor): **Worn by `#1` Wild King (`Gillas Vibes`)** — `6%` proc (`2×` vs. Orcs) for `2` extra MH attacks (`Fury of Forgewright [sp=15494]`), triggering extra Rage, Windfury, and Crusader procs!
  - **`Deepscar Knucklebreaker [item=278555]`** (`2.7` spd Mace, **worn by `#1` Bandalar `Blue Shout`**) & **`Deathbringer [item=17068]`** (`2.9` spd Axe, Onyxia): Slow heavy hitters superior on **Cleave & Retaliation** bosses (`Bandalar`, `Council`, `Torment`).
  - *Skip `Quel'Serrar [item=18348]`* — loses even to pre-raid `Iceblade Hacker [item=13952]` (`+41` guaranteed Frost dmg/swing scaling with CoE!).
- **Shields:**
  - **`Bulwark of Lost Seasons [item=278216]`** (`48` BV, `2,645` Armor, `+8` Def, Ancient of Decay): **Wowhead BiS & `#1` Bandalar** — reflects `57` seasonal magic damage on **every block** (`Winter: 57 Frost`, `Autumn: 50–64 Shadow`, `Spring: 37–77 Nature`, `Summer: 1–113 Fire`, `[sp=1306679]`).
  - **`Premier High Warlord's Shield Wall [item=272591]` / `Grand Marshal's Aegis [item=272838]`** (`47` BV, `11` Str, `19` Stam, `5%` chance when struck for `50` Nature `[sp=16782]`): **Wowsims BiS** (`ilvl 68` Rank 14 PvP).
  - **`The Immovable Object [item=19321]`** (**`66` Block Value!**, AV Exalted): **Worn by `#1` Wild King (`Gillas Vibes`)** — highest raw Block Value in Phase 1 (`+36` extra Shield Slam base damage over `Bulwark`!), making it competitive even in full Hyjal gear!
- **Standout Armor Pieces:** `Breastplate of Glory [item=280902]` (uncontested BiS chest, `1.9%` Hit + `1.7%` Exp; defensive swap: `Warden's Resolve [item=278979]` `+30` BV), `Mortal King Legguards [item=278486]` (`1.3%` Exp, `1.0%` Crit), `Thundercrest Pauldrons [item=278297]` (`1.1%` Exp, `+8` Def), `Earthshaker Sabatons [item=278961]` (`1.3%` Exp), `Shattering Star Girdle [item=278303]` (`0.5%` Hit, `1.0%` Crit) or `Winterhide Cinch [item=278616]` (Leather `0.9%` Exp, `1.0%` Crit — worn by `#1` Wild King), `Gorget of Remorse [item=278475]` / `Onyxia Tooth Pendant [item=18404]`, `Regent's Veil [item=278550]` (`+21` Stam, `1.0%` Hit, `+4` Def — worn by **both `#1` deep dives!**) or `Cloak of the Unerring [item=278412]`.

### 4.5 Live Top-20 Trinket Adoption Table (`2026-12-30` — Hyjal 20m & Barrow Deeps 10m)

> **Guide vs. Live Discrepancy:** Wowhead ranks `Right Tusk of Umbrinoth [item=280573]` as Top-3 BiS and `Seed of Eternity [item=278208]` as #1 defensive, yet **`Right Tusk` sees only `1.2%` Hyjal / `0.0%` Barrow adoption** (drops from final boss + proc works ONLY on Demons) and **`Seed of Eternity` sees `0.0%` Hyjal / `0.6%` Barrow adoption**. Live Top-20 meta is locked on **`Adaptive Combat Assistant` + (`Royal Seal` OR `Heart of Wyrmthalak`)**, with **encounter-specific swaps (`Seal of the Dawn`, `Chained Essence of Eranikus`, `Cleansed Vilebranch Medallion`)** dominating Undead, Demon/Long, and Troll-adjacent/Hit fights!

| Trinket | Item ID | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Exact Forever Effect & Best Use Case |
| :--- | :---: | :---: | :---: | :--- |
| **Adaptive Combat Assistant** | `[item=272437]` | **`223` (`85.8%`)** | **`155` (`86.1%`)** | **`+1.1%` Expertise (`11` rating)** + `5m` CD off-GCD `Damage Sigmoid [sp=1291097]` (`450` all-school absorb for `15s`; breaking early triggers `Sigmoid Revenge [sp=1291099]` `~100` AoE Nature dmg within `5 yd`). **Mandatory Slot 1 everywhere.** |
| **Royal Seal of Eldre'Thalas** | `[item=18466]` | **`115` (`44.2%`)** | **`92` (`51.1%`)** | **`+30` Block Value** (`+60` Shield Slam base dmg!) + `+15` Nature Resistance. **BiS Slot 2** once Expertise-capped & on Nature bosses (`Nythus`, `Bandalar`, `Wild King`, `Umbrinoth`). |
| **Heart of Wyrmthalak** | `[item=22321]` | **`68` (`26.2%`)** | **`43` (`23.9%`)** | `+13` Fire Res + **`1.95 PPM` `Flame Lash [sp=27655]`** (`140` Fire dmg, `3×` vs. Orcs; procs on all melee/ranged hits). **BiS pure DPS Slot 2** on non-Undead bosses (`#1` Wild King, `#1` Council, `#1` Tangleclaw, `#1` Torment). |
| **Seal of the Dawn** | `[item=13209]` | **`27` (`10.4%`)** | `0` (`0.0%`) | Massive AP vs. Undead. **Mandatory Hyjal swap** on **Gharalis (`13/20 = 65%`)** & **Kathris (`11/20 = 55%`)**! |
| **Rune of the Guard Captain** | `[item=19120]` | `20` (`7.7%`) | `8` (`4.4%`) | `+14` AP + `+0.7%` Hit (`7` rating). Horde Hit filler when below `8%` cap. |
| **Darkmoon Card: Maelstrom** | `[item=19289]` | `12` (`4.6%`) | `14` (`7.8%`) | `1.0 PPM` Nature proc (`[sp=23687]`, bonus vs. Aquatic). Solid farm DPS trinket (`4/20` on Ala'ro & Del'lynar). |
| **Chained Essence of Eranikus** | `[item=10455]` | `0` (`0.0%`) | **`10` (`5.6%`)** | `10m` CD AoE poison cloud (`[sp=12766]` → `140` Nature/2s for `20s`, `2×` vs. Trolls). **Meta swap on `Umbrinoth` (`9/20 = 45%`!)** for multi-target/add burn + trash AoE. |
| **Blackhand's Breadth** | `[item=13965]` | `10` (`3.8%`) | `7` (`3.9%`) | **Forever Rework:** `5m` CD On-Use (`[sp=1318944]`): marks target for **`+5%` Crit for `20s`** (`+10%` vs. Orcs/Ogres). Strong burst swap on sub-2m kills. |
| **Cleansed Vilebranch Medallion** | `[item=270275]` | `10` (`3.8%`) | `1` (`0.6%`) | `+14` AP + `+0.7%` Hit (`7` rating). Alliance counterpart to Rune of the Guard Captain (`5/20 = 25%` on `Council of Thorns`). |
| **Gnomish Battle Chicken** | `[item=10725]` | `6` (`2.3%`) | `6` (`3.3%`) | `30m` CD summon (`Battle Squawk` `+5%` party melee haste; used by `#1` Gharalis & `#1` Del'lynar). |
| **The Hanging Thread** | `[item=278939]` | `2` (`0.8%`) | `7` (`3.9%`) | `+10` Stam, `+30` AP, `+15` Shadow Res + `3m` CD on-use (`[sp=17330]`). Used on Shadow/Barrow fights (`Tangleclaw`, `Sonya`). |
| **Hand of Justice** | `[item=11815]` | `7` (`2.7%`) | `4` (`2.2%`) | `+12` AP + `2%` extra attack (`[sp=15601]`). Pre-raid fallback; outperformed by `ACA`/`Royal Seal`/`Wyrmthalak`. |
| **Smolderweb's Eye** | `[item=13213]` | `6` (`2.3%`) | `2` (`1.1%`) | `+1.0%` Hit (`10` rating) + `+5` Nature Res + `8m` CD summon. Hit-cap bridge piece. |
| **Right Tusk of Umbrinoth** | `[item=280573]` | `3` (`1.2%`) | `0` (`0.0%`) | `+1.1%` Expertise + `1.75 PPM` `368–416` Shadowflame **vs. Demons ONLY (`[sp=1309323]`)**. BiS vs. Demon bosses (`Torment of the Sayaad`, `Umbrinoth`) once looted—rare due to Umbrinoth drop gate. |
| **Defender's Grip Stabilizer** | `[item=272440]` | `2` (`0.8%`) | `2` (`1.1%`) | `+13` Defense + `6m` CD `+8%` Block for `15s` (`[sp=1291105]`). Strictly progression/pre-raid. |
| **Seed of Eternity** | `[item=278208]` | `0` (`0.0%`) | `1` (`0.6%`) | `+10` Stam, `+10` Def + `6m` CD `+252` healing received for `20s` (`[sp=1308118]`). Pure progression emergency trinket (`1/20` on `Umbrinoth`). |

---

## 5. Enchants, Weapon Imbues & Consumables

Cross-checked against Wowhead Forever, `ui/specs/warrior/protection/presets.ts`, and both `#1` WCL deep-dives (`Blue Shout` Bandalar & `Gillas Vibes` Wild King). See also [Consumables & Enchants](../mechanics/consumables-and-enchants.md).

### 5.1 Slot-by-Slot Enchants (Defensive / Balanced vs. Threat / `#1` Live Meta)

| Slot | Balanced / Defensive Enchant | Threat / `#1` Live Meta Enchant | Verified IDs & Audit Notes |
| :--- | :--- | :--- | :--- |
| **Head** | `Lesser Arcanum of Constitution` (`+100` HP, `[ench=1503]`) | `Lesser Arcanum of Voracity` (`+8` Str, `[ench=1506]`) or `+1%` Attack Speed (`[ench=2543]`) | `#1` Bandalar used `+1%` Haste `[2543]`; `#1` Wild King used `+8` Str `[1506]`. |
| **Neck** | `Enchant Necklace - Deflection` (`[sp=1249060]`) or `Agility` (`[sp=1249059]`, `[ench=904]`) | **`Enchant Necklace - Strength`** (`+5` Str, `[sp=1249019]`, `[ench=856]`) | **Both `#1` Prot Warriors & Sim BiS** use `+5` Strength (`[ench=856]`). |
| **Shoulders** | `Chromatic Mantle of the Dawn` (`+5` All Res, `[ench=2488]`) | `Nature Mantle` (`+5` NR, `[ench=2486]`) or `Fire Mantle` (`+5` FR, `[ench=2483]`) | **Never leave shoulders unenchanted!** `#1` Bandalar ran `+5` NR `[2486]` (huge for Hyjal/Nythus); `#1` Wild King ran `+5` FR `[2483]`. |
| **Back** | **`Enchant Cloak - Agility`** (`+5` Agi, `[sp=1219587]`, `[ench=7667]`) | **`Enchant Cloak - Agility`** (`+5` Agi, `[sp=1219587]`, `[ench=7667]`) | Universal BiS across Guide, Sim, and both `#1` logs (beats `+70` Armor). |
| **Chest** | `Wild Leather Armor Kit` (`+4` Def / `+10` Stam, `[item=279258]`, `[ench=8719]`) or `+10` Stam (`[sp=20026]`, `[ench=1892]`) | **`Enchant Chest - Greater Stats`** (`+4` All Stats, `[sp=20025]`, `[ench=1891]`) | `#1` Bandalar used `+10` Stam `[1892]`; `#1` Wild King used `+4` Stats `[1891]`. |
| **Wrists** | `Superior Stamina` (`+9` Stam, `[sp=20011]`, `[ench=1886]`) | **`Superior Strength`** (`+9` Str, `[sp=20010]`, `[ench=1885]`) | **Both `#1` Prot Warriors** use `+9` Strength (`[ench=1885]`). |
| **Hands** | `Wild Leather Armor Kit` (`+4` Def / `+10` Stam, `[ench=8719]`) | **`Superior Strength`** (`+15` Str, `[sp=1248640]`, `[ench=2563]`) | Sim BiS uses `+15` Str `[2563]` (`#1` Wild King `[2563]`, `#1` Bandalar `[8719]`). |
| **Legs** | `Wild Leather Armor Kit` (`[ench=8719]`) or `+100` HP (`[ench=1503]`) | `Lesser Arcanum of Voracity` (`+8` Str, `[ench=1506]`) | `#1` Bandalar ran `+100` HP `[1503]`; `#1` Wild King ran `+8` Str `[1506]`. |
| **Feet** | `Wild Leather Armor Kit` (`[ench=8719]`) or **`Boots - Speed`** (`[sp=1328948]`, `[ench=8737]`) | **`Boots - Speed`** (`[ench=8737]`) or `Greater Agility` (`+7` Agi, `[ench=1887]`) | Movement speed (`[ench=8737]`) is mandatory for kiting/repositioning (`#1` Wild King). |
| **Main-Hand** | **`Enchant Weapon - Crusader`** (`[sp=20034]`, `[ench=1900]`, buff `Holy Strength [sp=20007]`) | **`Enchant Weapon - Crusader`** (`[ench=1900]`) | Universal BiS (`+100` Str + heal proc; `48%–53%` uptime on `#1` logs!). Do NOT waste MH on `+15` Agi unless purely undergeared. |
| **Shield** | `Excellent Stamina` (`[sp=1219581]`) / `Greater Stamina` (`+7`/`+9` Stam, `[ench=1886]`) | **`Thorium Shield Spike`** (`20–30` dmg/block, `[item=12645]`, `[ench=1704]`, hit `[sp=16624]`) | **100% of `#1` Prot logs + Sim BiS use `Thorium Shield Spike` (`[ench=1704]`)!** Adds `20–45+` free hits per boss + massive trash threat/DPS. |

### 5.2 Temporary Weapon Imbues — Classic+ Forever Windfury Stacking Rule!

> **CRITICAL FOREVER MECHANIC:** Unlike 2004 Vanilla 1.12 where main-hand sharpening stones blocked `Windfury Totem`, **temporary weapon stones STACK with `Windfury Totem [sp=10610]` in Classic+ Forever** (`sim/warrior/` + verified in live `#1` logs showing `Crusader Critical +2%` alongside `26–27` Windfury hits!).
- **BiS Weapon Stone:** **`Elemental Sharpening Stone [item=18262]`** (`[sp=22756]`, `+2%` Crit — **works on ALL melee weapons including Maces/Fists/Axes/Swords** in Forever!).
- **Budget / Pre-BiS Alternative:** `Dense Sharpening Stone [item=12404]` (`[sp=16138]`, `+8` weapon dmg, bladed) or `Dense Weightstone [item=12643]` (`[sp=16622]`, `+8` weapon dmg, blunt).

### 5.3 Consumables, Flasks, Food (`sp=` Verification) & `#1` Buff Cross-Check

| Category | Item & Exact Spell ID | Effect | Guide vs. Sim vs. Live `#1` Reality |
| :--- | :--- | :--- | :--- |
| **Flask** | **`Flask of the Titans [item=13510]`** (`[sp=17626]`)<br>**`Flask of Natural Precision [item=274275]`** (`[sp=1293742]`)<br>`Flask of Chromatic Resistance [item=13513]` (`[sp=17629]`) | `+1,200` HP (Titans)<br>`+30` Stam + `+2%` Expertise (Natural Precision)<br>`+25` All Res (Chromatic) | **Progression:** `Titans` (`+1,200` HP) or `Natural Precision` (huge pre-`6.5%` Expertise soft cap!). **Farm/Speed:** Both `#1` deep dives (`Bandalar` & `Wild King`) skipped flasks completely (`0` flask buff) while running full elixirs! |
| **Food (`Well Fed`)** | **Threat/DPS:** `Smoked Desert Dumplings [item=20452]` / `Bear Bruscitti [item=250070]` / `Steaming Stag Steak [item=250071]` → **`Well Fed [sp=1248422]`**<br>**Defensive:** `Clam Linguine [item=250081]` / `Savory Turtle Stew [item=250068]` → **`Well Fed [sp=1248406]`** | `+20` Strength (`[sp=1248422]`)<br>`+20` Stamina (`[sp=1248406]`)<br>*(Always paired with `Well Fed XP Boost [sp=1243969]`)* | **Both `#1` Prot Warriors & Sim BiS** run **`+20` Strength (`[sp=1248422]`)**! Audit exact `sp=` ID—never confuse `[sp=1243969]` XP aura with stat food. |
| **Tank / Health Elixirs** | **`Elixir of the Phalanx [item=250329]`** (`[sp=1250920]`)<br>`Gift of Arthas [item=9088]` (`[sp=11371]`)<br>`Troll's Blood Elixir [item=3826]` (`[sp=3223]`) | `+400` HP + `+500` Armor (replaces Fortitude + Defense elixirs!)<br>`+10` Shadow Res + `+8` phys dmg taken debuff on attacker | **100% uptime on both `#1` logs & Sim BiS.** `Phalanx` is mandatory; `Gift of Arthas` is free raid physical DPS! |
| **Offensive Elixirs / Jujus** | **`Elixir of the Mongoose [item=13452]`** (`[sp=17538]`)<br>**`Juju Power [item=12451]`** (`[sp=16323]`) / `Greater Strength [item=9206]` (`[sp=11405]`)<br>**`Juju Might [item=12460]`** (`[sp=16329]`) / `Winterfall Firewater [item=12820]` (`[sp=17038]`)<br>`Elixir of Minor Force [item=247755]` / `Bogling Root [item=5206]` | `+25` Agi / `+2%` Crit<br>`+30` Str (Juju) / `+25` Str (Elixir; **do NOT stack**)<br>`+40` AP (Juju) / `+35` AP (Firewater; **do NOT stack**)<br>`+1` flat phys dmg | Note: `Elixir of the Grizzly` crit does **not** stack with `Mongoose`. `#1` logs run `Mongoose` + `Juju Power`/`Greater Str` + `Firewater`/`Juju Might`. |
| **Special Stackables** | **`Rumsey Rum Black Label [item=21151]`** (`[sp=25804]`)<br>**`Dragonbreath Chili [item=12217]`** (buff `[sp=15852]`, hit `[sp=15851]`)<br>**`R.O.I.D.S. [item=8410]`** (`[sp=10667]`) / `Lung Juice Cocktail [item=8411]` (`[sp=10668]`) | `+15` Stamina (`+150`–`165` HP)<br>Fire-breath melee proc (stacks WITH `Well Fed`!)<br>`+25` Str (`R.O.I.D.S.`) or `+25` Stam (`Lung Juice`) | **Both `#1` logs** run `Rumsey Rum [sp=25804]` + `Dragonbreath Chili [sp=15851]` (`+10.2 DPS` on Bandalar!). `#1` Wild King also stacked `Rage of Ages [sp=10667]` (`R.O.I.D.S.`). |
| **Combat Potions (`2m` CD)** | **`Mighty Rage Potion [item=13442]`** (`[sp=17528]`)<br>**`Greater Stoneshield Potion [item=13455]`** (`[sp=17540]`)<br>`Major Frenzy Potion [item=250943]` (`[sp=1251940]`)<br>`Potion of Demon Slaying [item=9224]` (`[sp=11406]`) | `+45–75` Rage + `+60` Str (`20s`)<br>`+2,000` Armor (`2m`)<br>`+80` AP<br>`+265` AP vs. Demons (`5m`) | **Live `#1` Meta:** Pre-pot `Greater Stoneshield` (`-2s`, heavy physical) or `Demon Slaying` (on Demons like `Torment`/`Umbrinoth`), then pop **`Mighty Rage Potion`** during `<20%` Execute burn (`1–2` casts per boss on `#1` logs)! |
| **Explosives (`1m` CD)** | **`Goblin Sapper Charge [item=10646]`** (`[sp=13241]`)<br>**`SAF-T Clever Dynamite [item=260814]`** (`[sp=1269282]`) / `Dense Dynamite [item=18641]` | Instant off-GCD AoE burst (`5m` CD)<br>No stun tag (bosses don't resist like EZ-Thro Dark Bomb!) | **`#1` Wild King** gained `+15.5 DPS` from 1 Sapper. **Never channel `1.0s` `Thorium Grenade` while below `60%` HP on hard-hitting bosses**—casting disables Block/Dodge/Parry! |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

> **Cross-Tank Meta Context (`2026-12-30`):** Across the 22 Phase 1 bosses, **Protection Warrior leads all tanks in Top-20 median DPS** on `Bandalar` (`882.3`), `Old Gloomlurker` (`826.4`), `Khalith the Dreadspinner` (`741.7`), and `Torment of the Sayaad` (`845.0`), and finishes `#2` overall on almost every other boss while providing irreplaceable `Sunder Armor`, `Thunder Clap`, `Shield Wall`, and `Shield Slam` magic dispels.

### 6.1 Hyjal Summit (20-Man — All 13 Bosses)

| # | Boss (ID) | `#1` DPS | Top-20 Med | Med Kill | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3`) | Fight-Specific Tips, Tricks & Swaps |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | **`964.9`** | `882.3` | `2:03` | `3/16/32` (`7`), `4/15/32` (`5`) | `ACA` (`18`), `Royal Seal` (`10`), `Wyrmthalak` (`5`) | **Prot Warrior #1 tank boss.** Stack Treants on Bandalar; pop **`Retaliation [sp=20230]`** (`+55.5 DPS` on `#1`!), spam **`Cleave`** + **`Thunder Clap`**, and pair **`Shield Wall + Berserker + Recklessness + Mighty Rage`** at `<20%` (`#1` landed `11` Executes at `100%` crit = `160.7 DPS`). `Dragonbreath Chili` shines (`+10.2 DPS`). |
| 2 | **Ancient of Decay** (`3344`) | **`801.0`** | `700.8` | `1:09` | `1/18/32` (`5`), `4/15/32` (`4`) | `ACA` (`17`), `Royal Seal` (`5`), `Wyrmthalak` (`4`) | Fast `~1:09` burn favors `1/18/32` / `0/18/33` (`#1` Bruss Ww) + `Gnomish Battle Chicken` (`3/20`). Keep `Thunder Clap` + `Demo Shout` up immediately; pool Rage through `Spore Explosion` / `Rotting Breath` pauses and burn `<20%` Execute hard. |
| 3 | **Time-Lost Battalion** (`3339`) | **`628.8`** | `571.0` | `2:31` | `3/16/32` (`5`), `4/15/32` (`4`) | `ACA` (`19`), `Royal Seal` (`9`), `Wyrmthalak` (`7`) | Multi-phase add transitions (`Vaelorian` / `Basaltus`). **Avoid double stance-dancing** during target swaps (dumps Rage). Use `Reckless Swings` + `Bloodrage` on transitions; prioritize `Shield Block` + `Revenge` when actively tanking, and swap to Berserker Execute as each target nears `<20%`. |
| 4 | **Sylvestris & Stormwraith** (`3340`) | **`849.1`** | `737.4` | `2:38` | `3/16/32` (`8`), `1/18/32` (`4`) | `ACA` (`17`), `Wyrmthalak` (`8`), `Royal Seal` (`8`) | Dual-target cleave (`Cleave` + `Thunder Clap` + `Retaliation` value). **High melee crit risk**—never let `Shield Block` or `Demo Shout` lapse while tanking Stormwraith/Sylvestris. Use `Vanguard` Charge / `Intercept` to instantly close `Storm Leap` gaps. |
| 5 | **Priestess of the Eclipse** (`3341`) | **`807.1`** | `666.0` | `1:36` | `1/18/32` (`6`), `0/18/33` (`3`) | `ACA` (`18`), `Royal Seal` (`11`), `Wyrmthalak` (`3`) | **Low incoming melee swings = Rage starvation trap!** `1/18/32` (`Reckless Swings` + `Imp. Execute`) dominates (`9/20` combined w/ `0/18/33`). Press `Reckless Swings` on strict `15s` CD + `Mighty Rage` + offensive trinket (`Wyrmthalak` / `Chicken`). Kick/watch `Starfall` & reposition cleanly on `Lunar Mark`. |
| 6 | **The Restoration of Ala'ro** (`3342`) | **`625.6`** | `552.3` | `2:58` | `4/15/32` (`7`), `3/16/32` (`5`) | `ACA` (`14`), `Royal Seal` (`10`), `Wyrmthalak` (`6`) | Multi-wave gauntlet with `Huntress Sylandris` (`Lunar Rage` burst!), `Druids of the Talon` (`Debilitate`), and `Elder Minderel` (`Crystallize`). Maintain **`Demo Shout` & `Shield Block`** on every wave (`4/15/32` leads!). Push DPS to kill before 2nd `Crystallize`; `DMC: Maelstrom` (`4/20`) & `Seal of the Dawn` (`2/20`) appear on waves. |
| 7 | **Tracker Stillwind** (`3343`) | **`786.7`** | `661.6` | `2:18` | `4/15/32` (`6`), `2/17/32` (`4`) | `ACA` (`18`), **`Royal Seal` (`15`)**, `Wyrmthalak` (`4`) | **Ranged-Attack `Shield Block` Showcase!** Stillwind's physical ranged shots/volleys CAN be blocked by `Shield Block` (triggering `Shield Spec` Rage & `Revenge`), pushing `Royal Seal` (`+30` BV) to `75%` adoption! Use `Intercept` immediately out of `Freezing Trap` / `Howling Wind` knockbacks. |
| 8 | **Old Gloomlurker** (`3338`) | **`995.4`** | `826.4` | `1:47` | `4/15/32` (`8`), `3/16/32` (`5`) | `ACA` (`19`), `Royal Seal` (`7`), `Wyrmthalak` (`6`) | **Prot Warrior #1 tank boss.** Heavy physical melee + cleave adds = infinite Rage, high `Revenge` & `Cleave` throughput, huge `Retaliation` value. Stay active on GCDs during `Beseech the Mists` (never queue HS-only dead gaps). |
| 9 | **Gharalis the Abyssal** (`3345`) | **`712.3`** | `581.1` | `2:19` | `3/16/32` (`7`), `4/15/32` (`5`) | `ACA` (`16`), **`Seal of the Dawn` (`13`)**, `Wyrmthalak` (`5`) | **UNDEAD BOSS — SWAP IN `Seal of the Dawn [item=13209]` (`65%` Top-20 adoption)!** `#1` Gillas also popped `Gnomish Battle Chicken`. Maintain `65%+` `Shield Block` + `Demo Shout`; expect scripted `8s` `Piercing Wail [sp=1287735]` tail stun (not a player error). |
| 10 | **Kathris the Haunted** (`3346`) | **`671.2`** | `568.8` | `1:55` | `1/18/32` (`6`), `3/16/32` (`4`) | `ACA` (`17`), **`Seal of the Dawn` (`11`)**, `Royal Seal` (`6`) | **UNDEAD + LOW-MELEE CASTER — SWAP IN `Seal of the Dawn [item=13209]` (`55%` adoption, worn by `#1` Kalle Mask)!** Almost zero melee hits = zero `Revenge` procs; **`1/18/32` (`Reckless Swings` + `Imp. Execute`)** dominates. Help interrupt `Shriek` & burst `Fragmented Soul` intermissions (`Soul Tether`). |
| 11 | **Council of Thorns** (`3347`) | **`1,027.9`** | `836.4` | `2:58` | `3/16/32` (`9`), `4/15/32` (`4`) | `ACA` (`18`), `Wyrmthalak` (`5`), `Royal Seal` (`5`), `Vilebranch` (`5`) | **Hardest physical tank check in Hyjal (Baelin Ashleaf `Maul` + Melee + Treants!).** Refresh `Greater Stoneshield Potion` at `1:55`, maintain **`60%+` `Shield Block` + `100%` `Demo Shout`**, never channel `1.0s` grenades at low HP, and use `Retaliation` + `Cleave` + `Sapper` + `Smokey's Lighter` (`2/20`) on stacked council/adds! |
| 12 | **Nythus the Dreambound** (`3348`) | **`700.6`** | `612.3` | `3:04` | `4/15/32` (`4`), `1/18/32` (`4`), `3/16/32` (`4`) | `ACA` (`16`), **`Royal Seal` (`13`)**, `Wyrmthalak` (`7`) | **`Breath of Decay [sp=1315237]` (`3.0s` cast, `~6,431` Nature dmg) CANNOT BE BLOCKED!** Sidestep `Crushing Brambles [sp=1271000]` after tick #1, wear `+5` NR shoulder enchant + `Royal Seal` (`+15` NR, `65%` adoption) + `Rumsey Rum`, and **proactively bind `Last Stand` / `Shield Wall` / `Damage Sigmoid` to Breath casts** (don't lock your pot CD on Stoneshield right before a Nature Breath!). |
| 13 | **The Wild King** (`3349`) | **`741.3`** | `610.5` | `3:33` | `3/16/32` (`7`), `1/18/32` (`3`), `2/17/32` (`3`) | `ACA` (`16`), **`Royal Seal` (`13`)**, `Wyrmthalak` (`5`) | **Final Boss Benchmark (`#1` Gillas Vibes `1/18/32`):** `25` `Shield Blocks` (`66.1%`), `24` `Shield Slams`, `10` `Reckless Swings`, `14` `Sunders` (`97.7%` up), `89.9%` `Demo Shout`, `82.1%` `Rend`, **`2` `Mighty Rage Potions`**, and **`21` `<20%` `Executes` (`149.7 DPS`, `20.2%` of total dmg)!** Coordinate `Dire Laceration` swaps with `Taunt → Challenging Shout → Mocking Blow` backup chain. |

### 6.2 The Barrow Deeps (10-Man — All 9 Bosses)

> **10-Man Solo-Tank Speed Meta:** Every Top-10 Barrow Deeps speed clear runs **1 Solo Tank + 2 Healers + 7 DPS** (flexing a 3rd healer on `Umbrinoth`). Splitting boss swings across 2 tanks actively *starves* a Protection Warrior of `Shield Spec`/`Master of Defense` Rage, `Revenge`, and `Enrage` uptime!

| # | Boss (ID) | `#1` DPS | Top-20 Med | Med Kill | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3`) | Fight-Specific Tips, Tricks & Swaps |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **`1,029.9`** | `961.9` | `1:54` | **`3/16/32` (`10`)**, `1/18/32` (`4`) | `ACA` (`18`), `Royal Seal` (`8`), `Wyrmthalak` (`6`) | **Solo-tank Boss + `Corrupted Tears` stacked** for massive `Cleave` + `Thorium Spike` + `Thunder Clap` + `Sapper` throughput (`50%` Top-20 run `3/16/32`). Keep `Shield Block` (`8–9 CPM`) + `Demo Shout` up (heavy physical crits/crushes!). Pair `Shield Wall + Berserker + Recklessness + Mighty Rage` at `<20%`. |
| 2 | **Khalith the Dreadspinner** (`3489`) | **`889.4`** | `741.7` | `2:08` | `3/16/32` (`5`), `1/18/32` (`3`), `2/17/32` (`3`) | **`ACA` (`20/20`!)**, `Royal Seal` (`8`), `Wyrmthalak` (`6`) | **Prot Warrior #1 tank boss.** **`Khalith` has ZERO melee attacks and no threat table** (only `Fixate` + `Coiled Gallows` cocoons). **NEVER off-tank Khalith with 1H+Shield!** Solo-tank **`Broodweaver Arrax` dragged ON TOP of Khalith** (`8+ CPM` `Shield Block`, `Demo Shout` + `TC` on Arrax, **`~19 CPM` `Cleave` across both bosses** = `300+ DPS` on `#1`!). Break any `Coiled Gallows` immediately to kill before `2:20` chain-cocoon enrage. |
| 3 | **Amethrax** (`3484`) | **`709.4`** | `581.4` | `1:49` | `1/18/32` (`6`), `3/16/32` (`5`), `2/17/32` (`5`) | `ACA` (`17`), `Royal Seal` (`10`), `Wyrmthalak` (`5`) | Clean solo-tank physical fight (`~490` total raid tank DTPS—zero reason to split-tank!). Maintain `7.5+ CPM` `Shield Block` to erase `11%` crushes, then swap to Battle/Berserker Stance `<20%` (`#1` landed `12` Executes for `229 DPS`!). Keep `Battle Shout` refreshed if DPS Warriors range you. |
| 4 | **Elder Tangleclaw** (`3486`) | **`1,053.2`** | `847.2` | `1:59` | `3/16/32` (`6`), `4/15/32` (`6`) | `ACA` (`15`), `Royal Seal` (`11`), `Wyrmthalak` (`5`) | **Solo-tank Boss + `Raging Rumblers` stacked** and pop **`Retaliation [sp=20230]`** (`#1` Gillas gained **`+96.3 DPS` / `8,129` dmg** from 19 Retaliation hits!), `Cleave`, `Thunder Clap`, and `Thorium Shield Spike` (blocks every tiny Rumbler swing for infinite Rage + spike procs!). |
| 5 | **Chillhowl** (`3491`) | **`812.4`** | `681.6` | `1:21` | `1/18/32` (`5`), `4/15/32` (`4`), `3/16/32` (`4`) | `ACA` (`16`), `Royal Seal` (`9`), `Wyrmthalak` (`6`) | **CRITICAL PULL CHECK:** Clear the **`Deepscar Seer`** trash mob **100% dead** before engaging Chillhowl (pulling it with Chillhowl buffs the boss with `Fury of the Deep Scar` and steals `22%` of raid parse DPS!). Solo-tank all `Rime Slams` with `70%+` `Shield Block`, weave `Rend` + `Reckless Swings`, and burn `<20%` Executes (`1:21` kill!). |
| 6 | **Torment of the Sayaad** (`3485`) | **`1,005.4`** | `845.0` | `1:39` | **`3/16/32` (`9`)**, `1/18/32` (`3`), `4/15/32` (`3`) | `ACA` (`18`), **`Royal Seal` (`14`)**, `Wyrmthalak` (`4`) | **Prot Warrior #1 tank boss — BOTH `Ravus` & `Darlissa` ARE DEMONS!** **Stack BOTH bosses together in `Windfury Totem` range** (splitting them kills Cleave & WF procs!). Pop **`Potion of Demon Slaying [item=9224]`** pre-pull (`+265` AP for `5m`!), equip `Right Tusk of Umbrinoth` if owned, pop **`Retaliation`** (`+70.5 DPS` on `#1`!), and spam **`Cleave` (`26.9 CPM` on `#1`!)** + `10 CPM` `Shield Block`. |
| 7 | **Del'lynar Songwood** (`3487`) | **`488.3`** | `418.2` | `2:21` | `3/16/32` (`8`), `1/18/32` (`4`), `4/15/32` (`4`) | `ACA` (`16`), `Royal Seal` (`11`), `Wyrmthalak` (`5`), `Maelstrom` (`4`) | Low-melee / downtime encounter (`~365` combined DTPS). Solo-tank all `Arcane Orbs`; press `Reckless Swings` on CD, weave `Rend`, and swap to **`Berserker`/`Battle` Execute for `~30%` of the fight**! `#1` Shunar Exiled cheesed `Arcanite Dragonling [item=16022]` + `Gnomish Battle Chicken [item=10725]` for passive pet DPS during movement. |
| 8 | **Sonya Darkhallow** (`3490`) | **`485.7`** | `389.0` | `4:17` | `3/16/32` (`7`), `1/18/32` (`4`), `4/15/32` (`4`) | `ACA` (`17`), **`Royal Seal` (`13`)**, `Wyrmthalak` (`5`) | Long `4:17` endurance fight with `Forceful Kicks` + `Avatar of Vengeance` (Shadow-melee crushes!). Maintain **`60%+` `Shield Block` (`6.9+ CPM`)** + `Demo Shout` + `Thunder Clap` + `Greater Stoneshield` pre-pot, press `Reckless Swings` on CD (`7+` casts = `28%` uptime on `#1`!), and save `Shield Wall` + `Mighty Rage` for `<20%` Execute. |
| 9 | **Umbrinoth** (`3488`) | **`674.1`** | `627.1` | **`8:02`** | `3/16/32` (`7`), `1/18/32` (`4`), `4/15/32` (`4`) | `ACA` (`18`), **`Chained Essence` (`9`)**, `Royal Seal` (`8`) | **8-Minute Demon Endurance Boss — HUGE Trinket Meta Shift!** **`Chained Essence of Eranikus [item=10455]` surges to `45%` (`9/20`)** for multi-target/add phase AoE (`10m` CD fits neatly), paired with `ACA` (`90%`) / `Royal Seal` (`40%`) / `Seed of Eternity` (`1/20` prog). Pop **`Potion of Demon Slaying [item=9224]`** (refresh at `5:00`!) or cycle `Greater Stoneshield` / `Mighty Rage` across `4` potion windows, rotate `4m` `Shield Wall` (`2` uses!) & `3m` `Last Stand` (`2–3` uses!), and keep `Demo Shout` + `TC` + `Shield Block` locked at high uptime. |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Future weekly raid analysts auditing a Protection Warrior MUST check these **12 exact combat-log failure modes**:

1. **Low `Shield Block [sp=2565]` Uptime (`<55%` / `<6.5 CPM`) & Avoidable Boss Melee Crits/Crushes:**
   - Check incoming melee table for `>0.5%` boss melee crits or `>2%` crushing blows. Live `#1` Prot Warriors sustain **`58%–71%` uptime (`6.9–10.2 CPM`)** because `Shield Block` is **off-GCD** and **Rage-neutral** (`10` cost, `+5` Rage/block via `Shield Spec`). Also verify `Shield Block` is pressed during **ranged physical pulls/bosses** (`Tracker Stillwind`, `Vor'danaar` packs) where it blocks `Shoot`/`Glaive` and procs `Revenge` + Rage!
2. **`Sunder Armor [sp=11597]` Over-Spam (`>7.5 CPM` or Casting Sunder While `Shield Slam` Is Ready):**
   - Flag any tank casting `10–18 CPM` Sunder (`25–44` casts/boss) or pressing Sunder when `Shield Slam` has been off CD (`≥6.0s`). Sunder deals **`0` damage** (there is no `Devastate`, and `Split [sp=1308463]` is `Amalgamation Splitter`'s weapon proc, NOT Sunder!). Target `4.3–6.5 CPM` (`96%+` uptime) and pour saved GCDs/Rage into `Shield Slam`, `Revenge`, `Rend`, `Thunder Clap`, and `Shield Block`.
3. **Spec'd Into `Reckless Swings [sp=1329555]` (`3/16/32` / `1/18/32`) and Never Pressing It (`<2.0 CPM`):**
   - Check cast count of `[sp=1329555]` (`15s` CD). `#1` Prot Warriors hit **`2.5–3.5 CPM` (`25%–33%` uptime of `[sp=1337215]`)**. Casting it `0–2` times per boss turns your 16th Fury point into a dead talent and starves `Heroic Strike`/`Execute`.
4. **Skipping `<20%` `Execute [sp=20662]` Stance-Weaving (`0` Executes on Safe/Farm Bosses):**
   - Staying `100%` Defensive Stance through `<20%` costs **`120–230 DPS` per boss** (`Execute [sp=20647]` is `16.7%–20.2%` of `#1` total boss DPS!). Check that the tank uses `Shield Wall [sp=871]` (decoupled `4m` CD!) to cover `Berserker Stance [sp=2458]` + `Recklessness [sp=1719]` + `Mighty Rage Potion [sp=17528]`—or uses safer `Battle Stance [sp=2457]` (`-10%` less DTPS than Berserker) when `Recklessness` is down.
5. **Unbound / Forgotten Decoupled Cooldowns (`Retaliation [sp=20230]`, `Shield Wall [sp=871]`, `Last Stand [sp=12975]`):**
   - `Retaliation` (`15m` CD), `Shield Wall` (`4m` CD w/ `2/2` talent), and `Last Stand` (`3m` CD, off-GCD) are **100% independent**! Flag `0` `Retaliation` casts across a full Hyjal/Barrow clear (`+55–96 DPS` free on `Bandalar`, `Elder Tangleclaw`, `Torment`, `Council`) and flag **any death where off-GCD `Last Stand` or `Shield Wall` sat ready** (especially during `3.0s`-cast `Nythus` `Breath of Decay [sp=1315237]` where pressing `Shield Block` does nothing!).
6. **Unused `Adaptive Combat Assistant` (`Damage Sigmoid [sp=1291097]`):**
   - `86%` of Top-20 tanks equip `ACA [item=272437]`, yet many forget to keybind its **`5m` CD off-GCD `450` all-school absorb + `100` AoE Nature reflect (`Sigmoid Revenge [sp=1291099]`)**. Expect `1` cast on every boss where it's off CD—and especially before fatal burst windows!
7. **Collapsed Raid Debuffs & Shouts (`Demoralizing Shout [sp=11556]`, `Thunder Clap [sp=11581]`, `Battle Shout [sp=11551]`):**
   - Flag `<80%` `Demo Shout` uptime on physical bosses (or `0` casts across 20+ trash pulls), `<70%` `Thunder Clap` uptime (remember: **usable in Defensive Stance** on Forever!), and **`0%` `Battle Shout`** when no DPS Warrior is in the tank's party (`-232+` AP lost for the entire melee/tank group).
8. **Channeling `1.0s` `Thorium Grenade` Below `60%` HP on Heavy Physical Bosses:**
   - Casting any spell with a cast bar **disables Block, Dodge, and Parry for the entire cast duration**. Flag any tank death preceded by a `Thorium Grenade` cast bar instead of instant off-GCD `Goblin Sapper Charge` / `Shield Block` / `Healthstone` / `Major Healing Potion`.
9. **Off-Tanking With 1H+Shield in Berserker Stance Taking `0` Swings (e.g., `Khalith`, Single-Tank Bosses):**
   - Taking `0` melee hits eliminates `Revenge`, `Enrage`, `Shield Spec`, and `Master of Defense` (`-60%` of Prot Warrior output). On 1-tank bosses or `0`-melee bosses (`Khalith`), either **solo-tank stacked (`Arrax + Khalith`, `Ravus + Darlissa`)** or have the off-tank swap to **2H / Dual-Wield DPS gear**!
10. **Missing Forever Enchants & Weapon Imbues (`Thorium Shield Spike`, `Elemental Sharpening Stone`, Unenchanted Shoulders):**
    - Flag missing **`Elemental Sharpening Stone [item=18262]`** (stacks WITH `Windfury Totem [sp=10610]` in Forever—zero excuse to leave MH bare!), missing **`Thorium Shield Spike [item=12645]` (`[ench=1704]`)** on shield (`100%` of `#1` logs), missing shoulder resistance enchant (`[ench=2486]` NR / `[ench=2483]` FR / `[ench=2488]` Chromatic), or zoning in with a PvP Insignia instead of `ACA`/`Royal Seal`/`Wyrmthalak`/`Seal of the Dawn` (on Gharalis/Kathris).
11. **Exact-`sp=` Consumable Audit Traps & Combat Potion Neglect:**
    - Verify **`Well Fed [sp=1248422]` (`+20` Str)** or **`[sp=1248406]` (`+20` Stam)** independently of `Well Fed XP Boost [sp=1243969]`. Check for expired **`Rumsey Rum Black Label [sp=25804]`** (`+150`–`165` HP) on late bosses, missing **`Elixir of the Phalanx [sp=1250920]`**, missing **`Gift of Arthas [sp=11371]`**, missing **`Dragonbreath Chili [sp=15851]`**, and **`0` Combat Potions** (`Mighty Rage [sp=17528]` / `Greater Stoneshield [sp=17540]` / `Demon Slaying [sp=11406]` on `Torment`/`Umbrinoth`).
12. **Phase 1 Trainer-Rank Guard & `Shield Slam` Offensive Dispel Missed Opportunities:**
    - **Do NOT false-flag** `Revenge R5 [sp=11601]`, `Heroic Strike R8 [sp=11567]`, or `Battle Shout R6 [sp=11551]` as "downranks" in Phase 1 (AQ20 books aren't out yet). Conversely, *do* audit whether the tank uses `Shield Slam [sp=23925]` (`50%` Magic dispel) and `Shield Bash [sp=72/1672]` (`12s` interrupt) on high-value trash/boss buffs and casts (`Starfall`, `Renew`, `Regrowth`, `Bloodlust`).
