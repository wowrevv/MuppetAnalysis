# Maes Tro — Holy Priest Comprehensive Raid Log Review
**Report:** `GDajkbXBRAv4wfgd` — *The Barrow Deeps* (Zone 3003, 10-Man, Classic+ Forever `1.60.1`)  
**Player:** **Maes Tro** (Source ID `6` | Human Priest — Holy `17 / 34 / 0` | Item Level `62`)  
**Scope:** All 8 Boss Kills (`22:42` boss combat, 0 wipes; Umbrinoth not attempted) + All 34 Trash Pulls (`29:13` trash combat; `1:18:07` first trash pull to Sonya kill; `1:12:13` Well pull to Sonya kill)  
**Benchmarks:** Zone 3003 Live Top-20 Meta (`2026-12-30`, `n=180` Holy Priest parses), Rank `#1` Holy Priests on all 8 bosses, **#1 Speed Guild Progress** (`KZ3RCLbBNnmYaAkW`, `49:44` 8-boss pace, Holy Priest **Feyo One**), and **#2 Speed Guild Vexillum** (`XdPGRn9xVkhftjcW`, `52:12` 8-boss pace, Holy Priest **Milli White** & Resto Druid **Momoh Barasi**).  
**Classic+ Forever Reference Links:** [Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html) · [Sim APLs](../../wiki/apls/README.html) · [Barrow Deeps Boss Meta](../../wiki/bosses/barrow-deeps.html) · [Forever Global Mechanics](../../wiki/mechanics/forever-global-mechanics.html) · [Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html)

> [!IMPORTANT]
> **Officer Verdict:** The good news is that when the house is actually on fire, Maes Tro keeps his head—posting an **`87` parse on Chillhowl (`695.8 HPS`, `7.55%` PoM overheal)** while solo-anchoring the kill after Jet Lagg became a `Snowdrift` popsicle, locking **`100%` pre-pull raid `Prayers`** on all 8 bosses, and running actual Phase 1 BiS **`Lesser Mana Oil` + Cavernous `Royal Seal` + `Serenity Field`**. The bad news is everything between the emergencies: bringing **`271` 3-second-tick `Renew`s (`45.55%` OH)** and **`8` `Power Word: Shields`** to a throughput race against a Resto Druid, going **`0 / 153` on raid dispels**, letting `Inner Fire` stay off for **four consecutive bosses (`45+` minutes)**, dying on Del'lynar by **`29` HP** after spending his last safe GCD refreshing Jet Lagg's `Renew`, and finishing a 3-GCD in-combat raid-buff tour on **F27** right as the Main Tank died at `3.5%` HP. Every single leak below is clean, mechanical, and fixable before next reset.

---

## 1. Executive Scorecard & Spell-Rank Breakdown

### 1.1 Per-Boss, All-Bosses & All-Trash Performance Scorecard

Our raid ran **2 Tanks + 2 Healers + 6 DPS** (every Top-10 speed clear in [Barrow Deeps Boss Meta](../../wiki/bosses/barrow-deeps.html) runs **1 Tank + 2 Healers + 7 DPS** through Sonya, then flexes to `1T / 3H / 6D` for Umbrinoth). Across the raid, **Maes Tro** delivered **812,424 effective boss healing** (`596.3 HPS`, `56` overall boss parse, `37.27%` overheal) and **684,943 effective trash healing** (`391.0 HPS`, `36.69%` overheal) — **1,497,367 total effective healing** across the 80-minute run — while trailing co-healer **Jet Lagg** ([Restoration Druid](../../wiki/classes/druid-restoration.html), `11/0/40`, ilvl `62`) in raw effective HPS on **all 8 bosses and combined trash**:

