# Shakin Bacøn — Retribution Paladin Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` (Hyjal Summit 13/13, Zone 3002 — Classic+ Forever) | **Spec:** Retribution Paladin (`12/8/31`) | **ilvl:** `64` (`F1–F44`) → `65` (`F46`)  
**Overall Summary:** **`735.1` Boss DPS** (`1,455,157` dmg over `32:59.54`, `74.8` avg WCL parse, `0` boss deaths) | **`463.8` Trash DPS** (`543,729` dmg over `19:32.42`, `1` trash death on `F19`) | **`1,053.99s` boss / `724.40s` trash (`1,778.39s` total) dead-gap seconds `>2.5s`** (rising to `1,139.49s` boss / `821.39s` trash when filtering out `Seal of Command [20424]` melee procs and including zero-cast trash pulls).

> **Executive Verdict:** Your `+73.2` Boss DPS lead over same-raid mirror **Claude Pal** (`735.1` vs `661.9`) is an optical illusion created by Claude dying at `17.12%` on `F44 Nythus` (`184.0` DPS) and going `65.84%` active on `F24 Ala'ro` (`439.7` DPS). Across the **11 clean bosses where both Paladins stayed alive**, ilvl `61` Claude Pal actually out-damaged your ilvl `64–65` (`763.6` vs `757.0` DPS; `78.9` vs `78.2` avg parse) and crushed you on clean single-target checks (`F1 Bandalar -134.4`, `F7 Decay -178.7`, `F27 Stillwind -151.1`, `F46 Wild King -86.1`) AND on trash (`-122.7 DPS`, `-143,855` dmg). Your core `Judgement` and `Consecration` cadence on clean bosses is legitimately strong — the massive gap to Claude and `#1` Forever Ret Paladins (`1,004–2,355` DPS) is caused by **five self-inflicted leaks**: (1) camping `Seal of Righteousness` for `11.62s` per twist instead of `~3s` `Unsealed Wrath` pops, (2) `0/13` Spell Power elixirs/combat pots/Dragonbreath Chili + `3.6 DPS` `Shadow Oil`, (3) `4` unenchanted slots all night plus equipping an unenchanted `Abysswalker Greathammer` on `F46` (`0%` Crusader), (4) `5/5 Deflection` instead of `5/5 Benediction`, and (5) going completely AFK/mounting on `8/25` trash pulls plus a preventable `F19` death that left you missing `Arcane Brilliance` for **8 consecutive bosses (`F20–F44`)**.

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

*Note on Classic+ Forever Ret GCD ceiling:* Retribution is a **cooldown-gated hybrid spec** (`Consecration` `8s` CD, `Holy Strike` `10s` CD, `Judgement` `8s` CD **off-GCD**, `Hammer of Wrath` `6s` CD execute-only, plus Seal twists). Even `#1` Bandalar (`He Il`) only uses `44/71.6` theoretical 1.5s GCD slots (`61.4%`), and `#1` Wild King (`Crimm Md`) uses `70/124.5` (`56.2%`). Both raw `>2.5s` dead gaps and **true player-action gaps** (excluding `Seal of Command [20424]` melee procs) are tracked below so structural CD waits are cleanly separated from real execution failures.

| Fight | Encounter | Dur | DPS | WCL Parse | Ret Mirror (vs Claude) | % Raid DMG | #1 Zone 3002 Ret DPS | Active % | On-GCD Eff (Act/Th) | Dead Gaps >2.5s (Pre / True) | Deaths | Fight-Specific Forensic Headline |
| :--- | :--- | ---: | ---: | ---: | :---: | ---: | :--- | ---: | ---: | ---: | :---: | :--- |
| **F1** | Bandalar, Summit Guardian | `1:56.50` | `928.6` | **83** | `2/2` (`-134.4`) | `5.68%` | `1,461.9` (`He Il`, `1:47`) | `97.99%` | `51.5%` (`40/78`) | `56.89s` / `62.19s` | 0 | Elite `94.7%` Consecration & `8.05s` Judge, but `11.09s` SoR dwell (`51/48` split), `0` SP pots/Chili/Sapper, `9` WF hits vs Claude's `16`. |
| **F7** | Ancient of Decay | `1:13.74` | `685.0` | **83** | `2/2` (`-178.7`) | `4.92%` | `1,144.9` (`Purity Deathsbane`, `1:18`) | `94.24%` | `50.9%` (`25/49`) | `32.54s` / `34.82s` | 0 | `+2.39s` late opener, `5.9%` melee crit, `10.01s` SoR dwell, `0` combat pots (`Claude` popped Spellblasting + crushed by `+178.7`). |
| **F9** | Time-Lost Battalion | `2:29.28` | `688.4` | **91** | `1/2` (`+20.3`) | `6.44%` | `1,003.6` (`Slight Bb`, `2:15`) | `97.83%` | `52.3%` (`52/100`) | `87.77s` / `92.79s` | 0 | Solid multi-target parse, `4×` `SoW` swaps for `95.5%` JoW, but `Consecration` fell to `69.7%` (`9.10s` avg) & burned `Restore Mana` at `+2:09.29`. |
| **F14** | Sylvestris and Stormwraith | `2:28.34` | `858.6` | **95** | `1/2` (`+25.2`) | `6.43%` | `1,098.5` (`Deneroc Gg`, `1:59`) | `97.97%` | `50.6%` (`50/99`) | `70.65s` / `83.53s` | 0 | Cleanest mechanical fight: `98.0%` Vengeance, `94.7%` Consecration (`18` casts), `8.01s` Judge avg; `10.05s` SoR dwell capped ceiling. |
| **F20** | Priestess of the Eclipse | `1:35.70` | `821.4` | **96** | `1/2` (`+4.8`) | `6.78%` | `1,082.9` (`Turbo Polsa`, `1:42`) | `96.96%` | `53.3%` (`34/64`) | `41.45s` / `46.01s` | 0 | Best parse of raid (`+0.35s` opener, `1` `Lunar Mark` Cleanse), DESPITE missing `AB/Fort/Spirit/GotW` after F19 death & `11.53s` SoR dwell. |
| **F24** | The Restoration of Ala'ro | `3:44.05` | `531.2` | **65** | `1/2` (`+91.5`) | `6.28%` | `955.0` (`Hamburglar`, `4:19`) | `73.69%` | `38.8%` (`58/149`) | `143.60s` / `156.61s` | 0 | `+4.37s` late opener, `39.3%` Consecration (`11` casts, `20.09s` avg!), `18.74s` gap (`1:29.81–1:48.56`), mid-fight `BoW` on Claude + `9.21s` idle. |
| **F27** | Tracker Stillwind | `2:10.87` | `662.7` | **70** | `2/2` (`-151.1`) | `5.37%` | `1,077.4` (`Demetrian Talget`, `2:07`) | `95.94%` | `45.8%` (`40/87`) | `74.59s` / `77.91s` | 0 | Ate **`9×` `Freezing Trap [1294444]` (`19.74%` uptime)** creating `8.32s/6.56s/6.24s` gaps; `12.06s` SoR dwell; still missing `AB/Fort/Spirit`. |
| **F30** | Old Gloomlurker | `2:03.24` | `797.4` | **90** | `1/2` (`+23.2`) | `5.76%` | `1,309.8` (`Bronco Billy`, `1:50`) | `96.20%` | `51.1%` (`42/82`) | `71.18s` / `75.85s` | 0 | **`+4.33s` opener delay from casting `Summon Charger` at `+1.29s`!** Recovered with `8.02s` Judge & `90.9%` Consecration (`13.6` hits/cast). |
| **F36** | Gharalis the Abyssal | `1:29.71` | `583.2` | **55** | `1/2` (`+20.0`) | `5.27%` | `1,056.7` (`Strowen Wrathbound`, `2:19`) | `85.67%` | `50.2%` (`30/60`) | `40.32s` / `44.85s` | 0 | **Demon boss:** `0` Exorcisms for first `55.54s` (`2/6` casts), `25%` HS / `50%` Exo miss, **`11.17s` tail silence (`1:18.54–1:29.71`)** after Fear (`DS` unused!). |
| **F41** | Kathris the Haunted | `2:13.81` | `563.7` | **56** | `1/2` (`+31.0`) | `5.23%` | `1,218.5` (`픽슈 슈`, `1:39`) | `96.27%` | `49.3%` (`44/89`) | `76.79s` / `76.91s` | 0 | **Undead boss:** cancelled `Holy Wrath` at `+0:44.22`, **`37.96s` Exorcism drought**, `Consecration` crashed to `53.8%` (`9` casts), `14.07s` SoR dwell. |
| **F43** | Council of Thorns | `4:11.94` | `823.6` | **60** | `1/2` (`+164.3`) | `6.87%` | `2,355.2` (`Hamburglar`, `4:40`) | `98.69%` | `49.4%` (`83/168`) | `113.63s` / `132.59s` | 0 | Clutch `Lay on Hands` + `3` Cleanses, but **`50.3%` SoR > `48.6%` SoC**, `7.9%` melee crit, `0` Chili (`#1` got `442.5 DPS`!), `0` Sappers/Dynamite. |
| **F44** | Nythus the Dreambound | `3:42.24` | `789.3` | **48** | `1/2` (`+605.3`) | `6.65%` | `1,296.0` (`Dalek Prime`, `2:59`) | `99.11%` | `48.6%` (`72/148`) | `126.18s` / `134.46s` | 0 | **Worst parse (`48`) despite `99.1%` active:** `11.34s` SoR dwell, `0` SP pots/elixirs/Chili (`Healing Pot` at `1:28.41`), mid-fight `BoK`, `9.5%` HS crit, `47.8%` Ret Aura. |
| **F46** | The Wild King | `3:40.13` | `786.2` | **81** | `2/2` (`-86.1`) | `6.45%` | `1,126.6` (`Crimm Md`, `3:06`) | `97.88%` | `51.8%` (`76/147`) | `118.40s` / `120.96s` | 0 | Equipped raw **`Abysswalker Greathammer` with `0.00%` Crusader**, `12.00s` SoR dwell (`50/49` split), `Restore Mana` at `3:23.91`, `19` WF hits vs Claude's `29`. |
| **BOSS** | **ALL 13 BOSSES TOTAL** | **`32:59.54`** | **`735.1`** | **`74.8`** | **`1/2` (`+73.2`)** | **`6.15%`** | — | **`94.7%` avg** | **`49.0%` (`646/1320`)** | **`1,053.99s` / `1,139.49s`** | **0** | **`+73.2` lead over Claude vanishes on clean 11 bosses (`-6.6 DPS`). `11.62s` avg SoR dwell + zero SP consumables = `-250 to -450 DPS` left behind.** |
| **TRASH** | **ALL_TRASH_COMBINED (25 Pulls)** | **`19:32.42`** | **`463.8`** | — | **`2/2` (`-122.7`)** | — | — | **`59.1%` avg** | **`36.5%` (`285/782`)** | **`724.40s` / `821.39s`** | **1** | **Disaster: `8/25` pulls at `0.0 DPS` (`118.98s`), `Consecration` cut `-47%` (`3.17/m`), `21` trash `SoW` casts, `F19` death with all defensives unused.** |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2A. All 13 Bosses — Exact GCD, Opener, Cooldown Drift & Dead-Gap Audit

