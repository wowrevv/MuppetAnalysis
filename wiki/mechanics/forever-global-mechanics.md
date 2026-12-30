# Classic+ Forever Global Mechanics, Racials & WCL Forensics Reference

> **Scope:** Authoritative engine-level specification for **World of Warcraft: Forever** (`Patch 1.60.1`, Phase 1: [Hyjal Summit](../bosses/hyjal-summit.md) & [The Barrow Deeps](../bosses/barrow-deeps.md)).  
> **Sources Triangulated:** Classic+ Forever game spell database & simulator core (`wowsims/forever`, commit `3fd7059`), Wowhead Forever guides, and live `forever.warcraftlogs.com` Top-20 / `#1` combat logs (`6,148` physical/hybrid parses + full Hyjal & Barrow Deeps speedrun logs).  
> **Companion Pages:** [Consumables & Enchants (`sp=` / `ench=` Ledger)](./consumables-and-enchants.md) · [Sim APL Repository](../apls/README.md) · [Hyjal Summit](../bosses/hyjal-summit.md) · [The Barrow Deeps](../bosses/barrow-deeps.md)

---

## 1. Classic+ Forever Custom Racials & Best Race-Class Combinations

Classic+ Forever **removes all 2004 Vanilla weapon-skill racials** (`Human` Sword/Mace, `Orc` Axe, `Dwarf` Gun, `Troll` Bow), introduces **two faction-split Skyborne Elf sub-races** (`High Order Skyborne` for Alliance, `Windshaper Skyborne` for Horde), unlocks **six new race-class combinations** (including cross-faction **Dwarf Shaman** and **Undead Paladin**), and rebalances every PvE racial to sit within roughly `0.5%–1.5%` on neutral targets.

### 1.1 Available Class-Race Combinations (Patch 1.60.1)

*Bold **NEW** marks combinations unlocked in Classic+ Forever. Note that Skyborne Mage is **Alliance-only** (`High Order Skyborne`) while Skyborne Shaman is **Horde-only** (`Windshaper Skyborne`).*

| Class | Human (A) | Dwarf (A) | Night Elf (A) | Gnome (A) | High Order Skyborne (A) | Orc (H) | Undead (H) | Tauren (H) | Troll (H) | Windshaper Skyborne (H) | Class Weapon / Dual-Wield Changes vs. 2004 Vanilla |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Warrior** | Yes | Yes | Yes | Yes | **NEW** | Yes | Yes | Yes | Yes | **NEW** | Standard weapon proficiencies; can Dual-Wield |
| **Paladin** | Yes | Yes | — | — | — | — | **NEW** *(custom mount)* | — | — | — | Horde Paladin unlocked via Undead |
| **Hunter** | **NEW** | Yes | Yes | — | **NEW** | Yes | — | Yes | Yes | **NEW** | Can Dual-Wield; `Ranged` deadzone `5–11.67 yd` |
| **Rogue** | Yes | Yes | Yes | Yes | **NEW** | Yes | Yes | — | Yes | **NEW** | **Can wield 1H Axes**; can Dual-Wield |
| **Priest** | Yes | Yes | Yes | **NEW** | — | — | Yes | — | Yes | — | `Fear Ward [sp=6346]` baseline for all races |
| **Shaman** | — | **NEW** | — | — | — | Yes | — | Yes | Yes | **NEW** *(Horde)* | Alliance Shaman via Dwarf; **cannot Dual-Wield (2H only)** |
| **Mage** | Yes | — | — | Yes | **NEW** *(Alliance)* | **NEW** | Yes | — | Yes | — | Standard caster proficiencies |
| **Warlock** | Yes | — | — | Yes | — | Yes | Yes | — | **NEW** | — | Standard caster proficiencies |
| **Druid** | — | — | Yes | — | **NEW** | — | — | Yes | — | **NEW** | **Can wield Polearms**; custom `Feral Combat Skill` in forms |

---

### 1.2 Complete Custom Racial Ledger (Verified Spell IDs & Engine Behavior)

#### Skyborne Elves (Alliance: High Order · Horde: Windshaper)

| Sub-Race | Racial Ability | Exact `sp=` ID | Cooldown / Cast | Verified Effect & Engine Rules |
| :--- | :--- | :---: | :---: | :--- |
| **Both Skyborne** | **Wind Blessed** *(Passive)* | `[sp=1259710]` | Passive | **`+2%` Melee, Ranged, and Spellcasting Haste** (multiplicative `1.02×` AttackSpeed and CastSpeed). |
| **Both Skyborne** | **Elemental Insight** *(Passive)* | `[sp=1259707]` | Passive | **`+5%` damage dealt versus Elementals** (damage multiplier only; does not add extra crit damage multiplier). |
| **Both Skyborne** | **Walk on Air** | `[sp=1259416]` | `1.5m` CD / Instant | Controlled downward air glide for `10s`. |
| **High Order (A)** | **Read Leyline** → *Energized* | `[sp=1259705]` → `[sp=1270842]` | `2m` CD / `0.5s` cast (GCD) | **`+50%` Health & Mana regeneration for `15s`** (multiplies Mana regen speed; scales Spirit HP regen in combat only under in-combat Spirit regen effects). Casting at an open-world Ley Line grants `Attuned` (`+100%` for `1h`), **stripped upon entering a raid**. **Cannot be cast during `Innervate [sp=29166]`**, and receiving `Innervate` immediately terminates `Energized`. |
| **Windshaper (H)** | **Skysight** → *Elemental Blessing* | `[sp=1259686]` → `[sp=1259688]` | `2m` CD / `0.5s` cast (GCD) | **`+15%` movement and mounted speed** (`30s` tooltip; `15s` in sim build). Casting at an elemental convergence grants `Charged` (`+30%` for `1h`), **stripped upon entering a raid**. |

#### Alliance Racials

| Race | Racial Ability | Exact `sp=` ID | Cooldown / Cast | Verified Effect & Engine Rules |
| :--- | :--- | :---: | :---: | :--- |
| **Human** | **Ruthless** *(Passive)* | `[sp=20597]` | Passive | **`+1%` Physical, Ranged, and Spell Critical Strike Chance** (replaces Vanilla Sword/Mace Specialization). |
| **Human** | **The Human Spirit** *(Passive)* | `[sp=20598]` | Passive | **`+10%` total Spirit** (multiplicative `1.10×`, scales `Spiritual Guidance` Priests & mana regen). |
| **Human** | **Will to Survive** | `[sp=1259718]` | `3m` CD / Instant | Instantly removes all Stun effects. |
| **Human** | **Perception** | `[sp=20600]` | Active | Increases stealth detection for `20s`. |
| **Dwarf** | **Artisan's Precision** *(Passive)* | `[sp=1259719]` | Passive | **`+1%` Physical, Ranged, and Spell Hit Chance** (replaces Vanilla Gun Specialization; saves `10` Hit Rating or 1 Hit talent point). |
| **Dwarf** | **Big Game Hunter** *(Passive)* | `[sp=1259721]` | Passive | **`+5%` damage dealt versus Beasts** (massive value in [Hyjal Summit](../bosses/hyjal-summit.md) & [The Barrow Deeps](../bosses/barrow-deeps.md)). |
| **Dwarf** | **Stoneform** | `[sp=20594]` | `3m` CD / On-GCD | Removes and grants immunity to Bleeds, Poisons, and Diseases + **`-10%` Physical damage taken** (`0.9×` multiplier) for `8s`. |
| **Dwarf** | **Find Treasure** | `[sp=2481]` | Toggle | Tracks nearby treasure concurrently with other tracking abilities. |
| **Night Elf** | **Elune's Light** | `[sp=1259799]` | `3m` CD / Off-GCD | **`+10%` Physical, Ranged, and Spell Critical Strike Chance for `15s`**. Stacks with all burst CDs & trinkets. |
| **Night Elf** | **Quickness** *(Passive)* | `[sp=20582]` | Passive | **`+1%` base Dodge** and **`+2%` movement speed** (`1.02×`); Rogues/Druids gain `+1` effective Stealth level. |
| **Night Elf** | **Shadowmeld** | `[sp=20580]` | `2m` CD (in combat) | Usable in combat (increases CD to `2m`) to drop threat / trigger stealth openers or combat drops. |
| **Night Elf** | **Wisp Spirit** *(Passive)* | `[sp=20585]` | Passive | `+75%` ghost movement speed on death. |
| **Gnome** | **Eureka!** | Rogue `[1259812]`<br>Warrior `[1259813]`<br>Mage `[1259817]`<br>Warlock `[1259821]`<br>Priest `[1259823]` | `2m` CD / Off-GCD | **`-10%` resource cost (Energy/Rage/Mana) and `+10%` damage for `8s`** (Priest `[1259823]` also boosts **healing** by `+10%`). **Critical Engine Rule:** Scopes via class spell masks to **non-periodic direct abilities** plus **Warlock & Priest channeled ticks** (`Mind Flay`, `Wrack`, `Drain Soul`) while active. Standard DoTs (`Corruption`, `Agony`, `SW:P`, `Rend`) receive **0%** bonus. |
| **Gnome** | **Expansive Mind** *(Passive)* | `[sp=20591]` | Passive | **`+5%` maximum primary resource**: `+5%` Mana (Mage/Warlock/Priest), **`105` Max Rage** (Warrior), or **`105` Max Energy** (Rogue)! |
| **Gnome** | **Engineering Specialization** | `[sp=20593]` | Passive | Increased Engineering skill / fewer device misfires. |
| **Gnome** | **Escape Artist** | `[sp=20589]` | Active | Brief immunity to Roots and Snares. |

#### Horde Racials

