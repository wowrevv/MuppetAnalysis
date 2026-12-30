# Holy Priest — Classic+ Forever Spec Brain

> **Patch:** `1.60.1` (Phase 1) | **Wowsims Forever Commit:** `3fd7059` | **Live Top-20 Meta Snapshot:** `2026-12-30` ([Weekly Meta](../meta/2026-12-30-weekly-meta.md))
> **APL & Sim Reference:** [`holy_testing.apl.json`](../apls/priest/healer/holy_testing.apl.json) · [`disc_testing.apl.json`](../apls/priest/healer/disc_testing.apl.json) | **Sibling Specs:** [Discipline Priest](./priest-discipline.md) · [Shadow Priest](./priest-shadow.md)
> **Healer Benchmarks & Guides:** [Restoration Druid](./druid-restoration.md) · [Holy Paladin](./paladin-holy.md) · [Restoration Shaman](./shaman-restoration.md) | **Mechanics:** [Forever Global Mechanics](../mechanics/forever-global-mechanics.md) · [Consumables & Enchants](../mechanics/consumables-and-enchants.md) | **Raids:** [Hyjal Summit (20m)](../bosses/hyjal-summit.md) · [The Barrow Deeps (10m)](../bosses/barrow-deeps.md)

---

## 1. Classic+ Forever Spec Identity & Core Mechanics

Holy Priest is the **#2 overall throughput healer in Phase 1 of Classic+ Forever (`1.60.1`)** across both 20-man and 10-man raiding — trailing only [Restoration Druid](./druid-restoration.md) while outperforming [Restoration Shaman](./shaman-restoration.md), [Holy Paladin](./paladin-holy.md), and [Discipline Priest](./priest-discipline.md) by **`+170` to `+280` Top-20 median HPS**, and claiming **#1 overall healer on Sylvestris and Stormwraith** (the only boss in Phase 1 where any healer beats Restoration Druid in Top-20 median HPS!).

What defines Forever Holy Priest is a **high-CPM instant-cast & smart-bounce throughput engine** combining **critting `Renew`**, **`Prayer of Mending [sp=1240827]`**, **`0s`-cooldown `Soul Warding [sp=402000]` `Power Word: Shield`**, **`40-yard` target-party `Prayer of Healing [sp=10961]` (hitting pets uncapped)**, and **`Holy Binding [sp=1328569]`** passive self-healing — all fueled by **50% in-cast Spirit regeneration (`Meditation [sp=14521]`)** and **`+25%` Spirit-to-Healing scaling (`Spiritual Guidance [sp=14901]`)**.

> [!IMPORTANT]
> **No Circle of Healing or Lightwell Meta in Classic+ Forever (`1.60.1`):** Unlike TBC/WotLK, **Circle of Healing does NOT exist** in Classic+ Forever Phase 1, and Lightwell is no longer the Holy capstone. Instead, **Prayer of Mending `[sp=1240827]`** sits at the 31-point Holy capstone, **Renew `[sp=10929]` ticks can critically strike (`1.50×`)**, and **Prayer of Healing `[sp=10961]`** now targets **any raid member's party** within 40 yards of that target (plus party pets!).

### Live Meta Positioning (`2026-12-30`)

| Raid | Holy Priest Top-20 Median HPS | Holy Priest Top-1 Avg HPS | Healer Rank | Why |
| :--- | :---: | :---: | :---: | :--- |
| **[Hyjal Summit (20m)](../bosses/hyjal-summit.md)** | **1,062.8 HPS** | **1,279.7 HPS** | **#2 / 5** *(trails Resto Druid `1,175.5`; beats Resto Shaman `884.8`, Holy Paladin `820.2`, Disc Priest `785.4`)* | Ranks **`#1` healer on Sylvestris (`986.9`)**, within `-8.0` HPS of Resto Druid on **The Wild King (`988.1`)**, and `#2` on 11/13 bosses! Only dips to `#4/5` on **The Restoration of Ala'ro (`1,003.7`)** where pure single-target NPC spamming diminishes `PoM`/`Renew` blanketing. |
| **[The Barrow Deeps (10m)](../bosses/barrow-deeps.md)** | **1,087.7 HPS** | **1,209.1 HPS** | **#2 / 5** *(trails Resto Druid `1,172.0`; beats Holy Paladin `919.4`, Resto Shaman `881.6`, Disc Priest `816.4`)* | Ranks **`#2` on all 9/9 Barrow Deeps bosses**! Every `Prayer of Healing` covers **50% of a 10m raid**, `PoM` bounces effortlessly across dense damage, and Priest `Royal Seal of Eldre'Thalas [18469]` unlocks **`+16` Cavernous Spirit**. |

Every raid also relies on Holy Priests for **universal baseline raid utility**: **1-hour `Prayer of Fortitude [sp=21564]`**, **baseline trainable 1-hour `Prayer of Spirit [sp=27681]`** (no longer locked in Discipline!), **`Prayer of Shadow Protection [sp=27683]`**, **baseline `Fear Ward [sp=6346]`** on every race (`3m` CD / `3m` dur; **`2m` CD** w/ Tier 1 3pc!), **`Dispel Magic [sp=988]`** (removes 2 Magic buffs/debuffs), **`Abolish Disease [sp=552]`**, and **`Shackle Undead [sp=10955]`**.

### Forever-Specific Abilities, Talents & Verified Sim Mechanics (`wowsims/forever`)

All formulas, talent curves, bitmasks, coefficients, and engine quirks below are verified directly against `wowsims/forever` Go code (`sim/priest/*.go`, `sim/core/spelldata/spells_auto_gen.go`, `sim/core/spelldata/book_ranks.go`) and live `#1` WCL combat logs:

| Mechanic / Spell | Exact Spell ID(s) | Classic+ Forever Behavior (Verified in Sim Code & DBC) | Critical Difference vs. 2004 Vanilla / TBC |
| :--- | :--- | :--- | :--- |
| **Prayer of Mending** *(Holy Tier 7 capstone)* | Cast: R3 `[sp=1240827]` *(R1 `[401859]`, R2 `[1240826]`)*<br>Aura: `[sp=401877]` / `[1240849]`<br>Heal: `[sp=1313381]` | Instant, **10.0s CD** (**`9.0s`** w/ T1 5pc `[sp=1301703]`), 40 yd, **`390` base Mana → `292` Mana** (`-15%` `Improved Healing` AND `-10%` `Mental Agility` BOTH match its bitmask!). Heals **`413 + 0.429 × Heal`** (`×1.10` `Spiritual Healing` × `1.05` `Twin Disciplines` = **`×1.155`**, **CAN CRIT!**) when target takes damage **OR receives a non-periodic heal**, then bounces to a raid/party member within 20 yds (**5 charges**, 30s/jump, 1 active per Priest). **Recasting cancels remaining charges on the active chain** (`priest_test.go`). | Brand-new Forever 31-pt Holy capstone. Triggers on **non-periodic heals** too (allowing manual bounce-forcing via `Lesser Heal R1`!). Unmatched **`~14.9 HPM`** across 5 charges (`25%–31%` of `#1` total healing!). |
| **Renew** *(P1 Max: R9)* | R9 `[sp=10929]` (`365` Mana)<br>R8 `[sp=10928]` (`305` Mana)<br>R7 `[sp=10927]` (`250` Mana) | Instant, 15s (5 ticks every 3s), **`0.20` SP/tick (`1.00` total)**; R9 = `134`/tick (`670` base). **TICKS CAN CRIT (`1.50×`)** (`renew.go` & live `#1` logs: `13.7%–18.9%` crit!). Multiplies by **ALL THREE** talents (`Improved Renew +15%` × `Spiritual Healing +10%` × `Twin Disciplines +5%` = **`×1.32825`**!) and `-10%` cost from `Mental Agility` (`328` Mana R9). **Note:** Renew crits do **NOT** trigger `Inspiration [14893]`. **R10 `[sp=25315]` is an AQ20 book rank unavailable in Phase 1.** | Critting HoT ticks + triple multiplicative talent scaling turn Renew R9 into Holy's `#1` raw HPS spell (`36%–43%` of `#1` Bandalar & Wild King healing!). |
| **Soul Warding** + **Power Word: Shield** | Talent: `[sp=402000]` (Disc T4)<br>R10: `[sp=10901]`<br>Debuff: `[sp=6788]` | Baseline `PW:S R10` has a **`4.0s` CD**, **`500` Mana**, `928 + 0.10 × Heal` absorb (`×1.20` w/ `Imp. PW:S 3/3 [14748]`). **`Soul Warding` cuts CD by `-4.0s` (`0s` CD!) AND Mana cost by `-60%`** — stacking with `Mental Agility 3/3` (`-10%`) to drop R10 to **`150` Mana (`-70%`!)** for a `~1,236+` instant absorb (**`8.24 HPM`**!). Generates threat equal to `0.5 × BaseAbsorb × ImpPWS × SilentResolve` **on cast** and **`0` threat on absorb** (`power_word_shield.go`). Does **NOT** scale with `Spiritual Healing` or `Twin Disciplines`. | Massive Forever rework: baseline 4s CD locks non-Soul-Warding builds out of raid-shielding, while `20/31/0` `Soul Warding` unlocks spammable `150`-mana instant shields! |
| **Prayer of Healing** *(P1 Max: R4)* | R4 `[sp=10961]` (`1,030` Mana)<br>R3 `[sp=10960]` (`770` Mana) | `3.0s` cast, **`40 yd` radius around the TARGET's party** (`44/48 yd` w/ `Holy Reach [27789]`). Heals **EVERY member of the targeted player's party AND their pets** (guardians excluded) with **NO target cap** (`healer_test.go`; `#1` Wild King averaged **`6.29` hits/cast**!). R4 = `567–600 + 0.286 × Heal` per target (`×1.10` `Spiritual Healing`). **R5 `[sp=25316]` is an AQ20 book rank unavailable in Phase 1.** | Massive Forever buff: no longer locked to the Priest's own party (cast on ANY raid group!), range expanded from 30 yd → 40 yd, and hits party pets. `Improved PoH` removed from Holy tree. |
| **Holy Binding** *(Holy Tier 4, 1/1)* | Talent: `[sp=1328569]`<br>Self-Heal: `[sp=1328570]` | Whenever you heal **someone else** with `Flash Heal`, you are passively healed for **`50%` of the amount**, generating **`0` threat** (`talents_holy.go`). Triggers 1 spell-batch after Flash Heal lands; does not trigger on self-Flash Heal or Greater Heal. | Brand-new Forever passive talent (replaces active *Binding Heal*, which was removed!). Turns emergency `Flash Heal R7 [10917]` into a dual-target heal during raid splash. |
| **Litany of Light** *(Holy Tier 5, 2/2)* | `[sp=1317006]` | When casting a healing spell (`FH`, `LH`, `Heal`, `GH`, `Renew`, `Penance`, `PoH`, `PoM` — **NOT `PW:S`**), refunds **`5%` (Rank 1) / `10%` (Rank 2)** of the spell's **base Mana cost** if your previous heal was a different spell (`generatedCurves[1317006] = {{5, 10}}`). All ranks of the same spell count as the same spell (`talents_holy.go`). | **MAJOR GUIDE ERROR:** Wowhead guide claims `20%` refund — actual Patch 1.60.1 curve is **`5% / 10%`**, which is why all `#1` `20/31/0` Priests stop at **`1/2` (`5%`)**! |
| **Meditation** & **Spirit Regen** | `[sp=14521]` (Disc T3, 3/3) | Allows **`17% / 33% / 50%`** of Spirit mana regeneration to continue while casting (up from 15% in Vanilla!). Forever Spirit regen (`sim/core/mana.go`): `Spirit / 4` MP/s for first 50 Spirit, then **`6.25 + Spirit / 8` MP/s** above 50, credited smoothly on **`100ms` ticks** (not 2s ticks!). With `Meditation 3/3`, **`1 Spirit = 0.3125 in-cast MP5`** before `Insight` / `Innervate`! | Over **3.3×** stronger in-cast regen than 2004 Vanilla; eliminates 2s FSR tick-gambling. |
| **Spiritual Guidance** & **Spiritual Healing** | `[sp=14901]` (5/5)<br>`[sp=14898]` (3/3) | `Spiritual Guidance 5/5`: adds **`25%` of total Spirit as Healing Power** and **`8%` as Spell Damage** (nerfed from 25% damage in Vanilla). `Spiritual Healing 3/3`: **`+3% / +7% / +10%`** all healing (compressed from 5 pts to 3 pts!). | `Spiritual Guidance` turns every Spirit buff (`Prayer of Spirit`, `Kings`, `Insight +100%`, `Serenity Field +72`, `Blue Dragon +150`, `Royal Seal +16`) directly into raw Healing Power! |
| **Twin Disciplines** & **Mental Agility** & **Mental Strength** | `[sp=1225132]` (5/5)<br>`[sp=14520]` (3/3)<br>`[sp=18551]` (5/5) | `Twin Disciplines 5/5` (Disc T1): **`+5%` instant-cast spell damage & healing** (buffs `Renew`, `PoM`, `Holy Nova`, `Divine Grace`, `Desperate Prayer` — NOT `PW:S`). `Mental Agility 3/3` (Disc T3): **`-10%` Mana cost** of `Smite`, `Holy Fire`, and instants (`Renew`, `PW:S`, `PoM`, `Dispel`, `Holy Nova`). `Mental Strength 5/5` (Disc T2): **`+10%` total Intellect** (`generatedCurves[18551] = {{2,4,6,8,10}}`). | `Twin Disciplines` & compressed 3-pt `Mental Agility` supercharge Holy's instant-cast kit (`Renew` + `PoM` + `PW:S`). |
| **Twilight Focus** & **Improved Healing** & **Inspiration** | `[sp=14913]` (3/3)<br>`[sp=14912]` (3/3)<br>`[sp=14892]` (3/3) → `[14893]` | `Twilight Focus 3/3` (Holy T1): `70%` pushback immunity on **all spells**. `Improved Healing 3/3`: **`-15%` Mana cost** on `Lesser Heal`, `Heal`, `Greater Heal`, `Penance`, and **`Prayer of Mending`**. `Inspiration 3/3`: non-periodic heal crits grant **`+25%` Armor for 15s** (`Renew` crits do NOT proc it!). | `Improved Healing` now discounts `Prayer of Mending` (stacking with `Mental Agility` for `-25%` total cost!). |
| **Spirit of Redemption** *(WCL Logging Quirk!)* | Talent: `[sp=20711]`<br>Form: `[sp=27827]` | On lethal damage, become an immobile, untargetable angel for **`15.0s`** (up from `10s` in Vanilla) and cast healing spells for **`0` Mana** before dying when the form expires. | **CRITICAL WCL QUIRK:** WCL frequently logs **2 death rows for 1 death** (lethal hit at `T` + angel expiry at `T+15s`), OR logs **ONLY the expiry at `T+15s` with `KB: None`**! Always audit `15.0s` BEFORE a Spirit expiry for the true lethal hit AND check whether the Priest actually healed during the 15s angel window! |
| **Baseline Utility & Class Reworks** | `Fear Ward [6346]`<br>`Divine Spirit [14752]`<br>`PW:F [10938]`<br>`Devouring Plague [2944]`<br>`SW:Death [1309636]` | Every Priest trains `Fear Ward` (3m CD/dur), `Divine Spirit` (1 hr), `Devouring Plague` (24s CD), and `Shadow Word: Death` (18s CD, 30% max HP backlash if target lives). `PW: Fortitude` lasts **1 hour**. `Greater Heal R5 [25314]`, `Renew R10 [25315]`, and `PoH R5 [25316]` are **AQ20 book ranks unavailable in Phase 1**. | Removes Dwarf-only Fear Ward gate and Disc-only Divine Spirit tax. |

