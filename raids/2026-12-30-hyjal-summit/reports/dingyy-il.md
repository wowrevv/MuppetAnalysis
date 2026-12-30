# Dingyy Il — Protection Warrior Full Hyjal Summit GCD-by-GCD Forensic Review

**Character:** Dingyy Il (`Protection Warrior`, `1/18/32`, `ilvl 66`) | **Raid Clear:** Hyjal Summit `13/13` (`32:59.5` boss combat, `19:32.4` trash combat across `25` pulls)
**Aggregate Output:** `449.7` Boss DPS (`890,278` dmg) | `375.6` Trash DPS (`440,348` dmg) | `91.1` Avg Parse (**FOUR 99s**) | `3` Deaths (`F43` x1, `F44` x2) | `5` Interrupts (#2 in raid) | `1` Offensive Dispel
**Direct Role Context:** Sole Protection Warrior in the raid (co-tanks: Prot Paladin `Eg Bert` `0/35/16` and Feral `Archdruid Bam` `8/33/10` -> `0/41/10`; Arms Warrior `Gondor Gondor` `32/18/1`). Benchmarked directly against Classic+ Forever Zone 3002 `#1` Protection Warriors: **Blue Shout** (`4/15/32`, `#1` Bandalar `964.9 DPS`) and **Gillas Vibes** (identical `1/18/32` build, `#1` Wild King `741.3 DPS`).

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

> **GCD Accounting Standard (Empirically Verified from Cast Deltas):** Classic+ Forever Protection Warrior **ON-GCD** (`1.5s`) spells = `Shield Slam`, `Revenge`, `Sunder Armor`, `Thunder Clap`, `Demoralizing Shout`, `Battle Shout`, `Rend`, `Execute`, `Reckless Swings`, `Shield Wall`, `Recklessness`, `Berserker Rage`, `Shield Bash`, `Challenging Shout`, `Mocking Blow`, `Victory Rush`, `Concussion Blow`, `Shoot Bow`, plus `1.0s`-cast `Thorium Grenade` begins. **OFF-GCD** spells = `Heroic Strike`, `Cleave`, `Shield Block`, `Bloodrage`, `Taunt`, `Last Stand`, `Charge`, `Intercept`, stance swaps, potions/elixirs, `Damage Sigmoid`, and `Goblin Sapper Charge`. Passive/encounter triggers (`Elune's Light`, `Emerald Weakness`, `Unstable Dream`) are excluded from player GCD math.

| Fight | Encounter | Dur | DPS | WCL Parse | Table Rank | #1 Zone 3002 DPS (Player) | % of #1 | Active % | ON-GCD Eff. (Actual/Theo) | Dead Gaps `>2.5s` (ON-GCD / Any-Cast) | Deaths | Fight-Specific Forensic Headline |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| **F1** | Bandalar, Summit Guardian | `1:56.5` | `668.7` | **99** | `#8` | `964.9` (Blue Shout) | `69.3%` | `99.32%` | `79.8%` (`62/77.7`) | `33.7s` / `2.6s` | `0` | Elite Execute (`157.8 DPS`), but `0%` Battle Shout, only `3` WF hits (`5.9 DPS` vs `#1`'s `153.2`), `0` Retaliation (`-55.5 DPS`), half `#1`'s Cleaves. |
| **F7** | Ancient of Decay | `1:13.7` | `447.2` | **96** | `#13` | `801.0` (Bruss Ww) | `55.8%` | `97.89%` | `69.2%` (`34/49.2`) | `32.8s` / `17.2s` | `0` | `8.52s` ON-GCD drought (`00:54.14->01:02.65`); `0%` Battle Shout; `40.7%` TC uptime; `0` Mighty Rage/Sigmoid. |
| **F9** | Time-Lost Battalion | `2:29.3` | `434.5` | **98** | `#4` | `628.8` (Bruss Ww) | `69.1%` | `99.53%` | `72.3%` (`72/99.5`) | `54.0s` / `21.3s` | `0` | Heavy `26` Sunder spam (`10.5 CPM`, `3` cast while SS ready); only `4` Executes in `34s` sub-20% window; `33.6%` Shield Block. |
| **F14** | Sylvestris & Stormwraith | `2:28.3` | `619.9` | **99** | `#4` | `849.1` (Gillas Vibes) | `73.0%` | `99.14%` | `77.9%` (`77/98.9`) | `46.7s` / `13.5s` | `0` | Strong Cleave/Execute (`11` casts), **but ate `14.8%` melee crits (`4/27` hits!)** with `35.6%` Shield Block & `30.3%` Demo Shout. |
| **F20** | Priestess of the Eclipse | `1:35.7` | `384.1` | **94** | `#7` | `807.1` (Protection Warrior) | `47.6%` | `99.14%` | `59.6%` (`38/63.8`) | `46.0s` / `39.7s` | `0` | Two `9s+` ON-GCD droughts (`00:09.48->00:18.59`, `00:33.95->00:43.64`) during `Lunar Mark`/`Starfall`; `SS` avg `9.48s`; `23.1%` SB. |
| **F24** | The Restoration of Ala'ro | `3:44.1` | `341.0` | **87** | `#7` | `625.6` (Dean War) | `54.5%` | `82.49%` | `58.9%` (`88/149.4`) | `116.6s` / `88.9s` | `0` | Multi-wave downtime + **`2.35%` Demo Shout uptime (`1` cast!)**, `15.5%` SB (`7.5%` melee crits!), **`9` Sunders cast with SS ready!** |
| **F27** | Tracker Stillwind | `2:10.9` | `498.0` | **97** | `#7` | `786.7` (Lephr Skold) | `63.3%` | `98.90%` | `72.2%` (`63/87.2`) | `41.9s` / `15.2s` | `0` | Clean `Intercept` recoveries (`01:08.41`, `01:38.42`) & `10` Executes; `28.7%` Shield Block (`3.7%` crits); `0%` Battle Shout. |
| **F30** | Old Gloomlurker | `2:03.2` | `652.8` | **99** | `#9` | `995.4` (Gillas Vibes) | `65.6%` | `98.42%` | `77.9%` (`64/82.2`) | `34.9s` / `15.1s` | `0` | Strong cleave/Revenge (`97.0 DPS`) + `64.4%` Crusader, but `4` Sunders cast while SS ready, `34.4%` SB, `0%` Battle Shout. |
| **F36** | Gharalis the Abyssal | `1:29.7` | `366.1` | **90** | `#8` | `712.3` (Gillas Vibes) | `51.4%` | `87.98%` | `66.9%` (`40/59.8`) | `21.9s` / `15.5s` | `0` | Best `Shield Block` (`65.2%`, `0` crits!); `12.12s` tail idle is scripted `8s` `Piercing Wail [1287735]` stun; `27.5%` Demo Shout. |
| **F41** | Kathris the Haunted | `2:13.8` | `243.4` | **79** | `#4` | `671.2` (Kalle Mask) | `36.3%` | `87.68%` | `48.2%` (`43/89.2`) | `80.1s` / `58.0s` | `0` | **NO `Well Fed` food & NO `Rumsey Rum`**, `10.5%` SB (`100%` crit on 1 hit), `5` Sunders with SS ready; `Soul Tether` forced gaps. |
| **F43** | Council of Thorns | `4:11.9` | `408.8` | **73** | `#4` | `1,027.9` (Gillas Vibes) | `39.8%` | `94.09%` | `76.8%` (`129/168.0`) | `64.9s` / `35.5s` | **1** | **Preventable death @ `03:26.87`:** `12.7s` no Shield Block, `92s` expired Stoneshield, `1.0s` grenade at `5.5k` HP; **`0` Reckless Swings & `0` Bloodrage in `4:12`!** `36` Sunders! |
| **F44** | Nythus the Dreambound | `3:42.2` | `364.2` | **74** | `#7` | `700.6` (Blue Shout) | `52.0%` | `99.66%` | `59.4%` (`88/148.2`) | `103.5s` / `78.2s` | **2** | **TWO preventable deaths (`00:36.20`, `02:02.01`)** to `3.0s`-cast `Breath of Decay` (`6,431`) with `Last Stand` & `Shield Wall` unused; Death #2 by **`8` HP overkill** (no Rumsey Rum!). |
| **F46** | The Wild King | `3:40.1` | `520.0` | **99** | `#9` | `741.3` (Gillas Vibes) | `70.1%` | `99.17%` | `61.3%` (`90/146.8`) | `112.8s` / `66.5s` | `0` | **99 parse, yet `-221.3 DPS` behind same-spec `#1`:** `25` Sunders vs `14`, `3` Reckless Swings vs `10`, `9` Executes vs `21`, `34.3%` SB vs `66.1%`, `0` Mighty Rage vs `2`. |
| **BOSS** | **ALL 13 BOSSES COMBINED** | **`32:59.5`** | **`449.7`** | **`91.1`** | — | — | — | **`95.33%`** | **`67.3%` (`888/1319.7`)** | **`789.8s` / `467.2s`** | **`3`** | **18 boss melee crits taken (`4.89%`)**, `32.88%` weighted SB, `46.31%` Demo Shout, `35.55%` Battle Shout, `252` boss Sunders, `0` Retaliations. |
| **TRASH** | **ALL_TRASH_COMBINED (`25` pulls)** | **`19:32.4`** | **`375.6`** | — | — | — | — | **`87.91%`** | **`64.0%` (`500/781.6`)** | **`385.3s` raw** | **`0`** | `183` Sunders (`#1` trash cast!), `148` Cleaves, `131` Shield Slams, **`1` Demo Shout in `19.5` min**, `3` zero-DPS pulls (`F15/F33/F35`), `5/5` Starfall interrupts. |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2A. Boss-by-Boss Rotation Cadence, Opener, CD Drift & Dead-Gap Classification

Every single boss had **0 cancelled cast bars** (`begins` only occurred on `9` `Thorium Grenade` throws, all `9` completed). However, **ON-GCD efficiency across bosses averaged `67.3%` (`888/1319.7`)**, driven by **three structural drains**: (1) rage starvation from under-using `Reckless Swings [1329555]` (`0.70 CPM` vs `#1`'s `3.1 CPM`), `Bloodrage [2687]` (`0.61 CPM`), and `Mighty Rage [17528]` (`4` total); (2) `252` boss `Sunder Armor` casts (`7.64 CPM`), including **`39` Sunders pressed while `Shield Slam` was ALREADY off cooldown (`>=6.0s`)**; and (3) `35.8s` of pure dead time + `13.2s` of mid-combat re-elixiring from 3 preventable deaths on `F43/F44`.

| Fight | Boss (`Dur`) | ON-GCD / Theo (`%`) | OFF-GCD | 1st Cast / 1st ON-GCD | `SS` (`6s` CD) Actual/Theo (`Avg`) | `Rev` / `SB` (`SB%`) | `Sun` (`>5th` / `SS Ready!`) | `TC` / `DS` / `Rend` | `Exe` / `RS` / `BR` | Major Dead Gaps `>2.5s` (`MM:SS.ss`) & Verified Cause |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **F1** | Bandalar (`116.5s`) | `62/77.7` (`79.8%`) | `53` | `0.27s` / `0.83s` | `14/20` (`6.99s`) | `16` / `12` (`52.6%`) | `8` (`3` / `2`) | `6` / `1` / `2` | `11` / `1` / `1` | `00:46.06->00:49.70` (`3.64s`, `Entangling Roots`/rage), `00:49.70->00:53.45` (`3.75s`, HS weave/no ON-GCD), `01:36.58->01:39.15` (`2.57s`, post-Recklessness pause before Mighty Rage). |
| **F7** | Decay (`73.7s`) | `34/49.2` (`69.2%`) | `22` | `0.33s` / `1.07s` | `10/13` (`6.84s`) | `5` / `7` (`55.6%`) | `8` (`3` / `0`) | `2` / `1` / `3` | `4` / `1` / `1` | `00:26.56->00:30.35` (`3.79s`, `Spore Explosion` positioning), `00:49.90->00:54.14` (`4.24s`, `Rotting Breath` @ `00:53.24`), **`00:54.14->01:02.65` (`8.52s`, pure rage drought — only 1 `Shield Block` at `00:56.08` while `Bloodrage` sat ready until `01:03.70`!)**. |
| **F9** | Battalion (`149.3s`) | `72/99.5` (`72.3%`) | `56` | `0.69s` / `0.69s` | `18/25` (`8.69s`) | `11` / `11` (`33.6%`) | `26` (`9` / `3`) | `6` / `2` / `2` | `4` / `2` / `2` | `00:57.32->01:03.27` (`5.96s`, add swap Vaelorian->Basaltus), **`01:55.23->02:02.19` (`6.97s`, sloppy double stance-dance `Zerker->Def->Zerker->Def` between `01:54.78` and `02:00.88` dumping all rage!)**, `02:13.54->02:18.04` (`4.50s`, another `Def` swap). |
| **F14** | Sylvestris (`148.3s`) | `77/98.9` (`77.9%`) | `57` | `0.62s` / `0.62s` | `18/25` (`7.25s`) | `13` / `10` (`35.6%`) | `21` (`11` / `1`) | `6` / `1` / `3` | `11` / `2` / `1` | `00:32.36->00:37.56` (`5.20s`, `Storm Leap` reposition), `01:45.42->01:50.79` (`5.37s`, `Sapper` @ `01:49.69` + range gap), `02:03.82->02:07.83` (`4.01s`, pooling rage before `Shield Wall` + `Berserker Stance`). |
| **F20** | Priestess (`95.7s`) | `38/63.8` (`59.6%`) | `15` | `0.80s` / `0.80s` | `11/16` (`9.48s`) | `2` / `4` (`23.1%`) | `12` (`7` / `3`) | `2` / `1` / `4` | `5` / `1` / `1` | **`00:09.48->00:18.59` (`9.11s`) & `00:33.95->00:43.64` (`9.69s`)** — both align with `Lunar Fire`/`Lunar Mark`/`Starfall` movement, compounded by low incoming melee (`7` boss swings total) starving rage without `Reckless Swings` (`1` cast) or `Mighty Rage` (`0`). |
| **F24** | Ala'ro (`224.1s`) | `88/149.4` (`58.9%`) | `43` | `1.78s` / `1.78s` | `23/38` (`9.28s`) | `12` / `7` (`15.5%`) | `32` (`14` / `9`) | `4` / `1` / `3` | `5` / `3` / `3` | `00:01.78->00:06.63` (`4.86s`, slow opener after `Reckless Swings`/`Bloodrage` pre-engage), `01:14.74->01:26.56` (`11.81s`), `01:28.07->01:43.97` (`15.91s`), `01:48.48->02:04.88` (`16.41s`) — wave transitions & `Debilitate` phases, **plus `9` Sunders pressed while `Shield Slam` was ready!** |
| **F27** | Tracker (`130.9s`) | `63/87.2` (`72.2%`) | `51` | `0.79s` / `0.79s` | `15/22` (`7.60s`) | `9` / `9` (`28.7%`) | `14` (`9` / `0`) | `4` / `3` / `6` | `10` / `2` / `1` | `01:04.28->01:11.54` (`7.26s`, `Freezing Trap` @ `01:06.00`, recovered via `Intercept` @ `01:08.41`), `01:31.96->01:39.62` (`7.66s`, `Howling Wind`/`Freezing Trap` kiting, recovered via `Intercept` @ `01:38.42`). |
| **F30** | Gloomlurker (`123.2s`) | `64/82.2` (`77.9%`) | `50` | `1.06s` / `1.06s` | `15/21` (`7.17s`) | `15` / `10` (`34.4%`) | `13` (`8` / `4`) | `5` / `2` / `3` | `8` / `2` / `2` | **`00:30.97->00:35.97` (`5.00s`, `Beseech the Mists` — queued `3` Heroic Strikes + `Damage Sigmoid`, ZERO ON-GCDs!)**, **`01:36.46->01:41.46` (`5.00s`, pure rotation gap: stood in melee with `Shield Block` + `HS` at `01:37.32` and skipped `2` full GCDs!)**. |
| **F36** | Gharalis (`89.7s`) | `40/59.8` (`66.9%`) | `38` | `0.29s` / `0.29s` | `11/15` (`7.23s`) | `10` / `10` (`65.2%`) | `11` (`2` / `1`) | `3` / `1` / `1` | `2` / `1` / `1` | `00:46.38->00:51.07` (`4.69s`, `Boiling Scream` + Kathris phase swap), `01:17.59->01:29.71` (`12.12s` tail idle = scripted `8s` `Piercing Wail [1287735]` stun at `01:20.03`, **not player error**). |
| **F41** | Kathris (`133.8s`) | `43/89.2` (`48.2%`) | `22` | `0.41s` / `1.97s` | `10/23` (`9.92s`) | `0` / `2` (`10.5%`) | `16` (`10` / `5`) | `1` / `1` / `2` | `8` / `2` / `2` | `00:26.75->00:40.32` (`13.57s`), `01:05.67->01:17.76` (`12.09s`), `01:50.72->02:00.86` (`10.14s`) — all three align cleanly with `Soul Tether` -> `Fragmented Soul` `Birth` intermissions (`00:30`, `01:08`, `01:53`). Still wasted `5` GCDs casting `Sunder` while `SS` was ready (`0` melee hits = `0` Revenge procs). |
| **F43** | Council (`251.9s`) | `129/168.0` (`76.8%`) | `110` | `2.28s` / `2.28s` | `32/42` (`7.92s`) | `32` / `28` (`37.7%`) | **`36`** (`31` / `2`) | `12` / `9` / `4` | `2` / **`0`** / **`0`** | **`03:26.35->03:41.79` (`15.44s` — DEAD from preventable Baelin death @ `03:26.87`!)**; `00:00.00->00:02.28` (`2.28s` slow pull opener); `02:30.64->02:35.46` (`4.82s` rage/movement). **ZERO `Reckless Swings` & ZERO `Bloodrage` in a `4:12` fight!** |
| **F44** | Nythus (`222.2s`) | `88/148.2` (`59.4%`) | `60` | `0.18s` / `0.18s` | `21/38` (`10.32s`) | `11` / `13` (`29.8%`) | **`30`** (`25` / `6`) | `7` / `4` / `3` | `7` / `3` / `2` | **`00:34.81->00:52.71` (`17.90s` — Death #1 @ `00:36.20` + `6.58s` re-elixiring!)**, **`01:59.91->02:19.62` (`19.71s` — Death #2 @ `02:02.01` + `6.66s` re-elixiring!)**, `00:52.71->00:59.97` (`7.26s`, `Unstable Dream` @ `00:55.86`), `01:21.00->01:28.49` (`7.49s`, `Sapper` + Brambles cleave), `02:40.51->02:48.09` (`7.58s`, rage dry after `Battle Shout`). |
| **F46** | Wild King (`220.1s`) | `90/146.8` (`61.3%`) | `67` | `0.12s` / `0.12s` | `26/37` (`8.72s`) | `9` / `12` (`34.3%`) | **`25`** (`20` / `3`) | `6` / `3` / `5` | `9` / `3` / `3` | **`00:38.60->00:49.16` (`10.56s`, Spider Form `Malignancy` kiting — only `Damage Sigmoid` @ `00:45.58`)**, `01:51.07->01:58.68` (`7.61s`, `Fixate` + `Spider Form`, only `2` HS weaves), `02:43.99->02:56.13` (`12.14s`, `Dire Laceration` off-tank swap to `Archdruid Bam` + `Fixate`), **`03:31.50->03:38.09` (`6.59s`, abandoned Execute phase early via `Sunder Armor` + `Defensive Stance` swap at `03:32.60`, then rage-starved with `0` Mighty Rage!)**. |

### 2B. Major Cooldown, Potion, Trinket & Stance Alignment Audit

On Classic+ Forever, **`Shield Wall [871]`, `Recklessness [1719]`, and `Retaliation [20230]` DO NOT share a cooldown** — verified directly in our own log (`F1`: `Shield Wall @ 01:35.00` -> `Recklessness @ 01:36.58` = `1.58s` apart; `F24`: `03:32.24` -> `03:34.11` = `1.87s` apart; `F46`: `03:08.80` -> `03:17.01` = `8.21s` apart) and on `#1` Blue Shout's Bandalar parse (all three active in the same `1:53` fight!).

| Cooldown / Consumable | Spell ID | Forever CD (Verified) | Dingyy Boss Casts (`Trash`) | Realistic Raid Capacity | Verdict |
|---|---|---:|---:|---:|---|
| **`Reckless Swings`** | `1329555` | `15s` (`15.84s` min obs.) | `23` (`8` trash = `0.70` boss CPM) | `90–110+` boss casts (`~3.1 CPM` `#1`) | **MASSIVE LEAK:** Spec'd it, then forgot it (`0` on `4:12` Council, `3` on `3:40` Wild King vs `#1` Gillas's `10`!). |
| **`Shield Block`** | `2565` | `5s` (`4.99s` min obs.) | `135` (`53` trash = `4.09` boss CPM) | `240+` boss casts (`~7.7–7.9 CPM` `#1`) | **CRITICAL DEFENSIVE LEAK:** `32.88%` boss uptime (`27.44%` all-raid) vs `#1` `58.2–66.1%` -> `18` boss melee crits taken! |
| **`Bloodrage`** | `2687` | `60s` (`60.03s` min obs.) | `20` (`10` trash = `0.61` boss CPM) | `38–42` boss casts (`1.0+ CPM`) | **UNDERUSED:** Free off-GCD rage; `0` casts on `4:12` Council (`F43`), `1` on `2:28` Sylvestris (`F14`) & `2:11` Tracker (`F27`). |
| **`Retaliation`** | `20230` | Independent CD | **`0` (`0` trash)** | `3–4` heavy melee bosses/pulls | **COMPLETELY UNBOUND/FORGOTTEN:** `#1` Blue Shout gained **`+55.5 DPS` (`6,289` dmg)** from `1` `Retaliation` on Bandalar! Huge on F1, F9, F14, F30, F43. |
| **`Recklessness`** | `1719` | Independent CD | **`3` (`0` trash)** | `3–4` (used F1, F24, F46; `38.5m` & `53.0m` gaps!) | Good `Shield Wall + Recklessness` Execute pairing when used, but drifted `8–23m` past ready between F1->F24->F46. |
| **`Shield Wall`** | `871` | `~7m` (`425.6s` min obs.) | `7` (`0` trash) | `9–10` (used F1, F14, F24, F30, F43, F44, F46) | Good offensive pairing on F1/F14/F24/F30/F46, **catastrophically held through TWO Breath deaths on F44 Nythus** (`00:36`, `02:02`)! |
| **`Last Stand`** | `12975` | `~8m` (`477.1s` min obs.) | `5` (`0` trash) | `8–9` (used F7, F36, F43, F44, F46) | **HELD THROUGH BOTH F44 DEATHS** (`00:36.20` & `02:02.01`) — popped only at `02:58.34` after dying twice! |
| **`Damage Sigmoid`** | `1291097` | Trinket (`444.4s` min obs.) | `6` (`1` trash) | `12–13` (1 per boss; skipped `F7, F9, F20, F24, F27, F36, F41`!) | `Adaptive Combat Assistant` absorb shield + Nature reflect unused on **7 of 13 bosses** (and skipped before F44 Death #1!). |
| **`Mighty Rage Potion`** | `17528` | `2m` shared pot CD | **`4`** (`F1, F14, F24, F30`) | `12–16` across 13 bosses | **ZERO** on `F46 Wild King` (where `#1` Gillas popped **2**!), `F7, F9, F20, F27, F36, F41`. |
| **`Greater Stoneshield`** | `17540` | `2m` shared pot CD | **`2` mid-fight** (`F43@03:44`, `F44@01:42`) + pre-pots (`F27`, `F43`) | Refresh every `2:00` on heavy physical bosses | Expired `92s` before dying to Baelin melee on `F43`; popped on `F44` right before a **Nature** breath instead of saving pot CD for Major Healing / Nature Protection! |
| **`Goblin Sapper` / `Thorium Grenade`** | `13241` / `19769` | `5m` / `1m` | `4` Sappers (`1` trash) / `3` Grenades (`6` trash) | `10+` Sappers / `15+` Grenades | Nice F14/F24/F41/F44 Sappers (`582` avg hit), **but channeling a `1.0s` grenade at `5,529` HP on `F43@03:24.03` helped get you killed.** |

### 2C. Complete All-25 Hyjal Trash Pull Audit (`F3..F40`, `1,172.42s` Total)

Across all `25` trash pulls (`19m32s`), Dingyy dealt **`440,348` damage (`375.6 DPS`)**, maintained `87.91%` weighted Active Time and `64.0%` ON-GCD efficiency (`500/781.6`), and scored **all `5` of his raid interrupts (`Shield Bash` on Priestess of the Moon `Starfall`) + `1` `Shield Slam` dispel (`Renew`)** on trash. However, **`Sunder Armor` (`183` casts, `9.37 CPM`) was STILL his `#1` trash cast** (ahead of `Cleave` `148` and `Shield Slam` `131`), he cast **`Demoralizing Shout` literally ONCE (`1` cast in `19.5` minutes!)**, `Shield Block` dropped to `2.71 CPM` (`53` casts), and he logged **3 zero-DPS pulls (`F15, F33, F35`) plus `3` severely late/low-active pulls (`F16, F26, F29`)**:

| Fight | Trash Pull | Dur | DPS | Active % | ON-GCD (`%`) | OFF | 1st Cast | Gaps `>2.5s` | `SS` / `Sun` / `Clv` / `HS` / `TC` / `DS` / `SB` / `Rev` | Forensic Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| **F3** | Steelbark Ancient | `54.4s` | `112.2` | `97.76%` | `26/36.3` (`71.7%`) | `20` | `0.53s` | `4` (`17.8s`) | `8 / 7 / 7 / 5 / 3 / 0 / 7 / 7` | High armor/damage-reduction ancient; solid SB (`7`). |
| **F4** | Druid of the Claw | `115.9s` | `402.1` | `99.71%` | `52/77.3` (`67.3%`) | `36` | `0.22s` | `10` (`44.7s`) | `13 / 23 / 15 / 7 / 4 / 0 / 9 / 10` | `23` Sunders (`0` Demo Shout, `0` Reckless Swings); `1` Grenade. |
| **F5** | Druid of the Claw | `25.7s` | `597.3` | `96.20%` | `14/17.1` (`81.7%`) | `8` | `0.02s` | `1` (`2.5s`) | `4 / 3 / 5 / 1 / 2 / 0 / 1 / 4` | Best trash GCD efficiency (`81.7%`) & instant `0.02s` opener! |
| **F6** | Druid of the Claw | `71.4s` | `377.6` | `96.21%` | `36/47.6` (`75.6%`) | `26` | `0.15s` | `3` (`14.8s`) | `7 / 13 / 12 / 4 / 5 / 0 / 5 / 8` | Solid AoE (`12` Cleaves, `5` TC, `1` Grenade, `1` Battle Shout). |
| **F10** | Huntress | `3.2s` | `203.1` | `77.86%` | `1/2.1` (`46.7%`) | `0` | `0.52s` | `0` (`0.0s`) | `0 / 1 / 0 / 0 / 0 / 0 / 0 / 0` | `3.2s` stray post-F9 cleanup mob. |
| **F11** | Blackthorne Sentinel | `39.4s` | `469.7` | `95.07%` | `18/26.2` (`68.6%`) | `16` | `1.13s` | `5` (`19.0s`) | `5 / 4 / 8 / 3 / 3 / 0 / 2 / 5` | Good `8` Cleaves + `1` Concussion Blow. |
| **F12** | Druid of the Claw | `38.9s` | `344.3` | `67.40%` | `14/26.0` (`53.9%`) | `11` | `0.16s` | `2` (`6.6s`) | `4 / 4 / 7 / 0 / 3 / 0 / 1 / 2` | Dropped off mid-pull (`67.4%` active, `1` SB). |
| **F13** | Druid of the Claw | `56.8s` | `445.8` | `95.32%` | `25/37.9` (`66.0%`) | `19` | `1.64s` | `3` (`15.4s`) | `7 / 13 / 12 / 1 / 3 / 0 / 1 / 1` | `13` Sunders vs `1` Shield Block & `1` Revenge! |
| **F15** | Lady Starsong / Elder... | `11.7s` | **`0.0`** | **`0%`** | `0/7.8` (`0.0%`) | `0` | **NONE** | `0` | `0 / 0 / 0 / 0 / 0 / 0 / 0 / 0` | **ZERO PARTICIPATION (`78.1s` after F14 — completely missed pull!).** |
| **F16** | Lady Starsong / Elder... | `17.1s` | `166.9` | **`37.68%`** | `1/11.4` (`8.8%`) | `0` | **`13.23s`** | `0` | `1 / 0 / 0 / 0 / 0 / 0 / 0 / 0` | **Arrived `13.23s` late (`1` Shield Slam total in `17.1s`!).** |
| **F17** | Blackthorne Sentinel | `28.9s` | `524.8` | `91.95%` | `16/19.2` (`83.2%`) | `7` | `0.89s` | `1` (`3.7s`) | `4 / 4 / 4 / 0 / 2 / 0 / 0 / 2` | **Clutch `Starfall` Shield Bash** + `1` Grenade + `1` Battle Shout (`83.2%` GCD eff.). |
| **F18** | Ancient Protector | `30.4s` | `418.8` | `99.60%` | `11/20.2` (`54.3%`) | `10` | `2.88s` | `3` (`13.1s`) | `2 / 4 / 0 / 4 / 0 / 0 / 2 / 2` | **Clutch `Starfall` Shield Bash** + `Intercept`, slow `2.88s` opener. |
| **F19** | Elder Frostsaber | `83.8s` | `510.6` | `91.52%` | `35/55.9` (`62.6%`) | `25` | `3.66s` | `7` (`24.9s`) | `9 / 12 / 16 / 2 / 5 / 0 / 3 / 8` | High DPS (`16` Cleaves + `1` Sapper), but `3.66s` late opener (`Shakin Bacøn` died at `00:12.08` to melee!). |
| **F22** | Snow Giant | `159.4s` | `354.8` | `79.38%` | `66/106.2` (`62.1%`) | `51` | `0.17s` | `12` (`74.1s`) | `18 / 22 / 11 / 22 / 5 / 0 / 8 / 13` | **`Starfall` Shield Bash + `Renew` Shield Slam dispel**, `1` Grenade, `1` Sigmoid, but `74.1s` in ON-GCD gaps & `22` Sunders. |
| **F23** | Stone Giant | `44.6s` | `460.0` | `99.83%` | `21/29.7` (`70.6%`) | `12` | `0.54s` | `6` (`21.1s`) | `5 / 7 / 9 / 0 / 3 / 1 / 2 / 5` | **ONLY trash pull in the entire raid with a `Demoralizing Shout` (`1`)!** |
| **F25** | Blackthorne Ranger | `34.5s` | `290.5` | `88.58%` | `14/23.0` (`60.8%`) | `7` | `1.95s` | `2` (`7.6s`) | `4 / 8 / 3 / 0 / 0 / 0 / 0 / 0` | **Clutch `Starfall` Shield Bash** + `1` Grenade; `0` SB/`0` Rev/`0` TC. |
| **F26** | Snow Giant | `16.7s` | `142.3` | **`65.85%`** | `5/11.1` (`45.0%`) | `1` | **`5.43s`** | `1` (`4.1s`) | `1 / 2 / 0 / 1 / 0 / 0 / 0 / 0` | **`5.43s` late arrival** (`13.1s` after F25); opened with double `Sunder` instead of `SS`. |
| **F28** | Lady Starsong / Elder... | `111.9s` | `413.4` | `85.93%` | `52/74.6` (`69.7%`) | `29` | `1.54s` | `10` (`42.7s`) | `14 / 21 / 14 / 9 / 6 / 0 / 2 / 7` | `21` Sunders vs only `2` Shield Blocks in `1:52`! `1` Grenade. |
| **F29** | Old Gloomlurker (reset) | `8.7s` | `52.2` | `3.56%` | `4/5.8` (`68.8%`) | `3` | `2.08s` | `1` (`2.7s`) | `1 / 2 / 0 / 2 / 0 / 0 / 0 / 0` | `8.7s` boss leash/reset pull before F30. |
| **F33** | Underdusk Frenzy | `5.4s` | **`0.0`** | **`0%`** | `0/3.6` (`0.0%`) | `0` | **NONE** | `0` | `0 / 0 / 0 / 0 / 0 / 0 / 0 / 0` | **ZERO PARTICIPATION** (`Jet Lagg` died to melee at `00:05.43`!). |
| **F35** | Underdusk Frenzy | `5.1s` | **`0.0`** | **`0%`** | `0/3.4` (`0.0%`) | `1` | `2.75s` | `0` | `0 / 0 / 0 / 0 / 0 / 0 / 0 / 0` | Only drank `Winterfall Firewater` (`00:02.75`); zero attacks. |
| **F37** | Ancient Protector | `95.7s` | `408.9` | `95.74%` | `41/63.8` (`64.3%`) | `28` | `1.70s` | `5` (`28.7s`) | `11 / 16 / 15 / 3 / 3 / 0 / 5 / 8` | **5th `Starfall` Shield Bash**, `15` Cleaves, `16` Sunders. |
| **F38** | Stone Giant | `26.2s` | `355.7` | `86.29%` | `12/17.5` (`68.7%`) | `8` | `2.15s` | `1` (`3.7s`) | `3 / 6 / 0 / 5 / 0 / 0 / 3 / 3` | Single giant; `6` Sunders in `26s` (`2.15s` opener). |
| **F39** | Druid of the Claw | `52.8s` | `298.8` | `97.05%` | `21/35.2` (`59.7%`) | `12` | `0.01s` | `4` (`22.8s`) | `6 / 6 / 6 / 1 / 5 / 0 / 1 / 3` | Instant `0.01s` opener, `5` Thunder Claps, only `1` SB. |
| **F40** | Druid of the Claw | `33.9s` | `389.2` | `99.47%` | `15/22.6` (`66.3%`) | `7` | `1.11s` | `5` (`15.3s`) | `4 / 5 / 4 / 0 / 3 / 0 / 1 / 2` | Solid pull; `1` Concussion Blow, `1` SB. |
| **SUM** | **25 TRASH PULLS** | **`1172.4s`** | **`375.6`** | **`87.91%`** | **`500/781.6` (`64.0%`)** | **`337`** | — | **`77` (`385.3s`)** | **`131 / 183 / 148 / 70 / 55 / 1 / 53 / 90`** | `8` Reckless Swings, `10` Bloodrages, `6` Grenades, `1` Sapper, `5` Starfall interrupts. |

---

## Section 3: Spec-Specific Deep Forensic Audits & `#1` Forever Benchmark Diff

### 3A. Talent Comparison vs `#1` Zone 3002 Protection Warriors

Dingyy runs **`1/18/32`** across the entire raid (`F1 == F24 == F46`): **identical talent-for-talent** to `#1` Wild King **Gillas Vibes (`1/18/32`)**, differing from `#1` Bandalar **Blue Shout (`4/15/32`)** by 5 points:

| Talent / Tree | Dingyy Il (`1/18/32`) | `#1` Gillas Vibes (`1/18/32`) | `#1` Blue Shout (`4/15/32`) | Classic+ Forever Forensic Assessment |
|---|---|---|---|---|
| **Arms** | `Improved Rend 1/3` | `Improved Rend 1/3` | `Deflection 4/5` | Dingyy's `1/18/32` is **100% meta-verified** (identical to `#1` Wild King). Blue Shout trades Execute/Reckless Swings for `+4%` Parry (`Deflection 4/5` -> feeds `Master of Defense` rage + parry haste) + `5/5` Anticipation. |
| **Fury** | `Cruelty 5/5`, `Unbridled Wrath 5/5`, `Enrage 5/5`, `Imp. Execute 2/2`, **`Reckless Swings 1/1`** | Identical (`18` pts) | `Cruelty 5/5`, `Unbridled Wrath 5/5`, `Enrage 5/5` (`0` Imp. Exe, `0` Reckless Swings) | **CRITICAL:** Dingyy invests `3` Fury points in `Imp. Execute 2/2` + `Reckless Swings 1/1` (identical to Gillas!), **then fails to press `Reckless Swings` (`0.70` vs `3.1 CPM`) and cuts Execute phases short (`9` vs `21` on Wild King)!** |
| **Protection** | `Shield Spec 5/5`, `Anticipation 3/5`, `Imp. Bloodrage 2/2`, `Defiance 3/3`, `Master of Defense 2/2`, `Last Stand 1/1`, `Imp. Revenge 3/3`, `Vanguard 1/1`, `Concussion Blow 1/1`, `Imp. Shield Wall 2/2`, `Bastion 5/5`, `Focused Rage 3/3`, `Shield Slam 1/1` | Identical (`32` pts) | Drops `Imp. Bloodrage 2/2` for **`Anticipation 5/5`** (`+4` extra Defense) | Dingyy's spec is NOT holding him back — **his execution of his own `1/18/32` talents is**. With `Anticipation 3/5`, high `Shield Block` uptime is mandatory to eliminate boss melee crits! |

### 3B. Direct Boss-by-Boss Diff vs `#1` Classic+ Forever Prot Warriors

#### 1. `F46 The Wild King` — Dingyy (`520.0 DPS`, `99` Parse, `220.13s`) vs `#1` Gillas Vibes (`741.3 DPS`, `194.37s`) — **IDENTICAL `1/18/32` SPEC!**

| Metric / Spell | Dingyy Il (`220.1s`) | `#1` Gillas Vibes (`194.4s`) | Exact Gap & Root Cause |
|---|---:|---:|---|
| **Total DPS** | **`520.0`** | **`741.3`** | **`-221.3 DPS` despite identical talent spec & higher ilvl (`66` vs `64`)!** |
| **`Execute [20662/20647]`** | `9` casts (`2.5 CPM`, `75.8 DPS`, `88.9%` crit) | `21` casts (`6.5 CPM`, `149.7 DPS`, `38.1%` crit) | **`-73.9 DPS`!** Dingyy dropped `Berserker Stance` (`8.9%` vs `19.5%`) `8.6s` early (`03:31.50 Sunder` -> `03:32.60 Def Stance`) & popped **`0` Mighty Rage vs `2`**. |
| **`Heroic Strike [11567]`** | `38` casts (`10.4 CPM`, `94.7 DPS`) | `50` casts (`15.4 CPM`, `150.4 DPS`) | **`-55.7 DPS`!** Starved of rage by casting `3` `Reckless Swings` vs `10` & `0` Mighty Rage vs `2` (plus `511` STR vs `389` STR!). |
| **`Revenge [11601]`** | `9` casts (`2.5 CPM`, `28.0 DPS`, `7` hits) | `13` casts (`4.0 CPM`, `62.7 DPS`, `12` hits) | **`-34.7 DPS`!** Half the `Shield Block` casts = far fewer block-triggered Revenge procs! |
| **`Windfury Totem [10610]`** | `25` hits (`432.2` avg, `49.1 DPS`) | `27` hits (`555.5` avg, `77.2 DPS`) | **`-28.1 DPS`** (`Ironfoe` + `511` STR + `99` Crit + `Leader of the Pack 100%` vs Dingyy's `389` STR / `56` Crit / `12.4%` LotP). |
| **`Sunder Armor [11597]`** | **`25` casts (`6.8 CPM`)** | **`14` casts (`4.3 CPM`)** | **`+11` wasted Sunder GCDs** (`20` casts past stack 5!) — directly stole GCDs from `Rend`, `Thunder Clap`, `Reckless Swings`, and `Revenge`. |
| **`Shield Block [2565]`** | **`12` casts (`3.3 CPM`, `34.28%` up)** | **`25` casts (`7.7 CPM`, `66.13%` up)** | **LESS THAN HALF `#1`'s Shield Block casts/uptime!** |
| **`Reckless Swings [1329555]`** | **`3` casts (`0.8 CPM`, `8.13%` up)** | **`10` casts (`3.1 CPM`, `32.39%` up)** | **Left `7` full rage-generation cycles unused** on his own spec'd talent! |
| **`Rend [11574]`** | `5` casts (`44.97%` up, `9.6 DPS`) | `11` casts (`82.05%` up, `19.6 DPS`) | **`-10.0 DPS`** (`Rend` crits on Forever: `26.5%` crit on Gillas, `18.8%` on Dingyy). |
| **`Thunder Clap [11581]`** | `6` casts (`66.01%` up, `5.8 DPS`) | `10` casts (`79.93%` up, `13.7 DPS`) | **`-7.9 DPS`** + worse boss attack-speed slow uptime. |
| **`Demoralizing Shout [11556]`** | `3` casts (**`30.34%`** up) | `4` casts (**`89.88%`** up) | **`-59.5%` Demo Shout uptime** on the hardest-hitting final boss! |
| **`Goblin Sapper` / `Chili` / `Flame Lash`** | `0` / `0` / `0` (`0.0 DPS`) | `1` Sapper (`15.5`) + `Chili` (`1.7`) + `Heart of Wyrmthalak` (`8.9`) | **`-26.1 DPS`** in free trinket/consumable/engineering damage. |
| **`Shield Slam [23925]`** | **`26` casts (`7.1 CPM`, `140.8 DPS`)** | `24` casts (`7.4 CPM`, `132.6 DPS`) | **BRIGHT SPOT:** Dingyy actually **BEAT `#1`** in `Shield Slam` DPS (`+8.2 DPS`, `1.2k` avg, `34.6%` crit)! |

#### 2. `F1 Bandalar, Summit Guardian` — Dingyy (`668.7 DPS`, `99` Parse, `116.50s`) vs `#1` Blue Shout (`964.9 DPS`, `113.36s`)

- **Group/Raid Buff Gap (`-147.3 DPS` + `-232 AP`):** Dingyy got only **`3` Windfury Totem hits (`5.9 DPS`)** vs Blue Shout's **`26` hits (`153.2 DPS`)**, AND had **`0.00%` Battle Shout** (never pressed it himself!).
- **Player-Controlled Rotation Gap (`-148.9 DPS`):**
  1. **`Retaliation [20230]`:** `0` casts (`0.0 DPS`) vs Blue Shout's `1` cast (`15` hits, **`55.5 DPS`**) while tanking Bandalar + Treants!
  2. **`Cleave [20569]` & `Thunder Clap [11581]` on Treants:** Dingyy pressed `7` Cleaves (`36.8 DPS`) + `6` Thunder Claps (`17.3 DPS`) vs Blue Shout's **`14` Cleaves (`135.4 DPS`) + `12` Thunder Claps (`37.1 DPS`)** — a **`-118.4 DPS`** AoE/cleave gap (Dingyy defaulted to `27` single-target `Heroic Strikes` vs Blue Shout's `16`!).
  3. **`Dragonbreath Chili [15851]`:** `0` vs `10.2 DPS`.
  4. **`Shield Block [2565]`:** `12` casts (`52.55%` up) vs `15` casts (`58.15%` up).
  5. **Bright Spots on F1:** Dingyy matched Blue Shout on `Execute` (`11` casts, `157.8` vs `160.7 DPS`), beat him on `Shield Slam` (`14` casts, `107.4` vs `100.9 DPS`), and had `16` Revenges vs `14`.

### 3C. Survivability, Mitigation, Melee Crits Taken & Raid Utility Audit

1. **Shocking Boss Melee Crit Rate (`4.89%` Across All Bosses — `18` Boss Melee Crits Taken!):**
   - Across `368` landed boss melee hits (`545` swings), Dingyy ate **`~18` melee crits (`4.89%`)** — and across all fights (`771` landed melee hits), **`29` melee crits (`3.8%`)**!
   - Worst offenders: **`F14 Sylvestris & Stormwraith`: `14.8%` melee crit rate (`4/27` hits — `12.5%` on Stormwraith, `33.3%` on Sylvestris!)**; **`F24 Ala'ro`: `7.5%` (`3/40`)**; **`F44 Nythus`: `5.6%` (`1/18`)**; **`F43 Council`: `5.2%` on Baelin Ashleaf (`5/97`)**; **`F27 Tracker`: `3.7%` (`1/27`)**; **`F46 Wild King`: `3.3%` (`1/30`)**; **`F30 Gloomlurker`: `3.1%` (`1/32`)**; **`F1 Bandalar`: `2.8%` (`5.3%` on Bandalar himself)**; **`F41 Kathris`: `100%` (`1/1`, `3.1k` crit)**.
   - **Root Cause:** With `Anticipation 3/5` + aggressive DPS-leaning tank pieces (`Don Julio's Band`, `Battleborn Armbraces`, `Handcrafted Mastersmith Leggings`) + `Berserker Stance` swaps (which lock out `Shield Block`), Dingyy is **not crit-immune without `Shield Block`**, yet maintained only **`32.88%` weighted boss `Shield Block` uptime** (`4.09 CPM`, dropping to `15.5%` on Ala'ro, `28.7%` on Tracker, `29.8%` on Nythus, `34.3%` on Wild King, `35.6%` on Sylvestris, `37.7%` on Council) vs `#1` Prot Warriors at **`58.15%–66.13%` (`7.7–7.9 CPM`)**.
2. **`Demoralizing Shout [11556]` & `Thunder Clap [11581]` Raid Debuff Collapse:**
   - Raid-wide weighted boss `Demoralizing Shout` uptime: **`46.31%`** (`30` boss casts total; literally **`1` cast** on each of `F1, F7, F14, F20, F24, F36, F41`, yielding **`2.35%`** on Ala'ro, **`27.48%`** on Gharalis, **`30.34%`** on Sylvestris & Wild King, and **`38.63%`** on Bandalar!). Only `1` cast across all `25` trash pulls (`19.5` min)!
   - Raid-wide weighted boss `Thunder Clap` uptime: **`62.58%`** (`64` boss casts; weak `40.69%` on Decay, `39.34%` on Ala'ro, `56.62%` on Sylvestris, `59.81%` on Nythus, `66.01%` on Wild King vs `#1`'s `79.93%–91.40%`).
3. **`Battle Shout [11551]` Missing on 8 of 13 Bosses (`35.55%` Weighted Uptime!):**
   - Dingyy cast `Battle Shout` **ONLY `4` TIMES IN THE ENTIRE `52.5`-MINUTE RAID** (`F6@01:09.83`, `F17@00:26.28`, `F26@00:14.31`, and `F44@02:40.51` — **1 boss cast all night!**).
   - Because Arms Warrior `Gondor Gondor` was in another party for most of the raid, Dingyy had **`0.00%` Battle Shout on `F1, F7, F14, F20, F27, F30, F36, F41`**, `40.04%` on `F24`, and `27.77%` on `F44` — throwing away `+232 AP` for himself and his party for **two-thirds of boss combat**.
4. **Interrupts (`5`) & Dispels (`1`) — Genuine Bright Spot:**
   - **#2 in the entire 20-man raid** (`5` of `26` raid interrupts, behind only Arms Warrior `Gondor Gondor`'s `12`), landing **`5/5` clutch `Shield Bash [1672]` interrupts on Priestess of the Moon `Starfall [1300354]`** (`F17, F18, F22, F25, F37`), plus **`1` offensive `Shield Slam` dispel** stripping `Renew [1289450]` on `F22`! (Only missed opportunity: `0` interrupts on `F4/F6/F37` `Rotting Keeper`/`Druid of the Talon` `Wrath` casts or `F41` `Kathris` `Shriek`.)

### 3D. All 3 Deaths — Exact 20-Second Pre-Death Forensic Recaps

#### Death #1 — `F43 Council of Thorns` @ `03:26.87` (`KB: Baelin Ashleaf Melee [1]`, `1,714` + `2,013` overkill)
- **What Happened (Exact Chronology):**
  - `01:54.31`: Dingyy popped `Last Stand` (on CD for death). His pre-pull `Greater Stoneshield Potion [17540]` expired around **`~01:54.5`** (`56.33%` total uptime = `141.9s` = `~114.5s` pre-pot + `27.4s` post-rez pot at `03:44.50`). **He then tanked Baelin Ashleaf for `92` full seconds with his potion CD 100% READY and unused!**
  - `03:04.58` (`-22.29s`): Popped `Shield Wall [871]` (`12.00s` duration -> **expired at `03:16.58`**).
  - `03:14.18` (`-12.70s`): Last **`Shield Block [2565]`** before death! **He did not press off-GCD `Shield Block` for the final `12.70` seconds of his life (2 full CDs missed at `03:19.18` & `03:24.18`)!**
  - `03:20.53` (`-6.34s`): Baelin `Melee` hits for `1,772` (unblocked, `8,250/10,689` HP).
  - `03:22.92` (`-3.95s`): Baelin `Melee` hits for **`2,815`** (unblocked, **drops Dingyy to `5,529/10,689` HP — `51.7%` HP!**).
  - `03:23.13` (`-3.74s`): Casts `Cleave` (burning rage instead of `Shield Block`).
  - **`03:24.03 -> 03:25.03` (`-2.84s` to `-1.84s`): STARTS CHANNELING A `1.0s` `THORIUM GRENADE [19769]` WHILE AT `5,529` HP WITH `SHIELD BLOCK`, `GREATER STONESHIELD`, AND `MAJOR HEALING POTION` READY!**
  - `03:26.06` (`-0.81s`): `Prayer of Mending` heals `843` -> `6,495/10,689` HP (Treant hits `267` -> `6,228`).
  - `03:26.39` (`-0.48s`): Baelin **`Maul [1289144]`** hits for **`4,514`** (`blk=0`, drops to `1,714/10,689` HP).
  - `03:26.85` (`-0.02s`): Baelin **`Melee [1]`** hits for **`3,727`** (`1,714` + `2,013` overkill, `blk=0`) -> **DEAD at `03:26.87`!**
- **Verdict — 100% Preventable:** Refreshing `Greater Stoneshield` (`+2,000` armor, off CD for `92s`!), pressing off-GCD `Shield Block` (off CD for `7.7s`!) to push Baelin's `2,815` / `3,727` melee swings off the crit/crush table, keeping `Rumsey Rum` (`+150` HP), or drinking a `Major Healing Potion`/`Healthstone` instead of channeling a `Thorium Grenade` at `5.5k` HP all prevent this death (costing `14.9s` dead time and crashing F43 to a `73` parse).

#### Death #2 — `F44 Nythus the Dreambound` @ `00:36.20` (`KB: Crushing Brambles [1271000]`, `1,076` + `1,306` overkill)
- **What Happened (Exact Chronology):**
  - `00:31.67` (`-4.53s`): `Crushing Brambles [1271000]` tick #1 (`1,733`, `8,956/10,689` HP).
  - `00:32.60` (`-3.60s`): **Nythus BEGINS casting `Breath of Decay [1315237]` (`3.00-second` telegraphed cast bar!!).**
  - `00:33.18` (`-3.02s`): `Crushing Brambles` tick #2 (`1,733`, `7,497/10,689` HP). Dingyy casts `Shield Slam` (`00:33.30`).
  - `00:34.66` (`-1.53s`): `Crushing Brambles` tick #3 (`1,733`, `7,387/10,689` HP). Dingyy casts **`Sunder Armor` #9 in `35s`** (`00:34.81`) and `Heroic Strike` (`00:35.41`).
  - `00:35.55` (`-0.65s`): Dingyy presses **`Shield Block [2565]`** — **`0.05s` before a Nature Breath that CANNOT be blocked!**
  - `00:35.60` (`-0.59s`): **`Breath of Decay [1315237]`** hits for **`6,431` Nature damage** -> drops him to `1,431/10,689` HP!
  - `00:36.00` (`-0.20s`): `Rootbound Agony [1270260]` ticks for `355` -> `1,076/10,689` HP.
  - `00:36.18` (`-0.01s`): `Crushing Brambles` tick #4 hits for **`2,382`** (`1,076` + `1,306` overkill) -> **DEAD at `00:36.20`!**
- **Verdict — 100% Preventable:** **EVERY SINGLE DEFENSIVE WAS 100% READY AND UNUSED:** `Last Stand [12975]` (OFF-GCD, `+3,207` max HP -> survives with `~1,900` HP!), `Shield Wall [871]` (`-75%` damage -> Breath hits for `1,608` instead of `6,431`, Brambles hit for `~595` -> survives at `7,500+` HP!), `Damage Sigmoid` (absorb shield), and Potion/Healthstone (`0` used!). Eating `4` straight `Crushing Brambles` ticks into a `3.00s`-telegraphed `6,431` Breath without pressing a single real defensive is pure tunnel vision.

#### Death #3 — `F44 Nythus the Dreambound` @ `02:02.01` (`KB: Rootbound Agony [1270260]`, `241` + **`8` OVERKILL!**)
- **What Happened (Exact Chronology):**
  - After Death #2's battle rez (`00:46`), Dingyy lost `Power Word: Fortitude [10938]`, `Greater Blessing of Kings`, and `Mark of the Wild`, dropping his max HP by **`2,010` (`10,689` -> `8,679` max HP!)** — AND he had let `Rumsey Rum Black Label [25804]` (`+15` Stamina = **`+150` base HP**) expire after `F36`!
  - `01:42.57` (`-19.44s`): Drank `Greater Stoneshield Potion` (locking his `2m` potion CD for armor while facing `6,431` Nature Breaths!).
  - `01:53.72` (`-8.29s`): Full HP (`8,679/8,679`). Two Nythus melees (`1,245` @ `01:56.32`, `1,207` @ `01:57.82`) + `Rootbound Agony` ticks drop him to `6,205–6,672/8,679` HP.
  - **`01:58.90` (`-3.11s`): Nythus BEGINS casting `Breath of Decay [1315237]` (`3.00-second` cast bar!) while Dingyy is sitting at `6,205` HP!**
  - What did Dingyy press during the `3.00s` cast bar? `01:59.91 Revenge`, `02:01.07 Heroic Strike`. **ZERO DEFENSIVES!**
  - `02:01.90` (`-0.11s`): **`Breath of Decay [1315237]`** hits for **`6,431`** -> drops him from `6,672` to **`241/8,679` HP!**
  - `02:02.00` (`-0.01s`): **`Rootbound Agony [1270260]`** ticks for `249` (`241` + **`8` OVERKILL!**) -> **DEAD BY 8 HP at `02:02.01`!**
- **Verdict — 100% Preventable (THREE INDEPENDENT WAYS!):**
  1. **`Last Stand [12975]`** was **STILL 100% READY AND OFF-GCD** (not pressed until `02:58.34`!) — `+2,604` HP = survives at `2,596` HP!
  2. **`Shield Wall [871]`** was **STILL 100% READY** (not pressed until `03:17.08`!) — `-75%` damage = Breath hits for `1,608`, survives at `~4,800` HP!
  3. **Even `Rumsey Rum Black Label [25804]` ALONE (`+150` HP, missing on `F41/F43/F44/F46`) would have survived the `8` HP overkill with `142` HP to spare!**

### 3E. Gear, Enchants, Swaps (`F1 -> F24 -> F46`) & Exact-`sp=` Consumables Audit

- **Gear Swaps (`F1 -> F24 -> F46`):** **ZERO (`0`) swaps across all 18 slots.** Dingyy wore the exact same threat/mitigation hybrid kit from Bandalar to Wild King (no Nature Resistance / max-Stamina swap for Nythus `6,431` Nature Breaths, no pure DPS trinket swap like `Heart of Wyrmthalak` / `Hand of Justice` for farm/low-DTPS bosses like `F20 Priestess` or `F41 Kathris`).
- **Set Bonuses Active:** Wearing `4` Glory pieces (`Greathelm`, `Breastplate`, `Sabatons`, `Gauntlets of Glory`) gave him BOTH `Tier 1 - Warrior - Protection 2P Bonus - Defense [1300970]` AND `Tier 1 - Warrior - Arms/Fury 2P Bonus - Haste [1300968]`.
- **Unenchanted / Suboptimal Slots vs `#1` Forever Benchmarks:**
  - **MISSING ENCHANT — Shoulder (`Thundercrest Pauldrons`, ilvl 70):** `enchant: None`! Both `#1` Prot Warriors enchant shoulders (`Blue Shout`: `+5 Nature Resistance [2486]` on the exact same `Thundercrest Pauldrons`; `Gillas Vibes`: `+5 Fire Resistance [2483]` on `Shoulders of Glory`). Missing `+5 Nature Resistance` directly increases `Breath of Decay` / `Rootbound Agony` damage on Nythus!
  - **No Temp Weapon Stone/Oil (`tempId: None` on F1, F24, F46):** Classic+ Forever temp weapon stones/oils stack **with** Windfury Totem — apply `Elemental Sharpening Stone` (`+2%` Crit) or `Dense Sharpening Stone` (`+8` dmg) for free threat/DPS on every boss!
  - **Defensive vs Threat/DPS Enchants (`389` STR / `56` Crit vs `#1` Gillas's `511` STR / `99` Crit & `#1` Blue Shout's `429` STR / `64` Crit / `10` Haste):**
    * `Head` (`Greathelm of Glory`): `HP +100 [1503]` vs `#1` Blue Shout `Attack Speed +1% [2543]` / `#1` Gillas `Strength +8 [1506]`.
    * `Neck` (`Horn of Ve'han`): `Agility +5 [904]` vs both `#1`s `Strength +5 [856]`.
    * `Wrist` (`Battleborn Armbraces`): `Stamina +9 [1886]` vs both `#1`s `Strength +9 [1885]`.
    * `Hands` (`Gauntlets of Glory`): `Agility +10 [8206]` vs `#1` Gillas `Strength +15 [2563]`.
    * `Legs` (`Handcrafted Mastersmith Leggings`): `HP +100 [1503]` vs `#1` Gillas `Strength +8 [1506]`.
    * Note: His current `HP +100` / `Stamina +9` enchants are defensible for progression survivability, **but** they cannot compensate for `32.9%` Shield Block or holding `Last Stand`/`Shield Wall` through `Breath of Decay`!
- **Exact-`sp=` Consumables Audit (All 13 Bosses):**
  - `Flask of the Titans [17626]`: **100.00% across all 13/13 bosses** (elite!).
  - `Elixir of the Phalanx [1250920]`, `Elixir of the Mongoose [17538]`, `Winterfall Firewater [17038]`, `Gift of Arthas [11371]`, `Juju Power [16323]`: **100.00% on 11/13 bosses**, dropped only momentarily during F43/F44 deaths (`82.1%` on F43; `87.1%–90.6%` on F44 because he impressively re-potted all 4 mid-fight after BOTH battle rezzes!).
  - **`Well Fed [1248406]` (Stat Food) & `Well Fed XP Boost [1243969]`:** `100.00%` on 12/13 bosses — **MISSING (`0%`) on `F41 Kathris the Haunted`!** (Also compare `Well Fed [1248406]` vs both `#1` Prot Warriors using `Well Fed [1248422]`.)
  - **`Rumsey Rum Black Label [25804]`:** `100.00%` on `F1–F36`, then **COMPLETELY MISSING (`0%`) on the final 4 hardest bosses (`F41, F43, F44, F46`)** — directly fatal on F44 Death #3 (`8` HP overkill)!
  - **`Dragonbreath Chili [15851]`:** **`0%` across ALL 13 bosses** (stacks ON TOP of `Well Fed`; worth `+10.2 DPS` on F1 for `#1` Blue Shout!).
  - **`Mighty Rage Potion [17528]`:** Only **`4` bosses (`F1, F14, F24, F30`)** — missing on `9/13` bosses including `F46 Wild King`!

---

## Section 4: Legitimate Data-Backed Strengths

1. **Four 99 Parses (`91.1` Raid Average) & Elite `Shield Slam` Scaling:** Posted `99`s on **Bandalar (`668.7 DPS`)**, **Sylvestris (`619.9 DPS`)**, **Old Gloomlurker (`652.8 DPS`)**, and **The Wild King (`520.0 DPS`)** — actually **beating `#1` Gillas Vibes on `Shield Slam` DPS (`140.8` vs `132.6 DPS`, `26` casts, `34.6%` crit)** on Wild King and matching `#1` Blue Shout's `Execute` DPS (`157.8` vs `160.7`) on Bandalar.
2. **Smart `Shield Wall + Berserker Stance + Recklessness + Execute` Burst Combo:** Exploits Classic+ Forever's decoupled Warrior 30m/7m CDs cleanly on `F1` (`01:35.00 SW -> 01:35.53 Zerker -> 01:36.58 Reck -> 01:39.15 Mighty Rage -> 11 Executes @ 80% crit`), `F24` (`03:32.24 SW -> 03:34.11 Reck -> 5 Executes @ 100% crit`), and `F46` (`03:08.80 SW -> 03:12.96 Zerker -> 03:17.01 Reck -> 9 Executes @ 88.9% crit`).
3. **#2 in Raid Interrupts (`5/5` Starfall Denials) + Offensive `Shield Slam` Dispel:** Stopped `5` raid-wiping Priestess of the Moon `Starfall [1300354]` casts with `Shield Bash [1672]` across `F17, F18, F22, F25, F37`, and purged `Renew [1289450]` on `F22` with `Shield Slam`.
4. **Textbook Threat-Drop Recovery on `F46 The Wild King`:** When his `02:55.78` `Taunt` didn't lock Wild King after the `Dire Laceration` tank swap, he chained `02:58.09 Challenging Shout` -> `02:59.44 Battle Stance` -> `02:59.64 Mocking Blow` -> `03:00.81 Defensive Stance` -> `03:03.79 Taunt` in `8` seconds flat to keep the raid alive.
5. **High Baseline Reliability & Mid-Fight Re-Buffing Discipline:** `0` cancelled casts all raid, `95.33%` weighted boss Active Time, `100%` `Flask of the Titans [17626]` uptime across all `13` bosses, and instant `4`-elixir re-potting mid-combat after BOTH `F44` battle rezzes (`00:46.13–00:50.03` and `02:12.96–02:16.84`).

---

## Section 5: Brutally Honest Priority Action Plan (12 Ultra-Specific, Timestamp-Backed Fixes)

1. **Bind `Last Stand [12975]` & `Shield Wall [871]` Directly to `F44 Nythus`'s `3.00s` `Breath of Decay [1315237]` Cast Bar (Eliminates 2/3 Raid Deaths):**
   - `Breath of Decay` gives a full `3.00s` warning (`00:32.60->00:35.60` & `01:58.90->02:01.90`) before dealing `6,431` Nature damage. Stop pressing `Shield Block` (`00:35.55`, zero effect on Nature spells!) and leaving both major defensives unused until `02:58.34`/`03:17.08`. Rule: any time you are `<8.5k` HP or overlapping `Crushing Brambles` when `Breath of Decay` starts casting, press off-GCD `Last Stand` (`+2,604` to `+3,207` HP) on the first danger Breath and `Shield Wall` (`-75%` damage -> `1,608` hit) on the second — and sidestep out of `Crushing Brambles` immediately after tick #1 (`00:31.67`) instead of eating `4` straight ticks (`7,581` avoidable dmg!).
2. **Never Let `Shield Block [2565]` Lapse or Channel a Grenade Under Heavy Physical Burst (`F43 Council` Death @ `03:26.87`):**
   - After `Shield Wall` faded at `03:16.58` (`12.0s` duration), you left off-GCD `Shield Block` unpressed for `12.70s` (`03:14.18` -> death), let `Greater Stoneshield [17540]` stay expired for **`92` seconds** (`~01:54.5` -> `03:44.50`), and channeled a `1.0s` `Thorium Grenade` (`03:24.03->03:25.03`) while at `5,529` HP (`51.7%`). On `F43`, set a `1:55` timer to refresh `Greater Stoneshield` on CD, keep `Shield Block` rolling every `5.0s` once `Shield Wall` fades, and replace any low-HP grenade with `Shield Block` + `Major Healing Potion`/`Healthstone`.
3. **Double Your `Shield Block [2565]` Cadence (`32.9%` -> `60%+` Boss Uptime) to Kill Your `4.89%` Boss Melee Crit Rate:**
   - You averaged `4.09 CPM` (`32.88%` boss uptime) vs `#1` Blue Shout (`7.9 CPM`, `58.15%`) and `#1` Gillas Vibes (`7.7 CPM`, `66.13%`), eating `18` boss melee crits (`14.8%` on `F14 Sylvestris`, `7.5%` on `F24 Ala'ro`, `5.2%` on `F43 Baelin`) AND starving your own `Revenge` procs (`2.5` vs `4.0 CPM` on `F46`). Target `>=6.5–7.5 CPM` (`>=55%` uptime) on every physical boss (`F1, F9, F14, F24, F27, F30, F43, F44, F46`) — worth **`+30–40 DPS` in extra `Revenge` procs + zero melee crits taken**.
4. **Stop Over-Spamming `Sunder Armor [11597]` & Eliminate the `39` Sunders Cast While `Shield Slam [23925]` Was Off Cooldown:**
   - You cast `252` boss Sunders (`435` total — `#1` ability in your log!), including `152` after stack 5 (`36` on `F43`, `30` on `F44`, `25` on `F46` vs `#1` Gillas's `14`) and **`39` Sunders pressed while `Shield Slam` was ALREADY ready (`>=6.0s`)** (`9` on `F24`, `6` on `F44`, `5` on `F41`, `4` on `F30`, `3` on `F9/F20/F46`). Hard rule: once 5 Sunders are up, **never** press `Sunder Armor` if `Shield Slam` (`6s` CD), `Revenge` (`5s` CD), `Reckless Swings` (`15s` CD), `Rend`, `Thunder Clap`, or `Demoralizing Shout` needs casting — and NEVER cast `Sunder Armor` mid-Execute phase (`F46@03:31.50`)! Reclaiming `10–15` wasted Sunder GCDs per boss + tightening `Shield Slam` from `7.0–10.3s` to `<=6.5s` is worth **`+40–65 DPS`**.
5. **Actually Use Your Own Spec'd `Reckless Swings [1329555]` (`15s` CD) & `Bloodrage [2687]` (`60s` CD) on Cooldown:**
   - You spent a Fury point on `Reckless Swings` (`15s` CD), then pressed it only `23` times across `33.0` minutes of bosses (`0.70 CPM` — **`0` times on `4:12` Council**, `3` times on `3:40` Wild King vs `#1` Gillas's **`10` casts / `3.1 CPM` / `32.4%` uptime**!). Same with off-GCD `Bloodrage` (`0` on `F43`, `1` on `F14/F27`). Pressing both on CD fuels `15+ CPM` `Heroic Strikes` (`+55.7 DPS` gap on `F46`) and eliminates rage-dry dead gaps (`F7@00:54.14->01:02.65`, `F46@03:31.50->03:38.09`).
6. **Self-Cast `Battle Shout [11551]` Every 2 Minutes Whenever `Gondor Gondor` Isn't in Your Party (`+232 AP`):**
   - You had **`0.00%` Battle Shout on 8 of 13 bosses** (`F1, F7, F14, F20, F27, F30, F36, F41`), `40.0%` on `F24`, and `27.8%` on `F44`, pressing `Battle Shout` only **once** across all 13 bosses (`F44@02:40.51`). One `1.5s` GCD pre-pull / every `120s` grants `+232 AP` for you and your entire party (`+25–40` personal DPS + massive party melee value). Also confirm Windfury Totem group placement on `F1` (`3` WF hits = `5.9 DPS` vs `#1`'s `153.2 DPS`), `F43` (`2.3 DPS`), and `F44` (`8.9 DPS`).
7. **Fix `Demoralizing Shout [11556]` (`46.3%` -> `90%+`) & `Rend [11574]` (`26.2%` -> `80%+`) Maintenance:**
   - You cast `Demo Shout` only **once** on `F1, F7, F14, F20, F24, F36, F41` (`2.35%` on Ala'ro, `30.34%` on Sylvestris & Wild King vs `#1` Gillas's `89.88%`) and **once across all `25` trash pulls**. Refresh `Demo Shout` every `~28s` on every boss and melee trash pack. Simultaneously, maintain `Rend [11574]` (`82.05%` uptime = `19.6 DPS` on `#1` Gillas's Wild King vs your `44.97%` = `9.6 DPS` — `Rend` crits for `23–26%` on Forever!).
8. **Start Pressing `Retaliation [20230]` (`0` Casts All Night!) & Stop Sitting on `Recklessness`, `Mighty Rage`, and `Damage Sigmoid`:**
   - `Retaliation` is on an **independent cooldown** from `Shield Wall` and `Recklessness` on Classic+ Forever (`#1` Blue Shout got **`+55.5 DPS` / `6,289` dmg** on `F1 Bandalar` alone!). Use `Retaliation` on `F1` (Treants), `F9` (Battalion), `F14` (Stormwraith), `F30` (Gloomlurker adds), and `F43` (Council Treants). Pop `Damage Sigmoid [1291097]` on EVERY boss (`6/13` used -> skipped `F7, F9, F20, F24, F27, F36, F41`), and pop `Mighty Rage Potion [17528]` on Execute/burst bosses (`4` used all raid -> **`0` on `F46 Wild King`** vs `#1` Gillas's `2`!).
9. **Commit Cleanly to Full Execute Windows (`F9`, `F46`) — Don't Double-Dance or Bail Early:**
   - On `F46 Wild King`, you only got `9` Executes (`75.8 DPS`) vs `#1` Gillas's `21` Executes (`149.7 DPS` — **`-73.9 DPS`**) because you popped `0` Mighty Rage potions, spent `2` GCDs inside Berserker Stance on `Reckless Swings`/`Recklessness` (`03:15.51–03:17.01`), then bailed out `8.6s` early (`03:31.50 Sunder` -> `03:32.60 Defensive Stance`). On `F9 Battalion`, you flipped `Berserker <-> Defensive` **four times in `28s`** (`01:54.78`–`02:22.95`), wiping your rage bar and getting only `4` Executes in a `34s` sub-20% window. Enter Execute once with `Bloodrage` + `Mighty Rage` + `Shield Wall` and spam `Execute` to `0%`.
10. **Swap `Heroic Strike` for `Cleave [20569]` + `Thunder Clap [11581]` on Every Multi-Target Boss (`F1`, `F30`, `F43`):**
    - On `F1 Bandalar` (boss + Treants), `#1` Blue Shout ran `14` Cleaves (`135.4 DPS`) + `12` Thunder Claps (`37.1 DPS`) vs your `7` Cleaves (`36.8 DPS`) + `6` Thunder Claps (`17.3 DPS`) while you burned `27` single-target `Heroic Strikes`. Any time `>=2` targets are in melee range (`F1` Treants, `F9`, `F14`, `F30` Horrors, `F43` Treants), default your off-GCD dump to `Cleave` and press `Thunder Clap` on `6s` CD (`+80–120 DPS` on add bosses).
11. **Enchant Your `Thundercrest Pauldrons`, Apply Temp Weapon Stones, & Never Drop `Rumsey Rum` / `Well Fed` / `Dragonbreath Chili`:**
    - Enchant your bare ilvl 70 `Thundercrest Pauldrons` (`+5 Nature Resistance [2486]` like `#1` Blue Shout for Nythus, or `+5 FR [2483]` like `#1` Gillas).
    - Apply `Elemental Sharpening Stone` (`+2%` Crit) or `Dense Sharpening Stone` to `Amalgamation Splitter` (stacks WITH Windfury Totem on Forever!).
    - Keep `Rumsey Rum Black Label [25804]` at `100%` through the END of the raid (dropping it after `F36` literally cost you your life to an `8` HP overkill on `F44`!), re-eat `Well Fed` after transitions (`0%` on `F41 Kathris`!), and stack `Dragonbreath Chili [15851]` on top of `Well Fed` (`0%` all raid -> free `+5–10 DPS`).
12. **Eliminate Zero-Participation Trash Pulls (`F15, F33, F35`) & Late Trash Openers (`F16, F19, F26`):**
    - You logged `0.0%` active on `F15`, `F33` (`Jet Lagg` died to melee at `00:05.43`!), and `F35`, arrived `13.23s` late on `F16` (`1` cast in `17.1s`), `5.43s` late on `F26`, and `3.66s` late on `F19` (`Shakin Bacøn` died to melee at `00:12.08`!). Use `Vanguard` (Defensive Stance `Charge [1240289]`) on pull engage (`15` trash charges used, but `0` on `F15/F16/F19/F26/F33/F35`) and stop drinking `Winterfall Firewater` mid-pull (`F35@00:02.75`) instead of tagging mobs.
