# Fire Mage — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 Meta Snapshot:** `2026-12-30` (`Hyjal Summit 20m` `n=260` + `The Barrow Deeps 10m` `n=180` + `3` `#1` Deep-Dives)
> **Linked APLs:** [`deepFire.apl.json`](../apls/mage/dps/deepFire.apl.json) · [`ffb.apl.json`](../apls/mage/dps/ffb.apl.json) · [`arcaneFireFill.apl.json`](../apls/mage/dps/arcaneFireFill.apl.json) *(Arcane/Fire hybrid reference)*
> **Sibling Mage Specs:** [Arcane Mage](./mage-arcane.md) · [Frost Mage](./mage-frost.md)
> **Related Wiki Pages:** [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) · [Hyjal Summit Boss Brain](../bosses/hyjal-summit.md) · [The Barrow Deeps Boss Brain](../bosses/barrow-deeps.md) · [2026-12-30 Weekly Meta](../meta/2026-12-30-weekly-meta.md)

---

## Guide vs. Sim vs. Live Top-20: Critical Discrepancies at a Glance

Before auditing any Fire Mage combat log, account for these **8 verified divergences** between the Wowhead Patch 1.60.1 guide, `wowsims/forever` (`3fd7059`), and live `2026-12-30` Top-20 logs:

| Topic | Wowhead Guide (`1.60.1`) | Wowsims Forever (`3fd7059`) | Live Top-20 & `#1` Reality (`2026-12-30`) | Audit Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Dominant Talent Split (`17/31/3` vs `16/32/3` vs `15/33/3`)** | Lists `16/32/3` Fireball as "Standard" and `17/31/3` Scorch as an optional lower-DPS variant. | Defaults to `16/32/3` Fireball (`5/5 Accelerant`, `0/1 Blast Wave`); offers `17/31/3` Skyborne (`4/5 Accelerant`). | **`17/31/3` Scorch Deep Fire** (`0/5 Accelerant`, `3/3 Burning Soul`, `1/1 Blast Wave`, `2/3 Arcane Meditation`) dominates live Top-20: **`205/260 (78.8%)`** Hyjal & **`131/180 (72.8%)`** Barrow! `16/32/3` is only `35/260 (13.5%)` / `34/180 (18.9%)`. Meanwhile **`15/33/3`** (`5/5 Accelerant`, `1/1 Blast Wave`, `0/3 Arcane Meditation`, only `21/440 = 4.8%`) won **5 World `#1` parses** (Priestess, Ala'ro, Wild King, Amethrax, Umbrinoth)! | **Do NOT flag `17/31/3` Scorch (0 Fireballs) as wrong** — it is the #1 live meta build (`76.4%` combined). Flag `15/33/3` only if the player OOMs without `Innervate`. |
| **Frostfire Bolt (`0/29/22` FFB) Viability** | Claims FFB "can be... even the meta specialization." | `TestFFB` sims **`917.6` DPS** vs. `TestFire` **`980.6–988.4` DPS** (**`-63` to `-71` DPS / `-6.4%`** behind Deep Fire!). | **Virtually extinct in live Top-20: `1/260 (0.4%)` Hyjal, `1/180 (0.6%)` Barrow (`2/440 = 0.45%` combined)!** | FFB is strictly inferior in Patch 1.60.1: it loses `Arcane Subtlety` (`15` Piercing), `Arcane Blast` (`+12%` Int SP), `Missile Barrage`, `Combustion`, and 1 stack of `Fire Power` (`-3%`). |
| **Personal `Ignite` Rolling** | States "you can no longer continuously 'roll' the Ignite." | `talents_fire.go` proves personal `Ignite [sp=412538 / WCL 412545]` **DOES roll**: `totalDamage = dot.OutstandingDmg() + result.Damage * 0.40`, restarting the `4s` DoT with zero munching! | Verified across all `#1` logs (`Ignite [sp=412545]` = `8.1%–8.2%` of ST damage). | Multi-mage raid Ignite sharing is gone, but **personal Ignite rolling is intact** — chaining crits (`Combustion` + `Fire Blast` + `Pyroblast`) never munches ticks. |
| **Phase 1 Max Ranks (`Fireball` & `Arcane Missiles`)** | Abilities page lists `Fireball R12 [sp=25306]` & `Arcane Missiles R8 [sp=25345]`. | `fireball.go` & `arcane_missiles.go` mark R12/R8 as **AQ20 Book Ranks**; `deepFire.apl.json` uses trainer ranks **`Fireball R11 [sp=10151]`** & **`Arcane Missiles R7 [sp=10212]`** (missile `[sp=10274]`). | **100% of live `#1` logs cast `Fireball R11 [sp=10151]` and `Arcane Missiles R7 [sp=10274]`.** | **NEVER flag `[sp=10151]` or `[sp=10212]/[sp=10274]` as downranking in Phase 1!** |
| **`Elemental Mage Staff [item=944]` + `Missile Barrage`** | Advises dropping `Missile Barrage [sp=400588]` if wearing `Elemental Mage Staff` (`+100` Fire/Frost SP, `0` Arcane SP) on `<3m` fights. | `preraidFire.gear.json` pairs `Elemental Mage Staff` WITH `2/2 Missile Barrage` in `deepFire.apl.json`. | **`Wild King #1` (`Bas Blue`, `1,036.8` DPS)** wears `Elemental Mage Staff` AND casts **`10× Missile Barrage` (`37` AM missiles = `96.5` DPS, `9.3%` total dmg)**! | Even with `0` Arcane SP on the staff, free `2.5s` `Missile Barrage` + `Clearcasting` procs outweigh dropping the talent. |
| **Trinket Meta (`Arcanite Dragonling`, `Smokey's Lighter`, Boss Swaps)** | Recommends `Prism of Duality` + `Weakness Analyzer` baseline; omits `Arcanite Dragonling` & `Smokey's Lighter`. | `TestFire.results` ranks **`Arcanite Dragonling [item=16022]` `#1` in Phase 1 (`1,020.1` DPS)** ahead of `Prism of Duality` (`1,002.7`) and `Weakness Analyzer` (`988.4`)! | Hyjal Top-20: **Forest Icons `168/260 (64.6%)`**, `Weakness Analyzer` `107/260 (41.2%)`, `Eye of the Beast` `92/260 (35.4%)`, **`Rune of the Dawn` `37/40 (92.5%)` on Undead**, **`Draconic` `15/20 (75%)` on Nythus & Umbrinoth**, **`Smokey's Lighter` `3/20 (15%)` on Council**, **`Arcanite Dragonling` won `#1` Gloomlurker & `#1` Chillhowl!** `Prism of Duality` is only `10.8%` Hyjal / `17.8%` Barrow. | Audit boss-type trinket swaps every raid; `Arcanite Dragonling` (`Flame Buffet`) is a legitimate speedrun/parse weapon for Engineers! |
| **`Elixir of Fire Power [item=6373]` (`+10` Fire SP)** | Lists `Elixir of Fire Power` as stacking with `Greater Arcane Elixir`. | **`DefaultConsumables` in `presets.ts` omits `Elixir of Fire Power`** (shared preset across Mage specs), though `docs/consumables.md` confirms `13/4` stacks with `13/126`! | **`2/3` `#1` logs (`Bandalar`, `Wild King`) run `Fire Power [sp=7844]` (`100%` uptime) alongside `Greater Arcane Elixir [sp=17539]` and `Supreme Power [sp=17628]`!** | Always verify **`Fire Power [sp=7844]`** is stacked on Fire Mages — it costs pennies and stacks cleanly with GAE + Flask! |
| **Mage Spec Standing (Fire vs. Arcane vs. Frost)** | Positions Fire as a top endgame scaler. | `TestFire` (`980.6–988.4` ST) **beats** `TestArcane` (`896.8` long ST) and `TestFrost` (`891.3` ST) in pre-raid sim gear. | **In live `2026-12-30` raids, [Arcane Mage](./mage-arcane.md) beats Fire on Top-20 median across ALL 22 bosses** (e.g., Bandalar `1,527` vs `1,293`; Council `2,035` vs `1,543`; Umbrinoth `1,023` vs `900`), though Fire `#1` out-highrolls Arcane `#1` on Wild King (`1,036.8` vs `995.9`), Chillhowl (`1,169.0` vs `1,143.3`), and Sonya (`724.3` vs `714.0`). Fire crushes [Frost](./mage-frost.md) on every boss except Council (`1,690` Frost vs `1,543` Fire). | Fire excels on sustained ST/cleave with high crit scaling and lower mana stress; raids chasing absolute Top-10 speedrun peaks lean Arcane on short burst & heavy AoE bosses. |

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Classic+ Forever completely rebuilds Fire Mage from 2004 Vanilla's shared-Ignite `Fireball`-spam turret into a **personal-Ignite, `Heating Up` → `Pyroblast` engine** that weaves **Arcane utility (`Arcane Blast` Intellect-to-SP buff + `Missile Barrage` free `Arcane Missiles` + `Arcane Subtlety` Spell Piercing)** around a **6-second, 35-yard `Fire Blast`** core.

### Core Reworked Mechanics (Verified from `wowsims/forever` Go Engine)

1. **`Heating Up [sp=400624]` → Buff `[sp=400625]` (1/1, Fire Tier 4):**
   - Completely distinct from WotLK/Cata `Hot Streak`: every **non-periodic critical strike** with `Fireball`, `Frostfire Bolt`, `Fire Blast`, or `Scorch` grants **1 stack** of `Heating Up [sp=400625]` (max **`3` stacks**, `20s` duration). Each stack reduces the cast time of your next `Pyroblast` by **`-25%`** (`6.0s` base → `4.5s` at 1 → `3.0s` at 2 → **`1.50s` at 3 stacks**, NEVER instant!).
   - **Guaranteed Stack Engine (`talents_fire.go`):** **`Fire Blast [sp=10199]` grants `1` guaranteed stack every time it deals damage, and `2` stacks if it crits!** This eliminates bad-RNG droughts and makes `Fire Blast` on CD the single highest-priority generator in the spec.
   - **Consumption Rule:** Finishing a hardcast `Pyroblast` consumes **all** stacks of `Heating Up [sp=400625]` (even at 1–2 stacks — NEVER cast `Pyroblast` at `<3` stacks mid-fight!). A `Presence of Mind`-instant `Pyroblast` preserves `Heating Up` stacks (`talents_fire.go`).
   - **Spell ID Trap in WCL:** `[sp=400624]` is the permanent talent passive (`100%` uptime); **`[sp=400625]`** is the stacking buff you audit for uptime (`#1` Wild King = **`77.1%`**, `44` gains!).

2. **Personal Rolling `Ignite [sp=11119]` → Burn DoT `[sp=412538]` (WCL displays `[sp=412545]`):**
   - `5/5 Ignite`: Every Fire spell critical strike (including `Frostfire Bolt`, `Blast Wave`, `Flamestrike` direct hit, and `Goblin Sapper Charge` hits on enemies — **not** self-damage) burns the target for **`40%` of the crit's final damage over `4.0s`** (`2` ticks at `2.0s` intervals).
   - **Personal & Munch-Free Rolling (`talents_fire.go`):** Each Fire Mage maintains their own private `Ignite` DoT — other mages cannot steal or overwrite it. When a new Fire crit lands while your `Ignite` is already ticking, the server adds `40%` of the new crit to `dot.OutstandingDmg()`, restarts the `4.0s` duration, and divides the combined pool across the `2` ticks (`totalDamage / 2`).
   - **Zero Double-Dipping:** `Ignite` carries `SpellFlagIgnoreModifiers|SpellFlagNoSpellMods|SpellFlagIgnoreResists|SpellFlagProc` — it inherits the crit's post-modifier/post-piercing damage directly and does NOT re-scale with `Fire Power`, `Fire Vulnerability`, or Spell Piercing, nor can it crit or proc `Combustion`.

3. **Reworked `Fire Power [sp=11124]` (3/3, Fire Tier 6 — Dynamic Debuff Scaling!):**
   - **Completely different from 2004 Vanilla's flat `+10%` Fire damage:** Grants **`+1% / +2% / +3%` Fire spell damage per YOUR pure-Fire effect active on the target, up to `4` effects (`+12%` max)** (`talents_fire.go`).
   - **Qualifying Effects (Max 4):**
     1. Your `Fire Vulnerability [sp=22959]` (`Improved Scorch`)
     2. Your `Ignite [sp=412538 / 412545]`
     3. Your `Fireball` Burn DoT (`8s`)
     4. Your `Pyroblast` Burn DoT (`12s`)
   - **Critical Exclusions (`talents_fire.go`):**
     - **Dual-school effects DO NOT count:** `Frostfire Bolt`'s Frostfire DoT **cannot** contribute a stack — capping FFB builds at `3/4` (`+9%`) instead of `4/4` (`+12%`)!
     - **`Scorch` builds (`0` Fireballs) cap at `3/4` (`+9%`)** (`Imp Scorch` + `Ignite` + `Pyroblast DoT`) — another reason why `Fireball` pulls ahead slightly on pure single-target (`Wild King #1` kept `60.6%` `Fireball` DoT + `70.4%` `Pyroblast` DoT!).

4. **Personal `Improved Scorch [sp=11095]` → `Fire Vulnerability [sp=22959]` (3/3):**
   - `100%` chance on landed `Scorch` to apply **personal** `Fire Vulnerability [sp=22959]`: **`+3%` Fire damage per stack, up to `5` stacks (`+15%`), `30s` duration**.
   - **Massive Forever Change (`scorch.go`):** It is **strictly personal (`FromCaster`)** — other Fire Mages CANNOT stack or refresh it for you! Every Fire Mage must apply their own `5` stacks and refresh before `30s` expires (`deepFire.apl.json` refreshes at `<5s` remaining).

5. **Supercharged `Incineration [sp=18459]` (5/5) & `Improved Fire Blast [sp=11078]` (2/2):**
   - **`Incineration (5/5)`:** Expanded from Vanilla's `2/2` (`+4%`) to **`5/5` (`+10%` crit!)** across **`Fire Blast`, `Scorch`, `Arcane Blast`, and `Ice Lance`**! Together with `3/3 Critical Mass [sp=11115]` (`+6%` Fire crit), `Scorch` and `Fire Blast` operate at **`+16%` bonus crit** (`+10%` higher than `Fireball`!), explaining why `Scorch` spam feeds `Heating Up`, `Ignite`, and `Master of Elements` at blistering speed.
   - **`Improved Fire Blast (2/2)`:** **`-2.0s` cooldown** (`8.0s → 6.0s`) AND **`+15 yd` range** (`20 yd → 35 yd` — matching `Fireball`/`Pyroblast` range even without `Flame Throwing`!).

6. **Arcane Dip Synergy (`Arcane Blast` + `Missile Barrage` + `Arcane Subtlety`):**
   - **`Arcane Blast [sp=1239700]` → `Arcane Charges [sp=400573 / WCL 1337226]`:** `1.5s` cast (`15%` base mana), grants **`+12%` of Intellect as ALL-school Spell Damage per stack** (up to `4` stacks, `18s` duration from first application, `+100%` AB mana cost per stack). At `414–433` buffed Intellect, maintaining just **1 stack** gives **`+50–52` Spell Power** to every Fire spell — AND has a **`40%` chance** to trigger `Missile Barrage`! Note: `Arcane Blast` gains its `+12%` Int SP **before** its own hit resolves (`arcane_blast.go`).
   - **`Missile Barrage [sp=400588]` → Buff `[sp=400589]` (2/2):** `40%` chance on `Arcane Blast` cast complete (`20%` on `Fireball` / `Frostfire Bolt` — rolls on cast complete even if the bolt misses! `talents_arcane.go`) to make your next `Arcane Missiles` **`0` mana and `50%` faster (`2.5s` channel, 5 missiles every `0.5s`)**. **Crucial Interaction (`talents_arcane.go`):** A `Missile Barrage`-paid `Arcane Missiles` **does NOT consume `Clearcasting [sp=12536]`** (allowing you to carry `Clearcasting` into a free `440`-mana `Pyroblast` or `395`-mana `Fireball`!) AND each missile rolls `Arcane Concentration` at `1/6` of `10%`!
   - **`Arcane Subtlety [sp=11210]` (2/2):** Grants **`15` Spell Piercing** to **ALL magic schools** (`Fire`, `Arcane`, `Frost`) plus `-30%` Arcane threat. On Classic+ Forever, Spell Piercing pushes `0`-resist bosses into **negative resistance** (`R / (R + 8L + 19) = -15 / (15 + 499) = -2.92%` average bonus damage rolled in `10%` increments, `spell_resistances.go`) — making `15` Spell Piercing a free `~2.9%` raid-wide DPS multiplier!

7. **`Combustion [sp=11129]` → Crit Buff `[sp=28682]` & `DoT Crits`:**
   - **Off-GCD (`3 min` CD):** Starts immediately at **`1` stack (`+10%` Fire crit)** upon activation (`combustion.go`); each non-periodic Fire hit adds `+10%` crit until you land **`3` non-periodic Fire crits** (**`4` crits with `5pc Manaflare Regalia [sp=1301488]`**!).
   - **AoE Quirk (`mage_test.go`):** `Flamestrike` ground ticks (`[sp=1279990]`) are modeled as area direct hits — **each enemy hit by a `Flamestrike` ground tick adds a `Combustion` stack and each crit consumes a charge!** Avoid overlapping `Combustion` with `Flamestrike` unless intentionally critting AoE packs.
   - **Periodic DoTs Crit (`Attr[8]: 0x200`):** Both **`Fireball` DoT** and **`Pyroblast` DoT** ticks **can critically strike** in Classic+ Forever (verified in `Wild King #1`: `Fireball` DoT `24.1%` crit, `Pyroblast` DoT `19.0%` crit)! Furthermore, `Pyroblast` DoT and `Frostfire Bolt` DoT carry `SpellFlagFullResistanceTicks`, meaning they gain full **Spell Piercing** negative-resist bonus damage!

8. **`Master of Elements [sp=29074]` (3/3) & `Mage Armor [sp=22783]`:**
   - **`Master of Elements (3/3)`:** Refunds **`30%` of base mana cost** on any Fire or Frost spell critical strike (`talents_fire.go`).
   - **`Mage Armor [sp=22783]`:** Grants **`50%` in-combat Spirit mana regeneration** (up from Vanilla's `30%`!) + all resistances; stacks additively with **`Arcane Meditation [sp=18462]`** (`17% / 33% / 50%`, so `2/3` = **`83%` combat regen**, `3/3` = `100%`!).

### Core Fire Mage Spell Reference Table (`Patch 1.60.1`, Level 60)

| Spell | Phase 1 Max Rank & ID | Cast Time (Talented) | Base Mana | Base Damage (Direct / DoT) | SP Coeff | Forever Mechanics Notes |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| **Fireball** | Rank 11 `[sp=10151]` *(R12 `[sp=25306]` = AQ20 book)* | `3.5s` (**`3.0s`** w/ 5/5 Accel) | `395` | `448–572` + `56` / 8s (`4` ticks) | `1.00` direct | `24 yd/s` travel, `35 yd` range. `20%` `Missile Barrage` proc on cast complete; DoT ticks can crit & count for `Fire Power`. |
| **Scorch** | Rank 7 `[sp=10207]` | **`1.5s`** | **`150`** | `186–219` Fire | `0.429` | `30 yd` range. **`+16%` crit** (`5/5 Incin` + `3/3 Crit Mass`), `100%` personal `Fire Vulnerability [sp=22959]` (`+3%/stack` × 5 = `+15%`, `30s`), procs `Heating Up`. |
| **Fire Blast** | Rank 7 `[sp=10199]` | **Instant (`6.0s` CD)** | `340` | `477–556` Fire *(+PPL)* | `0.429` | **`35 yd` range** w/ `2/2 Imp FB`, **`+16%` crit**. **Always grants `1` `Heating Up` stack (`2` on crit)!** Cast on CD. |
| **Pyroblast** | Rank 8 `[sp=18809]` | `6.0s` (**`1.5s`** at `3× HU`) | `440` | `577–717` + `212` / 12s (`4` ticks) | `1.00` direct + `0.15`/tick (`0.60` DoT) | `24 yd/s` travel, `35 yd` range. **Pre-cast on pull**; mid-fight cast **ONLY at `3` `Heating Up` stacks** (`-75%` cast time). DoT crits + takes full Spell Piercing + counts for `Fire Power`. |
| **Arcane Blast** | Rank 5 `[sp=1239700]` | `1.5s` | `15%` base *(+100%/stack)* | `249–289` Arcane | `0.429` | Grants `+12%` Int as ALL-school SP (`18s` `[sp=400573 / 1337226]`), **`+10%` crit** (`5/5 Incin`), **`40%` `Missile Barrage` proc**. Maintain `1` stack only in Deep Fire! |
| **Arcane Missiles** | Rank 7 `[sp=10212]` / Missile `[sp=10274]` *(R8 `[sp=25345]` = AQ20)* | `5.0s` (**`2.5s`** w/ MB) | `595` (**`0`** w/ MB) | `197` × 5 Arcane | `0.286`/missile (`1.43` total) | Cast **ONLY on `Missile Barrage [sp=400589]`**. Does **NOT** consume `Clearcasting`; full Spell Piercing per missile. |
| **Frostfire Bolt** | Rank 3 `[sp=1237313]` | `3.0s` (**`2.5s`** w/ 5/5 Accel) | `370` (`314` w/ 3/3 FC) | `270–314` + `57` / 9s (`3` ticks) | `0.814` direct | Dual Frost+Fire (uses lower resist), procs `Fingers of Frost` + `Heating Up` + `Ignite` + `Missile Barrage`. **DoT does NOT stack `Fire Power`!** |
| **Blast Wave** | Rank 5 `[sp=13021]` | **Instant (`45s` CD)** | `545` | `453–533` Fire (`10 yd`) | `0.129` | AoE Fire nuke + `50%` daze (`6s`); triggers `Ignite` & `Master of Elements` on every crit target! |
| **Flamestrike** | Rank 6 `[sp=10216]` / Tick `[sp=1279990]` | `3.0s` | `990` | `382–466` + `83`/2s × 4 (`8s`) | `0.157` direct + `0.032`/tick | **1 active ground patch per Mage.** Ground ticks can crit (`20.3%` in `Council #1`), consume `Combustion`, roll `Clearcasting` once/tick, and do NOT spend `Clearcasting`. |
| **Arcane Explosion** | Rank 6 `[sp=10202]` | **Instant** | `390` | `239–258` Arcane (`10 yd`) | `0.143` | **Primary Fire AoE spammer** (`57.3%` of `Council #1`, `36.9%` of `Bandalar #1`!). |
| **Combustion** | `[sp=11129]` → Buff `[sp=28682]` | **Off-GCD (`3m` CD)** | `0` | `+10%` Fire Crit / hit | — | Starts at `1` stack (`+10%`), lasts until `3` non-periodic Fire crits (**`4` with `5pc T1`**). |
| **Evocation** | `[sp=12051]` | `8.0s` Channel (`8m` CD) | `0` | `+1500%` Spirit Regen | — | `100%` casting Spirit regen (does not stack with `Mage Armor`/`Arcane Med`, **DOES** stack with Skyborne `Read Leyline`!). Cancel early at `~99%` mana or when remaining mana finishes the boss. |

### Races (Verified from `general-racials.md` & `TestFire.results`)

All 6 Mage races sit within `~1%–3%` in Phase 1, with distinct ST vs. Elemental/AoE winners:

| Race | Faction | Forever Racials Relevant to Fire | `TestFire` Pre-Raid Sim DPS (`Long ST` / `Short ST`) | Verdict |
| :--- | :---: | :--- | :---: | :--- |
| **Gnome** | Alliance | `Eureka! [sp=1259817]` (`+10%` damage & `-10%` mana cost for `8s`, `2m` CD — aligns with `Combustion`/`Pot`!), `Expansive Mind [sp=20591]` (bonus max mana), `Engineering Specialization [sp=20593]` | **`988.4`** / **`1,020.0`** | **#1 Alliance ST Burst & Overall Non-Elemental.** `Eureka!` burst scales hard with `Ignite` & `Pyroblast`. |
| **High Order Skyborne** | Alliance | `Wind Blessed [sp=1259710]` (`+2%` Spell Haste), `Elemental Insight [sp=1259707]` (`+5%` vs Elementals), `Read Leyline [sp=1259705]` (`+50%` HP/Mana regen `15s` — combo with `Evocation`!) | `980.6` / `991.5` *(NoBuffs: `527.5` vs Gnome `490.1`)* | **#1 vs. Elementals** (`Ancient of Decay`, `Old Gloomlurker`), top mana sustain, and best passive Haste. |
| **Human** | Alliance | `Ruthless [sp=20597]` (`+1%` Spell Crit), `The Human Spirit [sp=20598]` (`+10%` Spirit → stronger `Mage Armor`/`Arcane Med`/`Evocation`), `Will to Survive [sp=1259718]` (stun break) | ~Competitive (`~0.5%` band) | Strong consistent passive crit + Spirit regen; zero CD micromanagement. |
| **Troll** | Horde | `Berserking [sp=20554]` (flat **`+10%` cast speed for `15s`**, no low-HP requirement!), `Beast Slaying [sp=20557]` (`+5%` vs Beasts — `Stormwraith`, `Khalith`, `Chillhowl`), `Rapid Regeneration [sp=1260270]` | Top Horde (`Bandalar #1`!) | **#1 Horde Burst & Beast Killer.** `15s` of `+10%` Haste pumps extra `Scorches`/`Fireballs`/`AE` during `Combustion` & `Spellblasting Pot`. |
| **Orc** | Horde | `Blood Fury [sp=20572]` (**`+10%` Spell Power for `15s`, `2m` CD**), `Shatter Curse [sp=1299026]` (`-5%` magic dmg taken `8s`), `Hardiness [sp=20573]` | Top Horde (`Wild King #1`!) | **#1 Horde Sustained Scaling** (`+10%` SP scales directly with `Supreme Power`, `Arcane Blast`, and raid gear; `2×` casts on `3m` fights!). |
| **Undead** | Horde | `Touch of the Grave [sp=1260201]` (`30%` proc drain up to `5%` max HP, `15s` ICD — `10.7` DPS on `Council #1`), `Will of the Forsaken [sp=7744]` (fear/charm break on `Gharalis`/`Torment`), `Cannibalize [sp=20577]` (restores `7%` HP & **Mana**/2s!) | Strong utility (`Council #1`!) | Best survivability & fear/charm immunity (`Gharalis`, `Torment of the Sayaad`); free `Touch of the Grave` damage + healing. |

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

Every Deep Fire Mage shares a **43-point mandatory core** (`15` Arcane + `25` Fire + `3` Frost):
- **Mandatory 15 Arcane Points:** `5` Tier-1 filler (`5/5 Improved Channeling [sp=11237]` standard; `Council #1` ran `2/5 Improved Channeling` + `3/3 Arcane Resilience [sp=28574]` for armor in melee `AE`!), `2/2 Arcane Subtlety [sp=11210]` (`15` Spell Piercing!), `5/5 Arcane Concentration [sp=11213]` (`10%` Clearcasting), `2/2 Missile Barrage [sp=400588]`, `1/1 Arcane Blast [sp=400574]`.
- **Mandatory 25 Fire Points:** `5/5 Incineration [sp=18459]` (`+10%` crit on `Scorch`, `Fire Blast`, `Arcane Blast`), `5/5 Ignite [sp=11119]`, `1/1 Pyroblast [sp=11366]`, `2/2 Improved Fire Blast [sp=11078]`, `3/3 Improved Scorch [sp=11095]`, `1/1 Heating Up [sp=400624]`, `3/3 Master of Elements [sp=29074]`, `3/3 Critical Mass [sp=11115]`, `3/3 Fire Power [sp=11124]` *(wait: `5+5+1+2+3+1+3+3+3+1 = 27` Fire pts with `1/1 Combustion [sp=11129]` — making a **45-point mandatory Deep Fire core**!)*
  - Exact Mandatory Deep Fire Core (**45 pts**): `15` Arcane + `27` Fire (`5/5 Incin`, `5/5 Ignite`, `1/1 Pyro`, `2/2 Imp FB`, `3/3 Imp Scorch`, `1/1 Heating Up`, `3/3 MoE`, `3/3 Crit Mass`, `3/3 Fire Power`, `1/1 Combustion`) + `3` Frost (`3/3 Precision [sp=29438]` = `+6%` all spell hit).

That leaves **6 crucial flex points** that separate the **Scorch Deep Fire**, **Standard Fireball**, and **Max-Fire Blast Wave** builds:

### Live Top-20 Talent Distribution (`2026-12-30`) vs. Guide & Sim

| Talent Split | Exact Flex Allocation (6 Flex Points Beyond 45-pt Core) | Source / Origin | Hyjal Summit Top-20 (`n=260`) | Barrow Deeps Top-20 (`n=180`) | Playstyle & When to Run It |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`17/31/3` (Scorch Deep Fire)** | **`0/5 Accelerant`**, **`3/3 Burning Soul [sp=11083]`** (`-30%` Fire threat, `70%` pushback resist), **`1/1 Blast Wave [sp=11113]`**, **`2/3 Arcane Meditation [sp=18462]`** (`83%` combat regen!) | **Live Meta #1** (`Bandalar #1`, `Council #1`, Wowhead Scorch tab: `0502052001002-50500301230133131-003`) | **`205/260 (78.8%)`** | **`131/180 (72.8%)`** | **Default Live Raid Spec.** Drops `Fireball` entirely for `1.5s` `Scorch` (`+10%` crit via `Incineration`, low mana, movement/target-swap proof, `-30%` Fire threat + `Blast Wave` AoE!). *(Note: Wowsims Skyborne `17/31/3` variants alternatively put `4/5 Accelerant` + `1/3 Arcane Impact` or `2/3 Arcane Med` with `0/3 Burning Soul`.)* |
| **`16/32/3` (Standard Fireball Deep Fire)** | **`5/5 Accelerant [sp=11069]`** (`-0.5s` Fireball), **`1/3 Arcane Meditation`**, `0/3 Burning Soul`, `0/1 Blast Wave` | **Wowsims `FireTalents`** & Wowhead Standard (`0502052001001-55500001230133031-003`) | `35/260 (13.5%)` | `34/180 (18.9%)` | **Pure Patchwerk ST Turret.** Maximizes `4/4 Fire Power` (`+12%`) via `Fireball` DoT + `20%` `Missile Barrage` procs on `Fireball`; best if raid has high tank threat and zero AoE/pushback needs. |
| **`15/33/3` (Fireball + Blast Wave, `0` Med)** | **`5/5 Accelerant`**, **`1/1 Blast Wave`**, **`0/3 Arcane Meditation`**, `0/3 Burning Soul` | **5× World `#1` Spec** (`Bas Blue` decoded on `Wild King #1` + Priestess, Ala'ro, Amethrax, Umbrinoth!) | `14/260 (5.4%)` | `7/180 (3.9%)` | **Maximum Theoretical ST + Cleave Ceiling** when supported by `Innervate` / fast kill times / `Robe of the Archmage` + `Mana Ruby` (`0` Arcane Med means tighter mana without external support). |
| **`12/36/3` / `13/35/3`** | Drops `Arcane Blast` (`1/1`) & `Arcane Meditation` (keeps `2/2 Arcane Subtlety` + `5/5 AC`) to stack `5/5 Accelerant` + `3/3 Burning Soul` + `1/1 Blast Wave` (+ `Flame Throwing`) | Niche Fire-heavy hybrid | `2/260 (0.8%)` | `6/180 (3.3%)` | Only defensible if you refuse to maintain `Arcane Blast`; strictly lower ST ceiling than `17/31/3` or `15/33/3` (forfeits `+50` SP from `AB`!). |
| **`18/30/3`** | Drops `1` Fire pt (`2/3 Master of Elements` or `4/5 Accelerant`) for **`3/3 Arcane Meditation`** (`100%` combat regen) or `Arcane Impact` | Minor sustain variant | `3/260 (1.2%)` | `1/180 (0.6%)` | Ultra-long fights without `Innervate` or mana tide. |
| **`0/29/22` (Frostfire Bolt / FFB)** | `0` Arcane; `29` Fire (`5/5 Incin`, `5/5 Accel`, `5/5 Ignite`, `1/1 Pyro`, `2/2 Imp FB`, `3/3 Imp Scorch`, `1/1 HU`, `1/3 MoE`, `3/3 Crit Mass`, `3/3 Fire Power`, **`0/1 Combustion`**); `22` Frost (`3/3 Precision`, `5/5 Ice Shards`, `3/3 Frost Channeling`, `1/1 Ice Lance`, `1/1 Ice Block`, `3/3 Shatter`, **`2/2 Fingers of Frost`**) | Wowsims `FFBTalents` (`-5550000123011303-2035010311013002`) | **`1/260 (0.4%)`** | **`1/180 (0.6%)`** | **Avoid in Phase 1 PvE** (`-63` DPS behind Deep Fire in sim, severe OOM issues, loses `15` Spell Piercing, `Arcane Blast`, `Combustion`, and 1 `Fire Power` stack). Only viable if you desperately need `Ice Block [sp=11958]` on progression. |

> **Why `17/31/3` Scorch Crushed `16/32/3` Fireball in Live Raids:**
> 1. **`5/5 Incineration` (`+10%` crit on `Scorch`!)** narrows the single-target DPS gap between `Scorch` and `Fireball` to a razor-thin margin (`~1%–2%` on pure patchwork) while generating `Heating Up` procs **much faster** (`1.5s` high-crit casts vs. `3.0s` lower-crit casts).
> 2. Dropping `5/5 Accelerant` buys **`3/3 Burning Soul` (`-30%` Fire threat + `70%` pushback immunity)**, **`1/1 Blast Wave`** (instant AoE Fire nuke), AND **`2/3 Arcane Meditation` (`83%` Spirit regen while casting)** — all simultaneously!
> 3. On live Hyjal & Barrow Deeps fights packed with movement, target swaps, raid damage pushback, and AoE waves (`Bandalar`, `Council`, `Time-Lost Battalion`, `Well of Sorrow`, `Del'lynar`), `1.5s` `Scorch` + `Blast Wave` + `Burning Soul` consistently outperforms `3.0s` `Fireball` in practice.

---

## 3. Rotation, Cooldowns & Translated Sim APL

Full synced source files: [`wiki/apls/mage/dps/deepFire.apl.json`](../apls/mage/dps/deepFire.apl.json) and [`wiki/apls/mage/dps/ffb.apl.json`](../apls/mage/dps/ffb.apl.json).

### A. Pre-Pull Opener (Both Deep Fire & FFB)
1. **`-6.0s` (exact `Pyroblast` cast time):** If using `Headmaster's Charge [item=13937]` for pre-pull party `+20` Int buff, use it and swap to your main staff before pull.
2. **`-6.0s`:** Pre-cast **`Pyroblast [sp=18809]`** so the boulder lands right as the tank pulls (`0.00s`). This immediately applies the `12s` `Pyroblast` DoT (`+3%` `Fire Power` stack #1) and can crit for an instant `Ignite` (`+3%` `Fire Power` stack #2)!
3. **`0.00s`:** Follow immediately with **`Scorch × 5`** (building `5/5 Fire Vulnerability [sp=22959]` = `+15%` Fire damage + `Fire Power` stack #3), weaving **`Fire Blast [sp=10199]`** on CD (`6.0s`) and **`Pyroblast`** the instant you hit `3` `Heating Up` stacks!

### B. Deep Fire Single-Target Priority (Translated from `deepFire.apl.json`)

Follow this strict top-to-bottom priority list on every GCD:

1. **Emergency `Evocation [sp=12051]`:**
   - Only if `currentMana < Pyroblast cost (440)` (after exhausting `Mana Ruby`, `Dark/Demonic Rune`, and `Robe of the Archmage`).
   - **High Order Skyborne Combo (`deepFire.apl.json`):** Cast **`Read Leyline [sp=1259705]`** first (when `Energized [sp=1270842]` is not active) → immediately channel **`Evocation [sp=12051]`** in a strict sequence (`+50%` amplified mana regen!).
   - **Early Cancel Rule:** Always interrupt `Evocation` at `>= 99%` mana — or earlier if your current mana is enough to finish the boss!
2. **`Pyroblast [sp=18809]` at `3` Stacks of `Heating Up [sp=400625]`:**
   - Cast whenever `Heating Up == 3` and you are not already casting `Pyroblast`. At `3` stacks, `Pyroblast` is a **`1.50s` cast** (`1.00` SP coeff + `0.60` DoT coeff) — your hardest-hitting spell per second!
   - **Never cast `Pyroblast` at `1–2` stacks** mid-fight (`4.5s` / `3.0s`), and **never waste a `Fire Blast` at `3` stacks** (overcapping `Heating Up` throws away `1–2` guaranteed stacks!).
3. **`Fire Blast [sp=10199]` on Cooldown (`<= 200ms` Ready Queue!):**
   - Look closely at `deepFire.apl.json`: `spellTimeToReady(Fire Blast) <= 200ms` → cast **`Fire Blast`**!
   - Because `Fire Blast` has a `6.0s` CD (`2/2 Imp FB`), `35 yd` range, `+16%` crit, and **guarantees `1` `Heating Up` stack (`2` on crit)**, delaying it by starting a `3.0s` `Fireball` is a major DPS loss (`#1` Wild King hit **`9.3` CPM** — `29` casts in `188s` = every `6.48s`!).
4. **Build & Maintain `5/5` Personal `Fire Vulnerability [sp=22959]` (`Scorch [sp=10207]`):**
   - Cast `Scorch` whenever `Fire Vulnerability < 5` stacks OR `remaining_time < 5.0s` (with double-cast protection at `4` stacks while already casting `Scorch`).
   - Letting `5/5` `Fire Vulnerability` fall off costs **`-15%` Fire damage + `-3%` `Fire Power`** AND forces `5` extra rebuild `Scorches` (`7.5s`)!
5. **Major Cooldowns (`autocastOtherCooldowns`):**
   - Activate **`Combustion [sp=11129]`**, racials (`Berserking`, `Blood Fury`, `Eureka!`), on-use trinkets (`Weakness Analyzer`, `Eye of the Beast`, `Arcanite Dragonling`), and **`Major Spellblasting Potion [item=250937]`** **ONLY once `Fire Vulnerability == 5` stacks**!
   - **Combustion Alignment:** Ideal trigger is `5/5` `Fire Vulnerability` + **`2–3` stacks of `Heating Up`** + active `Major Spellblasting Potion` / racial so `Pyroblast` + `Fire Blast` + `Fireball`/`Scorch` eat the guaranteed `+10%→+30%` crit charges into a massive rolled `Ignite`!
6. **Maintain `1` Stack of `Arcane Blast [sp=1239700]` (`Arcane Charges [sp=400573 / WCL 1337226]`):**
   - Cast **`1× Arcane Blast`** whenever `Arcane Charges` is inactive OR has `< 1.5s` remaining (`< cast_time`) and you are not already casting it.
   - **NEVER stack to 2+ in Deep Fire** (mana cost doubles per stack: `15% → 30% → 45%` base mana!). Keeping `1` stack up gives **`+50–52` ALL-school Spell Power** for `18s` AND a **`40%` chance** to proc `Missile Barrage` (`Wild King #1` maintained **`86.2%` `Arcane Blast` uptime** across `17` casts = `5.4` CPM!).
7. **`Arcane Missiles [sp=10212]` on `Missile Barrage [sp=400589]` Proc:**
   - Immediately channel `Arcane Missiles` (`2.5s`, **`0` mana**, fires `5` missiles every `0.5s`) whenever `Missile Barrage` procs!
   - **NEVER clip a `Missile Barrage` channel early** (`Wild King #1` fired `37` missiles off `10` procs — watch for accidental early clipping when `Fire Blast` comes up!), and remember it **preserves `Clearcasting`**!
8. **Filler Decision (`Fireball` Build vs. `Scorch` Build):**
   - **Fireball Build (`16/32/3` & `15/33/3`, `deepFire.apl.json`):**
     - Cast **`Fireball [sp=10151]`** ONLY if **`Fire Blast CD >= Fireball cast time` (`~3.0s`)**.
     - Cast **`Scorch [sp=10207]`** if **`Fire Blast CD < Fireball cast time` (`< 3.0s`)**! *(Weaving a `1.5s` `Scorch` when `Fire Blast` has `< 3.0s` left prevents delaying `Fire Blast` AND refreshes `Fire Vulnerability` naturally!)*
   - **Scorch Build (`17/31/3` — `76.4%` of Live Top-20):**
     - Cast **`Scorch [sp=10207]`** as your primary filler (`0` `Fireball` casts). Faster `Heating Up` cycling, zero movement loss, `+10%` higher crit rate, and nearly infinite mana!

### C. Frostfire Bolt (`0/29/22` FFB) Priority (Translated from `ffb.apl.json`)

Only relevant if inspecting one of the rare `0.45%` FFB logs:
1. `Evocation` (with Skyborne `Read Leyline` combo) if `currentMana < 440`.
2. Maintain `5/5 Fire Vulnerability` (`Scorch` if `<5` stacks or `<5s` left).
3. Pop major CDs/trinkets once `Fire Vulnerability == 5`.
4. Cast **`Pyroblast [sp=18809]`** at `3` `Heating Up` stacks (especially into `Fingers of Frost` for `+50%` `Shatter` crit!).
5. **Fingers of Frost (`[sp=400669]`, 2 charges) Batching Rule (`talents_frost.go`):**
   - Notice `ffb.apl.json` explicitly holds `Fire Blast` when `Fingers of Frost == 2` (`cast Fire Blast only if FoF stacks < 2`)!
   - Why? On the **1st FoF charge**, cast a hardcast (`Pyroblast` at `3× HU` or `Frostfire Bolt`). On the **2nd (last) FoF charge**, **queue `Fire Blast [sp=10199]` immediately at the end of the `Frostfire Bolt` / `Pyroblast` cast** — because `Fingers of Frost` removes its charge **one `10ms` spell batch after cast complete (`talents_frost.go`)**, BOTH the cast AND the queued `Fire Blast` get `+50%` `Shatter` crit (the classic "3rd FoF shatter batch")!
6. Cast **`Frostfire Bolt [sp=1237313]`** as filler.

### D. 2–3 Target Cleave & 4+ Target AoE / Trash Priority

Live `#1` parses on **`Bandalar`** (`1,362.9` DPS) and **`Council of Thorns`** (`2,054.8` DPS) prove the exact Classic+ Forever Fire AoE toolkit:
- **2–3 Targets:** Keep `Fire Vulnerability` on primary skull; use **`Blast Wave [sp=13021]`** on CD (`45s`) when in `10 yd` melee range + **`Goblin Sapper Charge [item=10646]`** + **`Scroll of Greater Cryoblast [item=277499]`** (`5 yd` AoE, `0.5s` cast, `30 yd` range, `60s` explosive CD); resume single-target priority (`Fire Blast` + `Pyroblast` + `Scorch`/`Fireball`) between instant bursts.
- **4+ Targets / Stacked Add Waves (`Bandalar`, `Council of Thorns`, `Well of Sorrow`, `Umbrinoth` portals, Trash):**
  1. **Pre-cast `Flamestrike [sp=10216]`** (`3.0s` cast) as mobs stack so the initial burst + `8s` ground burn (`[sp=1279990]`, `1` active patch per mage) tick across all targets (`Council #1` cast `7× Flamestrike` for `15.0%` total dmg = `309.0` DPS!).
  2. Step into `10 yd` melee range: fire **`Blast Wave [sp=13021]`** (instant Fire AoE + `Ignite` procs on crits) + **`Cone of Cold [sp=10161]`** (`Council #1` cast `4× CoC` = `125.7` DPS!) + **`Goblin Sapper Charge [item=10646]`** (off-GCD!).
  3. **Spam `Arcane Explosion [sp=10202]`** (`1.5s` instant, `10 yd` radius — **`57.3%` of `Council #1` (`1,177.4` DPS from AE alone!)** and **`36.9%` of `Bandalar #1` (`502.4` DPS)**!).
  4. Re-cast `Flamestrike` every `8–10s` on durable packs (`>8s` TTD) once the previous patch expires, weave `Frost Nova` / `Blast Wave` / `Cone of Cold` as CDs reset, and swap `Smokey's Lighter [item=13171]` on `Council of Thorns` (`2×` Fire cone vs. Plants!).

### E. Mana Management Hierarchy
Never channel `Evocation` before spending instant off-GCD mana tools:
1. **`Robe of the Archmage [item=14152]`** (`Replenish Mana [sp=18385]`: `375–625` mana, `5m` CD, off-GCD, separate from potions & gems!) — use early once missing `>625` mana.
2. **`Mana Ruby [item=8008]`** (`Replenish Mana [sp=10058]`: `1,000–1,200` mana, `2m` shared category `1153` CD with Dark/Demonic Runes & lower Mana Gems) — use as soon as missing `>1,200` mana.
3. **`Dark Rune [item=20520]` / `Demonic Rune [item=12662]`** (`900–1,500` mana, `2m` shared CD with Mana Gems — better than `Mana Citrine` on `2:30+` fights!).
4. **`Major Mana Potion [item=13444]`** (`Restore Mana [sp=17531]`: `1,350–2,250` mana, `2m` potion CD) — **ONLY on heavy AoE/endurance fights (`Council #1` drank `2×` Mana Pots while spamming `48× AE` + `7× Flamestrike`, `Umbrinoth`)**; on `<3:30` ST bosses, drink **`Major Spellblasting Potion [item=250937]`** instead (`1–2×` per boss in `#1` Bandalar & Wild King)!
5. **`Evocation [sp=12051]`** — absolute last resort (or during boss downtime/phase transitions).

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Stat Priority & Exact Level 60 Forever Caps (`base_stats_auto_gen.go`)

1. **Spell Hit to `17.0%` Cap (`170` Hit Rating total):**
   - **No 1% hard-miss floor in Classic+ Forever!** `17.0%` = `100.0%` hit rate against Level 63 raid bosses.
   - `10.0` Hit Rating = **`1.0%` Spell Hit**.
   - With mandatory **`3/3 Precision [sp=29438]` (`+6.0%` Hit)**, you need **`11.0%` (`110` Hit Rating)** from gear + sets (`2pc Manaflare [sp=1300947]` provides `+1.0%` = `10` Hit Rating, leaving **`100` Hit Rating** from items!).
   - *Under-Cap Flexibility:* You can sit at `14%–16%` Hit early in gearing if higher SP/Crit gear sims better, using `Eye of the Beast [item=13968]` (`+7%` Hit for `20s`) to cap your opener/Combustion window — **never go over `17.0%`** (wasted stat!).
2. **Spell Power / `+ Fire Damage`:** Linear scaling across all Fire spells, DoTs, and `Ignite` (`40%` bonus on crits). Note that `+ Fire Damage` (`Elemental Mage Staff`, `Black Court Bindings`, `Elixir of Fire Power`, `Scroll of Imbue Greater Flame`) scales your Fire kit but does **not** scale `Arcane Blast`, `Arcane Missiles`, or `Arcane Explosion`.
3. **Spell Critical Strike (`14.0` Crit Rating = `1.0%` Crit; `59.5` Intellect = `1.0%` Crit):**
   - Triple-dips for Fire Mage: `150%` base crit + **`+40%` rolled `Ignite`** (`210%` effective total crit damage!) + **`Heating Up`** proc generation (more `1.5s` `Pyroblasts`) + **`30%` `Master of Elements` mana refund**!
4. **Spell Haste (`10.0` Haste Rating = `1.0%` Haste):** Reduces both cast times AND the `1.50s` GCD (down to `1.00s` floor). Scarce in Phase 1 (`Wind Blessed` `+2%`, `Berserking` `+10%`, `Arcanum of Rapidity` `+1%`, `Enchant Gloves - Minor Haste` `+1%`).
5. **Spell Piercing:** Works **below `0` resistance** on Classic+ Forever (`-R / (R + 499)` average bonus damage rolled in `10%` steps). `2/2 Arcane Subtlety` gives `15` free (`~2.9%` avg dmg), and gear piercing (`Decayer's Drape` `5`, `Signet of Darkhallow` `3`, `Elemental Mage Staff` `8`, `Key to the Kingdom` `5`) stacks on top.
6. **Intellect (`1` Int = `15` Mana, `0.0168%` Crit, AND `+0.12` SP while `Arcane Blast` 1-stack is active!)** > **Spirit (`13 + Spirit/4` per 2s, `50%–83%` active while casting)** > **Stamina**.

### Phase 1 Raid BiS vs. Pre-Raid BiS & Set Bonuses

| Slot | Phase 1 Raid BiS (`raidFire.gear.json` & Wowhead) | Pre-Raid BiS (`preraidFire.gear.json`) | Key Conditional Swaps & Notes |
| :--- | :--- | :--- | :--- |
| **Head** | `Manaflare Crown [item=280455]` (`28` SP, `15` Crit, `22` Int, **T1 2pc**) | `Sorcerer's Crown [item=226935]` *(T0.5)* / `Spellweaver's Turban [item=22267]` | Pair with `Manaflare Boots` for **2pc T1 (`+1%` Hit)**. |
| **Neck** | `King's Covenant [item=278495]` (`27` SP, `11` Hit, `6` Int — Wild King) | `Nacreous Shell Necklace [item=22403]` | Alt Raid: `Shockseed Amulet [item=278546]` (`~9–10` DPS behind). |
| **Shoulders** | `Deepburn Mantle [item=278946]` (`26` SP, `15` Hit, `14` Crit — Umbrinoth) | `Sorcerer's Mantle [item=226936]` *(T0.5)* / `Mantle of the Timbermaw [item=19050]` | `Dreamless Sky Epaulets [item=278441]` (Wild King `#1`) or `Manaflare Mantle [item=280454]`. |
| **Back** | `Decayer's Drape [item=278270]` (`16` SP, `10` Hit, `5` Piercing — Decay) | `Arcanoweave Cloak [item=272411]` (`75` Badges) | Alt Raid: `Astral Veil [item=278539]` (`3–4` DPS behind). |
| **Chest** | **`Robe of the Archmage [item=14152]`** (`40` SP, `14` Crit, `12` Int + on-use `375–625` mana!) | **`Robe of the Archmage [item=14152]`** *(Tailoring BoP — stays BiS all P1!)* | **vs. Humanoids:** `Vest of Unshackled Beasts [item=278541]` (`30` SP + `21` vs Humanoids + `5` Piercing!). Alt if skipping Tailoring: `Manaflare Robes [item=280450]`. |
| **Wrists** | **`Black Court Bindings [item=279047]`** (`33` Fire SP, `10` Hit — Onyxia) | `Sorcerer's Bindings [item=226929]` *(T0.5)* / `Dryad's Wrist Bindings [item=19595]` | Alt Raid: `Moonwake Bands [item=278210]` (`Council #1` — identical `10` Hit budget!). |
| **Hands** | `Gloves of Distant Self [item=278971]` (`25` SP, `21` Crit, `16` Int — Del'lynar) | `Sorcerer's Gauntlets [item=226930]` *(T0.5)* / `Gloves of Spell Mastery [item=14146]` | Alt: `Manaflare Gloves [item=280451]` (`~1%` behind if rebalancing Hit). |
| **Waist** | **`Belt of the Archmage [item=18405]`** (`20` SP, `14` Crit, `16` Int — Tailoring BoE) | **`Belt of the Archmage [item=18405]`** / `Ban'thok Sash [item=11662]` | **vs. Beasts:** `Webwoven Sash [item=278659]` (`13` SP + `28` vs Beasts + `10` Hit!). Alt Raid: `Cincture of Possession [item=278428]` (`4–5` DPS behind). |
| **Legs** | `Wildweave Pants [item=278389]` (`27` SP, `16` Hit, `21` Int — Stillwind) | `Sorcerer's Leggings [item=226933]` *(T0.5)* / `Skyshroud Leggings [item=13170]` | Co-BiS: `Dreadspun Legwraps [item=278934]` (`21` SP, `15` Hit, `14` Crit — Khalith). |
| **Feet** | `Manaflare Boots [item=280452]` (`28` SP, `13` Int, **T1 2pc** — Stillwind) | `Sorcerer's Sandals [item=226931]` *(T0.5)* / `Kayser's Boots of Precision [item=22231]` | **vs. Humanoids:** `Footpads of Final Judgment [item=278976]` (`21` SP + `30` vs Humanoids!). *(Crafted ilvl 60 `Manaflare Boots [item=273907]` activates 2pc temporarily.)* |
| **Rings** | `Signet of Darkhallow [item=278981]` (`16` SP, `12` Hit, `3` Piercing) + `Band of the Bound Wyrm [item=278395]` (`15` SP, `13` Hit, `+28` vs Dragonkin!) | `Channeler's Ring [item=272406]` + `Rune Band of Wizardry [item=22339]` *(or `Eye of Orgrimmar [12545]` / `Songstone [12543]` if Hit capped)* | If Hit capped already: `Warden's Signet of Brilliance [item=275982]` (`18` SP, `14` Crit). |
| **Weapon** | **`Soulrip Staff [item=278229]`** (`98` SP, `28` Crit, `Soulrip` proc `3×` vs Undead!) **OR** `Key to the Kingdom [item=228166]` (`98` SP, `14` Crit, `5` Piercing, `18` Spi) | **`Elemental Mage Staff [item=944]`** (`+100` Fire/Frost SP, `26` Int, `8` Piercing — `0` Arcane SP!) | **Staves stack `Wizard Oil` + `Scroll of Imbue Greater Flame` (`+44` SP) + `+65` SP enchant!** 1H+OH wins ONLY on creature-type matches: **`Eventide Blade [item=278221]`** (`+26` vs Undead) / **`Astralthorn Dagger [item=278454]`** (`+28` vs Elementals) + **`Ancient Cornerstone Grimoire [item=17067]`** (`21` SP + Skeleton pet!) or `Therazane's Touch [item=19315]` (`29` SP). |
| **Wand** | `Wand of Forgotten Wails [item=278226]` (`14` SP, `7` Int — Gloomlurker) | `Bonecreeper Stylus [item=13938]` / `Ritssyn's Wand [item=22408]` / `Oblivion's Touch [item=18761]` | Pure stat stick. |

#### Set Bonuses (`Manaflare Regalia` Tier 1 vs. `Sorcerer's Regalia` T0.5)
- **`Manaflare Regalia` (Tier 1, `set=2098`):**
  - **2pc `[sp=1300947]`:** **`+1.0%` Spell Hit** — **BiS target (`Manaflare Crown` + `Manaflare Boots`)**; `raidFire.gear.json` reaches **`16.9%` Hit** (`99` Hit Rating + `1%` 2pc + `6%` Precision)!
  - **3pc `[sp=1301013]`:** `-5s` Counterspell CD.
  - **4pc `[sp=1335846]` + `[sp=1301079]`:** `+14` Spell Damage + **`+21` Spell Damage vs. Elementals**.
  - **5pc `[sp=1301488]`:** **`Combustion` lasts until `4` critical strikes** (instead of `3`!), `-60s` Arcane Power CD, `+5%` FoF proc chance. Strong in `TestFire.results` (`993.7` DPS), though off-tier BiS (`Robe of Archmage`, `Deepburn Mantle`, `Gloves of Distant Self`, `Wildweave Pants`) edges 5pc on non-Elementals due to superior itemization.
- **`Sorcerer's Regalia` (Tier 0.5, `set=1671`):**
  - **2pc `[sp=18679]`:** `+8` All Resists | **3pc `[sp=18378]`:** `+8` MP5 | **4pc `[sp=450527]`:** **`5%` chance on cast to restore `200` mana** (`+14` DPS over non-set pre-raid) | **5pc `[sp=27867]`:** `2%` melee freeze proc | **6pc `[sp=14047]`:** **`+23` Spell Power** (`+23` DPS total over non-set pre-raid).
  - Live Proof: `Bandalar #1` wore **full 8/8 T0.5** (`ilvl 62`) and `Council #1` wore **5pc T0.5 + `Robe of the Archmage`** for huge AoE mana proc uptime (`4pc` mana proc on `AE` spam)!

### Live Top-20 Trinket Adoption Table (`2026-12-30`, Hyjal `n=260` & Barrow `n=180`)

| Trinket (`Item ID`) | Effect (Verified from `db.json` & `tooltips.json`) | Hyjal Top-20 (`n=260`) | Barrow Top-20 (`n=180`) | Live Meta Verdict & Boss Rules |
| :--- | :--- | :---: | :---: | :--- |
| **`Weakness Analyzer [item=272438]`** | Passive `+18` SP; On-Use `Analyzing Weaknesses [sp=1291101]` (`+5%` Crit for `20s` or until 1st non-periodic crit, `6m` CD) | `107/260 (41.2%)` | **`121/180 (67.2%)`** | **#1 Universal Barrow Trinket** (`125` Badges) & #2 Hyjal trinket (`988.4` sim DPS). |
| **`Jewel of the Guard Captain [item=270225]` (H) / `Cleansed Vilebranch Icon [item=270276]` (A)** | Passive `7` Crit Rating (`0.5%` Crit) + `+8` SP baseline → **Tripled to `+24` SP in Forest & Grassland biomes!** | **`168/260 (64.6%)`** *(93 H + 75 A)* | `19/180 (10.6%)` *(11 A + 8 H — TRAP!)* | **#1 Hyjal Summit Trinket** (active on all 13 bosses!). **UNEQUIP in Barrow Deeps** (drops to `+8` SP!). |
| **`Eye of the Beast [item=13968]`** | Passive `+1%` Spell Crit; On-Use `[sp=1287840]` **`+7%` Spell Hit for `20s`** (`5m` CD) | `92/260 (35.4%)` | **`93/180 (51.7%)`** | Elite pre-BiS & hit-bridge trinket (`Bandalar #1`, `Sonya #1`, `Well of Sorrow #1`). Drops off once gear naturally hits `17%`. |
| **`Draconic Infused Emblem [item=22268]`** | Passive `+15` Fire Res; **0s ICD** proc `[sp=1318930]`: `+35` SP for `10s` (**doubled to `+70` SP vs. Dragonkin!**) | `68/260 (26.2%)` (**`15/20` Nythus!**) | `64/180 (35.6%)` (**`15/20` Umbrinoth!**) | **BiS on `Nythus` (`+70` SP) & `Umbrinoth` (`+15` FR + per-enemy AoE proc rolls!)**; strong baseline (`36.1%` uptime on ST `Wild King #1`, near `100%` on AoE!). |
| **`Rune of the Dawn [item=19812]`** | Passive **`+46` Spell Damage vs. Undead** | `42/260 (16.2%)` (**`37/40 = 92.5%` Undead!**) | `0/180 (0.0%)` | **MANDATORY swap on `Gharalis` (`18/20`) & `Kathris` (`19/20`)!** Also used `3/20` (`#1`!) on `Time-Lost Battalion`. |
| **`Prism of Duality [item=278304]`** | Passive `12` Hit Rating (`1.2%` Hit); proc `[sp=1308128]` `123–185` Arcane/Nature dmg (**`3×` dmg vs. Elves!**) | `28/260 (10.8%)` | `32/180 (17.8%)` | **True P1 Raid BiS** (`1,002.7` sim DPS); lower live % reflects drop scarcity from `Anara Chillwind`. Crushes Elf bosses (`Priestess`, `Stillwind`, `Del'lynar`, `Sonya`, `#1` on Khalith/Torment/Del'lynar!). |
| **`Wild God's Blessing [item=291869]`** | Passive `+20` Nature Res + **`+53` Spell Damage vs. Beasts** | `3/260 (1.2%)` (`3/20` Sylvestris) | `10/180 (5.6%)` (**`7/20` Khalith, `3/20` Chillhowl**) | **BiS Beast Slayer!** Equips on `Stormwraith`, `Khalith`, and `Chillhowl` (`#1` Chillhowl!). |
| **`Briarwood Reed [item=12930]`** | Passive `+15` SP (boosted in Marsh/Swamp biomes) | `3/260 (1.2%)` | `10/180 (5.6%)` | Solid budget / Barrow fallback when Forest Icon is unequipped. |
| **`Left Tusk of Umbrinoth [item=278990]`** | Passive `11` Hit Rating + `2.15` RPPM `368–416` Shadowflame proc vs. Demons | `0/260` | `5/180 (2.8%)` | Niche Hit + Demon proc (`Torment of the Sayaad`, `Umbrinoth`). |
| **`Smokey's Lighter [item=13171]`** | On-Use `[sp=17283]` (`90s` CD): `210` Fire cone (**`2×` dmg vs. Plants!**) | `3/260 (1.2%)` (**`3/20` Council!**) | `0/180` | **Council of Thorns Secret Tech!** Hits entire stacked Plant pack for `2×` Fire damage + procs `Ignite`! |
| **`Arcanite Dragonling [item=16022]`** | Engineering `300` (`1h` CD): Summons `60s` Dragonling applying **`Flame Buffet`** Fire vulnerability! | `2/260 (0.8%)` (**`#1` Gloomlurker!**) | `1/180 (0.6%)` (**`#1` Chillhowl!**) | **#1 Simming Phase 1 Trinket (`1,020.1` DPS!)** — legitimate speedrun/parse nuke on short 1–2m kills! |
| **`Old Gloomlurker Eye [item=278419]`** | `+15` Nature Res + **`+35` SP vs. Elementals** + stealth detect use | `3/260 (1.2%)` | `0/180` | Elemental swap (`Ancient of Decay`, `Old Gloomlurker`). |
| **`Chained Essence of Eranikus [item=10455]`** | On-Use `[sp=12766]` (`10m` CD): `20s` AoE Poison cloud | `0/260` | `2/180 (1.1%)` (`2/20` Umbrinoth) | AoE add-wave burst (`Umbrinoth` Fel Imp / Felhunter portals). |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Verified from `raidFire.gear.json`, `db.json` & `#1` Logs)

| Slot | BiS Enchant (`Enchant ID` / `Spell ID`) | Effect | Live `#1` Logs & Audit Notes |
| :--- | :--- | :--- | :--- |
| **2H Staff** | **`Enchant 2H Weapon - Spellblasting [ench=7662 / sp=1219580]`** | **`+65` Spell Power** | **`3/3` `#1` logs** (`Soulrip Staff` & `Elemental Mage Staff`). *(Note: `Grand Arcanist [ench=7941]` sims high only in future phases / higher tiers if available; `Spellblasting` is Phase 1 standard.)* |
| **1H Weapon** | `Enchant Weapon - Revelation [ench=8217 / sp=1248805]` | Non-crits can proc `+100%` crit on next non-periodic spell (diminishes with higher crit) | Use on 1H (`Eventide Blade`, `Astralthorn Dagger`); scales best with lower crit gear and crits direct hits of `Fireball`/`Pyroblast`. |
| **Off-Hand** | `Enchant Off-Hand - Wisdom [ench=7661 / sp=1219579]` | `+6` Intellect, `+5` Spirit | Mandatory if running 1H+OH. |
| **Head** | `Arcanum of Focus [ench=2544 / item=18330]` **or** `Arcanum of Rapidity [ench=2543]` | `+8` SP **or** `+1%` Haste | **`3/3` `#1` logs use `Focus [2544]`** (`+8` SP); `Rapidity [2543]` (`+1%` Haste) is competitive/BiS if accessible (`Libram of Rapidity`). |
| **Neck** | **`Enchant Necklace - Spell Power [ench=8218 / sp=1249057]`** | **`+6` Spell Power** | **`3/3` `#1` logs** — classic Forever enchant, frequently forgotten by new players! |
| **Shoulders** | Resistance / ZG (none in P1 base; `+5` Nature Res `[ench=2486]` on `Wild King #1`) | Utility resist | No P1 caster DPS shoulder enchant. |
| **Back** | `Enchant Cloak - Subtlety [ench=2621]` *(or `+5` All Res `[ench=1888]`)* | `-2%` Threat | `Wild King #1` ran `+5` All Res `[1888]`; `Subtlety` helps threat-tight Fireball builds (`0/3 Burning Soul`). |
| **Chest** | **`Mystic Rugged Armor Kit [ench=8492 / item=252487]`** | **`+6` Spell Power, `+40` Armor** | **`3/3` `#1` logs!** Replaces Vanilla `+4 All Stats`. |
| **Wrists** | **`Enchant Bracer - Greater Spellpower [ench=7665 / sp=1220624]`** | **`+16` Spell Power** | **`3/3` `#1` logs!** Huge Forever upgrade over Vanilla `+7` Int. |
| **Hands** | **`Mystic Rugged Armor Kit [ench=8492 / item=252487]`** **or** `Enchant Gloves - Minor Haste [sp=13948]` | **`+6` SP, `+40` Armor** or `+1%` Haste | **`3/3` `#1` logs** & `raidFire.gear.json` run `Mystic Rugged Armor Kit [8492]` (very close with `Minor Haste`). |
| **Legs** | `Arcanum of Focus [ench=2544 / item=18330]` **or** `Arcanum of Rapidity [ench=2543]` | `+8` SP **or** `+1%` Haste | **`3/3` `#1` logs use `Focus [2544]`** (`Mystic Rugged Armor Kit [8492]` is budget `+6` SP). |
| **Feet** | `Mystic Rugged Armor Kit [ench=8492]` **OR** `Enchant Boots - Speed [ench=8737 / sp=1328948]` | `+6` SP, `+40` Armor **OR** `+8%` Move Speed | **`2/3` `#1` logs (`Bandalar`, `Council`) run `Speed [8737]`** for AoE positioning; `Wild King #1` & sim run `Mystic Rugged [8492]`. |

### Weapon Imbues & Consumables Stack Rules (Verified from `docs/consumables.md` & `#1` Logs)

1. **Dual Temporary Weapon Imbues (STAVES ONLY!):**
   - **Slot 1 (Oil):** **`Wizard Oil [item=20750 / sp=25121]`** (`+24` SP, `30 min`) — stacks with permanent weapon enchants (`3/3` `#1` logs!).
   - **Slot 2 (Staff Imbue Scroll):** **`Scroll of Imbue Greater Flame [item=277500 / sp=1302311]`** (`+20` Fire SP, `1 hr`, **`Requires Staves`**) — **stacks simultaneously WITH `Wizard Oil` on a Staff** (`+44` SP total temporary imbue, verified in `presets.ts` `FireBuild`!). *(1H weapons cannot use `Scroll of Imbue Greater Flame`.)*
2. **Flask (1 Active — Stacks with ALL Elixirs):**
   - **`Flask of Supreme Power [item=13512]` → `Supreme Power [sp=17628]`** (`+150` SP, `2h`) — **100% (`3/3`) of `#1` logs!**
   - *Red Flag:* Never run `Flask of Distilled Wisdom [sp=17627]` (`+2,000` Mana) or Hyjal `Natural` flasks (`-125+` SP loss!).
3. **Elixirs (Stack Across Distinct Exclusive Groups — `docs/consumables.md`):**
   - **All-School SP (`13/126`):** **`Greater Arcane Elixir [item=13454 / sp=17539]`** (`+35` SP, `1h`) — `3/3` `#1` logs.
   - **Fire SP (`13/4`):** **`Elixir of Fire Power [item=6373 / sp=7844]`** (`+10` Fire SP, `1h`) — **STACKS with `Greater Arcane Elixir` (`2/3` `#1` logs)!** Never skip this!
   - **Crit Group (`290/0` — Pick ONE only):** **`Elixir of the Mongoose [item=13452 / sp=17538]`** (`+25` Agi, `+2%` **All** Crit — `Bandalar #1` & `Wild King #1`) **OR** `Elixir of the Whale [item=250348 / sp=1250981]` (`Council #1` & sim) / `Owl [250337]` / `Sages [250338]` / `Grizzly [250351]`. Because `Arcane Brilliance [sp=23028]` overwrites Owl/Sages Intellect and `Prayer of Spirit` overwrites Spirit under Forever's `ElixirStat` rules, **pick whichever of the five is cheapest** (or `Mongoose` for bonus armor/dodge).
   - **Mana Regen (`85/0`):** **`Greater Mageblood Elixir [item=250341 / sp=1250948]`** (`+20` MP5, `1h`) — stacks with all of the above (`Council #1`).
   - **Health/Armor:** `Elixir of the Phalanx [item=250329 / sp=1250920]` (`+400` HP, `+500` Armor — `Wild King #1`).
   - **Zanza & Familiar (Both Stack with Elixirs & `Arcane Brilliance`!):** **`Cerebral Cortex Compound [item=8423 / sp=10692]`** (`+25` Int, `1h`) + **`Scroll of Cat Familiar [item=277493 / sp=1302303]`** (`+12` Int, `stacks_with_elixirs`, verified in `docs/consumables.md`!).
4. **Stat Food (`Well Fed` Verification Trap!):**
   - **`Baked Salmon [item=13935]` / `Lobster Stew [item=13933]`** → **`Well Fed [sp=1249520]` (`+28` Spell Power)** — **`3/3` `#1` logs!**
   - **WCL Trap:** Always verify **`Well Fed [sp=1249520]`** is present, NOT **`Well Fed XP Boost [sp=1243969]`** alone!
   - **Note on `Dragonbreath Chili [item=12217]`:** In `docs/consumables.md`, `Dragonbreath Chili` (`sp=15852`) **procs ONLY on melee hits** — useless for Fire Mage; never flag a Fire Mage for omitting it!
5. **Combat Potions, Runes & Explosives:**
   - **Standard Bosses (`<3:30`):** **`Major Spellblasting Potion [item=250937 / sp=1251932]`** (`+47` SP for `30s`, `2m` CD — `1×` Bandalar `#1`, `2×` Wild King `#1`!).
   - **Elemental Bosses (`Ancient of Decay`, `Old Gloomlurker`):** **`Potion of Elemental Purging [item=250954 / sp=1252558]`** (**`+105` SP vs. Elementals for `5 min`**, `2m` CD — **pre-pop `2 min` before pull** if raid pacing permits so you have `+105` SP for `3 min` AND can still drink `Major Spellblasting Potion` at pull!).
   - **Heavy AoE / Endurance (`Council`, `Umbrinoth`):** **`Major Mana Potion [item=13444 / sp=17531]`** (`1,350–2,250` mana — `2×` on `Council #1`).
   - **Shared `2m` Conjured/Rune CD:** **`Mana Ruby [item=8008 / sp=10058]`** (`1,000–1,200` mana — **`3/3` `#1` logs!**) → **`Dark Rune [item=20520]` / `Demonic Rune [item=12662]`** (`900–1,500` mana) on fights `>2:30`.
   - **Explosives (Used on **`3/3`** `#1` Logs!):** **`Goblin Sapper Charge [item=10646 / sp=13241]`** (off-GCD Fire AoE — **procs `Ignite` on enemy crits!** Used on ALL `3/3` `#1` logs, `11.4k` dmg on `Council #1`!) + **`Scroll of Greater Cryoblast [item=277499 / sp=1302309]`** (`0.5s` cast, `30 yd`, `5 yd` AoE, `60s` explosive CD — used on ALL `3/3` `#1` logs, `6.8k` dmg on `Council #1`!).

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (20-Man — All 13 Bosses, `2026-12-30` Top-20)

> **Zone Rule:** Hyjal Summit counts as a **Forest/Grassland** biome — **`Jewel of the Guard Captain [item=270225]` (H)** / **`Cleansed Vilebranch Icon [item=270276]` (A)** (`+24` SP + `0.5%` Crit) are active on **all 13 bosses (`168/260 = 64.6%` Top-20)**!

| Boss (`WCL ID`) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents | Top Trinkets (`n/20`) | Fight-Specific Tips, Cheese & Spec-Swap Notes |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Bandalar, Summit Guardian** (`3337`) | **`1,362.9`** | `1,292.5` | `2:01` | **`17/31/3` (`16/20`, `#1`!)**, `12/36/3` (`2`), `16/32/3` (`1`) | `Eye` (`11`), `Weakness` (`10`), `Forest Icon` (`11`), `Draconic` (`6`) | **Add-wave `AE` + `Scorch` hybrid (`#9/23` spec; Arcane leads at `1,527` med).** `#1` (`17/31/3` Scorch, `8/8 T0.5`, `Soulrip`) dealt **`36.9%` (`502` DPS) via `22× Arcane Explosion`** + `2× Blast Wave` (`86` DPS) + `Sapper` + `Cryoblast` on add waves, and `Scorch`/`Pyro`/`FB` on Bandalar! |
| **Ancient of Decay** (`3344`) | **`1,214.7`** | `1,111.2` | `1:09` | **`17/31/3` (`14/20`, `#1`!)**, `16/32/3` (`5/20`), `15/33/3` (`1`) | `Forest Icon` (`12`), `Weakness` (`11`), `Eye` (`9`), `Draconic` (`5`), `Gloomlurker Eye` (`1`) | **Ultra-short `~69s` ELEMENTAL burn!** Pre-pop **`Potion of Elemental Purging [item=250954]` (`+105` SP vs Elementals)** 2m early if allowed, then stack `Major Spellblasting Potion` + `Combustion` + racial at `5/5` Scorch! `Astralthorn Dagger` & Skyborne `Elemental Insight` (`+5%`) shine. |
| **Time-Lost Battalion** (`3339`) | **`861.6`** | `818.8` | `2:37` | **`17/31/3` (`17/20`, `#1`!)**, `15/33/3` (`1`), `16/32/3` (`1`), `0/29/22` (`1`) | `Forest Icon` (`11`), `Eye` (`9`), `Weakness` (`8`), `Draconic` (`7`), **`Rune of the Dawn` (`3`, `#1`!)** | **Multi-target wave gauntlet (mix includes Undead — `#1` ran `Rune of the Dawn` + `Draconic`!).** `17/31/3` `Scorch` (`85%` adoption) excels on constant target swaps; hold `Blast Wave` + `AE` + `Sapper` for stacked wave spawns. |
| **Sylvestris and Stormwraith** (`3340`) | **`999.7`** | `948.6` | `2:36` | **`17/31/3` (`16/20`, `#1`!)**, `15/33/3` (`2`), `16/32/3` (`2`) | **`Forest Icon` (`15/20`)**, `Eye` (`9`), `Weakness` (`6`), `Prism` (`4`), **`Wild God's Blessing` (`3`)** | **2-target Elf + Beast boss!** Swap `Wild God's Blessing [item=291869]` (`+53` SP vs Beasts) / `Webwoven Sash` if burning Stormwraith, or `Prism of Duality` (`3×` vs Elves) on Sylvestris. `2:36` kill = **2× `Major Spellblasting Potion`** (`0:05` & `2:05`)! |
| **Priestess of the Eclipse** (`3341`) | **`1,090.4`** | `950.1` | `1:35` | `17/31/3` (`17/20`), `16/32/3` (`2`), **`#1 = 15/33/3`** | **`Forest Icon` (`14/20`)**, `Weakness` (`9`), `Eye` (`9`), `Prism` (`4`), `Draconic` (`3`) | **Fast `~95s` Elf burn (`Anara Chillwind`)!** `15/33/3` Fireball took `#1` (`1,090.4` DPS, nearly tying Arcane `#1` `1,095.4`!) via fast kill + high `Pyroblast`/`Ignite` crit rolling. `Prism of Duality` procs deal **`3×` vs. Elves**; use `Fire Blast` / `Blink` to minimize `Lunar Cascade` movement loss. |
| **The Restoration of Ala'ro** (`3342`) | **`919.0`** | `865.4` | `2:47` | `17/31/3` (`14/20`), `16/32/3` (`4`), **`#1 = 15/33/3`** (`2/20`) | **`Forest Icon` (`14/20`)**, `Weakness` (`10`), `Eye` (`8`), `Draconic` (`6`) | **Multi-phase Elf fight (`2:47` = 2× `Spellblasting Pot`).** Keep `Fire Vulnerability` refreshed across add phases; use `Blast Wave` + `Fire Blast` on Elf adds without losing boss Scorch stacks. |
| **Tracker Stillwind** (`3343`) | **`1,055.7`** | `946.4` | `2:10` | `17/31/3` (`13/20`), **`16/32/3` (`4/20`, `#1`!)**, `15/33/3` (`2`) | **`Forest Icon` (`16/20`)**, `Weakness` (`10`), `Eye` (`6`), `Draconic` (`4`), `Prism` (`3`), `Dragonling` (`1`) | **Elf + Pet fight (`~2:10`).** `Prism of Duality` (`3×` vs Elves) excels; `Blink [sp=1953]` out of `Freezing Trap` / repositioning instantly so you don't drop `Arcane Blast` or `Fire Vulnerability`. |
| **Old Gloomlurker** (`3338`) | **`1,125.5`** | `1,005.5` | `1:50` | `17/31/3` (`16/20`), `16/32/3` (`3`), **`#1 = 15/33/3`** | **`Forest Icon` (`17/20`)**, `Weakness` (`10`), `Draconic` (`5`), `Eye` (`4`), `Gloomlurker Eye` (`2`), **`Arcanite Dragonling` (`#1`!)** | **ELEMENTAL sprint (`1:50`)!** **World `#1` popped `Arcanite Dragonling [item=16022]`** (`Flame Buffet` Fire vulnerability!) + `Cleansed Vilebranch Icon`. Pre-pop **`Potion of Elemental Purging` (`+105` SP vs Elementals)** + `Astralthorn Dagger` if owned! |
| **Gharalis the Abyssal** (`3345`) | **`921.6`** | `877.4` | `2:22` | **`17/31/3` (`17/20`, `#1`!)**, `16/32/3` (`2`), `15/33/3` (`1`) | **`Rune of the Dawn` (`18/20 = 90%`, `#1`!)**, `Forest Icon` (`13`), `Eye` (`5`), `Weakness` (`2`) | **UNDEAD BOSS — Mandatory `Rune of the Dawn [item=19812]` (`+46` SP)!** `Soulrip Staff` (`3×` proc vs Undead) & `Eventide Blade` (`+26` SP vs Undead) peak here. Undead `Will of the Forsaken` breaks fear cleanly. |
| **Kathris the Haunted** (`3346`) | **`1,154.9`** | `982.7` | `2:15` | **`17/31/3` (`19/20 = 95%`, `#1`!)**, `16/32/3` (`1`) | **`Rune of the Dawn` (`19/20 = 95%`, `#1`!)**, `Forest Icon` (`10`), `Eye` (`6`), `Draconic` (`2`) | **UNDEAD BOSS — Mandatory `Rune of the Dawn [item=19812]` (`95%` adoption)!** Use `Blink` / instant `Fire Blast` while repositioning for `Soul Tether`; `2:15` duration allows **2× `Major Spellblasting Potion`**. |
| **Council of Thorns** (`3347`) | **`2,054.8`** | `1,543.3` | `4:17` | **`17/31/3` (`17/20`, `#1`!)**, `16/32/3` (`2`), `18/30/3` (`1`) | `Forest Icon` (`12`), `Weakness` (`11`), `Draconic` (`7`), **`Smokey's Lighter` (`3/20 = 15%`!)**, `Prism` (`3`), `Eye` (`3`) | **Heavy Plant AoE (`#9/23` spec; Arcane `2,035` & Frost `1,690` lead med).** `#1` (`17/31/3` w/ `3/3 Arcane Resilience` + `Speed` boots!) cast **`48× Arcane Explosion` (`57.3%` = `1,177` DPS!)**, **`7× Flamestrike` (`15.0%` = `309` DPS!)**, **`4× Cone of Cold` (`126` DPS)**, `1× Blast Wave`, `Sapper` (`11.4k`!), `Cryoblast` (`6.8k`), **`2× Major Mana Potion`**, `1× Evocation`, `1× Mana Ruby` + `Robe of Archmage`! Equip **`Smokey's Lighter [item=13171]` (`2×` dmg vs Plants)** and exploit `Astral Weakness` (`AE`!) & `Emerald Weakness` windows! |
| **Nythus the Dreambound** (`3348`) | **`1,203.4`** | `1,131.8` | `2:58` | **`17/31/3` (`16/20`, `#1`!)**, `16/32/3` (`3`), `15/33/3` (`1`) | **`Draconic Infused Emblem` (`15/20 = 75%`, `#1`!)**, `Forest Icon` (`12`), `Weakness` (`7`), `Eye` (`4`) | **DRAGONKIN BOSS — Mandatory `Draconic Infused Emblem [item=22268]` (`+70` SP proc vs Dragonkin!)** + `Band of the Bound Wyrm` (`+28` SP vs Dragonkin!). `Blink` immediately out of `Crushing Brambles [sp=1271000]`; `2:58` allows **2× `Major Spellblasting Potion`** (`0:05` & `2:10`). |
| **The Wild King** (`3349`) | **`1,036.8`** | `911.2` | `3:23` | `17/31/3` (`13/20`), `16/32/3` (`5/20`), **`#1 = 15/33/3`** (`2/20`) | `Weakness` (`12`), `Forest Icon` (`11`), `Eye` (`9`), `Draconic` (`4`, `#1`!), `Prism` (`4`) | **Fire `#1` (`1,036.8`) BEATS Arcane `#1` (`995.9`)!** `#1` (`Bas Blue`, `15/33/3` Fireball + `Blast Wave`, `Elemental Mage Staff`) kept `86.2%` `Arcane Blast`, `77.1%` `Heating Up`, `70.4%` `Pyro` DoT, `60.6%` `Fireball` DoT, `29× Fire Blast` (`9.3` CPM!), `10× Missile Barrage` (`37` missiles), `3× Blast Wave` on adds, `2× Blood Fury`, `2× Major Spellblasting Potion`, `Sapper` + `Cryoblast`, and `2× Innervate`! **Spread for `Chain Lightning [sp=1269904]`!** |

### The Barrow Deeps (10-Man — All 9 Bosses, `2026-12-30` Top-20)

> **Zone Rule:** The Barrow Deeps is **NOT** a Forest/Grassland zone! Unequip `Jewel of the Guard Captain` / `Cleansed Vilebranch Icon` (`+8` SP only here!) and run **`Weakness Analyzer [item=272438]` (`67.2%`)** + **`Eye of the Beast [item=13968]` (`51.7%`)** / **`Draconic Infused Emblem [item=22268]` (`35.6%`)** / **`Prism of Duality [item=278304]` (`17.8%`)** / boss-type slayers!

| Boss (`WCL ID`) | `#1` DPS | Top-20 Med | Med Dur | Dominant Talents | Top Trinkets (`n/20`) | Fight-Specific Tips, Cheese & Spec-Swap Notes |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Well of Sorrow** (`3483`) | **`1,402.2`** | `1,301.5` | `2:06` | `17/31/3` (`11/20`), **`16/32/3` (`6/20`, `#1`!)**, `0/29/22` (`1`), `13/35/3` (`1`), `12/36/3` (`1`) | `Eye` (`13`), `Weakness` (`13`), `Draconic` (`4`), `Forest Icon` (`5` — trap!), `Prism` (`2`), `Briarwood` (`2`) | **Multi-target add feast (`1,302` med — nearly ties Arcane `1,323`!).** Drop `Flamestrike` + `Blast Wave` + `Arcane Explosion` + `Sapper` on stacked waves; maintain `Scorch` + `Fire Blast` → `Pyroblast` on primary target. *(Note: `5/20` left Forest Icons on by mistake!)* |
| **Khalith the Dreadspinner** (`3489`) | **`1,015.0`** | `957.1` | `2:07` | **`17/31/3` (`16/20`, `#1`!)**, `16/32/3` (`4/20`) | `Weakness` (`9`), **`Wild God's Blessing` (`7/20 = 35%`)**, `Draconic` (`7`), `Prism` (`6`, `#1`!), `Eye` (`6`) | **BEAST + `Coiled Gallows` hard-swap!** Equip **`Wild God's Blessing [item=291869]` (`+53` SP vs Beasts)** + `Webwoven Sash [item=278659]` (`+28` SP vs Beasts). Save instant `Fire Blast` + `3× HU Pyroblast` to delete `11.6k` `Coiled Gallows` instantly; `Blink` kites `Fixate` cleanly! |
| **Amethrax** (`3484`) | **`1,008.9`** | `945.3` | `2:03` | `17/31/3` (`16/20`), `16/32/3` (`2`), **`#1 = 15/33/3`**, `12/36/3` (`1`) | **`Weakness` (`16/20`)**, `Eye` (`11`), `Draconic` (`7`, `#1`!), `Prism` (`3`) | **Clean `~2:03` ST burn (`15/33/3` Fireball `#1`).** Pre-cast `Pyroblast`, `5× Scorch` → `Combustion` + `Major Spellblasting Potion` + racial; push max `Fire Blast` CPM (`~9+`). |
| **Elder Tangleclaw** (`3486`) | **`1,181.1`** | `1,032.2` | `2:27` | **`17/31/3` (`16/20`, `#1`!)**, `16/32/3` (`4/20`) | `Eye` (`12`, `#1`!), `Weakness` (`12`), `Draconic` (`8`, `#1`!), `Briarwood` (`3`) | **High-uptime cleave/ST (`~2:27` = 2× `Spellblasting Pot`).** Watch pull threat (Arcane's `-30%` `Arcane Subtlety` pulls ahead if Fire skips `Burning Soul` — `17/31/3` `3/3 Burning Soul` shines here!). |
| **Chillhowl** (`3491`) | **`1,169.0`** | `971.6` | `1:23` | **`17/31/3` (`12/20`, `#1`!)**, `16/32/3` (`5/20`), `15/33/3` (`2`), `12/36/3` (`1`) | `Weakness` (`13`), `Eye` (`12`), `Draconic` (`5`), **`Wild God's Blessing` (`3`, `#1`!)**, **`Arcanite Dragonling` (`#1`!)** | **Fast `~83s` BEAST sprint — Fire `#1` (`1,169.0`) BEATS Arcane `#1` (`1,143.3`)!** World `#1` stacked **`Arcanite Dragonling` + `Wild God's Blessing` (`+53` SP vs Beasts)**! Pop `Frost Ward [sp=28609]` proactively to absorb Frost damage without cast pushback. |
| **Torment of the Sayaad** (`3485`) | **`917.5`** | `804.4` | `2:00` | **`17/31/3` (`13/20`, `#1`!)**, `16/32/3` (`4`), `15/33/3` (`3`) | **`Weakness` (`16/20`, `#1`!)**, `Eye` (`8`), `Prism` (`6`, `#1`!), `Draconic` (`6`), `Left Tusk` (`1`) | **DEMON boss (`Darlissa`)!** `Left Tusk of Umbrinoth [item=278990]` (`368–416` Shadowflame proc vs Demons) activates here. Undead `Will of the Forsaken` breaks Charm/Fear; `Counterspell` / `Polymorph` utility if assigned. |
| **Del'lynar Songwood** (`3487`) | **`818.0`** | `732.9` | `2:37` | **`17/31/3` (`15/20`, `#1`!)**, `16/32/3` (`4`), `18/30/3` (`1`) | **`Weakness` (`15/20`, `#1`!)**, `Eye` (`13`), `Draconic` (`7`), `Prism` (`3`, `#1`!) | **Elf boss + phase/movement downtime!** **`Prism of Duality` (`3×` proc dmg vs Elves) won `#1`!** `17/31/3` `1.5s` `Scorch` minimizes interrupted casts during movement; pre-cast `Pyroblast` on boss re-engage and hold `Fire Vulnerability` across short transitions (`30s` duration!). |
| **Sonya Darkhallow** (`3490`) | **`724.3`** | `650.6` | `4:42` | **`17/31/3` (`15/20`, `#1`!)**, `16/32/3` (`3`), `12/36/3` (`2`) | **`Weakness` (`17/20`, `#1`!)**, `Eye` (`13`, `#1`!), `Draconic` (`5`), `Prism` (`3`) | **Long `~4:42` Elf/Humanoid endurance — Fire `#1` (`724.3`) BEATS Arcane `#1` (`714.0`)!** Swap Humanoid BiS (`Vest of Unshackled Beasts` + `Footpads of Final Judgment`) & `Prism of Duality` (`3×` vs Elves). Plan **2× `Combustion`** (`0:10` & `3:15`), **2× `Major Spellblasting Potion`**, `Mana Ruby` + `Dark/Demonic Rune` + `Robe of the Archmage`, and `Evocation` during downtime! |
| **Umbrinoth** (`3488`) | **`1,160.5`** | `900.3` | **`8:00`** | `17/31/3` (`17/20`), `16/32/3` (`2`), **`#1 = 15/33/3`** | **`Draconic Infused Emblem` (`15/20 = 75%`, `#1`!)**, `Weakness` (`10`, `#1`!), `Eye` (`5`), `Prism` (`5`), **`Chained Essence` (`2`)** | **8-Minute Demon Endurance + `Nether Tear` Add Waves!** Mandatory Fire Resistance (`Draconic Infused Emblem` gives `+15` FR + constant AoE procs + `Fire Ward [sp=10225]` on CD!). **`Blast Wave` + `Flamestrike` + `AE` + `Sapper` + `Chained Essence`** melt `Fel Imp` (`1:31`), **`Felhunter` (`4:42` — priority kill to prevent `24k` `Fel Infusion` heals!)**, and `20%` triple-portal waves. Plan **2–3× `Combustion`**, **`Mana Ruby` + `Dark/Demonic Runes` on `2m` CD**, `Major Mana Potion` if needed, and `Evocation` between waves! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Every Stage 2 Fire Mage analyst **MUST** audit these 11 concrete failure modes against `0.01s` combat log events:

1. **Dropped or Missing Personal `Fire Vulnerability [sp=22959]` (`Improved Scorch`):**
   - Because `Improved Scorch` is **strictly personal** on Classic+ Forever, check that the mage opens with `5× Scorch` and maintains **`>90%` uptime at `5` stacks** on every ST boss. Missing stacks costs up to **`-15%` Fire damage AND `-3%` `Fire Power`**!
2. **Low `Fire Blast [sp=10199]` CPM or Overcapping `Heating Up [sp=400625]`:**
   - `Fire Blast` has a `6.0s` CD (`2/2 Imp FB`, `35 yd` range) and guarantees `1` (`2` on crit) `Heating Up` stacks. Target **`8.0–9.3` CPM** on single-target (`Wild King #1` hit **`9.3` CPM** = `29` casts in `188s`!). Also audit `0.01s` timestamps for:
     - Casting `Fire Blast` while ALREADY sitting at `3` stacks of `Heating Up [sp=400625]` (wastes guaranteed stacks!).
     - Casting `Pyroblast [sp=18809]` at `< 3` stacks of `Heating Up` mid-fight (`3.0s–4.5s` slow boulder!).
     - Hardcasting `Fireball` when `Fire Blast` has `< 3.0s` CD remaining (delaying `Fire Blast` instead of weaving `Scorch`).
3. **Forgotten `Arcane Blast [sp=1239700]` Maintenance (or Over-Stacking to 2+!):**
   - Verify **`Arcane Blast [sp=1337226 / 400573]`** buff uptime (`#1` Wild King = **`86.2%`**, `17` casts = `5.4` CPM). Letting it drop forfeits **`+50` ALL-school SP** AND `40%` `Missile Barrage` procs! Conversely, stacking `Arcane Blast` to `2–4` stacks in Deep Fire quadruples its mana cost and destroys mana sustainability.
4. **Clipped `Missile Barrage [sp=400589]` Channels or Unspent Procs:**
   - Every `Missile Barrage` proc (`0` mana, `2.5s` channel) must fire all **`5` `Arcane Missiles [sp=10274]`**. Check `AM missiles / MB procs` — ratios well below `4.0` (`Wild King #1` = `3.7` across `10` procs due to target death/movement) indicate habitual early clipping for `Fire Blast`, throwing away free `0.286` SP-coeff missiles!
5. **False-Positive Trap — Phase 1 Spell Ranks (`Fireball R11` & `Arcane Missiles R7`):**
   - **NEVER flag `Fireball R11 [sp=10151]` or `Arcane Missiles R7 [sp=10212 / 10274]` in Phase 1** (`R12 [25306]` and `R8 [25345]` are AQ20 book ranks!). **DO flag** accidental sub-max casts of `Scorch` (`!= 10207`), `Fire Blast` (`!= 10199`), `Pyroblast` (`!= 18809`), `Blast Wave` (`!= 13021`), `Flamestrike` (`!= 10216`), or `Arcane Explosion` (`!= 10202`).
6. **Suboptimal Talent Builds — FFB (`0/29/22`) or Skipping `Arcane Subtlety` (`12/36/3`):**
   - Flag **`0/29/22` Frostfire Bolt** (`-63` DPS in sim, `0.45%` live Top-20, loses `15` Spell Piercing + `Arcane Blast` + `Combustion` + 1 `Fire Power` stack) unless the guild specifically required `Ice Block`.
   - Flag **`12/36/3`** (skipping `Arcane Blast` `1/1`) and remind Fireball players (`16/32/3` / `15/33/3`) that **`17/31/3` Scorch (`0/5 Accel`, `3/3 Burning Soul`, `1/1 Blast Wave`, `2/3 Arcane Med`)** is the `76.4%` live Top-20 standard whenever threat, pushback, movement, or AoE waves matter!
7. **Poor `Combustion [sp=11129 / 28682]` Timing or Missed Uses:**
   - Verify `Combustion` is popped **AFTER** `5/5` `Fire Vulnerability` is active (never on pull at 0 Scorch stacks!), ideally aligned with `Major Spellblasting Potion` + racial + `2–3` `Heating Up` stacks, and never wasted on `Flamestrike` ground ticks on single-target bosses. On `3:30+` fights (`Council`, `Sonya`, `Umbrinoth`), audit **`2+` casts** (`3m` CD!).
8. **Missing `Elixir of Fire Power [sp=7844]`, Missing Dual Staff Imbue (`Wizard Oil` + `Imbue Greater Flame`), Wrong Flask, or `Well Fed XP Boost` Trap:**
   - Verify exact buff IDs on every boss:
     - **`Supreme Power [sp=17628]`** (flag `Distilled Wisdom [sp=17627]` or Natural flasks!)
     - **`Greater Arcane Elixir [sp=17539]`** (`+35` SP) **AND `Fire Power [sp=7844]`** (`+10` Fire SP — stacks!)
     - Exactly **ONE** Crit Elixir (`Mongoose [sp=17538]` / `Whale [sp=1250981]` / `Owl [sp=1250940]` / `Sages` / `Grizzly`)
     - **`Well Fed [sp=1249520]`** (`+28` SP — NOT `Well Fed XP Boost [sp=1243969]` alone!)
     - **`Wizard Oil`** AND (on Staves) **`Scroll of Imbue Greater Flame [item=277500]`** (`+20` Fire SP, staff-only!).
9. **Missing Boss-Type Trinket & Potion Swaps:**
   - **Hyjal Undead (`Gharalis`, `Kathris`):** Missing **`Rune of the Dawn [item=19812]`** (`92.5%` Top-20 adoption!).
   - **Hyjal Elemental (`Ancient of Decay`, `Old Gloomlurker`):** Missing **`Potion of Elemental Purging [item=250954]`** (`+105` SP vs Elementals for `5 min`!).
   - **Hyjal General vs. Barrow Deeps:** Missing Forest Icon (`Jewel [270225]` / `Vilebranch [270276]`) in Hyjal (`64.6%` Top-20), **OR leaving Forest Icon equipped in Barrow Deeps** (`10.6%` error rate — drops to `+8` SP!).
   - **Dragonkin / Beasts / Plants:** Missing `Draconic Infused Emblem` on `Nythus` (`75%`) & `Umbrinoth` (`75%`), `Wild God's Blessing` on `Khalith` (`35%`) / `Chillhowl`, or `Smokey's Lighter` (`2×` vs Plants) on `Council of Thorns`.
10. **Passive Single-Target Tunneling on `Bandalar`, `Council of Thorns`, `Well of Sorrow`, & Trash:**
    - Check **`Arcane Explosion [sp=10202]`**, **`Flamestrike [sp=10216]`**, **`Blast Wave [sp=13021]`**, **`Cone of Cold [sp=10161]`**, **`Goblin Sapper Charge [sp=13241]`**, and **`Greater Cryoblast [sp=1302309]`** counts on `4+`-target waves! `Council #1` dealt `78.4%` of his `2,054.8` DPS from `AE + Flamestrike + CoC + Blast Wave` alone, and `Bandalar #1` dealt `43.2%` from `AE + Blast Wave`.
11. **Missing `Mage Armor [sp=22783]`, Unused Off-GCD Mana Tools, or Unenchanted Forever Slots:**
    - Verify `Mage Armor [sp=22783]` `100%` uptime (flag `Ice Armor` on raid bosses — forfeits `50%` combat Spirit regen!).
    - Flag channeling `Evocation [sp=12051]` while **`Mana Ruby [sp=10058]`**, **`Robe of the Archmage [sp=18385]`**, or **`Dark/Demonic Rune`** went unused, or drinking `Major Mana Potion` on `<2:30` ST bosses where **`Major Spellblasting Potion [sp=1251932]`** should be used `1–2×`!
    - Check gear enchants for missing Classic+ Forever slots: **`Enchant Necklace - Spell Power [ench=8218]`**, **`Mystic Rugged Armor Kit [ench=8492]`** (Chest/Hands/Feet), **`Enchant Bracer - Greater Spellpower [ench=7665]`**, and **`Enchant 2H Weapon - Spellblasting [ench=7662]`** (`+65` SP).
