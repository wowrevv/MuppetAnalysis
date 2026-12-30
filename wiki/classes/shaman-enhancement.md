# Enhancement Shaman — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Sim Commit:** `3fd7059` | **Live Meta Snapshot:** `2026-12-30` (Hyjal Summit 20m `n=260`, The Barrow Deeps 10m `n=180`)
> **Related Wiki Pages:** [Sim APL (`defaults.siml`)](../apls/shaman/enhancement/defaults.siml) · [Elemental Shaman](./shaman-elemental.md) · [Restoration Shaman](./shaman-restoration.md) · [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit Bosses](../bosses/hyjal-summit.md) · [Barrow Deeps Bosses](../bosses/barrow-deeps.md) · [Weekly Meta (2026-12-30)](../meta/2026-12-30-weekly-meta.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

On Classic+ Forever, **Enhancement Shaman** is an **exclusively 2-Handed (2H) melee-spell hybrid DPS** (dual-wielding does not exist in Forever) that combines slow, hard-hitting 2H `Windfury Weapon` procs with heavy **Fire/Nature spell scaling** (`Fire Nova`, `Magma Totem`, `Earth Shock`, `Flame Shock`, and instant 5-stack `Maelstrom Weapon` `Lightning Bolt`). In live `#1` Phase 1 raid logs, **45%–79% of Enhancement's total damage is magical** (46% on single-target *The Wild King*, 62% on 2–3 target cleave *Bandalar*, and 86% on multi-target *Council of Thorns*), making **Intellect**, **Crit**, and **Spell Power** just as critical as Strength and Weapon DPS.

### Forever Reworks & Engine-Verified Spell Mechanics (`wowsims/forever`)

| Ability / Talent | Spell ID(s) | Classic+ Forever Behavior & Engine-Verified Math | Delta vs. 2004 Vanilla / TBC |
|---|---|---|---|
| **Windfury Weapon (R4)** | Cast `[sp=16362]` / Passive `[sp=439431]` / Strike `[sp=439440]` / Attack `[sp=16361]` | **20% chance** on MH melee hit (**1.5s ICD**, 60-min duration) to trigger **2 extra MH weapon swings** with **+333 base AP** (scales with `Elemental Weapons`: `+13%/27%/40%` → up to `+466 AP` at 3/3). Strikes are **yellow MH specials** (cannot glance; cannot trigger `Flametongue Totem`). **Stacks with both `Windfury Totem` AND temporary weapon stones/oils!** | Vanilla: mutually exclusive with Windfury Totem & stones/oils; 3s ICD in TBC. Forever: **1.5s ICD** + stacks with Totem & Elemental Sharpening Stone! |
| **Windfury Totem (R3)** | Cast `[sp=10614]` / Aura `[sp=10612]` / Strike `[sp=10610]` | **Static 30-yd raid/party aura** (5-min duration, 1.0s GCD, 250 mana) granting **20% proc chance (100ms ICD)** on melee hits for 1 extra swing (+246 AP). No longer pulses a weapon imbue; **stacks with personal `Windfury Weapon` and oils/stones**. Overrides `Flametongue Totem [sp=16387]` if both are active. | Vanilla: pulsed weapon imbue that overwrote oils/stones/WF Weapon. Forever: static aura that stacks freely. |
| **Maelstrom Weapon (5/5)** | Talent `[sp=408498]` / Stack Buff `[sp=408505]` / 5-Stack Ready `[sp=408501]` | **6/7/8/9/10 PPM** on MH melee hits (procced by white swings, `Stormstrike`, and `Windfury Weapon [sp=439440]`, **NOT** by `Windfury Totem [sp=10610]`). Each stack (max 5, 30s dur): **-20% cast time**, **-20% mana cost**, and **+3%/6%/9%/12%/15% direct damage** on `Lightning Bolt` (**instant, 0 mana, +75% damage at 5 stacks!**). Passive rank bonus also grants **+1%/3%/5%/7%/9% Spell Hit** (`+9%` at 5/5 → caps 17% boss spell hit automatically once melee hit hits 8%!). | Not in Vanilla; in WotLK was DW-centric and lacked the +75% LB damage & +9% passive spell hit. |
| **Clearcasting Preservation** | `Elemental Focus [sp=16164]` / Buff `[sp=16246]` | `10%` proc on Fire/Frost/Nature damage spell casts (`15s`, -100% mana on next cast). **Critical Forever interaction (`EV-0180`):** Casting a 5-stack Maelstrom `Lightning Bolt` (or `Chain Lightning` while `Maelstrom Ready! [sp=408501]` is up) **does NOT consume Clearcasting** — preserving the free cast for `Earth Shock`, `Flame Shock`, or `Fire Nova`! | Prevents 0-mana Maelstrom bolts from eating Clearcasting charges. |
| **Stormstrike** | `[sp=17364]` | **8.0s base CD** (7.5s with 5pc T1 `Spiritcaller's Rage [sp=1301709]`), 8% base mana, 100% normalized MH weapon damage. Applies **1-charge personal debuff (12s)** boosting **your own** next `Lightning Bolt`, `Chain Lightning`, or `Earth Shock` by **+20%**. | Vanilla: 20s CD (12s later), shared raid Nature debuff. Forever: **8s CD**, personal debuff, 1 charge. |
| **Improved Stormstrike (2/2)** | Talent `[sp=1223031]` / Regen Buff `[sp=1238931]` | **50%/100% chance** on `Stormstrike` cast to grant **50% spirit mana regen while casting for 15s** (ignores 5-second rule), PLUS **50%/100% chance** to reset `Stormstrike` CD whenever you **dodge or parry** an enemy attack. | Brand-new Forever sustain + off-tank/cleave reset mechanic. |
| **Rage of the Farseer** | `[sp=425336]` | **3-min CD, off-GCD, 0 mana, 25s duration:** increases melee & ranged attack speed by **+30%** (and character scale +30%). Primary burst CD. | Brand-new Enhancement 31-pt capstone. |
| **Fire Nova (R5)** | Cast `[sp=408345]` / Damage `[sp=408428]` | **10s base CD (6s with 2/2 `Trial by Fire`)**, 1.5s GCD, 375 mana. Radiates from your **currently active Fire totem** (10-yd radius, 239 base Fire dmg, `14.3%` SP coeff; buffed **+15%** by 3/3 `Call of Flame` and **+20%** by 2/2 `Trial by Fire`). Requires an active Fire totem (`Magma` or `Searing`). | Vanilla: separate sacrifice totem with 4s fuse. Forever: instant AoE blast pulsing off your existing Fire totem every 6s! |
| **Trial by Fire (2/2)** | `[sp=16086]` | Tier 4 Elemental talent: **+10%/20% Fire Nova & Fire Totem damage**, **-2s/-4s Fire Nova CD** (`10s → 6s`), and **+10s/+20s `Magma Totem` duration** (`20s → 40s`, turning Magma into a 20-pulse powerhouse). | Core reason Enhancement goes 17 points deep into Elemental. |
| **Call of Flame (3/3)** | `[sp=16038]` | Tier 2 Elemental: **+5%/10%/15% Fire Totem & Fire Nova damage** + **+3s/+6s/+9s `Flame Shock` duration** (`12s → 21s`!). | Massive DoT efficiency & Fire Nova amplification. |
| **Mental Dexterity (3/3) & Mental Quickness (2/2)** | `[sp=415140]` / `[sp=30812]` | `Mental Dexterity`: **33%/66%/100% of Intellect → Attack Power**. `Mental Quickness`: **15%/30% of Intellect → Spell Damage & Healing**. Together, **1 Intellect = 1.0 AP + 0.30 SP + Spell Crit + 15 Mana** (making Int slightly beat Strength per point!). | Vanilla: didn't exist. TBC: Mental Quickness scaled off AP, not Intellect. Forever double-dips Intellect! |
| **Tidal Focus (1–5/5)** | `[sp=16179]` | Tier 1 Restoration: **-2% to -10% healing mana cost** AND **+1% to +5% Melee AND Spell Hit Chance** (`+1%` unified hit per rank!). | Vanilla: healing mana only. Forever: **primary hit-cap flex knob** for Enhancement! |
| **Flurry (5/5)** | Talent `[sp=16256]` / Buff `[sp=16257]` | Any melee crit grants **3 charges** of **+6%/12%/18%/24%/30% melee attack speed** (15s dur, 500ms charge-consumption ICD). White swings and `Windfury Weapon` hits spend charges; the crit that refreshes Flurry does not immediately consume a charge (`EV-0010`). | Same core engine as Classic, with 500ms charge ICD verified in sim. |
| **Elemental Devastation (3/3)** | Talent `[sp=30160]` / Buff `[sp=30165]` | Any harmful spell crit grants **+3%/6%/9% Physical Crit** for **10s** (`A_MOD_WEAPON_CRIT_PERCENT`). Note: `Magma Totem` / `Searing Totem` attacks are the totem's own spells (`ProcMaskEmpty`) and do **not** proc `Elemental Devastation` — only your shocks, `Lightning Bolt`, and `Fire Nova` do. | Crucial for melee crit cap math (+9% offset counted in sim). |
| **Shamanistic Focus (1/1)** | `[sp=1223030]` | **Permanent passive -45% Shock mana cost** (no melee-crit proc required in Forever game files!). | TBC: required melee crit proc; Forever: flat always-on -45% shock mana cost. |
| **Spirit Weapons (1/1)** | `[sp=16268]` | Enables **Parry** and **reduces all threat by 30%** — *unless* `Rockbiter Weapon [sp=16316]` is active, in which case threat is **increased by 30%** instead (tank toggle). | Dual-purpose DPS threat-drop / Tank threat-amp talent. |
| **Totem QoL Suite** | `Totemic Call [sp=437009]` / `Totemic Recall [sp=36936]` / `Call of the Elements [sp=66842]` | `Totemic Call` (30s CD, 25% base mana, 1.5s GCD): **repositions all active totems to your feet** without recasting 4 GCDs. `Totemic Recall` (1.0s GCD): despawns all totems and **refunds 25% of their unreduced base mana costs**. `Call of the Elements/Ancestors/Spirits` (`66842/66843/66844`, 3s cast): pre-pull drop all 4 totems at once. | Massive mobility upgrade for keeping `Magma Totem` + `Windfury Totem` on moving bosses & trash. |
| **Improved Ghost Wolf (2/2)** | `[sp=16262]` | Reduces `Ghost Wolf [sp=2645]` cast time to **instant** AND allows **indoor casting** inside raids/dungeons. | Top-tier raid mobility for target swaps & soak mechanics. |

### Race Selection (Patch 1.60.1)

- **Alliance — Dwarf** (only Alliance Shaman race): **BiS gearing race** thanks to `Artisan's Precision [sp=1259719]` (**+1% Melee & Spell Hit**, freeing 1 talent point out of `Tidal Focus` or 10 hit rating on gear), `Big Game Hunter [sp=1259721]` (**+5% damage vs Beasts**, huge on *Old Gloomlurker*, *Chillhowl*, *The Wild King*), and `Stoneform [sp=20594]` (Bleed/Poison/Disease immunity + 10% DR).
- **Horde — Windshaper Skyborne / Orc / Troll**:
  - **Skyborne (Horde only for Shaman):** Strongest passive DPS (`Wind Blessed [sp=1259710]` = **+2% Melee/Spell Haste**, `Elemental Insight [sp=1259707]` = **+5% vs Elementals**, huge in Hyjal!).
  - **Orc:** `Blood Fury [sp=20572]` reworked to **+10% AP AND +10% Spell Power for 15s (2m CD)** — strong burst alignment with `Rage of the Farseer` + `Blackhand's Breadth`, plus `Shatter Curse [sp=1299026]`.
  - **Troll:** `Berserking [sp=20554]` (**+10% Melee/Spell Haste for 15s**) + `Beast Slaying [sp=20557]` (+5% vs Beasts; beats Orc on short single-target sim tests: `1250.7` vs `1236.4 DPS`).
  - **Tauren:** `Endurance [sp=20550]` (+5% HP) + `War Stomp [sp=20549]`; primarily relevant for Shaman Tanking.

> [!NOTE]
> **Shaman Tank / Dungeon Off-Tank Note:** Enhancement shares its defensive toolkit with Forever's **Shaman Tank** dungeon builds (`Rockbiter Weapon [sp=16316]` + `Spirit Weapons [sp=16268]` flipping `-30%` threat into **`+30%` threat**, plus `Improved Stormstrike` resetting `Stormstrike` on dodge/parry). Dedicated Shaman dungeon tanks run **`17/23/11`** (taking `Call of Flame` + `Elemental Focus` for `Fire Nova` AoE threat + `Water Shield` + `Imp. Reincarnation`) or **`0/20/31`** (self-cast `Riptide [sp=408521]` + `Oil of Immolation [item=8956]`), swapping to a 2H for emergency `Stormstrike` + `Earth Shock` snap threat. **Raid Enhancement DPS should NEVER equip `Rockbiter Weapon`**, as `Spirit Weapons` immediately converts your `-30%` threat drop into `+30%` extra threat (a +85.7% relative threat jump!).

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

Every competitive Enhancement build locks **17 points in Elemental** (for `5/5 Concussion`, `3/3 Elemental Devastation`, `3/5 Reverberation`, `3/3 Call of Flame`, `1/1 Elemental Focus`, `2/2 Trial by Fire`) and **31–34 points in Enhancement** (through `5/5 Maelstrom Weapon` + `1/1 Rage of the Farseer`). The **only real talent war** is how you allocate **3–4 flex points** between `Tidal Focus [sp=16179]` (`+1%` unified Hit per point in Restoration), `Ancestral Knowledge [sp=17485]`, `Elemental Weapons [sp=16266]`, `Improved Stormstrike [sp=1223031]`, `Improved Ghost Wolf [sp=16262]`, and a 4th point in `Reverberation [sp=16040]`.

### Guide vs. Sim vs. Live Top-20 Discrepancies

> [!IMPORTANT]
> **Critical Source Discrepancies (Triangulated 2026-12-30):**
> 1. **`Tidal Focus [sp=16179]` Hit-Flex vs. "Gear-Only 8% Hit":** The Wowhead BiS text claims post-Dec-4 changes force 8% melee hit from gear alone, yet both Wowhead's own Raid talent link and Wowsims `defaults.siml` put `1/5 Tidal Focus` (`17/33/1`), and **82.0% of live Top-20 parses (`361/440`) run 1–3 points in `Tidal Focus`** (`17/33/1`, `17/32/2`, `17/31/3`, `18/31/2`) to bridge missing hit rating while wearing higher-budget SP/Crit/Haste pieces (`T0.5`, `T1`, `Heart of Wyrmthalak`). Only **16.8% (`74/440`)** drop to `17/34/0` (0/5 Tidal Focus), mostly Dwarves or hit-heavy setups.
> 2. **`5/5 Ancestral Knowledge + 1/3 Elemental Weapons` (Sim) vs. `3/5 Ancestral Knowledge + 3/3 Elemental Weapons` (Wowhead):** Wowsims `defaults.siml` values `+4%` more Intellect (`+10%` total, feeding `Mental Dexterity` AP, `Mental Quickness` SP, spell crit, and mana pool) higher than the extra `+27%` Windfury Weapon bonus AP (`+90` AP on WF swings only). Live `#1` logs split right down the middle: `#1` Bandalar (`18/31/2`) ran `5/5 Ancestral Knowledge + 1/3 Elemental Weapons + 4/5 Reverberation`, while `#1` Council (`17/34/0`) and `#1` Wild King (`17/31/3`) ran `3/5 Ancestral Knowledge + 3/3 Elemental Weapons`.
> 3. **Phase 1 Spell Ranks (`Flame Shock R5 [sp=10448]` & `Strength of Earth R4 [sp=10442]`):** Wowhead and Wowsims tooltips reference AQ20 class book ranks (`Flame Shock R6 [sp=29228]`, `Strength of Earth R5 [sp=25361]`, `Grace of Air R3 [sp=25359]`), which are **not yet obtainable in Phase 1** (`sim/core/spelldata/book_ranks.go`). **100% of live `#1` logs** cast `Flame Shock R5 [sp=10448]` and `Strength of Earth R4 [sp=10442]` — do **not** flag these as downranks!

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Hyjal 20m (`n=260`) | Barrow 10m (`n=180`) | Combined (`n=440`) | Flex-Point Anatomy & When to Play |
|---|---:|---:|---:|---|
| **`17/33/1`** | **89 (34.2%)** | 53 (29.4%) | **142 (32.3%)** | **#1 Hyjal & Sim Default (`053303102-055030110051212151-01`).** Takes `1/5 Tidal Focus` (+1% Hit). Ideal for **Dwarves at 6% gear hit** (`6% + 1% racial + 1% TF = 8%`) or **Horde at 7% gear hit**. Keeps `2/2 Imp. Ghost Wolf`, `1/1 Spirit Weapons`, and `1/2 Imp. Stormstrike`. |
| **`17/32/2`** | 75 (28.8%) | **64 (35.6%)** | **139 (31.6%)** | **#1 Barrow Deeps Meta.** Takes `2/5 Tidal Focus` (+2% Hit) for **Horde at 6% gear hit** or **Dwarves at 5% gear hit** (common when wearing 4pc T0.5 + 2pc/4pc T1 + non-hit trinkets). Drops 1 pt from `Imp. Stormstrike`, `Imp. Ghost Wolf`, or `Ancestral Knowledge` / `Elemental Weapons`. |
| **`17/31/3`** | 44 (16.9%) | 31 (17.2%) | **75 (17.0%)** | **Low-Hit-Gear / `#1` Wild King Build.** Takes `3/5 Tidal Focus` (+3% Hit). Lets you run zero-hit trinkets (`Wyrmthalak` + `Blackhand's Breadth`) + `T0.5` + `Abysswalker` while staying 8% hit-capped. `#1` Wild King (`Kübi Scott`) ran `3/5 AK, 3/3 EW, 0/2 Imp GW, 1/2 Imp SS, 3/5 TF` — **never drop `Flurry` below 5/5** (unlike Wowhead's outdated dungeon link!). |
| **`17/34/0`** | 44 (16.9%) | 30 (16.7%) | **74 (16.8%)** | **Full Hit-Capped / `#1` Council of Thorns Build.** `0/5 Tidal Focus`; invests the extra point into **`2/2 Improved Stormstrike`** (100% mana-regen proc on SS = `96.6%` uptime on 4:28 Council!) + `2/2 Imp. Ghost Wolf`. Dominant on **Council of Thorns (8/20 = 40%)** and **Sonya Darkhallow (6/20 = 30%)** where mana sustain over 4+ min matters most! |
| **`18/31/2`** / **`18/32/1`** / **`19/31/1`** | 5 (1.9%) | 1 (0.6%) | **6 (1.4%)** | **Shock-Cycle Speed Tech (`#1` Bandalar `Maze Maze` ran `18/31/2`).** Adds a 4th (or 5th) point in **`Reverberation [sp=16040]`** (`-0.8s` shock CD → **5.2s shock CD** instead of 5.4s), dropping `Imp. Ghost Wolf` (0/2) and leaving `Elemental Weapons` at `1/3` to squeeze extra `Earth Shock` casts on stationary cleave/burn fights. |
| Other (`16/32/3`, `14/32/5`) | 3 (1.2%) | 1 (0.6%) | **4 (0.9%)** | Niche gear-starved hit-cap patches (never cut `Trial by Fire` below 2/2!). |

### Core Locked Points vs. Flex Points

- **Locked Elemental (17 pts):** `5/5 Concussion [16035]` (+5% shock/LB/CL dmg) · `3/3 Elemental Devastation [30160]` (+9% melee crit on spell crit) · `3/5 Reverberation [16040]` (-0.6s shock CD → 5.4s) · `3/3 Call of Flame [16038]` (+15% fire totem/Nova dmg, +9s Flame Shock dur → 21s) · `1/1 Elemental Focus [16164]` (Clearcasting) · `2/2 Trial by Fire [16086]` (+20% Fire Nova/totem dmg, -4s Fire Nova CD → 6s, +20s Magma Totem dur → 40s).
- **Locked Enhancement (27 pts):** `5/5 Thundering Strikes [16255]` (+5% crit) · `3/5 Ancestral Knowledge [17485]` (min) · `3/3 Mental Dexterity [415140]` (100% Int → AP) · `1/3 Elemental Weapons [16266]` (min) · `1/1 Shamanistic Focus [1223030]` (-45% shock mana) · `5/5 Flurry [16256]` (+30% melee speed — **mandatory 5/5!**) · `1/1 Stormstrike [17364]` · `1/1 Spirit Weapons [16268]` (-30% threat) · `2/2 Mental Quickness [30812]` (30% Int → SP) · `5/5 Maelstrom Weapon [408498]` (10 PPM, +9% spell hit, +75% LB dmg) · `1/1 Rage of the Farseer [425336]`.
- **Flex Budget (7 pts across trees):**
  1. **First, hit exact 8% Melee Hit** via `0–3/5 Tidal Focus [16179]` (`+1%` hit/rank).
  2. **Second, take `1/2 Improved Stormstrike [1223031]`** (50% chance → ~47–60% uptime on 50% casting spirit regen); upgrade to **`2/2`** on 3–8 min mana-intensive fights (*Council of Thorns*, *Umbrinoth*, *Sonya Darkhallow*).
  3. **Third, split remaining points** between `Ancestral Knowledge` (`3→5/5`, sim favorite) vs. `Elemental Weapons` (`1→3/3`, live log favorite), `Improved Ghost Wolf` (`0→2/2` on movement fights like *Council*, *Ala'ro*, *Time-Lost*, *Umbrinoth*), or `4/5 Reverberation` (`18/31/2` on stationary parses like *Bandalar*).

---

## 3. Rotation, Cooldowns & Translated Sim APL

> **Canonical Sim APL:** [`wiki/apls/shaman/enhancement/defaults.siml`](../apls/shaman/enhancement/defaults.siml)

Enhancement plays a fast-paced **GCD priority ("Whac-A-Mole")** running **34–39 CPM** in `#1` logs while weaving 2H melee swings, 6.0s `Fire Nova`, 5.4s `Shocks`, 7.5–8.0s `Stormstrike`, and 5-stack `Maelstrom Weapon` `Lightning Bolt` without ever dropping `Windfury Totem` or `Magma Totem`.

### Pre-Pull & Opener

1. **Before Pull (60m / 10m prep):** Apply **`Windfury Weapon [sp=16362]`** AND **`Elemental Sharpening Stone [item=18262]`** to your 2H weapon (they stack!). Cast **`Lightning Shield [sp=10432]`** (note: `defaults.siml` lists `water_shield` as a generic Shaman template line, but `Water Shield [sp=408510]` requires 11 points in Restoration and is unavailable to `17/3x/y` Enhancement).
2. **`-4s` to `-1s` Pre-Pull:** Drop totems via `Call of the Elements [sp=66842]` (3s cast) or staggered drops (`-4s Windfury Totem`, `-3s Mana Spring Totem`, `-2s Strength of Earth Totem [sp=10442]`, `-1s Magma Totem [sp=10587]` — placing `Magma` last so it stays up longest!). *(Skip the sim's optional `-30s Manual Crowd Pummeler` swap — live Top-20 shamans keep their slow raid 2H equipped.)*
3. **Pull (`0.0s`):** Pop **`Rage of the Farseer [sp=425336]`** (off-GCD) + **`Blackhand's Breadth [sp=1318944]`** (on-use target mark, 20s) + **`Major Spellblasting Potion [sp=1251932]`** (on `<2:15` kills) + racial (`Blood Fury` / `Berserking`) → open with **`Flame Shock [sp=10448]`** → **`Stormstrike [sp=17364]`** → **`Fire Nova [sp=408345]`** → enter priority loop.

### Single-Target Priority (Exact Translation of `defaults.siml`)

1. **Mana Maintenance (Off-GCD):** Use `Major Mana Potion [item=13444]` at `<75%` mana (unless running `Major Spellblasting Potion` on `<2:15` fights) and `Demonic Rune [item=12662]` / `Dark Rune [item=20520]` at `<70%` mana.
2. **Maintain Party & Fire Totems (`<= 2s` remaining):**
   - `Windfury Totem [sp=10614]` (5m dur; swap to `Grace of Air Totem [sp=10627]` if another Shaman in your group provides WF)
   - `Strength of Earth Totem [sp=10442]` (or `Stoneskin`/`Tremor` as assigned)
   - `Mana Spring Totem [sp=10497]` (or `Healing Stream`/`Poison Cleansing`/`Disease Cleansing` as assigned)
   - **`Magma Totem [sp=10587]`** (40s duration with `2/2 Trial by Fire` — **NEVER use `Searing Totem`!** See Magma vs. Searing note below)
3. **Major Cooldowns (Off-GCD):** `Rage of the Farseer [sp=425336]` (3m CD), `Blackhand's Breadth [sp=1318944]` (on-use), racials, and `SAF-T Clever Dynamite [sp=1269282]` / `Goblin Sapper Charge` (note: `SAF-T Clever Dynamite` has a 1.0s cast — weave right after a 2H swing lands so you do not reset your swing timer!).
4. **Maintain `Flame Shock [sp=10448]` (`max_dots=1, max_overlap=0ms`):** 21s duration with `3/3 Call of Flame`. **Never clip the final tick** (`3.0s` tick cadence, 7 ticks total); refresh immediately after expiration.
5. **Cast `Stormstrike [sp=17364]` on CD (8.0s / 7.5s with 5pc T1):** Generates `Maelstrom Weapon` procs, `Windfury Weapon` procs, `Flurry`, `Improved Stormstrike` mana regen, and places the `+20%` personal Nature debuff.
6. **Spend 5-Stack `Maelstrom Weapon [sp=408505]` → Instant `Lightning Bolt [sp=15208]`:** Cast immediately at **5 stacks (`Maelstrom Ready! [sp=408501]`)** — **never hardcast LB at 1–4 stacks** (resets 2H swing timer) and **never sit at 5 stacks** across multiple swings/Stormstrikes (overcapping wastes 10 PPM stacks!). With `Totem of the Maelstrom [item=272432]`, the instant `Lightning Bolt` itself rolls a 50%-rate (`5 PPM` priced on 1.5s GCD = ~12.5%) chance to immediately grant stack #1 toward the next proc!
7. **Cast `Earth Shock [sp=10414]` on CD (5.4s with 3/5 Reverberation):** Only when `Flame Shock` has `>= 5.4s` left and `Stormstrike` + 5-stack `Lightning Bolt` aren't ready. Try to land `Stormstrike` before `Earth Shock` or `Lightning Bolt` so the `+20%` Nature buff is consumed cleanly.
8. **Cast `Fire Nova [sp=408345]` (6.0s CD with 2/2 Trial by Fire):** Filler on pure ST when mana permits; hits for `~500` avg per target and can crit to refresh **`Elemental Devastation [sp=30165]`** (`+9%` melee crit)!

### 2–3 Target Cleave & AoE / Trash Priority (`number_targets > 1`)

When 2+ enemies are within **8–10 yards** of your `Magma Totem`, your priority **inverts** — Fire AoE dwarfs melee:

1. **Position `Magma Totem [sp=10587]` inside the pack (`8-yd` pulse radius, `10-yd` `Fire Nova` radius):** On moving packs or boss repositions (*Bandalar*, *Council of Thorns*, *Time-Lost Battalion*, *Umbrinoth*), press **`Totemic Call [sp=437009]`** (1 GCD, 30s CD) to snap all 4 totems to the new stack rather than spending 650 mana recasting `Magma Totem`.
2. **Cast `Fire Nova [sp=408345]` strictly on 6.0s CD (TOP PRIORITY!):** On `#1` *Bandalar* (2–3 targets), `Fire Nova` was **23.85% of total DPS (384.4 DPS)**; on `#1` *Council of Thorns*, `Fire Nova` was **37.56% (993.1 DPS)** and `Magma Totem` was **28.48% (753.0 DPS)** — **66% of total damage from two buttons!**
3. **Multi-DoT `Flame Shock [sp=10448]` up to 3 targets (`max_dots=3, max_overlap=0ms`):** Keeps rolling fire ticks for `Elemental Devastation` crits while `Fire Nova` is on CD.
4. **Cast `Stormstrike [sp=17364]` on CD** (procs `Windfury`, `Maelstrom`, `Improved Stormstrike` mana regen, `Heart of Wyrmthalak`, and `Dragonbreath Chili`!).
5. **Cast `Earth Shock [sp=10414]`** (only if all `<=3` targets already have `Flame Shock`).
6. **Spend 5-Stack `Maelstrom Weapon` → Instant `Lightning Bolt [sp=15208]`** (note: `Maelstrom Weapon` only makes `Lightning Bolt` instant, **NOT** `Chain Lightning` — the sim's `chain_lightning` line in `defaults.siml` requires `Elemental Alacrity >= 3`, which `17/3x/y` Enhancement does **not** take!).

### Searing Totem vs. Magma Totem & Totemic Call vs. Totemic Recall

- **Always `Magma Totem [sp=10587]` — NEVER `Searing Totem [sp=10438]` on melee-range bosses:** With `2/2 Trial by Fire`, `Magma Totem` lasts **40s** (20 pulses every 2.0s, plus a verified final expiry pulse `EV-0181`), deals `73 base + 3.3% SP` per pulse in an 8-yd radius, and averages **78 DPS on pure ST** (*The Wild King* `#1`) up to **753 DPS on AoE** (*Council* `#1`). `Searing Totem` fires once every `2.425s` (`2.2s + 225ms`, `EV-0011`) for `47 base + 1.7% SP` single-target only — strictly weaker unless the boss is >8 yds away or Fire Nova/Magma would break CC.
- **`Totemic Call [sp=437009]` vs. `Totemic Recall [sp=36936]`:** Use **`Totemic Call`** mid-fight when repositioning totems onto a moved boss/add pack (costs 25% base mana, 1.5s GCD, preserves remaining totem durations). Use **`Totemic Recall`** at the **end of trash pulls** (or right before a boss phase transition/run-out) to instantly despawn all 4 totems (preventing accidental aggro pulls!) and **refund 25% of their unreduced base mana costs** (free mana on the move!).

### Cooldown, Trinket & Swing-Timer Discipline

- **Stack Everything at `0:00` or Vulnerability Windows:** `Rage of the Farseer` (+30% melee speed, 25s, 3m CD) + `Blackhand's Breadth` (+5% crit / +10% vs Orcs & Ogres, 20s) + `Major Spellblasting Potion` (+47 SP, 30s) + Racial. On fights lasting `3:15+` (*The Wild King*, *Council of Thorns*, *Sonya Darkhallow*, *Umbrinoth*), fire `Rage of the Farseer` **on pull** so you guarantee a 2nd cast at `3:00`!
- **Never Reset Your 3.6–3.7s 2H Swing Timer:** All core Enhancement spells (`Stormstrike`, `Flame Shock`, `Earth Shock`, `Fire Nova`, 5-stack `Lightning Bolt`, totems) are **instant** and do **not** reset auto-attacks. Only `SAF-T Clever Dynamite` (1.0s cast) or a panicked hardcast heal/CL resets your swing — weave Dynamite immediately after a white swing lands!
- **Totems Do NOT Carry `Spell Piercing` or Versus-Beast Racials:** In `sim/shaman/fire_totems.go` (`EV-0142`), `Magma Totem` and `Searing Totem` carry `SpellFlagNoDamageVersus | SpellFlagNoSpellPiercing`. `Fire Nova` (`408428`), however, is your own spell and **does** benefit from your Spell Piercing, Spell Power, Crit, and `Elemental Devastation` trigger!

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Exact Rating Conversions & Caps (Level 60 vs. Level 63 Boss)

On Classic+ Forever (`ui/sim/constants/mechanics.ts`), **Hit, Crit, and Haste ratings are unified** across melee, ranged, and spells:

| Stat / Cap | Rating per 1% | Level 63 Boss Cap | Enhancement Notes & Exact Breakpoints |
|---|---:|---:|---|
| **Melee Hit** | **10 Hit Rating** | **8.0%** (`80` rating) | **Hard #1 priority to 8%.** Subtract `1%` if Dwarf (`Artisan's Precision`), subtract `1%–3%` from `Tidal Focus [sp=16179]`. Once Melee Hit = `8%`, `5/5 Maelstrom Weapon` adds `+9% Spell Hit` → **17% Spell Hit Cap simultaneously reached!** |
| **Spell Hit** | **10 Hit Rating** | **17.0%** | **Automatically capped at 8% Melee Hit** (`8% unified + 9% Maelstrom Weapon = 17%`). Any Hit past `8%` has **0 melee value** and **0 spell value** (sim soft-cap drops Hit EP sharply at 8%). |
| **Expertise** | **10 Exp Rating** | **6.5%** (`65` rating) | Eliminates boss **Dodge** from behind (`6.5%`). Huge value (`5.02 EP`) because dodged swings waste `Windfury`, `Flurry`, and `Maelstrom` procs! |
| **Crit Chance** | **14 Crit Rating** | White Crit Cap `~40%+` | Unified for Melee + Spells! Feeds `Flurry` (+30% speed) AND `Elemental Devastation` (+9% melee crit). Note: sim adds `+9%` `Elemental Devastation` offset to melee crit cap. |
| **Haste** | **10 Haste Rating** | No hard cap | Unified melee swing speed + spell haste (does **not** shorten 1.5s spell GCD below 1.0s). `2.52 EP`. |
| **Spell Piercing** | Flat | Scales past 0 resist! | Lowers boss resistance; **excess piercing above 0 resistance grants bonus spell damage** (`~1.8%` spell dmg per `10` Spell Piercing at 60 → massive `3.09 EP`!). |

### Wowsims Forever EP Weights (`ui/specs/shaman/enhancement/presets.ts`, Ref: `1 AP = 1.00`)

| Stat | Sim EP Weight | Why It Scales So Hard |
|---|---:|---|
| **MH Weapon DPS** | **14.44** | Directly scales white swings, `Stormstrike`, `Windfury Weapon` (2x), and `Windfury Totem` (1x). Slow speed (`3.6–3.7s`) wins! |
| **Hit Rating (to 8% cap)** | **7.70** | Unlocks both 8% Melee and 17% Spell Hit simultaneously. |
| **Expertise Rating (to 6.5% cap)** | **5.02** | Eliminates dodges on slow 2H swings & `Stormstrike`. |
| **Spell Piercing** | **3.09** | Amplifies `Fire Nova`, `Lightning Bolt`, `Earth Shock`, `Flame Shock` past 0 resistance. |
| **Crit Rating** | **2.91** | Unified melee + spell crit; drives `Flurry` and `Elemental Devastation` uptime. |
| **Haste Rating** | **2.52** | Faster 2H swings → more `Windfury` & `Maelstrom` procs. |
| **Intellect** | **2.21** | **Beats Strength!** `1 Int = 1.0 AP (Mental Dexterity) + 0.30 SP (Mental Quickness) + Spell Crit + 15 Mana`. |
| **Strength** | **2.20** | `1 Str = 2.0 AP` (scales with `Blessing of Kings`). |
| **Agility** | **1.54** | Melee crit + dodge + armor. |
| **Spell Damage (All)** | **1.38** | Scales `Lightning Bolt` (71.4% × 1.75 at 5 MW), `Earth Shock` (38.6%), `Flame Shock` (21.4% + 70% DoT), `Fire Nova` (14.3% × targets), `Magma Totem` (3.3% × 20 pulses × targets). |
| **Fire / Nature Spell Damage** | **0.69** each | Roughly 50/50 Fire vs. Nature spell split on single-target; Fire dominates on AoE/cleave! |
| **Armor Penetration / Spirit** | **0.39 / 0.28** | Minor secondary value (Spirit feeds `Improved Stormstrike` 50% in-combat regen). |

### Set Bonus Breakdown: T1 (`The Spiritcaller's Rage`) vs. T0.5 (`The Five Thunders`)

| Set | Pieces | Exact Forever Bonus & Live Meta Reality |
|---|---|---|
| **The Spiritcaller's Rage (T1 Enh, Set 2110)** | **2pc / 3pc / 4pc / 5pc** | **2pc `[sp=1300957]`:** `+1%` Melee & Casting Haste · **3pc `[sp=1301051]`:** `+10 yd` Air & Earth totem radius (massive QoL!) · **4pc `[sp=1301090 / 1335843]`:** `+24 AP` (`+60 AP` total vs Elementals!) · **5pc `[sp=1301709]`:** `-0.5s` Stormstrike CD (`8.0s → 7.5s`). **Full Phase 1 BiS goal (5pc T1).** |
| **The Five Thunders (T0.5 Reissue, Set 1679)** | **2pc / 3pc / 4pc / 6pc** | **2pc:** Resistances · **3pc:** MP5 · **4pc `[sp=450626]` → `The Furious Storm [sp=27775]`:** `1.0 PPM` on white swings AND mana-costing casts for **`+65 Spell Power for 10s`** (`18.4%–26.2%` uptime in live `#1` logs!) · **6pc:** Spell/melee damage. **Early Phase 1 Bridge:** ALL THREE `#1` logs (`Bandalar`, `Council`, `Wild King`) wear **4pc `Five Thunders` + 2pc/4pc `T1`** while farming 5pc T1 + chase off-pieces! |

### Phase 1 BiS & Pre-Raid Gear Highlights

| Slot | Phase 1 Raid BiS (Sim `defaults.siml` / Wowhead) | Pre-Raid BiS (`pre_raid.gear.siml`) | Notes |
|---|---|---|---|
| **2H Weapon** | **Wyr'raendor, the Rotcleaver `[item=278217]`** (Ancient of Decay: `198–298`, **3.7s**, 67.1 DPS, 29 Str, 24 Sta, 2.0 PPM Nature Chain proc `[sp=1306622]`, **3× vs Plants & Undead!**) | **The Unstoppable Force `[item=19323]`** (AV Exalted: `152–255`, 3.6s, 18 Str, 28 Crit) | Runner-up: **Abysswalker Greathammer `[item=280206]`** (Gharalis: 3.6s, 1.5 PPM Holy proc `[sp=1307940]`, **3× vs Undead & Demons** — beats Rotcleaver on pure Demon/Undead ST if non-Plant, used by `#1` Wild King!). Alt: *Worldspine Maul `[278427]`* (3.5s, 20 SP, 14 Crit), *Blackmaw Chopper `[278669]`* (3.3s, 15 Hit). |
| **Head** | **Thaloruun, Crown of the Wild King `[item=278488]`** (Wowhead chase: 28 Str, 20 Agi, 21 Crit, 10 Exp) / **Spiritcaller Crown `[item=280957]`** (Sim 5pc T1: 21 Str, 13 Int, 21 SP, 8 Exp) | **Black Dragonscale Helm `[item=252605]`** (LW: 38 Int, 21 Agi, 14 Crit) / *Face of The Five Thunders `[227021]`* | Use `Spiritcaller Crown` if running `Songwood Grasps` off-piece for 5pc T1; use `Thaloruun` if wearing all 5 other T1 pieces. |
| **Neck** | **Locket of Forbidden Love `[item=279498]`** (21 Crit, 10 Exp, 10 Agi) | **Nacreous Shell Necklace `[item=22403]`** / *Mark of Fordring `[15411]`* | Alt raid: *King's Covenant `[278495]`*, *Gorget of Remorse `[278475]`*. |
| **Shoulders** | **Spiritcaller Spaulders `[item=280956]`** (T1: 16 Str, 12 Int, 14 SP, 11 Exp) | **Spaulders of The Five Thunders `[item=227019]`** (T0.5) | Core T1 piece (11 Expertise!). |
| **Back** | **Astral Veil `[item=278539]`** (10 Int, 19 SP, 11 Hit) | **Arcanoweave Cloak `[item=272411]`** (Pix Xizzix vendor) | `Arcanoweave Cloak` is so strong that 3/3 `#1` logs still wear it! |
| **Chest** | **Spiritcaller Armor `[item=280955]`** (T1: 22 Str, 20 Int, 13 SP, 14 Crit) | **Chain of The Five Thunders `[item=227024]`** (T0.5) | Core T1 piece. |
| **Wrist** | **Destructive Bindings `[item=278948]`** (Sim BiS: 12 Str, 11 Agi, 11 Hit, 11 Haste) / *Vambraces of Echoing Stone `[279494]`* / *Kindred Bands `[278499]`* | **Bands of The Five Thunders `[item=227017]`** (T0.5) | Flex slot for Hit vs. SP/Crit tuning. |
| **Hands** | **Songwood Grasps `[item=278941]`** (Sim off-piece BiS: 12 Int, 19 SP, **19 Hit**, 10 Haste) / **Spiritcaller Grips `[item=280952]`** (T1: 16 Str, 12 Int, 14 SP, 10 Hit) | **Gauntlets of The Five Thunders `[item=227006]`** (T0.5) | `Songwood Grasps` gives nearly 2% Hit + 1% Haste in one slot. |
| **Waist** | **Moonsplitter Cord `[item=278308]`** (Anara: 24 Agi, 13 Int, 10 Hit, 14 Crit) | **Girdle of The Five Thunders `[item=227018]`** (T0.5) | Alt: *Warbelt of the Wildlord `[279497]`*. |
| **Legs** | **Spiritcaller Leggings `[item=280954]`** (T1: 20 Str, 17 Int, 13 SP, 14 Crit) | **Ironfeather Leggings `[item=252486]`** (LW: 18 Int, 38 SP, 14 Crit) | `Pristine Scorpid Leggings [252606]` also seen on `#1` Wild King. |
| **Feet** | **Spiritcaller Treads `[item=280953]`** (T1: 17 Str, 10 Int, 15 SP, 14 Crit) | **Treads of The Five Thunders `[item=227023]`** (T0.5) | Core T1 piece. |
| **Rings** | **Ring of Violet Diamonds `[item=278921]`** (11 Str, 10 Int, 19 SP, 10 Exp) + **Ring of Last Light `[item=278311]`** (Sim) or **Band of Fallen Ambition `[item=280212]`** (Wowhead) | **Don Julio's Band `[item=19325]`** + **Channeler's Ring `[item=272406]`** (Pix Xizzix) | *Ring of Feral Hunger `[279512]`* also strong. |
| **Relic (Totem)** | **Totem of the Maelstrom `[item=272432]`** (Pix Xizzix: `Lightning Bolt` triggers `Maelstrom Weapon` at 50% rate!) | **Totem of the Maelstrom `[item=272432]`** | **Swap:** **`Totem of The Undergrove [item=278440]`** vs. Undead (*Gharalis*, *Kathris*: Shocks cut `Stormstrike` CD by `-0.5s`!). Alt: *Totem of the Storm `[23199]`*, *Totem of Rage `[22395]`*, *Totem of Elders `[278963]`* (Fire Nova extends Flame Shock +1s / +3s vs Beasts). |

### Live Top-20 Trinket Adoption Table (`2026-12-30`)

> [!WARNING]
> **Guide vs. Sim vs. Live Trinket Reality:** Wowhead promotes `Prism of Duality [278304]` as co-BiS, and Wowsims `defaults.siml` defaults to `Darkmoon Card: Maelstrom [19289]` alongside `Heart of Wyrmthalak [22321]`. In **live Top-20 raids**, **`Heart of Wyrmthalak` + reworked `Blackhand's Breadth`** completely dominate (`79.6%/85.6%` and `56.9%/60.6%`), while `Prism of Duality` is worn in just **2.3%** of Hyjal Top-20 logs (`6/260`)!

| Trinket | Item ID | Forever Mechanic / Scaling | Hyjal 20m (`n=260`) | Barrow 10m (`n=180`) | Live Meta Verdict |
|---|---|---|---:|---:|---|
| **Heart of Wyrmthalak** | `[item=22321]` | **1.95 PPM** on melee/ranged hits (`Flame Lash [sp=27655]`, `140` base Fire dmg, **3× vs Orcs**; +13 Fire Res). | **207 (79.6%)** | **154 (85.6%)** | **Undisputed #1 universal trinket** across both raids (100% adoption on *Sylvestris* & *Elder Tangleclaw*!). |
| **Blackhand's Breadth** | `[item=13965]` | **Reworked On-Use `[sp=1318944]`:** Marks target for **+5% Crit (all attacks & spells) for 20s** (**+10% vs Orcs & Ogres!**). | **148 (56.9%)** | **109 (60.6%)** | **#1 co-trinket on `<2:30` fights.** Stacks cleanly with `Rage of the Farseer`. |
| **Darkmoon Card: Maelstrom** | `[item=19289]` | **1.0 PPM** on melee hits (`Lightning Strike [sp=23687]`, `200–300` Nature dmg, **bonus vs Aquatic**). | **59 (22.7%)** | **56 (31.1%)** | **#1 co-trinket on sustained/cleave fights** (*Council*, *Nythus*, *Sylvestris*, *Well of Sorrow*, *Umbrinoth*). |
| **Seal of the Dawn** | `[item=13209]` | **+78 AP vs Undead** (`mobType=Undead`). | **15 (5.8%)** | 0 (0.0%) | **BiS swap on Hyjal Undead bosses:** **8/20** on *Gharalis* (`#1`!) & **7/20** on *Kathris* (`#1`!). |
| **Cleansed Vilebranch Icon** | `[item=270276]` | +8 SP, +7 Crit + **+16 SP in Forest/Grassland** (`areaType=1`, active in Hyjal!). | **13 (5.0%)** | 2 (1.1%) | Strong budget/area-bonus stat stick in Hyjal (24 SP + 0.5% Crit). |
| **Rune of the Dawn** | `[item=19812]` | **+46 SP vs Undead** (`mobType=Undead`). | **11 (4.2%)** | 0 (0.0%) | **BiS spell swap on Undead:** **5/20** on *Gharalis* & **6/20** on *Kathris*. |
| **Highborne Research Tablet** | `[item=260205]` | **2.95 PPM** on melee & spell hits (`69–81` Arcane dmg, **2× vs Naga & Satyrs**). | **9 (3.5%)** | **9 (5.0%)** | **Sim sleeper (`1156.8 DPS` in `TestEnhancement`!)** — shines on Demon/Satyr/caster-heavy fights (`3/20` on *Sonya*). |
| **Chained Essence of Eranikus** | `[item=10455]` | **On-Use AoE Poison Cloud `[sp=1300240]`:** `140` Nature dmg every 2s for 20s to all nearby enemies (**2× vs Trolls**). | **8 (3.1%)** | **5 (2.8%)** | **AoE parse weapon!** `4/20` on *Council of Thorns*, `3/20` on *Bandalar*, and **`#1` on *Umbrinoth*** (`3/20`). |
| **Gnomish Battle Chicken** | `[item=10725]` | Summons Battle Chicken (`Battle Squawk` +5% party melee haste!). | **7 (2.7%)** | **7 (3.9%)** | **Highest Phase 1 sim trinket (`1166.0 DPS`)** + party haste buff; used by **`#1` *Old Gloomlurker*** & **`#1` *Del'lynar***! |
| **Hand of Justice** | `[item=11815]` | +12 AP; **1% melee extra-attack proc** (**3% vs Dwarves**). | **7 (2.7%)** | **5 (2.8%)** | Competitive (`1146.2 DPS` sim); worn by **`#1` *Amethrax*** (`3/20`). |
| **Rune of the Guard Captain** | `[item=19120]` | +14 AP, +7 Hit + **+28 AP in Forest/Grassland** (Hyjal!). | **7 (2.7%)** | 2 (1.1%) | Hit-bridge trinket in Hyjal (42 AP + 0.7% Hit). |
| **Prism of Duality** | `[item=278304]` | +12 Hit (1.2%); **2.65 PPM** on harmful spellcasts (`123–185` Nature/Arcane, **3× vs Elves**). | **6 (2.3%)** | 1 (0.6%) | Rare drop (*Anara Chillwind*); simmed `1140.4 DPS` (virtually tied with `Blackhand's Breadth` `1140.6` on non-Elves; surges vs Elves!). |
| **Adaptive Combat Assistant** | `[item=272437]` | **+11 Expertise** (1.1%) + On-Use Absorb `[sp=1291097]`. | **5 (1.9%)** | 2 (1.1%) | Worn by **`#1` *Sylvestris and Stormwraith*** (`Tini Tin`) to cap Expertise while surviving raid AoE! |
| **Wild God's Favor** | `[item=278487]` | +20 Nature Res + Beast/Elemental versus bonus. | 0 (0.0%) | **3 (1.7%)** | Niche swap on *Chillhowl* (`3/20` in Barrow Deeps). |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Verified Against `db.json` & `#1` Logs)

| Slot | BiS Enchant | Enchant ID / Spell ID | Live `#1` Notes & Alternatives |
|---|---|---|---|
| **2H Weapon** | **Enchant 2H Weapon - Spellblasting (`+65 SP`)** | `effId=7662` / `[sp=1219580]` | **Sim BiS (`+3.1 DPS` over Crusader on ST, larger lead on AoE/cleave!)** — mandatory on `Rotcleaver` & AoE fights (`#1` Bandalar). **Alt:** `Enchant Weapon - Crusader` (`effId=1900`, `Holy Strength [sp=20007]` +100 Str for 15s, ~51–60% uptime — used by `#1` Wild King & `#1` Council). |
| **Head** | **Arcanum of Rapidity (`+1% Haste`)** | `effId=2543` / `[sp=22841]` (`[item=18329]`) | Universal BiS on Head (`3/3` `#1` logs). |
| **Legs** | **Arcanum of Rapidity (`+1% Haste`)** | `effId=2543` / `[sp=22841]` (`[item=18329]`) | Universal BiS on Legs. |
| **Necklace** | **Enchant Necklace - Strength (`+5 Str`)** or **Spell Power (`+6 SP`)** | `effId=856` (`[sp=13372]`) / `effId=8218` (`[sp=1249057]`) | Effectively tied (`+5 Str` = 11.0 EP vs `+6 SP` = 8.3 EP ST / higher on AoE). `#1` Bandalar ran `+6 SP`; `#1` Wild King & Sim ran `+5 Str`. |
| **Shoulders** | **Nature Mantle of the Dawn (`+5 Nature Res`)** (or ZG/Phase-2 enchants later) | `effId=2486` (`[item=18172]`) | No DPS shoulder enchant in Phase 1; use Resist mantle if helpful. |
| **Cloak** | **Enchant Cloak - Agility (`+5 Agi`)** | `effId=7667` / `[sp=1219587]` | Universal BiS (`3/3` `#1` logs). |
| **Chest** | **Enchant Chest - Greater Stats (`+4 All Stats`)** | `effId=1891` / `[sp=19988]` | Universal BiS (`+4 Str/Agi/Int/Sta/Spi`). Budget: `+3 All Stats` (`effId=928`). |
| **Bracers** | **Enchant Bracer - Greater Spellpower (`+16 SP`)** | `effId=7665` / `[sp=1220624]` | **Sim BiS** (`22.1 EP` ST, massive on AoE; `#1` Bandalar). **Alt:** `Superior Strength (+9 Str)` (`effId=1885`, `19.8 EP` — `#1` Council & `#1` Wild King). |
| **Hands** | **Enchant Gloves - Superior Strength (`+15 Str`)** or **Minor Haste (`+1% Haste`)** | `effId=2563` (`[sp=23793]`) / `effId=931` (`[sp=13928]`) | **Sim BiS is `+15 Str` (`33.0 EP`)** vs. `+1% Haste` (`25.2 EP`), yet **all 3 `#1` logs ran `Minor Haste (+1%)`** (cheaper / higher proc throughput on Windfury & Maelstrom!). Both are strong; `+15 Str` wins in sim. |
| **Boots** | **Enchant Boots - Speed (`+8% Run Speed`)** | `effId=8737` / `[sp=1328947]` | **Sim BiS** (beats `+7 Agi` `effId=1887` on any fight with movement; `#1` Bandalar ran Speed, `#1` Wild King/Council ran `+7 Agi`). |

### Temporary Weapon Imbue: `Elemental Sharpening Stone` vs. Post-Nerf `Shadow Oil`

> [!CAUTION]
> **NEVER Use Post-Nerf `Shadow Oil [item=3824]`!** On Classic+ Forever, `Shadow Oil`'s `Shadow Bolt [sp=350026]` carries a **10-second ICD** (`EV-0016` verified in `spell_overrides.go`). Even in a 267.7s `#1` *Council of Thorns* parse, `Shadow Oil` procced only **13 times for 4,853 total damage (18.1 DPS, 0.69%)**.
> Instead, **ALWAYS pair `Windfury Weapon [sp=16362]` + `Elemental Sharpening Stone [item=18262]` (`sp=22755`, `+2% Weapon Crit`)**! On Forever, Shaman weapon imbues sit in a separate slot from temporary stones/oils, and `Elemental Sharpening Stone` fits **all 2H weapon types** (maces and axes alike). That `+2%` crit feeds `Flurry`, `Windfury`, and `Stormstrike` all raid long!

### Full Forever Raid Consumables Stack (Cross-Checked Against `#1` Logs)

On Forever, Enhancement double-dips **BOTH melee and caster consumables** — and Flasks stack with Elixirs! Cross-check [Consumables & Enchants](../mechanics/consumables-and-enchants.md):

| Category | Mandatory BiS Item(s) | Exact Buff Spell ID (`sp=`) | Verification & Usage Notes |
|---|---|---|---|
| **Flask** | **Flask of Supreme Power `[item=13512]`** | **`Supreme Power [sp=17628]`** | **3/3 `#1` logs (100% uptime).** Never use `Flask of the Titans` or `Distilled Wisdom` for DPS! |
| **Spell Elixirs** | **Greater Arcane Elixir `[item=13454]`** + **Elixir of Nature Power `[item=250343]`** (+40 Nature SP) + **Elixir of Fire Power `[item=6373]`** (+10 Fire SP) | **`[sp=17539]`**, **`[sp=1250972]`**, **`[sp=7844]`** | **All three stack together!** Verified on `#1` Bandalar & `#1` Wild King (`Elixir of Nature Power` + `Fire Power` + `Greater Arcane` simultaneously at 100%). |
| **Melee Elixirs & AP** | **Elixir of the Mongoose `[item=13452]`** + **Juju Power `[item=12451]`** (or *Elixir of Greater Strength `[9206]`*) + **Winterfall Firewater `[item=12820]`** (or *Distilled Firewater `[246948]`* / *Juju Might `[12460]`*) + **R.O.I.D.S. `[item=8410]`** | **`[sp=17538]`**, **`[sp=16323]`** / **`[sp=11405]`**, **`[sp=17038]`** | Verified on `#1` Bandalar, `#1` Council, and `#1` Wild King! |
| **Survival / Mana Elixirs** | **Elixir of the Phalanx `[item=250329]`** (+400 HP, +500 Armor) or *Elixir of Greater Fortitude* + **Greater Mageblood Elixir `[item=250341]`** (+20 MP5) | **`[sp=1250920]`**, **`[sp=1250931]`**, **`[sp=1250948]`** | Mandatory on 3+ min fights (`Council`, `Wild King`, `Sonya`, `Umbrinoth`). |
| **Stat Food** | **+1% Crit Food** (*Grilled Squid `[13928]`* / *Hot Smoked Bass `[13929]`*) **OR** **+20 Intellect Food** (*Bat Hachee `[250067]`* / *Soaring Pamplona `[250066]`*) | **`Well Fed [sp=1249523]`** (+1% Crit) / **`Well Fed [sp=1248421]`** / **`[sp=1248400]`** (+Int) | **Verify by exact `sp=` ID — NEVER mistake `Well Fed XP Boost [sp=1243969]` for stat food!** Bandalar `#1` & Council `#1` ran `+1% Crit [sp=1249523]`; Wild King `#1` & Sim ran `+Int`. |
| **Mandatory Proc Food** | **Dragonbreath Chili `[item=12217]`** | Aura `[sp=15852]` / Dmg `[sp=15851]` | **Stacks with Well Fed!** 5% on melee hit (10s ICD), 10-yd frontal Fire cone (`65` base). Dealt **67,472 dmg (9.53% of total, 252.1 DPS!)** on `#1` *Council of Thorns*! |
| **Combat Potions** | **Major Spellblasting Potion `[item=250937]`** (+47 SP, 30s) **OR** **Major Mana Potion `[item=13444]`** | **`[sp=1251932]`** / `Restore Mana [sp=17531]` | Use **`Major Spellblasting Potion`** on `<2:15` kills (`#1` Bandalar!); swap to **`Major Mana Potion`** on `>2:30` fights (`#1` Wild King & `#1` Council). |
| **Conjured / Runes** | **Demonic Rune `[item=12662]`** / **Dark Rune `[item=20520]`** | `[sp=16666]` / `[sp=27869]` | **3/3 `#1` logs popped 1–2 Runes** on separate CD from potions! |
| **Explosives (Engi)** | **SAF-T Clever Dynamite `[item=260814]`** / **Goblin Sapper Charge** | `[sp=1269282]` | `3,134 dmg` (`1.64%`, 19.5 DPS) from a single throw on `#1` *Wild King* adds! Weave right after a swing lands. |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (20-Man, Zone `3002`) — All 13 Bosses (`2026-12-30`)

| # | Boss (ID) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents (`Top 2`) | Top Trinkets (`n/20`) | Fight-Specific Tips, Cheese & Swaps |
|---:|---|---:|---:|---:|---|---|---|
| 1 | **Bandalar, Summit Guardian** (`3337`) | **1,611.5** | 1,503.2 | `2:00` | `17/32/2` (9), `17/33/1` (5); `#1`: `18/31/2` | Wyrmthalak (16), Blackhand's (11), DMC:M (4), Eranikus (3) | **Premier Fire Nova cleave parse!** Keep `Magma Totem` centered on boss + adds; use `Totemic Call` on knockbacks/repositioning; pop `Major Spellblasting Potion` + `Chained Essence of Eranikus` on add waves. |
| 2 | **Ancient of Decay** (`3344`) | **1,319.7** | 1,202.9 | `1:13` | `17/33/1` (9), `17/32/2` (6) | Wyrmthalak (17), Blackhand's (13), DMC:M (7) | **Fast 73s burn.** Pop `Rage of the Farseer` + `Blackhand's Breadth` + `Major Spellblasting Potion` at `0:00`. `Rotcleaver [278217]` (drops here!) deals **3× proc dmg** vs Plants! |
| 3 | **Time-Lost Battalion** (`3339`) | **1,059.2** | 992.7 | `2:30` | `17/33/1` (9), `17/34/0` (5) | Wyrmthalak (15), Blackhand's (13), DMC:M (5) | Multi-phase/wave encounter — use `Totemic Call` when shifting targets and `Improved Ghost Wolf` for zero-downtime transitions; `Flame Shock` multi-DoT active targets. |
| 4 | **Sylvestris and Stormwraith** (`3340`) | **1,190.9** | 1,133.3 | `2:27` | `17/33/1` (6), `17/32/2` (6), `17/34/0` (4) | **Wyrmthalak (20/20!)**, DMC:M (8), Blackhand's (8) | **2-target council cleave.** Dual-`Flame Shock` + 6s `Fire Nova` + `Magma Totem` on both targets; `#1` (`Tini Tin`) wore `Adaptive Combat Assistant [272437]` for Expertise + defensive absorb during storm damage. |
| 5 | **Priestess of the Eclipse** (`3341`) | **1,197.5** | 1,146.5 | `1:23` | `17/33/1` (10), `17/32/2` (5); `#1`: `17/31/3` | Wyrmthalak (17), Blackhand's (15), DMC:M (2) | **Short 83s burst.** Full CDs + `Major Spellblasting Potion` on pull; interrupt duty with `Earth Shock` aligns seamlessly with shock CD (`5.4s`) without losing DPS. |
| 6 | **The Restoration of Ala'ro** (`3342`) | **1,061.0** | 1,004.0 | `2:54` | `17/33/1` (9), `17/32/2` (4) | Wyrmthalak (17), Blackhand's (13), DMC:M (5) | Sustained `~3:00` fight — `Darkmoon Card: Maelstrom` took `#1` (`Dax Xa`). Use `Improved Ghost Wolf` + `Totemic Call` for movement; plan `Major Mana Potion` + `Rune` so you never OOM before the 2nd `Rage of the Farseer` window. |
| 7 | **Tracker Stillwind** (`3343`) | **1,096.4** | 1,043.4 | `2:04` | `17/32/2` (8), `17/34/0` (5); `#1`: `17/31/3` | Wyrmthalak (18), Blackhand's (12), DMC:M (4), Prism (2) | `Prism of Duality [278304]` gains **3× Elf multiplier** if Elf target! Watch trap/movement positioning so `Magma Totem` stays within 8 yds. |
| 8 | **Old Gloomlurker** (`3338`) | **1,536.8** | 1,344.7 | `1:44` | `17/32/2` (7), `17/33/1` (6); `#1`: `17/34/0` | Wyrmthalak (15), Blackhand's (12), DMC:M (6), **Battle Chicken (2, `#1`!)** | **High-DPS Beast/cleave burst!** Dwarf (`Big Game Hunter`) + Troll (`Beast Slaying`) gain **+5% racial dmg**; `#1` (`Kasler`) squawked **`Gnomish Battle Chicken [10725]`** for party melee haste! |
| 9 | **Gharalis the Abyssal** (`3345`) | **1,026.8** | 995.9 | `2:17` | `17/33/1` (7), `17/31/3` (6) | Blackhand's (13), Wyrmthalak (9), **Seal of the Dawn (8, `#1`!)**, **Rune of the Dawn (5)** | **UNDEAD BOSS SWAP!** Equip **`Seal of the Dawn [13209]`** (`#1`!) or **`Rune of the Dawn [19812]`** + **`Totem of The Undergrove [278440]`** (`-0.5s` SS CD per shock!) + `Rotcleaver`/`Abysswalker` (**3× proc vs Undead!**). |
| 10 | **Kathris the Haunted** (`3346`) | **1,109.8** | 1,054.0 | `1:51` | `17/33/1` (9), `17/31/3` (5); `#1`: `17/32/2` | Wyrmthalak (15), Blackhand's (8), **Seal of the Dawn (7, `#1`!)**, **Rune of the Dawn (6)** | **UNDEAD BOSS SWAP!** Same Undead kit as Gharalis: `Seal of the Dawn` / `Rune of the Dawn` + `Totem of The Undergrove` + `Rotcleaver`/`Abysswalker` (**3× Undead proc!**). |
| 11 | **Council of Thorns** (`3347`) | **2,644.1** | 1,920.2 | `4:23` | **`17/34/0` (8, `#1`!)**, `17/32/2` (6), `17/33/1` (6) | Wyrmthalak (12), DMC:M (5, `#1`), Blackhand's (5), **Eranikus (4)**, Royal Seal (3) | **Ultimate Enhancement AoE showcase (`2,644 DPS`)!** Run **`2/2 Improved Stormstrike`** (`96.6%` regen uptime!), **`Dragonbreath Chili`** (`252 DPS` under `Emerald Weakness [sp=1289126]`!), **`Chained Essence of Eranikus`**, drop `Poison Cleansing Totem [sp=8166]` when needed, `Purge [sp=8012]`, and spam `Fire Nova` + `Magma Totem` on CD! |
| 12 | **Nythus the Dreambound** (`3348`) | **1,471.7** | 1,399.9 | `2:50` | `17/33/1` (7), `17/31/3` (6), `17/32/2` (5) | Wyrmthalak (18), Blackhand's (12), DMC:M (4, `#1`) | Heavy cleave/amp phases; keep `Magma Totem` & `Fire Nova` rolling on adds + boss, use `Demonic Rune` + `Major Mana Potion` to sustain `Fire Nova` spam for the full 2:50. |
| 13 | **The Wild King** (`3349`) | **1,187.1** | 1,114.6 | `3:18` | `17/32/2` (9), `17/31/3` (6, `#1`), `17/34/0` (3) | Wyrmthalak (18), Blackhand's (13), DMC:M (5) | **End-boss marathon (3:18).** Fire `Rage of the Farseer` at `0:00` to fit a **2nd cast at `3:00`**! Drop `Grounding Totem [sp=8177]` for targeted casts (`2` casts on `#1`), throw `SAF-T Clever Dynamite` on add clusters (`3.1k dmg`), and leverage Beast racials (Dwarf/Troll +5%). |

### The Barrow Deeps (10-Man, Zone `3003`) — All 9 Bosses (`2026-12-30`)

| # | Boss (ID) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents (`Top 2`) | Top Trinkets (`n/20`) | Fight-Specific Tips, Cheese & Swaps |
|---:|---|---:|---:|---:|---|---|---|
| 1 | **Well of Sorrow** (`3483`) | **1,589.8** | 1,472.5 | `1:50` | `17/32/2` (8, `#1`), `17/33/1` (7) | Wyrmthalak (16), Blackhand's (13), DMC:M (9) | **Heavy add cleave.** Center `Magma Totem` in the add stack, spam 6s `Fire Nova` + `Dragonbreath Chili` + `SAF-T Clever Dynamite`; `Major Spellblasting Potion` on pull. |
| 2 | **Khalith the Dreadspinner** (`3489`) | **1,234.0** | 1,116.9 | `2:02` | `17/32/2` (8, `#1`), `17/31/3` (4), `17/33/1` (4), `17/34/0` (4) | Wyrmthalak (18), Blackhand's (12), DMC:M (5, `#1`) | Keep `Poison Cleansing Totem` ready if assigned; cleave spiderlings with `Magma Totem` + `Fire Nova` without dropping boss `Flame Shock` / `Stormstrike`. |
| 3 | **Amethrax** (`3484`) | **1,071.4** | 1,030.8 | `1:50` | `17/33/1` (9), `17/32/2` (8); `#1`: `17/34/0` | Blackhand's (15), Wyrmthalak (15), DMC:M (5), **HoJ (3, `#1`!)** | Pure ST/low-add burn (`1:50`). `Hand of Justice [11815]` + `Blackhand's Breadth` took `#1` (`Bricked Amex`). Watch positioning and refresh `Windfury Totem` before pull so melee group stays covered. |
| 4 | **Elder Tangleclaw** (`3486`) | **1,699.9** | 1,434.2 | `1:37` | `17/32/2` (9, `#1`), `17/33/1` (6) | **Wyrmthalak (20/20!)**, Blackhand's (9), DMC:M (5, `#1`), Eranikus (2) | **Highest Barrow DPS parse (`1,700 DPS`)!** Aggressive add/cleave uptime — `Dragonbreath Chili`, `Chained Essence of Eranikus`, `Magma Totem` + 6s `Fire Nova`, plus `Flame Shock` multi-DoT. |
| 5 | **Chillhowl** (`3491`) | **1,310.8** | 1,107.2 | `1:22` | `17/33/1` (9, `#1`), `17/31/3` (5) | Blackhand's (16), Wyrmthalak (16), DMC:M (3), **Wild God's Favor (3)**, Chicken (2) | **82s burst!** Beast racials (+5% Dwarf/Troll) & `Battle Chicken` shine; keep `Frost Resistance Totem` only if healers demand it (note: shares Fire slot and **kills your `Magma Totem` + `Fire Nova` DPS** — assign to Resto/Ele if possible!). |
| 6 | **Torment of the Sayaad** (`3485`) | **1,180.8** | 1,088.5 | `1:31` | `17/31/3` (7, `#1`), `17/32/2` (6), `17/33/1` (5) | Wyrmthalak (16), Blackhand's (11), DMC:M (7), Battle Chicken (2), Highborne (2) | **Demon/Charm check!** Drop **`Tremor Totem [sp=8143]`** (shares Earth slot) immediately if fear/charm mechanics threaten your melee group; `Abysswalker Greathammer` gets **3× Demon proc** here! |
| 7 | **Del'lynar Songwood** (`3487`) | **893.6** | 793.3 | `2:07` | `17/32/2` (9, `#1`), `17/33/1` (6) | Wyrmthalak (18), Blackhand's (11), DMC:M (8), **Battle Chicken (2, `#1`!)** | Movement/downtime-heavy encounter (`~793` median). Use `Improved Ghost Wolf` + `Totemic Call` for uptime; `#1` (`Kaname Chidorie`) ran `Gnomish Battle Chicken`. |
| 8 | **Sonya Darkhallow** (`3490`) | **812.6** | 759.9 | `4:16` | `17/34/0` (6), `17/32/2` (5, `#1`), `17/31/3` (5) | Wyrmthalak (17), Blackhand's (14), DMC:M (6), Highborne (3) | **Long 4:16 mana-test fight.** Fit **2× `Rage of the Farseer`** (`0:00` & `3:00`), drink `Major Mana Potion` + `Demonic/Dark Rune` early on CD, and favor `2/2 Imp. Stormstrike` (`17/34/0` most popular!). |
| 9 | **Umbrinoth** (`3488`) | **1,523.1** | 1,310.1 | `7:49` | `17/32/2` (9, `#1`), `17/34/0` (4), `17/31/3` (3) | Wyrmthalak (18), Blackhand's (8), DMC:M (8), **Eranikus (3, `#1`!)** | **7:49 epic Demon/add endurance boss!** Fit **3× `Rage of the Farseer`** (`0:00`, `3:00`, `6:00`), equip **`Chained Essence of Eranikus`** (`#1`!) + `Abysswalker Greathammer` (**3× Demon proc**!) + `Dragonbreath Chili`, and chain `Major Mana Potions` + `Runes` strictly on 2m CDs! |

### `#1` Live Deep-Dive Ability & CPM Reference (`2026-12-30`)

| Benchmark Parse | Dur / DPS | Total CPM | Top 5 Damage Sources (%) | Key Rotation & Buff Benchmarks |
|---|---|---:|---|---|
| **Bandalar `#1`** (`Maze Maze`, `18/31/2`, i64) | `108.9s` / **1,611.5** | **39.1** | `Fire Nova` **23.9%** · `Magma Totem` **16.1%** · `WF Weapon` **13.0%** · `Melee` **12.8%** · `Earth Shock` **8.9%** · `LB` **8.6%** | `Fire Nova` 8.3 CPM · `ES` 7.2 CPM · `SS` 6.6 CPM · `LB` 5.0 CPM (`9` casts / `8` MW Ready) · `Flame Shock` **88.4%** up · `Flurry` **81.1%** · `Ele Devastation` **54.1%** · `T0.5 4pc` **18.4%** |
| **Council `#1`** (`Crosis Purger`, `17/34/0`, i62) | `267.7s` / **2,644.1** | **33.8** | `Fire Nova` **37.6%** · `Magma Totem` **28.5%** · **`Dragonbreath Chili` 9.5%** · `Melee` **5.7%** · `WF Weapon` **4.7%** | `Fire Nova` 7.6 CPM (`34` casts, 648 hits!) · `SS` 6.9 CPM · `FS` 3.6 CPM (**89.6%** up) · `ES` 3.6 CPM · `LB` 3.4 CPM · `Imp SS` **96.6%** up · `T0.5 4pc` **26.2%** |
| **Wild King `#1`** (`Kübi Scott`, `17/31/3`, i64) | `160.8s` / **1,187.1** | **37.3** | `Melee` **20.2%** · `WF Weapon` **17.5%** · `LB` **10.4%** · `ES` **10.2%** · `WF Totem` **8.7%** · `Fire Nova` **8.2%** · `SS` **7.5%** · `Magma` **6.6%** | `Fire Nova` 7.8 CPM · `ES` 7.1 CPM · `SS` 7.1 CPM · `LB` 4.1 CPM (`11/11` MW Ready!) · `FS` **87.6%** up · `Flurry` **85.1%** · `Crusader` **51.0%** · `T0.5 4pc` **18.7%** |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

When auditing an Enhancement Shaman combat log, inspect these **11 high-signal failure modes** first:

1. **Missing `Elemental Sharpening Stone` or Running Post-Nerf `Shadow Oil`:** Inspect weapon temp enchant + damage table. If `Shadow Bolt [sp=350026]` appears (10s ICD nerf → `<20 DPS`) OR weapon lacks `Critical +2%` (`Elemental Sharpening Stone [18262]`), flag immediately! Also verify **`Windfury Weapon [sp=439440]`** is present alongside **`Windfury Totem [sp=10610]`** — missing either costs `100–210 DPS`!
2. **Dropping `Searing Totem [sp=10438]` Instead of `Magma Totem [sp=10587]` (or Low Magma Uptime):** With `2/2 Trial by Fire`, `Magma Totem` lasts 40s and beats `Searing Totem` on pure ST AND cleave. Flag any melee-range boss fight with `Searing Totem` casts, `Magma Totem` casts `< (fight_sec / 45)`, or Fire Nova casts failing due to no active Fire totem.
3. **Under-Casting `Fire Nova [sp=408345]` (`< 6.5–8.0 CPM`):** With a 6.0s CD, top logs hit **`7.6–8.3 CPM`**. On multi-target/cleave bosses (*Bandalar*, *Sylvestris*, *Council*, *Well of Sorrow*, *Elder Tangleclaw*, *Umbrinoth*), lazy Fire Nova usage leaves `200–600+ DPS` on the table!
4. **Maelstrom Weapon Overcapping or Hardcasting `Lightning Bolt`:** Compare `Maelstrom Ready! [sp=408501]` uptime/count vs. `Lightning Bolt [sp=15208]` casts! If `Maelstrom Ready!` uptime exceeds `~18–22%` on ST (sitting at 5 stacks too long) or `LB casts` vastly exceed `Maelstrom Ready!` count (hardcasting at `<5` stacks and resetting the 3.6–3.7s 2H swing timer), flag with exact `0.01s` cast timestamps!
5. **Low `Stormstrike [sp=17364]` CPM (`< 6.2 CPM`):** On an 8.0s CD (7.5s with 5pc T1), `#1` logs hit **`6.6–7.1 CPM`**. Drifting Stormstrike starves `Maelstrom Weapon`, `Windfury`, `Improved Stormstrike` mana regen, and the `+20%` Nature debuff.
6. **Dropped or Clipped `Flame Shock [sp=10448]`:** Target **`>= 85%` uptime** (top logs: `87.6%–89.6%`) with **zero clipped final ticks** (`21s` duration with `3/3 Call of Flame`). **Do NOT falsely flag `Flame Shock R5 [sp=10448]` or `Strength of Earth R4 [sp=10442]` as downranks** — `29228` and `25361` are AQ20 books unavailable in Phase 1!
7. **Missing Melee Hit Cap (`> 0%` Miss on `Stormstrike [sp=17364]` / `Windfury Weapon [sp=439440]` / `Lightning Bolt [sp=15208]`):** If a Shaman misses specials or spells on a Level 63 boss, check gear Hit + Dwarf racial + `Tidal Focus [sp=16179]` ranks! Any Shaman below `8%` unified hit MUST move 1–3 flex points into `Tidal Focus` immediately.
8. **Slacking on `Windfury Totem [sp=10614]` / `Strength of Earth` Party Uptime or Failing to `Totemic Call [sp=437009]`:** Check melee party members' `Windfury Totem` uptime and inspect `0.01s` timestamps after boss repositions. Re-dropping 4 separate totems mid-fight instead of using `Totemic Call` wastes 3 full GCDs (`4.5s`) and massive mana; failing to `Totemic Recall [sp=36936]` after trash pulls risks extra pack pulls and skips free 25% mana refunds.
9. **Holding `Rage of the Farseer [sp=425336]` Past `0:05` on `3:05+` Fights (or Desyncing `Blackhand's Breadth [sp=1318944]`):** Missing a 2nd `Rage of the Farseer` on *The Wild King* (`3:18`), *Council* (`4:23`), *Sonya* (`4:16`), or a 3rd cast on *Umbrinoth* (`7:49`) is a massive self-inflicted DPS loss. Check that `Blackhand's Breadth` (20s) overlaps `Rage of the Farseer` (25s).
10. **Half-Baked Hybrid Consumables (Skipping Spell OR Melee Stack / Missing `Dragonbreath Chili`):** Verify exact buff spell IDs: **`Supreme Power [sp=17628]`** (NOT Titans/Wisdom!), **`Greater Arcane Elixir [sp=17539]`**, **`Elixir of Nature Power [sp=1250972]`**, **`Fire Power [sp=7844]`**, **`Mongoose [sp=17538]`**, **`Juju Power [sp=16323]`**, **`Winterfall Firewater [sp=17038]`**, **`Well Fed [sp=1249523]`/`[sp=1248421]`** (NOT just `Well Fed XP Boost [sp=1243969]`!), AND **`Dragonbreath Chili [sp=15851]`** on every cleave/AoE boss!
11. **Wrong Undead / Gear Swaps or `Rockbiter` Threat Sabotage:** On *Gharalis* (`3345`) and *Kathris* (`3346`), check whether the Shaman swapped in `Seal of the Dawn [13209]` / `Rune of the Dawn [19812]` and `Totem of The Undergrove [278440]`. If an Enhancement Shaman ever pulls aggro, check immediately for accidental `Rockbiter Weapon [sp=16316]` (flips `Spirit Weapons` from `-30%` to `+30%` threat!) or missing `Spirit Weapons [sp=16268]`.