| Race | Racial Ability | Exact `sp=` ID | Cooldown / Cast | Verified Effect & Engine Rules |
| :--- | :--- | :---: | :---: | :--- |
| **Orc** | **Blood Fury** | `[sp=20572]` | `2m` CD / Off-GCD | **`+10%` Melee AP, Ranged AP, Spell Damage (all 6 magic schools), AND Healing Power for `15s`** (multiplicative `1.10×`, no healing-taken penalty!). |
| **Orc** | **Command** *(Passive)* | `[sp=21563]` | Passive | **`+5%` damage dealt by tamed Hunter & Warlock pets** (`1.05×`). **Does NOT apply to guardians** (Hunter summoned hawks, item-proc pets, etc.). |
| **Orc** | **Shatter Curse** | `[sp=1299026]` | `3m` CD / On-GCD | Removes/grants immunity to Curses & Banes + **`-5%` Magical damage taken** (`0.95×` across all 6 magic schools) for `8s`. |
| **Orc** | **Hardiness** *(Passive)* | `[sp=20573]` | Passive | Stun durations reduced by `20%` (replaces Vanilla RNG stun resist). |
| **Troll** | **Berserking** | `[sp=20554]` | `3m` CD / Off-GCD | **Flat `+10%` Attack Speed and Spellcasting Speed for `15s`** (`1.10×` multiplicative — no longer scales with missing health!). |
| **Troll** | **Beast Slaying** *(Passive)* | `[sp=20557]` | Passive | **`+5%` damage dealt versus Beasts**. |
| **Troll** | **Regeneration** *(Passive)* | `[sp=20555]` | Passive | `+20%` Health Regeneration (`1.20×`), with `20%` of out-of-combat HP regen continuing during combat. |
| **Troll** | **Rapid Regeneration** | `[sp=1260270]` | Active | Regenerates `50%` of maximum Health over `6s`; cancelled by movement, actions, or damage taken. |
| **Undead** | **Touch of the Grave** *(Passive)* | Melee `[1260189]`<br>Caster `[1260201]`<br>Drain `[1260198]` | `15s` ICD | Landed damaging attacks/spells proc Shadow drain `[sp=1260198]`: **`20%` proc chance for Warrior/Paladin/Rogue `[1260189]`**, **`30%` for all other classes `[1260201]`**. Deals **`4%` of Undead's max HP** as Shadow damage (ignores Shadow modifiers & downrank scaling) and heals for **`125%` of damage dealt (`5%` max HP)**. *(Note: Wowhead's general racial table still prints "up to 5%" damage; live Patch 1.60.1 spell data confirms `4%` dmg / `5%` heal and `20%`/`30%` split.)* |
| **Undead** | **Will of the Forsaken** | `[sp=7744]` | Active | Instantly removes Charm, Fear, and Sleep effects. |
| **Undead** | **Cannibalize** | `[sp=20577]` | Active | Restores `7%` Health AND **`7%` Mana** every `2s` for `10s` (`35%` HP/Mana total) from nearby Humanoid/Undead corpses. |
| **Undead** | **Underwater Breathing** | `[sp=5227]` | Passive | `+300%` breath duration. |
| **Tauren** | **Endurance** *(Passive)* | `[sp=20550]` | Passive | **`+5%` total Health** (`1.05×` — scales flat stamina/health buffs added later, including `Flask of the Titans`). |
| **Tauren** | **War Stomp** | `[sp=20549]` | `1.5m` CD | Stuns up to 5 enemies within melee range for `2s`. |
| **Tauren** | **Plainsrunning** | `[sp=1259918]` | Passive | Ramps `+2%` movement speed per stack while moving continuously, up to `+60%`. |
| **Tauren** | **Cultivation** | `[sp=20552]` | Passive | Grow bonus herbs without Herbalism. |

---

### 1.3 Best Race-Class Combinations (PvE Raid Performance)

*Because weapon-skill racials are gone, PvE DPS races for most specs sit within `~0.5%–1.5%` on neutral targets; creature-type passives (`Big Game Hunter`, `Beast Slaying`, `Elemental Insight`) overtake generic racials by `+4%–5%` on Beast or Elemental bosses.*