### Downranking Penalty (`HealCoefficientShare`) & Phase 1 Spell Efficiency Table

Classic+ Forever enforces a strict linear `+Healing` coefficient penalty on low-level ranks (`sim/core/aura_helpers.go` & `healer_test.go`):
- `HealCoefficientShare(60, MaxLevel) = max(0.10, min(1.00, (MaxLevel + 32 - 60) / 20))`
- Any rank with **`MaxLevel >= 48`** keeps **`100%`** of its `+Healing` coefficient; lower ranks lose `5%` per level down to a **`10%` floor** (`MaxLevel <= 28`), and `Enchant Weapon - Insight` proc chance also scales down by `SpellLevelShare`!
- **Mathematical Model (`800` Healing Power, `20/31/0` w/ `Spiritual Healing 3/3`, `Twin Disciplines 5/5`, `Imp. Renew 3/3`, `Imp. Healing 3/3`, `Mental Agility 3/3`, `Soul Warding`, `Divine Fury 5/5` for GH/Heal):**

| Spell & Rank | Exact Spell ID | `MaxLevel` | SP Share | Net Mana | Base + Effective SP | Avg Heal (`800` HP, pre-crit) | HPM | Raw HPS / Cast | Phase 1 Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Prayer of Mending R3** *(5 jumps)* | `[sp=1240827]` / `[1313381]` | `0` *(no cap)* | **100%** | **`292`** | `2,065 + 2.145×HP` (`×1.155`) | **`4,367`** | **`14.93`** | **`2,911`** | **#1 Spell in Kit.** Cast on CD (`10s` / `9s` T1 5pc). |
| **PW: Shield R10** *(w/ Soul Warding)* | `[sp=10901]` | `65` | **100%** | **`150`** | `928 + 0.10×HP` (`×1.20`) | **`1,236`** | **`8.24`** | **`824`** | **#1 Efficiency Instant (`20/31/0`).** `0s` CD, `0` overheal on damaged targets. |
| **Renew R7** *(5 ticks, crits)* | `[sp=10927]` | `49` | **100%** | **`225`** | `370 + 1.00×HP` (`×1.328`) | **`1,554`** | **`6.91`** | **`1,036`** | **Best Endurance Downrank.** Full `100%` SP coeff for `-103` Mana vs R9! |
| **Renew R8** *(5 ticks, crits)* | `[sp=10928]` | `55` | **100%** | **`274`** | `510 + 1.00×HP` (`×1.328`) | **`1,740`** | **`6.34`** | **`1,160`** | Mid-tier endurance HoT blanket option. |
| **Renew R9** *(P1 Max, 5 ticks, crits)* | `[sp=10929]` | `61` | **100%** | **`328`** | `670 + 1.00×HP` (`×1.328`) | **`1,953`** | **`5.94`** | **`1,302`** | **#1 Raw HPS Engine.** `36%–43%` of `#1` Hyjal throughput (`~1,400+` w/ crits!). |
| **Greater Heal R2** *(2.5s w/ DF)* | `[sp=10963]` | `51` | **100%** | **`387`** | `1,128 + 0.857×HP` (`×1.10`) | **`1,995`** | **`5.16`** | **`798`** | **Best Direct Tank Downrank.** Lowest-cost `100%` SP direct heal (`Inspiration`!). |
| **Greater Heal R4** *(P1 Max, 2.5s)* | `[sp=10965]` | `63` | **100%** | **`557`** | `1,797 + 0.857×HP` (`×1.10`) | **`2,731`** | **`4.90`** | **`1,092`** | Heavy tank-buster bomb (`Ala'ro`, `Sonya`, `Umbrinoth`). |
| **Greater Heal R1** *(2.5s w/ DF)* | `[sp=2060]` | `45` | **85%** | **`314`** | `870 + 0.728×HP` (`×1.10`) | **`1,598`** | **`5.09`** | **`639`** | Slight `15%` SP penalty; loses to GH R2 once geared (`>700` HP). |
| **Heal R4** *(AVOID!)* | `[sp=6064]` | `39` | **`55%`** | `259` | `674 + 0.471×HP` (`×1.10`) | `1,156` | `4.46` | `462` | **TRAP!** Loses `45%` of `+Healing` — NEVER cast at 60 (despite broken sim APL!). |
| **Flash Heal R7** *(P1 Max + Binding)* | `[sp=10917]` | `61` | **100%** | **`380`** | `842 + 0.429×HP` (`×1.10`) **+50% self** | **`1,304`** *(+`652` self)* | **`3.43`** *(`5.15` w/ self)* | **`869`** *(`1,304` w/ self)* | Emergency spot heal + free self-top via `Holy Binding [1328570]` + `Inspiration`. |
| **Flash Heal R5** *(1.5s + Binding)* | `[sp=10915]` | `49` | **100%** | **`265`** | `524 + 0.429×HP` (`×1.10`) **+50% self** | **`954`** *(+`477` self)* | **`3.60`** *(`5.40` w/ self)* | **`636`** *(`954` w/ self)* | Lowest-cost `100%` SP fast spot-heal; good filler for `Inspiration` fishing. |
| **Prayer of Healing R4** *(P1 Max, 5+p)* | `[sp=10961]` | `69` | **100%** | **`1,030`** | `583 + 0.286×HP` × 5 (`×1.10`) | **`4,465`** *(`5,358` w/ 1 pet)* | **`4.33`** *(`5.20` w/ pet)* | **`1,488`** *(`1,786` w/ pet)* | **Party AoE Monster.** Scales past 5 targets with Hunter/Warlock pets! |
| **Holy Nova R6** *(5 party, 10 yd)* | `[sp=27801]` / `[27805]` | `66` | **100%** | **`675`** | `335 + 0.107×HP` × 5 (`×1.155`) | **`2,429`** | **`3.60`** | **`1,619`** | Stacked instant burst / zero-threat trash AoE (only if talented in `20/31/0` Throughput). |
| **Lesser Heal R1** *(PoM Mover ONLY)* | `[sp=2050]` | `3` | **`10%`** | **`26`** | `52 + 0.043×HP` (`×1.10`) | `95` | `3.65` | `63` | **ONLY** cast to force-bounce a stuck `Prayer of Mending` at 40 yds! |

### Race & Priest Racial Spells (Forever Patch 1.60.1)

Every Priest trains **Fear Ward `[sp=6346]`** baseline, and **Gnome Priest** is new in Forever! Priest racial spells (Level 10 & 20) plus reworked baseline racials create clear raid standouts:

- **Alliance BiS — Human (`Megsy Megs`, 5× Hyjal World `#1`!):**
  - **The Human Spirit `[sp=20598]`** (`+10%` Spirit — feeds BOTH `Spiritual Guidance` Healing Power AND `Meditation` in-cast MP5!) + **Ruthless `[sp=20597]`** (`+1%` Spell Crit) + **Will to Survive `[sp=1259718]`** (`3m` Stun break).
  - **Divine Grace `[sp=1277370]` (R7 `[sp=1277378]`):** **0 Mana**, instant, `10m` CD external heal (`1,285–1,513 + 0.429×HP`, scales w/ `Spiritual Healing` + `Twin Disciplines`) on an ally `<50%` HP that **REMOVES `Weakened Soul [sp=6788]`** — allowing an instant double-`Power Word: Shield` rescue with `Soul Warding`! *(Humans no longer have `Desperate Prayer`.)*