| Fight & Boss | Dur | Maes Tro Eff Heal | Maes Raw Heal | Maes OH % | Maes HPS | Maes Parse (Ilvl %) | Maes Casts (CPM) | Jet Lagg HPS (Parse / OH%) | Gap vs Jet Lagg | #1 Holy Priest HPS (Player / Spec) | Key Fight Context |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F4 Well of Sorrow** | `2:08` (`127.7s`) | `128,264` | `215,643` | `40.52%` | **`1,004.1`** | **69** (`69`) | `95` (`44.6`) | `1,174.5` (`83` / `36.2%`) | `-170.4 HPS` | `1,826.2` (Efeles Lightborn, `20/31/0`) | `59x` Flash Heal (`71.3%` Holy Binding OH), only `1x` PoH vs #1's `54x` PoH |
| **F10 Khalith** | `3:46` (`226.0s`) | `123,854` | `192,820` | `35.77%` | **`548.1`** | **37** (`37`) | `111` (`29.5`) | `721.9` (`81` / `33.4%`) | `-173.8 HPS` | `1,137.8` (Sap Xp, `17/34/0`) | **9 raid deaths**; Maes died `3:29.56` -> SoR expired `3:44.58` (logged 2x deaths) |
| **F18 Amethrax** | `2:11` (`131.4s`) | `53,875` | `107,409` | `49.84%` | **`409.9`** | **9** (`9`) | `74` (`33.8`) | `569.9` (`47` / `57.6%`) | `-160.0 HPS` | `1,213.9` (Op Ti, `20/31/0`) | Low raid dmg; `30x` Renew (`59.8%` OH), `0x` PW:S, `31x` wand Shoot (`18.4 DPS`), `0%` Inner Fire |
| **F21 Elder Tangleclaw** | `2:28` (`148.2s`) | `82,061` | `150,464` | `45.46%` | **`553.7`** | **76** (`76`) | `86` (`34.8`) | `691.2` (`93` / `48.7%`) | `-137.5 HPS` | `1,111.8` (Twix Candy, `19/32/0`) | `42x` Renew (`55.0%` OH), `0` in-combat PW:S (vs #1's `22x` PW:S), `0%` Inner Fire |
| **F26 Chillhowl** | `2:44` (`163.6s`) | `113,831` | `140,939` | `19.23%` | **`695.8`** | **87** (`87`) | `59` (`21.6`) | `800.1` (`91` / `27.3%`) | `-104.3 HPS` | `1,266.1` (Daddy Doodle, `20/31/0`) | Best boss parse! PoM `7.6%` OH; solo-healed end after Jet died `2:37.53`; `0%` Inner Fire |
| **F34 Del'lynar** | `2:39` (`159.5s`) | `61,765` | `108,773` | `43.22%` | **`387.3`** | **30** (`30`) | `56` (`21.1`) | `580.5` (`83` / `53.8%`) | `-193.2 HPS` | `1,031.7` (Daddy Doodle, `20/31/0`) | **Died `1:51.90`** (`29` overkill!) -> SoR `2:06.93`; dead final `32.6s`; `0x` PW:S; `0%` Inner Fire |
| **F37 Torment** | `2:14` (`133.9s`) | `77,968` | `140,342` | `44.44%` | **`582.5`** | **63** (`63`) | `75` (`33.6`) | `689.2` (`60` / `45.1%`) | `-106.7 HPS` | `1,259.6` (`20/31/0` `2026-12-30`; `1,234.6` Calu `17/34/0`) | `37x` Renew (`47.5%` OH), `0x` Greater Heal (vs Calu's `19x` GH); Jet sat `6.0s` in HoJ |
| **F41 Sonya Darkhallow** | `4:32` (`272.2s`) | `170,806` | `238,671` | `28.43%` | **`627.6`** | **75** (`75`) | `126` (`27.8`) | `796.4` (`96` / `33.4%`) | `-168.8 HPS` | `979.0` (Nych Eia, `20/31/0`) | Strong `21x` PoM (`65.8k`, `20.9%` OH), only `2x` PW:S (vs #1's `23x` PW:S) |
| **ALL 8 BOSSES** | `22:42` (`1,362.5s`) | **`812,424`** (`42.3%`) | **`1,295,061`** | **`37.27%`** | **`596.3`** | **56** (`56`) | `682` (`30.0`) | `750.8` (`79` / `41.4%`) | **`-154.5 HPS`** (`-210.6k`) | Progress Feyo One: **`742.8 HPS`** (`24.44%` OH) | `96.30%` active; `12,693` wand dmg (`9.3 DPS`, `81` parse); **`0` dispels** |
| **ALL 34 TRASH PULLS** | `29:13` (`1,752.0s`) | **`684,943`** (`45.5%`) | **`1,081,891`** | **`36.69%`** | **`391.0`** | — | `803` (`27.5`) | `434.1` (`50.5%` / `42.1%`) | **`-43.1 HPS`** (`-75.6k`) | Progress Feyo One: **`469.4 HPS`** (`24.23%` OH) | `84.27%` active; `28,355` dmg (`16.2 DPS`); **F27 tank Dingyy Il died @ `0:12.12` w/ `0` heals** |

---

### 1.2 Exact Spell-ID, Rank & Overhealing Audit (Zero Downranking & `31` Aborted Casts)

Inspecting every spell ID cast across all 42 segments (`0..4,853,783 ms`) confirms that **Maes Tro did not cast a single downranked spell in the entire raid** — zero `Renew Rank 7 [sp=10927]` (`MaxLevel 49`, `100%` `+Healing` coefficient, `-103` mana vs R9!), zero `Greater Heal Rank 2 [sp=10963]` (`MaxLevel 51`, `100%` SP coeff — the optimal Forever tank downrank!), zero `Flash Heal Rank 5 [sp=10915]` (`MaxLevel 49`, `100%` SP coeff), and zero `Lesser Heal Rank 1 [sp=2050]` (used strictly to force-bounce a stuck `Prayer of Mending` at 40 yds). *(Note from [Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html): Classic+ Forever enforces `HealCoefficientShare` — any rank with `MaxLevel >= 48` keeps `100%` `+Healing` scaling, whereas **`Heal R4 [sp=6064]` loses `45%` of `+Healing` (`55%` share)** and **`Greater Heal R1 [sp=2060]` loses `15%` (`85%` share)** — so skipping `Heal R4` was completely right, while skipping `Renew R7` and `Greater Heal R2` left free mana efficiency on the table!)*

Comparing WCL's full-report event counts (`begincast` + `cast`) against completed casts also exposes **31 cancelled/aborted spell casts**:

| Spell Name & Rank | Exact Spell ID | Boss Casts | Boss Eff Heal (% Share) | Boss Overheal (OH %) | Trash Casts | Trash Eff Heal (% Share) | Trash Overheal (OH %) | Full-Report Events (`begincast`+`cast`) | Stop-Casts / Mechanic Audit |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Renew (Rank 9 — P1 Max)** | `sp=10929` | `271` | `335,173` (`41.26%`) | `280,420` (**`45.55%`**) | `299` | `294,479` (`42.99%`) | `266,826` (**`47.54%`**) | `570` (instant) | **0 downranks (`R7 [10927]` = `100%` SP, `-103` mana)!** Crits (`10–22%`), **does NOT proc `Inspiration`** |
| **Prayer of Mending (R3)** | `cast=1240827` / `heal=1313381` | `82` | `253,061` (`31.15%`) | `78,457` (`23.67%`) | `89` | `248,556` (`36.29%`) | `99,465` (`28.58%`) | `171` (instant) | `10.0s` CD (`9.0s` T1 5pc); **`3,086` eff heal/cast** on bosses (`~14.9 HPM`); crits **DO** proc `Inspiration` |
| **Flash Heal (Rank 7 — P1 Max)** | `sp=10917` | `100` | `107,164` (`13.19%`) | `38,841` (`26.60%`) | `27` | `36,289` (`5.30%`) | `1,821` (`4.78%`) | `262` (`127` landed) | `8` cancelled casts; `59` of `100` boss casts were on F4 Well alone (`3–7` on 6 bosses!) |
| **Greater Heal (Rank 4 — P1 Max)** | `sp=10965` | `15` | `40,605` (`5.00%`) | `4,850` (`10.67%`) | `21` | `56,468` (`8.24%`) | `2,728` (`4.61%`) | `88` (`36` landed) | **`16` cancelled casts (`30.8%` abort rate!)**; **`0` casts on 5 of 8 bosses!** |
| **Prayer of Healing (Rank 4 — P1 Max)** | `sp=10961` | `11` | `39,331` (`4.84%`) | `24,069` (`37.96%`) | `7` | `28,711` (`4.19%`) | `10,482` (`26.74%`) | `43` (`18` landed) | **`7` cancelled casts** (`2.97s` w/ `1%` haste); hits **ANY raid party (`40 yd`) + pets uncapped**; `1` on Well vs #1's `54` |
| **Holy Binding (Passive Talent)** | `sp=1328570` | *(proc)* | `16,665` (`2.05%`) | `53,956` (**`76.40%`**) | *(proc)* | `4,360` (`0.64%`) | `13,927` (**`76.16%`**) | *(94 boss + 25 trash hits)* | Auto-heals Maes Tro for `50%` of ally `Flash Heal` at `0` threat (`100%` OH during SoR!) |
| **Power Word: Shield (Rank 10)** | `sp=10901` | **`8`** | `15,334` (`1.89%`) | `2,044` (`11.76%`) | `17` | `15,592` (`2.28%`) | `1,699` (`9.83%`) | `25` (instant) | **Biggest throughput leak:** `8` boss casts (`1,022` cap, `4s` CD) vs Feyo One's **`327` `Soul Warding` casts (`390.1k`)** |
| **Divine Grace (Human Racial)** | `sp=1277378` | **`2`** | `4,115` (`0.51%`) | `0` (`0.00%`) | **`0`** | `0` (`0.00%`) | `0` (`0.00%`) | `2` (instant) | **`0` Mana, `10m` CD, `<50%` HP target** — instant `~2,050` heal + **strips `Weakened Soul [6788]`**; unused on F27 & F34! |
| **Divine Protection (6pc Virtuous)** | `sp=27779` | *(proc)* | `976` (`0.12%`) | `0` (`0.00%`) | *(proc)* | `488` (`0.07%`) | `0` (`0.00%`) | *(self-absorb proc)* | Procced `488` absorb on F4 Well, F37 Torment, and Trash |
| **Shoot (Wand)** | `sp=5019` | `162` | *(12,693 dmg)* | — | `328` | *(28,136 dmg)* | — | `1,071` (`490` shots) | **`23.8%` of boss casts & `40.9%` of trash casts** spent wanding (`9.3` boss DPS) |
| **Inner Focus** | `sp=14751` | `9` | — | — | `4` | — | — | `13` (instant) | Wasted on non-critting `PW:S` (F10 `3:25.84`) & aborted `PoH` (F41 `4:21.33`); `0` on F26 |
| **Restore Mana (Major Mana Pot)** | `sp=17531` | `11` | — | — | `0` | — | — | `11` (instant) | Good boss usage (`1–2`/boss), **`0` `Dark Runes [27869]`** across entire raid |
| **Serenity (`Serenity Field` Trinket)** | `sp=1291103` | `6` | — | — | `1` | — | — | `7` (instant) | `+72` Spirit for `15.0s` (`+144` inside `Insight`!); **skipped on F34 Del'lynar & F37 Torment** |
| **Fade / Psychic Scream / SW:Death** | `10942`/`10890`/`1309636` | `3` / `1` / `0` | — | — | `1` / `1` / `1` | *(219 SW:D dmg)* | — | `4` / `2` / `1` | `3x` Fade on F4, **`0x` Fade on F10 Khalith** before Arrax two-shot him |
| **Resurrection + 3x Raid Prayers** | `20770`/`21564`/`27681`/`27683` | `0` | — | — | `1` each | — | — | `1` each | **All 4 cast IN COMBAT during F27 (`0:00–0:14.22`) while tank Dingyy Il died @ `0:12.12`!** |
| **Dispel Magic / Abolish Disease** | `sp=988` / `sp=552` | **`0`** | — | — | **`0`** | — | — | **`0`** | **`0` out of `153` raid dispels!** |

---

### 1.3 Why Maes Tro Trailed Jet Lagg on Every Fight (8/8 Bosses + Trash)

Even in the live `2026-12-30` Barrow Deeps Top-20 meta ([Barrow Deeps Boss Meta](../../wiki/bosses/barrow-deeps.html)), [Restoration Druid](../../wiki/classes/druid-restoration.html) holds `#1` HPS on `9/9` bosses (`1,172.0` avg median) ahead of `#2` [Holy Priest](../../wiki/classes/priest-holy.html) (`1,087.7` avg median, `-84.3 HPS` gap). Our gap, however, was nearly **double** the meta gap: Jet Lagg out-healed Maes Tro by **`+210,563` effective boss healing (`750.8` vs `596.3 HPS`, `-154.5 HPS` / `-25.9%`)**. Four structural mechanics explain the entire shortfall:

1. **Fighting a HoT Arms Race Against a Resto Druid Instead of Pre-Absorbing With `Soul Warding` `Power Word: Shield [sp=10901]`:**  
   Jet Lagg layered `Regrowth [sp=9858]` (`118` casts, **60–78% direct crit rate** + 27s HoT = `342,824` eff heal), `Rejuvenation [sp=9841]` (`240` casts = `299,346`), 1-second-ticking `Wild Growth [sp=1238215]` (`50` casts = `185,612`), passive `Bloom [sp=1328622]` (`75,564`), and non-HoT-consuming `Swiftmend [sp=18562]` (`40` casts = `71,209`, `17.34%` OH). Answering that with **`271` 3-second-tick `Renew [sp=10929]` casts** and **only `8` `PW:Shield`s** is like bringing a three-second fuse to a lightning fight—Jet Lagg's high-crit `Regrowth` snipes, `1.0s` `Wild Growth` ticks, and `Swiftmend` bursts topped targets *before* `Renew` ticked, dumping **`280,420` of `Renew` healing (`45.55%` on bosses, `59.75%` on Amethrax, `55.00%` on Tangleclaw)** straight into the floor. By contrast, `Soul Warding [sp=402000]` `PW:Shield R10` (`150` Mana, `0s` CD, **`8.24 HPM`**) absorbs damage **at impact before a Druid HoT can ever tick**: Progress's **Feyo One** cast **`327` `PW:Shield`s on bosses (`390,053` effective healing = `37.71%` of his output at just `3.97%` overheal!)**, holding total boss overheal to **`24.44%`** (`742.8 HPS`).
2. **Spending `23.8%` of Boss Actions (`162` casts) and `40.9%` of Trash Actions (`328` casts) Wanding While `Prayer of Mending` Sat Idle:**  
   `Prayer of Mending [sp=1240827]` was Maes Tro's single strongest button (`3,086` effective healing per instant cast on bosses at `23.67%` OH; `~14.9 HPM` across 5 bounces), yet he cast only **`82` of `~134` possible boss PoMs (`61%` utilization)** — leaving `18s–38.5s` gaps on its `10.0s` cooldown while tossing wand pebbles at bosses.
3. **Bailing Out `F4 Well of Sorrow` With Single-Target `Flash Heal` (`59x`) Instead of Forever's 40-Yard `Prayer of Healing R4` (`1x` vs `#1`'s `54x`):**  
   Well of Sorrow pulses constant raid-wide `Power Overwhelming [sp=1293537]` + `Merciless Flood [sp=1293569]`. On Classic+ Forever, **`Prayer of Healing R4 [sp=10961]` targets ANY raid member's party within `40 yd` AND hits party pets uncapped** — meaning a single cast covers **50% of a 10-man raid (plus `Zhaadrom`)**! Spamming **`59` `Flash Heal`s** (`27.7 CPM`) forced `Holy Binding` to dump **`31,207` wasted self-overheal (`71.27%` OH)** onto Maes Tro's own full health bar, while Rank `#1` **Efeles Lightborn** cast **`54` `Prayer of Healing`s** (`21.1 CPM`) for **`182,665` healing (`1,192.0 HPS` from PoH alone, `30.92%` OH)** and `1,826.2` total HPS.
4. **Dying Early on Two Bosses (`F10 Khalith @ 3:29.56` & `F34 Del'lynar @ 1:51.90`):**  
   On Del'lynar, Maes Tro spent the final `32.6s` face-down after `Spirit of Redemption` expired at `2:06.93` (dragging Del'lynar down to `387.3 HPS` / `30` parse while Jet Lagg cruised to `580.5 HPS` / `83` parse).

---

## 2. What Maes Tro Does Well

1. **Flawless Pre-Pull Raid Buff Discipline (`100%` Uptime Across All 8 Boss Pulls):**  
   Every single boss pull opened with `100%` raid-wide coverage of 1-hour `Prayer of Fortitude [sp=21564]`, baseline 1-hour `Prayer of Spirit [sp=27681]`, and `Prayer of Shadow Protection [sp=27683]`. Keeping `Shadow Protection` up `100%` quietly shaved massive Shadow damage off `Ruinous Blight` (Khalith), `Passion Nova` (Torment — `32.50%` mitigated on Maes Tro), and `Shadow Sphere` / `Deepening Shadows` (Sonya).
2. **Clutch Throughput Under Genuine Damage Pressure — `F26 Chillhowl` (`87` Parse, `695.8 HPS`, `19.23%` OH) & `F41 Sonya` (`75` Parse, `627.6 HPS`):**  
   When the meters actually mattered, Maes Tro delivered. On **F26 Chillhowl**, his `10` `Prayer of Mending` casts bounced `41` times (`4.1` bounces/cast, `41.5%` crit) for **`43,345` effective healing at an elite `7.55%` overheal**, backed by `5` max-rank `Greater Heal`s (`13,461` eff heal) — and when Jet Lagg died to `Snowdrift` at `2:37.53`, Maes Tro cleanly solo-anchored the finish without a second death. On **F41 Sonya Darkhallow (`4:32`)**, he held **`21` `Prayer of Mending` casts (`4.6 CPM`, `1` cast every `12.9s`)** for **`65,819` effective healing (`241.8 HPS` from one button, `20.92%` OH)** plus `7` surgical `Greater Heal`s (`7.06%` OH).
3. **Already Running True Phase 1 BiS Oil, Trinkets, Flask & Stat Tea:**  
   Maes Tro maintained `100%` uptime on **`Flask of Distilled Wisdom [sp=17627]`**, **`Sage's Tea` (`Well Fed [sp=1249927]`, `+44` Healing Power)**, and **Phase 1 BiS `Lesser Mana Oil [sp=25120]`** (`+20` Heal, `+10` MP5 — `Brilliant Mana Oil` is Phase 2 Zul'Gurub-locked!), wore the **#1 and #2 Barrow Deeps Holy Priest trinkets** (`Serenity Field [272439]` + Cavernous `+16` Spirit `Royal Seal of Eldre'Thalas [18469]`), pressed **`11` Major Mana Potions**, proactively cycled `Fade [sp=10942]` **3 times** (`0:33.16`, `1:16.04`, `2:01.24` = `20.74%` uptime) on Well of Sorrow, and landed a clutch `Psychic Scream [sp=10890]` at `1:04.71` on Torment.
4. **Zero-Freeze `Spirit of Redemption` Reflexes (`0.78s` on Khalith, `1.02s` on Del'lynar):**  
   Plenty of Holy Priests turn into a glowing 15-second lawn ornament when `Spirit of Redemption [sp=27827]` triggers. Maes Tro did not: on Khalith (`3:29.56` lethal hit), he started casting `Flash Heal` **`0.78s` later (`3:30.34`)**, landing a `1,863` crit + `Inspiration [sp=14893]` proc at `3:31.84` onto solo-surviving tank **Dingyy Il** to drag the 2-survivor kill over the line.

---

## 3. Opener Audit (Barrow Deeps Openers vs. Wowsims Forever APL)

### 3.1 What `holy_testing.apl.json` Says vs. Authoritative Live `#1` Classic+ Forever Opener

Before grading Maes Tro's Barrow Deeps openers, one **critical Classic+ Forever Wiki warning** from [`holy_testing.apl.json`](../../wiki/apls/README.html) and [Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html): **do NOT copy the raw `wowsims/forever` Holy Priest APL verbatim.** Its synced priority list (`Major Mana Pot <=50%` → `Dark/Demonic Rune <=50%` → `Renew R8 [10928]` → `PoM R3 [1240827]` → `Litany` sequence: `Flash Heal R5 [10915]` → `Heal R4 [6064]` → `Binding Heal R4 [1240772]`) contains **4 severe bugs vs. live Patch `1.60.1`**:
1. Calls **`Binding Heal R4 [sp=1240772]`**, which was **removed in Patch `1.60.1`** and replaced by passive `Holy Binding [1328569]`.
2. Calls **`Heal R4 [sp=6064]`** (`MaxLevel 39`), which eats a **`45%` `+Healing` downranking penalty (`55%` share)**!
3. Omits both **`Soul Warding PW:S R10 [10901]`** (`150` Mana, `8.24 HPM`) and **`Prayer of Healing R4 [10961]`** (`5–7` hits/cast).
4. Waits until **`<=50%` Mana** for potions/runes (too late on `2:30–4:30` fights!) and uses downranked `Renew R8` instead of max-rank **`Renew R9 [10929]`**.

Instead, grade every pull against the **Authoritative Live `#1` Classic+ Forever Pre-Pull & Opener Blueprint** (verified from `#1` Deep-Dives in [Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html)):

| Opener Phase | Textbook Forever `#1` Holy Priest Standard | Maes Tro's Verified Barrow Deeps Execution | Audit Verdict |
| :--- | :--- | :--- | :---: |
| **Pre-Pull (`-10s` to `-4s`)** | `100%` 1-hr Raid `Prayers` + **`Inner Fire [10952]`** (`+1,395` Armor) + stacked Elixirs (`Greater Cleric's`, `Greater Mageblood`, `Elixir of the Phalanx`, Crit Elixir) + `Fear Ward [6346]` on MT on Fear fights (`Torment`) | **`100%` raid `Prayers` on `8/8` bosses** — **BUT `0%` `Inner Fire` across 4 straight bosses (`F18, F21, F26, F34`)** and **`0` Elixirs on `6/8` bosses (`F4, F18, F21, F26, F37, F41`)**! | **Mixed (`A+` Prayers / `F` Self-Buffs)** |
| **Pre-Cast (`-3s` to `0:00`)** | **`-3s` Pre-cast `Prayer of Mending R3 [1240827]`** on MT → **`-1s` `Renew R9 [10929]`** on MT *(NEVER pre-shield Rage tank `Dingyy Il` on pull; pre-shield Paladin OT / squishies only!)* | **Cold starts on major bosses:** First `PoM` didn't land until **`0:26.98` on F4 Well**, **`0:38.54` on F10 Khalith**, and **`0:23.96` on F26 Chillhowl** (`2–4` full CD cycles missed right out of the gate!). | **FAIL (`24–38.5s` Late PoM)** |
| **First `15s` Combat (`0:01–0:15`)** | Lock tank `Inspiration` (`FH R7`/`GH R2–4`) + bounce `PoM #2` at `~0:08–0:10`; on pulsing AoE (`Well`), open **`PoH R4`** across Group 1 ↔ Group 2; on low-damage (`Amethrax`), open **`Holy Fire → SW:P → Smite`** | **`F4 Well`:** `59x` single-target `FH` (`1x` `PoH`). **`F18/F21/F34`:** `0` in-combat `PW:S`, `Renew` spam into Druid HoTs + wand shots. **`F27` Trash:** `0:00–0:04.22` rez → `7.0s` zero heals → **3 raid `Prayers` (`0:11.22–0:14.22`) while MT died at `0:12.12`**! | **FAIL (Wrong Tool / F27 Buffs)** |
| **Opening CD & Mana Alignment** | Pop **`Major Mana Pot` + `Dark Rune`** early at **`~65–70%` Mana** (missing `>=2,250` Mana) to unlock a 2nd cycle on `2:30–4:30` fights; sync **`Serenity Field [1291103]`** with damage / `Insight` proc; if `17/34/0`, macro `Inner Focus → PoH R4` | Good `11` Boss Mana Pots, **but `0` `Dark Runes` all raid**, `Serenity` **skipped on F34 & F37** (`5m 08s` idle after F35!), `Inner Focus` **skipped on F26** & held to **`1:54.13` on `2:11` F18** (`17.3s` idle → 3 aborted `PoH`s at `2:00.42–2:04.27`). | **Needs Discipline** |

### **Opener Grade: `C-`**
*(An **`A+`** on pre-pull raid `Prayers`, flask, tea, and P1 oil — dragged down to **`C-`** by `24–38.5s` delayed opening `Prayer of Mending` casts, a 45-minute `Inner Fire` blackout across 4 boss pulls, `6/8` dry-elixir openers, and the infamous `F27` 3-Prayer combat opener.)*

### Four Concrete Opener Fixes
1. **Run a 3-Second Post-Death / Pre-Pull Self-Check Before Every Pull:** Confirm **`Inner Fire [10952]`**, **`Greater Cleric's` + `Greater Mageblood` + `Elixir of the Phalanx` + Crit Elixir**, and pre-stage **`Fear Ward [6346]`** (`3m` dur / `3m` CD) on the tank on Fear/CC bosses (`Torment`). Never pull four consecutive bosses down `-1,395` Armor again.
2. **Pre-Cast `Prayer of Mending R3 [1240827]` at `-3.0s` + `Renew R9 [10929]` at `-1.0s` on Every Pull:** Pre-casting `PoM` on `Dingyy Il` as the tank runs in puts its `10.0s` cooldown ticking at `-3s`, triggers all 5 bounces across the opening melee clumping, and puts **`PoM #2` ready by `0:07`** — erasing your `0:23.96–0:38.54` cold starts (`+12k–25k` free opener healing per boss!). *(Keep `PW:S` OFF Rage tank `Dingyy Il` pre-pull so you don't starve his opening Sunder/Shield Slam Rage; pre-shield Paladin OT `Eg Bert` and clothies freely!)*
3. **Commit to the Fight-Matched Opener Loop From `0:01`:**
   - **High-AoE Openers (`Well`, `Chillhowl`):** `-3s PoM` → immediate **`Prayer of Healing R4 [10961]`** alternating Group 1 ↔ Group 2 (covering 100% of the raid + pets in 2 casts!).
   - **Low-Damage Openers (`Amethrax`):** `-3s PoM` → **`Holy Fire [15261]` → `Shadow Word: Pain [10894]` → `Smite [10934]`** while pre-shielding `Geode Pulse` with `Soul Warding PW:S` (zero `60%`-OH `Renew`s, zero wand shots!).
   - **Post-Rez Trash Openers (`F27`):** **Tank stabilization (`PW:S` + `PoM` + `Flash Heal`) ALWAYS comes before raid `Prayers`!** Never burn 3 GCDs and `~8,000` mana on `Prayer of Fortitude/Spirit/Shadow Protection` mid-pull while a tank is at `3.5%` HP.
4. **Anchor Early Mana & Spirit CDs (`~65–70%` Mana + `Serenity Field` Every Boss):** Pop your first `Major Mana Potion [17531]` + off-potion-CD **`Dark Rune [27869]`** the first time you dip to `~65–70%` Mana (earlier than the sim's `<=50%` threshold!), and press **`Serenity [1291103]`** on every boss (`+72` Spirit for `15s`, doubling to **`+144` Spirit** once you swap onto `Enchant Weapon - Insight [8216]`!).

---

## 4. Talent Tree Audit (`17 / 34 / 0` vs. Live Barrow Top-20 & `20 / 31 / 0` `Soul Warding`)

### 4.1 Full Decoded `17 / 34 / 0` Tree vs. Live `2026-12-30` Top-20 Meta (`n=180` Barrow / `n=260` Hyjal)

Maes Tro ran **`17 / 34 / 0`** on every fight (`F4` through `F41` identical):
- **Discipline (`17` pts):** `Twin Disciplines 5/5`, `Mental Strength 5/5`, `Mental Agility 3/3`, `Meditation 3/3`, `Inner Focus 1/1`. *(Missing: `Improved Power Word: Shield 3/3 [14748]` and `Soul Warding 1/1 [402000]`.)*
- **Holy (`34` pts):** `Improved Renew 3/3`, `Holy Specialization 5/5`, `Twilight Focus 2/3`, `Divine Fury 5/5`, `Inspiration 3/3`, `Improved Healing 3/3`, `Holy Binding 1/1`, `Litany of Light 2/2`, `Spirit of Redemption 1/1`, `Spiritual Guidance 5/5`, `Spiritual Healing 3/3`, `Prayer of Mending 1/1`. *(Missing: `Holy Nova 1/1 [15237]`, `Holy Reach 1–2/2 [27789]`.)*

Auditing the **440 live Top-20 Holy Priest parses (`2026-12-30` snapshot in [Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html))** plus **Progress's Feyo One** clarifies the exact Classic+ Forever meta — including **two big updates vs. older guides and Wowsims**:

| Talent / Build Choice | Maes Tro | Barrow Top-20 (`n=180`) | Hyjal Top-20 (`n=260`) | World `#1` Bosses (`22` Total) | Mechanical Verdict from Forever `1.60.1` Sim Code & Live Logs |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`Prayer of Mending 1/1`** (`31` Holy) + **`Spiritual Guidance 5/5`** + **`Spiritual Healing 3/3`** | **Yes** | **`180/180` (`100%`)** | **`260/260` (`100%`)** | **`22/22` (`100%`)** | **Non-negotiable.** Why **`0 / 440`** top Holy Priests take `Power Infusion [10060]`: `31` Disc forfeits `Prayer of Mending` (`31.2%` of Maes's boss healing!), `Spiritual Guidance 5/5` (`+100` Heal at `400` Spi), and `Spiritual Healing 3/3` (`+10%` all heals) — and our comp only had 1 caster DPS (`Dis Enchanting`) anyway! |
| **`20/31/0` (`Imp PW:S 3/3 [14748]` + `Soul Warding 1/1 [402000]` + `Mental Agility 3/3`, NO `Inner Focus`!)** | **No (`17/34/0`)** | **`83/180` (`46.1%`)** *(+`19/32/0` `15.6%`)* | **`145/260` (`55.8%`)** *(+`19/32/0` `9.6%`)* | **`18/22` (`7/9` Barrow!)** | **Universal Phase 1 Raid BiS** (and Progress `Feyo One`'s spec!). `Imp PW:S 3/3` gives **`+20%` absorb (`~1,236+`)**, and `Soul Warding` cuts `PW:S` CD **`4.0s → 0s`** AND mana cost **`-60%`** — stacking with `Mental Agility 3/3` (`-10%`) to turn `PW:S R10` into a **`150`-Mana (`-70%`!) instant (`8.24 HPM`)**! **All 3 `#1` deep dives skip `Inner Focus [14751]`** to keep `Mental Agility 3/3`, which saves vastly more mana over a `2–4m` fight than 1 free cast every 3m! |
| **`17/34/0` (No `Soul Warding` — `Inner Focus` + `Divine Fury 5/5` + `Holy Spec 5/5`)** | **Yes** | **`58/180` (`32.2%`)** | **`71/260` (`27.3%`)** | **`3/22`** *(`Khalith` in Barrow!)* | **Legitimate `#2` build — ONLY when co-healing with a [Discipline Priest](../../wiki/classes/priest-discipline.md)** (who owns `Weakened Soul`) OR when pumping `PoH` (`Well`: `13/20 = 65%`) / `Greater Heal` (`Khalith`: `9/20 = 45%`). Paired with a **Resto Druid** while casting `0` `GH`s on 5/8 bosses and mis-spending `Inner Focus`, `17/34/0` is giving up `Soul Warding` for nothing! |
| **`Litany of Light [1317006]`** | `2/2` | `1/2` in `20/31/0`, `2/2` in `17/34/0` | Same | `1/2` on `#1` `20/31/0` | **Major Patch `1.60.1` Correction:** Actual game curve is **`5%` (R1) / `10%` (R2)** base-mana refund when alternating spell types (NOT `20%` as stale guides claim!) — which is why `#1` `20/31/0` builds happily trim `Litany` to **`1/2`**! |
| **`Divine Fury 5/5` (`2.5s` `GH`/`Smite`/`Holy Fire`) + `Improved Healing 3/3`** | **`8` pts** | Split: General keeps `5/5`; Throughput drops `DF` | Split | Both win `#1`s | **Orphaned on Maes Tro!** Spending `5` pts on `Divine Fury` while casting **`0` `Greater Heal`s on 5/8 bosses** (`15` all night) and **`0` `Smite`/`Holy Fire`s** wastes `10%` of his talent tree. Note `Improved Healing 3/3` IS mandatory even without `GH` because its `-15%` cost **also discounts `Prayer of Mending`** (down to `292` Mana)! |
| **`16/35/0` *(Wowsims Preset)*** | No | **`2/180` (`1.1%`)** | **`1/260` (`0.4%`)** | **`0/22`** | **Obsolete sim preset — never copy it!** Skips both `Soul Warding` AND `Mental Agility 3/3`. |

#### Exact 51-Point Respec Path (`17/34/0` → `20/31/0` — Verified to the Exact Point!)
- **Discipline (`17 → 20`, net `+3`):** **Drop `Inner Focus 1/1 [14751]`** (`-1`, freeing the exact slot wasted on non-critting `PW:S` on F10 & aborted `PoH`s on F18/F41!) → add **`Improved Power Word: Shield 3/3 [14748]` + `Soul Warding 1/1 [402000]`** (`+4`) = **`20` Disc** while keeping **`Mental Agility 3/3` (`-10%` instant mana cost)**!
- **Holy (`34 → 31`, net `-3`) — Pick One Sub-Variant:**
  1. **`20/31/0` General / 10-Man Tank-Flex *(Recommended Default for Barrow Deeps + Umbrinoth)*:** Trim `Litany of Light` (`2/2 → 1/2`, `-1`) and `Holy Specialization` (`5/5 → 2/5`, `-3`), top `Twilight Focus` (`2/3 → 3/3`, `+1`) → keeps **`Divine Fury 5/5`** for `2.5s` `Greater Heal` (`Sonya`/`Umbrinoth` tankbusters) AND fast `Smite`/`Holy Fire` weaving on low-damage bosses!
  2. **`20/31/0` Throughput *(`Megsy Megs` 5× Hyjal `#1` / Progress `Feyo One` style)*:** Trim `Litany` (`2/2 → 1/2`, `-1`) and `Divine Fury` (`5/5 → 0/5`, `-5`) → keeps **`Holy Specialization 5/5`** (`+5%` Holy crit), tops `Twilight Focus` (`3/3`, `+1`), and adds **`Holy Nova 1/1 [15237]`** (zero-threat stacked trash AoE) + **`Holy Reach 1/2 [27789]`** (`44 yd` `PoH` radius!). *(Best when a co-healer anchors single-target tank healing.)*

---

### 4.2 Tank `Inspiration [sp=14893]` Uptime Audit (`9–64%` Ceiling — Starved by `Renew` Spam!)

Verified both in `wowsims/forever` source code ([Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html)) and directly in Maes Tro's Barrow Deeps events:
- **`Flash Heal`, `Greater Heal`, `Prayer of Healing`, and `Prayer of Mending [sp=1313381]` critical hits DO apply `Inspiration [sp=14893]` (`+25%` Armor for `15s`)** — verified at F10 `3:31.84 → 3:31.85` (`Flash Heal` crit `1,863` on Dingyy Il → `applybuff Inspiration`) and F34 `1:59.99 → 2:00.01` (`PoM` crit `1,338` on Eg Bert → `applybuff Inspiration`).
- **`Renew [sp=10929]` critical ticks DO NOT apply `Inspiration`** — verified across all `Renew` crits (e.g., F10 `3:16.63` `644` crit on Eg Bert, `3:33.84` `601` crit on Dingyy Il, `2:41.44` `644` crit on Mass Totems — **zero `Inspiration` applications**).

Because Maes Tro cast only **`2` to `7` `Flash Heal`s** on 6 of 8 bosses and **`0` `Greater Heal`s** on 5 of 8 bosses, tank `Inspiration` uptime was left entirely at the mercy of random `Prayer of Mending` crit bounces split across two tanks:
- **F10 Khalith (`226.0s`):** Only **`9` total Inspiration-eligible crits raid-wide** (`5` PoM crits × `40.1%` tank share = `~2.0` tank crits; `1` Flash Heal crit at `3:31.85` *after* Eg Bert was already dead; `0` Greater Heal crits; `3` non-tank PoH crits) → **`~9%–17%` per-tank `Inspiration` uptime**. In **Eg Bert's `42.8s` death timeline (`2:39 → 3:21.93`)**, `14893` (`Inspiration`) is **`0.0%` present** across every `Broodweaver Arrax` melee and `Dreadful Pierce` (`buffs=[9858.9910.17626.20906.21850.25804.27683.1250920.]`)!
- **F18 Amethrax (`131.4s`), F21 Tangleclaw (`148.2s`), F34 Del'lynar (`159.5s`), F41 Sonya (`272.2s`):** Only `~4.2`, `~5.2`, `~4.8`, and `~10.4` estimated tank crits total (`0` Flash Heal crits and `0` Greater Heal crits across `4:32` on Sonya!), capping per-tank `Inspiration` at **`~22%–29%`** (`~45%–57%` combined non-overlapping ceiling).
- **F4 Well (`127.7s`), F26 Chillhowl (`163.6s`), F37 Torment (`133.9s`):** Only heavy `Flash Heal` spam (Well) or `38–41.5%` `PoM` crit streaks (`17` crits on Chillhowl, `11` on Torment) pushed per-tank `Inspiration` up to **`~41%–64%`**.

---

## 5. Complete Death & Tank-Drop Forensics (`0.01s` Combat-Log Reconstructions)

### 5.1 F34 Del'lynar Songwood: The `3.48s` Combo (`1:48.42 → 1:51.90` Lethal Hit by `29` Overkill → `2:06.93` Angel Expiry)

As documented in [Forever Global Mechanics (Quirk 8)](../../wiki/mechanics/forever-global-mechanics.html), WCL's Deaths summary (`Time = 2:06 | KB = - | Over = 1-Shot | Heal = None`) logs **the expiry of 15.03s `Spirit of Redemption [sp=27827]`**, NOT the lethal hit. Rewinding `15.03s` to **`1:51.90`** (`Overflowing Mana amt=573, OVERKILL=29`) reconstructs Maes Tro's exact health to the single HP (`5,842 / 5,842`):

| Timestamp | Event & Ability (Exact Spell ID) | HP Delta | Exact HP (`Max 5,842`) | Forensic Note |
| :---: | :--- | :---: | :---: | :--- |
| `1:48.42` | **Hit #1:** `Del'lynar Songwood` -> **`Arcane Orb [sp=1295764]`** + applies **`Arcane Vulnerability [sp=1298674]`** | `-939` | `5,842 -> 4,903` (`83.9%`) | Clipped by orb projectile; `Arcane Vulnerability` amplifies subsequent Arcane hits! |
| `1:48.73` | **Maes Tro Cast:** `Renew [sp=10929]` -> `Dis Enchanting` | `0` | `4,903` (`83.9%`) | Triggers `1.5s` GCD (`1:48.73 -> 1:50.22`). |
| `1:49.30` | `Jet Lagg` applies `Wild Growth [sp=1238215]` to `Maes Tro` | `0` | `4,903` (`83.9%`) | — |
| `1:49.52` | **Hit #2:** `Del'lynar Songwood` -> **`Arcane Orb [sp=1297881]`** (detonation) | `-1,340` | `4,903 -> 3,563` (`61.0%`) | `2,279` damage taken in `1.10s`. |
| `1:49.80` | `Maes Tro`'s own `Renew [sp=10929]` ticks & **expires** (`removebuff`); `PoM` bounces to Maes @ `1:49.87` | `+429` | `3,563 -> 3,992` (`68.3%`) | Self-`Renew` falls off right before the wall hits. |
| `1:49.94` | **Hit #3:** `Del'lynar / Arcane Image` -> **`Inexorable Advance [sp=1297898]`** | **`-3,349`** | `3,992 -> 643` (**`11.0%`**) | **Avoidable advancing wall!** (In Progress's kill, **0 players** were hit across 16 casts!) |
| `1:49.96` | `Maes Tro`'s `Prayer of Mending [sp=1313381]` triggers instantly off `Inexorable Advance` | `+946` | `643 -> 1,589` (`27.2%`) | Bounces off Maes Tro onto Eg Bert (`1:50.27`). |
| **`1:50.22`** | **FATAL GCD CHOICE:** `Maes Tro` casts **`Renew [sp=10929]` -> refreshes active `Renew` on `Jet Lagg`!** | **`0`** | **`1,589` (`27.2%`)** | **At `27.2%` HP w/ `Arcane Vulnerability`, generously refreshes co-healer's HoT instead of self-saving!** |
| `1:50.30` | `Jet Lagg`'s `Wild Growth [sp=1238215]` Tick #1 | `+219` | `1,589 -> 1,808` (`30.9%`) | — |
| `1:50.39` | **Ground Puddle:** `Environment` applies **`Overflowing Mana [sp=1297904]`** | `0` | `1,808` (`30.9%`) | Steps into ground puddle (`0` non-tanks hit in Progress's kill!) and stands in it for `1.51s`! |
| `1:50.90` | **Hit #4:** **`Overflowing Mana [sp=1297905]`** Tick #1 (`0.50s` tick rate) | `-759` | `1,808 -> 1,049` (`18.0%`) | — |
| `1:51.30` | `Jet Lagg`'s `Wild Growth [sp=1238215]` Tick #2 | `+203` | `1,049 -> 1,252` (`21.4%`) | — |
| `1:51.40` | **Hit #5:** **`Overflowing Mana [sp=1297905]`** Tick #2 | `-679` | `1,252 -> 573` (`9.8%`) | Next GCD opens at `1:51.72` (`0.18s` before Tick #3) — **nothing pressed!** |
| **`1:51.90`** | **Hit #6 (LETHAL):** **`Overflowing Mana [sp=1297905]`** Tick #3 (`573` + **`29 OVERKILL`** = `602` raw) | **`-573`** | **`573 -> 0` (DEAD)** | **All 14 buffs/elixirs stripped at `1:51.90`; `Spirit of Redemption` (`15.03s`) activates!** |
| `2:05.38` | *(In Spirit of Redemption)* `Maes Tro` casts `Flash Heal [sp=10917]` -> **`Windfury Totem III`** (`amt=0`) | `0` | `4,132/4,132` (Ghost) | Heroically attempts to stabilize Mass Totems's stick during angel form; `Holy Binding` overheals ghost `100%`! |
| **`2:06.93`** | `Spirit of Redemption` expires -> **`DEATH | Environment -> Maes Tro (sp=0)`** | — | `0` | WCL logs `KB = -` (`15.03s` after actual death); boss lives `32.55s` longer (`2:39.48`). |

**Five Things That Easily Beat a `29`-HP Overkill on Del'lynar:**
1. **Self-`Power Word: Shield [sp=10901]` at `1:50.22` (or `1:51.72`):** `0` `PW:Shield`s cast all fight and zero `Weakened Soul` — pressing it at `1:50.22` instead of refreshing Jet Lagg's `Renew` adds **`1,022` absorb** (`~1,236` in `20/31/0`), leaving Maes Tro alive with **`993+` HP** at `1:51.90`!
2. **Self-`Divine Grace [sp=1277378]` at `1:50.22` (`27.2%` HP < `50%` threshold!):** Off its `10m` cooldown (not cast since F10!) and costs **`0` Mana** — instant **`~2,050` heal** leaves him comfortably over `2,000` HP!
3. **Any Survival Elixir or Stamina Rum After F10 Death:** On Classic+ Forever, **`1` Stamina = `15` Health** (December hotfix, up from `10` HP!). Literally **`+2` Stamina (`+30` HP, `+33` HP w/ Kings)** survives `29` overkill! Running **`Elixir of the Phalanx [sp=1250920]`** (`+400` HP + `+500` Armor — strictly beats `Elixir of Greater Fortitude [1250931]`) or **`Rumsey Rum Black Label [sp=25804]`** (`+15` Stamina = `+225` / `+247.5` HP w/ Kings) leaves him alive with `~220–400` HP to spare! *(Note: `Elixir of the Whale [1250981]` from F10 is a Spirit+Crit elixir, and `Kreeg's Stout Beatdown [22790]` is a Spirit rum — neither gives Stamina!)*
4. **Movement & `Enchant Boots - Speed [8737]` (already equipped!):** Dodging `Inexorable Advance` (`3,349` dmg) or stepping out of `Overflowing Mana` before `1.51s` Tick #3.
5. **Raid-Frame-Only Healing:** Keeps `Windfury Totem III` safely un-healed during `Spirit of Redemption`.

---

### 5.2 F10 Khalith the Dreadspinner: The Cascade (`3:14.04 → 3:21.93`), Wasted `Inner Focus`, Double-Death (`3:29.56` + `3:44.58`), and `3:36.44` Angel Mis-Target

F10 Khalith stretched to `3:46.0` (**2× longer** than Progress's `1:53.1` kill), feeding `7` `Coiled Gallows` executions (`4` melee DPS executed at `2:52–2:56`) and `8` `Ruinous Blight` waves. Even down 4 DPS, **four specific Holy Priest errors** turned a recoverable 6-alive finish into a 9-death photo finish:

1. **The `7.89s` Direct-Heal Drought That Dropped Tank `Eg Bert` (`3:14.04 → 3:21.93`, `547` Overkill):**  
   At `3:12.55` Maes Tro shielded `Eg Bert` (`1,022` absorbed at `3:13.05`) and at `3:14.04` pressed `Divine Grace [sp=1277378]` (`1,952` heal), **which stripped `Weakened Soul [sp=6788]`** right off `Eg Bert`! Yet over the next **`7.89 seconds`** (`3:14.04 → 3:21.93`) — as `Broodweaver Arrax` channeled `2s` `Dreadful Pierce [sp=1292327]` (`2,965` hit at `3:19.78`), melee'd for `1,188` (`3:21.08`), and cast `Ruinous Blight` (`1,145` hit at `3:21.92`, **`547` overkill**) — Maes Tro cast **zero `Greater Heal`s, zero `Flash Heal`s, and zero re-applied `PW:Shield`s** (only a `3:18.51` `PoM` for `946` that bounced straight to the Warlock's Felhunter). One direct heal or re-shield saves `Eg Bert` and keeps `Arrax` chained to plate.
2. **Spending `Inner Focus [sp=14751]` (`+25%` Crit) on Non-Critting `PW:Shield` While Refusing to Press `Fade [sp=10942]` (`3:22.09 → 3:29.56`):**  
   - `3:22.09`: `Ruinous Blight` tags Maes Tro for `1,730` (`3,855 / 5,842 HP`) + Poison DoT (`184` tick at `3:25.11` → `3,671 HP`).
   - `3:25.54`: Loose `Broodweaver Arrax` one-shots `Dis Enchanting` (`4,874`). Maes Tro is now **#1 threat on a very angry giant spider**.
   - `3:25.84 → 3:26.38`: Maes Tro pops **`Inner Focus [sp=14751]`** (`3m` CD, `+25%` crit, free cast) and spends it on **`Power Word: Shield [sp=10901]` onto `Dingyy Il`** — donating `+25%` crit to a spell that **literally cannot crit**, locking `PW:Shield` on a `4.0s` cooldown (no `Soul Warding`), leaving **himself unshielded**, and **never pressing `Fade [sp=10942]`** (`0` casts all fight)!
   - `3:27.54`: `Broodweaver Arrax` delivers a **`3,384` Crushing Blow** (`3,671 → 287 HP`), and `Ruinous Blight` ticks `210` at `3:28.09` (**`77 / 5,842 HP = 1.3%`**).
   - `3:27.88 → 3:29.55` (`1.67s` open GCD): **Nothing pressed** (no `Fade`, no Healthstone, no `Flash Heal`). At `3:29.55`, Crushing Blow #2 (`77` + `3,266` overkill) logs **Death #7 (`3:29.56`)**.
3. **Why WCL Recorded a "Double Death" (`3:29.56` + `3:44.58`):**  
   With **`Soulstone Resurrection [sp=20765]`** active at `3:29.55`, Forever emitted an immediate `death` event (`3:29.56`), transitioned into `15.02s` of `Spirit of Redemption`, flickered `Soulstone Resurrection` on angel expiry (`3:44.57`), and logged a **second `death` event at `3:44.58`** (`Death #9: KB = -, 1-Shot`) — classic Forever WCL Quirk 8 (1 real mistake, 2 WCL rows).
4. **Overhealing Full-HP `Syntak Arrow` (`amt = 0`) `1.07s` Before Co-Healer `Jet Lagg` Died by `508` HP (`3:36.44 → 3:37.51`):**  
   After dropping Maes Tro, `Arrax` spun onto **Jet Lagg** for `2,419` (`3:33.49`), `2,418` (`3:35.49` → `1,536 / 5,683 HP`), and `1,881` (`3:37.50`, **`508` overkill → Death #8**). At **`3:36.44`** — **`1.07s` before Jet Lagg died by `508` HP** — Maes Tro landed a free `Spirit of Redemption` `Flash Heal [sp=10917]` onto **100%-HP Hunter `Syntak Arrow` for `amt = 0`** (followed by two more `0`-heal `Flash Heal`s on `Syntak Arrow` at `3:41.66` and `3:43.72`). Putting that one `3:36.44` cast on `Jet Lagg` saves the co-healer's life and elixirs.

---

### 5.3 Trash Pull F27 (`Vor'danaar Huntress`): Watching Main Tank `Dingyy Il` Die Fully Buffed (`0:11.22 → 0:14.22`)

In **F27 (`dur = 47.32s`, `start = 2,717,770`)**, Protection Warrior **Dingyy Il** died at **`0:12.12`** after eating **`10,559` damage** across `27` hits (`Vor'danaar Sentry` `Shoot [sp=1300398]` ×10, `Vor'danaar Huntress` `Glaive [sp=1300342]` ×4 + `Melee` ×11, `Vor'danaar Priestess` `Melee` ×1) with **`0` healing and `0` `Power Word: Shield` from Maes Tro**. Cross-referencing `ALL_TRASH_COMBINED` casts and exact buff uptimes reconstructs both healers to **`0.02` seconds**:

- **Pre-Pull (`-28.33s` to `0:00.00`):** `Jet Lagg` died at the end of **F26 Chillhowl** (`2:37.53`). Dingyy Il pulled F27 just **`28.33s`** after Chillhowl died — **while Maes Tro was mid-10s `Resurrection [sp=20770]`** on Jet Lagg!
- **`0:00.00 → 0:04.22` (`Dingyy Il`: `100% → 57.3% HP`):** Maes Tro finishes the in-combat `Resurrection [sp=20770]` (`1` cast inside `ALL_TRASH_COMBINED`); Jet Lagg stands up at **`0:04.22`** (verified via Jet Lagg's passive `Poised [sp=1328827]` logging **`43.1s`**: `47.32s - 43.1s = 4.22s`).
- **`0:04.22 → 0:11.22` (`7.00s` Zero-Heal Gap; `Dingyy Il`: `53.6% → 6.9% HP`):** Maes Tro spends `7.0s` out of range / drinking / walking without tossing an instant `PW:Shield` or `PoM`. At `0:09.32`, freshly-rezzed Jet Lagg casts `Mark of the Wild [sp=9885]` instead of healing.
- **`0:11.22 → 0:14.22` (THE THREE-PRAYER FUNERAL SERVICE):**  
  Maes Tro's and Jet Lagg's identical `ALL_TRASH_COMBINED` buff uptimes (`Prayer of Fortitude: 36.1s`, `Prayer of Spirit: 34.6s`, `Prayer of Shadow Protection: 33.1s` — spaced by **exact `1.50s` GCDs**) tell the whole story:
  - **`0:11.22`** (`47.32s - 36.1s`, with **Dingyy Il at `719 → 360 HP` [`3.5%`], `0.90s` from death!**): Maes Tro casts **`Prayer of Fortitude [sp=21564]`**!
  - **`0:12.12`**: **Dingyy Il DIES** to `Vor'danaar Sentry` `Shoot` (`360` + `140` overkill) — while **already having** Fortitude, Spirit, and Shadow Protection active!
  - **`0:12.72`** (`47.32s - 34.6s`, `0.60s` post-mortem): Maes Tro finishes the set with **`Prayer of Spirit [sp=27681]`**!
  - **`0:14.22`** (`47.32s - 33.1s`, `2.10s` post-mortem): And caps it off with **`Prayer of Shadow Protection [sp=27683]`**!

One instant **`Power Word: Shield [sp=10901]`** (`1,022` absorb) or **`0`-Mana `Divine Grace [sp=1277378]`** (`~2,100` heal — off CD and Dingyy was well under `<50%` HP!) at `0:04.5` or `0:11.22` saves the tank cold. Buffing the dead tank's memory can wait 35 seconds until combat drops.

---

## 6. Dispels, Utility & Offensive Weaving vs. Progress, Vexillum & Barrow Top-20

### 6.1 The `0 / 153` Dispel Audit (The Pacifist Run)

Across all 42 fights in `GDajkbXBRAv4wfgd`, the raid executed **`153` dispels** — and **Maes Tro contributed `0` of them** (`0x Dispel Magic [sp=988]`, `0x Abolish Disease [sp=552]`):

| Dispel Caster | Class / Role | Defensive Dispels | Offensive Purges | Total (`153`) | What They Covered While Maes Tro Cast `0` Dispels |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Jet Lagg** | Resto Druid (Co-Healer) | `47` (`39` Abolish Poison, `8` Remove Curse) | `0` | **`47`** | `Ruinous Blight`, `Poisoned Knife`, `Poison Charge`, `Curse of Doom` (`7x` F20), `Curse of Weakness` |
| **Claude Pal** | Retribution Paladin (DPS) | `43` (`Cleanse`) | `0` | **`43`** | `43` DPS GCDs spent cleansing `Poisoned Knife`, `Poison Charge`, `Ruinous Blight`, `Lunar Cascade`, `Serpent Sting` |
| **Zhaadrom** (Pet) | Warlock's **Felhunter** (`8s` CD) | `4` (`Devour Magic`) | **`26`** (`Devour Magic`) | **`30`** | **Had to dispel `Lunar Cascade` off Maes Tro himself (F1)** + `26` enemy Magic buffs (`Renew`, `Bloodlust`, `Regrowth`)! |
| **Eg Bert** | Protection Paladin (Tank) | `19` (`Cleanse`) | `0` | **`19`** | `19` tanking GCDs spent cleansing `Ruinous Blight` on F10 Khalith! |
| **Mass Totems** | Enhancement Shaman (DPS) | `2` (`Cure Poison`) | `7` (`Purge`) | **`9`** | `9` melee GCDs purging `Vor'danaar` `Renew [1300352]` (`F27/F30/F32`) & `Blackmaw` `Bloodlust [1299956]` (`F20`) |
| **Dingyy Il** / **Dis Enchanting** | Prot Warrior / Warlock | `1` (`Will to Survive`) | `4` (`Shield Slam`) | **`5`** | `Shield Slam` purged `Regrowth` (`F26`), `Renew` (`F30/F32`), `Bloodlust` (`F20`) |
| **Maes Tro** | **Holy Priest** | **`0`** | **`0`** | **`0`** | **`Dispel Magic [sp=988]` strips 2 Magic effects/GCD with `0s` CD on friendlies OR enemies!** |

**Five High-Impact Missed `Dispel Magic [sp=988]` Targets:**
1. **F37 Torment of the Sayaad — Co-Healer `Jet Lagg` Left in a Full `6.0s` `Hammer of Justice [sp=10308]` Stun:** When `Primal Attraction [sp=1292376]` charmed raiders, a MC'd Paladin stunned **Jet Lagg** for **all `6.00` un-dispelled seconds**! Later at `1:52.93`, the Warlock's Felhunter had to dispel Magic `Stormstrike [sp=17364]` off `Dis Enchanting`. (Progress's **Feyo One** cast `4x Dispel Magic` on bosses; `#1` Council Holy Priest **Dark Dawns** cast `9x` in a single fight!)
2. **Vor'danaar Packs (`F27, F30, F32, F40`) — `21x` Enemy `Renew [sp=1300352]` (`~2,050`/tick!):** Instead of Maes Tro stripping 2 buffs/GCD, the raid leaned on an 8s-CD Felhunter (`15x`), Enh Shaman `Purge` (`4x`), and `Shield Slam` (`2x`).
3. **F20 Blackmaw Ursa (`4m 17.5s` Trash Pull) — `13x` Enemy `Bloodlust [sp=1299956]`:** `Blackmaw Shaman` and `Legashi Spiritcaller` cast Magic `Bloodlust` 13 times while Maes Tro wanded for `47.3%` of the pull (`0` `Dispel Magic`!).
4. **F26 Chillhowl Boss Add (`Deepscar Seer`) — `3x` Enemy `Regrowth [sp=1300581]`:** Purged `2x` by Felhunter, `1x` by `Shield Slam`, `0x` by Maes Tro.
5. **F1 Fungal Abomination & F24 Frost Giant — `Lunar Cascade [sp=1283850]` & `Frost Nova [sp=1300193]`:** `Lunar Cascade` ticked `7.9s` (`894` dmg) on **Maes Tro** until `Zhaadrom` rescued him (`0:56.84`), and ticked its **entire `12.0s` duration (`1,617` dmg)** un-dispelled on `Jet Lagg`! *(Looking ahead to Boss 9 **`Umbrinoth`** in [Barrow Deeps Boss Meta](../../wiki/bosses/barrow-deeps.html): `Marks of the Legion [sp=1296016]` applies Magic `Mark of Chaos [1295767]` (`~260/s`) every `40s` — owning `Dispel Magic` is mandatory for a `9/9` clear!)*

---

### 6.2 Offensive Weaving on Low-Damage Bosses (`F18 Amethrax` `9` Parse / `50%` OH vs. Top Holy Priests)

On **F18 Amethrax (`2:11`)**, raid damage was minimal (`Geode Pulse [sp=1305867]` every ~30s). Instead of pivoting to damage while Jet Lagg already overhealed `57.6%`, Maes Tro cast **`30` max-rank `Renew`s (`59.75%` OH = `41,746` wasted healing)** and **`31` wand `Shoot [sp=5019]` attacks (`13.33%` miss rate, `2,422` damage = `18.4 DPS`)**, landing a **9th-percentile parse (`409.9 HPS`, `49.84%` OH)**. Across all 8 bosses, `162` wand shots dealt just **`12,693` damage (`9.3 DPS`)**.

Check the actual Classic+ Forever Spell Damage math ([Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html)):
- **`Spiritual Guidance 5/5 [sp=14901]`** converts `25%` of Spirit into **Healing Power** (`+100` Heal at `400` Spirit) and **`8%` of Spirit into Spell Damage** (`+32` SP at `400` Spirit — nerfed from Vanilla's `25%` damage, though still stacking on top of Maes Tro's `+34` staff enchant, `+16` head/legs, `+8` bracer, `+4` neck, `+7` Royal Seal, and `+7` Serenity Field = **`~108+` total Spell Damage**!).
- Combined with **`Divine Fury 5/5`** (`-0.5s` `Smite` / `Holy Fire` cast time) and **`Holy Specialization 5/5`** (`+5%` Holy crit), pure Holy Priests (`20/31/0` and `17/34/0`, zero Shadow points) blow wanding out of the water:
  - **Athela Wodfyr** (`20/31/0`): **`598.5 DPS`** on Well of Sorrow;
  - **Holy Brad** (`20/31/0`): **`404.6 DPS`** on Chillhowl, **`301.2 DPS`** on Tangleclaw, **`247.7 DPS`** on Torment, **`189.6 DPS`** on Sonya;
  - **Oernie Ratnold** (`17/34/0` — Maes Tro's exact split!): **`270.8 DPS`** on Tangleclaw;
  - **Catgirl Nya** (`20/31/0`): **`241.2 DPS`** on Amethrax (**13×** Maes Tro's `18.4` wand DPS!);
  - **Lelzzmann Forever** (`17/34/0`): **`223.1 DPS`** on Khalith; and `#1` Chillhowl HPS Priest **Daddy Doodle** (`1,266.1 HPS`) still tagged `Shadow Word: Pain [sp=10894]` on pull (`1,411` dmg = `21.1 DPS` from 1 GCD!).

On low-damage fights like Amethrax, hold `PoM` on CD, pre-shield `Geode Pulse`, drop **`Shadow Word: Pain [sp=10894]`**, and spend those `31` wand globals casting **`Holy Fire [15261]` → `Smite [10934]`** (`+25,000–40,000` free boss damage!).

---

## 7. Gear, Enchants, Biome Trinkets & Consumables Audit

### 7.1 Gear, Enchants & Barrow Deeps Biome Trinket Audit (Wiki-Verified Phase 1 Rules!)

Maes Tro wore `6/8 Virtuous` (Tier 0.5, unlocking `2pc` `+8` All Res, `3pc` `+8` MP5, `4pc` `5%` `200`-Mana proc `Sudden Insight [450554]`, and `6pc` `Divine Protection [27779]`) with `416` Intellect (`408` on F41), `400` Spirit, `315` Stamina, and `28` Crit Rating across all 8 bosses (0 swaps). Cross-checking every slot against [Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html) and [Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html):

| Slot | Maes Tro Item (ilvl / ID) | Maes Tro Enchant / Oil | Classic+ Forever Phase 1 BiS & Barrow Top-20 (`n=180`) Standard | Gap & Action |
| :--- | :--- | :--- | :--- | :--- |
| **Weapon + Off-Hand** | `Glowing Brightwood Staff` (`54` / `812`, 2H) | `+100 Heal / +34 Dmg [8212]` + **`Lesser Mana Oil [2625]`** | **`1H + Off-Hand` beats ALL P1 staves!** (`Fang of the Forlorn [278223]` / `Matron's Call [278551]` / `Gift of the Elven Magi [13360]` + `Penelope's Rose [15805]` / `Despair's End [278405]` / `Lei [19312]`) w/ **`Enchant Weapon - Insight [8216]`** (`35%` proc, `45s` ICD → **`+100%` Spirit for `10s` `[1299796]`**, `21–26%` uptime!) + OH **`Excellent Spirit [7660]` (`+12` Spi)** or **`Wisdom [7661]` (`+6` Int/`+5` Spi)** + **`Lesser Mana Oil [2625]`** | **#1 Gear Upgrade:** Ditch ilvl `54` 2H staff for **1H + enchanted OH** with **`Insight [8216]`** (`+100%` Spirit = `+100` Heal + `+125` in-cast MP5 during procs!). **Credit:** Your **`Lesser Mana Oil` (`+20` Heal, `+10` MP5) IS Phase 1 BiS** (`Brilliant Mana Oil` is Phase 2 Zul'Gurub-locked!). |
| **Shoulder** | `Virtuous Mantle` (`65` / `226951`) | **`NONE` (Unenchanted)** | `Chromatic Mantle of the Dawn` **`+5 All Res [2488]`** (or `+5 NR [2486]`); BiS gear: `Pauldrons of Conviction [280917]` (T1) or **Rare PvP Mantle + Boots (`+44` Heal 2pc!)** | Apply `+5 All Res [2488]` immediately (only P1 shoulder enchant!). |
| **Back** | `Hide of the Wild` (`62` / `18510`) | `Armor +60 [884]` | **`+5 All Resistances [1888]`** (`Hide of the Wild` is used by `3/3` `#1` deep dives!) | Keep `Hide of the Wild`; re-enchant to **`+5 All Res [1888]`**! |
| **Head / Legs** | `Virtuous Crown` (`60`) / `Virtuous Skirt` (`66`) | **`+8 Heal/SP [2544]`** ×2 | **`Arcanum of Focus [2544]`** (`3/3` `#1` deep dives!) or `Mystic Rugged Armor Kit [8492]`; raid upgrades: `Circlet of Preserved Moments [278940]` (`+86` Heal), `Lucid Slumber Leggings [278448]`, `Legwraps of Gathering Flame [278970]` (`+88` Heal stationary) | **BiS enchants** already applied! |
| **Neck / Wrist / Feet** | `Animated Chain` (`62`) / `Virtuous Bracers` (`65`) / `Boots of Conviction` (`70`) | **`+11 Heal/+4 SP [8219]`** / **`+24 Heal [2566]`** / **`Speed +8% [8737]`** | Exact BiS Forever enchants (`[8219]`, `[2566]`, and true `+8%` **`Speed [8737]`** over nerfed `+4%` Minor Speed `[911]`!) | **BiS enchants across all 3 slots** — zero changes needed. |
| **Chest / Hands** | `Virtuous Robe` (`60`) / `Virtuous Mitts` (`55`) | `Int +10 [1893]` / `Haste +1% [931]` | BiS Chest: Tailor **`Truefaith Vestments [14154]`** (`+73` Heal, `-2s` Fade CD!) or `Robe of Unseen Whispers [278420]` / T1 Chest; **3/3 `#1` deep dives** run **`Mystic Rugged Armor Kit [8492]`** (`+6` SP/Heal + `+40` Armor) on Hands (and 2/3 on Chest; `+1%` Haste `[931]` is also solid P1!) | Solid P1 enchants; chase `Truefaith` / `T1 5pc` (`-1.0s` `PoM` CD `[1301703]`!) while keeping `Virtuous 4pc` (`200`-Mana proc) until upgraded. |
| **Waist / Rings** | `Stagspeaker Sash` (`68`) / `Band of Mending` (`62`) + `Fordring's Seal` (`63`) | — | `Belt of Restorative Gales [278272]` (`+59` Heal), `Warden's Signet of Resolve [275983]` (Barrow Exalted), `Blessed Band of Light [272407]` | Strong; farm Barrow Exalted `Warden's Signet [275983]` + `Blessed Band`. |
| **Trinkets** | **`Serenity Field` (`65` / `272439`)** + **`Royal Seal of Eldre'Thalas` (`62` / `18469`)** | — | **Barrow Deeps Live Top-20 (`n=180`):** **`#1 Serenity Field (73.9%)`** + **`#2 Royal Seal (69.4%!)`** + `#3 Darkmoon Card: Blue Dragon [19288] (27.8%`, **`40%` on Sonya**!) | **100% BiS Barrow Deeps pair!** Barrow's **`Cavernous` biome unlocks `+16` Spirit `[1318480]`** on `Royal Seal`! Just **press `Serenity [1291103]` every boss** (`+72` Spi → **`+144` Spi during `Insight`**!) and farm `Blue Dragon` for `4:30+` Sonya & `8:00` Umbrinoth. |
| **Wand** | `Wand of Eternal Light` (`57` / `22254`) | — | `Torch of Light [279246]` (`+17` Heal, `+11` Spi) / `Wand of Pale Light [278305]` (`+24` Heal) | Easy upgrade as Barrow drops roll in. |

---

### 7.2 Consumables, `R-0054` Elixir Overwrite Rules & Mana Discipline

1. **The 4-Boss `Inner Fire [sp=10952]` Blackout (`0%` Uptime on `F18, F21, F26, F34`!):**  
   After dying at `3:29.56` on **F10 Khalith**, Maes Tro played **over 45 consecutive minutes** — `F18 Amethrax`, `F21 Elder Tangleclaw`, `F26 Chillhowl`, and `F34 Del'lynar Songwood` — with **`0%` `Inner Fire` (`-1,395` Armor)** until dying a *second* time on Del'lynar finally prompted a re-buff before F37 Torment.
2. **Elixirs Present on Only `2 / 8` Bosses (`F10` & `F34`) + Classic+ Forever's `R-0054` Elixir Stacking Math:**  
   Maes Tro ran `Greater Cleric's Elixir [sp=1250926]` (`+40` Heal) + `Greater Mageblood Elixir [sp=1250948]` (`+20` MP5) ONLY on **F10 Khalith** (plus `Elixir of the Whale [sp=1250981]`) and **F34 Del'lynar** — losing them to deaths on both fights and running **zero elixirs on `6 / 8` bosses (`F4, F18, F21, F26, F37, F41`)**! On Classic+ Forever ([Consumables & Enchants](../../wiki/mechanics/consumables-and-enchants.html)), flasks stack with **all** non-conflicting elixirs — lock in this exact 4-bottle stack after every death:
   - **`Greater Cleric's Elixir [1250926]`** (`+40` Healing Power)
   - **`Greater Mageblood Elixir [1250948]`** (`+20` MP5)
   - **`Elixir of the Phalanx [1250920]`** (`+400` Health + `+500` Armor — strictly outclasses & overwrites `Elixir of Greater Fortitude [1250931]`!)
   - **ONE Crit Elixir (`ElixirCritGroup`):** **`Elixir of the Mongoose [17538]`** *(or `Elixir of the Whale [1250981]`)*. **Forever `R-0054` Gold-Saver Trick:** Under `Prayer of Spirit [27681]` (`+40` Spirit), the `+25` Spirit on `Elixir of the Whale` is **100% overwritten**, leaving ONLY its **`+2%` ALL Crit**! Drinking cheap **`Elixir of the Mongoose`** gives the **exact same `+2%` Heal Crit** plus `+25` Agility (free armor & dodge) — why **3/3 `#1` Holy Priest deep dives** drink `Mongoose`! Pair with **`Rumsey Rum Black Label [25804]`** (`+15` Stamina = `+225` / `+247.5` HP w/ Kings) for survival checks or **`Kreeg's Stout Beatdown [22790]`** (`+25` Spirit, `-5` Int) for pure throughput/regen.
3. **Mana & Cooldown Leaks (`0` Dark Runes, `0` Valid `100%`-SP Downranks, Missed `Serenity` & Botched `Inner Focus`):**  
   - **`0` `Dark Runes [sp=27869]`** (separate `2m` Cat `1153` CD from `Major Mana Potion [17531]`; `Holy Binding` effortlessly offsets the `600–1,000` self-damage!). Compare: Jet Lagg `4`, Feyo One `3`, Milli White `3`, `#1` Sonya `2` in one fight.
   - **`0` `100%`-SP downranks:** Add **`Renew R7 [sp=10927]`** (`MaxLevel 49`, `100%` SP coeff, `225` net mana = `-103` mana vs R9, `6.91 HPM` — Feyo One cast `78x` R7 vs `43x` R9!) and **`Greater Heal R2 [sp=10963]`** (`MaxLevel 51`, `100%` SP coeff, `387` net mana = `5.16 HPM` for tank `Inspiration` fishing!). **Never touch `Heal R4 [6064]`** (`55%` SP trap from the broken sim APL!).
   - **`Serenity [sp=1291103]` (`Serenity Field`) skipped** on **F34 Del'lynar** and **F37 Torment** (despite sitting off cooldown for `5m 08s` after F35 trash!), and pressed only once on `3:46` Khalith and `4:32` Sonya.
   - **`Inner Focus [sp=14751]` mis-used** on non-critting `PW:S` (F10 `3:25.84`), wasted on a **cancelled `PoH`** (F41 `4:21.33 → 4:22.12`), skipped on **F26 Chillhowl**, and held until `1:54.13` on F18 Amethrax (`17.3s` idle → 3 aborted `PoH`s at `2:00.42`, `2:02.70`, `2:04.27`) — one more reason dropping `Inner Focus` for `20/31/0` `Soul Warding` is pure upside!

---

## 8. Ten Ultra-Specific, Numbers-Backed Coaching Tips for Maes Tro

### Tip 1: Respec `17/34/0` → `20/31/0` (`Imp PW:S 3/3 [14748]` + `Soul Warding 1/1 [402000]`, Dropping `Inner Focus`) and Convert 35% of Your `Renew` Casts Into `150`-Mana Pre-Emptive Shields
- **The Math:** You cast `Power Word: Shield [sp=10901]` only **`8` times across all 8 bosses (`15,334` absorb = `1.89%` of healing)** while rolling **`271` max-rank `Renew [sp=10929]`s** that rotted at **`45.55%` overheal (`280,420` wasted healing)** behind Jet Lagg's Druid HoTs. In the live `2026-12-30` meta ([Classic+ Forever Priest Holy Wiki Brain](../../wiki/classes/priest-holy.html)), **`20/31/0` wins `18 / 22` Phase 1 World `#1`s (`7/9` Barrow Deeps)** and powers Progress's **Feyo One (`327` boss `PW:Shield`s = `390,053` healing = `37.71%` of his output at `3.97%` OH!)**: `Imp PW:S 3/3` gives **`+20%` absorb (`~1,236+`)**, while `Soul Warding` cuts CD **`4s → 0s`** and Mana cost **`-60%`** — stacking with `Mental Agility 3/3` (`-10%`) to drop `PW:S R10` to **`150` Mana (`8.24 HPM`)**!
- **Exact 51-Point Swap:** Drop **`Inner Focus 1/1`** (all `3/3` `#1` deep dives skip it to keep `Mental Agility 3/3`!) + add `Imp PW:S 3/3` + `Soul Warding 1/1` (`17 → 20` Disc). In Holy (`34 → 31`), trim `Litany of Light` (`2/2 → 1/2`, actual `1.60.1` curve is `5%/10%`) and either trim `Holy Spec` (`5/5 → 2/5`, `+1` `Twilight Focus 3/3`) to keep `Divine Fury 5/5` (**General / Tank-Flex**), OR drop `Divine Fury` (`5/5 → 0/5`) for `Holy Spec 5/5 + Twilight Focus 3/3 + Holy Nova 1/1 + Holy Reach 1/2` (**Throughput**). Pre-shield raid bursts (`Geode Pulse`, `Arcane Orb`, `Ruinous Blight`, `Stalagmite Upheaval`, `Fan of Knives`) *before* Druid HoTs ever tick!

### Tip 2: Never Chain-Cast 3 Raid `Prayer` Buffs Mid-Pull While Your Main Tank Is Actively Dying (`F27 @ 0:11.22` Forensics)
- **The Math:** On **F27 (`Vor'danaar Huntress`)**, after finishing your mid-pull `Resurrection [sp=20770]` on Jet Lagg at `0:04.22`, you cast **zero heals for `7.00s`** and then spent **three consecutive `1.50s` GCDs at `0:11.22` (`Prayer of Fortitude [21564]`), `0:12.72` (`Prayer of Spirit [27681]`), and `0:14.22` (`Prayer of Shadow Protection [27683]`)** — while **Dingyy Il sat at `360 / 10,419 HP (3.5%)` and died at `0:12.12` (`10,559` damage taken, `0` heals received, `140` overkill)**!
- **Action:** Hard rule after any combat-adjacent rez: **stabilize tanks first (`PW:Shield` + `PoM` + `Flash Heal` / `0`-Mana `Divine Grace`), finish the trash pull, and cast `~8,000`-mana raid `Prayers` out of combat** (and call on voice for tanks to hold 5 seconds whenever you're mid-10s `Resurrection`).

### Tip 3: On Del'lynar (`F34`), Self-Shield / Self-`Divine Grace` on Your First Open GCD Below `40%` HP — and Heal Strictly Through Raid Frames
- **The Math:** Across `3.48s` (`1:48.42 → 1:51.90`), you ate `Arcane Orb` (`939` + `Arcane Vulnerability [1298674]`) → detonation (`1,340`) → avoidable `Inexorable Advance [1297898]` (`3,349`, `0` hits in Progress!) → `3` ticks of `Overflowing Mana [1297905]` (`759 + 679 + 573`, **`29` overkill**). At **`1:50.22` (`1,589 HP = 27.2%`)**, you spent your open GCD **refreshing an active `Renew` on `Jet Lagg`** while `PW:Shield` (`0` casts), `Divine Grace` (`0` casts, `0` mana, `<50%` HP!), and `Serenity` (`0` casts) sat ready — and at **`2:05.38`** in angel form cast `Flash Heal` onto **`Windfury Totem III` (`amt=0`)**.
- **Action:** The instant `Arcane Vulnerability` hits or you dip `<40%` HP, press **self-`PW:Shield [10901]`** or **self-`Divine Grace [1277378]`** while strafing out of `Overflowing Mana` (`0.5s` ticks). Keep **`Elixir of the Phalanx [1250920]`** (`+400` HP / `+500` Armor) or **`Rumsey Rum Black Label [25804]`** (`+15` Stam = `+225–247.5` HP in Forever's `15` HP/Stam tuning!) active — even `+2` Stamina beats `29` overkill — and heal strictly via raid frames so totems never intercept a heal.

### Tip 4: On Khalith (`F10`), Press `Fade [sp=10942]` the Millisecond a Tank Dies, Never Burn `Inner Focus` on `PW:Shield`, and Triage Dying Healers in Angel Form
- **The Math:** Three cascading errors fueled Deaths `#5`, `#7/#9`, and `#8`: (a) leaving `Eg Bert` with **`0` direct heals/re-shields for `7.89s` (`3:14.04 → 3:21.93`)** after `Divine Grace` had cleared his `Weakened Soul` (`547` overkill); (b) wasting **`Inner Focus [14751]` (`+25%` crit) at `3:25.84` on non-critting `PW:Shield`** onto Dingyy while casting **`0` `Fades`** as loose `Broodweaver Arrax` crushed you twice (`3,384` @ `3:27.54` + `3,343` raw @ `3:29.55`); and (c) landing an angel `Flash Heal` onto **100%-HP `Syntak Arrow` (`0` heal) at `3:36.44`** just **`1.07s` before `Jet Lagg` died by `508` HP (`3:37.50`)**!
- **Action:** Tank dies → immediate **`Fade [10942]` + self-`PW:Shield`**. If you ever keep `Inner Focus` in `17/34/0`, pair it strictly with **`Prayer of Healing R4 [10961]`** (`1,030` Mana saved + 5–7 crit rolls!). Inside `Spirit of Redemption`, scan healer and tank frames first — never tunnel a full-HP Hunter.

### Tip 5: Weaponize Human Racial `Divine Grace [sp=1277378]` (`10m` CD, `0` Mana, `<50%` HP) for Double-`PW:Shield` Rescues (`5–7` Uses/Raid vs. `2`!)
- **The Math:** You pressed `Divine Grace [sp=1277378]` only **twice in 80 minutes** (`F10 @ 3:14.04` for `1,952` on Eg Bert; `F41` for `2,163` on Dingyy Il — `0.00%` OH, crits to **`3,039`** on `#1` Sonya!). While its **`10-minute cooldown` and `<50%` HP target rule** mean it won't be up on every boss, leaving it idle for `45+` minutes missed **`F27`** (Dingyy at `3.5%` HP!) and **`F34`** (you at `27.2%` HP!). Crucially, your own `F10 @ 3:14.04` log confirms it **strips `Weakened Soul [sp=6788]`**!
- **Action:** Pair `Soul Warding` + `Divine Grace` as your emergency **`PW:Shield` → `Divine Grace` (`0` Mana!) → immediate 2nd `PW:Shield`** combo to inject **`~4,400–5,500` instant effective HP + absorb** across 3 GCDs on `Dreadful Pierce`, `Shadow Strike`, `F27` trash saves, or `F34` self-saves (`5–7` clutch casts per 80-minute raid!).

### Tip 6: Pre-Cast `Prayer of Mending R3 [sp=1240827]` at `-3s` and Close Your `18s–38.5s` Cooldown Gaps (`61%` → `85%+` Utilization)
- **The Math:** `Prayer of Mending` (`10.0s` CD, `9.0s` w/ T1 5pc, `292` net Mana) averaged **`3,086` effective healing per instant cast on bosses** (`23.67%` OH) — **2.5×** the effective value of max-rank `Renew` (`1,237`, `45.55%` OH)! Yet you hit only **`82 / ~134` theoretical boss casts**:
  - **F10 Khalith (`9 / 22`):** First cast waited until **`0:38.54`**, plus `22.9s`, `31.7s`, `22.0s`, and `23.1s` gaps (`~13` missed casts = `~36,000` lost healing!).
  - **F18 Amethrax (`6 / 13`):** `22.6s`, `23.9s`, and `32.5s` gaps.
  - **F4 Well (`8 / 13`) & F26 Chillhowl (`10 / 16`):** Waited **`0:26.98`** on Well and **`0:23.96`** on Chillhowl for your first cast!
- **Action:** Pre-cast `PoM` on the tank **`-3s` pre-pull** (CD ticks immediately on engagement!) and fire it on cooldown (`5.0–5.8 CPM` on `#1` parses) ahead of every `Renew` or wand global. *(If PoM gets stranded on an undamaged ranged player, force it to bounce with `26`-mana **`Lesser Heal R1 [sp=2050]`** — `Renew` does NOT trigger `PoM`, and recasting `PoM` cancels active charges!)*

### Tip 7: Use Forever's 40-Yard `Prayer of Healing R4 [10961]` on AoE Bosses & Direct Heals (`GH R2/R4` / `FH R7`) to Keep Tank `Inspiration [14893]` Above `60%`
- **The Math:** Two kit tools went under-used all night:
  1. **AoE (`F4 Well of Sorrow`):** Forever's `PoH R4 [10961]` targets **ANY raid party within `40 yd` (`44–48 yd` w/ `Holy Reach`) and heals party pets uncapped** (`5–6+` targets = half a 10-man raid per cast!). On **F4 Well**, `#1 Efeles Lightborn` cast **`54x PoH` (`1,192.0 HPS` from PoH alone)** vs your **`1x PoH` + `59x Flash Heal`** (`71.3%` `Holy Binding` self-OH!).
  2. **Tank `Inspiration [14893]` (`+25%` Armor):** Because **`Renew` crits do NOT proc `Inspiration`**, casting `0` `Greater Heal`s on `5/8` bosses (plus `16 / 52` aborted `GH` start-casts = `30.8%`!) left tank `Inspiration` at **`~9–17%` on Khalith (`0%` on Eg Bert's `42.8s` death window!)** and **`~22–29%`** on Amethrax, Tangleclaw, Del'lynar, and Sonya. Compare **Torment** (`#1` `17/34/0` `Calu Fourtwenty`: **`19x Greater Heal [10965]` at `0.05%` OH = `1,234.6 HPS`** vs your **`0x GH` + `37x Renew` at `47.5%` OH = `582.5 HPS`**!).
- **Action:** Alternate `PoH R4` Group 1 ↔ Group 2 on Well, Chillhowl, and Umbrinoth Fel Imp waves, and weave **`Greater Heal R2 [10963]`** (`100%` SP downrank, `387` Mana — **NEVER `Heal R4 [6064]`'s `55%` trap!**) / `GH R4` / `FH R7` on active melee tanks whenever `Inspiration` drops.

### Tip 8: Reclaim `Dispel Magic [sp=988]` & `Abolish Disease [sp=552]` (`0 / 153` Raid Dispels!)
- **The Math:** Sitting at **`0 / 153` dispels** left co-healer **Jet Lagg in a full `6.0s Hammer of Justice [10308]` stun on F37 Torment** and a **full `12.0s Lunar Cascade [1283850]` DoT on F1**, made Warlock pet **Zhaadrom** dispel *you* on `F1` and carry `26` offensive purges, and taxed our DPS (`Claude Pal` `43x`, `Mass Totems` `9x`) and tanks (`Eg Bert` `19x`, `Dingyy Il` `4x`) for `75` combat globals!
- **Action:** Bind `Dispel Magic [sp=988]` (`0s` CD, strips **2 Magic effects/GCD** on friendlies OR enemies):
  - **Defensive Priority:** `Hammer of Justice [10308]` / `Stormstrike [17364]` (**F37 Torment**), `Lunar Cascade [1283850]` (**F1–F14**), `Frost Nova [1300193]` (**F24**), and **`Mark of Chaos [1295767]`** every `40s` on **Boss 9 `Umbrinoth`**!
  - **Offensive Purge Priority:** `Renew [1300352]` on `Vor'danaar` packs (**F27–F32, F40**), `Bloodlust [1299956]` on `Blackmaw` packs (**F20**), and `Regrowth [1300581]` on `Deepscar Seer` (**F26**).

### Tip 9: On Low-Damage Bosses Like `F18 Amethrax` (`9` Parse, `50%` OH), Swap `31` Wand Shots (`18.4 DPS`) for `Holy Fire → SW:Pain → Smite` Weaving (`240+ DPS`)
- **The Math:** On **F18 Amethrax**, Jet Lagg already overhealed `57.6%`, so your `30` max-rank `Renew`s hit **`59.75%` overheal** while `31` wand `Shoot`s (`13.33%` miss rate) added only `2,422` damage (`18.4 DPS`). With `Spiritual Guidance 5/5` (`+32` SP at `8%` of `400` Spirit) + gear/enchant SP (`~108+` total SP) + `Divine Fury` + `Holy Spec`, zero-Shadow Holy Priests pull **`241–598 DPS`** (`Catgirl Nya` `241.2 DPS` on Amethrax, `Oernie Ratnold` `270.8 DPS` in `17/34/0` on Tangleclaw, `Holy Brad` `404.6 DPS` on Chillhowl).
- **Action:** Whenever raid HP is cruising and mana is `>50%` (Amethrax, early Tangleclaw/Torment, trash mop-up), drop `60%`-OH `Renew`s and put the wand away: keep `PoM` rolling, pre-shield `Geode Pulse`, apply **`Shadow Word: Pain [sp=10894]`**, and cast **`Holy Fire [15261]` → `Smite [10934]`** (`+25k–40k` extra boss damage!).

### Tip 10: Upgrade to `1H + Off-Hand` With `Insight [8216]`, Lock In Your Post-Death Self-Buff/Elixir Stack, and Add `Renew R7 [10927]` + `Dark Runes [27869]`
- **The Math:**
  1. **Weapon & Enchants (Keep Your P1 BiS `Lesser Mana Oil`!):** Swap your ilvl `54` 2H staff for **`1H + Off-Hand`** (`Fang of the Forlorn` / `Matron's Call` / `Gift of the Elven Magi` + `Penelope's Rose` / `Despair's End`) with **`Enchant Weapon - Insight [ench=8216]`** (`35%` proc, `45s` ICD → **`+100%` Spirit for `10s` `[1299796]`**, `21–26%` uptime on `#1` Priests — doubling your `Serenity Field` active to **`+144` Spirit**!) + OH **`Excellent Spirit [7660]` (`+12` Spi)** or **`Wisdom [7661]` (`+6` Int/`+5` Spi)**. Keep **`Lesser Mana Oil [2625]`** (verified Phase 1 BiS!), enchant unenchanted **Shoulders (`+5 All Res [2488]`)**, and upgrade **Cloak (`+5 All Res [1888]` over `Armor +60 [884]`)**.
  2. **Post-Death Re-Buff Routine:** Never repeat the **4-boss `Inner Fire [10952]` blackout (`F18–F34`)** or **`6 / 8` zero-elixir bosses** — after any death, immediately re-apply `Inner Fire` + **`Greater Cleric's [1250926]`** + **`Greater Mageblood [1250948]`** + **`Elixir of the Phalanx [1250920]`** (`+400` HP / `+500` Armor) + **`Elixir of the Mongoose [17538]`** (cheapest `+2%` Heal Crit under `Prayer of Spirit` per `R-0054`!) + `Rumsey Rum` / `Kreeg's`.
  3. **Endurance Toolkit for `4:30` Sonya & `8:00` Umbrinoth:** Bind **`Renew R7 [sp=10927]`** (`100%` SP coeff, `-103` mana vs R9; Feyo One cast `78x` R7!), carry **`Dark Runes [sp=27869]`** (`0` used all night; separate `2m` CD from Mana Pots!), press **`Serenity [sp=1291103]`** on **every** boss (`0` uses on F34 & F37!), and keep farming `Darkmoon Card: Blue Dragon [19288]` (`40%` Top-20 on Sonya) for long endurance fights!