| Class | Role / Spec(s) | Alliance #1 (Runner-Up) | Horde #1 (Runner-Up) | Key Synergy & Spec Guide Links |
| :--- | :--- | :--- | :--- | :--- |
| **Warrior** | DPS ([Arms](../classes/warrior-arms.md) / [Fury](../classes/warrior-fury.md)) | **Night Elf** (`Elune's Light`) / **Gnome** (`Eureka!` + `105` Rage) | **Orc** (`Blood Fury` 2m CD) / **Windshaper Skyborne** (`+2%` Haste) | `Elune's Light` feeds `Impale`/`Deep Wounds`/`Flurry`; `Dwarf`/`Troll` dominate Beast bosses (`+5%`). |
| **Warrior** | Tank ([Protection](../classes/warrior-protection.md)) | **Dwarf** (`Stoneform` `-10%` phys + `+1%` Hit) / **Night Elf** (`+1%` Dodge) | **Tauren** (`+5%` total HP) / **Undead** (`Touch of the Grave` threat + leech) | `Tauren` max EHP; `Undead` `Touch of the Grave` scales directly off tank max HP (`~10–11k` HP → `~400+` Shadow drain/15s!). |
| **Paladin** | [Retribution](../classes/paladin-retribution.md) / [Protection](../classes/paladin-protection.md) | **Human** (`+1%` All Crit) / **Dwarf** (`+1%` Hit, `Stoneform`) | **Undead** *(only Horde race)* | Undead Prot/Ret gains free `Touch of the Grave` Shadow damage + self-heal scaling off tank/plate HP. |
| **Paladin** | [Holy](../classes/paladin-holy.md) | **Human** (`+1%` Spell Crit for `Illumination` + `+10%` Spirit) | **Undead** *(only Horde race)* | `Ruthless` directly fuels `Illumination` mana refunds on `Flash of Light`/`Holy Light`. |
| **Hunter** | [BM](../classes/hunter-beast-mastery.md) / [MM](../classes/hunter-marksmanship.md) / [SV](../classes/hunter-survival.md) | **Night Elf** (`Elune's Light` + `Rapid Fire`) / **Dwarf** (`+5%` Beasts, `+1%` Hit) | **Orc** (`+5%` Pet + `Blood Fury` — clear BM #1!) / **Troll** (`+5%` Beasts, `Berserking`) | Orc `Command` multiplies BM pet DPS (`+5%`); `Dwarf`/`Troll` crush Beast encounters in Hyjal/Barrow. |
| **Rogue** | [Assassination](../classes/rogue-assassination.md) / [Combat](../classes/rogue-combat.md) / [Subtlety](../classes/rogue-subtlety.md) | **Gnome** (`105` Energy + `Eureka!`) / **High Order Skyborne** (`+2%` Haste) | **Orc** (`Blood Fury`) / **Windshaper Skyborne** (`+2%` Haste) | Gnome APL pools to `>=90` Energy before `Eureka! [1259812]` for cheaper/harder-hitting finishers. |
| **Priest** | [Shadow](../classes/priest-shadow.md) | **Human** (`+1%` Crit, `+10%` Spirit) / **Gnome** (`Eureka!` boosts `Mind Flay`!) | **Undead** (`30%` proc `Touch of the Grave` — Sim #1 ST!) / **Troll** (`Berserking`) | `Eureka! [1259823]` boosts `Mind Blast` + `Mind Flay` ticks; `Undead` gains `~20–30` passive DPS + self-healing. |
| **Priest** | [Holy](../classes/priest-holy.md) / [Discipline](../classes/priest-discipline.md) | **Human** (`+10%` Spirit → `Spiritual Guidance`!) / **Gnome** (`+5%` Mana + `Eureka!` healing CD) | **Troll** (`Berserking` throughput) / **Undead** (`Cannibalize` mana + `WotF`) | `Human` `+10%` Spirit feeds `Spiritual Guidance` (`25%` Spirit → Healing Power) & regen; `Gnome` excels on Discipline burst. |
| **Shaman** | [Enhancement](../classes/shaman-enhancement.md) | **Dwarf** *(only Alliance race — `+1%` all Hit saves talents!)* | **Orc** (`Blood Fury` boosts AP **and** SP!) / **Windshaper Skyborne** (`+2%` Haste) | Orc `Blood Fury` double-dips on hybrid Enh AP + Spell Power; Dwarf `+1%` Hit eases `Tidal Focus`/gear caps. |
| **Shaman** | [Elemental](../classes/shaman-elemental.md) / [Restoration](../classes/shaman-restoration.md) | **Dwarf** *(only Alliance race)* | **Windshaper Skyborne** (`+2%` Spell Haste) / **Orc** (`+10%` SP/Healing `Blood Fury`) / **Troll** (`Berserking`) | `Wind Blessed` passive `+2%` Spell Haste reduces both cast times and the `1.5s` GCD all fight. |
| **Mage** | [Arcane](../classes/mage-arcane.md) / [Fire](../classes/mage-fire.md) / [Frost](../classes/mage-frost.md) | **High Order Skyborne** (`+2%` Haste + `Read Leyline`) / **Gnome** (`+5%` Mana + `Eureka!`) / **Human** (`+1%` Crit) | **Orc** (`Blood Fury` 2m CD) / **Troll** (`Berserking`) / **Undead** (`Touch of the Grave`) | All 6 Mage races sim within `~0.5%` neutral; High Order Skyborne shines on Arcane (`+2%` Haste + mana regen CD). |
| **Warlock** | [Affliction](../classes/warlock-affliction.md) / [Demonology](../classes/warlock-demonology.md) / [Destruction](../classes/warlock-destruction.md) | **Human** (`+1%` Crit) / **Gnome** (`+5%` Mana; weaker on Affliction since `Eureka!` skips DoTs) | **Orc** (`Blood Fury` + `Command` `+5%` pet — BiS Demo!) / **Troll** (`Berserking` — BiS Destro/Beasts) | `Orc` dominates Demonology; `Eureka! [1259821]` buffs Warlock channels (`Wrack`/`Drain Soul`) and direct nukes only. |
| **Druid** | [Balance](../classes/druid-balance.md) / [Restoration](../classes/druid-restoration.md) | **High Order Skyborne** (`+2%` Haste + `Read Leyline` — clear BiS!) | **Windshaper Skyborne** (`+2%` Haste) / **Tauren** (`+5%` HP) | `Wind Blessed` (`+2%` Haste) is the premier caster/healer Druid racial; remember `Read Leyline` conflicts with `Innervate`. |
| **Druid** | [Feral](../classes/druid-feral.md) / [Guardian](../classes/druid-guardian.md) | **Night Elf** (`Elune's Light` `+10%` Crit + `+1%` Dodge) / **High Order Skyborne** (`+2%` Haste) | **Tauren** (`+5%` total HP — BiS Bear EHP) / **Windshaper Skyborne** (`+2%` Haste — BiS Cat DPS) | `Elune's Light` lines up directly with Feral burst windows; `Tauren` `Endurance` multiplies Bear Form HP. |

---

## 2. Global Combat Engine Rules (Classic+ Forever vs. 2004 Vanilla)

### 2.1 High-Level Engine Diff Summary

| Engine Subsystem | 2004 Vanilla / Classic Era | Classic+ Forever (`Patch 1.60.1`) |
| :--- | :--- | :--- |
| **Combat Ratings** | Flat `%` on gear (`1%` Hit, `1%` Crit), split Melee vs. Spell stats | **Unified Level-60 Ratings** (`10` Hit, `14` Crit, `10` Haste, `10` Expertise per `1%` across **Physical + Ranged + Spell**!) |
| **Spell Miss Floor** | `1%` irreducible hard floor (max `99%` Spell Hit) | **NO `1%` miss floor!** `17%` Spell Hit = **`100.00%` hit** vs. Level 63 Boss (`spell_result.go`). |
| **Level-Based Partial Resist** | `~24` unavoidable hidden resistance (`~6%` avg resist) vs. +3 boss | **REMOVED!** A +3 boss adds **0** level-based resistance (`spell_resistances.go`). |
| **Spell Piercing (Penetration)** | Capped at `0` resistance; wasted on 0-resist bosses | **Scales PAST `0` into negative resistance** for bonus `10%`-step damage (`R / (|R| + 499)` at L60) + `1/6%` binary miss reduction per point! |
| **Spell Haste & GCD** | Rare; never lowered GCD | **Haste Rating (`10 = 1%`) scales Melee, Ranged, AND Spell speed** and lowers the `1.5s` GCD down to the **`1.000s` floor** (`50%` Haste). |
| **Weapon Skill Racials** | `+5` Sword/Mace/Axe racials mandatory (`Human`/`Orc`) | **Removed from racials**; weapon skill comes strictly from items/talents (`+8` = `95.0%` Glancing avg cap). |
| **Armor Shred Stacking** | `Sunder` + `Faerie Fire` + `CoR` + `Annihilator` all stacked | **2-bucket system (`EV-0256`):** `Major` (`Sunder`/`Expose`, `-2,250`) + `Minor` (`FF`/`CoR`/`Dust Cloud`/`Annihilator`, **`-505` max, non-stacking**!). |
| **Spell Amp Debuffs** | `CoS` + `CoE` split; `Scorch`, `Shadow Weaving`, `Stormstrike` raid-wide | **`CoE [1311680]` covers ALL 6 magic schools** (`CoS` removed); `Fire Vuln`, `Shadow Weaving`, `Stormstrike`, `Winter's Chill` are **PERSONAL (`FROM_CASTER`)**! |
| **Boss Debuff & Buff Caps** | Hard `16` debuff / `32` buff slot limits | **Unlimited** modern client slots (no knock-offs; exclusive categories & single-instance debuffs still apply). |
| **AoE Damage Cap** | Uncapped on most Vanilla AoEs | **20-target soft cap (`R-0061`):** `100%` up to `20` targets, `20 / N` damage share per target past `20`. |
| **Spell Batching & Queue** | `400ms` batching | **`10ms` Spell Batch Window**, up to **`400ms` Spell Queue Window**. |
| **Ranged Auto Shot Clipping** | `Aimed`/`Multi-Shot` clipped `Auto Shot` constantly | **`0.00s` clipping while stationary!** Only movement cancels the `500ms / RangedHaste` windup. |

---

### 2.2 Unified Level-60 Rating Conversions (`base_stats_auto_gen.go`)

Every rating on Classic+ Forever gear converts at **Level 60** using exact constants, and **Hit Rating, Crit Rating, and Haste Rating are unified across Melee, Ranged, and Spell tables**:

| Stat | Rating per `1.0%` (at Level 60) | Scope & Notes |
| :--- | :---: | :--- |
| **Hit Rating** | **`10.0`** | Adds `+1.0%` to **Physical Hit, Ranged Hit, AND Spell Hit** simultaneously. |
| **Critical Strike Rating** | **`14.0`** | Adds `+1.0%` to **Physical Crit, Ranged Crit, AND Spell Crit** simultaneously. |
| **Haste Rating** | **`10.0`** | Adds `+1.0%` multiplicative speed to **Melee, Ranged, AND Spell** speed (`1 + Rating / 1000`). |
| **Expertise Rating** | **`10.0`** | Reduces enemy **Dodge AND Parry** by `1.0%` (no quarter-point truncation; plain percent). |
| **Defense Rating** | **`1.0` per Defense Skill** (`25.0` per `1.0%`) | Each whole Defense point grants `0.04%` Miss, Dodge, Parry, Block, and `-0.04%` Crit Taken (`140` Defense skill above 300 = `5.6%` crit immunity vs. Level 63 boss). |
| **Dodge Rating** | **`12.0`** | `+1.0%` Dodge chance. |
| **Parry Rating** | **`15.0`** | `+1.0%` Parry chance. |
| **Block Rating** | **`5.0`** | `+1.0%` Block chance. |
| **Armor Penetration** | Flat Armor Subtraction | Subtracted directly from remaining enemy armor after debuffs and `%` Armor Ignore (`ArmorPenPerPercentArmor = 5.92` reference weight). |

---

### 2.3 Physical Combat Table, Weapon Skill, Glancing Blows & Crit Caps (`target.go`, `spell_outcome.go`)

1. **White Auto-Attack Single-Roll Priority:**
   - **In front of boss:** `Miss → Dodge → Parry → Glancing Blow → Block → Crit → Normal Hit`
   - **Behind boss (mandatory for all melee DPS):** `Miss → Dodge → Glancing Blow → Crit → Normal Hit` (Parry `14.0%` and Block `5.0%` are completely eliminated).
2. **Yellow Special Attack Two-Roll System:**
   - **No Glancing Blows** and **no `+19%` Dual-Wield miss penalty** on yellow melee specials or ranged attacks!
   - **Weapon-damage specials** (`Mortal Strike`, `Bloodthirst`-weapon effects, `Sinister Strike`, `Stormstrike`, `Windfury Totem` procs): a front-side Block prevents the hit from Critting.
   - **School-damage physical specials** & **Ranged attacks**: Block and Crit roll independently (a blocked shot can Crit).
   - **DefenseType Override:** Spell hit tables and crit multipliers follow `DefenseType`, not just school (e.g., Warrior `Thunder Clap` is Physical school but rolls on the `DefenseTypeMagic` hit table and `1.5×` crit multiplier!).
3. **Exact Weapon Skill Formulas vs. Level 63 Boss (`levelDiff = 3`, Base Skill `300`, Boss Defense `315`):**
   - Let `skillDiff = 15 - bonusSkill` and `baseSkillDiff = 15 - min(bonusSkill, 0)` (= `15` for all `bonusSkill >= 0`).
   - **Yellow Miss:** `5% + 0.2% × skillDiff` if `skillDiff > 10` (`<305` skill), dropping sharply to **`5% + 0.1% × skillDiff`** at `skillDiff <= 10` (`>=305` skill)!
   - **Dual-Wield White Miss:** `Yellow Miss + 19.0%` (Off-hand auto attacks deal `50%` weapon damage before talents; off-hand autos open half a swing into the pull).
   - **Boss Dodge:** `5% + 0.1% × skillDiff` (`6.5%` at `300`, `-0.1%` per skill point; further reduced `1:1` by `Expertise%`).
   - **Boss Parry & Glancing Chance:** Both read `baseSkillDiff` (`15`), meaning **bonus weapon skill above `300` does NOT reduce Parry (`14.0%`) or Glancing frequency (`40.0%`)**!
   - **Glancing Blow Damage Multiplier:** Uniform roll between `min = Clamp(1.30 - 0.05 × skillDiff, 0.01, 0.91)` and `max = Clamp(1.20 - 0.03 × skillDiff, 0.20, 0.99)`. **Hard-caps at `+8` Weapon Skill (`308`) with `91%–99%` (`95.0%` avg)!**
   - **Physical Crit Suppression (`spell_result.go`):** Against a `+3` boss, melee/ranged attacks lose **`3.0%` skill suppression** (`0.2% × 15`) PLUS up to **`1.8%` Aura Crit Suppression** (subtracted only from non-base, non-Agility crit from gear/buffs/talents) = **`4.8%` total crit suppression**! Against `+1` or `+2` targets, Aura Crit Suppression is **`0.0%`** (`EV-0090`).
   - **White Crit Cap (Behind Boss):** `Crit Cap = 100% - WhiteMiss - Dodge - 40.0% Glancing + 4.8% CritSuppression`. Any crit above the white crit cap still benefits **yellow specials** (`100%` crit room) and **queued MH attacks** (`Heroic Strike` / `Cleave` / `Maul` bypass the DW penalty while queued!).

#### Computed Level-63 Boss Physical Combat Table by Weapon Skill

| Weapon Skill | Bonus Skill | Yellow / Ranged Hit Cap | DW White Miss (0% Hit) | Boss Dodge (0% Exp) | Boss Parry (Front) | Glance Chance | Glance Damage (Min – Max) | Glance Avg Damage | Total Crit Suppression | White Crit Cap (2H, Hit-Capped) | White Crit Cap (DW, at Yellow Hit Cap) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`300`** | `+0` | **`8.00%`** (`80` Rat.) | `27.00%` | `6.50%` | `14.00%` | `40.0%` | `55.0% – 75.0%` | **`65.00%`** | `4.80%` | `58.30%` | **`39.30%`** |
| **`303`** | `+3` | **`7.40%`** (`74` Rat.) | `26.40%` | `6.20%` | `14.00%` | `40.0%` | `70.0% – 84.0%` | **`77.00%`** | `4.80%` | `58.60%` | **`39.60%`** |
| **`305`** | `+5` | **`6.00%`** (`60` Rat.) | `25.00%` | `6.00%` | `14.00%` | `40.0%` | `80.0% – 90.0%` | **`85.00%`** | `4.80%` | `58.80%` | **`39.80%`** |
| **`307`** | `+7` | **`5.80%`** (`58` Rat.) | `24.80%` | `5.80%` | `14.00%` | `40.0%` | `90.0% – 96.0%` | **`93.00%`** | `4.80%` | `59.00%` | **`40.00%`** |
| **`308`** | `+8` *(Glance Cap)* | **`5.70%`** (`57` Rat.) | `24.70%` | `5.70%` | `14.00%` | `40.0%` | **`91.0% – 99.0%`** | **`95.00%`** | `4.80%` | `59.10%` | **`40.10%`** |
| **`310`** | `+10` | **`5.50%`** (`55` Rat.) | `24.50%` | `5.50%` | `14.00%` | `40.0%` | `91.0% – 99.0%` | `95.00%` | `4.80%` | `59.30%` | **`40.30%`** |
| **`315`** | `+15` | **`5.00%`** (`50` Rat.) | `24.00%` | `5.00%` | `14.00%` | `40.0%` | `91.0% – 99.0%` | `95.00%` | `4.80%` | `59.80%` | **`40.80%`** |

*Note on Tank Combat Table:* Level 63 bosses have a **`15.0%` Crushing Blow** (`1.5×` damage) chance on melee autos (never on enemy specials, `EV-0294`). Pushing Crushing Blows off the table requires **`102.4%` combined Miss + Dodge + Parry + Block** (`CombatTableCoverageCap = 1.024`). **Parry Haste** reduces a parrying unit's remaining MH swing time by `40%` of swing speed down to a `20%` swing-speed floor — melee DPS standing in front of a boss directly spikes tank DTPS. **Hardcasting while tanking** (e.g., `1.0s` `Thorium Grenade` or heals) drops Dodge, Parry, and Block to **`0%`** during the cast!

---

### 2.4 Armor Mitigation & Shred Formula (`spell_resistances.go`)

For an attacker of level `L`, Forever uses the exact armor constant `K = 400 + 85 × L` (**`K = 5,500` at Level 60**):

$$\text{EffectiveArmor} = \max\bigl(0,\; \text{DefenderArmor}_{\text{after debuffs}} \times (1 - \text{ArmorIgnoreFactor}) - \text{ArmorPenetration}\bigr)$$
$$\text{ArmorDR} = \min\left(0.75,\; \frac{\text{EffectiveArmor}}{\text{EffectiveArmor} + 5500}\right)$$

- **Flat Physical Damage Taken** (e.g., `Gift of Arthas [sp=11374]` `+8` or `Stoneskin Totem` `-30`) lands **BEFORE Armor** (capped at `-50%` of pre-armor hit for reductions, `EV-0154`), whereas flat Ranged/Spell bonuses land after resistances.
- **Periodic Physical Bleeds** (`Rend`, `Deep Wounds`, `Garrote`, `Rupture`, `Rip`, `Rake`) **ignore `100%` of Armor** unless specifically flagged.

#### Computed Armor Mitigation & Physical DPS Gain Table (Level 60 Attacker, `K = 5,500`)

| Target Armor Archetype | Base Armor (DR%) | After `Sunder×5` / `5CP Expose` (`-2,250`) | After `Major + Minor` (`-2,755` Max Debuffs) | Additional Gain from `+200` ArP | Additional Gain from `+400` ArP |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Standard Raid Boss** (`3,731`) | `3,731` (`40.42%` DR) | `1,481` (`21.21%` DR, **`+32.23%` DPS**) | `976` (`15.07%` DR, **`+7.80%`** over Sunder / **`+42.54%`** total) | `+3.19%` | `+6.58%` |
| **High-Armor Raid Boss** (`4,691`) | `4,691` (`46.03%` DR) | `2,441` (`30.74%` DR, **`+28.33%` DPS**) | `1,936` (`26.04%` DR, **`+6.79%`** over Sunder / **`+37.05%`** total) | `+2.76%` | `+5.69%` |
| **Armored Raid Add** (`6,193`) | `6,193` (`52.96%` DR) | `3,943` (`41.76%` DR, **`+23.83%` DPS**) | `3,438` (`38.46%` DR, **`+5.65%`** over Sunder / **`+30.82%`** total) | `+2.29%` | `+4.68%` |
| **Level 60 Trash Mob** (`3,566`) | `3,566` (`39.33%` DR) | `1,316` (`19.31%` DR, **`+33.01%` DPS**) | `811` (`12.85%` DR, **`+8.00%`** over Sunder / **`+43.65%`** total) | `+3.27%` | `+6.77%` |

---

### 2.5 Spell Hit, Spell Crit, Partial Resists & Spell Piercing (`spell_resistances.go`, `spell_result.go`)

1. **Spell Hit Caps (Zero `1%` Miss Floor!):**
   - Base Spell Miss = `4%` (`+0` level), `5%` (`+1`), `6%` (`+2`), and **`17.0%` (`+3` Raid Boss = `170` Hit Rating)**.
   - Forever **eliminates the 1% minimum spell miss floor**: reaching `17.0%` combined Spell Hit (gear + talents + `Dwarf` `Artisan's Precision` + `Flask of Natural Accuracy`) yields a true **`100.00%` hit rate** (`0.00%` resists!).
   - **Binary Spells** (`Frostbolt`, `Mind Flay`, `Death Coil`, curses/CC):
     - If remaining resistance `R > 0`: `HitChance = (1 - BaseMiss) × (1 - avgResist) + SpellHit`. Spell Hit above `17%` offsets resistance!
     - If remaining resistance `R < 0` (excess **Spell Piercing** beyond target resistance): **each point of excess Spell Piercing lowers binary miss chance by `1/6%` (`0.1667%`)** — even below the `1%` damage threshold (`EV-0301`)!
2. **Partial Resistance & Spell Piercing Over-Penetration (`EV-0091`, `EV-0142`):**
   - Let `R = max(0, TargetResistance) - CasterSpellPiercing`. Note that resistance-shred debuffs (`Curse of the Elements` `-75`) cannot push `TargetResistance` below `0`, whereas **the caster's own `Spell Piercing` CAN push `R` negative!**
   - Average resist/pierce share at attacker level `L` (`C = 8L + 19` = **`499` at Level 60**):
     $$\text{avgResist} = \frac{R}{|R| + 499}$$
   - **Zero Level-Based Resistance:** A Level 63 boss with `0` base school resistance suffers **`0.00%` partial resists**!
   - **Bonus Damage Past `0` Resistance:** When `avgResist <= -0.01` (`R <= -6` at Level 60), direct magic spells roll bonus "pierced" damage in `10%` tenths (capped at `75%`, identical triangular distribution around `|avgResist|`)!
   - **Periodic Tick Resistance (`EV-0092`):** DoT ticks take **`1/10th`** of positive resistance (`max(0, avgResist) / 10`) and receive **`0%` Spell Piercing bonus damage**!
   - **Exemptions:** **Holy** spells ignore both resistance and Spell Piercing (`SpellSchoolHoly`). Multi-school spells (`Frostfire Bolt`) use the **lowest** post-piercing resistance among their schools. Shaman **`Magma Totem` / `Searing Totem`** carry `SpellFlagNoSpellPiercing` (totems do not inherit your Spell Piercing, whereas `Fire Nova [sp=408428]` does!).
3. **Spell Crit:** Default multiplier **`1.5×`** (`DefenseTypeMagic`; `2.0×` with `Ruin`/`Ice Shards`/`Elemental Fury`/`Vengeance`). **Zero spell crit suppression** against `+3` bosses.

#### Computed Spell Resistance & Spell Piercing Table (Level 60 Caster, `C = 499`)

| Post-Piercing Resistance (`R`) | Formula `R / (\|R\| + 499)` | Effective Direct Share | Direct Spell Expected Multiplier | Periodic DoT Expected Multiplier | Binary Spell Miss Reduction |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`+150`** | `+23.11%` | `+23.11%` resist | **`76.89%`** | `97.69%` | `0.00%` |
| **`+100`** | `+16.69%` | `+16.69%` resist | **`83.31%`** | `98.33%` | `0.00%` |
| **`+75`** | `+13.07%` | `+13.07%` resist | **`86.93%`** | `98.69%` | `0.00%` |
| **`+50`** | `+9.11%` | `+9.11%` resist | **`90.89%`** | `99.09%` | `0.00%` |
| **`+25`** | `+4.77%` | `+4.77%` resist | **`95.23%`** | `99.52%` | `0.00%` |
| **`0`** | `0.00%` | `0.00%` | **`100.00%`** | `100.00%` | `0.00%` |
| **`-5`** *(under 1% cut)* | `-0.99%` | `0.00%` *(cut)* | **`100.00%`** | `100.00%` | **`0.83%`** *(still applies!)* |
| **`-10`** | `-1.96%` | `-1.96%` pierce | **`101.96%`** | `100.00%` | `1.67%` |
| **`-20`** | `-3.85%` | `-3.85%` pierce | **`103.85%`** | `100.00%` | `3.33%` |
| **`-30`** | `-5.67%` | `-5.67%` pierce | **`105.67%`** | `100.00%` | `5.00%` |
| **`-50`** | `-9.11%` | `-9.11%` pierce | **`109.11%`** | `100.00%` | `8.33%` |
| **`-75`** | `-13.07%` | `-13.07%` pierce | **`113.07%`** | `100.00%` | `12.50%` |
| **`-100`** | `-16.69%` | `-16.69%` pierce | **`116.69%`** | `100.00%` | `16.67%` |

---

### 2.6 Haste, GCD Floor, Pushback, AoE Cap & Debuff Limits (`unit.go`, `cast.go`, `constants.go`)

1. **Multiplicative Haste Formulas:**
   - `HasteRatingMult = 1 + HasteRating / 1000` (`10` Rating = `+1%`).
   - `TotalSpellHaste = CastSpeedMultiplier × HasteRatingMult` (e.g., Skyborne `1.02` × `Berserking` `1.10` × `10%` Rating `1.10` = `1.2342×`).
   - `TotalMeleeHaste = AttackSpeedMultiplier × MeleeSpeedMultiplier × HasteRatingMult`.
   - `TotalRangedHaste = AttackSpeedMultiplier × RangedSpeedMultiplier × HasteRatingMult`.
   - **Spell GCD Scaling:** Spell Haste lowers **both cast times AND the `1.500s` GCD** (`hastedGCD = 1.5s / TotalSpellHaste`), hard-capped at **`GCDMin = 1.000s`** (reached at **`50.0%` Spell Haste**). Physical Rogue/Cat Energy abilities retain a `1.000s` base GCD.
   - **Ranged Auto Shot Windup:** `RangedSwingWindup = 500ms / TotalRangedHaste` (this is why a Hunter with `15%` quiver/ranged haste exhibits a `0.435s` Auto Shot `begincast` window!).

| Total Haste % | `1.50s` Spell GCD (`1.0s` Floor) | `2.50s` Cast Time | `3.00s` Cast Time | Hunter `Auto Shot` Windup (`500ms` base) |
| :---: | :---: | :---: | :---: | :---: |
| **`0%`** | `1.500s` | `2.500s` | `3.000s` | `0.500s` |
| **`2%`** *(Skyborne)* | `1.471s` | `2.451s` | `2.941s` | `0.490s` |
| **`10%`** *(Berserking / 100 Rat.)* | `1.364s` | `2.273s` | `2.727s` | `0.455s` |
| **`15%`** *(Quiver)* | `1.304s` | `2.174s` | `2.609s` | **`0.435s`** |
| **`20%`** | `1.250s` | `2.083s` | `2.500s` | `0.417s` |
| **`30%`** *(Flurry / SnD)* | `1.154s` | `1.923s` | `2.308s` | `0.385s` |
| **`50%`** *(Spell GCD Cap)* | **`1.000s`** *(capped)* | `1.667s` | `2.000s` | `0.333s` |

2. **Spell Pushback (`EV-0240`):**
   - **Hardcasts:** First hit adds `1.0s`, subsequent hits add `0.8s`, `0.6s`, `0.4s`, flooring at `0.2s` per hit (never extending remaining time past full cast time).
   - **Channels (`Mind Flay`, `Wrack`, `Blizzard`, `Tranquility`):** Each damaging hit cuts **`25%` of the channel's full duration** off the end, deleting ticks past the new end!
3. **Batching, Queueing & AoE Cap:**
   - **Spell Batch Window:** `10ms` | **Spell Queue Window:** `400ms` | **Boss GCD:** `1.620s` | **Pet Stat Heartbeat:** `5.25s`.
   - **AoE Cap (`R-0061`):** Uncapped AoE spells deal `100%` damage up to **`20` targets**, and **`20 / N`** per target beyond `20` (e.g., `80%` per mob on a 25-mob pull, preserving constant total damage across >20 targets).
4. **Unlimited Debuff & Buff Slots:**
   - Classic+ Forever has **no 16-debuff boss slot limit** and **no 32-buff player cap**. Personal DoTs (`Corruption`, `Immolate`, `Serpent Sting`, `Rend`, `Deep Wounds`, `Garrote`, `Rupture`, `Deadly Poison`, `Moonfire`, `Insect Swarm`, `Flame Shock`) never push off raid debuffs. However, **exclusive stacking categories** (`Major/MinorArmorReduction`, `RaidCrit`, `BattleShout`, `Demoralizing`) and **single-instance shared debuffs** (`Blackhand's Breadth [sp=1318944]`) still enforce strict overwrite/strongest-wins rules!

---

## 3. Complete Verified WCL Forever Combat-Log Quirks & Forensics

### 3.1 Verified `forever.warcraftlogs.com` Zones & Data Endpoints

- **Active Phase 1 Zone IDs:** `3002` = **[Hyjal Summit](../bosses/hyjal-summit.md)** (`20`-man, `13` bosses) · `3003` = **[The Barrow Deeps](../bosses/barrow-deeps.md)** (`10`-man, `9` bosses). Complete-raid speed rankings use encounter ID `30001`.
- **Key Forensic Paths:** `/reports/fights-and-participants/${code}/0`, `/reports/summary/${code}/${f}/${s}/${e}/${id}/...` (gear, enchants, talents, stats), `/reports/table/${ty}/...` (`-2` = All Bosses, `0` = All Trash), `/reports/auras/${code}/...` (buffs & enemy debuffs), `/reports/deaths/${code}/...`, `/reports/casts-events/${code}/...` (`0.01s` cast timestamps; `hostility=1` for enemy casts), and `/reports/interrupts-events/` + `/reports/dispels-events/`.

### 3.2 Ten Verified Classic+ Forever Combat-Log Quirks (Never Misdiagnose!)

#### Quirk 1 — Flask Display Strings & Exact `sp=` IDs
Never search `[BUFFS]` for the substring `"Flask"`! Two core flasks omit `"Flask"` from their aura display names in Warcraft Logs:

| Consumable | Exact WCL Buff Display Name | Exact `sp=` ID | Verified Effect (2h, Persists Through Death) |
| :--- | :--- | :---: | :--- |
| **Flask of Supreme Power** | `Supreme Power` *(no "Flask"!)* | **`[sp=17628]`** | `+150` Spell Damage (all 6 magic schools). |
| **Flask of Distilled Wisdom** | `Distilled Wisdom` *(no "Flask"!)* | **`[sp=17627]`** | `+2,000` Maximum Mana. |
| **Flask of the Titans** | `Flask of the Titans` | **`[sp=17626]`** | `+1,200` Maximum Health (multiplied by Tauren `Endurance`!). |
| **Flask of Natural Accuracy** | `Flask of Natural Accuracy` | **`[sp=1293740]`** | `+30` Stamina + **`+2%` All Hit** (inside Mount Hyjal, Hyjal Summit, & Barrow Deeps). |
| **Flask of Natural Aggression** | `Flask of Natural Aggression` | **`[sp=1293741]`** | `+30` Stamina + **`+2%` All Crit** (inside Mount Hyjal, Hyjal Summit, & Barrow Deeps). |

*Coaching Rule:* Hit-capped physical DPS (`Fury`, `Arms`, `Rogue`, `MM Hunter`, `Feral`) MUST run **`Flask of Natural Aggression [sp=1293741]`**, never redundant `Natural Accuracy [1293740]` or `Distilled Wisdom [17627]`. See [Consumables & Enchants](./consumables-and-enchants.md) for full class flask tables.

#### Quirk 2 — `Well Fed XP Boost [sp=1243969]` vs. Real Stat `Well Fed` IDs
Every character on Forever carries a passive `Well Fed XP Boost [sp=1243969]` (`+5%` XP) aura that shares the `"Well Fed"` prefix. **Always key `[BUFFS]` maps by `(name, spellId)`**—never deduplicate by display name alone!

| WCL Aura Display Name | Exact `sp=` ID | Stat Granted | Forensic Verdict |
| :--- | :---: | :--- | :--- |
| `Well Fed XP Boost` | **`[sp=1243969]`** | `+5%` Kill XP | **TRAP — NOT STAT FOOD!** Ignore for raid compliance. |
| `Well Fed` | **`[sp=1248406]`** | Stamina | Valid tank/survival food |
| `Well Fed` | **`[sp=1248420]`** | Agility | Valid Hunter/Rogue/Feral/Enh food |
| `Well Fed` | **`[sp=1248421]`** | Intellect | Valid Caster/Healer food |
| `Well Fed` | **`[sp=1248422]`** | Strength | Valid Warrior/Paladin/Melee food |
| `Well Fed` | **`[sp=1249519]`** | Attack Power | Valid Physical DPS food |
| `Well Fed` | **`[sp=1249520]`** | Spell Damage | Valid Caster / Hybrid DPS food |
| `Well Fed` | **`[sp=1249523]`** | Critical Strike `%` | Valid Universal DPS food |
| `Well Fed` | **`[sp=1249926]`** | Spirit | Valid Priest / Resto Druid drink-food |
| `Well Fed` | **`[sp=1249927]`** | Healing Power | Valid Healer drink-food |

#### Quirk 3 — Shaman Ground Totems Omit `[BUFFS]` Rows
Classic+ Forever does **not** emit `SPELL_AURA_APPLIED` rows in WCL `[BUFFS]` for `Strength of Earth`, `Grace of Air`, `Mana Spring`, or `Windfury Totem` (even on `#1` parses).
- **How to Audit Shaman Totems:** Check cast events for **`Totemic Call [sp=437009]`** (deploys all 4 configured totems in **1 GCD**, `30s` CD) and **`Totemic Recall [sp=36936]`** (destroys totems to refund `25%` mana), and verify `Windfury Totem` coverage via **`Windfury Totem [sp=10610]`** extra-attack hits on raid members' damage tables!
- **Stacking Verified:** `Windfury Totem [sp=10610]` **stacks with the Enhancement Shaman's own 2H `Windfury Weapon [sp=439440]`** AND with `Grace of Air Totem` (`EV-0102`)! (However, `Windfury Totem` hits and `Windfury Weapon` hits do *not* trigger each other, nor do shield strikes or off-hand autos roll `Windfury Totem`.)

#### Quirk 4 — Temporary Weapon Stones/Oils Stack With Poisons & Windfury
Unlike 2004 Vanilla where Windfury Totem, Rogue Poisons, and Sharpening Stones/Oils fought over the single weapon-enchant slot, **Classic+ Forever separates Temporary Weapon Stones/Oils from Poisons AND from `Windfury Totem` / `Windfury Weapon`**:
- **Warriors / Prot Tanks / Ret / Enhancement:** Permanent enchant (`Crusader` or `+65 SP [ench=7662]`) + **`Elemental Sharpening Stone (+2% Crit)`** (or `Dense Sharpening Stone +8` / `Wizard Oil`) + **`Windfury Totem [sp=10610]`** (and **`Windfury Weapon [sp=439440]`** on Enhancement) ALL stack simultaneously!
- **Rogues:** Permanent weapon enchants + **`Elemental/Dense Sharpening Stone`** (or Weightstone) + **`Instant Poison VI` / `Deadly Poison IV`** + **`Windfury Totem [sp=10610]`** ALL stack simultaneously! A bare weapon lacking a stone/oil is always an unforced error.

#### Quirk 5 — Shared `20.0s` `Blackhand's Breadth [sp=1318944]` Enemy Debuff
On Forever, **`Blackhand's Breadth [item=13965]`** grants passive `+1%` Crit plus an on-use `5m` CD (`[sp=1318944]`, `20.0s` duration) that marks the boss for **`+5%` Crit for the caster** (**doubled to `+10%` vs. Orcs and Ogres**).
- **Live Adoption (2026-12-30 Top-20 Meta):** Equipped on **`1,422 / 3,640` (`39.1%`)** physical/hybrid parses in [Hyjal Summit](../bosses/hyjal-summit.md) (`95.0%` BM, `92.3%` Feral, `90.8%` MM, `62.3%` Survival, `56.9%` Enhancement) and **`1,086 / 2,508` (`43.3%`)** in [The Barrow Deeps](../bosses/barrow-deeps.md) (`95.0%` BM, `93.3%` Feral, `89.4%` MM).
- **The Live Overwrite Trap:** In WCL Forever combat logs, `[sp=1318944]` occupies a **shared single-instance enemy debuff slot** — when two raiders press it within `20.0s` of each other, the second activation overwrites the first! (In Hyjal log `zaw8bdDGL9qJThPH`, `9` overlapping pops wasted `98.44s` directly—including a triple-stack inside `13.6s` on Ancient of Decay—plus `2` late clips for `133.1s` total lost crit uptime.)
- **Mandatory Raid Rule:** Never blind-macro `Blackhand's Breadth` onto opener macros across multiple raiders; assign a strict **`20.0s` stagger order** (`0:05 → 0:25 → 0:45 → 1:05`).

#### Quirk 6 — Live Patch Nerfs & Pre-Nerf Log Contamination (`Shadow Oil`, `Dragonbreath Chili`, `Flame Lash`)
> [!WARNING]
> **Critical Benchmarking Warning for Analysts:** Older Phase 1 `#1` logs on `forever.warcraftlogs.com` still reflect **pre-nerf 100% Spell Power scaling** on `Dragonbreath Chili` and `Shadow Oil`. **NEVER coach a current raider to chase pre-nerf proc numbers or swap onto post-nerf `Shadow Oil`!**

| Item / Proc | Exact IDs | Live Patch 1.60.1 Engine Reality | Pre-Nerf `#1` Log Artifact vs. Post-Nerf Reality | Actionable Coaching Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Shadow Oil** | `[item=3824]`<br>`Shadow Bolt [sp=350026]` | **`10.0s` ICD** (`EV-0016`), `15%` proc chance, **`0%` SP scaling (`SPCoef = 0`)**. | Pre-nerf SP hybrids hit `373.3` avg (`18–25 DPS`). **Post-nerf (live 2026-12-30 logs):** hits only **`78.6` avg (`3.1–4.8 DPS`)**! | **STOP USING on melee/Enhancement!** Swapping off `Elemental Sharpening Stone (+2% Crit)` onto `Shadow Oil` dropped Enhancement `Flurry` from `88.8% → 72.9%` and lost `50–160 DPS`. Even Prot Paladins outperform it post-nerf with `Wizard Oil`. *(Discrepancy: some older pre-nerf Prot Paladin `#1` deep-dives still show `17–24 DPS` Shadow Oil.)* |
| **Dragonbreath Chili** | `[item=12217]`<br>Buff `[sp=15852]`<br>Dmg `[sp=15851]` | **Stacks ON TOP of `Well Fed`!** `5%` proc on melee hit, **`10.0s` ICD**, `10 yd` frontal Fire cone, `65` base dmg, **`0%` SP scaling (`SPCoef = 0`)**. | Pre-nerf SP hybrids hit `308–664` avg (**`252.1 DPS`** on pre-nerf `#1` Council Enh!). **Post-nerf:** **`~62–76` avg (`0.7–3 DPS` ST / `~9 DPS` AoE)**. | **Still eat 100% of the time** on melee/tanks because it stacks freely alongside `Well Fed` for zero slot cost — just **subtract pre-nerf Chili gaps** when comparing against older `#1` benchmarks! |
| **Flame Lash** *(Heart of Wyrmthalak)* | `[item=22321]`<br>Trig `[sp=27656]`<br>Dmg `[sp=27655]` | **`1.95 PPM`** (`EV-0133`) on all landed melee & ranged hits; **`112–168` Fire dmg** (`140` avg), **`3×` dmg vs. Orcs**, **`0%` SP scaling (`SPCoef = 0`)**, `+13` Fire Res. | Still the **#1 universal physical/hybrid staple trinket** (`12–21 DPS` ST): **`2,065 / 3,640` (`56.7%`)** Hyjal Top-20 (`88.5%` SV, `86.9%` Fury, `79.6%` Enh, `77.7%` Arms) & **`1,630 / 2,508` (`65.0%`)** Barrow Top-20 (`94.4%` SV, `87.2%` Fury/Assassination, `85.6%` Enh). | Keep equipped across almost all physical/hybrid specs (and ignore outdated claims that Fire Power elixirs scale `Flame Lash`). |

#### Quirk 7 — Chained Trash Mobs Stripped From Boss Parse Damage
If a raid chains live trash mobs into a boss pull (e.g., `Deepscar Seer` into `Chillhowl` in [The Barrow Deeps](../bosses/barrow-deeps.md)), WCL **keeps the full pull duration in the boss DPS denominator while stripping `100%` of damage dealt to the trash mob (`0` parse credit)**. Whenever an entire raid mysteriously grey/green-parses a single encounter, inspect `[DAMAGE_TAKEN_BY_EACH_ENEMY_TARGET]` before blaming rotations.

#### Quirk 8 — `KB = -` / `None` / `Environment (sp=0)` Death Artifacts
- **Holy Priest `Spirit of Redemption` Double-Death:** A Holy Priest death showing `KB = -` / `None` exactly **`15.01s–15.04s`** after lethal damage is `Spirit of Redemption` expiring. When the Priest takes a lethal direct hit (or holds `Soulstone Resurrection`), WCL logs **TWO separate deaths `15.01s` apart** for a single mistake (verified on Hyjal `F9` at `+0:27.94` & `+0:42.95` and `F44` at `+3:31.27`). Always count it as 1 real death.
- **Instant-Kill Mechanic Executions:** Unbroken encounter prisons (e.g., Khalith's `Coiled Gallows [sp=1308194]`, `~11.6k` HP in Barrow Deeps) execute the player via `Environment → Unknown Ability (sp=0)` even at `90%+` HP.

#### Quirk 9 — Class-Specific Combat-Log Quirks
- **Paladin Seals & Echoes:** `Judgement [sp=20271]` does **NOT** consume active 30s Seals. [Retribution](../classes/paladin-retribution.md)'s `Unsealed Wrath` leaves `~4s` `Echo of Command [sp=1311703]` / `Echo of Righteousness [sp=1311704]` on seal swaps.
- **Critting Warrior Bleeds:** Warrior `Rend [sp=11574]` periodic ticks **can critically strike** (scale with `Impale` and `Elune's Light`!).
- **Resto Druid `Swiftmend`, `Bloom` & `Regrowth` Rank Blocking:** [Restoration Druid](../classes/druid-restoration.md) `Swiftmend [sp=18562]` does **NOT** consume active HoTs. Downranked `Rejuvenation` (`R8 [9839]`, `R6 [8910]`, `R1 [774]`) still procs full-power `Bloom [sp=1328622]`, **but** lower-rank `Regrowth [9856]` fails to apply its HoT over an active Rank 9 `Regrowth [9858]` (enforced via `dot.go` `RankGroup` rules).
- **Priest `Divine Grace` & `Renew`:** [Holy](../classes/priest-holy.md)/[Discipline](../classes/priest-discipline.md) `Divine Grace [sp=1277378]` strips `Weakened Soul [sp=6788]`, and critical `Renew` ticks do **NOT** proc `Inspiration [sp=14893]`.
- **Hunter Stationary `Auto Shot` Non-Clipping:** Casting `Aimed Shot`, `Sniper Shot [sp=1310786]`, or `Multi-Shot` while standing still causes **`0.00s` `Auto Shot` clipping**. Auto Shots clip *only* when moving during the `500ms / RangedHaste` `begincast` windup!

#### Quirk 10 — WCL Zone Speedrun Pre-Clear Timer Artifact
On `forever.warcraftlogs.com`, the Zone `3002` ([Hyjal Summit](../bosses/hyjal-summit.md)) speedrun timer starts when the raid engages its **first boss**. World `#1` (`46:24`) and `#2` (`47:04`) speedruns pre-clear `~8.9M–9.7M` of Hyjal trash for `38–62` minutes *before* pulling `Old Gloomlurker`, deleting `~16` minutes of trash combat from the official timer. Always distinguish **Pre-Clear** runs from **Normal Bandalar-start** runs (e.g., `#10` cutoff at `1:01:46`) when auditing guild pace!

---

## 4. Raid Buff & Debuff Stacking Matrix (Classic+ Forever)

> [!IMPORTANT]
> **Huge Classic+ Forever Reversals vs. 2004 Vanilla:**
> 1. **`Faerie Fire [9907]` and `Curse of Recklessness [11717]` DO NOT STACK (`EV-0256`)!** Both share `MinorArmorReduction` (`-505` max).
> 2. **`Fire Vulnerability [22959]`, `Shadow Weaving [15258]`, `Stormstrike [17364]`, and `Winter's Chill [12579]` are ALL PERSONAL (`FROM_CASTER`)**, NOT raid-wide!
> 3. **`Windfury Totem`, `Strength of Earth`, `Grace of Air`, `Battle Shout`, `Trueshot Aura`, `Leader of the Pack`, and `Moonkin Aura` are ALL RAID-WIDE**, whereas **`Devotion`, `Retribution`, `Concentration`, `Sanctity` Auras and `Mana Spring`/`Mana Tide`/`Stoneskin` Totems are PARTY-ONLY!**

### 4.1 Armor Shred Stacking Matrix (`EV-0256`)

Bosses can receive at most **ONE `MajorArmorReduction` (`-2,250`) + ONE `MinorArmorReduction` (`-505`) = `-2,755` total debuff armor shred** (before personal gear `%` Armor Ignore / flat `ArmorPenetration`):

| Stacking Bucket | Debuff Name | Exact `sp=` ID | Source | Max Reduction | Duration | Forever Stacking Rule |
| :--- | :--- | :---: | :--- | :---: | :---: | :--- |
| **`MajorArmorReduction`** | **Sunder Armor** (R5) | `[sp=11597]` | Warrior (`5` stacks × `-450`) | **`-2,250`** | `30s` | Mutually exclusive with `Expose Armor`. Cannot land while `Expose Armor` is active! |
| **`MajorArmorReduction`** | **Expose Armor** (R5) | `[sp=11198]` | Rogue (`5` CP × `-450`) | **`-2,250`** | `30s` | **Landing `Expose Armor` strips `Sunder Armor` off the target (`EV-0256`)**; Imp. EA refunds CPs instead of adding extra shred. |
| **`MinorArmorReduction`** | **Faerie Fire** (R4) | `[sp=9907]` | Druid (Feral/Bal/Resto) | **`-505`** | `40s` | **Best raid choice** (1 GCD / `40s`, even from Resto Druid; prevents stealth). |
| **`MinorArmorReduction`** | **Curse of Recklessness** (R4) | `[sp=11717]` | Warlock | **`-505`** *(was `-640`)* | `120s` | **Does NOT stack with `Faerie Fire`!** Both icons remain visible on the boss, but only one `-505` applies (`EV-0256`). No longer buffs boss AP; only needed for anti-flee runners or when no Druid/Tallstrider is present. |
| **`MinorArmorReduction`** | **Dust Cloud** (R5) | `[sp=1265904]` | Hunter Tallstrider Pet | **`-505`** | `30s` | Shares `MinorArmorReduction` with `Faerie Fire` & `CoR`. |
| **`MinorArmorReduction`** | **Armor Shatter** | `[sp=16928]` | `Annihilator` (`3` × `-165`) | `-495` | `45s` | Shares `MinorArmorReduction`; outbid by `Faerie Fire` / `CoR` (`EV-0147`). |
| **`MinorArmorReduction`** | **Puncture Armor** | `[sp=17315]` / `[1293005]` | `Bashguuder`/`Rivenspike`/`Vibroblade` | `-300` / `-100` | `30s` | Shares `MinorArmorReduction`; outbid by `Faerie Fire` / `CoR`. |

*Discrepancy Note:* Earlier raid notes (and World `#1` Hyjal logs where Warlocks still cast `Curse of Recklessness`) inherited the 2004 Vanilla assumption that `Faerie Fire (-505)` + `Curse of Recklessness (-640)` stacked for `-1,145`. Classic+ Forever spell data and `EV-0256` testing confirm `CoR [11717]` is `-505` and shares `MinorArmorReduction` with `Faerie Fire [9907]`. With `98%+` `Faerie Fire`, Warlocks should default to **`Curse of the Elements [sp=1311680]`** unless anti-flee is required.

---

### 4.2 Spell Amplification, Physical Bonus & Tank Mitigation Debuff Matrix

| Category | Debuff Name | Exact `sp=` ID | Scope | Max Effect & Duration | Stacking / Notes |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Spell Amp** | **Curse of the Elements** (R4) | **`[sp=1311680]`** | **Raid-Wide** | **`-75` ALL Magic Res + `+10%` ALL Magic Dmg Taken** (`5m`) | **Consolidated universal magic curse!** Covers Holy, Fire, Nature, Frost, Shadow, & Arcane (`Misc=126`). **`Curse of Shadow` is removed.** |
| **Spell Amp** | **Spell Vulnerability** *(Nightfall)* | `[sp=23605]` | **Raid-Wide** | **`+15%` ALL Magic Dmg Taken** (`5s`) | Stacks with `Curse of the Elements [1311680]`. |
| **Spell Amp** | **Judgement of the Crusader** (R6) | `[sp=20303]` | **Raid-Wide** | **`+161` Holy SP Taken** (`+194` w/ `Libram of Fervor [28852]`, `40s`) | Strongest rank wins; buffs all Paladin Holy seals/judgements/Consecration & Priest `Smite`/`Holy Fire`. |
| **Spell Amp** | **Thunderfury** *(Nature Res)* | `[sp=21992]` | **Raid-Wide** | `-25` Nature Resistance (`12s`) | Separate aura from Thunderfury's `-20%` attack-speed slow `[sp=27648]`. |
| **Spell Amp** | **Fire Vulnerability** *(Imp. Scorch)* | `[sp=22959]` | **Personal Only!** | `+3%` × `5` = **`+15%` Fire Dmg** (`30s`) | **`A_MOD_SCHOOL_MASK_DAMAGE_FROM_CASTER`** — buffs ONLY the casting Fire Mage! |
| **Spell Amp** | **Shadow Weaving** | `[sp=15258]` | **Personal Only!** | `+3%` × `5` = **`+15%` Shadow Dmg** (`15s`) | **`A_MOD_SCHOOL_MASK_DAMAGE_FROM_CASTER`** — buffs ONLY the casting Shadow Priest (NOT Warlocks)! |
| **Spell Amp** | **Stormstrike** | `[sp=17364]` | **Personal Only!** | **`+20%` on next `LB` / `CL` / `Earth Shock`** (`12s`, `8s` CD, `1` charge) | **`A_MOD_SPELL_DAMAGE_FROM_CASTER`** — personal to the Shaman (NOT raid-wide Nature amp!). |
| **Spell Amp** | **Winter's Chill** | `[sp=12579]` | **Personal Only!** | `+20%` dmg & `+7%` SP coef/stack (`5` max) on next **`Cone of Cold`** (`15s`) | Reworked personal `Cone of Cold` nuke stacker (no longer raid-wide `+10%` Frost crit!). |
| **Offense Utility** | **Hunter's Mark** (R4) | `[sp=14325]` | **Raid-Wide** | `+90` Ranged Attack Power (`2m`) | Stacks with everything. |
| **Offense Utility** | **Gift of Arthas** | `[sp=11374]` | **Raid-Wide** | `+8` Flat Physical Damage Taken (`3m`, pre-armor) | Proc from tank elixir `[sp=11371]`; scales on high hit-count physical comps. |
| **Resource Utility** | **Judgement of Wisdom / Light** | `[20355]` / `[20346]` | **Raid-Wide** | Mana (`[20353]`) / Heal (`[20343]`) proc on hit (`40s`) | Highest rank wins; `JoW` procs off spells & melee (`Serpent Sting` apply included). |
| **Tank (`Demoralizing`)** | **Demo Shout / Roar / Hex / Screech / Vindication** | `[11556]` / `[9898]` / `[19285]` / `[24579]` / `[440667]` | **Exclusive** | `-196` AP (`-274` 5/5 Imp) / `-193` / `-204` / `-198` / `-%` AP | All flat/talent AP reductions share **`Demoralizing`** — strongest wins! (`Curse of Weakness [11708]` `-37` flat phys dmg is a separate stacking category.) |
| **Tank (`AtkSpdReduction`)** | **Thunder Clap** (R6) / **Thunderfury Cyclone** | `[11581]` / `[27648]` | **Exclusive** | **`-20%` Boss Attack Speed** (`30s` / `12s`) | Strongest slow wins; mandatory in first 4 GCDs on physical bosses & heavy trash. |
| **Tank (`HitChanceReduction`)** | **Insect Swarm** (R5) / **Scorpid Sting** | `[24977]` / `[3043]` | **Exclusive** | **`-2%` Boss Hit Chance** (`12s` / `20s`) | Shared hit-reduction slot. |

---

### 4.3 Raid-Wide vs. Party-Only Buff Scope & Camp Buff Stacking Matrix

#### Raid-Wide & Class-Wide Buffs (No 5-Man Party Lock Required — Stay Within Radius!)

| Buff Name | Exact `sp=` ID | Radius & Duration | Verified Forever Value | Exclusive Category & Stacking Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Windfury Totem** (R3) | Aura `[10612]`<br>Cast `[10614]`<br>Hit `[10610]` | **Raid-Wide `30 yd`** (`5m`) | `20%` MH chance for 1 extra strike w/ **`+246` AP** (`100ms` ICD) | **RAID-WIDE in Forever!** Stacks with **`Grace of Air Totem`** (`EV-0102`) & Shaman's 2H `Windfury Weapon [439440]`; overrides `Flametongue Totem [15036]`. Inherited by true melee pets. |
| **Strength of Earth Totem** | R4 `[10441]`<br>R5 `[25362]` | **Raid-Wide `30 yd`** (`5m`) | **`+42` Str** (R4) / **`+53` Str** (R5 book) | **RAID-WIDE!** Shares `StrengthOfEarthTotem` with Camp `Sharpening Wheel [1230172]` (`+34` Str). |
| **Grace of Air Totem** | R2 `[10626]`<br>R3 `[25360]` | **Raid-Wide `30 yd`** (`5m`) | **`+77` Agi** (R2) / **`+89` Agi** (R3 book) | **RAID-WIDE!** Stacks alongside `Windfury Totem` (via two Shamans or twisting). |
| **Fire / Frost / Nature Res Totems** | `[10535]` / `[10477]` / `[10599]` | **Raid-Wide `30 yd`** (`5m`) | **`+60`** Fire / Frost / Nature Resistance | **RAID-WIDE!** Standard resistance stacking rules. |
| **Battle Shout** | R6 `[11551]`<br>R7 `[25289]` | **Raid-Wide `20–30 yd`** (`3m`) | **`+116` AP** (R6) / **`+139` AP** (R7) (`+25%` Imp, `+30` 3P T2 `[23563]`) | **RAID-WIDE (`3m` duration!)** Shares `BattleShout` (`SingleAura`) with Hunter Wolf's **`Furious Howl [24597]`** (`+84` AP, Raid-Wide `15 yd`, `1m`) — strongest wins! |
| **Trueshot Aura** (R5) | **`[sp=20906]`** | **Raid-Wide `45 yd`** (`30m`) | **`+90` Ranged Attack Power** | **RAID-WIDE!** Refresh before Boss 1, Boss 4, Boss 7. |
| **Leader of the Pack** / **Moonkin Aura** | `[sp=24932]` / `[sp=24907]` | **Raid-Wide `45 yd`** (Passive) | **`+3%` ALL Crit (Melee, Ranged, AND Spell!)** | **BOTH RAID-WIDE & IDENTICAL (`RaidCrit` `SingleAura`)!** Swapping between `LotP` and `Moonkin Aura` loses **ZERO** crit for melee, hunters, or casters; no party placement needed. Also shares `RaidCrit` with Camp `Camp Chair [1229519]` (`+2%` All Crit). **WCL Logging Quirk:** When untouched all fight (no Druid form-shift/death), WCL omits the static passive aura row (`0%` shown across all 20 raiders even while `100%` active!) — always verify Druid `Moonkin Form`/`Cat`/`Bear` uptime before ever flagging missing `RaidCrit`! |
| **Paladin Resistance Auras** | Fire `[19900]`<br>Frost `[19898]`<br>Shadow `[19896]` | **Raid-Wide `30 yd`** (Passive) | **`+60`** Fire / Frost / Shadow Resistance | **RAID-WIDE!** `Shadow Resistance Aura [19896]` explicitly **stacks** with Priest `Shadow Protection [10958]` AND `Mark of the Wild [9885]` (`EV-0350`)! |
| **Greater Blessings** | Kings `[25898]`<br>Might `[25782/25916]`<br>Wisdom `[25894/25918]` | Class-Wide (`60m`) | Kings `+10%` stats · Might `+112 / +133` AP · Wisdom `36 / 40` MP5 | **`Greater Blessing of Salvation [25895]` and `Light [25890]` are REMOVED in Forever!** Mirror Camp buffs (`Fish Bowl`, `Lodestone`, `Mana Well`) bid in the same categories. |
| **Core 60m Raid Buffs** | MotW `[9885]` · AI `[10157]` · PW:F `[10938]` · PoS `[27681]` · SP `[10958]` | Raid (`60m`; SP `10m`) | MotW `+16` stats/`+385` Armor/`+27` Res · AI `+31` Int · PW:F `+70` Stam · PoS `+40` Spirit · SP `+60` SR | `AI`, `PW:F`, `PoS` share `StatBuff` per-stat and overwrite inferior `ElixirStat` elixirs & Camp buffs. |

#### Party-Only Buffs (Dictate Your Optimal 5-Man Group Assignments!)

| Buff Name | Exact `sp=` ID | Radius & Scope | Verified Forever Value | Group-Building Priority |
| :--- | :---: | :---: | :--- | :--- |
| **Devotion Aura** (R7) | `[sp=10293]` | **Party-Only `30 yd`** | **`+735` Armor** | **Tank Group!** (One Paladin aura per Paladin; `SingleAura` per type.) |
| **Retribution Aura** (R5) | `[sp=10301]` | **Party-Only `30 yd`** | **`20` base Holy dmg shield** (scales w/ Paladin Holy SP at `0.06` coeff, `EV-0067`) | **Tank Group** for AoE threat/cleave bosses! |
| **Concentration Aura** | `[sp=19746]` | **Party-Only `30 yd`** | **`35%` spell pushback immunity** | **Healer / Caster Group!** Mandatory on AoE-pulse fights (`Nythus`, `Gloomlurker`, `Well of Sorrow`). |
| **Sanctity Aura** | `[sp=20218]` | **Party-Only `30 yd`** | **`+10%` Holy damage done** | **Ret / Prot Paladin Stack Group!** |
| **Mana Spring Totem** (R4) | `[sp=10494]` | **Party-Only `30 yd`** (`5m`) | `25` MP5 base (`31.25` MP5 w/ `5/5` Restorative Totems) | **Healer / Arcane Mage Group!** |
| **Mana Tide Totem** (R4) | Cast `[1325256]`<br>Aura `[1325257]` | **Party-Only `30 yd`** (`12s`, `5m` CD) | **`363` Mana / `3s`** (`1,452` Mana total) | **Healer / Arcane Mage Group!** |
| **Stoneskin Totem** (R6) | `[sp=10405]` | **Party-Only `30 yd`** (`5m`) | `-30` physical damage taken per hit (up to `-36` talented) | **Tank Group** on fast-hitting / multi-add bosses! |
| **Blood Pact** (R5) | `[sp=11767]` | **Party-Only `20–30 yd`** | **`+54` Stamina** (Imp passive) | **Tank Group** on lethal tank-buster bosses (`Nythus`, `Umbrinoth`). |
| **Dark Inspiration** | `[sp=1326168]` | **Party-Only** (`10s` proc) | **`+3%–15%` Spirit** on Shadow Priest `Mind Blast` & full `Mind Flay` | **Healer / Holy Priest / Resto Druid Group!** |
| **Power Infusion** *(Individual)* | `[sp=10060]` | Target + **Self** (`15s`, `3m` CD) | **`+20%` Spell Damage AND `+20%` Healing Done** to **BOTH** target and Priest caster! | Sync with caster burst or heavy raid-healing windows! |
| **Party Gear Auras** | `Atiesh` (`28142–28145`), `Darkspear [16939]`, `Admiral's Hat [12022]`, `Headmaster's Charge [18264]` | **Party-Only** | Crit / SP / MP5 / Healing / Stam / Int | Place holders in matching DPS/Healer parties (`Atiesh` stacks per staff in party). |

#### Classic+ Forever Camp Structure Buffs (1-Hour Raid-Buff Fallbacks)

When a class buff is missing in 10-man ([The Barrow Deeps](../bosses/barrow-deeps.md)) or split rosters, Forever's deployable Camp Structures grant `~80%`-strength 1-hour buffs that bid in the exact same exclusive category as the full raid buff (strongest always wins; they never double-stack):

| Camp Structure | Aura `sp=` ID (Cast `sp=`) | Effect (`1h`) | Shares Category With (Overwritten By Full Buff) |
| :--- | :---: | :--- | :--- |
| **Lodestone** | `[sp=1230164]` (`[1307254]`) | `+90` Attack Power | `Greater Blessing of Might [25782/25916]` |
| **Sharpening Wheel** | `[sp=1230172]` (`[1307392]`) | `+34` Strength | `Strength of Earth Totem [10441/25362]` |
| **First Aid Kit** | `[sp=1230124]` (`[1307244]`) | `+56` Stamina | `Power Word: Fortitude [10938]` |
| **Incense Candle** | `[sp=1229513]` (`[1307251]`) | `+25` Intellect | `Arcane Intellect [10157]` |
| **Faction Banner** | `[sp=1229718]` (`[1307239]`) | `+32` Spirit | `Prayer of Spirit [27681]` |
| **Enchanted Lute** | `[sp=1230653]` (`[1307234]`) | `+13` All Stats, `+308` Armor, `+22` All Res | `Mark of the Wild [9885]` |
| **Fish Bowl** | `[sp=1230098]` (`[1307245]`) | `+8%` All Stats | `Greater Blessing of Kings [25898]` |
| **Mana Well** | `[sp=1230587]` (`[1307259]`) | `29` MP5 | `Greater Blessing of Wisdom [25894/25918]` |
| **Camp Chair** | `[sp=1229519]` (`[1307229]`) | `+2%` All Critical Strike Chance | `Leader of the Pack [24932]` / `Moonkin Aura [24907]` (`RaidCrit`) |

---

## 5. Cross-Reference Index

- **Consumables, Flasks, Food & Enchants (`sp=` / `ench=`):** [Consumables & Enchants Ledger](./consumables-and-enchants.md)
- **Sim APL Rotations (`wowsims/forever`):** [APL Repository Index](../apls/README.md)
- **Phase 1 Raid Boss & Speedrun Brains:** [Hyjal Summit (Zone 3002, 20m)](../bosses/hyjal-summit.md) · [The Barrow Deeps (Zone 3003, 10m)](../bosses/barrow-deeps.md)
- **Class & Spec Brains:**
  - **Warriors:** [Arms](../classes/warrior-arms.md) · [Fury](../classes/warrior-fury.md) · [Protection](../classes/warrior-protection.md)
  - **Paladins:** [Holy](../classes/paladin-holy.md) · [Protection](../classes/paladin-protection.md) · [Retribution](../classes/paladin-retribution.md)
  - **Hunters:** [Beast Mastery](../classes/hunter-beast-mastery.md) · [Marksmanship](../classes/hunter-marksmanship.md) · [Survival](../classes/hunter-survival.md)
  - **Rogues:** [Assassination](../classes/rogue-assassination.md) · [Combat](../classes/rogue-combat.md) · [Subtlety](../classes/rogue-subtlety.md)
  - **Priests:** [Discipline](../classes/priest-discipline.md) · [Holy](../classes/priest-holy.md) · [Shadow](../classes/priest-shadow.md)
  - **Shamans:** [Elemental](../classes/shaman-elemental.md) · [Enhancement](../classes/shaman-enhancement.md) · [Restoration](../classes/shaman-restoration.md)
  - **Druids:** [Balance](../classes/druid-balance.md) · [Feral](../classes/druid-feral.md) · [Guardian](../classes/druid-guardian.md) · [Restoration](../classes/druid-restoration.md)
  - **Mages:** [Arcane](../classes/mage-arcane.md) · [Fire](../classes/mage-fire.md) · [Frost](../classes/mage-frost.md)
  - **Warlocks:** [Affliction](../classes/warlock-affliction.md) · [Demonology](../classes/warlock-demonology.md) · [Destruction](../classes/warlock-destruction.md)