*Cooldown baselines verified directly from minimum inter-cast intervals in `casts_events`:* `Judgement [20271]` = **`8.0s` (off-GCD, 2/2 Imp Judge)**, `Consecration [20924]` = **`8.0s`**, `Holy Strike [10333]` = **`10.0s`**, `Hammer of Wrath [24239]` = **`6.0s`** (`1.0s` cast), `Exorcism [10314]` = **`15.0s`** (Undead/Demon), `Holy Wrath [10318]` = **`60.0s`** (`2.0s` cast, Undead/Demon).

| Fight | Dur | Th / Act GCDs | 1st Cast (`MM:SS.ss`) & Opener Quality | Tail Idle | `Judge` (`8s` CD) | `Holy Strike` (`10s` CD) | `Consec.` (`8s` CD) | `HoW` / `Exo` / `HW` | Cancelled Casts | Worst True Dead Gaps (`MM:SS.ss` & Root Cause) |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: | ---: | :---: | :--- | :--- |
| **F1** Bandalar | `116.5s` | `78 / 40` (`51.5%`) | `+0:01.20` `Judge(JoW)` → `+0:01.61` `SoC` → `HS` → `Cons` (**Clean**) | `1.67s` | `15` (`8.05s`) | `11` (`10.52s`) | `14` (`8.12s`, `94.7%`) | `4 / 0 / 0` | None | `0:28.62→0:33.20` (`4.58s`), `0:04.63→0:09.20` (`4.57s`), `0:49.22→0:53.65` (`4.44s`) — **structural CD wait** inflated by slow `5.67/m` seal twist (`He Il` `8.37/m`) & `0` explosives. |
| **F7** Decay | `73.7s` | `49 / 25` (`50.9%`) | `+0:02.39` `Judge(JoW)` → `+0:02.67` `SoC` → `Cons` → `HS` (**Slow +2.4s**) | `2.07s` | `9` (`8.02s`) | `7` (`10.34s`) | `9` (`8.25s`, `91.7%`) | `2 / 0 / 0` | None | `0:28.16→0:34.39` (`6.23s` Cons→Judge), `0:52.16→0:57.65` (`5.49s` Cons→HS) — **avoidable seal-twist downtime** (`Mycosis` DoT only, no stun). |
| **F9** Battalion | `149.3s` | `100 / 52` (`52.3%`) | `+0:02.06` `Judge(JoW)` → `+0:02.33` `SoC` → `+0:05.10` `Cons` (**+2.1s**) | `0.26s` | `18` (`8.64s`) | `14` (`10.96s`) | `13` (`9.10s`, `69.7%`) | `7 / 0 / 0` | None | `2:23.72→2:28.96` (`5.25s`), `1:02.54→1:07.64` (`5.10s` Cons→SoW), `0:29.11→0:34.06` (`4.96s`) — **target swap + mana squeeze** (`Restore Mana` at `2:09.29`). |
| **F14** Sylvestris | `148.3s` | `99 / 50` (`50.6%`) | `+0:01.55` `Judge(JoW)` → `+0:01.91` `SoC` → `Cons` → `HS` (**Clean**) | `2.65s` | `19` (`8.01s`) | `14` (`10.46s`) | `18` (`8.27s`, `94.7%`) | `4 / 0 / 0` | None | `0:27.40→0:33.55` (`6.15s`), `1:24.35→1:29.69` (`5.34s`), `1:00.35→1:05.65` (`5.30s`) — `Storm Leap` (`4×`) movement + skipped twist GCDs. |
| **F20** Priestess | `95.7s` | `64 / 34` (`53.3%`) | `+0:00.35` `SoW` → `+0:01.64` `Judge` → `+0:02.06` `SoC` (**Forgot pre-SoW**) | `1.65s` | `12` (`8.09s`) | `9` (`10.72s`) | `10` (`9.72s`, `78.5%`) | `3 / 0 / 0` | None | `1:07.66→1:14.44` (`6.79s` Cons→Judge), `0:27.89→0:33.63` (`5.74s` SoC→Judge), `0:19.62→0:24.57` (`4.95s` Cleanse→HS) — `Collapsing Star` (`2×`) + `Cons` drift (`-2` casts). |
| **F24** Ala'ro | `224.1s` | `149 / 58` (`38.8%`) | `+0:04.37` `SoW` → `+0:07.09` `Judge` → `+0:07.37` `SoC` (**Awful +4.4s**) | `2.26s` | `22` (`10.22s`) | `17` (`12.98s`) | `11` (`20.09s`, `39.3%`) | `8 / 0 / 0` | None | **`1:29.81→1:48.56` (`18.74s`!)**, `0:51.36→1:02.59` (`11.23s` `Lucent Beam`), `1:16.15→1:25.37` (`9.22s`), **`1:56.43→2:05.64` (`9.21s` after casting `BoW` on Claude!)** — wave/phase movement compounded by terrible uptime & `Consecration` abandonment. |
| **F27** Stillwind | `130.9s` | `87 / 40` (`45.8%`) | `+0:02.08` `Judge(JoW)` → `SoC` → `Cons` → `HS` (**+2.1s**) | `1.67s` | `16` (`8.45s`) | `12` (`11.25s`) | `15` (`8.67s`, `89.9%`) | `4 / 0 / 0` | None | **`1:00.37→1:08.69` (`8.32s`)**, `1:10.19→1:16.75` (`6.56s`), `1:29.62→1:35.87` (`6.24s`), `0:52.03→0:57.42` (`5.40s`) — **avoidable `Freezing Trap` (`9` hits, `19.74%` uptime!)**. |
| **F30** Gloomlurker | `123.2s` | `82 / 42` (`51.1%`) | **`+0:01.29` `Summon Charger` (cancelled!)** → `+0:04.33` `Judge` (**Botched!**) | `0.92s` | `15` (`8.02s`) | `12` (`10.73s`) | `14` (`8.17s`, `90.9%`) | `5 / 0 / 0` | **`+0:01.29` `Summon Charger`** | **`0:00.00→0:04.33` (`4.33s` mount misclick opener!)**, `1:32.64→1:37.74` (`5.09s`), `0:52.88→0:57.74` (`4.87s`) — pure opener error + slow twists. |
| **F36** Gharalis | `89.7s` | `60 / 30` (`50.2%`) | `+0:01.20` `Judge(JoW)` → `SoC` → `Cons` → `HS` (**Missed Exo!**) | **`11.17s`** | `10` (`8.26s`) | `8` (`10.36s`) | `10` (`8.39s`, `89.2%`) | `2 /` **`2`** `/ 0` | None | **`1:18.54→1:29.71` (`11.17s` tail AFK after `1:20.0` `Piercing Wail` Fear — `Divine Shield` untouched!)**, `0:26.99→0:33.21` (`6.21s`). **Zero `Exorcism` until `+0:55.54`!** |
| **F41** Kathris | `133.8s` | `89 / 44` (`49.3%`) | `+0:01.50` `Judge(JoW)` → `+0:01.82` `Exo` → `+0:03.32` `Cons` (**Clean**) | `3.23s` | **`14` (`9.63s`)** | **`10` (`13.39s`)** | **`9` (`12.31s`, `53.8%`)** | `8 /` **`7`** `/ 2` | **`+0:44.22` `Holy Wrath`** | `1:20.17→1:26.83` (`6.66s`), `0:19.82→0:26.02` (`6.21s`), `1:56.55→2:02.76` (`6.21s`), **`0:53.10→1:31.06` (`37.96s` Exorcism drought!)**, cancelled `Holy Wrath` at `0:44.22` (recast `0:48.98`). |
| **F43** Council | `251.9s` | `168 / 83` (`49.4%`) | `+0:01.42` `Emerald Weakness` → `+0:02.51` `Judge` → `SoC` → `Cons` | `2.08s` | `31` (`8.08s`) | `23` (`10.79s`) | `27` (`8.22s`, `85.7%`) | `7 / 0 / 0` | None | `1:24.48→1:32.17` (`7.69s` around `Astral Weakness`), `0:28.37→0:34.52` (`6.15s`), `1:00.48→1:06.51` (`6.03s`), `1:58.40→2:03.89` (`5.49s`). `Lay on Hands` (`3:43.31`) + `Restore Mana` (`3:44.90`). |
| **F44** Nythus | `222.2s` | `148 / 72` (`48.6%`) | `+0:00.30` `SoW` → `+0:01.35` `Judge` → `+0:01.80` `SoC` (**Forgot pre-SoW**) | `0.14s` | `27` (`8.29s`) | `21` (`10.61s`) | `24` (`9.19s`, `86.3%`) | `6 / 0 / 0` | None | `1:40.76→1:48.52` (`7.76s` `Breath of Decay`), `1:17.76→1:24.51` (`6.75s` `Crushing Embrace`), `3:04.36→3:10.76` (`6.41s`). Wasted **`Healing Potion` (`1:28.41`)** & **`Blessing of Kings` (`2:47.50`)** mid-boss. |
| **F46** Wild King | `220.1s` | `147 / 76` (`51.8%`) | `+0:00.49` `Judge(JoW)` → `+0:01.04` `SoC` → `Cons` → `HS` (**Elite!**) | `0.15s` | `27` (`8.32s`) | `21` (`10.62s`) | `23` (`9.40s`, `83.6%`) | `9 / 0 / 0` | None | `1:08.78→1:17.20` (`8.42s` `Convoke/Savage Slam`), `1:51.44→1:58.37` (`6.93s` `Wild Form`), `0:58.88→1:05.78` (`6.90s` `Thunder Lizard`), `2:57.65→3:04.42` (`6.77s`). `Restore Mana` at `3:23.91`. |

