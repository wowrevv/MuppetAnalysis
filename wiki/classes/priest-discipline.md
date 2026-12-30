# Discipline Priest — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 Meta Snapshot:** `2026-12-30` ([Weekly Meta](../meta/2026-12-30-weekly-meta.md))
> **APL & Sim Reference:** [`disc_testing.apl.json`](../apls/priest/healer/disc_testing.apl.json) · [`holy_testing.apl.json`](../apls/priest/healer/holy_testing.apl.json) | **Sibling Specs:** [Holy Priest](./priest-holy.md) · [Shadow Priest](./priest-shadow.md)
> **Healer Peers:** [Restoration Druid](./druid-restoration.md) · [Holy Paladin](./paladin-holy.md) · [Restoration Shaman](./shaman-restoration.md) | **Mechanics:** [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) | **Raids:** [Hyjal Summit (20m)](../bosses/hyjal-summit.md) · [The Barrow Deeps (10m)](../bosses/barrow-deeps.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Discipline Priest in **Classic+ Forever** is a **proactive absorb, rapid tank-shielding, and raid-DPS support healer** defined by five reworked or brand-new tools: **`Soul Warding [sp=402000]`** (removes the new 4-second `Power Word: Shield` cooldown and cuts its mana cost by 60%), **`Penance [sp=402174]`** (2-second 3-bolt channel), **`Renewed Hope [sp=425280]`** (`+10%` crit and `-5s` `Weakened Soul` on every single-target heal cast), **`Divine Aegis [sp=431622]`** (15% absorb on non-periodic critical heals), and a **massively buffed dual-target `Power Infusion [sp=10060]`** that now grants `+20%` Spell Damage & Healing to **BOTH the target AND the Priest simultaneously**!

### Live Meta Positioning & Absorb vs. Raw HPS Reality (`2026-12-30`)

| Raid | Disc Priest Top-20 Med HPS | Disc Priest Top-1 Avg HPS | Healer Rank | Why |
| :--- | :---: | :---: | :---: | :--- |
| **[Hyjal Summit (20m)](../bosses/hyjal-summit.md)** (`n=260`) | **785.4 HPS** | **913.4 HPS** | **#5 / 5** *(trails Resto Druid `1,175.5`, [Holy Priest](./priest-holy.md) `1,062.8`, Resto Shaman `884.8`, Holy Paladin `820.2`)* | WCL **does** credit `Power Word: Shield` & `Divine Aegis` absorbs in effective HPS, but PWS's **`10%` `+Healing` coefficient** caps shields at `~1.1k–1.3k`, while Holy Priest gains `Prayer of Mending`, `Spiritual Guidance` (`+25%` Spirit→Heal), `Spiritual Healing` (`+10%`), and `Litany of Light`. |
| **[The Barrow Deeps (10m)](../bosses/barrow-deeps.md)** (`n=167`, `n=7` on Umbrinoth) | **816.4 HPS** | **993.3 HPS** | **#5 / 5** *(trails Resto Druid `1,172.0`, [Holy Priest](./priest-holy.md) `1,087.7`, Holy Paladin `919.4`, Resto Shaman `881.6`)* | In tight 10m comps, guilds often run [Holy Priest](./priest-holy.md) on endurance checks (only **7** Disc logs exist on 8:28 *Umbrinoth*), though Disc thrives on fast burst fights (`Well of Sorrow` `#1` **`1,631.1 HPS`**) and 1-tank spike prevention. |

> [!IMPORTANT]
> **Absorb Value vs. Meter HPS — Why Speedrun & Progression Raids Still Bring 1 Discipline Priest:**
> Do **not** evaluate a Discipline Priest purely on raw WCL HPS against a [Restoration Druid](./druid-restoration.md) or [Holy Priest](./priest-holy.md)! Every Discipline Priest brings four irreplaceable assets that raw throughput healers cannot replicate:
> 1. **Dual-Target `Power Infusion [sp=10060]`:** Buffs a top Fire Mage / Warlock / [Shadow Priest](./priest-shadow.md) / Balance Druid by **`+20%` Spell Damage for 15s** every 3 min **while simultaneously buffing the Disc Priest's own shields and heals by `+20%`** (verified in `sim/priest/talents_discipline.go` and `power_word_shield.go`!).
> 2. **Effective HP (EHP) & Pushback Immunity:** `Power Word: Shield R10 [sp=10901]` expands a tank's or caster's lethal threshold by `~1,150–1,350` HP (`5.7%–16.2%` overheal vs `22%–39%` on HoTs/AoE) AND prevents spell pushback on channeled/casted DPS during raid AoE.
> 3. **Zero-Cooldown `Soul Warding` Raid Blanketing:** Baseline PWS has a **`4.0s` cooldown** in Forever; only `Soul Warding` (`Tier 4 Disc`) unlocks `1.5s`-GCD raid-wide pre-shielding ahead of lethal pulses (*Old Gloomlurker*, *Well of Sorrow*, *Chillhowl*, *Sonya Darkhallow*).
> 4. **Full Core Priest Utility:** 1-hour `Prayer of Fortitude [sp=21564]`, baseline 1-hour `Prayer of Spirit [sp=27681]`, `Prayer of Shadow Protection [sp=27683]`, baseline `Fear Ward [sp=6346]` (all races!), `Dispel Magic [sp=988]` (2 magic effects), `Abolish Disease [sp=552]`, and `Inspiration [sp=14893]` (`+25%` tank Armor).

### Forever-Specific Abilities, Talents & Verified Sim Mechanics (`wowsims/forever`)

All formulas, cooldowns, mana costs, class-flag masks, and edge cases below are verified directly against `wowsims/forever` Go code (`sim/priest/*.go`, `sim/priest/healer/*.go`, `sim/core/spelldata/book_ranks.go`) and DBC tables (`spell_store_inputs.json`):

| Mechanic / Spell | Exact Spell ID(s) | Classic+ Forever Behavior (Verified in Sim Code & DBC) | Critical Difference vs. 2004 Vanilla / TBC |
| :--- | :--- | :--- | :--- |
| **Power Word: Shield** *(R10 Max)* | Cast/Buff: `[sp=10901]` (R10)<br>Debuff: `Weakened Soul [sp=6788]` | **`500` base mana** → **`180` Mana** with `Soul Warding` (`-60%`) × `Mental Agility` (`-10%`, multiplicative in `spell_mod.go`!). **`4.0s` base category CD** → **`0s` CD** with `Soul Warding`. Base absorb `928 + 0.10 × Healing Power`, scaled by **`Improved PWS 3/3 (+20%)`** and **`Power Infusion (+20%)`** (`~1,150–1,350` in P1 gear). **NOT scaled by `Twin Disciplines` (`bit 0 = 0` in class mask!) or generic `% healing done`.** Cannot crit. Generates `0.5×` threat on base absorb **on cast only** — zero threat when damage is absorbed (`EV-0244`). | Baseline **4.0s CD added** in Forever; `Soul Warding` slashes cost by `60%` and removes the CD; `Imp. PWS` buffed from `15% → 20%`. |
| **Soul Warding** *(Disc Tier 4, 1/1)* | `[sp=402000]` | Requires 15 pts in Disc + `Imp. PWS 3/3`. Reduces `Power Word: Shield` cooldown by **`-4.0s`** (`4s → 0s`) and mana cost by **`-60%`**. | Brand-new TBC/Forever cornerstone; transforms PWS from an emergency button into a spam-efficient `180`-mana core tool. |
| **Penance** *(Disc Tier 5, 1/1)* | Cast R4: `[sp=1316995]`<br>Heal Bolt: `[sp=1316991]`<br>Dmg Bolt: `[sp=1316993]`<br>*(R1 talent: `[sp=402174]`)* | **`385` base mana** → **`327` Mana** with `Improved Healing 3/3` (`-15%`). **`12.0s` CD** (**`11.0s`** w/ T1 5pc `[sp=1301703]`), `40 yd` friendly / `36 yd` enemy. `2.0s` channel firing **3 bolts** (`0.0s`, `1.0s`, `2.0s`): each heal bolt does **`850 + 0.19 × Healing Power`** (**`2,550 + 0.57 × Healing Power`** total!) and rolls crit, `Divine Aegis`, `Inspiration`, and `Renewed Hope` (`+10%` crit) **independently**. Each damage bolt does `92 + 0.19 × Spell Power` Holy. | Brand-new WotLK import tuned for Classic+. First bolt lands instantly at `0.0s` (survives movement after initial cast if forced, though clipping loses bolts 2–3). |
| **Renewed Hope** *(Disc Tier 5, 5/5)* | `[sp=425280]` | Requires `Soul Warding`. Against any ally with **`Weakened Soul [sp=6788]`**, your `Flash Heal`, `Lesser Heal`, `Heal`, `Greater Heal`, and `Penance` (all 3 bolts!) gain **`+2%..+10%` critical strike chance**, AND **every cast reduces remaining `Weakened Soul` duration by `1s..5s` (`5s` at 5/5)** — **unconditionally on cast, NOT only on crit!** *(For Penance, WS shortens once on cast, not 3× per bolt — verified in `renewed_hope.go`.)* | **Major Wowhead Guide Error:** Wowhead claims WS only shortens on crits. In-game/sim code shortens WS on **every single cast**, letting `PWS → Penance (-5s) → FH/GH (-5s)` re-shield a tank every `~5–6s`! |
| **Divine Aegis** *(Disc Tier 6, 3/3)* | Talent: `[sp=431622]`<br>Shield: `[sp=431624]` | Non-periodic critical heals (`Penance` bolts, `Prayer of Healing`, `Greater Heal`, `Heal`, `Flash Heal`, `Lesser Heal`) place a **`12s` absorb shield** for **`5% / 10% / 15%`** of the amount healed, stacking up to **`20 × Level = 1,200` max absorb** at L60. Does **NOT** proc from `Renew` ticks (`TestDivineAegisMetricsOnlyRecordDirectCriticalHeals`) or `PWS`. | Brand-new WotLK import; adds `2.3%–3.9%` passive absorb HPS on `#1` logs (`3.6%–8.9%` overheal). |
| **Power Infusion** *(Disc Tier 7, 1/1)* | `[sp=10060]` | `20%` base mana, Instant, `30 yd`, **`3 min` CD**. Increases spell damage and healing done by **`+20%` for `15s`** on **BOTH the target AND the Priest!** Verified in `talents_discipline.go` & `power_word_shield.go` (also boosts PWS strength by `+20%`). | Massive Forever buff vs. 2004 Vanilla (where casting PI on a caster gave the Priest nothing). Zero selfish trade-off! |
| **Prayer of Healing** *(P1 Max: R4)* | R4 `[sp=10961]`<br>*(R5 `[sp=25316]` is Phase 2 AQ20!)* | `1,030` Mana, `3.0s` cast, `583 + 0.286 × Healing Power` per target. **Reworked targeting in Forever:** Castable on **ANY party in the raid** (heals the target's entire party + their pets within **`40 yds` of the target**, up from 30 yds around the caster in 2004 Vanilla; `TestPrayerOfHealingHealsTheWholePartyAndItsPets`). | Eliminates Vanilla's "must be in the damaged group" lock! Powered **`40.8%`** of `#1` Bandalar's HPS (`3.6k` avg cast across 5 targets!). |
| **Meditation** *(Disc Tier 3, 3/3)* | `[sp=14521]` | Allows **`17% / 33% / 50%`** of Spirit mana regeneration to continue while casting. Forever Spirit regen (`sim/core/mana.go`): `Spirit / 4` MP/s up to 50 Spirit, then **`6.25 + Spirit / 8` MP/s** above 50, credited on smooth `100ms` ticks → **`0.3125 MP5` per Spirit while casting** at 3/3. | **3.3× stronger** than 2004 Vanilla's `15%` in-cast regen. Compounds massively with `Insight [8216]`, `Blue Dragon`, `Serenity Field`, and `Innervate`. |
| **Mental Strength** *(Disc Tier 2, 5/5)* | `[sp=18551]` | Increases total Intellect by **`+2% / +4% / +6% / +8% / +10%`** (`TraitPoints` curve: `10%` at 5/5, NOT `15%`). | Reworked from Vanilla's `+10%` Max Mana into `+10%` total Intellect (now scales Spell Crit too!). |
| **Twin Disciplines** *(Disc Tier 1, 5/5)* | `[sp=1225132]` | Increases damage and healing of instant-cast spells (`Renew`, `Holy Nova`, `SW:P`, `SW:D`, `DP`, `PoM`) by **`+1%..+5%`**. **Does NOT affect `Power Word: Shield`.** | Mandatory T1 filler en route to deep Disc (`Power in Light` / `Wand Spec` have zero healing value). |
| **Inner Focus** *(Disc Tier 3, 1/1)* | `[sp=14751]` | Instant, off-GCD, **`3 min` CD**. Next spell costs **`0` Mana (`-100%`)** and gains **`+25%` critical strike chance** (if non-periodic). Best paired with **`Prayer of Healing R4 [sp=10961]`** (`1,030` mana saved + `+25%` crit across 5+ targets for 5 `Divine Aegis` rolls!) or `Greater Heal R4`. | Unchanged core mana/crit CD; never sit on it! |
| **Improved Healing** *(Holy Tier 4, 3/3)* | `[sp=14912]` | Reduces mana cost of `Lesser Heal`, `Heal`, `Greater Heal`, **`Penance`**, and `Prayer of Mending` by **`-5% / -10% / -15%`**. | Now includes **`Penance`** (`385 → 327` Mana), making 20 pts into Holy virtually mandatory. |
| **Holy Binding** *(Holy Tier 4, 1/1)* | Talent: `[sp=1328569]`<br>Heal: `[sp=1328570]` | Whenever you cast `Flash Heal` on an ally other than yourself, you are healed for **`50%`** of that amount with **zero threat** (`TestHolyBindingHealsThePriestForFlashHealOnOthers`). | Brand-new Forever 1-pt Holy talent (mini Binding Heal). Taken by `#1` Bandalar, `#1` Wild King, and Wowsims `DiscTalents`. |
| **Baseline Class Changes** | `Fear Ward [sp=6346]`<br>`Divine Spirit [sp=27841]`<br>`Devouring Plague [sp=19280]`<br>`SW: Death [sp=1309636]` | **`Fear Ward`** (3m CD/dur) and **`Devouring Plague`** (24s CD) are **trained baseline by ALL races**. **`Divine Spirit` / `Prayer of Spirit [sp=27681]`** moved from Disc talent to baseline trainer (1-hr dur). **`Shadow Word: Death`** is baseline (18s CD, `30%` max HP backlash if target lives). | Dwarves are no longer mandatory for Fear Ward; Disc no longer spends a talent point on Divine Spirit. |
| **Downranking Penalty (`HealCoefficientShare`)** | — | Verified in `TestLowHealRanksKeepLessOfTheirHealingCoefficient` (`EV-0243`): healing ranks keep `100%` of `+Healing` coeff only if **`MaxLevel >= 48`**; below 48, coeff drops linearly by `5%`/level to a `10%` floor: `max(0.10, (MaxLevel + 32 - 60) / 20)`. | **Kills `Heal R3 [6063]` (`25%` share!) and `Heal R4 [6064]` (`55%` share!)**; makes **`Greater Heal R1 [2060]` (`85%` share)** and **`R2 [10963]` (`100%` share)** vastly superior! |
| **Phase 2 AQ20 Book Ranks** | `GH R5 [25314]`<br>`Renew R10 [25315]`<br>`PoH R5 [25316]` | Verified in `sim/core/spelldata/book_ranks.go`: **UNAVAILABLE in Phase 1!** Live Phase 1 max ranks are **`PWS R10 [10901]`**, **`Penance R4 [1316995]`**, **`PoH R4 [10961]`**, **`GH R4 [10965]`**, **`FH R7 [10917]`**, **`Renew R9 [10929]`**. | **Wowhead Guide Error:** Wowhead's Rotation & Abilities pages erroneously link `[sp=25314]`, `[sp=25315]`, and `[sp=25316]`. |

### Race & Priest-Specific Racial Spells (Forever Patch 1.60.1)

Priests are available to **Human, Dwarf, Night Elf, Gnome** (Alliance — **Gnome Priest is new in Forever!**) and **Undead, Troll** (Horde). **Gnome is the live Phase 1 parsing king** (`2` of `3` `#1` deep dives — `#1` Council `Binky Bounce` & `#1` Wild King `Demi Boo` — are Gnomes!):

| Race | Faction | General Racials | Priest-Only Racial Spells (L10 / L20) | Raid Verdict |
| :--- | :---: | :--- | :--- | :--- |
| **Gnome** | Alliance | **`Eureka! [sp=1259823]`** (`2m` CD: `-10%` mana cost & `+10%` non-periodic dmg/heal for `8s`), `Expansive Mind [20591]` (+max mana), `Escape Artist [20589]` | **`Contingency Plan R5 [sp=1277640]`** (`10m` CD: `30s` ward on ally; dropping `<35%` HP triggers `926` absorb `[1277466]` + `134`/tick HoT `[1277460]`), `Confounding Flash [1277455]` (`3s` AoE disorient) | **Alliance & Overall BiS.** `Eureka!` on 2m CD directly fuels PoH/Penance/GH bursts, and `Contingency Plan` is a cheat-death tank save (`Binky Bounce` procced `3.0k` effective heal on `#1` Council!). |
| **Human** | Alliance | **`The Human Spirit [20598]`** (`+10%` Spirit — compounds with `Meditation` + `Insight`!), **`Ruthless [20597]`** (`+1%` Spell Crit — fuels `Divine Aegis` & `Inspiration`), `Will to Survive [1259718]` | **`Divine Grace R7 [sp=1277378]`** (`10m` CD: `0`-mana instant `1,383 + 0.429×Heal` on ally `<50%` HP — **and REMOVES `Weakened Soul`!** Cannot self-cast), `Feedback [13896]` | **Co-BiS Alliance (Tank Sustain).** Best passive regen/crit racials AND `Divine Grace` enables an instant emergency `Divine Grace → PWS R10` double-save through Weakened Soul! |
| **Night Elf** | Alliance | **`Elune's Light [sp=1259799]`** (`3m` CD: **`+10%` Crit for `15s`** — huge `Divine Aegis` + `PoH` crit burst!), `Quickness [20582]`, `Shadowmeld [20580]` | `Starshards [10797]`, `Elune's Grace [2651]` (`50%` dodge/miss for `15s`) | **Strong Burst Throughput** (`Elune's Light` pairs cleanly with `Power Infusion` + `PoH` spam). |
| **Undead** | Horde | **`Will of the Forsaken [7744]`** (Fear/Charm break), **`Cannibalize [20577]`** (`7%` HP + **`7%` Mana** per 2s off corpses on trash!), `Touch of the Grave [1260201]` | **`Dark Sacrifice R5 [sp=1277328]`** (`10m` CD: spends `1,600` HP over `15s` to restore **`1,600 + Spirit` Mana** — `~2,000+` Mana!), `Touch of Weakness [2652]` | **BiS Horde.** `Dark Sacrifice` (`~2k` in-combat mana) + `WotF` on fear bosses (*Gharalis*, *Kathris*, *Wild King*, *Torment*) + `Cannibalize` mana recovery on trash speedruns. |
| **Troll** | Horde | **`Berserking [20554]`** (`+10%` cast/attack speed for `15s`), `Rapid Regeneration [1260270]` | `Hex of Weakness [9035]` (`-20%` target healing & melee AP), `Shadowguard [18137]` | **Horde Burst Alt.** `Berserking` speeds up `PoH`/`GH` windows, but lacks `Dark Sacrifice`'s mana return. |
| **Dwarf** | Alliance | `Stoneform [20594]` (Bleed/Poison/Disease clear + `-10%` phys dmg), `Artisan's Precision [1259719]` (`+1%` hit — wasted on healing) | **`Desperate Prayer R7 [sp=19243]`** (`10m` CD: instant `1,383 + 0.429×Heal` self-heal), `Chastise [1277335]` | **Defensive Only.** Since `Fear Ward` is now baseline for all races, Dwarf trails Gnome/Human/NE in PvE throughput. |

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### Mandatory Discrepancy Callout: Guide vs. Sim vs. Live Top-20 (`2026-12-30`)

> [!WARNING]
> **Three Critical Discrepancies Across Sources:**
> 1. **All 3 Sources Agree on `31/20/0` — Unanimous `91.5%` Hyjal / `89.8%` Barrow Meta Dominance!** Unlike many specs, Wowhead, Wowsims (`DiscTalents`), and Live Top-20 (`388 / 427 = 90.9%` combined parses!) all converge on the **exact same 31-point Discipline tree**.
> 2. **Holy 20-Point Flex Divergence:**
>    - **Wowhead Raid Guide (`31/20/0`):** Drops `Twilight Focus 3/3` AND `Holy Binding 1/1` to take **`Divine Fury 5/5` + `Blessed Recovery 1/3`** (a near-dead PvP/solo point in raids).
>    - **Wowsims `DiscTalents` & `#1` Bandalar (`Upsetti Spaghetti`):** Takes **`Twilight Focus 3/3` + `Divine Fury 2/5` + `Holy Binding 1/1`** (optimal pushback protection + free self-heal on `Flash Heal`!).
>    - **`#1` The Wild King (`Demi Boo`):** Drops `Twilight Focus 3/3` (relying on Paladin `Concentration Aura` + self-PWS!) to take **BOTH `Divine Fury 5/5` AND `Holy Binding 1/1`**.
>    - **`#1` Council of Thorns (`Binky Bounce`):** Drops `Twilight Focus 3/3` & `Holy Binding 1/1` to take **`Divine Fury 5/5` + `Holy Nova 1/1`** (zero-threat instant movement/trash AoE).
> 3. **Wowhead Overview Self-Contradiction:** Wowhead's Overview claims *"Most of the advantages above can also be brought by a Holy Priest that takes the Power Word: Shield talents."* **False!** A deep [Holy Priest](./priest-holy.md) taking `Prayer of Mending` (`31+` Holy) can spend at most `20` points in Discipline — it can barely reach `Soul Warding` (Tier 4, 16th pt) at the expense of `Meditation`/`Mental Agility`, and is **mathematically locked out of `Penance` (T5), `Renewed Hope` (T5), `Divine Aegis` (T6), and `Power Infusion` (T7)**!

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype | Hyjal Summit (20m, `n=260`) | The Barrow Deeps (10m, `n=167`) | World `#1` Bosses Won | Key Trade-Offs & Use Case |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`31/20/0`** | **Standard Deep Discipline + Holy Core** *(Wowhead, Wowsims, 3/3 `#1` Deep Dives)* | **238 / 260 (91.5%)** | **150 / 167 (89.8%)** | **21 / 22** *(13/13 Hyjal, 8/9 Barrow)* | **Uncontested Raid BiS.** Captures EVERY Disc core talent (`Soul Warding`, `Penance`, `Renewed Hope 5/5`, `Divine Aegis 3/3`, `Power Infusion`) + `Holy Spec 5/5`, `Inspiration 3/3`, `Improved Healing 3/3`, and Holy flex (`Holy Binding` / `Divine Fury` / `Twilight Focus`). |
| **`32/19/0`** | **1-Pt Disc Utility Flex** *(`#1` Amethrax `Prayer Ofbending`)* | **12 / 260 (4.6%)** | **11 / 167 (6.6%)** | **1 / 22** *(Amethrax)* | Moves 1 Holy flex point (`Divine Fury` or `Holy Binding`) into Disc Tier 2/4 (`Silent Resolve 1/3` `-10%` threat / `-5%` CC, or `Imp. Inner Fire 1/3`, or `Holy Precision 1/3`). |
| **`26/25/0`** | **No-PI / `Spiritual Guidance` Hybrid** | **8 / 260 (3.1%)** | **2 / 167 (1.2%)** | **0 / 22** | Drops `Power Infusion` + `Divine Aegis` (or `Renewed Hope`) to grab `Spiritual Guidance 5/5` (`+25%` Spirit→Heal) or `Litany of Light 2/2` in Holy. **Generally inferior:** if you drop `Power Infusion` & `Divine Aegis`, play full [Holy Priest](./priest-holy.md) (`19/32/0` or `20/31/0`) for `Prayer of Mending` + `+10%` `Spiritual Healing`! |
| **`27/24/0` / `29/22/0` / `33/18/0` / `34/17/0` / `30/21/0`** | **Minor Preference / Dungeon Splits** | **2 / 260 (0.8%)** | **4 / 167 (2.4%)** | **0 / 22** | Minor point shifts; Wowhead Dungeon (`33/18/0`) grabs `Wand Spec 2/2` + `Holy Precision 1/3` + `Holy Nova 1/1` (skip in raids). |
| **Deep Shadow Dip (`Dark Inspiration`)** | **23+ Shadow Support Spec** *(mentioned in Wowhead)* | **0 / 260 (0.0%)** | **0 / 167 (0.0%)** | **0 / 22** | **Dead in Raids (`0%`).** Dropping 23+ points into Shadow for `Dark Inspiration [1326159]` (`+15%` party Spirit on Mind Blast / full Mind Flay) guts both `Power Infusion`/`Penance` AND Holy healing — let a [Shadow Priest](./priest-shadow.md) provide it! |

### Decoded `31/20/0` Core Skeleton & Holy Flex Variants

#### Mandatory 31-Point Discipline Core (Identical in Wowhead, Wowsims & 3/3 `#1` Deep Dives)
- **Tier 1 (5):** `Twin Disciplines 5/5 [sp=1225132]` (`+5%` instant dmg/heal)
- **Tier 2 (5):** `Mental Strength 5/5 [sp=18551]` (`+10%` total Intellect)
- **Tier 3 (10):** `Mental Agility 3/3 [sp=14520]` (`-10%` instant mana cost), `Inner Focus 1/1 [sp=14751]`, `Improved Power Word: Shield 3/3 [sp=14748]` (`+20%` PWS absorb), `Meditation 3/3 [sp=14521]` (`50%` Spirit regen while casting)
- **Tier 4 (1):** `Soul Warding 1/1 [sp=402000]` (`-4.0s` PWS CD → `0s`, `-60%` PWS mana cost)
- **Tier 5 (6):** `Penance 1/1 [sp=402174]`, `Renewed Hope 5/5 [sp=425280]` (`+10%` crit & `-5s` Weakened Soul on ST heal casts)
- **Tier 6 (3):** `Divine Aegis 3/3 [sp=431622]` (`15%` crit heal absorb, `1,200` cap, `12s`)
- **Tier 7 (1):** `Power Infusion 1/1 [sp=10060]` (`+20%` spell dmg & healing to **both** Priest & target for `15s`)

#### Mandatory 14-Point Holy Core + 6 Flex Points (Choose 1 of 3 Live-Proven Templates)
- **Mandatory Holy (14):** `Improved Renew 3/3 [14908]` *(3 bridge pts if skipping Twilight Focus; flex if taking Twilight Focus)*, `Holy Specialization 5/5 [14889]` (`+5%` Holy crit), `Inspiration 3/3 [14892]` (`+25%` tank Armor on crits), `Improved Healing 3/3 [14912]` (`-15%` mana cost on `Penance`, `Greater Heal`, `Heal`).
- **Template A — Maximum Cast Speed + Self-Sustain (`#1` Wild King `Demi Boo`):** `Improved Renew 3/3` + **`Divine Fury 5/5 [18530]`** (`2.5s` `Greater Heal`!) + **`Holy Binding 1/1 [1328569]`** (`50%` zero-threat self-heal on `Flash Heal`). **Best default for Alliance raids with Paladin `Concentration Aura` (`35%` pushback resist + PWS immunity).**
- **Template B — Anti-Pushback / Horde Default (`#1` Bandalar `Upsetti Spaghetti` & Wowsims `DiscTalents: 005005031330011531-335020030301`):** **`Twilight Focus 3/3 [14913]`** (`70%` pushback resist on `PoH`/`Penance`/`GH`!) + `Improved Renew 3/3` + `Divine Fury 2/5` (`2.8s` GH) + **`Holy Binding 1/1`**. **Best on Horde (no Concentration Aura) or heavy raid-tick bosses where `Prayer of Healing R4` pushback ruins throughput (*Bandalar*, *Old Gloomlurker*, *Well of Sorrow*).**
- **Template C — `Holy Nova` / Speed-Clear Variant (`#1` Council `Binky Bounce`):** `Improved Renew 3/3` + **`Divine Fury 5/5`** + **`Holy Nova 1/1 [15237]`** (skips `Twilight Focus` & `Holy Binding`). Strong on heavy-movement multi-target bosses and fast trash packs; swap 1 pt from `Improved Renew` to `Holy Binding` if you cast minimal Renews!

---

## 3. Rotation, Cooldowns & Translated Sim APL

### Live `#1` Deep-Dive Healing & Cast Breakdown Proof (How `#1` Disc Priests Actually Play)

| Spell | `#1` Bandalar (`Upsetti Spaghetti`, `113.7s`, `858.5 HPS`) | `#1` Council (`Binky Bounce`, `250.1s`, `862.9 HPS`) | `#1` Wild King (`Demi Boo`, `202.3s`, `804.4 HPS`) | Forensic Takeaway |
| :--- | :---: | :---: | :---: | :--- |
| **`Power Word: Shield R10 [10901]`** | **`40.37%`** (`35` casts, `18.5` CPM, `1.1k` avg, `5.7%` OH) | **`26.66%`** (`44` casts, `10.6` CPM, `1.3k` avg, `0%` OH) | **`48.30%`** (`66` casts, `19.6` CPM, `1.2k` avg, `16.2%` OH) | **Uncontested #1 Pillar (`27%–48%` of HPS).** `180` Mana, `0s` CD, near-zero overheal (`0%–16%`). |
| **`Prayer of Healing R4 [10961]`** | **`40.80%`** (`11` casts, `55` hits, `3.6k` avg, `22.2%` OH) | **`9.21%`** (`5` casts, `25` hits, `4.0k` avg, `5.4%` OH) | **`14.40%`** (`9` casts, `44` hits, `2.6k` avg, `38.9%` OH) | **Co-#1 on AoE Bosses!** `40 yd` target-party casting makes PoH R4 a `3.6k–4.0k`/cast monster! |
| **`Penance R4 [1316991]`** *(3 bolts/channel)* | **`9.09%`** (`12` bolts ≈ `4` casts, `740`/bolt, `28.6%` OH) | **`24.76%`** (`53` bolts ≈ `18` casts, `1.0k`/bolt, `37.7%` crit!, `9.1%` OH) | **`14.61%`** (`34` bolts ≈ `11` casts, `767`/bolt, `22.1%` OH) | **Primary Single-Target & WS-Shortener.** `327` Mana, `37.7%` crit rate w/ `Renewed Hope`! |
| **`Greater Heal R4 [10965]`** *(+ `R1 [2060]`)* | `0%` *(fast `1:54` AoE fight)* | **`18.04%`** (`13× R4` `2.2k` + **`7× R1` `1.5k`**, `0%–9.8%` OH!) | **`10.18%`** (`7× R4`, `2.4k` avg, `3.6%` OH) | **Core Tank Filler (`0` casts of `Heal R3/R4` across ALL 3 `#1`s!).** Downrank to **`GH R1 [2060]`** or `GH R2 [10963]`, NEVER `Heal`! |
| **`Flash Heal R7 [10917]`** | `2.56%` (`2` casts) | **`7.44%`** (`13` casts, `1.2k` avg, `38.5%` crit, `0%` OH) | **`8.25%`** (`14` casts, `959` avg, `50.0%` crit, `26.1%` OH) | Fast WS-shortener & spot save; fuels `Holy Binding` (`+0.9%` free self-heal) + `Renewed Hope` crits! |
| **`Renew R9 [10929]`** | `4.04%` (`3` casts, `31.0%` OH) | **`8.59%`** (`10` casts, `36.6%` up, `15.7%` OH) | `0.98%` (`1` cast) | **Situational Tank / Movement HoT only** — does NOT proc `Divine Aegis`, `Inspiration`, or `Renewed Hope`! |
| **`Divine Aegis [431624]`** | `2.29%` (`35` hits, `8.9%` OH) | **`3.92%`** (`49` hits, `3.7%` OH) | `2.35%` (`33` hits, `0%` OH) | Passive crit absorb bonus (`~20–34 HPS`); scales directly with `PoH`/`Penance`/`FH`/`GH` crit rate. |
| **Total Active CPM** | **`36.4` CPM** | **`40.5` CPM** *(incl. 7 Wand shots + Contingency Plan)* | **`50.4` CPM** *(incl. `14` Matron's Call procs + 34 Penance bolts)* | Relentless GCD cadence (`18–20` PWS/min on raid-shield fights!). |

---

### Exact Translated Wowsims Forever APL ([`disc_testing.apl.json`](../apls/priest/healer/disc_testing.apl.json))

The synced Wowsims Forever Discipline APL is a minimalist 4-line testing stub (`TestHealerPriest-Disc-RaidHealing10`: `482.1 HPS` in blue placeholder gear vs. `700.3 HPS` Holy). Here is its exact translated logic:

1. Cast **Power Word: Shield Rank 8 `[sp=10899]`** on a random friendly target if **`Weakened Soul [sp=6788]`** is inactive.
2. Cast **Renew Rank 8 `[sp=10928]`** on a random friendly target if `Renew R8` is inactive.
3. Cast **Penance Rank 4 (Heal) `[sp=1316991]`** on a random friendly target whenever off cooldown.
4. Cast **Heal Rank 3 `[sp=6063]`** on a random friendly target if **`Weakened Soul [sp=6788]`** is active.

> [!CAUTION]
> **CRITICAL SIM APL vs. LIVE `#1` DISCREPANCIES — DO NOT FOLLOW `disc_testing.apl.json` LITERALLY!**
> 1. **Dead `Heal R3 [sp=6063]` Filler:** `Heal R3` (`MaxLevel=33`) suffers a catastrophic **`75%` `+Healing` coefficient penalty (`share = 0.25`)** in Forever! Even Wowhead's recommended `Heal R4 [sp=6064]` (`MaxLevel=39`) suffers a **`45%` penalty (`share = 0.55`)**! **All 3 live `#1` Disc Priests cast ZERO `Heal` ranks**, using **`Greater Heal R4 [10965]`** (`100%` coeff), **`Greater Heal R1 [2060]`** (`85%` coeff), or **`Flash Heal R7 [10917]`** (`100%` coeff) instead!
> 2. **Downranked `PWS R8 [10899]`:** With `Soul Warding`, **`Power Word: Shield R10 [sp=10901]`** costs only **`180` Mana** (`500 × 0.40 × 0.90`). Downranking to R8 saves just `52` mana while losing **`~300` absorb** per GCD — **0% of `#1` logs downrank PWS!**
> 3. **Over-Prioritizes `Renew R8 [10928]`:** Placing Renew #2 wastes GCDs on a HoT that **cannot trigger `Divine Aegis`, `Inspiration`, or `Renewed Hope`** (`#1` Bandalar & `#1` Wild King cast only `1–3` Renews total!).
> 4. **Missing Core Raid Spells & CDs:** The sim APL omits **`Prayer of Healing R4 [sp=10961]`** (`40.8%` of `#1` Bandalar's HPS!), **`Inner Focus [sp=14751]`**, **`Power Infusion [sp=10060]`**, **`Major Mana Potion [13444]`**, and **`Dark/Demonic Rune [20520/12662]`**!

---

### Authoritative Live Raid Priority & Healing Loop

#### A. Pre-Pull (`-10.0s` to `0.0s`)
1. Verify 1-hour raid buffs (`Prayer of Fortitude [21564]`, `Prayer of Spirit [27681]`, `Prayer of Shadow Protection [27683]`), `Inner Fire [10952]` (always up!), `Fear Ward [6346]` on Main Tank (if Fear boss!), and `Lesser Mana Oil [20747]`.
2. **`-4.0s`:** Pre-shield Main Tank (and Off-Tank) with **`Power Word: Shield R10 [sp=10901]`** (`30s` shield, `15s` Weakened Soul — expires early so you can immediately re-shield on pull spikes; **note:** warn Warrior/Bear tanks if they need initial rage from the very first melee swing, and instead land PWS at `+1.0s` right after their first threat global!).
3. **`-2.5s`:** On predictable pull-AoE bosses (*Bandalar*, *Old Gloomlurker*, *Well of Sorrow*, *Chillhowl*), pre-shield priority casters/squishies (`180` Mana each, `1.5s` GCD) and/or pre-cast `Renew R9 [10929]` on the Main Tank.
4. **Assign `Power Infusion [sp=10060]` macro target** before pull (top Fire Mage / Warlock / [Shadow Priest](./priest-shadow.md) / Balance Druid) so you can fire PI on pull or lined up with boss burst/AoE windows without target-fumble!

#### B. Single-Target Tank Anchor Priority (The `Renewed Hope` Loop)
Discipline's signature single-target loop abuses **`Renewed Hope 5/5 [sp=425280]`** (`+10%` crit + `-5s` Weakened Soul per cast):
1. **`Power Word: Shield R10 [sp=10901]` (`180` Mana, Instant, `0s` CD):** Keep on the active tank whenever `Weakened Soul [sp=6788]` falls off (`15s` base → **`~5–6s` effective cycle** with Renewed Hope!).
2. **`Penance R4 [sp=1316995]` (`327` Mana, `2.0s` channel, `12s` CD / `11s` w/ T1 5pc):** Cast on cooldown on your shielded/Weakened-Soul tank! All **3 bolts** gain `+10%` crit (`~35%–40%` crit rate → multiple `Divine Aegis` + `Inspiration` triggers!) AND the cast immediately cuts `Weakened Soul` by **`-5.0s`** (`15s → ~8.5s` remaining after channel!).
   - **Never clip `Penance`!** Bolts fire at `0.0s`, `1.0s`, and `2.0s` — canceling early forfeits a full `~1,000+` heal bolt (`33%` of the spell's value).
3. **WS-Shortening Filler (while `Weakened Soul` is active & `Penance` is on CD):**
   - **Heavy Tank Damage / `>2.5k` Deficit:** **`Greater Heal R4 [sp=10965]`** (`557` Mana w/ `Imp. Healing`, `2.5s` w/ `Divine Fury 5/5`, `+10%` Renewed Hope crit, `-5s` WS!).
   - **Moderate Sustained Tank Damage (Mana-Conscious):** Downrank to **`Greater Heal R2 [sp=10963]`** (`387` Mana, `100%` coeff) or **`Greater Heal R1 [sp=2060]`** (`315` Mana, `85%` coeff — used `7×` at `0%` OH by `#1` Council!). **Stop-cast** if the tank gets topped before cast finish.
   - **Fast Spike / Movement / Self-Injured:** **`Flash Heal R7 [sp=10917]`** (`380` Mana, `1.5s`, `+10%` Renewed Hope crit, `-5s` WS, AND heals **you for 50%** via `Holy Binding [sp=1328569]`!).
4. **Re-shield immediately** as soon as `Weakened Soul` clears (`PWS → Penance [-5s] → GH/FH [-5s]` clears WS in `~5.0–5.5s`!).
5. **Urgent Dispels:** `Dispel Magic R2 [sp=988]` (2 magic effects per GCD, `-10%` cost via Mental Agility) and `Abolish Disease [sp=552]` override throughput casts on lethal/CC debuffs.

#### C. 2–3 Target / Multi-Tank Cleave Priority (*Council of Thorns*, *Sylvestris*, *Khalith*)
1. Rotate **`Power Word: Shield R10 [sp=10901]`** across all active tanks (`1.5s` GCD per tank, `180` Mana each — zero cooldown thanks to `Soul Warding`!).
2. Fire **`Penance R4 [sp=1316995]`** on cooldown onto whichever Weakened-Soul tank is taking active spike hits (`+10%` crit + refreshes `Inspiration` `+25%` armor!).
3. Weave **`Flash Heal R7 [sp=10917]`** (for fast switches + `Holy Binding` self-heal) and **`Greater Heal R4 / R1`** on the hardest-hit tank; maintain **`Renew R9 [sp=10929]`** only on off-tanks/rot targets when moving or juggling 3+ targets (`#1` Council cast `10` Renews = `8.6%` HPS).

#### D. Raid-Wide AoE & Trash Priority
1. **3+ Injured Players in the SAME 5-Man Party (`40 yd` radius around target!):** Cast **`Prayer of Healing R4 [sp=10961]`** (`1,030` Mana, `3.0s` cast) on ANY player in that injured party! Always pair your first PoH burst with **`Inner Focus [sp=14751]`** (`0` Mana + `+25%` crit on all 5+ party members & pets = massive `Divine Aegis` shield wave!).
2. **Pre-Scripted Raid-Wide Burst / Scattered Damage (`<3` hurt per party):** Blanket **`Power Word: Shield R10 [sp=10901]`** across fragile casters/healers/marked players (`1.5s` GCD, `180` Mana, `0` overheal if timed ahead of AoE ticks — `#1` Wild King cast **`66` shields = `19.6` CPM!**).
3. **Emergency Moving AoE / Trash Packs:** If talented (`Template C`), weave **`Holy Nova [sp=27801]`** (zero threat!) while running with melee on trash packs. During zero-healing trash/boss lulls, weave **Wand (`Shoot [5019]`)** (triggers FSR mana regen!), **`Penance` (offensive)**, or **`Smite`** — avoid `Devouring Plague [19280]` on long bosses unless swimming in mana.

#### E. Major Cooldown, Trinket & Mana Alignment
- **`Power Infusion [sp=10060]` (`3m` CD, `15s`):** Cast on your assigned top caster DPS **on pull (`0:02–0:05`)** OR aligned with their burst cooldowns (`Arcane Power`, `Combustion`) AND your own heavy shield/PoH window — remember **YOU also receive `+20%` Healing & PWS absorb for 15s!** On `3:10+` bosses (*Ala'ro*, *Council*, *Nythus*, *Wild King*, *Sonya*, *Umbrinoth*), casting early guarantees **2–3 full uses** (`#1` Council got `2× PI` in `250s`!).
- **`Inner Focus [sp=14751]` (`3m` CD, off-GCD):** Macro with **`Prayer of Healing R4 [sp=10961]`** (`1,030` Mana saved + `+25%` crit × 5 targets!) or `Greater Heal R4` (`557` Mana saved). Cast inside the first `0:30–0:45` so it cycles 2× on `3:30+` fights.
- **`Major Mana Potion [item=13444]` (`[sp=17531]`, `2m` CD) & `Dark/Demonic Rune [20520/12662]` (`2m` CD):** Pop your first pair as soon as you drop **`2,200+` Mana below max** (`~65%–70%` Mana) so both cycle 2–4× on long bosses (`#1` Council used `2× Mana Pot + 2× Dark Rune + Mindtap + 2× Eureka!`).
- **`Eureka! [sp=1259823]` (Gnome, `2m` CD, `8s`) & `Elune's Light [sp=1259799]` (NE, `3m` CD, `15s`):** Sync `Eureka!` (`-10%` mana, `+10%` heal) with `PoH R4` + `Penance` burst sequences; sync `Elune's Light` (`+10%` crit) with `PoH`/`Penance` for `Divine Aegis` procs.
- **`Serenity Field [272439]` (`+72` Spi, `6m` CD) / `Burst of Knowledge [11832]` (`-150` Mana for `10s`, `6m` CD) / `Second Wind [11819]` (`1,260` Mana in Hyjal!):** Pop `Serenity Field` during **`Insight [sp=1299796]`** (`+100%` Spirit) or **`Innervate [sp=29166]`** (`2/3` `#1` Disc Priests received Innervate on speed/parse kills!). Pop `Burst of Knowledge` during a `PWS R10` (`180 → 30` Mana!!) + `PoH R4` (`1,030 → 880` Mana) window!
- **Racial Saves:** Gnome **`Contingency Plan [1277640]`** — pre-cast on Main Tank right before a tank-buster phase (*Council*, *Sonya Shadow Strike*, *Umbrinoth*); Human **`Divine Grace [1277378]`** — instant `<50%` tank save + removes Weakened Soul for instant follow-up PWS; Undead **`Dark Sacrifice [1277328]`** — pop as soon as you are missing `2,000+` Mana during a non-lethal healing window.

#### Complete Level 60 Spell Rank & Downranking Reference (Verified from DBC)

| Spell & Rank | Spell ID | Base Mana *(Talented `31/20/0`)* | Cast / CD | Base Effect | `+Healing` Coeff *(Actual)* | `MaxLevel` (`Share`) | Phase 1 Raid Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Power Word: Shield R10** *(Max)* | `[sp=10901]` | `500` (**`180`** w/ SW+MA) | Instant / **`0s`** | `928` (`1,114` w/ Imp. PWS) | **`10.0%`** (`12.0%` w/ Imp. PWS) | `65` (`100%`) | **Core #1 Button — NEVER Downrank** |
| **Power Word: Shield R8** *(Sim APL)* | `[sp=10899]` | `355` (`128` w/ SW+MA) | Instant / `0s` | `680` (`816` w/ Imp. PWS) | `10.0%` | `53` (`100%`) | **Skip** — loses `~300` absorb for `52` mana |
| **Penance R4** *(Max)* | Cast `[sp=1316995]`<br>Bolt `[sp=1316991]` | `385` (**`327`** w/ IH) | `2.0s` ch. / **`12s`** (`11s` T1 5pc) | `850 × 3` = **`2,550`** | `19.0% × 3` = **`57.0%`** | `60` (`100%`) | **Core #1 ST Heal & `-5s` WS Shortener** |
| **Prayer of Healing R5** *(AQ20 Book)* | `[sp=25316]` | `1,070` | `3.0s` | `649 × 5+` | `28.6% × 5+` | `69` (`100%`) | **Unavailable in Phase 1** |
| **Prayer of Healing R4** *(P1 Max)* | `[sp=10961]` | **`1,030`** | `3.0s` | **`583 × 5+`** (`2,915+`) | **`28.6% × 5+`** (`143%+`) | `69` (`100%`) | **Core AoE Bomb (`40 yd` ANY party + pets!)** |
| **Greater Heal R5** *(AQ20 Book)* | `[sp=25314]` | `710` (`604`) | `2.5s`* | `1,960` | `85.7%` | `65` (`100%`) | **Unavailable in Phase 1** |
| **Greater Heal R4** *(P1 Max)* | `[sp=10965]` | `655` (**`557`** w/ IH) | `2.5s`* | **`1,782`** | **`85.7%`** (`100%`) | `63` (`100%`) | **Primary Tank Spike Bomb (`-5s` WS)** |
| **Greater Heal R2** *(HPM Sweet Spot)* | `[sp=10963]` | `455` (**`387`** w/ IH) | `2.5s`* | `1,099` | **`85.7%`** (`100%`) | `51` (`100%`) | **Best Full-Coeff Sustain Downrank** |
| **Greater Heal R1** *(Budget Filler)* | `[sp=2060]` | `370` (**`315`** w/ IH) | `2.5s`* | `844` | **`72.8%`** (`85%`) | `45` (`85%`) | **Proven `#1` Council Efficient Filler** |
| **Heal R4** *(Wowhead Rec)* | `[sp=6064]` | `305` (`259`) | `2.5s`* | `651` | **`47.1%`** (`55%`) | `39` (`55%`) | **TRAP — `45%` Coeff Penalty (Use `GH R1/R2`!)** |
| **Heal R3** *(Sim APL Filler)* | `[sp=6063]` | `255` (`217`) | `2.5s`* | `523` | **`21.4%`** (`25%`) | `33` (`25%`) | **SEVERE TRAP — `75%` Coeff Penalty!** |
| **Flash Heal R7** *(Max)* | `[sp=10917]` | **`380`** | `1.5s` | **`825`** | **`42.9%`** (`100%`) | `61` (`100%`) | **Fast Spike / `Holy Binding` / `-5s` WS** |
| **Flash Heal R5** *(Downrank)* | `[sp=10915]` | **`265`** | `1.5s` | `507` | **`42.9%`** (`100%`) | `49` (`100%`) | Viable cheap WS-shortener (`100%` coeff!) |
| **Renew R10** *(AQ20 Book)* | `[sp=25315]` | `410` (`369`) | Instant | `166 × 5` | `20.0% × 5` | `65` (`100%`) | **Unavailable in Phase 1** |
| **Renew R9** *(P1 Max)* | `[sp=10929]` | `365` (**`329`** w/ MA) | Instant | `134 × 5` (`670`†) | **`100.0%`** (`20%/tick`) | `61` (`100%`) | Situational tank/movement HoT (no Aegis!) |

*\*Cast time assumes `Divine Fury 5/5` (`2.8s` with `Divine Fury 2/5`). †Before `Improved Renew 3/3` (`+15%`) and `Twin Disciplines 5/5` (`+5%`).*

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Stat Priority & Forever Scaling Math (`wowsims/forever` EP Comparison)

**`Healing Power` > `Spell Critical Strike` ≥ `MP5` > `Intellect` > `Spirit` > `Spell Haste` > `Stamina`** *(meet boss Nature/Fire/Shadow resistance & Stamina thresholds first!)*

| Stat | Wowsims Disc ST EP | Wowsims Disc Raid EP | Wowsims Holy ST EP | Classic+ Forever Math & Discipline Synergy |
| :--- | :---: | :---: | :---: | :--- |
| **Healing Power** | **`1.00`** | **`1.00`** | `1.00` | #1 throughput stat: scales `GH` (`85.7%`), `Penance` (`57%`), `FH` (`42.9%`), `PoH` (`28.6% × 5+ = 143%+`), and `PWS` (`10%` × `1.20` Imp. PWS). |
| **Spell Crit Rating** | **`0.70`** | **`0.48`** | `0.30` | **`14` Crit Rating = `1.0%` Crit.** Worth **`2.3×` more for Disc than Holy** because crits simultaneously proc **`150%` heals + `15%` `Divine Aegis` absorbs + `25%` `Inspiration` armor**! |
| **MP5** | **`0.40`** | `0.19` | `0.60` | Unconditional sustain independent of Spirit/FSR; highest value on `>3:30` endurance bosses (*Ala'ro*, *Council*, *Wild King*, *Sonya*, *Umbrinoth*). |
| **Intellect** | **`0.20`** | **`0.20`** | `0.35` | `1 Int = 15 Mana + 0.0167% Crit` (`~59.9` Int = `1%` Crit), amplified by **`Mental Strength 5/5 (+10%)` × `Blessing of Kings (+10%)` = `1.21×`!** |
| **Spirit** | **`0.15`** | `0.10` | `0.30` | **`Meditation 3/3` (`50%` in-cast regen):** `0.3125 MP5` per Spirit while casting (`6.25 + Spirit/8` MP/s OOC); spikes hugely with `Insight` (`×2.0`), `Blue Dragon`, `Dark Inspiration` (`×1.15`), and `Innervate`! *(Note: Unlike Holy, Disc does NOT have `Spiritual Guidance` to convert Spirit into Healing Power.)* |
| **Spell Haste Rating** | `0.15` | `0.10` | `0.50` | **`10` Haste Rating = `1.0%` Cast Speed.** Modest value for Disc because `PWS` is instant (GCD-only) and `Penance` is CD-limited; shines mainly on `3.0s` `Prayer of Healing` spam. |
| **Spell Hit** | **`0.00`** | **`0.00`** | `0.00` | Heals cannot miss; ignore Hit completely on raid gear. |

### Phase 1 Raid BiS, Pre-Raid BiS & Key Set Bonuses

> [!NOTE]
> **Guide vs. Live `#1` Gear Reality Check:** Wowhead's Discipline BiS page lists **Pre-Raid gear only** in its text tables (with a placeholder Raid BiS planner link). Meanwhile, **2 of 3 live `#1` Disc Priests** (`#1` Council `Binky Bounce` and `#1` Wild King `Demi Boo`) wore **`6-Piece T0.5 Vestments of the Virtuous [set=1675]` + `Truefaith Vestments [14154]`** while progressing into Phase 1 raid drops (`Matron's Call`, `Gallowsbough`, `Pauldrons of Conviction`, `Torch of Light`, `Sayaadstep Sandals`, `Rootsilk Cuffs`)!

**Mandatory Set Bonus Reference (`sim/priest/item_sets.go` & `sim/common/forever/items_sets.go`):**
- **Tier 1 — `Vestments of Conviction` (`set=2104`, 6pc Raid Set):**
  - **2pc `[sp=1300954]`:** `+10` Spirit
  - **3pc `[sp=1301041]`:** **`-60s` `Fear Ward` cooldown** (`3m → 2m` — massive on *Gharalis*, *Kathris*, *Wild King*, *Torment*!)
  - **4pc `[sp=1301085]`:** `+26` Healing Power / `+9` Spell Damage
  - **5pc `[sp=1301703]`:** **`-1.0s` `Penance` (and `Prayer of Mending`) cooldown (`12s → 11s`)!** — **Phase 1 Discipline Raid Goal** (wear 5pc: `Halo`, `Pauldrons`, `Robes` *(if no Truefaith)*, `Handguards`, `Leggings`, or `Boots`; swap off `Robes` if you have `Truefaith Vestments`!).
- **Tier 0.5 — `Vestments of the Virtuous` (`set=1675`, Pre-Raid BiS & Early-P1 `#1` Standard!):**
  - **2pc `[sp=18679]`:** `+8` All Resistances · **3pc `[sp=18378]`:** **`+8` MP5** · **4pc `[sp=450576]`:** **`5%` chance on spellcast to restore `200` Mana** (`~16–20` effective MP5 at Disc's `36–50` CPM!) · **5pc `[sp=27778]`:** `2%` melee-struck `488` absorb (`60s` ICD) · **6pc `[sp=14047]`:** **`+23` Healing & Spell Damage**!
  - Because `Virtuous` 4pc triggers off rapid `180`-mana `PWS` & `Penance` casts, **do NOT break `Virtuous 4pc` until you can jump straight into major Phase 1 raid epics / T1 4–5pc!**

| Slot | Phase 1 Raid BiS (Off-Piece / T1 5pc Mix) | Top Pre-Raid BiS & Proven `#1` Deep-Dive Gear |
| :--- | :--- | :--- |
| **Head** | **Circlet of Preserved Moments `[item=278940]`** *(Barrow — 26 Int, **`+86` Heal**)* · **Halo of Conviction `[item=280918]`** *(T1 — Onyxia; 21 Int, 15 Spi, 41 Heal)* · **Headdress of Enduring Faith `[item=278318]`** *(Minderel — 30 Spi, 31 Heal)* | **Virtuous Crown `[item=226947]`** *(T0.5 — 17 Int, 16 Spi, 33 Heal, `14` CritR; `#1` Council & `#1` Wild King)*, **Bad Hat `[item=260212]`** *(`#1` Bandalar)*, **Mooncloth Circlet `[item=14140]`** |
| **Neck** | **Umbrinoth's Heart `[item=278913]`** *(Umbrinoth — 10 Int, 11 Spi, **`+40` Heal**)* · **Whisperchain Amulet `[item=278453]`** *(Kathris — 24 Heal, **`14` CritR**, 10 SR)* | **Jeweled Amulet of Cainwyn `[item=1443]`** *(World Drop; `#1` Bandalar)*, **Animated Chain Necklace `[item=18723]`** *(Stratholme; `#1` Council & `#1` Wild King)* |
| **Shoulders** | **Pauldrons of Conviction `[item=280917]`** *(T1 — Kathris; 13 Int, 15 Spi, 37 Heal; `#1` Council!)* · **Legion Commander Mantle `[item=278922]`** *(Barrow — 19 Int, 48 Heal)* · **Spritewing Mantle `[item=278263]`** *(Vaelorian — 26 Int, 31 Heal, **`14` CritR**)* | **Virtuous Mantle `[item=226951]`** *(T0.5; `#1` Wild King)*, **Mantle of the Scarlet Crusade `[item=22405]`** *(`#1` Bandalar)* |
| **Back** | **Cloak of Wild Majesty `[item=280205]`** *(Hyjal — 11 Int, 33 Heal, 6 Spi, `10` HasteR)* · **Shroud of Vitality `[item=278317]`** *(Minderel — 37 Heal, 15 Spi)* · **Drape of the Black March `[item=278917]`** *(Barrow — 26 Heal, **`21` CritR** = `1.5%` Crit!)* | **Hide of the Wild `[item=18510]`** *(LW BoE — 10 Int, `42` Heal; `#1` Council)*, **Drape of Recovery `[item=272413]`** *(Badges; `#1` Wild King)*, **Cloak of the Cosmos `[item=18389]`** *(`#1` Bandalar)* |
| **Chest** | **Truefaith Vestments `[item=14154]`** *(Tailoring BoP — stays P1 BiS! Worn by `#1` Council & `#1` Wild King!)* · **Robes of Conviction `[item=280912]`** *(T1 — Wild King; 16 Int, 16 Spi, 39 Heal, **`15` CritR**)* · **Robe of Unseen Whispers `[item=278420]`** *(Old Gloomlurker)* | **Truefaith Vestments `[item=14154]`**, **Robes of the Exalted `[item=13346]`** *(Stratholme; `#1` Bandalar)*, **Virtuous Robe `[item=226945]`** *(T0.5 — `14` CritR)* |
| **Wrist** | **Shackles of Lost Sisters `[item=278505]`** *(Kathris — **`+42` Heal**, 13 Spi)* · **Specterskin Bracers `[item=278434]`** *(Gharalis — 26 Heal, 10 SR)* · **Rootsilk Cuffs `[item=279511]`** *(Barrow trash — `#1` Bandalar)* | **Virtuous Bracers `[item=226949]`** *(T0.5 — cheap quest #1; `#1` Council & `#1` Wild King)*, **Wyrmthalak's Shackles `[item=13958]`** |
| **Hands** | **Handguards of Conviction `[item=280913]`** *(T1 — Barrow; 14 Int, 13 Spi, 26 Heal, **`5` MP5**)* · **Gloves of Flourishing Grace `[item=278407]`** *(Hyjal — 31 Heal, `14` CritR)* · **Grips of Tortured Worlds `[item=278923]`** *(Barrow — 23 Int, 33 Heal, **`21` CritR**, -15 Spi)* | **Virtuous Mitts `[item=226950]`** *(T0.5; `#1` Council & `#1` Wild King)*, **Hands of the Exalted Herald `[item=12554]`** *(`#1` Bandalar)* |
| **Waist** | **Belt of Restorative Gales `[item=278272]`** *(Sylvestris — 15 Int, **`+59` Heal**, 15 Spi)* · **Defiance Waistcord `[item=278986]`** *(Barrow — 33 Heal, 19 Spi, `14` CritR)* · **Sash of the Broodmother `[item=278548]`** *(Onyxia — 44 Heal, 10 FR)* | **Penitent's Cinch `[item=272394]`** *(Badges; `#1` Bandalar)*, **Virtuous Belt `[item=226948]`** *(T0.5; `#1` Council & `#1` Wild King)* |
| **Legs** | **Lucid Slumber Leggings `[item=278448]`** *(Hyjal — 18 Int, **`+64` Heal**, 19 Spi)* · **Legwraps of Gathering Flame `[item=278970]`** *(Barrow — 44 Heal, `14` CritR, doubles when standing still 5s!)* · **Leggings of Conviction `[item=280915]`** *(T1 — Sonya; 37 Heal, 22 Spi)* | **Virtuous Skirt `[item=226946]`** *(T0.5; `#1` Council & `#1` Wild King)*, **Padre's Trousers `[item=18386]`** *(`#1` Bandalar)*, **Senior Designer's Pantaloons `[item=11841]`** |
| **Feet** | **Footwraps of Serenity `[item=278455]`** *(Hyjal — 29 Heal, 18 Spi, **`14` CritR**)* · **Blackthorne Boots `[item=278501]`** *(Minderel — 37 Heal, **`+6%` crit on `<25%` HP targets!**)* · **Sayaadstep Sandals `[item=278556]`** *(Barrow — 25 Int, 37 Heal; `#1` Bandalar)* · **Boots of Conviction `[item=280914]`** *(T1)* | **Virtuous Sandals `[item=226952]`** *(T0.5; `#1` Council & `#1` Wild King)*, **Ogreseer Tower Boots `[item=13282]`**, **Mooncloth Boots `[item=15802]`** |
| **Rings** | **Astraea's Promise `[item=278498]`** *(Hyjal — 11 Int, 14 Spi, `40` Heal)* + **Darkened Apotheosis Signet `[item=280213]`** *(Wild King — 9 Int, `40` Heal)* · **Warden's Signet of Resolve `[item=275983]`** *(Barrow Exalted — 39 Heal, 15 Spi)* | **Blessed Band of Light `[item=272407]`** *(Badges; `#1` Bandalar & `#1` Council)*, **Fordring's Seal `[item=16058]`** *(EPL quest; **3/3 `#1` Disc Priests!**)*, **Rosewine Circle `[item=13178]`** *(`#1` Wild King)* |
| **Main Hand (1H) / Staff (2H)** | **1H:** **Fang of the Forlorn `[item=278223]`** *(Minderel — `184` Heal, 13 Spi, +18 in snow)* · **Matron's Call `[item=278551]`** *(Onyxia — `184` Heal, 11 Spi, summons Whelpling; **`#1` Wild King!**)* · **Felbrand `[item=278985]`** *(Umbrinoth — `184` Heal, `14` CritR, `18` HasteR, -10 Spi)*<br>**2H:** **Gallowsbough `[item=278664]`** *(Khalith — 32 Int, `184` Heal, **`21` CritR = `1.5%` Crit!** + `+100` Heal 2H enchant; **`#1` Council!**)* | **Gift of the Elven Magi `[item=13360]`** *(Stratholme; `#1` Bandalar)*, **Lorespinner `[item=18491]`** *(DM East quest)*, **Glowing Brightwood Staff `[item=812]`** *(AH BoE)* |
| **Off-Hand** | **Penelope's Rose `[item=15805]`** *(Scholo quest — stays P1 BiS! Worn by `#1` Bandalar & `#1` Wild King!)* · **Despair's End `[item=278405]`** *(Nythus — 13 Int, 33 Heal)* | **Penelope's Rose `[item=15805]`**, **Lei of the Lifegiver `[item=19312]`** *(AV Exalted)* |
| **Wand** | **Torch of Light `[item=279246]`** *(Enchanting BoE — 17 Heal, 11 Spi; **`#1` Council!**)* · **Sorrow's Reflection `[item=278667]`** *(Well of Sorrow — 24 Heal, `7` CritR)* · **Wand of Pale Light `[item=278305]`** *(Hyjal — 24 Heal)* | **Wand of Eternal Light `[item=22254]`** *(BRD; `#1` Bandalar & `#1` Wild King)*, **Oblivion's Touch `[item=18761]`**, **Brilliant Wand `[item=249385]`** |

---

### Live Top-20 Trinket Adoption & Biome Discrepancy Analysis (`2026-12-30`)

> [!IMPORTANT]
> **MAJOR GUIDE vs. LIVE TOP-20 TRINKET DISCREPANCIES & FOREVER BIOME RULES:**
> 1. **`Darkmoon Card: Blue Dragon [item=19288]` is OMITTED from Wowhead's Discipline BiS list**, yet it is the **`#3` most-equipped trinket overall (`21.9%` Hyjal / `18.0%` Barrow)** and is worn by the **World `#1` Discipline Priest on 9 of 22 bosses** (including 7 Hyjal bosses + `#1` Council + `#1` Wild King + `#1` Sonya)! Because Disc casts rapid `1.5s` `PWS` globals (`36–50` CPM!), it generates **2–3 `Aura of the Blue Dragon [sp=23684]` procs (`+150` Spirit for `15s`) per boss (`12%–19%` uptime)**!
> 2. **Priest's `Royal Seal of Eldre'Thalas [item=18469]` Has a UNIQUE `Cavernous` Biome Bonus (`[sp=1318480]`):** Unlike Paladin's Royal Seal (`+9 MP5` in Haunted), **Priest's Royal Seal grants `+16 Spirit in Cavernous/Underground areas`** — which activates in **The Barrow Deeps (`zone=16871`, tagged `Haunted + Cavernous`)**, jumping adoption from **`42.7%` in Hyjal → `51.5%` in Barrow Deeps!**
> 3. **Hyjal Summit (`zone=16597`, tagged `Forest/Grassland + Mountainous`):** **`Second Wind [11819]` DOUBLES (`630 → 1,260` Mana!)**, and **`Jewel of the Guard Captain [270225]` / `Cleansed Vilebranch Icon [270276]` TRIPLE (`+8 → +24` Heal/SP + `0.5%` Crit)**!
> 4. **Niche `#1` Parse Tech Trinkets:** **`Dormant Heart of the Mountain [249473]`** (`Greater Heal` grants `+40` Heal for `15s` `[sp=1249119]`) took **World `#1` on *The Restoration of Ala'ro* (`1,000.0 HPS`)**; **`Blessed Prayer Beads [19990]`** (instant `583–713` heal **usable while Silenced!** `[sp=24354]`) took **World `#1` on *Well of Sorrow* (`1,631.1 HPS`)**!

| Rank | Trinket & Item ID | Exact Classic+ Forever Stats & Effect | Biome Bonus | Hyjal 20m (`n=260`) | Barrow 10m (`n=167`) | Verdict |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **1** | **Serenity Field `[item=272439]`** | `+21` Heal, `+7` SP; **Use (`6m`):** `+72` Spirit for `15s` `[sp=1291103]` | None | **207 (79.6%)** | **120 (71.9%)** | **Uncontested #1 BiS Trinket (Both Raids).** Badge vendor; synergizes directly with `Meditation 50%` + `Insight`! |
| **2** | **Royal Seal of Eldre'Thalas `[item=18469]`** | `+22` Heal, `+7` SP, `+15` NR | **`+16` Spirit in Cavernous/Underground (Barrow Deeps!)** `[sp=1318480]` | **111 (42.7%)** | **86 (51.5%)** | **Barrow Deeps BiS Pair** (`+22` Heal + `16` Spirit + `15` NR!); top passive throughput stick in Hyjal too. |
| **3** | **Darkmoon Card: Blue Dragon `[item=19288]`** | `3%` proc on spellcast: **`+150` Spirit for `15s`** `[sp=23684]` | None | **57 (21.9%)** | **30 (18.0%)** | **BiS Long-Fight / High-CPM Parse King** (won **9/22 World `#1`s**!). High PWS CPM feeds consistent `12%–19%` uptime. |
| **4** | **Second Wind `[item=11819]`** | `+15` Heal, `+5` SP; **Use (`15m`):** `630` Mana over `10s` `[sp=15604]` | **`2×` (`1,260` Mana) in Mountainous (Hyjal!)** | **49 (18.8%)** | **30 (18.0%)** | **Hyjal Sustain BiS** (doubled in Mountainous Hyjal); weaker in Barrow Deeps (`630` Mana only). |
| **5** | **Burst of Knowledge `[item=11832]`** | `+8` MP5; **Use (`6m`):** `-150` Mana cost on all spells for `10s` `[sp=15646]` | None | **45 (17.3%)** | **19 (11.4%)** | **Endurance / Spam Active** (won `#1` Nythus & `#1` Umbrinoth!). Turns `PWS R10` into **`30` Mana** for `10s`! |
| **6** | **Blessed Prayer Beads `[item=19990]`** | `+11` Heal, `+4` SP, `+7` SR; **Use (`5m`):** instant `583–713` heal (**usable while Silenced!**) `[sp=24354]` | None | **13 (5.0%)** | **12 (7.2%)** | **Anti-Silence / Instant Save Tech** (won `#1` Well of Sorrow `1,631.1 HPS`!). Priest Sunken Temple quest. |
| **7** | **Mindtap Talisman `[item=18371]`** | `+6` MP5; **Use (`7m`):** `1,250` Mana over `10s` (`-60` Int for `2m`) `[sp=1302205]` | None | **14 (5.4%)** | **7 (4.2%)** | Heavy marathon mana recovery (won `#1` Council of Thorns `862.9 HPS` paired with Blue Dragon!). |
| **8** | **Jewel of the Guard Captain `[item=270225]`** | `+8` Heal/SP, `+7` Crit Rating (`0.5%` Crit) | **`3×` (`+24` Heal/SP) in Forest (Hyjal!)** | **12 (4.6%)** | **0 (0.0%)** | Underrated Hyjal passive crit/throughput stick (`+24` Heal + `0.5%` Crit in Hyjal Forest!). |
| **9** | **Dormant Heart of the Mountain `[item=249473]`** | `+7` All Resistances; `Greater Heal` casts grant **`+40` Heal / `+13` SP for `15s`** `[sp=1249119]` | None | **6 (2.3%)** | **0 (0.0%)** | **Ala'ro NPC-Heal Cheese** (won `#1` Ala'ro `1,000.0 HPS` — `100%` uptime while chaining `GH` into Ala'ro!). |
| **10** | **Rune of the Dawn `[item=19812]`** | `+46` Spell Damage vs. Undead `[sp=24198]` | None | **0 (0.0%)** | **7 (4.2%)** | **Trap / Trash-Swap Leftover!** Grants **`0` Healing Power** — `#1` Tangleclaw/Torment (`Kron Light`) likely kept it equipped by accident or for Undead trash Scourgestones. |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Guide vs. Live `#1` Reality Check)

| Slot | Phase 1 BiS Enchant | Exact `ench=` / `sp=` ID | Stat Gain & Live `#1` Verification |
| :--- | :--- | :---: | :--- |
| **1H Weapon** | **Enchant Weapon - Insight** *(Default Sustain BiS)*<br>*Alt:* **Enchant Weapon - Healing Power** *(Static)* | `ench=8216` (`[sp=1248758]` → proc `[sp=1299796]`)<br>`ench=2505` (`[sp=22748]`) | **Insight:** `35%` proc, `45s` ICD → **`+100%` Spirit for `10s`** (**2/2 1H `#1` Disc Priests:** `26.4%` uptime on `#1` Bandalar, `19.8%` on `#1` Wild King!). Cheap and massive with `Meditation 50%`! |
| **2H Staff** | **Enchant 2H Weapon - Mighty Healing Power** *(Throughput)*<br>*Budget:* **Enchant Weapon - Insight** *(Sustain)* | `ench=8212` (`[sp=1248636]`)<br>`ench=8216` (`[sp=1248758]`) | **`+100` Healing, `+34` SP** — used by `#1` Council (`Binky Bounce`) on `Gallowsbough [278664]`! (Note: Wowsims/live logs confirm 1H `Matron's Call` + `Insight` + `Penelope's Rose` + `Wisdom` competes neck-and-neck with 2H `Gallowsbough` + `+100` Heal!) |
| **Off-Hand** | **Enchant Off-Hand - Wisdom** | `ench=7661` (`[sp=1219579]`) | **`+6` Intellect, `+5` Spirit** (**2/2 Off-Hand `#1` Disc Priests**!). |
| **Head** | **Arcanum of Focus** `[item=18330]`<br>*Alt:* **Lesser Arcane Amalgamation** `[item=11648]` | `ench=2544` (`[sp=22843]`)<br>`ench=1509` (`[sp=15403]`) | **`+8` Healing & Spell Damage** (**3/3 `#1` Disc Priests!** — overrides Wowhead's `Lesser Arcane Amalgamation` `+8` Int recommendation!). |
| **Neck** | **Enchant Necklace - Healing Power** | `ench=8219` (`[sp=1249058]`) | **`+11` Healing, `+4` SP** (**3/3 `#1` Disc Priests!**). |
| **Shoulders** | **Chromatic Mantle of the Dawn** `[item=18182]` | `[sp=22599]` | `+5` All Resistances (Argent Dawn Exalted; optional defensive slot). |
| **Back** | **Enchant Cloak - Greater Resistance** *(or Greater Defense)* | `ench=1888` (`[sp=19992]`)<br>*Alt:* `ench=884` (`+60` Armor) | `+5` All Resistances (**2/3 `#1` Disc Priests**; `#1` Council ran `+60` Armor). |
| **Chest** | **Enchant Chest - Major Intellect** *(or Greater Stats / Armor Kit)* | `ench=1893` (`[sp=19991]`)<br>`ench=1891` (`[sp=19988]`)<br>`ench=8492` (`[sp=1254770]`) | **`+10` Intellect** (`#1` Wild King — scaled `1.21×` by Mental Strength + Kings!), `+4` All Stats (`#1` Council / Wowhead), or `Mystic Rugged Armor Kit` (`+6` SP + `40` Armor; `#1` Bandalar). |
| **Wrists** | **Enchant Bracer - Healing Power** *(Budget: Lesser Healing)* | `ench=2566` (`[sp=23796]`)<br>`ench=8209` (`[sp=1248498]`) | **`+24` Healing, `+8` SP** (**3/3 `#1` Disc Priests!**). |
| **Hands** | **Enchant Gloves - Minor Haste** *or* **Mystic Rugged Armor Kit** | `ench=931` (`[sp=13928]`)<br>`ench=8492` (`[sp=1254770]`) | **`+1%` Cast Speed** (**2/3 `#1` Disc Priests** — speeds up `3.0s` `PoH` & `2.5s` `GH`!) or `+6` SP + `40` Armor (`#1` Wild King). *(Reminder: `+35` Heal gloves is Phase 2 AQ!)* |
| **Legs** | **Arcanum of Focus** `[item=18330]` *or* **Mystic Rugged Armor Kit** | `ench=2544` / `ench=8492` | **`+8` Healing & SP** (**2/3 `#1` Disc Priests**!) or `+6` SP + `40` Armor (`#1` Wild King). |
| **Feet** | **Enchant Boots - Speed** *(Default)* *or* **Mystic Rugged Armor Kit** | `ench=8737` (`[sp=1328947]`)<br>`ench=8492` (`[sp=1254770]`) | **`+8%` Move Speed** (**2/3 `#1` Disc Priests** — Priests have zero movement abilities!) or `+6` SP + `40` Armor (`#1` Wild King). |

### Weapon Imbues & Consumables (Verified Stacking & `#1` Buff Audit)

Classic+ Forever permits **1 Flask + multiple Elixirs (1 per `groupKey`) + 1 Stat Food/Drink + 1 Rum + 1 Weapon Oil** concurrently! See [Consumables & Enchants](../mechanics/consumables-and-enchants.md).

> [!WARNING]
> **Sim Preset Consumable Errors Caught:** `ui/specs/priest/healer/builds/disc_testing.build.json` lists **three mutually exclusive Crit Elixirs simultaneously** (`Elixir of the Grizzly [250351]`, `Elixir of the Owl [250337]`, `Elixir of Sages [250338]` — all share `groupKey 290/0`!), uses lower-tier **`Sunny Tea [249869]`** instead of **`Sage's Tea [249870]`**, and omits **`Flask of Distilled Wisdom [13511]`**. Always use the live-verified stack below!

| Category | Phase 1 BiS Consumable | Exact Item / Buff ID | Effect & Live `#1` Verification (`3/3` Deep Dives) |
| :--- | :--- | :---: | :--- |
| **Flask** | **Flask of Distilled Wisdom** | `[item=13511]` / **`[sp=17627]`** | **`+2,000` Max Mana** (`2 hr`, persists through death). **3/3 `#1` Disc Priests!** *(Alt: `Flask of Natural Aggression [item=274274]` / `[sp=1293741]` gives `+30` Stam + `+2%` Crit in Hyjal/Barrow — viable only on sub-90s zero-mana-stress speedkills. NEVER drink `Supreme Power [17628]` — `0` Healing Power!)* |
| **Weapon Oil** | **Lesser Mana Oil** | `[item=20747]` / **`[sp=25120]`** | **`+10` MP5, `+20` Healing** (`30m`, persists through death). **3/3 `#1` Disc Priests!** *(No `Brilliant Mana Oil` in Phase 1; `Lesser Wizard Oil [20746]` gives only `+16` SP/Heal with zero MP5.)* |
| **Crit Elixir** *(group `290/0` — pick ONE!)* | **Elixir of the Whale** *(Spirit+Crit)*<br>**Elixir of the Owl** *(Int+Crit)*<br>**Elixir of the Mongoose** *(Budget Meta)* | `[item=250348]` / **`[sp=1250981]`**<br>`[item=250337]` / `[sp=1250940]`<br>`[item=13452]` / **`[sp=17538]`** | **Whale (`#1` Wild King):** `+25` Spirit + **`+2%` All Crit** (`Elixir of Sages [250338]` is identical `+25` Spi/`+2%` Crit).<br>**Owl:** `+25` Int (`+375` Mana, `+0.42%` Crit) + **`+2%` All Crit**.<br>**Mongoose (`#1` Bandalar & `#1` Council!):** `+25` Agi + **`+2%` All Crit (INCLUDES SPELL CRIT in Forever!)** — cheap meta choice! |
| **Healing Elixir** *(group `135/126`)* | **Greater Cleric's Elixir** | `[item=250333]` / **`[sp=1250926]`** | **`+40` Healing Power** (`1 hr`) — stacks cleanly with Crit Elixir & Mageblood (`#1` Wild King!). |
| **Regen Elixir** *(group `85/0`)* | **Greater Mageblood Elixir** | `[item=250341]` / **`[sp=1250948]`** | **`+20` MP5** (`1 hr`) — stacks cleanly with Crit Elixir & Cleric's (`#1` Wild King!). |
| **Stat Drink / Food** | **Sage's Tea** *(BiS Healing)*<br>*Alt:* **Wicked Smoothie** *(Spirit)*<br>*Alt:* **Soaring Pamplona** *(Int)* | `[item=249870]` / **`[sp=1249927]`**<br>`[item=249876]` / `[sp=1249926]`<br>`[item=250066]` / `[sp=1248421]` | **`Sage's Tea [1249927]` (`+44` Healing Power): 3/3 `#1` Disc Priests!**<br>*Audit Rule:* Always inspect exact `sp=` ID — **`Well Fed XP Boost [sp=1243969]`** gives **zero combat stats**! |
| **Alcohol** *(group `Rum`)* | **Kreeg's Stout Beatdown** | `[item=18284]` / `[sp=22790]` | `+25` Spirit, `-5` Intellect (`15m`) — solid mana-regen boost if Spirit-stacking (`Meditation` + `Insight`). |
| **Combat Potion** *(`2m` CD)* | **Major Mana Potion** | `[item=13444]` / **`[sp=17531]`** | **`1,350–2,250` Mana** (**3/3 `#1` Disc Priests** — `1–2` uses on `2–4m` fights!). *(`Major Mender's Potion [250949]` `+88` Heal for `30s` shares potion CD — sub-90s zero-mana-stress fights only.)* |
| **Rune** *(separate `2m` CD)* | **Dark Rune / Demonic Rune** | `[item=20520]` (`[sp=27869]`)<br>`[item=12662]` (`[sp=16666]`) | **`900–1,500` Mana** for `600–1,000` self-Shadow dmg (**3/3 `#1` Disc Priests** — `1–2` uses/boss!). Pre-shield yourself or time between AoE pulses! |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (20-Man — All 13 Bosses, `2026-12-30` Live Top-20)

*Zone Biome Tags: **`Forest/Grassland` + `Mountainous`** → `Second Wind` DOUBLES (`1,260` Mana), `Jewel of the Guard Captain` TRIPLES (`+24` Heal/SP + `0.5%` Crit), Priest `Royal Seal` gets NO Cavernous Spirit bonus.*

| # | Boss (`ID`) | `#1` HPS | Top-20 Med HPS | Med Kill | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3 / 20`) | Discipline Priest Fight-Specific Tips, Assignments & Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | **858.1** | **768.0** | `2:04` | `31/20/0` (80%)<br>`32/19/0` (15%) | `Serenity Field` (17)<br>`Royal Seal` (5)<br>`Blue Dragon` / `Burst` / `SW` (4) | **#1 Deep-Dive Blueprint (`113.7s`):** **Balanced `PoH R4` (`40.8%`, `11` casts) + `PWS R10` (`40.4%`, `35` casts, `5.7%` OH!)** + `Penance` (`9.1%`). Take `Twilight Focus 3/3` so raid AoE never pushes back `PoH R4`, pop **`Inner Focus + PoH R4`** on the heaviest group splash, and fire `PI` on pull! |
| 2 | **Ancient of Decay** (`3344`) | **780.7** | **687.3** | `1:26` | `31/20/0` (95%)<br>`26/25/0` (5%) | `Serenity Field` (15)<br>`Royal Seal` (11)<br>`Second Wind` (4) | Fast `1:26` burn; heavy Disease/rot pressure. Pre-cast **`Abolish Disease [552]`** on priority tanks/melee, blanket `PWS R10` across melee/casters during decay pulses, and unload `PI` + `Inner Focus + PoH R4` aggressively — zero need to conserve mana! |
| 3 | **Time-Lost Battalion** (`3339`) | **860.2** | **740.5** | `2:49` | `31/20/0` (90%)<br>`32/19/0` / `33/18/0` (5%) | `Serenity Field` (16)<br>`Blue Dragon` / `Royal Seal` (7)<br>`Burst of Knowledge` (5) | Multi-mob chaos + **heavy Magic dispel load (`Dispel Magic R2 [988]`)**. Pre-shield multi-add tanks (`PWS` threat is cast-only, keeping adds glued to tanks!), `Fade [10942]` on fresh wave spawns, and pair `Serenity Field + Blue Dragon` (`#1` combo!) for sustained high-CPM shielding + dispelling. |
| 4 | **Sylvestris and Stormwraith** (`3340`) | **887.9** | **721.2** | `2:35` | `31/20/0` (95%)<br>`32/19/0` (5%) | `Serenity Field` (17)<br>`Royal Seal` (10)<br>`Burst of Knowledge` (5) | Split-boss tanking + heavy `Ruination` movement. Disc shines here: **`PWS R10`** across both tanks + targeted raiders while running, **`Penance`** as soon as you plant feet (`1st` bolt is instant!), and `Renew R9` on the off-tank during movement phases. |
| 5 | **Priestess of the Eclipse** (`3341`) | **899.0** | **778.1** | `2:04` | `31/20/0` (95%)<br>`26/25/0` (5%) | `Serenity Field` (14)<br>`Second Wind` (7)<br>`Blue Dragon` (6) | Heavy `2:04` AoE + Magic dispel pressure. Keep **`Dispel Magic R2`** fast on lethal debuffs, blanket `PWS R10` ahead of eclipse AoE waves to prevent one-shots and caster pushback, and chain `Inner Focus + PoH R4` on damaged groups. |
| 6 | **The Restoration of Ala'ro** (`3342`) | **1,000.0** | **796.7** | `3:38` | `31/20/0` (95%)<br>`32/19/0` (5%) | `Serenity Field` (15)<br>`Royal Seal` (11)<br>`Dormant Heart` / `SW` (4) | **NPC-Heal Cheese (`#1` hit `1,000.0 HPS` with `Dormant Heart of the Mountain [249473]` + `Second Wind`!)**: Chain **`Greater Heal R4 [10965]`** + **`Penance R4`** into the Ala'ro NPC (keeping `Dormant Heart`'s `+40` Heal buff at `100%` uptime!), shield incoming-damage raiders/tanks with `PWS R10` between waves, and cycle `2× PI` + `2× Mana Pot/Rune`! |
| 7 | **Tracker Stillwind** (`3343`) | **879.8** | **800.7** | `2:31` | `31/20/0` (85%)<br>`32/19/0` (15%) | `Serenity Field` (20/20!)<br>`Royal Seal` (13)<br>`Second Wind` / `Blue Dragon` (3) | **100% (`20/20`) Top-20 ran `Serenity Field`!** Sharp tank spikes + Freezing Traps/magic dispels. Keep **`PWS → Penance → GH R4`** cycling on the Main Tank via `Renewed Hope`, **`Dispel Magic R2`** trapped allies instantly, and pre-shield melee before cleave bursts. |
| 8 | **Old Gloomlurker** (`3338`) | **1,080.5** | **925.3** | `2:00` | `31/20/0` (95%)<br>`26/25/0` (5%) | `Serenity Field` (15)<br>`Royal Seal` (7)<br>`Blue Dragon` / `Burst` (5) | **Highest Hyjal Disc HPS Fight (`1,080.5` `#1`, `925.3` med)!** Relentless raid-wide pulses across `2:00`: spam **`PWS R10`** across every party between **`40 yd` `Prayer of Healing R4`** bombs (`Inner Focus` + `Power Infusion` synced for `+20%` PoH + shields!), and dump `Mana Pot + Dark Rune` early. |
| 9 | **Gharalis the Abyssal** (`3345`) | **1,035.8** | **803.5** | `2:36` | `31/20/0` (90%)<br>`29/22/0` / `26/25/0` (5%) | `Serenity Field` (17)<br>`Royal Seal` (9)<br>`Blue Dragon` / `SW` (4) | **Heavy Fear + Burst Raid Splash.** Pre-apply baseline **`Fear Ward [6346]`** on Main Tank (or yourself if no Tremor/WotF! T1 3pc drops CD to `2m`!) so you never lose a `PoH R4` / `PWS` cycle during Fear. Pre-shield squishies before abyssal bursts. |
| 10 | **Kathris the Haunted** (`3346`) | **978.7** | **756.8** | `2:42` | `31/20/0` (95%)<br>`32/19/0` (5%) | `Serenity Field` (14)<br>`Royal Seal` (9)<br>`Blue Dragon` (6) | Heavy movement (Soul Tethers) + Fear + Shadow damage. Verify **`Prayer of Shadow Protection [27683]`** (`+60` SR) on all 20 raiders! Use `PWS R10` while running tethers, `Fear Ward` the MT, and `Penance` tethered players immediately when stopping. |
| 11 | **Council of Thorns** (`3347`) | **862.9** | **779.7** | `4:14` | `31/20/0` (90%)<br>`26/25/0` (10%) | `Serenity Field` (15)<br>`Royal Seal` (11)<br>`Blue Dragon` (5) | **#1 Deep-Dive Blueprint (`250.1s`, `Blue Dragon + Mindtap`):** Heavy multi-tank marathon! Balanced **`PWS R10` (`26.7%`, `0%` OH) + `Penance R4` (`24.8%`, `53` bolts, `37.7%` crit!) + `GH R4` (`13.2%`) + downranked `GH R1 [2060]` (`4.9%`, `0%` OH!)** + `2× PI` + `2× Inner Focus` + `2× Pot/Rune` + `Contingency Plan` tank save! |
| 12 | **Nythus the Dreambound** (`3348`) | **946.2** | **895.2** | `3:11` | `31/20/0` (95%)<br>`32/19/0` (5%) | `Serenity Field` (15)<br>`Burst` / `Blue Dragon` / `Royal` (6) | **#2 Highest Hyjal Median HPS (`895.2`)!** High sustained raid + tank damage over `3:11` (`#1` ran `Burst of Knowledge + Serenity Field`). Cycle `PWS R10` + `PoH R4` on damaged groups, keep `Burst` for a `30`-mana PWS blanket wave, and pop `2× Mana Pot + 2× Dark Rune` on cooldown. |
| 13 | **The Wild King** (`3349`) | **804.6** | **757.4** | `3:59` | `31/20/0` (90%)<br>`32/19/0` / `26/25/0` (5%) | `Serenity Field` (17)<br>`Royal Seal` (7)<br>`Blue Dragon` / `SW` (4) | **#1 Deep-Dive Blueprint (`202.3s`, `Serenity + Blue Dragon`):** **Shield-Bot Masterclass (`66× PWS R10` = `48.3%` of HPS, `19.6` CPM!)** + `34` Penance bolts (`14.6%`) + `9× PoH R4` (`14.4%`) + `7× GH R4` (`10.2%`) + `14× FH R7` (`8.3%`). Keep **`Fear Ward`** on MT for `Dreadful Screech`, shield targets during high-spike windows, and stack `Blue Dragon` + `Insight` + `Innervate`! |

---

### The Barrow Deeps (10-Man — All 9 Bosses, `2026-12-30` Live Top-20)

*Zone Biome Tags: **`Haunted` + `Cavernous`** → Priest `Royal Seal of Eldre'Thalas [18469]` UNLOCKS **`+16` Spirit (`[sp=1318480]`)**; `Second Wind` is NOT doubled (`630` Mana only).*

| # | Boss (`ID`) | `#1` HPS | Top-20 Med HPS | Med Kill | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3 / 20`) | Discipline Priest Fight-Specific Tips, Assignments & Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **1,631.1** | **1,282.2** | `3:08` | **`31/20/0` (100%!)** | `Serenity Field` (12)<br>`Royal Seal` (8)<br>`Second Wind` (5) | **Highest Disc HPS Fight in Phase 1 (`1,631.1` `#1` — `#1` ran `Blessed Prayer Beads [19990]` + `Serenity Field`!)**: In 10m (only 2 parties!), every **`40 yd` `Prayer of Healing R4`** heals **50% of the entire raid**! Alternate `PoH R4` across Group 1 & Group 2, blanket `PWS R10` between pulses, use `Blessed Prayer Beads` during Silence windows, and sync `PI` + `Inner Focus`! |
| 2 | **Khalith the Dreadspinner** (`3489`) | **1,053.5** | **855.0** | `2:48` | `31/20/0` (80%)<br>`32/19/0` (10%) | `Serenity Field` (16)<br>`Royal Seal` (11)<br>`Blue Dragon` (5) | Dual-target (`Arrax` + `Khalith`) + **`Fixate → Coiled Gallows`**! **`PWS R10` on fixated targets** buys huge reaction margin against lethal spider spikes; `Penance` immediately after Gallows grips, stay spread from Khalith melee, and run `Serenity Field + Royal Seal` (`+16` Cavernous Spirit!). |
| 3 | **Amethrax** (`3484`) | **1,047.0** | **795.5** | `2:25` | `31/20/0` (90%)<br>`32/19/0` / `34/17/0` (5%) | `Serenity Field` (14)<br>`Royal Seal` (13)<br>`Blue Dragon` (4) | Heavy solo-tank + raid cleave (`#1` ran `32/19/0` with `Serenity + Royal Seal`). Run the strict **`PWS R10 → Penance → GH R4 / FH R7`** `Renewed Hope` tank loop to keep `Inspiration (+25% armor)` + shields near-100% on the solo tank, weaving `PoH R4` on the melee group after cleaves. |
| 4 | **Elder Tangleclaw** (`3486`) | **892.3** | **754.8** | `2:14` | `31/20/0` (90%)<br>`32/19/0` / `30/21/0` (5%) | `Serenity Field` (13)<br>`Royal Seal` (11)<br>`Second Wind` (5) | Fast `2:14` tank burst + group AoE. Pre-shield the tank + melee before burst windows, fire `Power Infusion` on pull for both caster burst and `+20%` shields/PoH, and keep `Dispel Magic R2` ready for roots/magic debuffs. *(Audit Note: do NOT copy `#1`'s `Rune of the Dawn [19812]` — swap to `Royal Seal` / `Blue Dragon`!)* |
| 5 | **Chillhowl** (`3491`) | **1,010.8** | **827.0** | `1:28` | `31/20/0` (90%)<br>`32/19/0` (10%) | `Serenity Field` (19/20!)<br>`Royal Seal` (9)<br>`Burst` / `Blue Dragon` (4) | **Fast `1:28` Frost AoE Sprint (`95%` Top-20 wore `Serenity Field`!).** Pre-shield all 5–10 raiders ahead of Frost AoE waves (`PWS` absorbs full Frost damage and prevents caster pushback!), follow immediately with **`Inner Focus + PoH R4`** on both groups, and burn 100% of your mana bar aggressively! |
| 6 | **Torment of the Sayaad** (`3485`) | **1,014.1** | **821.0** | `2:27` | `31/20/0` (95%)<br>`32/19/0` (5%) | `Serenity Field` (16)<br>`Royal Seal` (10)<br>`Blue Dragon` (4) | High AoE + Charm/Fear/CC pressure (`2:27` med). Keep **`Fear Ward [6346]`** active on tank/healer, **`Dispel Magic R2 [988]`** priority CC/debuffs immediately, blanket `PWS R10` across targeted DPS, and chain `PoH R4` on both 5-man groups during AoE bursts. |
| 7 | **Del'lynar Songwood** (`3487`) | **817.4** | **679.2** | `2:56` | `31/20/0` (80%)<br>`32/19/0` (10%) | `Serenity Field` (13)<br>`Royal Seal` (9)<br>`Second Wind` (8) | Heavy movement (`Inexorable Advance` waves). Disc thrives while moving: spam **`PWS R10`** and **`Renew R9`** while dodging waves, keep **`Enchant Boots - Speed [8737]`** equipped, and channel **`Penance R4`** during stationary safe pockets! |
| 8 | **Sonya Darkhallow** (`3490`) | **716.0** | **671.8** | `4:56` | `31/20/0` (90%)<br>`32/19/0` (10%) | `Serenity Field` (14)<br>`Royal Seal` (13)<br>`Second Wind` (6) | **SIGNATURE DISC SURVIVAL BOSS (`4:56` + Lethal `Forceful Kick → Shadow Strike` Tank-Busters & `Fan of Knives`)!** **Always land a fresh `PWS R10` (`+1.2k` EHP!) + `Inspiration (+25% armor)` on the MT immediately before `Shadow Strike`**, pre-cast `GH R4` to land 0.2s after impact, maintain **`Prayer of Shadow Protection [27683]`**, pre-shield raiders for `Fan of Knives`, and line-of-sight cleanly around Effigy Pillars! |
| 9 | **Umbrinoth** (`3488`) *(`n=7`!)* | **757.6** | **660.7** | **`8:28`** | **`31/20/0` (100%!)** | `Serenity Field` (3)<br>`Blue Dragon` (3)<br>`Royal Seal` (2)<br>*(#1: `Burst` + `Serenity`)* | **8:28 Endurance Marathon — Consider Swapping to [Holy Priest](./priest-holy.md) (`948.3` med HPS, `+288 HPS` higher!) unless assigned mandatory `PI` + Tank EHP!** If playing Disc: pure mana loadout (**`Burst of Knowledge` + `Blue Dragon` / `Royal Seal`** + **`Virtuous 4pc`** + **`Insight [8216]`**), strict **`GH R2/R1`** downranking during lull phases, **`PWS R10` + `PoH R4`** on **Fel Imp** waves (`1:31` & `6:25`), **`3× Power Infusion`**, and **4× `Major Mana Potion` + 4× `Dark/Demonic Rune`** on strict `2m` CD! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Every Stage 2 analyst auditing a Discipline Priest log MUST check these **11 high-signal, `0.01s`-verifiable failure modes**:

1. **Casting `Heal R3 [sp=6063]` or `Heal R4 [sp=6064]` (Severe `SpellLevelShare` Coeff Trap!):**
   - Check the healing table for ANY casts of `Heal R4 [6064]` (`45%` coeff penalty!) or `Heal R3 [6063]` (`75%` coeff penalty — copied from the outdated Wowsims stub!). Flag immediately and prescribe **`Greater Heal R1 [sp=2060]`** (`85%` coeff) or **`Greater Heal R2 [sp=10963]`** (`100%` coeff) for mana-efficient tank filler!
2. **Low `Power Word: Shield R10 [sp=10901]` CPM (`<10` CPM) OR Downranking PWS (`R8/R9`):**
   - With `Soul Warding` (`0s` CD, `180` Mana), `#1` Disc Priests average **`10.6–19.6` PWS CPM** (`27%–48%` of total HPS!). Flag anyone sitting below `8–10` PWS CPM on raid-damage bosses, OR anyone wasting GCDs on `PWS R8 [10899]` / `R9 [10900]` (`~150–300` lost absorb for `<55` mana saved!).
3. **Underusing `40 yd` Target-Party `Prayer of Healing R4 [sp=10961]` on AoE Bosses:**
   - Many Vanilla veterans forget PoH is now **target-party castable at 40 yards** (no longer locked to your own group!). Flag `0–2` PoH casts on *Bandalar* (`#1` had `11` casts = `40.8%` HPS!), *Old Gloomlurker*, *Well of Sorrow*, *Chillhowl*, *Nythus*, or *The Wild King*.
4. **Unused or Drifted `Power Infusion [sp=10060]` (`3m` CD) OR Self-Casting PI!**
   - Because Classic+ Forever PI buffs **BOTH the target AND the Priest** (`+20%` dmg/heal), self-casting PI throws away a free `+20%` DPS burst for your raid's top Mage/Warlock/Shadow Priest! Check `0.01s` timestamps: `0` casts is an immediate red flag; `>3:15` fights (*Ala'ro*, *Council*, *Nythus*, *Wild King*, *Sonya*, *Umbrinoth*) MUST show **2+ casts** (`3` on Umbrinoth)!
5. **Clipping `Penance R4 [sp=1316991]` Channels OR Letting `Penance` Sit Off Cooldown:**
   - Inspect `Penance [1316991]` bolt hits vs. fight duration (`12s` CD / `11s` w/ T1 5pc → max `~15` bolts/min, `#1` Council hit `12.7` bolts/min!). Check `0.01s` cast intervals: if `Penance` fires only 1–2 bolts before another spell starts (`<2.0s` gap), the Priest is clipping their #1 efficient ST heal + `Divine Aegis` engine! Also verify `Penance` targets have **`Weakened Soul [6788]`** active for **`+10%` `Renewed Hope` crit + `-5s` WS reduction**.
6. **Over-Casting `Renew R9 [sp=10929]` (`>15%` of Casts):**
   - `Renew` ticks **cannot proc `Divine Aegis`, `Inspiration`, or `Renewed Hope`** (`#1` Bandalar cast `3`, `#1` Wild King cast `1`). High `Renew` spam with `>35%` overheal indicates playing Disc like a Restoration Druid/Holy Priest instead of leaning into `PWS` + `Penance` + `PoH` + `GH`.
7. **`Inner Focus [sp=14751]` Drift (`3m` CD) OR Wasting It on `PWS` / `Renew`:**
   - `Inner Focus` grants `0` mana cost + `+25%` crit on non-periodic spells. Spending it on `PWS` (`180` Mana, cannot crit!) or `Renew` (periodic, cannot gain crit!) wastes **`850` mana and `+25%` crit × 5 targets** compared to **`Inner Focus → Prayer of Healing R4 [10961]`** (`1,030` Mana saved!).
8. **Missing `Flask of Distilled Wisdom [sp=17627]`, Wrong Flask (`Supreme Power [17628]`), or `Well Fed XP Boost`-Only Trap:**
   - Inspect `[BUFFS]` by exact `sp=`: must show **`Distilled Wisdom [sp=17627]`** (NEVER `Supreme Power [17628]` — `0` Healing Power!), **`Well Fed [sp=1249927]`** (`Sage's Tea`, `+44` Heal) or `[1249926]`/`[1248421]` — NOT just **`Well Fed XP Boost [sp=1243969]`** (`0` stats)! Verify **`Lesser Mana Oil`** on weapon + a **Crit Elixir** (`Whale [1250981]`, `Owl [1250940]`, `Sages [1250941]`, or budget `Mongoose [17538]`) + `Greater Cleric's [1250926]` & `Greater Mageblood [1250948]` on progression.
9. **Late or Missing Mana Consumables (`Major Mana Potion [17531]` + `Dark/Demonic Rune [27869/16666]`):**
   - Both run on independent `2m` cooldowns. Flag zero Rune casts or first Potion popped after `1:30+` on `>3:00` bosses (*Ala'ro*, *Council*, *Nythus*, *Wild King*, *Sonya*, *Umbrinoth*) when the Priest finishes OOM or drops CPM.
10. **Forgotten Utility (`Fear Ward [6346]`, `Prayer of Shadow Protection [27683]`, `Dispel Magic [988]`, `Inner Fire [10952]`):**
    - Check **`Fear Ward [6346]`** casts on *Gharalis*, *Kathris*, *The Wild King*, and *Torment of the Sayaad* (now baseline for ALL Priests — `0` casts is unforgivable!). Check **`Inner Fire [10952]`** uptime (`100%` baseline armor survival) and **`Prayer of Shadow Protection [27683]`** on Shadow bosses (*Kathris*, *Sonya*).
11. **Broken Spec Choice / Dead Trinkets / Missed Racials:**
    - Flag `26/25/0` or `0/5` `Renewed Hope` / missing `Soul Warding` / missing `Power Infusion` (if skipping Disc capstones, spec full [Holy Priest](./priest-holy.md)!). Flag equipping **`Rune of the Dawn [19812]`** on bosses (`0` Healing Power!) or keeping `Second Wind` over `Royal Seal [18469]` (`+16` Cavernous Spirit) in Barrow Deeps. Verify Gnome **`Eureka! [1259823]`** (`2m` CD — `2+` uses on `>2:30` fights!) and **`Contingency Plan [1277640]`**, Human **`Divine Grace [1277378]`**, or Undead **`Dark Sacrifice [1277328]`** are actually pressed!
