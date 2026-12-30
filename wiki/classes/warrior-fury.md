# Fury Warrior — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 Meta:** `2026-12-30` (Hyjal Summit 20m & The Barrow Deeps 10m)
> **APLs:** [fury.apl.json](../apls/warrior/dps/fury.apl.json) · [fury_2h.apl.json](../apls/warrior/dps/fury_2h.apl.json) · [arms.apl.json](../apls/warrior/dps/arms.apl.json)
> **Cross-Links:** [Arms Warrior](./warrior-arms.md) · [Protection Warrior](./warrior-protection.md) · [Global Mechanics & Racials](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit (3002)](../bosses/hyjal-summit.md) · [The Barrow Deeps (3003)](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Fury Warrior in Classic+ Forever is the **#1 overall DPS specialization in Hyjal Summit (20m)** (`1,230.0` avg Top-20 median, `1,370.4` avg `#1`) and **#2 overall DPS specialization in The Barrow Deeps (10m)** (`1,141.1` avg Top-20 median, `1,279.7` avg `#1`, behind only Subtlety Rogue at `1,192.9`). Across all 22 Phase 1 raid bosses, Fury outperforms [Arms Warrior](./warrior-arms.md) on **21 of 22 encounters** (every single Hyjal boss and 8 of 9 Barrow Deeps bosses), trailing Arms only on the high-downtime `Sonya Darkhallow` fight (`742.0` vs. `765.9` median).

### Major Classic+ Forever Discrepancies (Guide vs. Sim vs. Live Top-20)

| Topic | Wowhead Forever Guide (`1.60.1`) | Wowsims Forever (`3fd7059`) | Live Top-20 Meta (`2026-12-30`) | Analyst Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Endgame Viability** | Early Nov 22 overview warns Fury is *"in a very rough spot"* due to normalized rage & no world buffs. | Strongest Warrior spec in Phase 1 dual-wield BiS; `Fury 2H` preset commented out. | **#1 DPS overall in Hyjal** (`1,230.0` med), **#2 in Barrow** (`1,141.1` med); #1 overall on 5 bosses, #2 on 9 bosses. | **Ignore early guide pessimism** — Fury dominates live raids through dual-hand WW, Cleave, Enrage uptime, and Execute scaling. |
| **DW (`18/33/0`) vs. 2H Fury (`20/31/0`)** | Features `18/33/0` DW + `20/31/0` 2H Fury (`Destiny`) side-by-side. | `Fury 2H` presets hidden/disabled in `ui/specs/warrior/dps/presets.ts`. | **99.5% Dual Wield** (`387/440 = 88.0%` `18/33/0`; `49/440 = 11.1%` `17/34/0`); only **`2/440 (0.5%)`** run `20/31/0` 2H Fury. | Audit 2H Fury raiders to swap to DW (or [Arms](./warrior-arms.md) if locked to a 2H). |
| **Trinket Meta** | Lists `DMC: Maelstrom`, `Blackhand's Breadth`, `Heart of Wyrmthalak`; **omits `Gnomish Battle Chicken [10725]`**, `Wild God's Favor [278487]`, `Cleansed Vilebranch Medallion [270275]`, and `Chained Essence of Eranikus [10455]`. | BiS wears `Heart of Wyrmthalak [22321]` + `DMC: Maelstrom [19289]`; APL includes `Blackhand's Breadth [13965]` & `Gnomish Battle Chicken [10725]`. | `Wyrmthalak` **`383/440 (87.0%)`**, `DMC: Maelstrom` `157/440 (35.7%)`, `Blackhand's Breadth` `111/440 (25.2%)`, `HoJ` `90/440 (20.5%)`, **`Battle Chicken` `63/440 (14.3%)`** (`#1` on 5 bosses!), `Seal of the Dawn` `37/40 (92.5%)` on Undead bosses, `Wild God's Favor` `10/40 (25%)` on Barrow Beasts. | **Always audit boss-type trinket swaps** (Undead, Beasts, Forest/Grassland, Stacked AoE) and Engineering `Battle Chicken`. |
| **HS / Cleave Rage Thresholds & `Spearing Strike`** | Recommends `Heroic Strike >65` Rage, `Cleave >60` Rage, `Overpower <40`, and casting `Spearing Strike` *"only when already in Battle Stance"*. | `fury.apl.json` queues **`HS ≥35` Rage** (ST, >20%), **`Cleave ≥25` Rage** (2+ targets), caps Battle Stance swap at **`≤35` Rage**, and **actively stance-dances for `Spearing Strike`** on cooldown during `Delay Check`. | `#1` Bandalar (`Imlomu Warr`, `1,808.5 DPS`) cast `Cleave` 26× (`13.6 CPM`), `Battle Stance` 6×, `Spearing Strike` 4×, `Rend` 3×, maintaining `91.3%` BT and `95.4%` Flurry uptime. | Use Wowsims `≤35` Rage swap gate and lower HS/Cleave thresholds—waiting until 65 Rage bleeds white-hit/queue value and caps Rage under Enrage/AoE. |
| **Boots & Gloves Enchants** | Recommends `Enchant Boots - Speed [sp=1328948]` and `Enchant Gloves - Greater Strength [sp=20013]` (`+10 Str`). | `bis_fury.gear.json` uses `+7 Agility [ench=1887]` on boots (zero movement sim) and **`+15 Strength [ench=2563]`** on gloves. | Live `#1` Bandalar runs **`Speed Increase [ench=8737]`** on boots AND **`+15 Strength [ench=2563]`** on gloves. | **Run `Speed [ench=8737]` on boots** (uptime > 7 Agi on real bosses) and **`+15 Strength [ench=2563]`** on gloves. |
| **AP Consumable & SP Elixirs** | Recommends `Juju Might [12460]` (`+40 AP`, 10m) and `Elixir of Minor Force [247755]`; omits `Bogling Root [5206]`. | Defaults use `Juju Might`, `Bogling Root [5206]` (`+1` phys dmg), `SAF-T Clever Dynamite [260814]`; `SPCoef = 0` on `Flame Lash` / `Chili` / explosives. | Live `#1`s overwhelmingly run **`Winterfall Firewater [12820 / sp=17038]`** (`+35 AP`, 30m) for raid convenience; `#1` Bandalar also stacked `Greater Arcane Elixir [sp=17539]` + `Fire Power [sp=7844]` (non-conflicting slots). | `Firewater` is completely acceptable over `Juju Might` (`-5 AP` for 3× duration); flag missing `Flask of Natural Aggression [sp=1293741]` and `Mongoose [sp=17538]` first. |

---

### Core Engine Mechanics & Forever Changes (Verified from `wowsims/forever` Go Code)

1. **Normalized Rage Generation (`sim/core/rage.go`) — Cataclysm-Style Formula:**
   - Auto-attack rage no longer scales with damage dealt; it scales strictly with weapon swing speed, hand, 2H multiplier, and crits:
     ```text
     baseRage  = 3.46 × weaponSpeed × handMultiplier     (MH = 1.0, OH = 0.5 × DWSpecRageMult)
     twoHand   = baseRage × (4.5 / 3.46)                 (×1.3006 for 2H weapons)
     critRage  = swingRage × 2.0                         (CritRageBonus = +100%, Rule of Rage [sp=1322574])
     ```
   - With `5/5 Dual Wield Specialization [sp=23584]`, off-hand rage is multiplied by **`1.50`** (`+10/20/30/40/50%` curve — **NOT** the tooltip's base-rank `+5%`!). Thus an OH swing generates `3.46 × 0.5 × 1.50 = 2.595 × speed` (vs. `3.46 × speed` MH), making **off-hand crits and hits critical to rage income**.
   - **Damage-Taken Rage (`sim/core/rage.go`):**
     ```text
     c(L) = 0.0091107836·L² + 3.225598133·L + 4.2652911   (c(60) = 230.6, c(63) = 243.64)
     rage = 2.5 × (1 − A) × preMitDamage / c(L) × schoolMult × berserkerRageMult
     ```
     - Assumed armor `A = 0.40` at level 63. **Critically, `SpellDamageTakenRageMultiplier = 2.0`** — every non-physical spell hit, every periodic DoT tick, and every non-white physical special taken grants **2× rage**! Combining this with `Berserker Rage [sp=18499]` (`berserkerRageDamageTakenRageMultiplier = 2.0`) yields **4× damage-taken rage** during predictable raid AoE/DoTs (e.g., Bandalar, Gloomlurker, Chillhowl, Umbrinoth).
   - **World Buffs Removed & Armor Debuffs Non-Stacking:** `Faerie Fire [sp=9907]` and `Curse of Recklessness [sp=11717]` no longer stack armor reduction; bosses retain higher effective armor, amplifying `Sunder Armor [sp=11597]` (`-450` × 5 = `-2,250`), `Expose Armor`, `Windfury Totem [sp=10614]`, and `Leader of the Pack [sp=17007]`.

2. **Heroic Strike Queueing Bug REMOVED (`sim/core/spell_outcome.go`, `sim/warrior/heroic_strike_cleave.go`):**
   - Queuing `Heroic Strike [sp=11567]` or `Cleave [sp=20569]` **no longer removes the `+19%` dual-wield miss penalty from off-hand white swings** (`GetPhysicalMissChance` always adds `0.19` whenever `IsDualWielding`). Do **not** waste APM attempting Vanilla HS-queue cancel macros.
   - To compensate, Fury gained **`Furious Precision [sp=1323963]`** (3/3 = **`+10%` off-hand hit chance**, curve `4% / 7% / 10%`), reducing off-hand white miss from `27%` to `17%` before gear hit (only `9%` OH white miss at the `8%` yellow hit cap!).
   - Note: `Heroic Strike` and `Cleave` consume the next MH swing (including extra attacks!) and **cancel if rage drops below cost** when the swing lands; `Improved Heroic Strike [sp=12282]` reduces HS cost by `-1/-2/-3` Rage (to `12` Rage at 3/3).

3. **Key Custom & Reworked Forever Spells / Talents (Verified from `sim/warrior/` & `spelldata`):**

| Ability / Talent | Spell ID(s) | Exact Forever Mechanics & Scaling (`wowsims/forever`) |
| :--- | :---: | :--- |
| **`Reckless Swings`** *(New Fury Tier 4)* | `[sp=1329555]` (buff) / `[sp=1329554]` (gain) | **15s CD, 8s duration, 4 charges, costs 25% base HP (no Rage, triggers GCD).** Next 4 landed white swings, WF hits, HS, or Cleave (1 charge per HS/Cleave cast) grant **`+5` Rage each (`+20` total)**. Pre-pull at `-1.5s`; cast on CD outside Execute. |
| **`Bloodthirst` (R4)** *(Reworked)* | `[sp=23894]` *(talent `[23881]`)* | **6s CD, 30 Rage.** Deals **`45% AP + 48` flat damage** (ranks add flat base dmg) AND grants **`+10%` movement speed for 10s** (`A_MOD_INCREASE_SPEED`). Refunds 80% Rage on miss/dodge/parry. |
| **`Whirlwind` + `Improved Whirlwind`** *(Reworked)* | `[sp=1680]` (MH) / `[sp=462891]` (OH) · `[sp=1310315]` | **25 Rage, hits up to 4 targets within 8 yds with BOTH MH and OH normalized weapon damage** (`whirlwind.go`). `2/2 Improved Whirlwind` cuts CD from `10s → 8s` (`-1s/-2s`) AND increases damage to the **closest enemy by `+30%`** (`+15%/+30%`) on **both MH and OH hits** — making WW our #1 single-target button! |
| **`Enrage`** *(Reworked)* | `[sp=12317]` (talent) / `[sp=12880]` (buff) | **12s duration.** Procs on **ANY damaging hit taken** (not just crits!): **`30%`** chance on physical swings/hits and **`25%`** chance on non-physical spells to grant **`+2/4/6/8/10%` Physical damage** (`100%` chance on taking a crit for **`+5/10/15/20/25%`**). Self-damage (`Bloodrage`, `Reckless Swings`, `Sapper`) does **not** proc Enrage. Stronger crit Enrage cannot be overwritten while `≥3s` remain. |
| **`Flurry`** *(3-Point Talent)* | `[sp=12319]` (talent) / `[sp=12966]` (buff) | Compressed from 5 points to **3 points (`10% / 20% / 30%` melee attack speed)** for 3 swings on any melee crit. Consumes 1 charge per white swing or first hit of HS/Cleave; critting with HS/Cleave restores all 3 charges. |
| **`Dual Wield Specialization`** *(Buffed)* | `[sp=23584]` | 5/5 gives **`+25%` OH damage** (`5/10/15/20/25%`) AND **`+50%` OH rage generation** (`10/20/30/40/50%`). |
| **`Furious Precision`** *(New Fury Tier 3)* | `[sp=1323963]` | 3/3 grants **`+10%` off-hand hit chance** (`4/7/10%`). Mandatory for DW. |
| **`Unbridled Wrath`** *(Buffed)* | `[sp=12322]` / `[sp=12964]` | 5/5 gives **`60%` chance** (`12/24/36/48/60%` — up from 40% in Vanilla!) on white swings, WF hits, HS, or Cleave to grant `+1` Rage (`UnscaledThreat = true`). |
| **`Improved Berserker Rage`** *(Buffed)* | `[sp=20500]` / `[sp=18499]` | 2/2 makes `Berserker Rage` (30s CD, 10s dur) instantly generate **`+10` Rage** (`5/10`), **doubles damage-taken rage**, grants Fear/Incapacitate immunity, and gives a `100%` chance to remove movement-impairing effects. |
| **`Tactical Mastery` + `Improved`** *(Reworked)* | `[sp=1310185]` (baseline) + `[sp=12295]` | Baseline passive retains **`10` Rage** on stance swap; `3/3 Improved Tactical Mastery` adds **`+15` Rage** (`5/10/15`) for **`25` retained Rage** total. Stance swap carries a shared `1.0s` category CD (off the 1.5s spell GCD, with 10ms stance-snapshot window). |
| **`Spearing Strike`** *(New Arms Tier 4)* | `[sp=1310222]` | **15s CD, Battle Stance only, 0 Rage cost.** Deals **`75%` normalized MH weapon damage** and **generates `15` Rage (even if avoided/missed!)**. Deals **`+75%` bonus (`150%` total!)** vs. **Giants, Dragonkin, mounted targets, and targets with an active Physical absorb shield**. |
| **`Rend` (R7)** *(Crits + AP Scaling!)* | `[sp=11574]` + `[sp=12286]` (`Imp Rend`) | **10 Rage, Battle/Def Stance, 21s (7 ticks × 3s).** Base `21` + **`0.02 × AP` per tick**, boosted `+12/23/35%` by `3/3 Improved Rend`, **ignores armor**, AND **ticks CAN CRIT (`OutcomeTickPhysicalCrit`, `PeriodicCanCrit` flag)**! On `#1` Bandalar, `Rend` ticked at **`43.8%` crit**! |
| **`Deep Wounds`** *(WotLK-Style Rolling)* | `[sp=12834]` / `[sp=412609]` / `[sp=412613]` | 3/3 deals `60%` (`20/40/60%`) of attacking hand's average weapon damage over 12s (4 ticks × 3s). **Rolling Ignite-style bleed:** refreshing while active adds remaining unticked damage into the new 12s pool (`dot.OutstandingDmg() + application`) without resetting tick timer. Ticks do **not** crit (`0%` crit on 141 ticks in `#1` Bandalar log). |
| **`Impale`** | `[sp=16493]` | 2/2 adds **`+20%` crit damage bonus** (`10/20%`, taking ability crits from `200% → 220%`). Applies to BT, WW, Execute, HS, Cleave, Overpower, Spearing Strike, Hamstring, and Victory Rush. |
| **`Victory Rush`** *(New Baseline)* | `[sp=402927]` / `[sp=402975]` (`Victorious`) | **0 Rage, usable for 20s after landing a killing blow.** Deals `1 + 0.15 × AP` physical damage and heals for **`10%` max HP**. Great free GCD on add deaths (Bandalar saplings, Council treants, Umbrinoth imps). |
| **`Death Wish`** | `[sp=12328]` *(buff `[1337225]`)* | **3m CD, 30s dur, 10 Rage.** **`+20%` Physical damage**, Fear immunity, **`+5%` all damage taken** (nerfed penalty down from Vanilla's +20% damage taken!). |
| **`Recklessness`** | `[sp=1719]` | **30m CD, 15s dur, Berserker Stance.** **`+100%` crit chance**, Fear immunity, `+20%` all damage taken. Unchanged 30m CD—save for speedrun choke bosses or peak burn/parse fights! |
| **`Execute` (R5)** + `Imp Execute` | `[sp=20662]` (cast) / `[sp=20647]` (dmg) · `[sp=20502]` | Usable `<20%` target HP. `2/2 Imp Execute` lowers base cost from `15 → 10` Rage (`-3/-5`). Deals **`600 + 15 × extraRage`** (`ChainAmp 1.5 × 10 = 15`/Rage). If avoided (miss/dodge/parry), **only base 10 Rage is spent** and extra Rage stays! `1.25×` threat multiplier! |
| **`Windfury Totem`** *(Forever Raid Aura)* | `[sp=10614]` (totem) / `[sp=10610]` (hit) | **Party/raid buff aura, NOT a weapon enchant!** Stacks with MH `Elemental Sharpening Stone`! Procs off MH swings & MH specials (never OH autos/OH WW), grants 1 extra MH swing with bonus AP that **counts as a white swing** for Rage, `Unbridled Wrath`, and `Reckless Swings`. Stacks with `Grace of Air Totem`! |

### Best Races for Fury Warrior ([Full Racial Breakdown](../mechanics/forever-global-mechanics.md))

Weapon-skill racials (`Human` Sword/Mace, `Orc` Axe) were **removed** in Classic+ Forever, bringing all DPS races within `~1–2%`:
- **Alliance #1 — Night Elf:** `Elune's Light [sp=1259799]` (`+10%` Crit for 15s, 3m CD — align with `Death Wish` & `Execute`, **never overlap with `Recklessness`**!), `Quickness [sp=20582]` (`+2%` movespeed, `+1%` dodge), and `Shadowmeld [sp=20580]` (in-combat threat drop / reset utility on 2m CD). `#1` Bandalar (`Imlomu Warr`) is Night Elf.
- **Horde #1 / Alliance #2 — Skyborne (Windshaper / High Order):** Passive `Wind Blessed [sp=1259710]` (`+2%` melee haste = faster rage + Flurry + proc rates) + `Elemental Insight [sp=1259707]` (`+5%` damage vs. Elementals — huge on `Bandalar` / `Well of Sorrow` / `Amethrax`!).
- **Strong Alternatives:** **Undead** (`Touch of the Grave [sp=1260201]` 30% proc, 15s ICD, up to 5% max HP Shadow drain), **Troll** (`Berserking [sp=20554]` +10% attack speed for 15s + `Beast Slaying [sp=20557]` +5% vs. Beasts), **Human** (`Ruthless [sp=20597]` +1% Crit) & **Dwarf** (`Artisan's Precision [sp=1259719]` +1% Hit + `Big Game Hunter [sp=1259721]` +5% vs. Beasts + `Stoneform [sp=20594]`).
- **Weakest PvE Races:** **Orc** (`Blood Fury [sp=20572]` +10% AP for 15s on 2m CD — lost Axe skill, still solid for 2m burst sync) and **Tauren** (zero throughput racials; only `+5%` HP `Endurance [sp=20550]`).

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype | Hyjal Summit (20m, `n=260`) | Barrow Deeps (10m, `n=180`) | Combined (`n=440`) | Notes |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`18/33/0`** | **DW Fury + `Spearing Strike`** | **`230 / 260` (`88.5%`)** | **`157 / 180` (`87.2%`)** | **`387 / 440` (`88.0%`)** | **Uncontested Meta & `#1` on 22/22 bosses!** Matches Wowsims & Wowhead default. |
| **`17/34/0`** | DW Fury (`4/5 Enrage`, no `Spearing Strike`) | `28 / 260` (`10.8%`) | `21 / 180` (`11.7%`) | `49 / 440` (`11.1%`) | Drops `Spearing Strike` for 4th point in `Enrage` (`+8%` hit / `+20%` crit). |
| **`20/31/0`** | 2H Fury (`3/3 2H Spec`) | `1 / 260` (`0.4%`) | `1 / 180` (`0.6%`) | `2 / 440` (`0.5%`) | Effectively dead in Top-20 (1 Ala'ro, 1 Khalith). Play [Arms](./warrior-arms.md) if 2H. |
| **`17/33/1`** | DW Fury (`1/2 Imp Bloodrage`) | `1 / 260` (`0.4%`) | `1 / 180` (`0.6%`) | `2 / 440` (`0.5%`) | Niche opener rage tweak (1 Gharalis, 1 Tangleclaw). |

### Standard Raid Dual-Wield Build: `18/33/0` (Default — 88.0% of Top-20 & 22/22 `#1` Parses)
- **Wowsims Talent String:** `30303213102-050530035122100231`
- **Arms (`18` pts):**
  - `3/3 Improved Heroic Strike [12282]` (`-3` Rage cost → `12` Rage)
  - `3/3 Improved Rend [12286]` (`+35%` Rend damage — mandatory because Rend crits and scales with AP!)
  - `3/3 Improved Tactical Mastery [12295]` (`+15` retained Rage → `25` total with baseline `Tactical Mastery`)
  - `2/2 Improved Overpower [12290]` (`+50%` Overpower crit)
  - `1/1 Anger Management [12296]` (`1.5` Rage every `5s` in sim; `1` Rage per `3s` tooltip)
  - `3/3 Deep Wounds [12834]` (`60%` avg weapon damage rolling bleed)
  - **`1/1 Spearing Strike [1310222]`** (The signature 18th Arms point — `+15` guaranteed Rage on 15s CD + 150% weapon dmg vs. Giants/Dragonkin/Absorbs)
  - `2/2 Impale [16493]` (`+20%` ability crit damage)
- **Fury (`33` pts):**
  - `5/5 Cruelty [12320]` (`+5%` melee crit)
  - `5/5 Unbridled Wrath [12322]` (`60%` proc chance for `+1` Rage on swings/HS/Cleave)
  - `3/3 Furious Precision [1323963]` (`+10%` OH hit — mandatory!)
  - `3/5 Enrage [12317]` (`+6%` Physical dmg on hit taken / `+15%` on crit taken)
  - `5/5 Dual Wield Specialization [23584]` (`+25%` OH dmg, `+50%` OH rage)
  - `1/1 Reckless Swings [1329555]` (`+20` Rage over next 4 attacks on 15s CD)
  - `2/2 Improved Execute [20502]` (`-5` Rage cost → `10` Rage base)
  - `2/2 Improved Berserker Rage [20500]` (`+10` instant Rage + root/snare break on 30s CD)
  - `1/1 Death Wish [12328]` (`+20%` Physical dmg for 30s, 3m CD)
  - `2/2 Improved Whirlwind [1310315]` (`-2s` CD → `8s`, `+30%` damage to closest target!)
  - `3/3 Flurry [12319]` (`+30%` melee attack speed for 3 swings)
  - `1/1 Bloodthirst [23881]` (`45% AP + 48`, `+10%` movespeed)

### Flex Variants & When to Swap
- **`17/34/0` (`30303213002-050530045122100231` — 11.1% of Top-20):** Moves the 1 point from `Spearing Strike [1310222]` into **`4/5 Enrage [12317]`** (`+8%` non-crit Enrage / `+20%` crit Enrage). Worth considering **only** if a player refuses to stance-dance for Spearing Strike or on heavy constant-AoE non-Giant/non-Dragonkin fights (though even on non-Giants, `18/33/0` still sweeps `#1` on all 22 bosses!).
- **Dungeon / Trash Speed-Chain (`17/34/0` Wowhead Dungeon `30303213002-051530055120100231`):** Drops `2/2 Improved Berserker Rage` + `Spearing Strike` for `5/5 Enrage` (`+10%`/`+25%`) + `1/5 Lingering Rage [1323964]` (`+2s` out-of-combat rage decay delay). **Do NOT bring this to raids** — losing `+10` instant Rage every 30s from `Improved Berserker Rage` severely cripples boss rage economy.
- **2H Fury (`20/31/0` — `30303213032-050500350122110231` Sim / `...250122102231` Wowhead):** Takes `3/3 Two-Handed Weapon Spec [12163]` in Arms and drops `Furious Precision` + `Dual Wield Spec` for `5/5 Enrage` + `Blood Craze [16487]` + `Gore Drinker [1323967]` / `Improved Intercept [20504]`. Only playable with `Destiny [647]` or `Wyr'raendor [278217]`, and strictly outclassed by both DW Fury and [Arms](./warrior-arms.md) in raids.

---

## 3. Rotation, Cooldowns & Translated Sim APL

> **Canonical Sim APLs:** [fury.apl.json](../apls/warrior/dps/fury.apl.json) (DW Fury — Primary) · [fury_2h.apl.json](../apls/warrior/dps/fury_2h.apl.json) (2H Fury)

### Pre-Pull Sequence (Exact `fury.apl.json` Timings)
Start in **Berserker Stance `[2458]`** (or Battle Stance `[2457]` if charging a safe pull):
1. **`-4.5s`:** Cast **`Berserker Rage [sp=18499]`** (`+10` Rage from `2/2 Imp Berserker Rage`, starts 30s CD immediately).
2. **`-3.0s`:** Cast **`Bloodrage [sp=2687]`** (`+10` instant Rage + `10` over 10s) AND **`Battle Shout [sp=11551]`** (refresh 3-minute group buff pre-pull so you never burn an opener GCD!).
3. **`-1.5s`:** Cast **`Reckless Swings [sp=1329555]`** (4 charges = `+20` Rage over first 4 swings, starts 15s CD pre-pull!).
4. **`-0.9s`:** **`Charge [sp=11578]`** (if Battle Stance, `+15` Rage) or **`Intercept [sp=20617]`** (if Berserker Stance) to close gap at `0.00s` with zero walking delay.

### Key APL Helper Conditions (`fury.apl.json`)
- **`Delay Check`:** Both `Bloodthirst [23894]` AND `Whirlwind [1680]` have `≥ 1.5s` (1 full GCD) remaining on cooldown. Never delay BT or WW for filler/stance-dances!
- **`Battle Stance: Swap Ready`:** Stance category CD ready AND **`Current Rage ≤ 35`** (since `Tactical Mastery` + `3/3 Imp` retains `25` Rage, swapping at `≤35` Rage caps wasted rage at `≤10`).
- **`Execute: Goes First`:** Single-target, boss `<20%` HP, and `Rage ≥ 10` (Execute cost).
- **`Battle Stance: Wanted`:** You still have an active `Overpower` proc (`[1282733]`) or `Rend` needs refresh (`≤15s` remaining, outside Execute). Otherwise **immediately swap back to `Berserker Stance [2458]`** (`+3%` Crit + WW access).

### Single-Target Priority (>20% HP — Translated from `fury.apl.json`)
1. **Raid Armor Mandate (First Priority):** Cast **`Sunder Armor [sp=11597]`** until `5` stacks are on the boss (unless `Expose Armor [sp=11198]` is active). Help stack to 5 in the first 1–2 GCDs on pull!
2. **Engineering & Major CDs (Off-GCD / Alignment):** `Goblin Sapper Charge [item=10646]`, `SAF-T Clever Dynamite [item=260814]` / `Dense Dynamite [item=18641]`, on-use trinkets, Racials, `Death Wish [12328]`, and `Recklessness [1719]` (see alignment rules below).
3. **`Overpower [sp=11585]` (Dodge Proc `[1282733]`):** If `Rage ≥ 5`, `Rage ≤ 35` (for swap), and `Overpower` aura duration `> GCD remaining`, stance-dance `Battle Stance [2457]` → `Overpower [11585]`. If already in Battle Stance, press `Overpower` immediately.
4. **`Spearing Strike [sp=1310222]` (15s CD):** If `Battle Stance: Swap Ready` (`Rage ≤ 35`), outside Execute, and **`Delay Check`** (BT & WW `≥1.5s` away), strict-sequence `Battle Stance [2457]` → `Spearing Strike [1310222]`. If already in Battle Stance (after OP or Rend), cast immediately before returning to Berserker! *(On Giants/Dragonkin/Absorbs, `150%` weapon damage + `+15` Rage makes this massive.)*
5. **`Whirlwind [sp=1680]` (8s CD, 25 Rage):** **HIGHER PRIORITY THAN BLOODTHIRST!** Because `2/2 Improved Whirlwind` hits with BOTH MH and OH for `+30%` damage to the closest target, **always stand closest to the boss** and press WW on cooldown (`~7.0–7.5 CPM`).
6. **`Battle Shout [sp=11551]`:** Refresh when `≤10s` remaining and fight has `>30s` left (during `Delay Check`, if no other warrior covers it).
7. **`Bloodthirst [sp=23894]` (6s CD, 30 Rage):** Press on cooldown (`~7.5–9.0 CPM`).
8. **`Heroic Strike [sp=11567]` (Off-GCD Queue, 12 Rage):** Queue when **`Rage ≥ 35`** (ST, >20% HP) — or when `Rage > 60` during `Delay Check`. Never let HS starve your next WW/BT! *(2H Fury raises this threshold to **`≥70` Rage**.)*
9. **`Rend [sp=11574]` (10 Rage, Battle Stance):** On ST outside Execute, if `Rend` is not active and `Rage ≤ 35`, stance-dance `Battle Stance [2457]` → `Rend [11574]`. If already in Battle Stance, refresh when `≤15s` remain. Worth `~2%` ST DPS (scales with `0.02×AP`/tick, `+35%` Imp Rend, and crits!).
10. **Return to `Berserker Stance [sp=2458]`:** Immediately once `Battle Stance: Wanted` is false!
11. **`Hamstring [sp=7373]` (Windfury Fishing, 10 Rage):** **ONLY if `Windfury Totem` is active**, ST (`<2` targets), outside Execute, during `Delay Check`, and excess Rage won't starve BT/WW (`~50+` Rage in practice / `>85` per guide). Fishing extra WF procs + Flurry + Crusader + Wyrmthalak procs.
12. **Rage Generators:**
    - **`Mighty Rage Potion [item=13442 / sp=17528]`:** Cast when `Rage ≤ 30` (ideally synced with `Death Wish` + `Execute`, or on pull + again at 2:00 if fight `>2:20`).
    - **`Reckless Swings [sp=1329555]` (15s CD):** Press on CD outside Execute (or on 2+ targets during Execute) — costs 0 Rage, generates `+20` Rage!
    - **`Bloodrage [sp=2687]` (60s CD):** Press when `Rage < 90` (if fight `>60s` left, or `<2s` left, or in Execute when `Rage + 10 ≥ ExecuteCost` and next auto `>0.5s` away).
    - **`Berserker Rage [sp=18499]` (30s CD):** Press during `Delay Check` on cooldown for instant `+10` Rage (and time right before raid AoE for `4×` damage-taken rage!).

### Execute Phase (<20% HP) Priority
1. **`Whirlwind [sp=1680]`** stays **ABOVE `Execute [sp=20662]`** in `fury.apl.json` (dual-hand `+30%` closest-target WW beats low-rage Execute on GCD value!).
2. **`Execute [sp=20662]`** (`10` base Rage + dumps all excess Rage at `15 dmg/Rage`) takes priority over `Bloodthirst`, `Overpower`, `Spearing Strike`, `Rend`, `Heroic Strike`, and `Hamstring` on Single Target!
3. **`Bloodthirst [sp=23894]`** only if Execute is somehow unavailable or on high-AP cleave; do **not** queue Heroic Strike below 20% ST unless Rage-capping `>60` during `Delay Check`.
4. **Stop casting `Reckless Swings` on ST `<20%` HP** (spend every GCD on WW/Execute instead; `fury.apl.json` explicitly excludes `1329555` during ST Execute, while keeping it on 2+ targets!).

### 2–4+ Target Cleave & Trash Priority
- **At 2+ targets, `Whirlwind [1680]` jumps to absolute #1 GCD** (even above Overpower/Spearing Strike!), hitting up to 4 targets with BOTH weapons (`8` weapon hits per press!).
- **Replace `Heroic Strike [11567]` with `Cleave [sp=20569]`** whenever **`Rage ≥ 25`** (2H Fury: `≥30`). On `#1` Bandalar (`1,808.5 DPS`), `Cleave` was **`19.23%`** of total damage (`26` casts / `52` hits) and combined `Whirlwind` was **`21.85%`**!
- **Drop `Rend` and `Hamstring` weaving** on 2+ targets (`fury.apl.json` gates `Rend` strictly to `numberTargets == 1` and `Hamstring` to `<2`).
- **Weave `Victory Rush [sp=402927]`** for free damage + `10%` HP self-heal whenever you score a killing blow on an add.
- **Explosives on stacked packs:** `Goblin Sapper Charge [item=10646]` (instant, off-GCD, hits all targets in 10 yds for 450–750 Fire — dealt `5,363` / `2.58%` of `#1` Bandalar!) + `Dense Dynamite [item=18641]` / `SAF-T Clever Dynamite [item=260814]` (`2,815` / `1.35%`).

### Major Cooldown, Trinket & Potion Alignment
- **Standard 1–3 Minute Fight (1× `Death Wish`):** Align **`Death Wish [12328]` (30s)** + **`Mighty Rage Potion [17528]` (20s, +60 Str + 45–75 Rage)** + **Racial (`Elune's Light [1259799]` / `Blood Fury [20572]` / `Berserking [20554]`)** + **`Blackhand's Breadth [1318944]` (20s)** for the **final 30s (`Execute` window)** — OR at `0:05` on sub-`1:30` burn fights / stacked add openers (`Bandalar`, `Ancient of Decay`, `Priestess of the Eclipse`, `Chillhowl`).
- **Fights `>3:05` (`The Restoration of Ala'ro`, `The Wild King`, `Sonya Darkhallow`, `Umbrinoth`):** Use **`Death Wish #1` on pull (`0:02–0:05`)** and **`Death Wish #2` at `3:05` / Execute** so you never lose a full 30s usage! Same for `Mighty Rage Potion` (2m CD: `0:05` + `2:05` on fights `>2:20`).
- **CRITICAL ANTI-OVERLAP RULE (`Recklessness [1719]` vs. Crit CDs):** `Recklessness` grants `+100%` crit for `15s` — **NEVER overlap `Blackhand's Breadth [1318944]` (+5% crit) or Night Elf `Elune's Light [1259799]` (+10% crit) with `Recklessness`!** Follow `fury.apl.json`: pop `Blackhand's Breadth` (`-35s → -15s`) and `Elune's Light` (`-30s → -15s`) **immediately before** `Recklessness` (`-15s → 0s`), while running `Death Wish` (`-30s → 0s`) across both!
- **`Blackhand's Breadth [1318944]` Raid Coordination Note:** Check raid logs carefully—each warrior should pop `Blackhand's Breadth` cleanly for full 20s duration (never late-clip with `<10s` left on boss) and avoid stomping/overlapping marks if your raid tracks debuff uptime.
- **`Gnomish Battle Chicken [10725]` (`Battle Squawk [sp=23060]`):** Summons a Battle Chicken (`90s` duration, `30m` CD) that casts party-wide **`+5%` Attack Speed** (`Battle Squawk`) within its first `15s`. Coordinate 1–2 chickens per melee group on priority speedrun/parse bosses (`Ancient of Decay`, `Priestess of the Eclipse`, `Nythus`, `Chillhowl`).

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Exact Level 60 Rating Conversions & Boss Caps (`sim/core/base_stats_auto_gen.go` & `target.go`)

| Stat / Mechanic | Level 60 Conversion | Level 63 Raid Boss Cap / Formula |
| :--- | :--- | :--- |
| **Hit Rating** | **`10` Rating = `1.0%` Hit** | **Yellow Cap:** **`8.0%` (`80` Rating)** at `300` weapon skill; **`6.0%` (`60` Rating)** at `305` weapon skill (`BaseMiss = 5% + skillDiff×0.2%` when `skillDiff > 10`, else `5% + skillDiff×0.1%`). **DW White Miss:** `+19%` penalty (`27%` MH / `17%` OH with `3/3 Furious Precision`). Hit stays **very strong past 8%** for DW white swings (`2.41 EP/rating` in BiS!). |
| **Expertise Rating** | **`10` Rating = `1.0%` Dodge/Parry Reduction** | **Behind Boss (Dodge Cap):** **`6.5%` (`65` Rating)** at `300` skill (`BaseDodge = 5% + 15×0.1% = 6.5%`, `6.0%` at `305` skill). **In Front (Parry Cap):** **`14.0%`** (`5% + 15×0.6%`). Never stand in front of bosses! |
| **Crit Rating & Suppression** | **`14` Rating = `1.0%` Crit** (`20 Agi = 1% Crit`) | **Boss Crit Suppression:** `-3.0%` melee (`15 × 0.2%`) + up to `-1.8%` aura crit suppression = **`-4.8%`** effective crit vs. level 63 bosses. **White Crit Cap** = `100% − Glancing(40%) − RemainingMiss − RemainingDodge + 4.8%`. |
| **Glancing Blows & Weapon Skill** | Base `300` skill (`+5` skill = `305`) | **40% of all white swings glance** against level 63 bosses (`10% + 15×2%`; weapon skill no longer lowers glance *chance*, only damage penalty!). At `300` skill: `55%–75%` damage (`65%` avg, **-35% penalty**). At **`305` skill**: `80%–90%` damage (`85%` avg, **-15% penalty**) + drops yellow hit cap to `6%`! |
| **Haste Rating** | **`10` Rating = `1.0%` Melee Haste** | Multiplicative with `Flurry [12966]` (`1.30×`), `Battle Squawk` (`1.05×`), `Battlegear of Glory 2pc` (`1.01×`), and `Wind Blessed` (`1.02×`). |
| **Strength / Agility / Stamina** | `1 Str = 2 AP` · `20 Agi = 1% Crit` · `1 Stam = 15 HP` | With `Blessing of Kings`, `1 Str = 2.2 AP`. |

### Wowsims Forever EP Weights (`ui/specs/warrior/dps/presets.ts`, `1 AP = 1.0`)

| Stat | Pre-BiS DW Fury (per 1 pt) | BiS DW Fury (per 1 pt) | BiS DW Fury (per 1% Stat) | Priority Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Weapon Skill → `305`** | — | — | **#1** | Massive glancing reduction (`-35% → -15%`) + `-2%` yellow hit cap. |
| **Hit → `8%` (`6%` @ 305)** | `1.69` *(above cap)* | `2.41` *(above cap)* | **`24.10`** *(above cap; ~`50+` below!)* | Hard-cap yellow abilities first; extra Hit remains top-tier for DW white rage/dmg. |
| **Expertise → `6.5%`** | `2.35` | **`2.62`** | **`26.20`** | **Highest value per rating point in BiS!** Eliminates boss dodges on BT/WW/autos. |
| **Crit Rating** | `2.26` | `1.98` | **`27.72`** | **Highest value per 1% stat** (fuels `2.2×` Impale, `Flurry`, `Deep Wounds`, `2×` crit rage). |
| **Haste Rating** | `1.76` | `2.11` | **`21.10`** | Strong scales with BiS weapons, WF, Crusader, Wyrmthalak & Rage gen. |
| **Strength** | `2.20` | `2.20` | — | Primary scaling stat (`1 Str = 2.2 AP` w/ Kings). |
| **Agility** | `1.70` | `1.49` | — | Secondary crit source (`20 Agi = 1% Crit`). |
| **Armor Penetration** | `0.39` | `0.44` | — | Solid secondary given high Forever boss armor. |
| **Main-Hand Weapon DPS** | `12.59` | `10.52` | — | Slow hard-hitting MH (`2.6–2.9` spd) for WW, WF, HS/Cleave, Overpower, Spearing. |
| **Off-Hand Weapon DPS** | `2.66` | `4.20` | — | Speed largely irrelevant; prioritize `51.6 DPS` + strong stats/procs (`Quel'Shalla`). |

### Phase 1 Raid BiS vs. Pre-Raid BiS & Set Bonuses (`bis_fury.gear.json` & Wowhead)

| Slot | Phase 1 Raid BiS (`Wowsims` / `Wowhead`) | Key Alternative / Pre-Raid BiS | Key Notes / Set Bonuses |
| :--- | :--- | :--- | :--- |
| **Head** | **`Thaloruun, Crown of the Wild King [278488]`** *(The Wild King, ilvl 75)* | **`Lionheart Helm [12640]`** *(BS crafted, Pre-BiS & Live `#1`!)* | `Lionheart` (`+18 Str, +2% Hit, +2% Crit`) is nearly tied with `Thaloruun` and much easier to hit-cap around. |
| **Neck** | **`Locket of Forbidden Love [279498]`** *(Darlissa, ilvl 75)* | `Eskhandar's Collar [18205]` *(Onyxia)* · Pre: `Mark of Fordring [15411]` | `Eskhandar's Collar` wins on Humanoids (`+27 AP vs Humanoids`) or with 3pc `Spirit of Eskhandar`. |
| **Shoulders** | **`Pauldrons of Shattered Summits [278915]`** *(Umbrinoth, `+6 Str` in Mountainous)* | `Shoulders of Glory [280903]` *(T1)* · Pre: `Dark Warder's Pauldrons [22241]` | `Shoulders of Glory` pairs with `Greaves of Glory` for easy **2pc T1 (`+1%` Haste `[1300968]`)**. |
| **Back** | **`Eskhandar's Pelt [18204]`** *(Chillhowl)* / **`Cloak of the Unerring [278412]`** *(Tracker)* | Pre: `Howler's Furs [272414]` / `Cape of the Black Baron [13340]` | Virtually tied; `Eskhandar's Pelt` adds `+15 AP vs Humanoids`. |
| **Chest** | **`Warplate of Burden [278452]`** *(Nythus, `+10 Str` w/ full bags `[1307762]`!)* | **`Breastplate of Glory [280902]`** *(T1, Live `#1`)* · Pre: `Timbermaw Tunic [252484]` | **TIP:** Fill all bag slots when wearing `Warplate of Burden` to activate `Weight of Duty [sp=1307762]` (`+10 Str`)! |
| **Wrist** | **`Destructive Bindings [278948]`** *(Sim BiS)* / **`Nightwarden Bindings [278977]`** *(Sonya)* | `Bearclaw Bracers [278322]` *(Ala'ro)* · Pre: `Battleborn Armbraces [12936]` | Pick whichever completes Hit/Expertise balance. |
| **Hands** | **`Great-Horn Gauntlets [278537]`** *(Sylvestris, `+27 AP vs Beasts`)* | `Gauntlets of Glory [280899]` *(T1)* · Pre: `Devilsaur Gauntlets [15063]` | Clear Raid BiS (`22 Str, 11 Hit, 14 Crit` + Beast AP). |
| **Waist** | **`Moonsplitter Cord [278308]`** *(Anara/Hyjal)* | `Frost Giant Belt [279517]` · Pre: `Valiant's Waistguard [272403]` | Leather belt (`24 Agi, 10 Hit, 14 Crit`) edges plate belts by single-digit DPS. |
| **Legs** | **`Mortal King Legguards [278486]`** *(The Wild King, ilvl 72)* | Pre: `Devilsaur Leggings [15062]` *(2pc `+2%` Hit `[460230]`)* / WSG Exalted | Massive stat stick (`26 Str, 16 Agi, 14 Crit, 13 Expertise`). |
| **Feet** | **`Direclaw Greaves [278459]`** *(Bandalar/Hyjal)* or **`Greaves of Glory [280900]`** *(T1)* | Pre: `Furbolg Berserker's Boots [287033]` / `Battleboots of Heroism [226857]` | `Greaves of Glory` (`+24 Str, +14 Crit, +8 NR`) trails `Direclaw` by 1 Str while enabling **2pc T1**! |
| **Rings** | **`Band of Fallen Ambition [280212]`** + **`Ring of Last Light [278311]`** | `Loop of Lingering Echoes [278433]` · Pre: `Don Julio's Band [19325]` + `Magni's Will [12548]` / `Cutthroat's Signet [272408]` | `Band of Fallen Ambition` (`16 Str, 14 Agi, 16 Hit`) + `Ring of Last Light` (`12 Str, 8 Hit, 14 Crit`). |
| **Ranged** | **`Crystalstring Hornbow [278666]`** *(Chillhowl, `14 AP, 11 Hit`)* | Pre: `Bloodseeker [19107]` *(AV Quest)* / `Blackcrow [12651]` | Pure stat stick; prioritize Hit if under cap. |
| **Main-Hand** | **`Deathbringer [17068]`** *(Onyxia, `2.9` spd, `51.6` DPS, 2 PPM 105–175 Shadow)* | **`Deepscar Knucklebreaker [278555]`** *(2.7 spd, +42 AP vs Humanoids, Live `#1`)* · `Yjn'raathma [278224]` *(2.6 spd)* · Pre: `Persuader [22384]` / `Ironfoe [11684]` | Slowest high-DPS MH wins for WW, Windfury, HS/Cleave, Overpower, and Spearing Strike. |
| **Off-Hand** | **`Quel'Shalla, the Perfect Darkness [276786]`** *(Barrow quest, `2.5` spd, `51.6` DPS, 2 PPM `+60 AP` / `+120 vs Demons`)* | `Eskhandar's Left Claw [18202]` *(Bandalar, 1.5 spd)* · `Yjn'raathma [278224]` · Pre: `Flurry Axe [871]` / `Persuader [22384]` | `Quel'Shalla` (`20 AP, 14 Crit` + 2 PPM AP buff) is huge on `Umbrinoth`/Demons; `Persuader` (`+1% Hit, +1% Crit`) is elite Pre-BiS. |
| **Tier 1 Set** | **`Battlegear of Glory` (`Set 2102`)** | **2pc (`[1300968]`): `+1%` Attack/Cast Speed** · 3pc: `-30s` Intimidating Shout · 4pc: `+24 AP` (`+60` vs Humanoids) · 5pc: `-30s` Bloodrage CD | **2pc T1 is strong** (worn by `#1` Bandalar: Chest + Boots); 4pc/5pc are generally out-statted by off-pieces (`Warplate`, `Mortal King`, `Great-Horn`, `Lionheart`/`Thaloruun`). |
| **Eskhandar Set** | **`Spirit of Eskhandar` (`Set 261`)** | 2pc (`[1298478]`): `+30 AP vs Humanoids` · **3pc (`[1314828]`): `+1%` Crit (`+2%` at Night!)** · 4pc: `1%` summon Spirit | Collar + Pelt + Left Claw = sneaky strong 3pc combo on Humanoid / Night bosses. |

### Live Top-20 Trinket Adoption Table (All 440 Parses — Hyjal & Barrow Deeps, `2026-12-30`)

| Trinket (`Item ID`) | Forever Stats & Exact Proc / On-Use (`wowsims/forever`) | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Total (`n=440`) | Best Boss Usage |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`Heart of Wyrmthalak [22321]`** | `+13` Fire Res; **1.95 PPM** (`[27656]→[27655]`) on melee/ranged hits for **`112–168` Fire dmg** (`3×` vs. Orcs). | **`226` (`86.9%`)** | **`157` (`87.2%`)** | **`383` (`87.0%`)** | **Universal #1 slot** on virtually every boss (and free Fire Res for `Umbrinoth`!). |
| **`Darkmoon Card: Maelstrom [19289]`** | **1.0 PPM** (`[23686]→[23687]`) on melee hits for **`200–300` Nature dmg** (`2×` vs. Aquatic). | **`88` (`33.8%`)** | **`69` (`38.3%`)** | **`157` (`35.7%`)** | **#1 sustained 2nd slot** on 2+ min fights (`Sylvestris`, `Ala'ro`, `Well`, `Del'lynar`, `Sonya`, `Umbrinoth`). |
| **`Blackhand's Breadth [13965]`** | **Reworked:** Passive **`+1%` Crit** (`[1318954]`) + **On-Use (`[1318944]`, 5m CD):** Marks target for **`+5%` Crit for 20s** (`+10%` vs. Orcs/Ogres). | **`63` (`24.2%`)** | **`48` (`26.7%`)** | **`111` (`25.2%`)** | Top burst / Execute sync (`#1` Bandalar, Battalion, Tracker, Wild King, Well, Amethrax, Torment). **Never overlap w/ Recklessness!** |
| **`Hand of Justice [11815]`** | **Reworked:** `+12` AP; **`1%` chance** (`3%` vs. Dwarves, **`2s` ICD**) on melee hit for 1 extra attack (`[15600]`). | `43` (`16.5%`) | `47` (`26.1%`) | `90` (`20.5%`) | Reliable passive 2nd slot if lacking Maelstrom; `#1` on `Khalith` & `Tangleclaw` (high hit volume). |
| **`Gnomish Battle Chicken [10725]`** | Engineering (230), 30m CD: Summons `Battle Chicken` (90s) casting party-wide **`+5%` Attack Speed (`Battle Squawk [23060]`)**. | **`45` (`17.3%`)** | **`18` (`10.0%`)** | **`63` (`14.3%`)** | **#1 parse cheese** on short burns (`Decay` 40%, `Nythus` 35%, `Priestess` 30%, `Chillhowl` 30%). |
| **`Seal of the Dawn [13209]`** | Passive **`+78` AP vs. Undead** (`[23930]`). | `37` (`14.2%`) | `1` (`0.6%`) | `38` (`8.6%`) | **MANDATORY SWAP on Undead bosses:** `18/20 (90%)` on `Gharalis`, `19/20 (95%)` on `Kathris`! |
| **`Wild God's Favor [278487]`** | `+20` Nature Res + **`+90` AP vs. Beasts** (from The Wild King). | `1` (`0.4%`) | **`10` (`5.6%`)** | `11` (`2.5%`) | **BiS swap on Beast bosses:** `5/20 (25%)` each on `Khalith` and `Chillhowl`! |
| **`Chained Essence of Eranikus [10455]`** | On-Use (10m CD, `[12766]→[1300240]`): 20s AoE poison cloud (`140` Nature every 2s × 9 ticks = `1,260`/target, `2×` vs. Trolls; ticks crit at base spell crit). | `5` (`1.9%`) | `7` (`3.9%`) | `12` (`2.7%`) | Stacked multi-target swap: `4/20 (20%)` `Council of Thorns`, **`6/20 (30%)` `Umbrinoth`**! |
| **`Cleansed Vilebranch Medallion [270275]`** | `+14` AP, `+7` Hit Rating (`0.7%`), **`+28` additional AP (`+42` total) in Forest & Grassland areas** (`[1317999]`). | `8` (`3.1%`) | `0` | `8` (`1.8%`) | Outdoor Hyjal Forest/Grassland sleeper — **`#1` on `Nythus the Dreambound`!** |
| **`Right Tusk of Umbrinoth [280573]`** | `+11` Expertise Rating (`1.1%`); attacks vs. **Demons** proc `368–416` Shadowflame dmg (`[1309322]`, 0.1s ICD). | `0` | `1` (`0.6%`) | `1` (`0.2%`) | Niche Demon swap (`Umbrinoth` / `Torment of the Sayaad`) once looted. |

---

## 5. Enchants, Weapon Imbues & Consumables

> Full global reference: [Consumables & Enchants](../mechanics/consumables-and-enchants.md). All IDs cross-checked against `wowsims-forever/assets/database/db.json` and the `#1` Bandalar deep-dive (`Imlomu Warr`).

### Slot-by-Slot Enchants

| Slot | Recommended Raid Enchant | Enchant ID / Spell ID | Notes (Guide vs. Sim vs. Live `#1`) |
| :--- | :--- | :---: | :--- |
| **Main-Hand & Off-Hand** | **`Enchant Weapon - Crusader`** (`+100` Str for 15s, dual procs stack!) | `ench=1900` / `sp=20034` *(buff `[20007]`)* | **100% Mandatory on BOTH weapons.** `#1` Bandalar held **`54.93%` uptime** (18 procs in `1:55`!). |
| **Head** | **`Arcanum of Rapidity`** (`+1%` Attack Speed) | `ench=2543` / `item=18329` | Unanimous across Guide, Sim, and Live `#1`. |
| **Legs** | **`Arcanum of Rapidity`** (`+1%` Attack Speed) | `ench=2543` / `item=18329` | Unanimous across Guide, Sim, and Live `#1`. |
| **Neck** | **`Enchant Necklace - Strength`** (`+5` Strength) | `ench=856` / `sp=1249019` | Unanimous for DW Fury (`+5` Agi `ench=904` is only for 2H preset). |
| **Shoulders** | **`Chromatic Mantle of the Dawn`** (`+5` All Res) or `+5` Nature/Fire Res | `item=18182` *(Live `#1`: `+5` NR `ench=2486`)* | No offensive shoulder enchant in Phase 1; use All Res or boss resistance (Fire for `Umbrinoth`). |
| **Cloak** | **`Enchant Cloak - Agility`** (`+5` Agility) | `ench=7667` / `sp=1219587` | Verified on both Wowsims BiS and Live `#1`. |
| **Chest** | **`Enchant Chest - Greater Stats`** (`+4` All Stats) | `ench=1891` / `sp=20025` | Unanimous across Guide, Sim, and Live `#1`. |
| **Wrists** | **`Enchant Bracer - Superior Strength`** (`+9` Strength) | `ench=1885` / `sp=20010` | Unanimous across Guide, Sim, and Live `#1`. |
| **Hands** | **`Enchant Gloves - Superior Strength`** (`+15` Strength) | **`ench=2563`** *(fallback: `ench=8207` `+10` Str)* | **Discrepancy:** Wowhead links `sp=20013` (`+10` Str), but **both Wowsims BiS and Live `#1` run `+15 Strength [ench=2563]`!** |
| **Feet** | **`Enchant Boots - Speed`** (`Speed Increase`) | **`ench=8737`** / `sp=1328948` *(Sim Patchwerk: `+7` Agi `ench=1887`)* | **Always run Speed `[8737]` in live raids** (`#1` Bandalar runs `[8737]`). Faster melee re-engagement beats `0.35%` crit on every real encounter. |

### Weapon Imbues — CRITICAL FOREVER RULE (Stacks with Windfury Totem!)
- **`Elemental Sharpening Stone [item=18262 / sp=22755]` (`+2%` Crit each, 30 min) on BOTH Main-Hand AND Off-Hand!**
- **Why Both Hands?** On Classic+ Forever:
  1. **`Windfury Totem [sp=10614]` is a raid aura, NOT a temporary weapon enchant** (`sim/core/buffs/drivers.go`) — it **100% stacks** with `Elemental Sharpening Stone` on your Main-Hand!
  2. Each `Elemental Sharpening Stone` grants **`+2%` global melee weapon crit to BOTH hands** (`consumables_imbues_test.go`, EV-0310), giving **`+4%` total melee Crit** across MH + OH + all abilities!
  3. Confirmed on Live `#1` Bandalar (`Imlomu Warr`): `Crusader Critical +2%` on **both** `Deepscar Knucklebreaker` (MH) and `Persuader` (OH) while `Windfury Totem [10610]` dealt `10.55%` of total damage.
- *Budget alternative only if stone-broke:* `Dense Sharpening Stone [12404]` / `Dense Weightstone [12643]` (`+8` weapon dmg). Never use oils or leave MH un-stoned!

### Complete Raid Consumable Checklist (Exact `sp=` Verification IDs)

| Category | Best-in-Slot Item | Combat Log Buff `sp=` | Exact Effect & Audit Notes |
| :--- | :--- | :---: | :--- |
| **Zone Flask** | **`Flask of Natural Aggression [274274]`** | **`[sp=1293741]`** | `+30` Stam + **`+2%` Crit** in Mount Hyjal, Hyjal Summit & Barrow Deeps (`55.4` EP in BiS). Alternatives: `Natural Precision [274275 / sp=1293742]` (`+2%` Expertise, `52.4` EP) or `Natural Accuracy [274273 / sp=1293740]` (`+2%` Hit, **only if below 8% yellow cap**). *(Note: `#1` Bandalar logged no Natural Flask buff, while all 3 `#1` Arms parses ran `[sp=1293741]` at 100%.)* |
| **Crit / Agi Elixir** | **`Elixir of the Mongoose [13452]`** | **`[sp=17538]`** | `+25` Agility, `+2%` Crit (1h). Mandatory 100% uptime. |
| **Strength Buff** | **`Juju Power [12451]`** *(or `Elixir of Giants`)* | **`[sp=16323]`** *(Giants `[11405]`)* | `+30` Strength (30m) — beats `Elixir of Giants` (`+25` Str) by `+5` Str (`+11` AP w/ Kings). |
| **Attack Power Buff** | **`Juju Might [12460]`** or **`Winterfall Firewater [12820]`** | `[sp=16329]` / **`[sp=17038]`** | `Juju Might` = `+40` AP (10m); `Firewater` = `+35` AP (30m). Most live `#1`s use `Firewater` to avoid mid-run drops. |
| **Blasted Lands Buff** | **`R.O.I.D.S. [8410]`** | **`[sp=10667]`** (`Rage of Ages`) | `+25` Strength (1h). Stacks with `Juju Power`! Confirmed 100% on `#1` Bandalar. |
| **Stat Food** | **`Smoked Desert Dumplings [20452]`** / `Steaming Stag Steak [250071]` / `Bear Bruscitti [250070]` | **`[sp=1248422]`** (`Well Fed`, Str) | **`+20` Strength** stat food. **AUDIT TRAP:** Do NOT confuse with `Well Fed XP Boost [sp=1243969]` (gives zero combat stats; `#1` Bandalar ran BOTH `[1248422]` + `[1243969]`). |
| **Flat Physical Dmg** | **`Elixir of Minor Force [247755]`** + **`Bogling Root [5206]`** | `[sp=1245249]` / `[sp=5665]` | `+1` physical damage each (`1h` / `10m`); separate stacking categories, tiny free parse min-max. |
| **Fire Cone Food** | **`Dragonbreath Chili [12217]`** | `[sp=15852]` *(dmg `[15851]`)* | 10m buff; 5% chance on melee hit (10s ICD) for `~65` Fire cone AoE. Stacks alongside Well Fed food! |
| **Combat Potion** | **`Mighty Rage Potion [13442]`** | **`[sp=17528]`** | **2m CD:** Instant `+45–75` Rage + **`+60` Strength for 20s**. Mandatory on every boss! |
| **Defensive / HP** | **`Elixir of the Phalanx [250329]`** + `Rumsey Rum Black Label [21151]` + `Whipper Root Tuber [11951]` | `[sp=1250920]` / `[sp=25804]` | `+400` HP & `+500` Armor (1h) + `+15` Stam (15m) + off-GCD heal. Confirmed on `#1` Bandalar; keeps you alive through Enrage/Recklessness AoE! |
| **Explosives (Engi)** | **`Goblin Sapper Charge [10646]`** + **`SAF-T Clever Dynamite [260814]`** / **`Dense Dynamite [18641]`** | `[sp=13241]` / `[sp=1269282]` / `[sp=23063]` | `Sapper` (`450–750` Fire AoE, 5m CD, instant) + `Dynamite` (`340–460` Fire AoE, 1m CD). Confirmed `3.93%` combined dmg on `#1` Bandalar! |
| **Optional SP Elixirs** | `Greater Arcane Elixir [13454]` + `Elixir of Firepower [6373]` | `[sp=17539]` / `[sp=7844]` | Observed on `#1` Bandalar (`Imlomu Warr`) & `#1` Feral Bandalar (non-conflicting slots); note Wowsims assigns `SPCoef = 0` to `Flame Lash`, `Chili`, and explosives. |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (Zone `3002`, 20-Man — All 13 Bosses, `2026-12-30`)

> **Fury Zone Rank:** **#1 Overall DPS** (`1,230.0` avg Top-20 median, `1,370.4` avg `#1`). Beats Arms on **13/13** bosses. See [Hyjal Summit Guide](../bosses/hyjal-summit.md).

| # | Boss (Encounter ID) | Fury Rank | `#1` DPS (`Player` / `Guild`) | Top-20 Med | Med Dur | Dominant Talents | Top Trinkets (`n/20`) | Fury-Specific Tips, Cheese & Swap Rules |
| :-: | :--- | :-: | :--- | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | **#2** *(behind Arcane)* | **`1,808.5`** (`Imlomu Warr` / `Progress`) | `1,509.3` | `1:52` | **`18/33/0`** (`18/20`), `17/34/0` (`2`) | `Wyrmthalak` (19), `Maelstrom` (7), `BHB` (5), `Chicken` (4) | **Giant + Elemental/Sapling Cleave Paradise!** `Spearing Strike [1310222]` deals **`150%` weapon dmg** to Bandalar! Spam `WW [1680]` + `Cleave [20569]` (`41%` of `#1`'s dmg!) + `Sapper` + `Dynamite` on stacked Saplings; grab `Victory Rush [402927]` off add deaths; `Berserker Rage` on raid AoE for `50%+` Enrage uptime. |
| 2 | **Ancient of Decay** (`3344`) | **#2** *(behind Sub)* | **`1,379.3`** (`Ahlaundoh Skelf` / `Progress`) | `1,245.1` | `1:10` | **`18/33/0`** (`18/20`), `17/34/0` (`2`) | `Wyrmthalak` (15), **`Chicken` (8)**, `BHB` (7), `HoJ` (6) | **Pure 70s Burn!** Pop `Battle Chicken` on pull (40% adoption, `#1` ran `Maelstrom + Chicken`); hold `Death Wish` + `Mighty Rage` for `0:40 → 1:10` Execute burn (or `0:05` if sub-60s kill). Keep `5` Sunders up immediately; weave `Rend` + `Spearing Strike` on CD. |
| 3 | **Time-Lost Battalion** (`3339`) | **#3** *(Sub / Enh)* | **`1,133.9`** (`Sopado One` / `ego`) | `970.2` | `2:27` | **`18/33/0`** (`18/20`), `17/34/0` (`2`) | `Wyrmthalak` (18), `Maelstrom` (9), `HoJ` (7), `BHB` (5) | **Multi-Wave / Multi-Target Fight.** Maintain `Sunder` on priority bosses; swap to `Cleave` + `WW` whenever waves stack; `Victory Rush` on every wave kill for free damage + self-heal. `Mighty Rage` twice (`0:05` + `2:05`); align `Death Wish` with the heaviest stacked boss wave or final Execute. |
| 4 | **Sylvestris and Stormwraith** (`3340`) | **#1 OVERALL** | **`1,436.6`** (`Mn Mn` / `problem`) | `1,259.3` | `2:22` | **`18/33/0`** (`17/20`), `17/34/0` (`3`) | `Wyrmthalak` (19), `Maelstrom` (10), `BHB` (6), `HoJ` (3) | **Fury's Signature 2-Target Cleave Boss!** Keep Sylvestris + Stormwraith stacked for 100% `Cleave` + `WW` uptime (`#1` DPS spec in the game here!). `Mighty Rage` at `0:05` and `2:05`; align `Death Wish` with dual-target Execute burn. Watch Beast/Humanoid gear bonuses (`Great-Horn Gauntlets` +27 AP vs. Stormwraith!). |
| 5 | **Priestess of the Eclipse** (`3341`) | **#2** *(behind Sub)* | **`1,458.1`** (`Sopado One` / `ego`) | `1,256.5` | `1:14` | **`18/33/0`** (`17/20`), `17/34/0` (`3`) | `Wyrmthalak` (18), `Maelstrom` (8), **`Chicken` (6)**, `BHB` (3) | **Short `1:14` Burn — High Raid Damage!** Pop `Battle Chicken` on pull (`#1` ran `Chicken + Wyrmthalak`); `Berserker Rage` during raid AoE for huge rage + Enrage. **Survival Check:** Watch `Lunar Mark` overlap — pop `Elixir of the Phalanx` / `Whipper Root Tuber` so you don't die under `Death Wish` (`+5%` dmg taken) or `Recklessness` (`+20%`). |
| 6 | **The Restoration of Ala'ro** (`3342`) | **#1 OVERALL** | **`1,102.4`** (`Ptw Race` / `Gaming Gang`) | `1,028.7` | `3:01` | **`18/33/0`** (`16/20`), `17/34/0` (`3`), `20/31/0` (`1`) | `Wyrmthalak` (19), `Maelstrom` (8), `BHB` (8), `HoJ` (3) | **Wave + Boss Race (`3:01` med).** **Pop `Death Wish #1` early (`~0:05–0:10`)** so **`Death Wish #2`** is ready for `Elder Minderel` burn before `Crystallize [1293889]`! **CRITICAL SURVIVAL:** Do **NOT** sit in melee during `Huntress Sylandris`'s `Lunar Rage [1306794]` (15s) without defensives, and `Pummel [6554]` Druid `Debilitate [1307882]` casts. |
| 7 | **Tracker Stillwind** (`3343`) | **#2** *(behind Sub)* | **`1,137.5`** (`Levi Warrior` / `Praxis`) | `1,098.1` | `2:11` | **`18/33/0`** (`17/20`), `17/34/0` (`3`) | **`Wyrmthalak` (20/20!)**, `BHB` (8), `Maelstrom` (8), `Chicken` (2) | **100% `Wyrmthalak` adoption (`20/20`)!** Heavy target-switching / movement fight — `Bloodthirst [23894]` (`+10%` movespeed) + `Enchant Boots - Speed [8737]` + `Intercept [20617]` keep melee uptime near `98%+`. Sync `Death Wish` + `BHB` + `Mighty Rage` for final 30s Execute. |
| 8 | **Old Gloomlurker** (`3338`) | **#1 OVERALL** | **`1,624.7`** (`Light User` / `고인물`) | `1,478.0` | `1:47` | **`18/33/0`** (`17/20`), `17/34/0` (`3`) | `Wyrmthalak` (18), `BHB` (7), `Maelstrom` (6), `HoJ` (5) | **Fury #1 Overall (crushes Arms by `+237.7` median DPS!).** Constant cleave + Enrage-feeding raid damage. Pre-pull `Bloodrage` + `Battle Shout`, hit `0.5s` opener (never start late!), spam `WW` + `Cleave` on add spawns, and pop `Berserker Rage` on CD for massive rage fuel. |
| 9 | **Gharalis the Abyssal** (`3345`) | **#5** *(Sub/Assa/Enh/Arc)* | **`1,056.9`** (`Warkog Forever` / `Epiphany`) | `967.5` | `1:30` | **`18/33/0`** (`17/20`), `17/34/0` (`2`), `17/33/1` (`1`) | **`Seal of the Dawn` (18/20!)**, `Wyrmthalak` (13), `BHB` (4), `Maelstrom` (3) | **UNDEAD BOSS — EQUIP `Seal of the Dawn [13209]` (`+78 AP vs Undead`, `90%` adoption, `#1` ran `Wyrmthalak + Seal`)!** Short `1:30` ST fight — sync single `Death Wish` + `Mighty Rage` with Execute phase (`~1:00`), stay strict ST (`HS ≥35`, `Rend`, `Overpower`, `Spearing Strike`). |
| 10 | **Kathris the Haunted** (`3346`) | **#2** *(behind Sub)* | **`1,254.3`** (`Wowthats Alotofdam` / `BAZOOKA`) | `1,195.2` | `1:45` | **`18/33/0`** (`19/20`), `17/34/0` (`1`) | **`Seal of the Dawn` (19/20!)**, `Wyrmthalak` (14), `Chicken` (4), `Maelstrom` (2) | **UNDEAD BOSS — EQUIP `Seal of the Dawn [13209]` (`95%` adoption, `#1` ran `Chicken + Seal`)!** High-tempo `1:45` fight — `Battle Shout` + `Sunder` on pull, `WW` on CD, save `Death Wish` + `Mighty Rage` for Execute burst. |
| 11 | **Council of Thorns** (`3347`) | **#12** *(Caster/DoT cleave fight)* | **`1,526.2`** (`Bored Bored` / `press w`) | `1,420.2` | `2:12` | **`18/33/0`** (`19/20`), `17/34/0` (`1`) | `Wyrmthalak` (16), `Maelstrom` (7), `HoJ` (6), `Chicken` (4), **`Eranikus` (4)** | **4-Boss Stacked Cleave + `Force of Nature` Treants!** Swap `Chained Essence of Eranikus [10455]` (`20%` adoption) or `Battle Chicken` (`#1` ran `Chicken + Wyrmthalak`). **CRITICAL:** Assign `Pummel [6554]` rotation on `Tranquility [1280634]`, cleave bosses + Treants with `WW` + `Cleave` + `Sapper` + `Dynamite`, and stay behind bosses (zero parries!). |
| 12 | **Nythus the Dreambound** (`3348`) | **#3** *(Sub / Enh)* | **`1,615.2`** (`Bousif Rage` / `bipolar`) | `1,387.3` | `2:30` | **`18/33/0`** (`19/20`), `17/34/0` (`1`) | `Wyrmthalak` (19), `Maelstrom` (9), **`Chicken` (7)**, **`Vilebranch` (2 — `#1`!)** | **Outdoor Forest/Grassland + `+100%` Damage `Dreamless Waking` Window!** `#1` ran `Cleansed Vilebranch Medallion [270275]` (`+42 AP` in Forest!) + `Wyrmthalak`. **MUST ALIGN `Death Wish` + `Recklessness` + `Mighty Rage` + `BHB` with `Dreamless Waking` (+100% dmg burn window!)** — AND **hard-swap instantly to `Crushing Bramble`** (cleaving boss + Bramble!) so melee don't die to 1,200/s ticks! |
| 13 | **The Wild King** (`3349`) | **#2** *(behind Sub)* | **`1,281.8`** (`Liora Sch` / `Innocence`) | `1,174.9` | `3:12` | **`18/33/0`** (`18/20`), `17/34/0` (`2`) | `Wyrmthalak` (18), `Maelstrom` (7), `BHB` (6), `Chicken` (4) | **3:12 Endurance ST/Execute Check!** **Pop `Death Wish #1` at `0:02–0:05`** so **`Death Wish #2`** comes back at `3:02` (or use `0:00` + Execute on 3:15+ kills); pop `Mighty Rage` twice (`0:05` + `2:05` Execute). Keep `Rend` + `Spearing Strike` + `Overpower` rolling cleanly — zero missed BT/WW casts across 3+ minutes separates 99s from 70s! |

### The Barrow Deeps (Zone `3003`, 10-Man — All 9 Bosses, `2026-12-30`)

> **Fury Zone Rank:** **#2 Overall DPS** (`1,141.1` avg Top-20 median, `1,279.7` avg `#1`). Beats Arms on **8/9** bosses (Arms edges Fury only on `Sonya Darkhallow`). See [The Barrow Deeps Guide](../bosses/barrow-deeps.md).

| # | Boss (Encounter ID) | Fury Rank | `#1` DPS (`Player` / `Guild`) | Top-20 Med | Med Dur | Dominant Talents | Top Trinkets (`n/20`) | Fury-Specific Tips, Cheese & Swap Rules |
| :-: | :--- | :-: | :--- | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **#5** *(Assa/Sub/Enh/Ret)* | **`1,825.7`** (`Lil Peep` / `EHR`) | `1,672.2` | `1:52` | **`18/33/0`** (`17/20`), `17/34/0` (`3`) | `Wyrmthalak` (16), **`Maelstrom` (13)**, `BHB` (4), `HoJ` (4) | **Elemental + Massive Add Cleave / Amp Fight (`1,672` median!).** Skyborne `Elemental Insight` (`+5%`) shines! Spam `WW` + `Cleave` (`≥25` Rage) + `Sapper` + `Dynamite`; `DMC: Maelstrom` surges to `65%` adoption (`13/20`) alongside `Wyrmthalak`. Keep `Battle Shout` refreshed into Execute — never let it drop! |
| 2 | **Khalith the Dreadspinner** (`3489`) | **#1 OVERALL** | **`1,402.5`** (`Maerka Madhara` / `Wiped`) | `1,202.9` | `2:03` | **`18/33/0`** (`18/20`), `17/34/0` (`1`), `20/31/0` (`1`) | `Wyrmthalak` (19), `Maelstrom` (8), **`Wild God's Favor` (5)**, `HoJ` (4 — `#1`!) | **2-Target Beast Cleave (`Broodweaver Arrax` + `Khalith`) — Fury #1 Overall!** Swap **`Wild God's Favor [278487]`** (`+90 AP vs Beasts`, `25%` adoption) & wear `Great-Horn Gauntlets [278537]` (`+27 AP vs Beasts`). **CRITICAL MECHANIC:** If targeted by `Fixate [1308207]`, kite Khalith cleanly—if trapped in `Coiled Gallows [1308194]`, ALL melee hard-swap to break Gallows in `<4s` or suffer instant execution! Don't hold `Death Wish` blindly into lethal damage overlap. |
| 3 | **Amethrax** (`3484`) | **#2** *(behind Sub)* | **`1,150.6`** (`Davix Ragestarved` / `NoQQ`) | `1,055.7` | `1:46` | **`18/33/0`** (`17/20`), `17/34/0` (`3`) | `Wyrmthalak` (18), `Maelstrom` (8), `BHB` (7), `HoJ` (7) | **Clean `1:46` Single-Target Elemental Check.** Skyborne `+5%` vs. Elementals shines. Strict ST rotation (`Sunder` → `WW` → `BT` → `Overpower` → `Spearing Strike` → `Rend`, `HS ≥35`); align `Death Wish` + `BHB` + `Mighty Rage` for the final 30s Execute (`~1:15`, never clip DW!). |
| 4 | **Elder Tangleclaw** (`3486`) | **#2** *(behind Enh)* | **`1,596.4`** (`Bobin Deck` / `Defile`) | `1,243.1` | `1:33` | **`18/33/0`** (`16/20`), `17/34/0` (`3`), `17/33/1` (`1`) | `Wyrmthalak` (18), **`HoJ` (8 — `#1`!)**, `BHB` (6), `Chicken` (4) | **High-Pace Add Cleave + Offensive `Retaliation` Cheese!** Cleave adds with `WW` + `Cleave` + `Sapper`; if pulling aggro on small adds or taking multi-melee hits, **pop `Retaliation [sp=20230]`** (Battle Stance, 30 counterattacks) for massive parse spikes (only if `Recklessness` isn't reserved for another boss—they share a 30m CD!). |
| 5 | **Chillhowl** (`3491`) | **#2** *(behind Sub)* | **`1,317.0`** (`Kharu Worldbreaker` / `nice try`) | `1,169.5` | `1:20` | **`18/33/0`** (`18/20`), `17/34/0` (`2`) | `Wyrmthalak` (16), `Maelstrom` (7), **`Chicken` (6 — `#1`!)**, **`Wild God's Favor` (5)** | **Short `1:20` Beast Burn!** Equip **`Wild God's Favor [278487]`** (`+90 AP vs Beasts`, `25%` adoption) or **`Battle Chicken`** (`30%` adoption, `#1` ran `Chicken + Wyrmthalak`). **CRITICAL PULL RULE:** Kill any `Deepscar Seer` trash BEFORE engaging Chillhowl (WCL excludes Seer damage from parse!). Pop `Death Wish` early (`~0:45–0:50`) so all 30s finish before the `1:20` kill; `Berserker Rage` through frost AoE for Enrage + rage. |
| 6 | **Torment of the Sayaad** (`3485`) | **#1 OVERALL** | **`1,325.9`** (`Tarcin Protfury` / `Forsaken Forever`) | `1,242.2` | `1:34` | **`18/33/0`** (`17/20`), `17/34/0` (`3`) | `Wyrmthalak` (18), `HoJ` (8), `Maelstrom` (7), `BHB` (6 — `#1`!) | **Dual-Boss Demon Cleave (`Darlissa` + `Ravus`) — Fury #1 Overall!** Tank them stacked so Fury pumps 100% `WW` + `Cleave` (`≥25` Rage) across both! **`Quel'Shalla [276786]` (`+120 AP` proc vs. Demons)** is massive here. **TRAP:** Watch Mind Control targets—do **NOT** dump `Overpower`/`Execute` into MC'd teammates! |
| 7 | **Del'lynar Songwood** (`3487`) | **#4** *(Sub/Assa/Aff)* | **`901.4`** (`Worstclass Warrior` / `ONSLAUGHT`) | `822.8` | `1:59` | **`18/33/0`** (`18/20`), `17/34/0` (`2`) | `Wyrmthalak` (17), `Maelstrom` (8), `BHB` (8), `HoJ` (4) | **Strict `1:47` 1-Cycle DPS Race!** Push boss into `Time Stop` before `1:43` to skip the entire 2nd `Inexorable Advance` march! Keep `Bloodthirst` (`+10%` speed) + `Enchant Boots - Speed` + `Intercept` ready to stick to boss around `Arcane Orbs` and `Runic Tempest`; sync `Death Wish` + `Mighty Rage` for `1:25–1:55` Execute push. |
| 8 | **Sonya Darkhallow** (`3490`) | **#6** *(Arms #3 at `765.9`!)* | **`806.0`** (`Wayners World` / `Negativity`) | `742.0` | `4:25` | **`18/33/0`** (`17/20`), `17/34/0` (`3`) | `Wyrmthalak` (18), `Maelstrom` (9), `HoJ` (6), `BHB` (6) | **ONLY Raid Boss Where Arms Beats Fury (`765.9` vs. `742.0`)!** Long `4:25` multi-phase encounter — **use `Death Wish` TWICE (`0:05` & `3:30`)** and **`Mighty Rage` TWICE (`0:05` & `3:30`)**. Maintain `95%+` active uptime by sticking to Sonya through `Enveloping Shadows` phases (`Intercept` + `BT` movespeed) rather than idling at `75–80%`. |
| 9 | **Umbrinoth** (`3488`) | **#4** *(Enh/Sub/Ret)* | **`1,192.2`** (`Noobinours It` / `In Tenebris`) | `1,119.7` | `7:48` | **`18/33/0`** (`19/20`), `17/34/0` (`1`) | `Wyrmthalak` (17), `Maelstrom` (6), **`Eranikus` (6)**, `HoJ` (5) | **7:48 Demon Endurance + Heavy Fire AoE + Add Waves (`Fel Imps`, `Felhunters`, `Enraged Felguards`)!** **2–3× `Death Wish`** (`0:05`, `3:10`, `6:20`), **3–4× `Mighty Rage`**, and **`Chained Essence of Eranikus [10455]` (`30%` adoption!)** for `Fel Imp` waves (`1:31` & `6:23`) + `Felhunters` (`4:37` & `6:06`)! `Heart of Wyrmthalak` gives free `+13` Fire Res; **`Quel'Shalla [276786]` (`+120 AP` vs. Demons)** & **`Right Tusk of Umbrinoth [280573]`** excel; `Berserker Rage` on cooldown into constant Fire AoE generates infinite Rage + high `Enrage` uptime! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

When reviewing any Fury Warrior's Warcraft Logs report, check these **11 high-signal failure modes** first:

1. **Missing `Whirlwind [1680]` Priority & Low `WW` / `BT` CPM:**
   - **Target:** `Whirlwind [1680]` **`≥6.0–7.3 CPM`** (8s CD with `2/2 Imp WW`) and `Bloodthirst [23894]` **`≥7.0–9.0 CPM`** (6s CD).
   - **Red Flag:** `WW` below `5.5 CPM`, OR `WW` casting fewer times than `BT` on cleave fights, OR standing farther from the boss than an add (loses `2/2 Improved Whirlwind`'s **`+30%` closest-target bonus** on both MH and OH!).
2. **`Battle Shout [11551]` Drops (`0%` Bosses or Mid-Fight Expiration):**
   - **Target:** `95–100%` group uptime across all bosses and trash (`3 min` duration, cast `-3.0s` pre-pull, refresh at `≤10s` left).
   - **Red Flag:** Any boss with `0%` personal/group Battle Shout — costs the entire melee party `116` AP (`139` AP with R7 book `[25289]`), equivalent to `~300+` raid DPS!
3. **`Death Wish [12328]` / `Mighty Rage [17528]` / `Blackhand's Breadth [1318944]` Clipping & Missed 2nd Uses:**
   - **Red Flag A (Late Clip):** Popping `Death Wish` (`30s`) with `<25s` left on boss or `Blackhand's Breadth` (`20s`) with `<15s` left.
   - **Red Flag B (Lost Usage):** Holding `Death Wish` until Execute on `>3:05` fights (`Ala'ro`, `Wild King`, `Sonya`, `Umbrinoth`) or holding `Mighty Rage` on `>2:20` fights — costs an entire 30s / 20s cooldown!
   - **Red Flag C (Crit Overlap):** Overlapping `Blackhand's Breadth [1318944]` (`+5%` crit) or Night Elf `Elune's Light [1259799]` (`+10%` crit) during `Recklessness [1719]` (`+100%` crit) — wastes 100% of the bonus crit!
4. **Vanilla Muscle Memory — Un-Stoned Main-Hand (`Missing Elemental Sharpening Stone [22755]`):**
   - **Red Flag:** Running `Elemental Sharpening Stone` ONLY on Off-Hand (thinking `Windfury Totem` overrides MH stones like 2004 Vanilla). On Forever, **`Windfury Totem` is a raid aura** — leaving MH bare throws away a free global **`+2%` Melee Crit** across both hands!
5. **Wrong Spec, Missing `Spearing Strike [1310222]`, or Zero Stance-Dancing:**
   - **Red Flag:** Running `20/31/0` 2H Fury (`0.5%` of Top-20) instead of DW `18/33/0`, OR playing `18/33/0` with **`0` casts of `Spearing Strike [1310222]` / `0` `Battle Stance [2457]` swaps** (especially on `Bandalar` where Spearing deals `150%` weapon dmg to a Giant!), OR swapping to Battle Stance above `35–40` Rage and bleeding `20–60` Rage per swap.
6. **Ignoring Critting `Rend [11574]` on Single Target (or Casting `Rend` on Cleave/Execute):**
   - **Red Flag:** `0` casts of `Rend [11574]` on long ST fights (`Wild King`, `Amethrax`, `Sonya`, `Gharalis` — loses `~2%` ST DPS despite `0.02×AP` scaling, `+35%` Imp Rend, and `~40%+` crit ticks), OR wasting Battle Stance swaps to apply `Rend` during `<20%` Execute or 3+ target AoE.
7. **Zero/Low `Reckless Swings [1329555]` & `Berserker Rage [18499]` Usage:**
   - **Target:** `Reckless Swings` **`~2.5–3.5 CPM`** (`15s` CD, `+20` Rage, pre-pulled at `-1.5s`; `#1` Bandalar hit `3.1 CPM` = `6` casts in `1:55`!) and `Berserker Rage` **`~1.5–2.0 CPM`** (`30s` CD, `+10` instant Rage + `2×` damage-taken rage; `#1` Bandalar hit `2.1 CPM` = `4` casts!).
   - **Red Flag:** `<1.5 CPM` on `Reckless Swings` or `0–1` casts of `Berserker Rage` on raid-AoE bosses (`Bandalar`, `Priestess`, `Gloomlurker`, `Chillhowl`, `Umbrinoth`).
8. **Hit Cap, Front-Facing Parries, & Heroic Strike vs. Cleave Misuse:**
   - **Red Flag A:** Yellow misses (`Bloodthirst`, `Whirlwind`, `Execute`, `Sunder` `Miss% > 0%` — means below `8.0%` Hit at 300 skill / `6.0%` at 305 skill!).
   - **Red Flag B:** Any `Parry% > 0%` on tanked bosses — standing in front of the boss adds `14%` parry + parry-hastes the boss onto your tank!
   - **Red Flag C:** Casting `Heroic Strike [11567]` on cleave bosses (`Bandalar`, `Sylvestris`, `Gloomlurker`, `Council`, `Well`, `Khalith`, `Tangleclaw`, `Torment`) instead of `Cleave [20569]` (`#1` Bandalar cast `26` Cleaves vs. only `3` HS!).
9. **Wrong Flask, Missing Food (`Well Fed XP Boost` Trap), or Unfilled Bags on `Warplate of Burden`:**
   - **Red Flag A:** Using `Flask of Natural Accuracy [1293740]` while already yellow hit-capped (instead of **`Flask of Natural Aggression [1293741]`** or `Natural Precision [1293742]`), or running zero Natural Flask at all.
   - **Red Flag B:** Seeing ONLY `Well Fed XP Boost [sp=1243969]` without Strength stat food **`Well Fed [sp=1248422]`**, or missing `Elixir of the Mongoose [17538]` / `R.O.I.D.S. [10667]` / `Juju Power [16323]` / `Firewater [17038]` (`Juju Might [16329]`).
   - **Red Flag C:** Wearing `Warplate of Burden [278452]` without `Weight of Duty [sp=1307762]` active (player left empty bag slots!).
10. **Missing Boss-Type Trinket Swaps & Engineering Explosives:**
    - **Red Flag:** Not equipping **`Seal of the Dawn [13209]`** on `Gharalis` / `Kathris` (`90–95%` of Top-20!), not equipping **`Wild God's Favor [278487]`** (if owned) on `Khalith` / `Chillhowl`, or logging `0` `Goblin Sapper Charge [13241]` / `Dense Dynamite [23063]` (`SAF-T Clever Dynamite [1269282]`) on stacked cleave bosses & speedrun trash.
11. **Slow Opener (`>1.5s` First Attack) & Missing `Sunder Armor [11597]` Help:**
    - **Red Flag:** First hostile action landing `>2.0s` into pull (missing pre-pull `Berserker Rage` + `Bloodrage` + `Reckless Swings` + `Charge`/`Intercept`), or failing to contribute 1–2 opener `Sunder Armor [11597]` GCDs when raid lacks `Expose Armor` and `5` Sunders take `>5s` to stack.