- **Alliance Co-BiS — Gnome:**
  - **Expansive Mind `[sp=20591]`** (`+5%` max Mana) + **Eureka! `[sp=1259823]`** (reduced cost for 8s) + **Escape Artist `[sp=20589]`** + **Contingency Plan `[sp=1277462]` (R5 `[sp=1277640]`):** `10m` CD, 30s cheat-death ward on an ally (absorb + 15s HoT when dropped `<35%` HP) + **Confounding Flash `[sp=1277455]`** (0.5s AoE confuse). *(Wowhead ranks Gnome #1 Alliance; live `#1` logs show Human's `+10%` Spirit + `1%` Crit + `Divine Grace` dominates pure throughput!)*
- **Horde BiS — Undead (`Dark Dawns`, `#1` Council & `#1` Sylvestris!):**
  - **Dark Sacrifice `[sp=1277324]` (R5 `[sp=1277328]`):** `10m` CD, converts `1,600` HP over 15s into **`1,600 + Spirit` Mana** (`~2,020+` Mana — an extra `Major Mana Potion` on long fights, verified in `#1` Council!) + **Will of the Forsaken `[sp=7744]`** (Fear/Charm/Sleep break on *Gharalis*, *Kathris*, *Wild King*, *Torment*) + **Cannibalize `[sp=20577]`** (`7%` HP & **7% Mana** every 2s for 10s on trash speedruns!).
- **Horde Throughput Alt — Troll:** **Berserking `[sp=20554]`** (`+10%` cast speed for 15s on `3m` CD — great for burst `PoH`/`Flash Heal` windows; trades away Undead's `Dark Sacrifice` mana and `WotF`).
- **Dwarf & Night Elf:** Dwarf keeps **Desperate Prayer `[sp=13908]` (R7 `[19243]`)** (self-only instant heal) + **Stoneform `[sp=20594]`** + **Chastise `[sp=1277335]`** (`2s` humanoid root); Night Elf gains **Elune's Light `[sp=1259799]`** (`+10%` Crit for `15s`) + **Shadowmeld `[sp=20580]`** (combat threat drop!) + **Elune's Grace `[sp=2651]`** + **Starshards `[sp=10797]`**.

---

## 2. Talent Builds: Guide vs. Sim vs. Live Top-20 Meta

### Mandatory Discrepancy Callout: Guide vs. Sim vs. Live Top-20 (`2026-12-30`)

> [!WARNING]
> **Three Major Divergences Across Sources:**
> 1. **Wowsims Forever (`3fd7059`) Preset Is Obsolete (`16/35/0`):** `ui/specs/priest/healer/presets.ts` defaults to `HolyTalents = 16/35/0` (`00500502103-33505003030121531`), **skipping `Soul Warding [402000]` AND `Improved PW:S [14748]`**. Live Top-20 adoption of `16/35/0` is **`1 / 260 (0.4%)`** in Hyjal Summit and **`2 / 180 (1.1%)`** in Barrow Deeps! **NEVER coach from the Wowsims talent string.**
> 2. **`20/31/0` (`Soul Warding`) Crushes `17/34/0` on World `#1` Parses, Yet `17/34/0` Leads Specific AoE Bosses:** Across `440` Top-20 parses, **`20/31/0`** is `#1` overall (**`145/260 = 55.8%`** Hyjal, **`83/180 = 46.1%`** Barrow) and wins **18 of 22 World `#1` bosses**! However, **`17/34/0`** (`71/260 = 27.3%` Hyjal, `58/180 = 32.2%` Barrow) is a thriving `#2` meta build that actually outnumbers `20/31/0` in Top-20 volume on **`Bandalar` (`11/20`)**, **`Nythus` (`10/20`)**, **`Well of Sorrow` (`13/20`)**, and **`Khalith` (`9/20`)** by trading `Soul Warding` for **BOTH `Divine Fury 5/5` AND `Holy Spec 5/5` AND `Inner Focus 1/1` AND `Litany 2/2`**!
> 3. **`Inner Focus [14751]` Skipped by ALL THREE `#1` Deep-Dives in `20/31/0`!** Wowhead's General `20/31/0` drops `Mental Agility` from `3/3 → 2/3` to pick up `Inner Focus [14751]`. Yet **ALL 3 `#1` deep dives** (`Megsy Megs` Throughput `20/31/0` AND `Dark Dawns` General `20/31/0`!) **skip `Inner Focus` completely** so they keep **`Mental Agility 3/3` (`-10%` instant mana cost on `Renew`, `PW:S`, `PoM`, `Dispel`)** — saving far more mana over a `2–4` minute fight than one free spell every 3 minutes!

### Live Top-20 Talent Distribution (`2026-12-30`)

| Talent Split | Archetype & Key Mechanics | Hyjal 20m (`n=260`) | Barrow 10m (`n=180`) | World `#1` Bosses Won | Best Use Case |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`20/31/0`** *(Throughput & General sub-builds)* | **Soul Warding (`0s` CD, `150`-mana `PW:S`) + Prayer of Mending** | **145 (55.8%)** | **83 (46.1%)** | **18 / 22** *(11 Hyjal, 7 Barrow)* | **Universal Phase 1 Raid BiS.** `150`-mana spammable `PW:S` (`8.24 HPM`) bridges instant raid saves, absorbs spikes with `0%` overheal, and dominates both short burns and marathons. |
| **`17/34/0`** | **No Soul Warding — Full Holy (`Divine Fury 5/5` + `Holy Spec 5/5` + `Inner Focus` + `Litany 2/2`)** | **71 (27.3%)** | **58 (32.2%)** | **3 / 22** *(`Ancient of Decay`, `Ala'ro`, `Khalith`)* | **Co-healing w/ a [Discipline Priest](./priest-discipline.md) (who owns `Weakened Soul`!),** OR pure `PoH`/`Renew`/`GH` AoE fights (`Well of Sorrow`, `Ala'ro`, `Nythus`) where `Inner Focus` free `PoH` + max crit + `2.5s` GH shine. |
| **`19/32/0`** | **Trimmed Soul Warding** *(drops 1 pt `Mental Agility` or `Mental Strength` for 1 extra Holy pt: `Litany 2/2` or `Holy Spec 3/5`)* | **25 (9.6%)** | **28 (15.6%)** | **1 / 22** *(`Elder Tangleclaw`)* | Strong 10-man variant keeping `Soul Warding` while grabbing `Holy Nova` or `Litany 2/2` / `Holy Spec`. |
| **`18/33/0`** | **Flex Hybrid** *(either `17/34/0` + `1/3 Silent Resolve`, or stripped `18`-pt `Soul Warding`)* | **17 (6.5%)** | **7 (3.9%)** | **0 / 22** | Minor preference flex; generally cleaner to commit to `20/31/0` or `17/34/0`. |
| **`16/35/0`** *(Wowsims Preset)* | **Deep Holy without `Mental Agility 3/3` or `Soul Warding`** | **1 (0.4%)** | **2 (1.1%)** | **0 / 22** | **Suboptimal.** `17/34/0` is strictly superior (gains `Mental Agility 3/3` for 1 Holy pt). |
| **`15/36/0`** / **`14/32/5`** / **`?`** | **Outliers / Shadow-splash** | **1 (0.4%)** | **2 (1.1%)** | **0 / 22** | Niche utility only. **Note: `0 / 440` Holy Priests take `Power Infusion [10060]`** (requires 31 Disc → forfeits `Prayer of Mending`!). |

### Decoded Core Talent Allocations

#### 1. `20/31/0` — Throughput Raid Build (*Verified from `#1` Bandalar & `#1` Wild King `Megsy Megs`, 5× Hyjal `#1`!*)
- **Discipline (20 pts):** `Twin Disciplines 5/5 [1225132]`, `Mental Strength 5/5 [18551]`, `Mental Agility 3/3 [14520]`, `Improved Power Word: Shield 3/3 [14748]`, `Meditation 3/3 [14521]`, **`Soul Warding 1/1 [402000]`**. *(Skips `Inner Focus [14751]` to keep `Mental Agility 3/3`!)*
- **Holy (31 pts):** `Twilight Focus 3/3 [14913]`, `Improved Renew 3/3 [14908]`, **`Holy Specialization 5/5 [14889]`**, **`Holy Nova 1/1 [15237]`**, `Inspiration 3/3 [14892]`, **`Holy Reach 1/2 [27789]`**, `Improved Healing 3/3 [14912]`, `Holy Binding 1/1 [1328569]`, **`Litany of Light 1/2 [1317006]`**, `Spirit of Redemption 1/1 [20711]`, `Spiritual Guidance 5/5 [14901]`, `Spiritual Healing 3/3 [14898]`, **`Prayer of Mending 1/1 [401859]`**.
- **Trade-off:** Drops `Divine Fury 5/5` (`Greater Heal` stays `3.0s`) — **only run this when your co-healers (Holy Paladin / Resto Druid / 2nd Priest) anchor single-target tank healing**, letting you maximize `Renew` + `PoM` + `PoH` (`44 yd` radius!) + `PW:S` + `Flash Heal` (`+3%` extra Holy crit!).

#### 2. `20/31/0` — General / Tank-Flex Raid Build (*Verified from `#1` Council & `#1` Sylvestris `Dark Dawns`*)
- **Discipline (20 pts):** Identical 20 pts to Throughput (`Mental Agility 3/3`, `Soul Warding 1/1`, **no `Inner Focus`**; *Wowhead variant swaps `Mental Agility 3→2` for `Inner Focus 1/1`*).
- **Holy (31 pts):** Drops `Holy Nova 1/1`, `Holy Reach 1/2`, and 3 pts of `Holy Specialization` (`5/5 → 2/5`) to take **`Divine Fury 5/5 [18530]`** (`2.5s` `Greater Heal` / `Smite` / `Holy Fire`). Keeps `Litany of Light 1/2` and `Spiritual Guidance 5/5`.
- **When to run:** Default all-purpose progression build, 10-man Barrow Deeps (especially *Sonya Darkhallow* & *Umbrinoth* tank-busters), or whenever you might cover Main Tank healing!

#### 3. `17/34/0` — Deep Holy (No Soul Warding, *Dominant on Well of Sorrow & Co-Healing w/ Disc*)
- **Discipline (17 pts):** `Twin Disciplines 5/5`, `Mental Strength 5/5`, `Mental Agility 3/3`, **`Inner Focus 1/1 [14751]`**, `Meditation 3/3`. *(Drops `Imp. PW:S 3/3` + `Soul Warding 1/1`.)*
- **Holy (34 pts):** Takes **BOTH `Holy Specialization 5/5` AND `Divine Fury 5/5`**, `Improved Renew 3/3`, `Twilight Focus 2/3` or `3/3`, `Inspiration 3/3`, `Improved Healing 3/3`, `Holy Binding 1/1`, **`Litany of Light 2/2`** *(or `1/2` + `Holy Reach 1/2` / `Holy Nova 1/1`)*, `Spirit of Redemption 1/1`, `Spiritual Guidance 5/5`, `Spiritual Healing 3/3`, `Prayer of Mending 1/1`.
- **When to swap:** Whenever your raid already runs a [Discipline Priest](./priest-discipline.md) blanketing `Weakened Soul` across the raid, OR on sustained AoE / single-target checks (*Well of Sorrow*, *The Restoration of Ala'ro*, *Khalith*) where you rarely cast `PW:S`.

---

## 3. Rotation, Cooldowns & Translated Sim APL

### Exact Translated Wowsims Forever APL ([`holy_testing.apl.json`](../apls/priest/healer/holy_testing.apl.json))

The synced Wowsims Forever Holy Priest APL (`10m` raid dummy benchmark: `700.3 HPS` in blue pre-raid gear) translates line-by-line as follows — **but contains critical bugs and omissions vs. live Patch 1.60.1 raiding**:

**Sim Priority List (Top → Bottom):**
1. **Major Mana Potion `[item=13444]`** when `Current Mana <= 50%`.
2. **Dark Rune `[item=20520]`** *(if selected)* or **Demonic Rune `[item=12662]`** when `Current Mana <= 50%`.
3. **Renew R8 `[sp=10928]`** on `RandomFriendlyTarget` whenever `Renew R8` is not active on that target.
4. **Prayer of Mending R3 `[sp=1240827]`** on `RandomFriendlyTarget` whenever off cooldown (`10s`).
5. **`Litany` Sequence (cycles 3 different heals to proc `Litany of Light`):**
   - `Flash Heal R5 [sp=10915]` → `Heal R4 [sp=6064]` → **`Binding Heal R4 [sp=1240772]`** → reset sequence.

> [!CAUTION]
> **4 Severe Sim APL Bugs vs. Live `#1` Play (`2026-12-30`):**
> 1. **Dead Removed Spell (`1240772`):** Step 5 calls `Binding Heal R4 [sp=1240772]` — which **does not exist in Patch 1.60.1** (`sim/siml/names.json`: `"registeredBy": []`) after being replaced by passive **`Holy Binding [sp=1328569]`**!
> 2. **Penalized `Heal R4 [sp=6064]`:** `Heal R4` (`MaxLevel 39`) suffers a **`45%` `+Healing` coefficient penalty (`55%` share)**! Never cast `Heal R4` at level 60 — use **`Greater Heal R2 [sp=10963]` (`100%` share)** if downranking direct heals.
> 3. **Zero `Power Word: Shield` & Zero `Prayer of Healing`:** The sim never uses `Soul Warding PW:S R10 [10901]` (`5%–17%` of `#1` healing at `8.24 HPM`!) or `Prayer of Healing R4 [10961]` (`12%–25%` of `#1` healing!).
> 4. **Downranked `Renew R8` & `Flash Heal R5` Only:** Live `#1` parses overwhelmingly cast **max-rank `Renew R9 [10929]`** and **`Flash Heal R7 [10917]`**, only dropping to `Renew R7 [10927]` on 4–8 minute marathons when conserving mana.

### Live `#1` Deep-Dive Healing Blueprints (`2026-12-30`)

Before auditing any Holy Priest log, calibrate against the exact spell shares & CPMs of live World `#1` parses:

| Spell (`Exact ID`) | `#1` Bandalar (`93.8s`, `1,548.6 HPS`, `Megsy Megs`, `20/31/0` Thru) | `#1` Council (`155.9s`, `1,117.3 HPS`, `Dark Dawns`, `20/31/0` Gen) | `#1` Wild King (`191.0s`, `1,413.3 HPS`, `Megsy Megs`, `20/31/0` Thru) | Key Audit Takeaway |
| :--- | :---: | :---: | :---: | :--- |
| **Renew R9 `[10929]`** | **36.31%** (`27` casts, `17.3 CPM`, `18.9%` crit, `17.9%` OH) | **16.94%** (`19` casts, `7.3 CPM`, `16.3%` crit, `23.0%` OH) | **42.83%** (`50` casts, `15.7 CPM`, `13.7%` crit, `10.4%` OH) | Primary raid-blanket & movement filler (`13%–19%` crits!). |
| **Prayer of Mending R3 `[1240827]`/`[1313381]`** | **24.89%** (`9` casts, `5.8 CPM`, `39` hits = `4.33`/cast, `10.6%` OH) | **30.66%** (`13` casts, `5.0 CPM`, `60` hits = `4.62`/cast, `8.3%` OH) | **25.65%** (`16` casts, `5.0 CPM`, `69` hits = `4.31`/cast, `4.4%` OH) | **Mandatory `5.0–5.8 CPM`** (`4.3–4.6` bounces/cast, `<11%` OH!). |
| **Prayer of Healing R4 `[10961]`** | **14.00%** (`4` casts, `20` hits = `5.00`/cast, `4.8%` OH) | **25.31%** (`11` casts, `62` hits = **`5.64`/cast**, `21.3%` OH) | **12.45%** (`7` casts, `44` hits = **`6.29`/cast**, `29.9%` OH) | Target injured parties with pets (`5.0–6.3` hits/cast!). |
| **PW: Shield R10 `[10901]`** *(Soul Warding)* | **15.85%** (`11` casts, `7.0 CPM`, `2.1k`/cast avg) | **16.71%** (`18` casts, `6.9 CPM`, `1.6k`/cast avg) | **5.39%** (`11` casts, `3.5 CPM`, `1.3k`/cast avg) | `150`-mana instant saves & pre-damage absorbs (`3.5–7.0 CPM`). |
| **Flash Heal R7 `[10917]`** + **Holy Binding `[1328570]`** | **6.60% + 2.35%** (`6` casts, `0%` FH OH) | **7.44% + 1.48%** (`10` casts, `0.4%` FH OH) | **10.68% + 2.59%** (`21` casts, `0.35%` FH OH) | Emergency saves + passive `50%` self-heal (`0%` FH overheal!). |
| **Greater Heal R4 `[10965]`** | **0.0%** (`0` casts) | **1.46%** (`2` casts, `50.2%` OH) | **0.0%** (`0` casts) | **Situational tank-anchor only** — NOT primary raid filler! |
| **Utility / Racial / Mana CDs** | `1× Dispel`, `1× Mana Pot`, `1× Serenity`, `2× Innervate` | **`9× Dispel`**, `1× Mana Pot`, `1× Dark Rune`, **`1× Dark Sacrifice`**, `1× Serenity`, `1× Innervate` | `1× Dispel`, **`1× Divine Grace`**, `1× Will to Survive`, `1× Mana Pot`, `1× Serenity`, `3× Innervate` | **Total Overheal: `11.8%–18.9%`**! |

---

### Authoritative Live Raid Priority & Healing Loop

#### Pre-Pull (`-10s` to `0.0s`)
1. **Verify Raid Buffs & `Inner Fire [sp=10952]`:** Confirm 1-hour `Prayer of Fortitude [21564]`, `Prayer of Spirit [27681]`, `Prayer of Shadow Protection [27683]`, and **`Inner Fire [10952]`** (`+1,395` Armor — prevents physical one-shots on add pulls!).
2. **Pre-Stage `Fear Ward [sp=6346]`** on the Main Tank on Fear bosses (*Gharalis*, *Kathris*, *The Wild King*, *Torment of the Sayaad*) — `3m` dur / `3m` CD (`2m` w/ T1 3pc) lets you double-ward during long pulls!
3. **Pre-Cast `Prayer of Mending R3 [sp=1240827]`** on the Main Tank at `-3s` (and **`Power Word: Shield R10 [sp=10901]`** ONLY on non-Rage tanks — Paladins/Warlocks/Casters — **NEVER pre-shield Warrior/Bear tanks on pull** or you starve their opening Rage!).
4. **Drop `Renew R9 [sp=10929]`** on the tank `1s` before pull and drink a water tick if time allows.

#### Core Combat Priority (Raid / Split Damage — `20/31/0` Standard)
1. **Cast `Prayer of Mending R3 [sp=1240827]` on Cooldown (`10s` / `9s` T1 5pc):** Always cast on a player guaranteed to take imminent damage (Main Tank, off-tank, or melee eating cleave). **Wait to recast if `4–5` charges are still bouncing rapidly** unless it's stuck (`<2` charges idle or expired) — recasting wipes remaining charges!
   - **Moving a Stuck PoM:** If PoM lands on an undamaged ranged player, force it to bounce with **`Lesser Heal R1 [sp=2050]`** (`26` Mana, 40 yd) or instant **`Holy Nova R1 [sp=15237]`** (if in your party within 10 yd). `Renew` does **NOT** trigger PoM!
2. **Urgent `Dispel Magic [sp=988]` / `Abolish Disease [sp=552]`:** Cleanse lethal Magic/Disease debuffs (stuns, silences, tank curses/DoTs, *Time-Lost Battalion*, *Council of Thorns*, *Well of Sorrow*, *Torment*) before padding raw healing.
3. **Emergency Save (`<40%` HP or Lethal Mechanic Incoming):**
   - `20/31/0`: **`Power Word: Shield R10 [sp=10901]`** (`150` Mana, instant absorb) → **`Flash Heal R7 [sp=10917]`** (heals ally + heals YOU for `50%` via `Holy Binding [1328570]`!).
   - **Human Racial Rescue:** **`Divine Grace [sp=1277378]`** (`<50%` HP ally) instantly heals AND **strips `Weakened Soul [6788]`** so you can immediately re-shield with `PW:S`!
4. **Party-Wide AoE (`>=3` Members Injured in ANY Raid Group):**
   - Cast **`Prayer of Healing R4 [sp=10961]`** directly on a player in the damaged party (`40 yd` radius from target; `44–48 yd` w/ `Holy Reach`). Prioritize parties containing Hunter/Warlock pets when injured (`5–7` hits/cast!).
   - If talented `Inner Focus [14751]` (`17/34/0`), macro **`Inner Focus → Prayer of Healing R4`** (`1,030` Mana saved + `+25%` crit across 5+ targets!).
   - If the raid is stacked tightly inside 10 yds and you must move (or on threat-sensitive trash pulls), weave **`Holy Nova R6 [sp=27801]`** (0 threat) if running `20/31/0` Throughput.
5. **Sustained Multi-Target / Movement Blanketing:**
   - Roll **`Renew R9 [sp=10929]`** across tanks and every player taking periodic/splash damage (drop to **`Renew R7 [sp=10927]`** on `>4m` mana-starved fights — still `100%` SP coeff for `-103` Mana!).
   - Pre-shield predictable raid damage / squishy caster targets with **`Soul Warding PW:S R10 [sp=10901]`** (`150` Mana, `8.24 HPM`!).
6. **Direct Tank Anchor & `Inspiration [sp=14893]` Maintenance:**
   - Because **`Renew` crits do NOT proc `Inspiration` (`+25%` Armor)**, weave **`Flash Heal R7 [10917]`** (or **`Greater Heal R2–R4 [10963/10965]`** when talented `Divine Fury 5/5`) onto the Main Tank whenever `Inspiration` drops or tank-busters hit (*Ala'ro*, *Sonya*, *Umbrinoth*).
   - **Natural `Litany of Light [1317006]` Weaving:** Alternate between `Renew` / `PoM` / `PoH` / `Flash Heal` / `Greater Heal` naturally (`5%` base-cost refund at `1/2`, `10%` at `2/2`) rather than spamming identical casts back-to-back, without sacrificing triage.
7. **Low-Damage Downtime / Trash Speedruns:** Never sit idle wanding when tanks are topped — drop **`Holy Fire [15261]` → `Shadow Word: Pain [10894]` → `Smite [10934]`** (or zero-threat **`Holy Nova`** on melee trash packs) using your `Spiritual Guidance` spell power!

#### Major Cooldowns, Mana Economy & `Spirit of Redemption` Execution
- **Early Mana Cycling (`2m` CDs):** Pop your first **`Major Mana Potion [item=13444]`** (`[sp=17531]`) and **`Dark Rune [20520]` / `Demonic Rune [12662]`** as soon as you drop below **`~65%–70%` Mana** (missing `>=2,250` Mana), NOT at `15%` Mana — this buys an extra full rotation on `2:30–4:30` fights and **4 cycles** on `8:00` *Umbrinoth*!
- **Spirit Stacking Window (`Insight` + `Serenity Field` + `Innervate`):**
  - Activate **`Serenity Field [272439]` (`+72` Spirit for `15s`)** during heavy raid damage OR aligned with **`Insight [1299796]` (`+100%` Spirit)** and/or **`Innervate [29166]`** (`+400%` Spirit regen!). During `Insight`, `Serenity Field` doubles to **`+144` Spirit** (`+36` Healing Power + `+45` in-cast MP5)!
  - **Undead Priests:** Pop **`Dark Sacrifice [sp=1277328]`** (`+1,600 + Spirit` Mana over 15s) during `Insight` or safe healing windows (`1,600` HP self-drain over 5 ticks = easily covered by `Holy Binding`!).
- **`Fade [sp=586]` (`30s` CD; `28s` w/ `Truefaith`):** Press proactively on add spawns (*Time-Lost Battalion*, *Restoration of Ala'ro*, *Umbrinoth* Fel Imps) the instant any mob turns toward you.
- **Executing `Spirit of Redemption [sp=27827]` (`15.0s`):** If you take lethal damage, **DO NOT FREEZE!** You have **15 full seconds of `0`-Mana casting**: immediately chain **`Prayer of Healing R4 [10961]`** and **`Greater Heal R4 [10965]` / `Flash Heal R7 [10917]`** (skipping `PW:S` / `PoM` if locked out) to carry the raid for 5–10 free GCDs until you expire!

---

## 4. Stat Priority, Caps & Gear / BiS / Trinket Meta

### Stat Priority, Caps & Verified Sim EP Weights

- **Spell Hit Cap:** **`0%` (Useless)** — healing spells cannot miss.
- **Forever Spirit Scaling Formula (Holy Priest):**
  - `1 Intellect` = `15` Mana (`×1.10` w/ `Mental Strength 5/5` = `16.5` Mana; `×1.10` `Kings` = `18.15` Mana) + `1%` Spell Crit per `59.2` Intellect.
  - `1 Spirit` (with `Meditation 3/3` + `Spiritual Guidance 5/5`): **`+0.25` Healing Power** (`+0.275` w/ `Kings`, **`+0.55` during `Insight`!**) + **`0.3125` in-cast MP5** (`0.625` out-of-FSR; **`0.625` in-cast during `Insight`**, **`2.50` in-cast during `Innervate`!**).
  - `1 Stamina` (above 20) = **`15` Health** (Forever December hotfix, up from 10 HP!).

**Live Raid Priority Order:** **`Healing Power` > `Spirit` ≥ `Intellect` > `MP5` > `Spell Crit` ≥ `Haste` > `Stamina`**
- *Wowsims Forever Reference EP Weights (`presets.ts` — `Healing Power = 1.00`):*
  - **Holy Raid Healing:** `Healing Power 1.00` · `MP5 0.60` · `Haste 0.48` · `Intellect 0.30` · `Spirit 0.25` · `Crit 0.23`
  - **Holy Single-Target:** `Healing Power 1.00` · `MP5 0.60` · `Haste 0.50` · `Intellect 0.35` · `Spirit 0.30` · `Crit 0.30`
  - *(Live Adjustment: Because `#1` Holy Priests run **`Insight [8216]` (`+100%` Spirit)**, receive **`Innervate`**, and stack **critting `Renew`**, live `Spirit` sits at `~0.50–0.65` EP — well above the sim's static `0.25` estimate!)*

### Phase 1 Raid BiS, Pre-Raid BiS & Key Set Bonuses

| Slot | Phase 1 Raid BiS (Throughput / Balanced) | Pre-Raid BiS / Live `#1` Value Pick | Key Classic+ Forever Notes |
| :--- | :--- | :--- | :--- |
| **Head** | **Circlet of Preserved Moments `[item=278940]`** *(+86 Heal, +26 Int)*<br>*Sustain:* **Headdress of Enduring Faith `[item=278318]`** *(+31 Heal, +30 Spi, +22 Int)* | **Halo of Conviction `[item=280918]`** *(T1)*<br>**Virtuous Crown `[item=226947]`** *(T0.5)* / **Bad Hat `[item=260212]`** | `Circlet` (`Barrow Deeps`) is pure HPS king; `Headdress` (`Elder Minderel`) wins long marathons; `Halo` activates T1 bonuses (`#1` Bandalar). |
| **Neck** | **Umbrinoth's Heart `[item=278913]`** *(+40 Heal, +11 Spi, +10 Int)*<br>*Alt:* **Jeweled Amulet of Cainwyn `[item=1443]`** *(+18 Heal, +18 Int, +10 Spi)* | **Animated Chain Necklace `[item=18723]`** *(Stratholme — used by all 3 `#1` deep dives!)* | `Umbrinoth's Heart` is strict throughput BiS; `Animated Chain` is virtually free and holds up all phase. |
| **Shoulders** | **Pauldrons of Conviction `[item=280917]`** *(T1: +37 Heal, +15 Spi, +13 Int)*<br>*Alt:* **Shoulders of the First Priestess `[item=279487]`** *(Anara)* | **Premier Mooncloth Mantle `[item=272678]`** *(Rare PvP 2pc w/ Boots = `+44` Heal!)*<br>**Virtuous Mantle `[item=226951]`** *(T0.5)* | Pair T1 Shoulders + T1 Gloves for `2pc` `+10` Spirit; OR pair **Rare PvP Mantle + Boots** for **`+44` Healing 2pc** (`#1` Bandalar & `#1` Wild King!). |
| **Back** | **Shroud of Vitality `[item=278317]`** *(+37 Heal, +15 Spi, +7 Int)* | **Hide of the Wild `[item=18510]`** *(+42 Heal, +10 Int — all 3 `#1` deep dives!)* | `Hide of the Wild` actually beats `Shroud` by `+5` raw Healing Power (trades away `15` Spirit). |
| **Chest** | **Truefaith Vestments `[item=14154]`** *(Tailor BoP: +73 Heal, +16 Spi, `-2s` Fade CD!)*<br>*Non-Tailor:* **Robe of Unseen Whispers `[item=278420]`** / **Robes of Conviction `[item=280912]`** *(T1)* | **Truefaith Vestments `[item=14154]`** *(ALL 3 `#1` deep dives!)*<br>**Robes of the Exalted `[item=13346]`** *(Stratholme)* | **Tailoring BoP `Truefaith Vestments` is undisputed Phase 1 BiS!** Non-Tailors pair T1 Chest + T1 Helm + T1 Shoulders + T1 Gloves for 4pc (`+26` Heal). |
| **Wrist** | **Shackles of Lost Sisters `[item=278505]`** *(Kathris: +42 Heal, +13 Spi)*<br>*Alt:* **Specterskin Bracers `[item=278434]`** *(Gharalis)* | **Virtuous Bracers `[item=226949]`** *(T0.5 — all 3 `#1` deep dives!)*<br>**Rootsilk Cuffs `[item=279511]`** | `Virtuous Bracers` + `Mitts` + `Belt`/`Sandals` activate T0.5 bonuses (`+8` MP5 at 3pc / `5%` 200-Mana proc at 4pc!). |
| **Hands** | **Handguards of Conviction `[item=280913]`** *(T1: +26 Heal, +13 Spi, +5 MP5)*<br>*Alt:* **Last Seer's Handwraps `[item=278508]`** *(Old Gloomlurker)* | **Virtuous Mitts `[item=226950]`** *(T0.5 — all 3 `#1` deep dives!)*<br>**Desert Bloom Gloves `[item=20717]`** | T1 Gloves + T1 Shoulders give `2pc` `+10` Spirit; `Last Seer's` wins pure throughput without T1 2pc. |
| **Waist** | **Belt of Restorative Gales `[item=278272]`** *(Sylvestris: +59 Heal, +15 Spi, +15 Int)*<br>*Alt:* **Sash of the Broodmother `[item=278548]`** *(Onyxia)* | **Penitent's Cinch `[item=272394]`** *(Badge)*<br>**Virtuous Belt `[item=226948]`** *(T0.5)* | `Belt of Restorative Gales` (`#1` Council) is one of the largest Phase 1 single-slot upgrades. |
| **Legs** | **Lucid Slumber Leggings `[item=278448]`** *(Hyjal: +64 Heal, +19 Spi, +18 Int)*<br>*Turret Alt:* **Legwraps of Gathering Flame `[item=278970]`** *(+44 → **`+88` Heal** after 5s standing still!)* | **Leggings of Conviction `[item=280915]`** *(T1)*<br>**Virtuous Skirt `[item=226946]`** / **Senior Designer's Pantaloons `[item=11841]`** | `Legwraps of Gathering Flame` (`Barrow Deeps`) double to **`+88` Healing + `1%` Crit** on stationary turret fights — swap to `Lucid Slumber` on heavy movement bosses! |
| **Feet** | **Footwraps of Serenity `[item=278455]`** *(Council: +29 Heal, +18 Spi, +1% Crit)*<br>*Alt:* **Blackthorne Boots `[item=278501]`** *(+37 Heal, +11 Spi, **`+6%` Crit on `<25%` HP targets!**)* | **Premier Mooncloth Boots `[item=273443]`** *(Rare PvP 2pc!)*<br>**Virtuous Sandals `[item=226952]`** *(T0.5)* | `Blackthorne Boots` clutch-save low-HP tanks (`+6%` Crit → `Inspiration`!); Rare PvP Boots + Mantle = `+44` Heal 2pc! |
| **Rings** | **Astraea's Promise `[item=278498]`** *(+40 Heal, +14 Spi, +11 Int)*<br>**Warden's Signet of Resolve `[item=275983]`** *(Barrow Exalted: +39 Heal, +15 Spi)* | **Votive Ring `[item=278519]`** *(Bandalar)* / **Darkened Apotheosis Signet `[item=280213]`**<br>**Blessed Band of Light `[item=272407]`** *(Badge)* / **Fordring's Seal `[item=16058]`** | `Warden's Signet` is deterministic rep BiS; `Votive Ring` and `Blessed Band` are strong interim pairs. |
| **Main Hand** | **Fang of the Forlorn `[item=278223]`** *(+184 Heal, +13 Spi; `+18` Snowy bonus is INACTIVE in Hyjal/Barrow!)*<br>**Matron's Call `[item=278551]`** *(Onyxia: +184 Heal, +11 Spi, +5 Int + **Onyxia Whelpling proc!**)* | **Gift of the Elven Magi `[item=13360]`** *(Stratholme)*<br>**Lorespinner `[item=18491]`** *(DM East)* | **1H + Off-Hand beats ALL Phase 1 Staves** (including `Gallowsbough [278664]` `+184` Heal, 0 Spirit — AND the Phase 1 legendary staff **`Taldramir, the Whispering Wood [item=266153]`** `+188` Heal, `+40` Int, `+16` Spi + 720-heal/18s wisp proc, which trails `Fang/Matron's + Penelope's Rose/Despair's End` `+206–217` Heal + OH enchant unless its wisp proc is buffed!). |
| **Off-Hand** | **Penelope's Rose `[item=15805]`** *(Scholo quest: +22 Heal, +11 Int, +10 Spi)*<br>*Pure HPS:* **Despair's End `[item=278405]`** *(Nythus: +33 Heal, +13 Int, 0 Spi)*<br>*MP5:* **Lei of the Lifegiver `[item=19312]`** *(AV Exalted: +37 Heal, +5 MP5)* | **Penelope's Rose `[item=15805]`** *(`#1` Bandalar & `#1` Wild King!)*<br>**Lei of the Lifegiver `[item=19312]`** *(`#1` Council!)* | Off-hands also accept **`Enchant Off-Hand - Excellent Spirit [7660]` (`+12` Spi)** or **`Wisdom [7661]` (`+6` Int, `+5` Spi)** — pushing 1H+OH far ahead of 2H staves! |
| **Wand** | **Torch of Light `[item=279246]`** *(Enchanting BoE: +17 Heal, +11 Spi)*<br>*Raw HPS:* **Wand of Pale Light `[item=278305]`** *(Anara: +24 Heal)* / **Sorrow's Reflection `[item=278667]`** | **Wand of Eternal Light `[item=22254]`** *(BRD)*<br>**Ritssyn's Wand of Bad Mojo `[item=22408]`** *(all 3 `#1` deep dives!)* | Low stat budget slot; `Torch of Light` wins on Spirit synergy (`+11` Spi = `+2.75` Heal + regen). |

**Key Set Bonuses (`sim/priest/item_sets.go` & `tooltips.json`):**
- **Tier 1 — Vestments of Conviction (`set=2104`):** `2pc`: **`+10` Spirit `[sp=1300954]`** · `3pc`: **`-60s` Fear Ward CD (`3m → 2m`, `[sp=1301041]`)** · `4pc`: **`+26` Healing / `+9` SP `[sp=1301085]`** · **`5pc`: `-1.0s` `Prayer of Mending` & `Penance` CD (`10s → 9s`, `[sp=1301703]`)**! *(Note: 5pc is huge throughput if you hold 5 tokens, though Tailor `Truefaith Vestments` + `Circlet` / `Lucid Slumber` + T1 2pc Shoulders/Gloves is the standard Phase 1 BiS layout.)*
- **Rare PvP 2-Piece (`Lieutenant Commander's / Champion's Investiture`, `set=2075/2072`):** **`2pc`: `+44` Healing Power / `+15` SP `[sp=467550]`** — why `Megsy Megs` wore **Premier Mooncloth Mantle + Boots** to win FIVE Hyjal World `#1`s!
- **Tier 0.5 — Vestments of the Virtuous (`set=1675`):** `2pc`: `+8` All Res `[18679]` · `3pc`: **`+8` MP5 `[18378]`** · **`4pc`: `5%` chance on spellcast to restore `200` Mana `[450576]`** (`#1` Council wore 3pc Bracers/Mitts/Sandals for `+8` MP5!).

---

### Live Top-20 Trinket Meta & Zone Biome Discrepancy Analysis (`2026-12-30`)

> [!IMPORTANT]
> **MASSIVE GUIDE vs. LIVE TOP-20 DISCREPANCY — `Serenity Field`, `Royal Seal`, & Zone Biomes:**
> 1. **Wowhead's BiS Guide is Inverted vs. Live Parses:** Wowhead ranks `Darkmoon Card: Blue Dragon [19288]` + `Burst of Knowledge [11832]` as Phase 1 Raid BiS and demotes `Serenity Field [272439]` and `Royal Seal of Eldre'Thalas [18469]` to "Pre-Raid BiS". In **Live Top-20 logs (`n=440` parses across both raids)**, **`Serenity Field` is `#1` (`78.5%` Hyjal / `73.9%` Barrow)**, **`Royal Seal` is `#2` (`40.8%` Hyjal / `69.4%` Barrow)**, `Blue Dragon` is `#3` (`37.7%` / `27.8%`), and **`Burst of Knowledge` is a distant `#4` (`12.3%` Hyjal / `8.9%` Barrow)** because `0` Healing Power / `0` Spirit hurts raw throughput!
> 2. **Forever Zone Biome Tags Drive Raid-Specific Trinket Swaps (`db.json` `areaTypes`):**
>    - **Hyjal Summit (`zone=16597`)** = **`Forest/Grassland` (`1`) + `Mountainous` (`2`)** *(NOT `Snowy`!)* → **`Cleansed Vilebranch Icon [270276]` & `Jewel of the Guard Captain [270225]` TRIPLE to `+24` Healing/SP + `0.5%` Crit** (`30/260 = 11.5%` Hyjal combined & **4 Hyjal World `#1`s** vs **`0/180` in Barrow!**), and **`Second Wind [11819]` DOUBLES (`630 → 1,260` Mana)**!
>    - **The Barrow Deeps (`zone=16871`)** = **`Haunted` (`7`) + `Cavernous/Underground` (`8`)** → **Priest `Royal Seal of Eldre'Thalas [18469]` UNLOCKS `+16` SPIRIT (`[sp=1318480]`)** (feeding BOTH `Spiritual Guidance` +4 Heal AND `Meditation`/`Insight` regen!), skyrocketing its adoption from **`40.8%` → `69.4%`**!

| Rank | Trinket & Item ID | Exact Classic+ Forever Stats & Effect | Biome Bonus (`db.json`) | Hyjal 20m (`n=260`) | Barrow 10m (`n=180`) | Live Verdict |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **1** | **Serenity Field `[item=272439]`** | `+21` Heal, `+7` SP; **Use (`6m`):** `+72` Spirit for `15s` `[sp=1291103]` | None | **204 (78.5%)** | **133 (73.9%)** | **Undisputed `#1` Trinket (Both Raids).** `+72` Spirit doubles to **`+144` Spirit** during `Insight` (`+36` Heal + regen)! |
| **2** | **Royal Seal of Eldre'Thalas `[item=18469]`** | `+22` Heal, `+7` SP, `+15` NR *(Priest quest `[7504]`)* | **`+16` Spirit in Cavernous/Underground (Barrow!)** `[sp=1318480]` | **106 (40.8%)** | **125 (69.4%)** | **Barrow Deeps Mandatory BiS (`69.4%`!)**; elite static Healing Power stick in Hyjal (`#1` Bandalar, Stillwind, Gloomlurker, Nythus, Wild King!). |
| **3** | **Darkmoon Card: Blue Dragon `[item=19288]`** | `3%` proc on spellcast: **`+150` Spirit for `15s`** `[sp=23684]` *(feeds `Spiritual Guidance` +37.5 Heal & `Meditation`!)* | None | **98 (37.7%)** | **50 (27.8%)** | **Endurance BiS Pair (`>3:00` fights).** Hits `45%–50%` Top-20 on *Ala'ro*, *Stillwind*, *Council*, *Nythus*, *Wild King*, and wins `#1` *Sonya* & *Umbrinoth*! |
| **4** | **Burst of Knowledge `[item=11832]`** | `+8` MP5; **Use (`6m`):** `-150` Mana cost on all spells for `10s` `[sp=15646]` | None | **32 (12.3%)** | **16 (8.9%)** | **Niche Mana-Burn Swap.** Strong on *Time-Lost*, *Kathris*, *Sonya*, *Umbrinoth* (`5/20` each); loses to `Serenity`/`Royal Seal` on throughput. |
| **5** | **Second Wind `[item=11819]`** | `+15` Heal, `+5` SP; **Use (`15m`):** `630` Mana over `10s` `[sp=15604]` | **2× (`1,260` Mana) in Mountainous (Hyjal!)** | **24 (9.2%)** | **15 (8.3%)** | Solid Hyjal Mountainous sustain trinket (`1,260` Mana); downgrade in Barrow Deeps (`630` Mana only). |
| **6** | **Cleansed Vilebranch Icon `[item=270276]`** | `+8` Heal/SP, `+7` Crit Rating (`0.5%` Crit) | **3× (`+24` Heal/SP) in Forest (Hyjal!)** | **21 (8.1%)** | **0 (0.0%)** | **Secret Hyjal Throughput Tech!** Won **4 Hyjal World `#1`s** (*Time-Lost*, *Priestess*, *Ala'ro*, *Gharalis*)! Never wear in Barrow Deeps. |
| **7** | **Mindtap Talisman `[item=18371]`** | `+6` MP5; **Use (`7m`):** `1,250` Mana over `10s` (`-60` Int for `2m`) `[sp=1302205]` | None | **16 (6.2%)** | **15 (8.3%)** | Budget sustain swap when missing `Blue Dragon` (`#1` Amethrax). |
| **8** | **Jewel of the Guard Captain `[item=270225]`** | `+8` Heal/SP, `+7` Crit Rating (`0.5%` Crit) | **3× (`+24` Heal/SP) in Forest (Hyjal!)** | **9 (3.5%)** | **0 (0.0%)** | Mirror of `Cleansed Vilebranch Icon` — stacks with it in Hyjal Forest! |
| **9** | **Blessed Prayer Beads `[item=19990]`** | `+11` Heal, `+4` SP, `+7` SR; **Use (`5m`):** `583–713` instant heal usable while Silenced `[sp=24354]` | None | **2 (0.8%)** | **5 (2.8%)** | Niche Silence-breaker heal (Priest quest trinket). |
| **10** | **Dormant Heart of the Mountain `[item=249473]`** | `+7` Fire/Frost/Nature/Shadow Res; **Equip:** `Greater Heal` grants `+40` Heal for 15s `[sp=1249118]` | None | **2 (0.8%)** | **1 (0.6%)** | Only viable in `Greater Heal`-spam builds (`17/34/0` tank duty); dead in `Renew`/`PoM` meta. |

---

## 5. Enchants, Weapon Imbues & Consumables

### Slot-by-Slot Enchants (Guide vs. Live `#1` Reality Check)

> [!IMPORTANT]
> **Two Enchant Discrepancies Caught by Live `#1` Deep-Dives:**
> 1. **Head, Chest, Hands & Legs — Throughput Kits Over Pure Spirit:** Wowhead recommends `Lesser Arcanum of Voracity (+8 Spirit)` on Head/Legs and `Enchant Chest - Greater Stats (+4 All Stats)`. In reality, **ALL 3 `#1` deep dives** prioritize **`Arcanum of Focus (+8 Healing/SP, ench=2544)`** on Head (and Legs) plus **`Mystic Rugged Armor Kit (+6 SP & +40 Armor, ench=8492)`** on Hands/Chest/Legs/Feet for direct throughput!
> 2. **Weapon Enchant — `Insight [8216]` vs. `+55 Healing Power [2505]`:** **`Enchant Weapon - Insight [ench=8216]`** (`35%` proc, `45s` ICD → **`+100%` Spirit for `10s` `[sp=1299796]`**, averaging `21%–26%` uptime!) is the Phase 1 raid workhorse (`#1` Council `25.66%` uptime, `#1` Wild King `20.96%` uptime) because doubling `~430` Spirit adds **`+108` Healing Power** AND **`+134` in-cast MP5** simultaneously! On sub-`2m` burst kills with multiple `Innervates`, **`Enchant Weapon - Healing Power [ench=2505]` (`+55` Heal)** wins raw HPS (`#1` Bandalar `93.8s`)! *(Avoid `Enchant Weapon - Revelation [8217]` on Holy Priest — Renew/PoM/PW:S do not benefit reliably vs Insight's massive Spirit-double.)*

| Slot | Phase 1 BiS Enchant | Enchant / Spell ID | Stat Gain & Live `#1` Verification |
| :--- | :--- | :---: | :--- |
| **1H Weapon** | **Enchant Weapon - Insight** *(Default / `>2m` Fights)*<br>*Burst / Innervate-Fed:* **Enchant Weapon - Healing Power** | `ench=8216` (`[sp=1299796]`)<br>`ench=2505` (`[sp=22748]`) | **Insight (`8216`):** `35%` proc, `45s` ICD, `+100%` Spirit `10s` (**2/3 `#1` deep dives**: `21%–26%` uptime!).<br>**+55 Healing (`2505`):** Raid drop; `#1` Bandalar (`93.8s` sprint w/ 2× Innervate). |
| **2H Staff** *(if used)* | **Enchant Weapon - Insight** *or* **Mighty Healing Power** | `ench=8216` / `ench=8212` (`[sp=1248636]`) | `Mighty Healing Power` = `+100` Heal, `+34` SP (expensive; 1H + OH still wins). |
| **Off-Hand** | **Enchant Off-Hand - Excellent Spirit** *(BiS)*<br>*Budget / Live `#1`:* **Enchant Off-Hand - Wisdom** | `ench=7660` (`[sp=1219578]`)<br>`ench=7661` (`[sp=1219579]`) | **Excellent Spirit (`7660`):** `+12` Spirit (requires 2 Nexus Crystals).<br>**Wisdom (`7661`):** `+6` Int, `+5` Spirit (**3/3 `#1` deep dives**!). |
| **Head** | **Arcanum of Focus `[item=18330]`** *(Throughput BiS)*<br>*Sustain Alt:* **Lesser Arcanum of Voracity `[item=11649]`** | `ench=2544` (`[sp=22843]`)<br>`ench=1510` (`[sp=15405]`) | **`+8` Healing & SP (`2544`)** (**3/3 `#1` deep dives!**) vs `+8` Spirit (`1510`). |
| **Neck** | **Enchant Necklace - Healing Power** | `ench=8219` (`[sp=1249058]`) | **`+11` Healing, `+4` SP** (**3/3 `#1` deep dives** — mandatory new Forever enchant!). |
| **Shoulders** | **Chromatic Mantle of the Dawn `[item=18182]`** | `ench=2488` (`[sp=22599]`) | `+5` All Resistances (Argent Dawn Exalted; only Phase 1 shoulder enchant). |
| **Back** | **Enchant Cloak - Greater Resistance** | `ench=1888` (`[sp=20014]`) | `+5` All Resistances (`#1` Council). |
| **Chest** | **Mystic Rugged Armor Kit `[item=252487]`** *(Throughput)*<br>*Balanced:* **Enchant Chest - Greater Stats** *(or `+10` Int)* | `ench=8492` (`[sp=1254770]`)<br>`ench=1891` (`[sp=20025]`) | `+6` SP + `+40` Armor (**2/3 `#1` deep dives!**) or `+4` All Stats (`#1` Council). |
| **Wrists** | **Enchant Bracer - Healing Power** *(budget: Lesser Healing)* | `ench=2566` (`[sp=23802]`)<br>*Budget:* `ench=8209` (`[sp=1248498]`) | **`+24` Healing, `+8` SP** (**3/3 `#1` deep dives!**); budget `+16` Heal (`8209`). |
| **Hands** | **Mystic Rugged Armor Kit `[item=252487]`** *or* **Minor Haste** | `ench=8492` / `ench=931` (`[sp=13948]`) | **`+6` SP + `+40` Armor** (**3/3 `#1` deep dives!**) or `+1%` Cast Speed (`931`). *(Note: `+35` Healing Gloves `[2617]` is Phase 2 / unavailable in P1!)* |
| **Legs** | **Arcanum of Focus `[item=18330]`** *or* **Mystic Rugged Armor Kit** | `ench=2544` / `ench=8492` | `+8` Healing/SP (`#1` Council) or `+6` SP + `+40` Armor (`#1` Bandalar & `#1` Wild King). |
| **Feet** | **Enchant Boots - Speed** *(Movement BiS)*<br>*Throughput Alt:* **Mystic Rugged Armor Kit `[item=252487]`** | `ench=8737` (`[sp=1328948]`)<br>`ench=8492` (`[sp=1254770]`) | **`+8%` Run Speed (`8737`)** (**2/3 `#1` deep dives** — vital for cloth survivability/repositioning!) or `+6` SP + `+40` Armor (`#1` Council). |

### Weapon Imbues & Consumables (Verified Stacking & `#1` Buff Audit)

Classic+ Forever allows **1 Flask + 1 Elixir per `groupKey` + 1 Stat Food/Tea + 1 Rum + 1 Weapon Oil** simultaneously! See [Consumables & Enchants](../mechanics/consumables-and-enchants.md).

> [!CAUTION]
> **Sim Preset Consumable Bug:** `holy_testing.build.json` equips **three mutually-exclusive `groupKey=290/0` elixirs** simultaneously (`Elixir of the Grizzly`, `Elixir of the Owl`, `Elixir of Sages`) plus inferior `Sunny Tea [249869]`. In-game, you can only hold **ONE `groupKey=290/0` Crit Elixir** (`Elixir of the Whale` OR `Elixir of the Owl` OR budget `Elixir of the Mongoose`) alongside **`Greater Cleric's Elixir` (`135/126`)**, **`Greater Mageblood Elixir` (`85/0`)**, and **`Elixir of Greater Fortitude` (`34/0`)**!

| Category | Phase 1 BiS Consumable | Exact Item / Buff ID | Effect & Guide vs. Live `#1` Audit Notes |
| :--- | :--- | :---: | :--- |
| **Flask** | **Flask of Distilled Wisdom** | `[item=13511]` / **`[sp=17627]`** | **`+2,000` Max Mana** (2 hrs, persists through death). **3/3 `#1` deep dives!** *(NEVER drink `Flask of Supreme Power [17628]` — gives `+150` Spell Damage ONLY, `0` Healing Power!)* |
| **Weapon Oil** | **Lesser Mana Oil** | `[item=20747]` / `[sp=25120]` | **`+10` MP5, `+20` Healing Power** (30 min, persists through death). **3/3 `#1` deep dives!** *(Replaces `Lesser Wizard Oil`; `Brilliant Mana Oil [20748]` is Phase 2 / unavailable in P1.)* |
| **Crit Elixir** *(group `290/0` — pick 1!)* | **Elixir of the Whale** *(Holy BiS)*<br>**Elixir of the Owl** *(Int Alt)*<br>**Elixir of the Mongoose** *(Budget Meta)* | `[item=250348]` / `[sp=1250981]`<br>`[item=250337]` / `[sp=1250940]`<br>`[item=13452]` / **`[sp=17538]`** | **Whale:** **`+25` Spirit + `+2%` ALL Crit** (scales `Spiritual Guidance` & `Meditation`!).<br>**Mongoose (`17538`):** `+25` Agi + **`+2%` ALL Crit (INCLUDES HEAL CRIT in Forever!)** — **all 3 `#1` deep dives** ran Mongoose as the cheap `+2%` crit standard! |
| **Healing Elixir** *(group `135/126`)* | **Greater Cleric's Elixir** | `[item=250333]` / **`[sp=1250926]`** | **`+40` Healing Power** (1 hr) — stacks with Crit elixir & Mageblood! Mandatory for progression & parsing. |
| **MP5 Elixir** *(group `85/0`)* | **Greater Mageblood Elixir** | `[item=250341]` / **`[sp=1250948]`** | **`+20` MP5** (1 hr) — stacks with Crit elixir & Greater Cleric's! |
| **HP Elixir** *(group `34/0`)* | **Elixir of Greater Fortitude** | `[item=250335]` / **`[sp=1250931]`** | **`+400` Max HP** (1 hr) — worn by `#1` Bandalar; stacks with all 3 healing elixirs above! |
| **Stat Tea / Food** | **Sage's Tea** *(BiS Healing)*<br>*Sustain Alt:* **Wicked Smoothie** | `[item=249870]` / **`[sp=1249927]`**<br>`[item=249876]` / `[sp=1249919]` | **Sage's Tea (`Well Fed [1249927]`):** **`+44` Healing Power** (15 min) — **3/3 `#1` deep dives!**<br>*Audit Rule:* Always check exact `sp=`! **`Well Fed XP Boost [sp=1243969]`** gives **`0` combat stats**! |
| **Alcohol** *(group `Rum`)* | **Kreeg's Stout Beatdown** | `[item=18284]` / `[sp=22790]` | **`+25` Spirit, `-5` Int** (15 min) — strong net gain for Holy (`+6.25` Heal + `+7.8` in-cast MP5). |
| **Combat Potion** *(`2m` CD)* | **Major Mana Potion**<br>*Sub-90s Burst:* **Major Mender's Potion** | `[item=13444]` / **`[sp=17531]`**<br>`[item=250949]` / `[sp=1251948]` | **Major Mana (`17531`):** `1,350–2,250` Mana (**3/3 `#1` deep dives!**).<br>**Major Mender's:** `+88` Healing for `30s` (only on `<90s` zero-mana-stress kills). |
| **Rune** *(separate `2m` CD)* | **Dark Rune / Demonic Rune** | `[item=20520]` (`[sp=27869]`)<br>`[item=12662]` (`[sp=16666]`) | **`900–1,500` Mana** for `600–1,000` self-Shadow dmg (independent CD from Mana Potions!). Offset self-damage effortlessly via `Holy Binding`! |

---

## 6. Boss-by-Boss Top-20 Meta, Benchmarks & Tips/Tricks

### Hyjal Summit (20-Man — All 13 Bosses, `2026-12-30` Live Top-20)

*Zone Biome Tags: **`Forest/Grassland` (`1`) + `Mountainous` (`2`)** → `Cleansed Vilebranch Icon` & `Jewel of the Guard Captain` TRIPLE (`+24` Heal + `0.5%` Crit), `Second Wind` DOUBLES (`1,260` Mana), `Royal Seal` gets NO Cavernous Spirit, `Fang of the Forlorn` gets NO Snowy bonus.*

| # | Boss (`ID`) | `#1` HPS | Top-20 Med HPS | Med Kill | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3 / 20`) | Holy Priest Fight-Specific Tips, Assignments & Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Bandalar, Summit Guardian** (`3337`) | **1,548.6** | **1,162.5** | `2:50` | `17/34/0` (55%)<br>`20/31/0` (20%) | `Serenity Field` (15)<br>`Royal Seal` (7)<br>`Blue Dragon` (6) | **#1 Deep-Dive Blueprint (`93.8s`, `20/31/0` Thru):** `Renew R9` (36.3%, `17.3 CPM`) + `PoM` (24.9%, `5.8 CPM`) + `PW:S` (15.9%, `7.0 CPM`) + `PoH` (14.0%) + `FH` (`0` GH!). High constant raid pulse makes `Renew` + `PoM` + `PW:S` explode; `17/34/0` is popular on slower `2:50` kills for `Inner Focus` PoH + mana sustain. |
| 2 | **Ancient of Decay** (`3344`) | **1,023.5** | **924.8** | `1:32` | `20/31/0` (50%)<br>`17/34/0` (25%) | `Serenity Field` (16)<br>`Royal Seal` (12)<br>`Blue Dragon` (7) | Fast `1:32` burn with heavy Disease/Poison splash. Pre-cast **`Abolish Disease [552]`** on priority targets while keeping `PoM` bouncing on melee and blanketing `Renew R9` + `PoH R4` during decay bursts — burn your entire mana bar aggressively! |
| 3 | **Time-Lost Battalion** (`3339`) | **1,327.3** | **966.7** | `2:26` | **`20/31/0` (80%!)**<br>`19/32/0` (10%) | `Serenity Field` (16)<br>`Royal Seal` (8)<br>`Burst` / `Blue Dragon` (5) | **#1 `Cleansed Vilebranch Icon` Forest Showcase!** Massive multi-mob add damage + **heavy Magic dispel load (`Fel Kindling` etc.)** — own **`Dispel Magic [988]`** immediately! Keep **`Inner Fire [10952]`** up (`100%`) and press **`Fade [586]`** the millisecond newly spawned adds run toward healers! |
| 4 | **Sylvestris and Stormwraith** (`3340`) | **1,102.4** | **986.9** | `2:30` | `20/31/0` (50%)<br>`17/34/0` (25%) | `Serenity Field` (18!)<br>`Royal Seal` (10)<br>`Blue Dragon` (6) | **HOLY PRIEST `#1` HEALER OVERALL (`986.9` beats Resto Druid `984.2`!)** — split-boss movement (`Ruination`) + spread damage is tailor-made for instant **`Renew R9`**, **`Soul Warding PW:S`**, and **`PoM`** bouncing while running! Use **`Speed [8737]`** boots + **`Holy Binding`** on Flash Heals during movement transitions. |
| 5 | **Priestess of the Eclipse** (`3341`) | **1,120.3** | **1,011.8** | `1:41` | `20/31/0` (50%)<br>`17/34/0` / `19/32/0` (20%) | `Serenity Field` (19!!)<br>`Royal Seal` / `Blue Dragon` (8) | **95% of Top-20 wear `Serenity Field`!** Short `1:41` high-throughput burst (`#1` ran `Serenity Field` + `Cleansed Vilebranch Icon`). Pre-shield eclipse spikes with `Soul Warding PW:S`, keep `PoM` on CD, and fire `PoH R4` on damaged caster/melee parties. |
| 6 | **The Restoration of Ala'ro** (`3342`) | **1,264.7** | **1,003.7** | `3:59` | `20/31/0` (50%)<br>`17/34/0` (40%) | `Serenity Field` (15)<br>`Blue Dragon` (10)<br>`Burst` / `Royal` (4) | **NPC Heal Check (`#4/5` healer median; `#1` won in `17/34/0` w/ `Icon` + `Blue Dragon`!).** **If assigned Ala'ro NPC healing**, **`17/34/0` or `20/31/0` General (`Divine Fury 5/5`)** shines: chain **`Greater Heal R2–R4`** (`100%` SP, `0%` OH on the NPC!) while weaving `Renew R9` + `PoM` on the raid/adds, and **`Fade [586]`** on add waves! |
| 7 | **Tracker Stillwind** (`3343`) | **1,255.8** | **1,130.6** | `3:43` | `20/31/0` (60%)<br>`17/34/0` (25%) | `Serenity Field` (17)<br>`Blue Dragon` (9)<br>`Royal Seal` (7) | High-damage `3:43` sustained fight + trap/snare dispels. Immediately **`Dispel Magic [988]`** Freezing/Magic debuffs on tanks/healers, pair **`Serenity Field` + `Blue Dragon`** (`45%` Top-20), keep `PoM` at `5+ CPM`, and cycle `Mana Pot + Dark Rune` twice. |
| 8 | **Old Gloomlurker** (`3338`) | **1,414.3** | **1,273.7** | `2:08` | `20/31/0` (55%)<br>`17/34/0` (30%) | `Serenity Field` (15)<br>`Royal Seal` (10)<br>`Blue Dragon` (6) | **Highest Hyjal Median HPS Boss (`1,273.7`)!** Relentless 2-minute raid AoE: `PoM` bounces all 5 charges within seconds (`5.5+ CPM`), **`Prayer of Healing R4`** hits 5–6+ targets with near-`0%` overheal, and `Renew R9` + `PW:S` fill every gap. |
| 9 | **Gharalis the Abyssal** (`3345`) | **1,401.4** | **1,215.8** | `2:27` | `20/31/0` (65%)<br>`17/34/0` (20%) | `Serenity Field` (15)<br>`Royal Seal` (9)<br>`Blue Dragon` (5) | **Fear Boss + Heavy Raid AoE (`#1` ran `Icon` + `Serenity Field`)!** Pre-apply **`Fear Ward [6346]`** on Main Tank AND self/co-healer (T1 3pc `2m` CD lets you re-ward mid-fight!); Undead save **`WotF [7744]`** so you NEVER miss a `PoH` / `PoM` cycle during fear bursts! |
| 10 | **Kathris the Haunted** (`3346`) | **1,231.0** | **980.8** | `2:27` | **`20/31/0` (85%!!)**<br>*(3-way tie 5%)* | `Serenity Field` (12)<br>`Royal Seal` (11)<br>`Blue Dragon` (8) | **Highest `20/31/0` Dominance in Phase 1 (`85%`!)** — Soul Tethers, Shadow AoE, Fear, and heavy forced movement make instant **`Soul Warding PW:S` + `Renew R9` + `PoM`** mandatory! Maintain **`Prayer of Shadow Protection [27683]`** (`100%`) and pre-ward Fear. |
| 11 | **Council of Thorns** (`3347`) | **1,117.3** | **1,032.1** | `3:48` | `20/31/0` (65%)<br>`19/32/0` (15%) | `Serenity Field` (15)<br>`Blue Dragon` (9)<br>`Royal Seal` (5) | **#1 Deep-Dive Blueprint (`155.9s`, `20/31/0` Gen, `Dark Dawns`):** `PoM` (30.7%, `5.0 CPM`) + **`PoH R4` (25.3%, `5.64` hits/cast!)** + `Renew R9` (16.9%) + `PW:S` (16.7%, `6.9 CPM`) + **`9× Dispel Magic`** + `Dark Sacrifice` + `Blue Dragon` + `Insight` (`25.7%` uptime)! Prioritize dispels & multi-tank `PW:S`/`PoM`. |
| 12 | **Nythus the Dreambound** (`3348`) | **1,415.9** | **1,139.2** | `4:25` | `17/34/0` (50%)<br>`20/31/0` (45%) | `Serenity Field` (17)<br>`Blue Dragon` (9)<br>`Royal Seal` (7) | **4:25 Endurance & `Unstable Dream` (`+1000%` Mana Regen) Check!** During **`Unstable Dream`**, dump **MAX-RANK `Prayer of Healing R4` + `Renew R9` + `Flash Heal R7`** (NEVER waste free-mana windows on downranked Renew R7!). Watch for lethal `Crushing Embrace` — and if killed, immediately heal for 15s in `Spirit of Redemption`! |
| 13 | **The Wild King** (`3349`) | **1,413.3** | **988.1** | `4:46` | `20/31/0` (50%)<br>`17/34/0` (45%) | `Serenity Field` (14)<br>`Blue Dragon` (10)<br>`Royal Seal` (8) | **#1 Deep-Dive Blueprint (`191.0s`, `20/31/0` Thru, `Megsy Megs` — within `-8` HPS of Resto Druid!):** `Renew R9` (**42.8%**, `15.7 CPM`, `10.4%` OH!) + `PoM` (25.7%, `5.0 CPM`) + `PoH R4` (12.5%, **`6.29` hits/cast!**) + `FH R7` (10.7%) + `PW:S` (5.4%) + **`Divine Grace`** + `Insight` (`21%` uptime)! Pre-`Fear Ward` for `Dreadful Screech` and keep `Blue Dragon` + `Mana Pot/Rune` cycling on `4:46` median kills! |

---

### The Barrow Deeps (10-Man — All 9 Bosses, `2026-12-30` Live Top-20)

*Zone Biome Tags: **`Haunted` (`7`) + `Cavernous/Underground` (`8`)** → **Priest `Royal Seal of Eldre'Thalas [18469]` UNLOCKS `+16` SPIRIT (`[sp=1318480]`)** (`69.4%` Top-20 adoption!). `Vilebranch Icon` / `Jewel` / `Second Wind` receive NO biome bonuses here.*

| # | Boss (`ID`) | `#1` HPS | Top-20 Med HPS | Med Kill | Dominant Talents (`Top 2`) | Top Trinkets (`Top 3 / 20`) | Holy Priest Fight-Specific Tips, Assignments & Cheese |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Well of Sorrow** (`3483`) | **1,826.2** | **1,695.5** | `3:02` | **`17/34/0` (65%!)**<br>`19/32/0` (15%) | `Serenity Field` (17)<br>`Royal Seal` (13)<br>`Blue Dragon` (6) | **Highest HPS Encounter in Phase 1 (`1,826.2` `#1` — only `-32` HPS behind Resto Druid!)** Relentless raid-wide AoE + dispels. **`Prayer of Healing R4`** covers **50% of the 10m raid per cast** (alternate Group 1 ↔ Group 2!), keep `PoM` on 10s CD (`~5` instant bounces!), and `17/34/0` (`Inner Focus` PoH + `Holy Spec 5/5` + `Litany 2/2`) shines here (though `#1` won in `20/31/0`!). |
| 2 | **Khalith the Dreadspinner** (`3489`) | **1,137.8** | **1,069.7** | `2:50` | `17/34/0` (45%)<br>`20/31/0` (35%) | `Royal Seal` (16)<br>`Serenity Field` (16)<br>`Blue Dragon` (4) | Dual-boss (`Arrax` + `Khalith`) + **`Fixate → Coiled Gallows`**. Stay spread at max range; pre-shield (`PW:S`) fixated/webbed raiders, keep `PoM` bouncing on melee/tanks, and weave direct `Flash Heal`/`Greater Heal` to maintain `Inspiration` (`+25%` armor) on the solo tank! |
| 3 | **Amethrax** (`3484`) | **1,213.9** | **1,096.0** | `1:57` | `20/31/0` (60%)<br>`17/34/0` (35%) | `Royal Seal` (14)<br>`Serenity Field` (14)<br>`Blue Dragon` (7) | Sustained 10-man tank + raid cleave (`1:57` med; top guilds solo-tank Bosses 1–8). Keep `Renew R9` + `Inspiration` rolling on the solo tank, bounce `PoM` on CD, and blanket `PoH R4` on the melee group after cleave pulses. *(On farm clears with low raid damage, weave `Holy Fire`/`Smite` instead of wanding!)* |
| 4 | **Elder Tangleclaw** (`3486`) | **1,111.8** | **1,007.2** | `1:52` | `20/31/0` (45%)<br>`19/32/0` (25%) | `Royal Seal` (15)<br>`Serenity Field` (14)<br>`Blue Dragon` (5) | Fast `1:52` tank-spike + raid AoE (`#1` won in `19/32/0`!). Pair `Royal Seal` (`+16` Cavernous Spirit) + `Serenity Field`, pre-shield tank bursts with `Soul Warding PW:S`, and pump `PoM` + `PoH R4` aggressively. |
| 5 | **Chillhowl** (`3491`) | **1,266.1** | **1,094.9** | `1:20` | `20/31/0` (60%)<br>`17/34/0` / `19/32/0` (20%) | `Serenity Field` (14)<br>`Royal Seal` (11)<br>`Blue Dragon` (8) | Intense `1:20` Frost AoE sprint — burn 100% of your mana bar! Pre-shield squishies before Frost pulses, fire **`PoH R4`** across Group 1 & Group 2 back-to-back, and cast `PoM` on cooldown (`8` casts in 80s!). |
| 6 | **Torment of the Sayaad** (`3485`) | **1,259.6** | **1,126.2** | `1:45` | `20/31/0` (50%)<br>`17/34/0` (30%) | `Serenity Field` (17)<br>`Royal Seal` (13)<br>`Blue Dragon` (5) | Heavy multi-target AoE + **Magic CC/Charm dispels (`Hammer of Justice`, etc.)**! Own **`Dispel Magic [988]`** immediately so your co-healer never sits in a 6s stun; use **`Fear Ward`** / **`WotF`** to prevent healing blackouts, and maintain **`Inspiration`** on the tank via `Flash Heal` / `Greater Heal`! |
| 7 | **Del'lynar Songwood** (`3487`) | **1,031.7** | **861.3** | `2:28` | `20/31/0` (45%)<br>`17/34/0` (30%) | `Royal Seal` (16)<br>`Serenity Field` (15)<br>`Blue Dragon` (4) | Heavy positional dodging (`Inexorable Advance` waves). **Run `Enchant Boots - Speed [8737]`**; leverage instant **`Renew R9` + `PoM` + `Soul Warding PW:S`** while running waves, and never get caught mid-`PoH` cast inside lethal waves! |
| 8 | **Sonya Darkhallow** (`3490`) | **979.0** | **890.4** | `4:27` | `20/31/0` (50%)<br>`17/34/0` (20%) | `Royal Seal` (11)<br>`Serenity Field` (11)<br>`Blue Dragon` (8) | **`4:27` Endurance + Lethal `Forceful Kick → Shadow Strike` Tank-Busters & `Fan of Knives`!** Maintain **`Prayer of Shadow Protection [27683]`** (`100%`), keep **`Inspiration` (`+25%` armor)** up on MT, pre-shield `Fan of Knives` / `Shadow Strike`, LoS Effigy pillars cleanly without losing MT LoS, and swap in **`Blue Dragon`** (`40%` Top-20) or **`Burst`** (`25%`) + `Insight [8216]`! |
| 9 | **Umbrinoth** (`3488`) | **1,056.2** | **948.3** | **`7:52`** | `20/31/0` (65%)<br>`17/34/0` (25%) | `Royal Seal` (16)<br>`Serenity Field` (15)<br>`Burst` (5) / `Blue Dragon` (3) | **Ultimate `8:00` Endurance Marathon (`2,500+` Raid DTPS; top guilds run 3 Healers)!** Mandatory sustain kit: **`Insight [8216]`**, **`Royal Seal` (`+16` Cavernous Spirit)** + **`Blue Dragon` / `Serenity Field` / `Burst`**, **`Renew R7 [10927]`** (`100%` SP coeff, `-103` Mana!) mixed with `R9`, **`Greater Heal R2 [10963]`** for efficient tank `Inspiration`, **`PoH R4`** on **Fel Imp** waves (`1:31` & `6:25`) with **`Fade [586]`** ready, and **4× Major Mana Potions + 4× Dark/Demonic Runes** on strict `2m` CD! |

---

## 7. Weekly Raid-Audit Red Flags (`0.01s` Log Checklist)

Future raid analysts reviewing a Holy Priest combat log MUST audit these **11 concrete, high-signal failure modes**:

1. **Low `Prayer of Mending [sp=1240827]` CPM (`<4.2 CPM`) OR Premature Recasting (`<3.5` Hits/Cast):**
   - `#1` Holy Priests maintain **`5.0–5.8 CPM`** (`4.3–4.6` hits/cast, `25%–31%` of total healing!). Flag anyone casting PoM every `18–25s` (`<3.5 CPM` throws away `150+` HPS for `292` Mana!), OR recasting PoM within `1–2` bounces while charges are still actively jumping (`priest_test.go`: recasting wipes remaining charges!).
2. **`Spirit of Redemption [sp=20711]`/`[27827]` WCL Death-Logging Trap & Angel-AFK Check:**
   - **Never misread a WCL `KB: None` death row!** Check `15.0s` BEFORE every `Spirit of Redemption` expiry timestamp to locate the true lethal event (and avoid double-counting when WCL logs both the lethal hit and expiry!).
   - Inspect cast timestamps during the `15.0s` angel window: flag any Priest who stood **AFK for `5–15s` in Spirit form** instead of firing `5–10` free `PoH R4`/`GH R4`/`FH R7` casts!
3. **Starving Tank `Inspiration [sp=14893]` (`+25%` Armor) via Pure-Renew Spam:**
   - **`Renew` crits do NOT proc `Inspiration`!** On heavy melee tank bosses (*Khalith*, *Amethrax*, *Torment*, *Sonya*, *Council*, *The Wild King*), cross-check `Inspiration` uptime on the Main Tank. If the Priest cast `0` `Flash Heal` / `Greater Heal` on the MT during lethal tank windows, prescribe weaving direct heals (`GH R2` / `FH R7`)!
4. **Under-Using `Soul Warding PW:S [sp=10901]` in `20/31/0` (OR Running `17/34/0` While Trying to Shield-Spam):**
   - In `20/31/0` (`Soul Warding`), `PW:S R10` costs **`150` Mana (`0s` CD, `8.24 HPM`)** — `#1` parses cast `3.5–7.0 CPM` (`5%–17%` of healing). Flag `20/31/0` Priests with `<1.5 CPM` PW:S (wasting 4 Disc points!) — AND conversely flag `17/34/0` Priests casting `500`-Mana `4s`-CD shields (`<2.5 HPM`) or stepping on a co-healing [Discipline Priest](./priest-discipline.md)'s `Weakened Soul`!
5. **Downranking Traps (`Heal R4 [sp=6064]` / `Renew R1–R6` / `GH R1` Spam OR `R7 Renew` During Free-Mana Windows):**
   - Flag ANY **`Heal R4 [6064]`** (`55%` SP penalty — broken sim APL trap!) or `Lesser Heal` casts used for actual healing (R1 `Lesser Heal [2050]` is ONLY valid for moving a stuck PoM!).
   - On *Nythus* (`Unstable Dream` `+1000%` mana regen) or during `Innervate`, flag casting downranked `Renew R7` / `GH R2` instead of max-rank **`PoH R4 [10961]` / `Renew R9 [10929]` / `FH R7 [10917]`**!
6. **Missed `Prayer of Healing [sp=10961]` Value (`<3.5` Hits/Cast OR `0` Casts on AoE Bosses):**
   - Remember Forever `PoH` targets **ANY raid party within 40 yds of the target** and **hits party pets uncapped** (`#1` parses average **`5.0–6.3` hits/cast**!). Flag `0` PoH casts on *Old Gloomlurker*, *Council*, *The Wild King*, *Well of Sorrow*, *Chillhowl*, or *Umbrinoth* imp waves, OR `>45%` overheal from casting PoH into healthy groups.
7. **Post-Death Raid-Buff & `Inner Fire [sp=10952]` Blackouts:**
   - Check buff uptimes across EVERY boss after a death! Flag **`0%` `Inner Fire [10952]`** (missing `+1,395` Armor routinely turns survivable add melee hits into one-shots!), or forgetting to re-apply **`Prayer of Spirit [27681]`** (costs `~40+` Spirit = lost Healing Power + MP5!) and **`Prayer of Fortitude [21564]`** after dying!
8. **Zero `Dispel Magic [sp=988]` / `Abolish Disease [sp=552]` Ownership & Unused `Fade [sp=586]`:**
   - Compare dispel counts against co-healers on *Time-Lost Battalion*, *Council of Thorns* (`#1`: `9` dispels!), *Tracker Stillwind*, *Well of Sorrow*, and *Torment of the Sayaad*. Flag `0` dispels when raiders sit in Magic stuns/DoTs, AND flag dying to add melee threat with **`0` `Fade [586]` casts**!
9. **Late / Unused Mana Cooldowns (`Major Mana Potion`, `Dark/Demonic Rune`, `Serenity`, `Dark Sacrifice`):**
   - Check exact timestamps of **`Restore Mana [sp=17531]`** AND **`Dark Rune [sp=27869]` / `Demonic Rune [sp=16666]`** (`0` Runes is an instant red flag on `>2:30` fights!). Waiting until `<20%` Mana forfeits an entire extra `2m` cycle. Also audit **`Serenity [1291103]`**, Undead **`Dark Sacrifice [1277328]`**, Human **`Divine Grace [1277378]`**, and `17/34/0` **`Inner Focus [14751]`** usage!
10. **Wrong Flask, Missing Stat Food (`sp=`), Unstacked Elixirs, or Biome-Mismatched Trinkets:**
    - Verify **`Distilled Wisdom [sp=17627]`** (`Flask of Supreme Power [17628]` gives `0` Healing Power!), **`Well Fed [sp=1249927]`** (`Sage's Tea +44` Heal — NOT just `Well Fed XP Boost [sp=1243969]`!), **`Lesser Mana Oil`** on weapon, and stacked elixirs (`Greater Cleric's [1250926]` + `Greater Mageblood [1250948]` + Crit elixir `Whale [1250981]` / `Mongoose [17538]`).
    - Flag wearing `Cleansed Vilebranch Icon [270276]` / `Second Wind [11819]` inside **The Barrow Deeps** instead of **`Royal Seal of Eldre'Thalas [18469]`** (`+16` Cavernous Spirit!), or skipping `Enchant Weapon - Insight [8216]` on `>3:00` endurance bosses!
11. **Talent Misallocations (`0/1 Soul Warding` in `20/31/0`, `4/5 Spiritual Guidance`, or Copying Sim `16/35/0`):**
    - Verify **`Spiritual Guidance 5/5`** (moving 1 pt from `Litany 2→1` into `Spiritual Guidance 4→5` is instant free `~22` Healing Power!), **`Mental Agility 3/3`** in `20/31/0` (prioritized over `Inner Focus` by all `#1` logs), and **`Prayer of Mending 1/1`** (`100%` mandatory!). Also flag **clicking elixirs mid-combat** (causing multi-second healing gaps) or **wanding `20%+` of boss GCDs** instead of weaving `Holy Fire`/`Smite`/`SW:P` during downtime!