**Major Cooldown / Potion / Trinket Alignment Audit:**
- **Combat Potions:** **`0/13` `Major Spellblasting Potion [1251932]`** (`+47` SP for `30s`, `2m` CD). On `F24 (3:44)`, `F43 (4:12)`, `F44 (3:42)`, and `F46 (3:40)` you could have popped **2× per fight (`60s` uptime)** like `#1` Crimm Md (`32.12%` uptime on Wild King). Instead, you burned your shared potion CD on **`Restore Mana [11903]` ×3** (`F9 +2:09.29`, `F43 +3:44.90`, `F46 +3:23.91`) and **`Healing Potion [17534]` ×1** (`F44 +1:28.41`).
- **On-Use Trinkets:** **Zero on-use trinkets equipped** (`Darkmoon Card: Maelstrom` + `Heart of Wyrmthalak` are both passive procs; `Lightning Strike [23687]` from Maelstrom delivered only **`10.6 DPS`** raid-wide vs `#1` He Il's `Chained Essence of Eranikus` delivering **`91.1 DPS`** on Bandalar and **`84.2 DPS`** on Council!).
- **Defensive Cooldowns:** **`Divine Shield [1020]` = `0` casts in the entire 94-minute raid** (left off-CD through the `F19` death AND the `F36` `Piercing Wail` fear!). `Stoneform [20594]` used `3×` (`F22`, `F27`, `F44`); `Lay on Hands [10310]` used `1×` (`F43 +3:43.31` on tank Dingyy Il).

---

### 2B. All 25 Hyjal Trash Pulls — Pull-by-Pull Participation & Laziness Audit

**Why your Trash DPS (`463.8`) trailed Claude Pal (`586.5`) by `-122.7 DPS` (`-143,855` total damage):**
1. **`8` of `25` pulls (`118.98s` = `10.1%` of all trash combat!) yielded `0.0 DPS / 0% Active`**, including mounting up mid-pull (`Summon Charger`) on `F15` & `F18` and applying `Shadow Oil` on `F35`.
2. **`Consecration [20924]` plummeted `-47%` on trash** (`5.97/min` on bosses → **`3.17/min` on trash**, just `62` casts in `19.54` min = **one cast every `18.9s`** on AoE packs!).
3. **`Seal of Wisdom [20357]` tripled on trash** (`0.33/min` bosses → **`1.07/min` trash**, `21` casts — repeatedly wasting GCDs judging Wisdom on mobs with `5s` left to live, e.g., `F3 +48.35s/54.41s`, `F11 +33.34s/39.37s`, `F12 +31.24s/38.93s`, `F25 +28.06s/34.54s`, and double-casting on `F38` at `+1.58s` & `+5.11s`!).
4. **`0` `Holy Wrath [10318]` and `0` `Exorcism [10314]`** across all 25 trash pulls, plus **`2` hard-cast self-`Holy Light [10329]` casts** (`F19 +47.98s`, `F28 +60.18s`).

| Fight | Trash Pull | Dur | DPS | Active % | Casts / GCDs | 1st Cast | Pre / True Dead Gaps | `Cons` / `SoW` | Pull-Specific Forensic Note |
| :--- | :--- | ---: | ---: | ---: | :---: | ---: | ---: | :---: | :--- |
| **F3** | Steelbark Ancient | `54.41s` | `295.7` | `94.81%` | `24 / 17` | `+1.92s` | `33.52s` / `35.45s` | `4 / 1` | Only `4` Consecrations in `54s`; wasted `SoW` at `+48.35s` (`6s` before mob died). |
| **F4** | Druid of the Claw | `115.94s` | `484.0` | `78.10%` | `42 / 29` | `+2.29s` | `72.00s` / `76.85s` | `5 / 3` | Only **`5` Consecrations in `116s`** (`1` every `23.2s`!) + `3` `SoW` casts (`+35.9s`, `+53.2s`, `+103.3s`). |
| **F5** | **Druid of the Claw** | **`25.70s`** | **`0.0`** | **`0%`** | **`0 / 0`** | **NONE** | `0.00s` / **`25.70s`** | `0 / 0` | **100% AFK** (`12.9s` pull gap after F4; never reached pack). |
| **F6** | Druid of the Claw | `71.42s` | `569.7` | `79.33%` | `30 / 21` | `+3.29s` | `36.35s` / `41.82s` | `6 / 1` | `+3.29s` late opener (`SoW` first), `6` Consecrations in `71s`. |
| **F10** | **Huntress** | **`3.21s`** | **`0.0`** | **`0%`** | **`1 / 1`** | `+1.06s` | `0.00s` / `0.00s` | `0 / 0` | Straggler pull `0.2s` after F9; cast `SoC` at `+1.06s`, `0` damage before death. |
| **F11** | Blackthorne Sentinel | `39.37s` | `658.6` | `78.54%` | `15 / 11` | **`+5.44s`** | `29.83s` / `29.83s` | `2 / 1` | **`+5.44s` late**, only `2` Consecrations; wasted `SoW` at `+33.34s` (`6s` left). |
| **F12** | Druid of the Claw | `38.93s` | `626.1` | `88.63%` | `16 / 12` | `+0.95s` | `25.57s` / `25.61s` | `2 / 2` | Only `2` Consecrations; `2` `SoW` casts (`+0.95s` & `+31.24s`). |
| **F13** | Druid of the Claw | `56.79s` | `666.7` | `74.79%` | `22 / 15` | `+1.37s` | `39.28s` / `39.43s` | `4 / 1` | `4` Consecrations in `57s`, `39.4s` dead gaps. |
| **F15** | **Lady Starsong / Sendariel** | **`11.65s`** | **`0.0`** | **`0%`** | **`0 / 0`** | `+9.98s` | `9.98s` / **`9.98s`** | `0 / 0` | **0 DPS** — only action was cancelled **`Summon Charger` at `+9.98s`** (`78.1s` after F14!). |
| **F16** | Lady Starsong / Sendariel | `17.14s` | `425.8` | `75.85%` | `8 / 6` | `+0.61s` | `10.33s` / `10.33s` | **`0` / 1** | **Zero Consecration** on multi-mob pack; opened `SoW`. |
| **F17** | **Blackthorne Sentinel** | **`28.86s`** | **`0.0`** | **`0%`** | **`0 / 0`** | **NONE** | `0.00s` / **`28.86s`** | `0 / 0` | **100% AFK** for entire `28.9s` pull (`50.4s` after F16). |
| **F18** | **Ancient Protector** | **`30.36s`** | **`0.0`** | **`0%`** | **`1 / 1`** | `+15.28s` | `30.36s` / **`27.36s`** | `0 / 0` | **0 DPS — literally cast `Summon Charger` (`+15.28s→+18.28s`) mid-pull** while raid killed an Ancient! |
| **F19** | **Elder Frostsaber (DEATH)** | `83.84s` | **`201.8`** | **`25.28%`** | `17 / 13` | **`+6.89s`** | `64.07s` / `64.33s` | `3 / 1` | **Entered `+6.89s` late → DIED at `+12.08s`** (`0` defensives!) → ressed → `Fire Resistance Aura` (`+46.04s`) + self `Holy Light` (`+47.98s→+50.49s`). |
| **F22** | Snow Giant | `159.36s` | `447.5` | **`63.98%`** | `55 / 39` | `+2.72s` | `112.15s` / `112.65s` | `9 / 3` | Longest trash pull (`2:39`): only **`9` Consecrations** (`1` every `17.7s`), `112.7s` dead gaps, `3` `SoW` casts. |
| **F23** | Stone Giant | `44.60s` | `746.1` | `93.94%` | `22 / 16` | `+2.77s` | `20.50s` / `26.83s` | `2 / 2` | Good active time (`93.9%`), still only `2` Consecrations in `45s`. |
| **F25** | Blackthorne Ranger | `34.54s` | `634.0` | `71.11%` | `15 / 12` | `+3.32s` | `12.36s` / `16.31s` | `3 / 2` | `+3.32s` late; wasted final GCD on `SoW` (`+28.06s`). |
| **F26** | Snow Giant | `16.66s` | `609.1` | `75.25%` | `7 / 5` | `+3.77s` | `10.17s` / `10.32s` | `1 / 0` | `+3.77s` late opener on short pull. |
| **F28** | Lady Starsong / Sendariel | `111.89s` | `552.0` | `78.99%` | `40 / 28` | **`+6.40s`** | `83.36s` / `85.41s` | `7 / 0` | **`+6.40s` late opener**, only `7` Consecrations (`16.0s` avg!), self-cast `Holy Light` (`+60.18s→+62.69s`). |
| **F29** | **Old Gloomlurker (trash)** | **`8.72s`** | **`0.0`** | **`0%`** | **`0 / 0`** | **NONE** | `0.00s` / **`8.72s`** | `0 / 0` | **100% AFK** (`18.7s` after F28). |
| **F33** | **Underdusk Frenzy** | **`5.43s`** | **`0.0`** | **`0%`** | **`0 / 0`** | **NONE** | `0.00s` / **`5.43s`** | `0 / 0` | **100% AFK** (`75.2s` after F30). |
| **F35** | **Underdusk Frenzy** | **`5.05s`** | **`0.0`** | **`0%`** | **`1 / 1`** | `+1.35s` | `3.70s` / **`3.70s`** | `0 / 0` | **0 DPS** — applied **`Shadow Oil [3594]` at `+1.35s`** instead of hitting mobs (`105.5s` downtime beforehand!). |
| **F37** | Ancient Protector | `95.65s` | `521.1` | `93.68%` | `34 / 24` | `+2.64s` | `66.73s` / `66.73s` | `7 / 0` | `7` massive gaps (`5.95s` to **`11.92s`** at `0:07.51→0:19.43` & **`10.54s`** at `0:50.81→1:01.35`). |
| **F38** | Stone Giant | `26.19s` | `457.4` | `67.99%` | `12 / 9` | `+1.58s` | `10.82s` / `12.00s` | `1 / 2` | Double-cast `SoW` (`+1.58s` & `+5.11s`) on a `26s` pull; only `1` Consecration. |
| **F39** | Druid of the Claw | `52.78s` | `608.3` | `72.85%` | `20 / 15` | `+1.32s` | `32.54s` / `34.93s` | `4 / 0` | **`10.26s` dead gap (`0:20.33→0:30.59`)** + `5.73s` gap (`0:32.08→0:37.81`). |
| **F40** | Druid of the Claw | `33.93s` | `769.8` | `66.39%` | `13 / 10` | **`+7.40s`** | `20.78s` / `22.81s` | `2 / 1` | **`+7.40s` late opener (`SoW`)** + `5.08s` gap (`0:21.98→0:27.06`). |
| **ALL** | **25 TRASH PULLS TOTAL** | **`1,172.42s`** | **`463.8`** | **`59.1%`** | **`416 / 285`** | — | **`724.40s` / `821.39s`** | **`62 / 21`** | **`36.5%` GCD eff (`285/782`), `8` zero-DPS pulls (`118.98s`), `0` Holy Wrath, `0` Exorcism, `-122.7 DPS` vs Claude.** |

---

## Section 3: Spec-Specific Deep Forensic Audits & Mirror / `#1` Forever Benchmark Diff

### 3A. `Unsealed Wrath [1310735]` Seal-Twisting Loop Audit (The #1 Rotational Leak)

In Classic+ Forever, **`Judgement [20271]` is off-GCD and does NOT consume your active Seal**, and **`Unsealed Wrath [1310735]`** stores up to 3 stacks of your active seal as an **Echo** (`Echo of Command [1311703]` / `Echo of Righteousness [1311704]`) on white hits, unleashing all stored Echoes when you twist into a second Seal and swing. Because `Seal of Command [20424]` hits for **`~937–1,200` avg** while `Seal of Righteousness [25713]` hits for **`~281–381` avg** (and `Judgement of Command [20966]` outperforms `Judgement of Righteousness [20286]`), **every `#1` Ret Paladin camps `Seal of Command` for `68%–81%` of the fight and dips into `Seal of Righteousness` for ONE swing (`2.66s–4.26s`) solely to detonate stored `Echo of Command` stacks, then twists immediately back to `SoC`**.

**What you actually did across all 13 bosses (`casts_events` exact dwell math):**
- You played a **50/50 alternating full-cycle loop**: `SoC` for **`11.61s` avg** (`89` segments, `11.27s` median) → Judge `SoC` → **`SoR` for `11.62s` avg** (`76` segments, `11.49s` median!) → Judge `SoR` → repeat!
- Out of **76 `Seal of Righteousness` windows across all 13 bosses, only FOUR (`4/76 = 5.3%`) lasted `<5.0s`!** On `F43 Council` you actually spent **more time in `SoR` (`50.32%`) than `SoC` (`48.56%`)**, and on `F24 Ala'ro` (`48.35%` SoR vs `41.60%` SoC) you stayed in `SoR` up to **`40.27s`** in a single stretch!

| Metric | **Shakin Bacøn** (F1 / F43 / F46 / ALL) | **Claude Pal** (F1 / F43 / F46 / ALL) | **#1 He Il** (Bandalar) | **#1 Hamburglar** (Council) | **#1 Crimm Md** (Wild King) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`Seal of Command [20920]` Uptime** | `51.0%` / `48.6%` / `50.5%` / **`47.1%`** | `63.3%` / `68.0%` / `67.3%` / **`59.4%`** | **`80.19%`** | **`80.63%`** | **`68.29%`** |
| **`Seal of Righteousness [20293]` Uptime** | `47.6%` / **`50.3%`** / `49.1%` / **`39.7%`** | `33.6%` / `26.7%` / `32.0%` / **`26.2%`** | **`19.81%`** | **`18.71%`** | **`29.68%`** |
| **Avg `SoR` Dwell per Cast** | **`11.09s`** / **`11.53s`** / **`12.00s`** (13-boss avg **`11.62s`**) | `4.90s` / `5.60s` / `5.42s` | **`2.66s`** (`1` swing!) | **`3.09s`** (`1` swing!) | **`4.26s`** (`~1` swing!) |
| **Total Seal Casts / min (`SoC + SoR`)** | `5.67/m` / `5.24/m` / `5.18/m` | `8.24/m` / `6.67/m` / `7.36/m` | **`8.37/m`** | **`7.27/m`** | **`8.03/m`** |
| **`Echo of Command [1311703]` Uptime** | `52.3%` / `50.2%` / `54.5%` | — | **`76.92%`** | **`75.44%`** | **`69.47%`** |
| **`JoC [20966]` vs `JoR [20286]` Hits** | `9/5` / `17/13` / `14/12` (ALL: **`173/128` = `57.5%` JoC**) | `11/3` / — / `19/7` (ALL: **`228/80` = `74.0%` JoC**) | **`12 / 2` (`85.7%` JoC)** | **`34 / 0` (`100%` JoC)** | **`15 / 7` (`68.2%` JoC)** |
| **`SoC [20424]` Total Damage (ALL)** | **`285,443`** (`306` hits, `937.1` avg) | **`360,489`** (`376` hits, `964.5` avg) | `192.7 DPS` (`F1`) | `186.3 DPS` (`F43`) | `240.2 DPS` (`F46`) |

**Bottom-Line Damage Cost:** Camping `SoR` `3–4×` too long cost you **`-75,046` `Seal of Command` damage** and **`-48,864` `Judgement of Command` damage** vs Claude Pal alone (`-123,910` combined Holy burst vs only `+50.5k` SoR + `+41.5k` JoR gain = a net **`-31.9k` pure twist loss** even though Claude missed 83% of Nythus and 34% of Ala'ro!).

---

### 3B. Talent Tree Comparison vs `#1` Forever Ret Paladins

Your split (`12/8/31`, unchanged `F1–F46`) matches Hamburglar and Crimm Md's *numbers*, **but your Retribution tier-1 and mid-tree points are actively sabotaging your mana economy**:

| Talent | Shakin (`12/8/31`) | #1 He Il (`14/6/31`) | #1 Hamburglar (`12/8/31`) | #1 Crimm Md (`12/8/31`) | Forensic Impact |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`Benediction [20101]`** | **`0/5`** | **`5/5`** | **`5/5`** | **`5/5`** | **CRITICAL:** Reduces Seal & Judgement mana cost by `15%`. Every `#1` Ret takes `5/5`. Skipping it forced `3×` boss `Restore Mana` pots (`-3` Spellblasting pots!) and `21` trash `SoW` casts. |
| **`Deflection [20060]`** | **`5/5`** | `0/5` | `1/5` | `0/5` | **Wasted tank talent** (`+5%` Parry provides zero raid DPS; Hamburglar only used `1` filler point). |
| **`Turn Evil [1328370]`** | **`1/2`** | `0/2` | `0/2` | `0/2` | Pure dead point in Hyjal Summit (`0` casts). Move to `Vindication [9452]` (`1/3`) or `Reverence [1310899]` (`14/6/31` if hit-capped via gear like He Il). |
| **`Precision [20189]`** | `3/3` | `1/3` | `3/3` | `3/3` | Correct (`3/3` needed at current gear hit; He Il dropped to `1/3` only because of `Lionheart Helm` + hit gear to pick up `2/2 Reverence [1310899]`). |

---

### 3C. Gear, Enchants, Weapon Swap, Temp Oils, Consumables & Raid Buff Audit (Exact `sp=`)

#### 1. Four Unenchanted Slots All Raid + Raw `Abysswalker Greathammer` Swap on `F46` (5 Missing Enchants!)
| Slot | Shakin Gear (`F1–F44` → `F46`) | Shakin Enchant | #1 Forever Ret Standard | Missing Value / Audit Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Head** | `Helm of the Empty Vessel` (ilvl `68`) | **NONE** | **`Attack Speed +1%`** (3/3 `#1`s) | **Unenchanted all raid** (`-1%` melee/WF/SoC swing speed!). |
| **Neck** | `Seed of Unreason` (ilvl `65`) | **NONE** | **`+6 Spell Power`** (3/3 `#1`s) | **Unenchanted all raid** (Forever supports Neck enchants!). |
| **Legs** | `Legplates of Predatory Instinct` (ilvl `70`) | **NONE** | **`Attack Speed +1%`** (3/3 `#1`s) | **Unenchanted all raid** (`-1%` swing speed!). |
| **Hands** | `Huntmaster's Gauntlets` (ilvl `70`) | **NONE** | **`Haste +1%`** (`He Il`, `Crimm`) / `Str +10` | **Unenchanted all raid** (`-1%` swing speed — **`-3%` total Haste missing!**). |
| **Weapon (`F46`!)** | `Demonshear` (`63`) → **`Abysswalker Greathammer` (`70`)** | `Crusader` + `Shadow Oil` → **`Shadow Oil` ONLY!** | **`Crusader` + `Wizard Oil` / `Critical +2%`** | **MAJOR F46 THROW:** Looted `Abysswalker Greathammer` from `F36 Gharalis`, swapped it on right before `F46 Wild King` **without Crusader!** `Holy Strength [20007]` dropped from `40–74%` (`F1–F44`) to **`0.00%` on `F46`** (`Light in the Dark [1307940]` dealt `15.9 DPS`, nowhere near covering lost `+100 Str` Crusader uptime!). |
| **Wrist / Feet / Back** | `Soulforge Bracers` / `Soulforge Warboots` / `Arcanoweave Cloak` | `+9 Str` / `+5 Agi` / `+3 Agi` | **`+16 Spell Power`** / `+7 Agi` or `+6 SP` / **`+5 Agi`** | Suboptimal cheap enchants across all 3 slots (`3/3` `#1`s run `+16 SP` Bracers & `+5 Agi` Cloak). |
| **Trinkets & Crit Stats** | `Darkmoon Card: Maelstrom` + `Heart of Wyrmthalak` (`42` Crit / `124` Agi) | — | `Chained Essence of Eranikus` / `Adaptive Combat Assistant` (`70–119` Crit / `215–237` Agi) | `Maelstrom` dealt only **`10.6 DPS`** all raid (`He Il`/`Hamburglar` got **`84.2–91.1 DPS`** from `Chained Essence`!). Your `42` Crit / `124` Agi left you at **`17.0%` melee crit** (`Claude 23.3%`, `#1`s `29–32%`) and **`85.87%` raid `Vengeance`** (`#1`s `96–99.6%`). |

#### 2. Exact `sp=` Consumables & Temp Weapon Oil Audit (All 13 Bosses)
- **What you DID keep 100% (13/13 bosses):** `Supreme Power [17628]` (Flask), `Elixir of the Mongoose [17538]`, `Greater Strength [11405]`, `Winterfall Firewater [17038]`, `Well Fed XP Boost [1243969]`, and `Well Fed [1248422]`.
- **Every critical DPS consumable you MISSED on 13/13 bosses:**
  1. **`Greater Arcane Elixir [17539]` (`+35` SP):** **`0/13` bosses** (`Claude Pal`: `13/13` `100%`; `He Il`, `Hamburglar`, `Crimm Md`: `100%`). Massive nerf to `Consecration`, `SoC`, `SoR`, `JoC`, `JoR`, `Holy Strike`, `HoW`, `Exorcism`, and `Holy Wrath`.
  2. **`Major Spellblasting Potion [1251932]` (`+47` SP / `30s`):** **`0/13` bosses** (`Claude Pal`: `9` casts across raid; `#1` `Crimm Md`: `2` casts = `32.12%` uptime on Wild King; `#1` `He Il`: `1` cast = `27.91%` on Bandalar).
  3. **`Dragonbreath Chili [15851]` (stacks ON TOP of `Well Fed`!):** **`0/13` bosses** (`#1` `Hamburglar`: **`124,118` dmg / `442.5 DPS` = `18.79%` of his entire Council `#1` parse**; `#1` `He Il`: `12.9 DPS` on Bandalar!).
  4. **`Strike of the Scorpok [10669]` (`+25` Agi):** **`0/13` bosses** (`#1` `Crimm Md`: `100%` uptime on Wild King).
  5. **Wrong Stat Food ID:** You used **`Well Fed [1248422]`** on `13/13` bosses, whereas `Claude Pal`, `He Il`, `Hamburglar`, and `Crimm Md` ALL unanimously used **`Well Fed [1249520]`**.
  6. **`Shadow Oil [3594]` Trap:** Your `Shadow Oil` (`Shadow Bolt [350026]`) dealt only **`11,472` total damage (`3.6 DPS` across the raid — `4.5 DPS` on F46!)**, whereas `#1` `He Il` & `Hamburglar` ran **`Wizard Oil`** (`+SP/+Spell Crit` scaling every Holy spell & Consecration!) and `#1` `Crimm Md` ran **`Critical +2%`** (`Elemental Sharpening Stone`, which also feeds `Vengeance`!).
  7. **Engineering Explosives:** **`0` `Goblin Sapper Charge [13241]` / `0` `Dense Dynamite [23063]` / `0` `SAF-T Clever Dynamite [1269282]`** (`#1` `He Il`: `73.0 DPS` on Bandalar; `#1` `Hamburglar`: `108.8 DPS` on Council; `Claude Pal`: `36.6 DPS` on Bandalar).

#### 3. Raid Buffs & Paladin Aura Forensics (The Hidden 56-Minute Post-Death Bleed)
- **8-Boss Missing `Arcane Brilliance [23028]` (`F20–F44`):** After your `F19` trash death, you went **8 consecutive bosses (`F20, F24, F27, F30, F36, F41, F43, F44`) with `0%` `Arcane Brilliance`**, only getting it back before `F46`! Because you spec `5/5 Divine Intellect` + `5/5 Champion of the Light`, losing `+31` base Int (`~37.5` buffed Int) quietly taxed your Spell Power, Spell Crit, and Mana Pool for **56 minutes of raid time**.
- **Missing `Gift of the Wild [21850]` (`F1–F24`) & `Fortitude/Spirit` (`F20–F30`):** Zero `Mark/Gift of the Wild` on the first **6 bosses (`F1–F24`)**, and zero `Prayer of Fortitude [21564]` / `Prayer of Spirit [27681]` on **`F20, F24, F27, F30`** after `F19` death!
- **Party Buff Deficit (`Battle Shout` & `Leader of the Pack`):** Zero `Battle Shout [11551]` on **8/13 bosses** (`F1, F7, F14, F20, F27, F30, F41, F43`) and zero `Leader of the Pack [24932]` on **9/13 bosses** (only present on `F24, F36, F44, F46`).
- **Paladin Aura Uptime Check:** Static 100%-uptime Paladin Auras do not emit `[BUFFS]` rows on Forever WCL (verified via `#1` He Il / Hamburglar and your own `Retribution Aura [10301]` reflect ticks on `F9` & `F14`). However, you wasted a combat GCD swapping to **`Fire Resistance Aura [19900]` at `+46.04s` during `F19 Elder Frostsaber`** (a Frost pack!), and your `Retribution Aura [10301]` dropped mid-fight on `F24 (83.73%)`, `F30 (89.83%)`, `F36 (96.78%)`, `F41 (85.14%)`, and plunged to **`47.83%` on `F44 Nythus`** after Claude Pal died!

---

### 3D. Death Forensics — `F19 Elder Frostsaber` (`+0:12.08`, 100% Preventable)

| Fight Time | Event / Source | Spell (`sp=`) | Damage | HP Remaining (`Max 6,726`) | Forensic Context |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `+0:06.89` | Shakin Cast | `Seal of Command [20920]` | — | `6,726 / 6,726` | Entered pull **`6.89s` late**. |
| `+0:09.02` | Shakin Cast | `Consecration [20924]` | — | `6,726 / 6,726` | Stepped in front of `Elder Frostsaber` (`src=93`). |
| `+0:09.74` | `Elder Frostsaber` | **`Cleave [19632]`** | **`1,572`** | `5,154 / 6,726` | **Positional error #1:** standing in frontal Cleave arc! |
| `+0:10.46` | Shakin Casts | `Judgement` + `Holy Strike` (`+0:10.51`) | — | `5,154 / 6,726` | Still standing in frontal arc; `0` heals incoming over `20s` window (`heal20sCount=0`). |
| `+0:11.13` | `Blackthorne Huntress` (×2) | `Glaive [1289449]` | `593` + `600` | `3,961 / 6,726` | Bouncing Glaives drop HP to `58.9%`. |
| `+0:11.23` | `Blackthorne Huntress` | `Glaive [1289449]` | `508` | `3,453 / 6,726` | **`51.3%` HP (`0.84s` reaction window before Thrash) — `Divine Shield`, `Lay on Hands`, `Stoneform`, `Healing Potion` ALL READY & UNTOUCHED!** |
| `+0:12.06` | `Elder Frostsaber` (Thrash `[3391]` at `+12.03s`) | **`Melee [1]` (×2)** | **`2,634` + `819` (`312` ovk)** | **`0 / 6,726`** | Pulled threat/ate frontal Thrash burst. **Dead at `+0:12.08` (`2.34s` from first Cleave to death).** |

**Post-Death Penalty:** `35.53s` dead → rezzed → wasted `+46.04s` casting `Fire Resistance Aura` + `2.5s` hard-casting `Holy Light` on yourself (`+47.98s→+50.49s`) → `201.8 DPS` (`25.28%` active) → **failed to request rebuffs, losing `Arcane Brilliance` for the next 8 bosses (`F20–F44`) and `Fortitude/Spirit` for the next 4 bosses (`F20–F30`)!**

---

### 3E. Direct Same-Raid Mirror Diff: Shakin Bacøn (`ilvl 64–65`) vs Claude Pal (`ilvl 61`)

| Metric | Shakin Bacøn (`12/8/31`) | Claude Pal (`12/8/31`) | Diff (Shakin − Claude) | Verdict |
| :--- | ---: | ---: | ---: | :--- |
| **All 13 Bosses DPS / DMG** | `735.1` (`1,455,157`) | `661.9` (`1,310,265`) | **`+73.2 DPS` (`+144,892`)** | **Inflated solely by Claude dying on F44 (`184.0`) & F24 (`439.7`).** |
| **Clean 11 Bosses (excl. F24/F44)** | `757.0 DPS` (`78.2` avg parse) | **`763.6 DPS` (`78.9` avg parse)** | **`-6.6 DPS` (`-0.7` parse)** | **ilvl 61 Claude beat ilvl 64–65 Shakin when both lived!** |
| **Clean ST Checks (`F1/F7/F27/F46`)** | `928.6` / `685.0` / `662.7` / `786.2` | **`1,063.0` / `863.7` / `813.8` / `872.3`** | **`-134` / `-179` / `-151` / `-86`** | **Claude crushed every clean single-target benchmark.** |
| **ALL Trash (25 Pulls) DPS / DMG** | `463.8` (`543,729`) | **`586.5` (`687,584`)** | **`-122.7 DPS` (`-143,855`)** | **Shakin's 8 AFK pulls + `3.17/m` Consecration = total blowout.** |
| **Combined Full-Raid Total DMG** | `1,998,886` | `1,997,849` | `+1,037` (`+0.05%`) | Despite `+3–4` ilvl and surviving F44, Shakin finished basically tied! |
| **`Seal of Command` Uptime / DMG** | `47.08%` / `285,443` (`306` hits) | **`59.41%` / `360,489` (`376` hits)** | **`-12.3%` / `-75,046`** | Claude twisted faster (`171` vs `132` SoC casts) & didn't camp `SoR`. |
| **`JoC` vs `JoR` Ratio** | `173 / 128` (`57.5%` JoC) | **`228 / 80` (`74.0%` JoC)** | **`-16.5%` JoC share** | `-48,864` `JoC` damage lost by judging inside `SoR`. |
| **`Windfury Totem` Hits / Melee Crit** | `198` hits (`137.4k`) / `17.0%` crit | **`242` hits (`176.9k`) / `23.3%` crit** | **`-44` WF hits (`-39.6k`) / `-6.3%` crit** | Missing `-3%` Haste enchants + `43` fewer swings + crit-starved gear. |
| **SP Consumables (`GAE` / `Spellblast`)** | `0/13` GAE / `0` Spellblasting Pots | **`13/13` GAE / `9` Spellblasting Pots** | **`-35` SP passive / `-9` pots** | Pure preparation gap. |

---

## Section 4: Legitimate Data-Backed Strengths

1. **Zero Boss Deaths (0/13) & Clutch Raid-Saving Utility:** You stayed alive through all 13 Hyjal bosses (maintaining `99.11%` active on `F44 Nythus` when Claude died at `17.12%` and beating him by `+164.3 DPS` on `F43 Council`), saved main tank Dingyy Il with a clutch **`5,898`-crit `Lay on Hands [10310]`** on `F43 Council` (`+3:43.31`), landed **`8` verified `Cleanse [4987]` dispels** (`F20 Lunar Mark`, `F24 Bloom`, `F43 Mass Insect Swarm` ×2, `F46 Malignancy` ×4 on yourself and Dingyy Il), and popped `Stoneform [20594]` `3×` to clear bleeds/debuffs.
2. **Rock-Solid Raid `Judgement of Wisdom [20355]` Maintenance (`95.5%–99.8%` on 12/13 Bosses):** By pre-casting `Seal of Wisdom [20357]` before pull and refreshing on multi-target transitions (`F9` ×4, `F14`, `F24`, `F36`), you delivered `98.96%` `JoW` on Bandalar, `98.94%` on Sylvestris, `99.00%` on Council, `99.38%` on Nythus, and `99.77%` on Wild King — directly fueling healer and caster raid mana while Claude handled `Judgement of the Crusader`.
3. **Elite Clean-Boss Cooldown Discipline on `Judgement` & `Consecration`:** On clean single/two-target encounters (`F1, F7, F14, F20, F30, F43`), your off-GCD `Judgement [20271]` averaged **`8.01s–8.09s`** (virtually zero drift on an `8.0s` CD, matching `#1` CPM!) and your `Consecration [20924]` hit **`94.74%` uptime on F1 Bandalar** (beating both `#1` He Il's `88.78%` and Claude's `88.81%`!) and **`94.68%` on F14 Sylvestris** (`8.12s–8.27s` avg CD).
4. **Four 90+ Boss Parses & Relentless Execute `Hammer of Wrath`:** You posted **`96` (`F20 Priestess`, `821.4 DPS`)**, **`95` (`F14 Sylvestris`, `858.6 DPS`)**, **`91` (`F9 Battalion`, `688.4 DPS`)**, and **`90` (`F30 Gloomlurker`, `797.4 DPS`)**, and fired **`107` `Hammer of Wrath [24239]` casts** raid-wide (`+22` over Claude's `85`), including `9` on `F46 Wild King` (`2.45/min`, outpacing `#1` Crimm Md's `2.25/min`).

---

## Section 5: Brutally Honest Priority Action Plan (11 Ultra-Specific, Timestamp-Backed Fixes)

Ranked strictly by DPS & raid-speed ROI based on your exact Warcraft Logs timestamps and `#1` Zone 3002 Forever Ret benchmarks:

1. **Fix Your `Unsealed Wrath [1310735]` Twist Loop — Cut `SoR` Dwell from `11.62s` Down to `~3s` (1 Swing) (`+80 to +130` Boss DPS):**
   - Stop alternating 10s of `SoC` and 10s of `SoR` (`72/76` boss `SoR` casts lasted `>5.0s`, peaking at `40.27s` on `F24`, causing `42.5%` of your Judgements to be `JoR` instead of `JoC`).
   - Mirror `#1` `He Il` (`80.2% SoC / 19.8% SoR`, **`2.66s` SoR dwell**, `85.7% JoC`) and `#1` `Hamburglar` (`80.6% SoC / 18.7% SoR`, **`3.09s` SoR dwell**, `100% JoC`): stay in `Seal of Command [20920]` for `3` swings (`~10–12s`, judging `JoC` off-GCD while `SoC` is active!), twist into `Seal of Righteousness [20293]` for **one single melee swing (`~3.0–3.5s`)** to detonate `3×` `Echo of Command [1311703]`, then twist straight back into `SoC`. Push Seal casts from `5.2–5.7/min` up to `7.3–8.4/min`.

2. **Full Spell Power & Hybrid Consumable Stack Every Boss (`+70 to +150` ST DPS / `+440+` Cleave DPS):**
   - Add **`Greater Arcane Elixir [17539]`** (`0/13` → `13/13`, `+35` SP — `100%` on Claude & all `#1`s).
   - Pop **`Major Spellblasting Potion [1251932]`** (`+47` SP for `30s`, `0/13` → `1–2` per boss; `F24/F43/F44/F46` all support **2 full potion windows** like `#1` Crimm's `32.1%` uptime).
   - Eat **`Dragonbreath Chili [15851]`** ON TOP of `Well Fed` (`0/13` → `13/13`; `#1` Hamburglar got **`442.5 DPS` / `124,118` dmg** on Council alone!).
   - Swap `Well Fed [1248422]` → **`Well Fed [1249520]`** (unanimous choice of Claude + all 3 `#1` Rets), add **`Strike of the Scorpok [10669]`**, and ditch **`Shadow Oil [3594]`** (`3.6 DPS` raid-wide!) for **`Wizard Oil`** (`#1` He Il / Hamburglar) or **`Critical +2%` (`Elemental Sharpening Stone`)** (`#1` Crimm Md).

3. **Enchant All 4 Blank Slots Today + Put `Crusader` on `Abysswalker Greathammer` Before Next Raid (`+55 to +90` Boss DPS):**
   - Immediately enchant **Head** (`Helm of the Empty Vessel` → `Attack Speed +1%`), **Neck** (`Seed of Unreason` → `+6 Spell Power`), **Legs** (`Legplates of Predatory Instinct` → `Attack Speed +1%`), and **Hands** (`Huntmaster's Gauntlets` → `Haste +1%`). Upgrade Wrist `+9 Str` → **`+16 Spell Power`** (`3/3` `#1`s), Back `+3 Agi` → `+5 Agi`, Feet `+5 Agi` → `+7 Agi` / `+6 SP`.
   - **Never equip a fresh weapon drop mid-raid without `Crusader`:** swapping into raw `Abysswalker Greathammer [280206]` before `F46 Wild King` zeroed out `Holy Strength [20007]` (`0.00%` vs `40–74%` on `F1–F44`) and handed Claude an `-86.1 DPS` win. Keep Crusader mats/scrolls or wait until after raid if an enchanter isn't ready.

4. **Respec `5/5 Deflection` + `1/2 Turn Evil` → `5/5 Benediction [20101]` (`+3` Combat Potions + Cleaner Trash):**
   - Every `#1` Ret (`He Il`, `Hamburglar`, `Crimm Md`) takes **`5/5 Benediction`** (`-15%` Seal/Judgement mana cost). Dropping `5/5 Deflection` (a tank Parry talent) and dead `1/2 Turn Evil` eliminates the mana hemorrhage that forced **`3×` `Restore Mana [11903]`** (`F9 +2:09.29`, `F43 +3:44.90`, `F46 +3:23.91`) instead of `Major Spellblasting Potion` and bloated your trash `Seal of Wisdom` spam (`21` casts). Put the spare point into `Vindication [9452]` (or `14/6/31` with `2/2 Reverence [1310899]` once gear hit allows dropping `Precision` like `#1` He Il).

5. **Eliminate Trash AFKing & Double Your Trash `Consecration` Rate (`+120 to +160` Trash DPS):**
   - You logged **`0.0 DPS` on `8/25` trash pulls (`118.98s`)** — stop lagging behind tanks on `F5 (25.7s)`, `F17 (28.9s)`, `F29`, `F33`, **never cast `Summon Charger [23214]` mid-pull** (`F15 +9.98s`, `F18 +15.28s–+18.28s`), and re-oil weapons during the `105.5s` downtime *before* `F35`, not at `+1.35s` *during* combat!
   - Press **`Consecration [20924]` on cooldown (`~7/min`, not `3.17/min`)** on every multi-mob pack (`F4` only `5` in `116s`, `F16` `0`, `F22` `9` in `159s`, `F28` `7` in `112s`, `F37` `7` in `96s`), stop wasting `21` trash GCDs on `Seal of Wisdom [20357]` on dying mobs (`F3 +48.35s`, `F11 +33.34s`, `F12 +31.24s`, `F25 +28.06s`, double-cast `F38`), and press **`Exorcism` / `Holy Wrath`** on Undead/Demon trash!

6. **Bind & Press `Divine Shield [1020]` (`0` Casts All Raid!) + Stay Behind Cleaving Mobs (`F19` & `F36` Fix):**
   - On `F19 Elder Frostsaber`, stepping behind the saber avoids the `+9.74s` `1,572` `Cleave`, and pressing `Divine Shield` (or `Lay on Hands` / `Stoneform` / `Healing Potion`) during the `0.84s` window at `51%` HP (`+11.23s` → `+12.06s`) prevents the entire death (`-45s` lost on F19 AND prevents the 8-boss rebuff disaster!).
   - On `F36 Gharalis`, popping `Divine Shield [1020]` breaks **`Piercing Wail [1287735]`** Fear immediately instead of eating an **`11.17s` tail silence (`1:18.54→1:29.71`)** right as the boss died!

7. **Enforce a Mandatory Post-Death & Pull-Check Buff Checklist (`F1–F44` Buff Leaks):**
   - Never pull **8 straight bosses (`F20–F44`) without `Arcane Brilliance [23028]`**, **4 straight bosses (`F20–F30`) without `Prayer of Fortitude [21564]` & `Prayer of Spirit [27681]`**, or **6 bosses (`F1–F24`) without `Gift of the Wild [21850]`**. Losing `Arcane Brilliance` directly nerfs `5/5 Divine Intellect` + `5/5 Champion of the Light`. Also never swap to `Fire Resistance Aura [19900]` mid-combat on Frost trash (`F19 +46.04s`), and immediately toggle **`Retribution Aura [10301]`** if Claude Pal dies (like `F44 Nythus`, where Ret Aura fell to `47.83%`).

8. **Clean Up Demon/Undead Rotation on `F36 Gharalis` (`55` Parse) & `F41 Kathris` (`56` Parse) (`+120 to +200` DPS on Both):**
   - **`F36 Gharalis` (Demon):** Press `Exorcism [10314]` on pull and every `15.0s` (`6` casts possible in `89.7s`) — waiting until **`+0:55.54`** threw away `4` instant Holy nukes (`+4k–6k` dmg) + `1–2` `Holy Wrath` casts!
   - **`F41 Kathris` (Undead):** Never cancel **`Holy Wrath [10318]`** mid-cast (`+0:44.22` cancel cost `4.76s` and pushed cast #2 to `+2:02.76` — each cast hit for `4,016` dmg!), eliminate the **`37.96s` `Exorcism` gap (`+0:53.10→+1:31.06`)**, and keep `Consecration` at `85–90%` instead of `53.84%` (`9` casts in `133.8s` = `7` missed Consecrations!).

9. **Fix Opener Discipline & Stop Casting Single-Target Buffs/Mounts Mid-Boss (`F24, F30, F44`):**
   - Always pre-cast `Seal of Wisdom [20357]` `5s` before pull (you forgot on `F20`, `F24`, and `F44`).
   - Never fat-finger **`Summon Charger [23214]` at `+0:01.29` on `F30 Gloomlurker`** (`+4.33s` opener delay).
   - Stop casting single-target **`Blessing of Wisdom [19854]` on Claude (`F24 +1:56.43`, followed by `9.21s` idle!)** or **`Blessing of Kings [20217]` on Dingyy Il (`F44 +2:47.50`)** during boss combat — refresh Greater Blessings out of combat, and keep `Consecration` rolling on `F24 Ala'ro` (`39.28%` / `11` casts in `224s` is unacceptable).

10. **Dodge `Freezing Trap [1294444]` on `F27 Tracker Stillwind` (`+100+` DPS on `F27`):**
    - Eating **`9` `Freezing Trap` debuffs (`19.74%` uptime)** caused your `1:00.37→1:08.69` (`8.32s`), `1:10.19→1:16.75` (`6.56s`), and `1:29.62→1:35.87` (`6.24s`) dead gaps and drove your `-151.1 DPS` loss to Claude (`662.7` vs `813.8`). Pre-move out of `Freezing Arrow` / trap landings rather than tunneling stationary.

11. **Fix Crit Starvation, Swap `Maelstrom` Trinket, Lock In Melee Group Buffs & Bring Engineering Explosives (`+80 to +160` Boss DPS):**
    - Replace **`Darkmoon Card: Maelstrom`** (`10.6 DPS` raid-wide!) with **`Chained Essence of Eranikus`** (`84–91 DPS` for `#1` Rets on Bandalar/Council!) for cleave bosses and `Adaptive Combat Assistant` / Crit trinket on ST.
    - Prioritize **Crit/Agility upgrades** (`42` Crit / `124` Agi vs `#1`s `70–119` Crit / `215–237` Agi) to push Melee/Holy crit from `14–17%` toward `25–30%` and lock **`Vengeance [20050]` at `98%+`** (currently `85.87%` overall).
    - Coordinate with raid lead to keep you in a **`Battle Shout` + `Leader of the Pack` + `Windfury Totem`** group on all 13 bosses (you lacked `Battle Shout` on `8/13` and `LotP` on `9/13`!), and bring **`Goblin Sapper Charge [13241]`** + **`Dense` / `SAF-T Clever Dynamite`** to fill Ret's natural `3s` CD wait windows (`+73 DPS` Bandalar / `+109 DPS` Council for `#1` Rets).