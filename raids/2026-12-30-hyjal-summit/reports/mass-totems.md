# Mass Totems — Enhancement Shaman Full Hyjal Summit GCD-by-GCD Forensic Review

**Report:** `zaw8bdDGL9qJThPH` (Hyjal Summit 13/13, Zone 3002 — Classic+ Forever) | **Spec:** Enhancement `17/32/2` (ilvl 64–65) | **Role Context:** Sole Shaman in the 20-man roster (zero same-raid mirror)  
**Headline Totals:** **85.6 Avg Parse** (two **99s**, five **95–98s**, one **65**, one **29**) | **881.6 Boss DPS** (`1,745,111` over `1,979.55s`) | **581.0 Trash DPS** (`681,196` over `1,172.42s`, 25 pulls) | **2 Deaths** (`F9 Battalion` Melee, `F44 Nythus` Crushing Brambles) | **3 Earth Shock Interrupts** | **6 Purges** | **832.25s Boss / 669.20s Trash Dead Gaps (`>2.5s`, WCL cast cadence; `947.72s` Boss / `710.68s` Trash strict GCD-only)**

---

## Section 1: Executive Scorecard (All 13 Hyjal Bosses + ALL_TRASH_COMBINED)

> **Methodology Note on Enhancement GCD Ceiling:** In Classic+ Forever, Enhancement Shaman is cooldown-limited rather than filler-locked. Core rotational ceilings are `Stormstrike` (`8.0s` CD = `7.5 CPM`), `Fire Nova` (`6.0s` CD = `10.0 CPM`), `Earth/Flame Shock` (`5.4s` CD at `3/5 Reverberation` = `11.1 CPM`), `Maelstrom Weapon` instant `Lightning Bolt` (`~4–5 CPM`), and `Magma Totem` (`40s` duration = `1.5–2.2 CPM`), totaling **~34–37 GCD CPM** at `#1` World pace (`Maze Maze` `34.2`, `Kübi Scott` `31.7`, `Crosis Purger` `27.3`). Below, `GCD Eff %` uses exact Forever GCD lengths (`1.00s` totems, `1.50s` Stormstrike, `1.43s` hasted spells with T1 2P), and `Dead Gaps >2.5s` reports WCL cast-cadence gaps (`GCD-only` gaps in parentheses). Raid contribution is shown via verified **Raid DPS Share %** (`player_dmg / raid_dmg`).

| Fight | Encounter | Dur | DPS | Raid Share | WCL Parse | #1 Forever Enh DPS (Player) | Active % | GCDs (Eff %) | Dead Gaps >2.5s (GCD-only) | Deaths | Fight Forensic Headline |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **F1** | **Bandalar, Summit Guardian** | `1:56.50` | `1,061.6` | `6.5%` | **81** | `1,611.5` (`Maze Maze`) | `96.15%` | `57` (`69.1%`) | `40.63s` (`51.85s`) | `0` | Only 52 FN / 130 Magma hits vs #1's 83/235; **3.68s avg MS hold** (max `7.68s`); only 10 SS & 6 LBs |
| **F7** | **Ancient of Decay** | `1:13.74` | `1,008.7` | `7.2%` | **99** | `1,319.7` (`Yogidiesel Sham`) | `92.36%` | `38` (`73.3%`) | `23.16s` (`23.39s`) | `0` | **99 parse**; elite `9.0` FN CPM & `83.8%` Flurry; but `3.23s` avg MS hold & overlapped BB (`47.5s` raid waste) |
| **F9** | **Time-Lost Battalion** | `2:29.28` | `668.0` | `6.2%` | **80** | `1,059.2` (`Dax Xa`) | `89.01%` | `66` (`62.0%`) | `60.71s` (`73.70s`) | **1** | Ripped `Vaelorian` melee at `01:42.03`; Reincarnated & wasted **32s clicking 7 elixirs** (`0` FN last `48.5s`) |
| **F14** | **Sylvestris and Stormwraith** | `2:28.34` | `949.5` | `7.1%` | **96** | `1,190.9` (`Tini Tin`) | `97.04%` | `71` (`67.8%`) | `60.25s` (`62.53s`) | `0` | Strong `88.7%` FS uptime & `8.1` FN CPM; severe `Stormstrike` drift (`11` casts, `13.11s` avg); RF held to `00:49.36` |
| **F20** | **Priestess of the Eclipse** | `1:35.70` | `888.2` | `7.3%` | **96** | `1,197.5` (`Tidepool Tidepooling`) | `95.78%` | `46` (`68.0%`) | `40.75s` (`43.28s`) | `0` | Clean opener (`1.56s`, `RF@5.67s`), `8.2` FN CPM; `0.00%` `Lightning Shield`, wrong Beast trinket (`Wild God's Favor`) |
| **F24** | **The Restoration of Ala'ro** | `3:44.05` | `653.4` | `7.7%` | **81** | `1,061.0` (`Dax Xa`) | `76.37%` | `85` (`53.0%`) | `130.06s` (`135.48s`) | `0` | Wave downtime (`01:16–02:04`), **held `Rage of the Farseer` to `02:26.92`** (lost 2nd cast!), `10.53s` MS hold at `02:13.17` |
| **F27** | **Tracker Stillwind** | `2:10.87` | `883.2` | `7.2%` | **97** | `1,096.4` (`Tguns Xl`) | `95.73%` | `62` (`67.1%`) | `43.60s` (`52.36s`) | `0` | **97 parse** (`65.3%` Elem Dev); ate 5 `Freezing Traps` (`01:06`, `01:22`, `01:41`), double-cast `Magma` `1.22s` apart |
| **F30** | **Old Gloomlurker** | `2:03.24` | `1,148.8` | `8.3%` | **99** | `1,536.8` (`Kasler Jasler`) | `96.99%` | `66` (`74.9%`) | `25.93s` (`39.37s`) | `0` | **Peak fight: 99 parse, 1,148.8 DPS, 88.8% Flurry**; despite `4.24s` pull delay + 4 manual totem drops (`00:07.57–10.57`) |
| **F36** | **Gharalis the Abyssal** | `1:29.71` | `864.6` | `7.8%` | **98** | `1,026.8` (`Rhoric Twist`) | `91.05%` | `39` (`61.8%`) | `38.83s` (`43.28s`) | `0` | **98 parse**; switched to post-nerf **`Shadow Oil` (`383` dmg)**; ate `01:20.03 Piercing Wail` fear (`10.69s` gap, no Tremor) |
| **F41** | **Kathris the Haunted** | `2:13.81` | `821.8` | `7.6%` | **97** | `1,109.8` (`Ordzik Il`) | `96.96%` | `58` (`61.3%`) | `56.75s` (`65.71s`) | `0` | **97 parse** + `00:08.35 Shriek` kick; big gaps (`9.59s`, `8.73s`) were Soul Tether phases; clipped FS `5.40s` at `00:38.14` |
| **F43** | **Council of Thorns** | `4:11.94` | `968.6` | `8.1%` | **65** | `2,644.1` (`Crosis Purger`) | `98.46%` | `107` (`60.4%`) | `96.29s` (`122.39s`) | `0` | **OOM collapse `02:56.76–03:46.38` (`49.6s` with 0 FN!)**; late 1st Mana Pot (`01:44.47`); `RF` at `01:01.54` wasted 58% of #2; 0 PCT |
| **F44** | **Nythus the Dreambound** | `3:42.24` | `801.1` | `6.8%` | **29** | `1,471.7` (`Aluska Forever`) | `65.23%` | `71` (`45.2%`) | `128.05s` (`139.44s`) | **1** | **Preventable death at `02:21.29` (83 overkill!)** — tunneled boss during 6 `Crushing Brambles` ticks; `83.82s` floor time |
| **F46** | **The Wild King** | `3:40.13` | `946.4` | `7.8%` | **95** | `1,187.1` (`Kübi Scott`) | `98.88%` | `107` (`68.7%`) | `87.24s` (`94.95s`) | `0` | **95 parse**, `98.9%` active, `24` SS; sabotaged by **`Shadow Oil` (`3.8 DPS`, `72.9%` Flurry)** & **4 `Flame Shock` clips** |
| **ALL** | **ALL 13 BOSSES COMBINED** | `32:59.55` | **`881.6`** | `7.3%` | **85.6 avg** | `1,341.0` avg #1 | `90.8%` | `873` (`26.5 CPM`) | **`832.25s`** (`947.72s`) | **2** | **Top-tier ST hands (`95–99` on 7/13), tanked by 2 deaths, Council OOM, Maelstrom holds & Shadow Oil** |
| **TRASH** | **ALL_TRASH_COMBINED (25)** | `19:32.42` | **`581.0`** | — | — | — | `60.5%` avg | `403` (`20.6 CPM`) | **`669.20s`** (`710.68s`) | `0` | **7 pulls arrived `11–41s` late (`141.65s` total)**, 4 zero-cast short pulls, `F22` `32.4s` stall + expired MS proc |

---

## Section 2: GCD-by-GCD Cadence, Opener, Cooldown & Trash Audit (All 13 Bosses + All 25 Trash Pulls)

### 2.1 Complete 13-Boss Rotational, Cooldown Drift & Maelstrom Audit

| Fight | GCDs / 1.5s Theo | 1st Cast | Totemic Call (`437009`) | SS Casts (Avg / Drift vs 8s) | FN Casts (Avg / Drift vs 6s) | Shocks ES+FS (Avg / Drift vs 5.4s) | FS Uptime (Clips) | MS Ready! Avg / Max Hold (Delayed >=1 GCD) | Major CDs (`RF` / `BB` / `Pot` / `MP` / `DR`) | Worst Dead Gaps (`MM:SS.ss`) & Verified Cause |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **F1 Bandalar** | `57 / 77.7` | `1.68s` | `00:01.68` | `10` (`11.94s`, `+3.94s`) | `17` (`6.57s`, `+0.57s`) | `15+4` (`6.05s`, `+0.65s`) | `66.92%` (`0`) | **`3.68s` / `7.68s`** (`5/6`) | `RF@9.81s`, `BB@9.81s`, `Frenzy@8.96s`, `DR@55.34s` | `00:47.98–00:52.52` (`4.54s`), `00:34.00–00:38.03` (`4.03s`), `01:13.53–01:17.51` (`3.98s`) — **rotational drift / MS capping** |
| **F7 Decay** | `38 / 49.2` | `1.45s` | `00:01.45` | `8` (`9.07s`, `+1.07s`) | `11` (`6.35s`, `+0.35s`) | `9+2` (`6.35s`, `+0.95s`) | `56.96%` (`0`) | **`3.23s` / `5.67s`** (`4/5`) | `RF@6.63s`, `BB@6.63s`, `Frenzy@6.13s` | `00:18.18–00:22.27` (`4.09s`, held MS `5.67s`), `00:55.84–00:59.88` (`4.05s`), `01:10.26–END` (`3.47s`) — **avoidable** |
| **F9 Battalion** | `66 / 99.5` | `2.47s` | `00:02.47`, `01:25.87`, `02:19.83` | `11` (`13.99s`, `+5.99s`) | `13` (`7.99s`, `+1.99s`) | `11+6` (`7.27s`, `+1.87s`) | `70.20%` (`0`) | `1.29s` / `2.53s` (`2/8`) | `RF@50.90s`, `BB@50.90s`, `Frenzy@51.40s`, `DR@53.06s` | `02:21.92–02:27.92` (`6.00s`), `02:15.10–02:19.83` (`4.73s`), `01:58.48–02:02.68` (`4.20s`) — **7-elixir mid-fight drinking spree after death** |
| **F14 Sylvestris** | `71 / 98.9` | `2.12s` | `00:02.12`, `00:59.27` | `11` (`13.11s`, `+5.11s`) | `20` (`7.37s`, `+1.37s`) | `16+8` (`6.26s`, `+0.86s`) | `88.73%` (`0`) | `1.95s` / `5.49s` (`2/8`) | `RF@49.36s`, `BB@49.36s`, `MP@40.78s`, `DR@89.78s` | `00:37.50–00:42.91` (`5.41s`), `01:53.48–01:58.83` (`5.35s`), `01:09.99–01:15.17` (`5.18s`) — **Storm Leap swaps + SS neglect** |
| **F20 Priestess** | `46 / 63.8` | `1.56s` | `00:01.56` | `9` (`10.03s`, `+2.03s`) | `13` (`7.44s`, `+1.44s`) | `12+3` (`6.09s`, `+0.69s`) | `65.67%` (`0`) | `1.85s` / `4.63s` (`2/5`) | `RF@5.67s`, `BB@5.67s`, `Frenzy@5.26s` | `00:23.79–00:28.34` (`4.55s`), `00:11.89–00:16.07` (`4.18s`), `01:13.26–01:17.26` (`4.00s`) — **Collapsing Star movement + 0% LShield** |
| **F24 Ala'ro** | `85 / 149.4` | `4.33s` | `00:04.33`, `00:46.61`, `02:17.75` | `16` (`13.86s`, `+5.86s`) | `21` (`10.48s`, `+4.48s`) | `18+6` (`9.24s`, `+3.84s`) | `42.33%` (`0`) | `2.52s` / **`10.53s`** (`4/11`) | **`RF@146.92s` (1 cast!)**, `BB@146.92s`, `MP@37.49s, 166.17s`, `DR@78.04s` | `01:48.43–02:04.39` (`15.96s`), `01:27.82–01:40.74` (`12.92s`), `01:16.11–01:27.82` (`11.71s`) — **wave intermission**; `02:13.17` `10.53s` MS hold avoidable |
| **F27 Tracker** | `62 / 87.2` | `2.72s` | `00:02.72`, `01:16.57` | `12` (`10.53s`, `+2.53s`) | `15` (`8.48s`, `+2.48s`) | `15+5` (`6.49s`, `+1.09s`) | `75.01%` (`0`) | `2.69s` / `8.00s` (`6/9`) | `RF@18.05s`, `BB@18.05s`, `Frenzy@17.68s`, `DR@54.41s` | `01:04.59–01:12.18` (`7.58s` — **ate `Freezing Trap [1294444]` at `01:06.00`**), `01:31.46–01:37.65` (`6.19s` — **trap/wind**) |
| **F30 Gloomlurker** | `66 / 82.2` | **`4.24s`** | `00:43.80` (missed pull!) | `13` (`9.79s`, `+1.79s`) | `16` (`7.10s`, `+1.10s`) | `17+3` (`6.18s`, `+0.78s`) | `51.13%` (`0`) | `2.55s` / `5.49s` (`5/8`) | `RF@15.31s`, `BB@15.31s`, `Frenzy@15.75s`, `DR@55.81s` | `00:00.00–00:04.24` (`4.24s` late pull + `00:07.57–00:10.57` 4 manual totems!), `00:38.14–00:42.31` (`4.17s`), `01:08.82–01:12.91` (`4.09s`) |
| **F36 Gharalis** | `39 / 59.8` | `3.54s` | `00:03.54` | `7` (`11.38s`, `+3.38s`) | `10` (`7.15s`, `+1.15s`) | `10+2` (`6.44s`, `+1.04s`) | `46.82%` (`0`) | `2.15s` / `3.72s` (`4/6`) | `RF@54.35s`, `BB@54.35s`, `Frenzy@53.78s`, `DR@66.92s` | `01:18.75–01:29.45` (`10.69s` — **ate `01:20.03 Piercing Wail` fear, 0 Tremor!**), `00:46.36–00:52.58` (`6.22s` — `Boiling Scream`) |
| **F41 Kathris** | `58 / 89.2` | `2.45s` | **NONE** (`0`) | `12` (`10.98s`, `+2.98s`) | `14` (`9.25s`, `+3.25s`) | `13+6` (`7.01s`, `+1.61s`) | `70.70%` (**1**) | `1.35s` / `2.15s` (`2/9`) | `RF@11.65s`, `BB@11.65s`, `Frenzy@11.06s` | `01:08.95–01:18.54` (`9.59s`) & `01:55.95–02:04.68` (`8.73s`) — **forced Soul Tether / Fragmented Soul swaps**; `02:08.62–END` (`5.19s` idle!) |
| **F43 Council** | `107 / 168.0` | `3.38s` | `00:08.24` (late!) | `24` (`10.52s`, `+2.52s`) | `28` (`8.66s`, `+2.66s`) | `17+15` (`8.00s`, `+2.60s`) | `90.84%` (**2**) | `1.90s` / `3.65s` (`6/13`) | `RF@61.54s, 241.53s`, `BB@61.54s`, `MP@104.47s, 224.60s`, `DR@103.90s, 226.15s` | `03:01.27–03:11.64` (`10.37s`), `03:36.12–03:45.18` (`9.06s`), `03:29.16–03:36.12` (`6.96s`) — **dead OOM (`49.62s` with 0 FN!)** |
| **F44 Nythus** | `71 / 148.2` | `1.38s` | **NONE** (`0`) | `14` (`10.11s`, `+2.11s`) | `20` (`6.92s`, `+0.92s`) | `17+6` (`6.17s`, `+0.77s`) | `50.30%` (**1**) | `2.13s` / `5.26s` (`4/9`) | `RF@8.44s`, `BB@5.83s`, `MP@27.83s`, `DR@NONE` | **`02:18.42–03:42.24` (`83.82s` dead floor time after `02:21.29` Brambles death!)**, `01:39.82–01:44.38` (`4.57s`) |
| **F46 Wild King** | `107 / 146.8` | `1.23s` | `01:18.97`, `02:25.86`, `03:03.76` | `24` (`9.10s`, `+1.10s`) | `25` (`8.54s`, `+2.54s`) | `24+10` (`6.60s`, `+1.20s`) | `78.57%` (**4**) | `1.30s` / `2.81s` (`2/13`) | `RF@6.61s, 191.30s`, `BB@6.61s`, `Frenzy@198.17s`, `MP@55.25s`, `DR@123.27s` | `01:21.92–01:27.08` (`5.17s`), `02:13.20–02:18.31` (`5.12s`), `01:46.27–01:51.33` (`5.05s`) — **movement/CD drift + 4 FS clips** |

### 2.2 Cancelled Casts, Double-Tap Totems, Flame Shock Clips & Maelstrom Holding Forensics

1. **Cancelled Hardcasts (`3` total across all 38 fights):**
   - `F9 Battalion` at `00:38.83` and `02:13.35`: **2 cancelled `Lightning Bolt [15208]`** begin-casts (hardcast attempts without 5-stack Maelstrom; all 149 completed LBs in the raid were `0.00–0.01s` 5-stack instant casts).
   - `F41 Kathris` at `01:28.98`: **1 cancelled `Lesser Healing Wave [10468]`** (`1.42s` before resuming `Earth Shock` at `01:30.40`).
2. **Maelstrom Ready! (`408501`) 5-Stack Capping — Massive Hidden DPS Leak:**
   - Across **110 boss procs**, Mass Totems averaged **`2.11s`** hold time (`40` held `>2.0s`, `18` held `>3.0s`), casting **>=1 intervening GCD on `48/110` procs (`43.6%`)** and **>=2 intervening GCDs on `12` procs**. Compare `#1` Wild King `Kübi Scott` (`1.51s` avg hold, `10.31%` uptime across 11 procs).
   - **Worst timestamped caps (every second capped at 5 stacks deletes new melee/WF Maelstrom stacks):**
     - `F24 Ala'ro 02:13.17`: held **`10.53s`** through `Stormstrike -> Totemic Call -> Flame Shock`.
     - `F1 Bandalar 01:15.20`: held **`7.68s`** through **4 GCDs (`Earth Shock -> Magma Totem -> Fire Nova -> Stormstrike`)** before firing LB at `01:22.88`! Bandalar averaged **`3.68s`** across 6 procs (`5/6 >2.0s`), costing 2–3 full `~1.8k` Lightning Bolts!
     - `F7 Decay 00:18.05`: held **`5.67s`** (`Earth Shock -> Fire Nova`); `00:59.94`: held **`4.50s`** (`Fire Nova -> Earth Shock`).
     - `F14 Sylvestris 01:53.34`: held **`5.49s`** (`Earth Shock`).
     - `F30 Gloomlurker 01:52.30`: held **`5.49s`** (`Stormstrike -> Fire Nova -> Earth Shock`); `01:11.21`: held **`4.59s`** (`Fire Nova -> Earth Shock`).
     - `F44 Nythus 01:43.51`: held **`5.26s`** (`Fire Nova -> Earth Shock -> Stormstrike`).
     - `F20 Priestess 00:26.65`: held **`4.63s`** (`Fire Nova -> Stormstrike`).
     - *(Note: `F27 Tracker 01:04.18` `8.00s` hold was forced by eating `Freezing Trap [1294444]` at `01:06.00`.)*
3. **Same-Target `Flame Shock [10448]` Clips (`8` verified on bosses — verified by exact `targetID`!):**
   - Verified Classic+ Forever duration: **`21.0s` (7 ticks × 3s)** — proven by `F7 Decay` (`2` casts = `14` ticks = `42.0s / 73.74s = 56.96%` exact uptime).
   - **`F46 Wild King` (`4` clips on `Valdrus Blackthorne` — lost ~15 DoT ticks!):** `01:32.48` (`16.40s`, clipped `4.6s`), `02:13.20` (`14.95s`, clipped `6.1s`), `02:22.76` (`9.56s`, clipped `11.4s`), and **`02:28.75` (`5.99s` — back-to-back Flame Shock instead of Earth Shock, clipping `15.0s` / 5 ticks!)**.
   - **`F41 Kathris 00:38.14`**: `5.40s` back-to-back Flame Shock on `Kathris` (clipped `15.6s` / 5 ticks!).
   - **`F44 Nythus 00:09.35`**: `6.77s` clip right in the opener (clipped `14.2s` / 5 ticks!).
   - **`F43 Council 00:15.64`** (`Elder Sendariel`, `12.27s`, clipped `8.7s`) and **`01:41.86`** (`Mave Whisperwind`, `8.78s`, clipped `12.2s`).
4. **Magma Totem (`10587`, `40s` Duration) Double-Casts & Dropouts:**
   - **Instant double-casts:** `F27 Tracker` at `01:41.67 -> 01:42.89` (**`1.22s` apart**) and `F37` Trash at `01:05.58 -> 01:06.58` (**`1.00s` apart**); also wasted `F46` last Magma at `03:37.7` with `2.42s` left in the fight and early `12.01s` refresh on `F1 Bandalar` (`00:27.53 -> 00:39.54`).
   - **Expired Magma windows (`>40s` gap = Fire Nova locked out):** `F9 Battalion` (**`72.25s`** tail — never re-dropped after `01:45.41` Reincarnation!), `F24 Ala'ro` (`57.83s`), `F27 Tracker` (`52.54s`), `F41 Kathris` (`52.26s`), `F43 Council` (`51.38s` while OOM), `F36 Gharalis` (`46.05s`).
5. **Why `F1 Bandalar` Dipped to 81 & `F43 Council` Dipped to 65:**
   - **`F1 Bandalar` (81 parse — `1,061.6` vs `#1` `Maze Maze` `1,611.5`):** Half the gap (`293.1 DPS`) came from AoE target coverage (`52` Fire Nova hits / `130` Magma hits = `350.7 DPS` vs Maze's `83` FN / `235` Magma = `643.8 DPS` on `Treant` waves); the other **`~257 DPS`** was pure personal execution & loadout: only **10 Stormstrikes (`5.2 CPM`, `+3.94s` drift)** vs Maze's 12 (`6.6 CPM`), **`3.68s` avg Maelstrom hold** leaving **6 LBs vs 9** (`-46.5 DPS`), **`66.9%` FS uptime** vs `88.4%` (`-26.4 DPS`), delayed `RF@00:09.81`, zero `Dragonbreath Chili`, `Major Frenzy Potion` (+80 AP) instead of `Major Spellblasting Potion` (+47 SP on heavy AoE), and lower `Windfury` crit luck (`12.5%` vs `53.8%`) + missing 4P T1 Elemental AP bonus.
   - **`F43 Council` (65 parse — `968.6` vs `#1` `Crosis Purger` `2,644.1`):** Be brutally honest about what was raid strat / patch vs personal:
     - **Raid strat & pre-nerf scaling (not Mass Totems' fault):** Our guild split Council bosses (`Mave 1.32M`, `Sendariel 521k`, `Starsong 125k`, `Baelin 164k`, `Treants 898k`), yielding `5.3` targets/Fire Nova (`148` hits, `252.9 DPS`) vs Crosis's stacked mega-cleave (`19.1` targets/FN = `648` hits, `993.1 DPS`; `2,035` Magma hits, `753.0 DPS`). Additionally, Crosis's older log benefited from **pre-nerf SP scaling** on `Dragonbreath Chili` (`499.8` avg = `252.1 DPS` vs Mass Totems' post-nerf `62.2` avg = `9.1 DPS`) and `Shadow Oil` (`373.3` avg = `18.1 DPS` vs post-nerf `61.6` avg = `3.4 DPS`).
     - **Mass Totems' OWN self-inflicted errors on F43 (`~180–230+` lost personal DPS):** (1) Delayed 1st `Restore Mana` (`01:44.47`) + `Dark Rune` (`01:43.90`), triggering a catastrophic **OOM collapse from `03:01.27` to `03:45.18`** (`10.37s`, `6.96s`, `9.06s` dead gaps; **zero Fire Novas for `49.62s` (`02:56.76–03:46.38`)** — losing ~8 multi-target Fire Novas = `~18,000+` dmg!), (2) Slow pull (`3.38s` first cast, `Totemic Call@00:08.24`, `Magma@00:09.68`, first `Fire Nova@00:13.16`), (3) Held `Rage of the Farseer` until `01:01.54`, pushing cast #2 to `04:01.53` with only `10.4s` left (**58% wasted**), (4) Low core CPM (`24` SS vs `31`, `28` FN vs `34`), (5) `2` Flame Shock clips, (6) `Shadow Oil` (`3.4 DPS`) over `+2% Crit`, and (7) `0` `Poison Cleansing Totem`.

### 2.3 Complete 25-Pull Trash Audit (`ALL_TRASH_COMBINED`: `1,172.42s` | `581.0 DPS` | `403` GCDs = `20.6 CPM`)

| Fight | Trash Pack | Dur | DPS (~Dmg) | Active % | GCDs | 1st Cast | Dead Gaps >2.5s | TC / MT / FN | Forensic Trash Callout |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **F3** | Steelbark Ancient | `54.41s` | `68.4` (`~3.7k`) | `20.74%` | `7` | **`41.02s`** | `44.15s` | `0/0/0` | **AFK for 75% of pull** — 0 totems, 0 Fire Nova |
| **F4** | Druid of the Claw | `115.94s` | `726.2` (`~84.2k`) | `84.72%` | `49` | `3.39s` | `58.28s` | `3/3/12` | Solid cleave + `Wrath` ES kick (`00:46`) |
| **F5** | Druid of the Claw | `25.70s` | `483.5` (`~12.4k`) | `45.33%` | `8` | **`11.36s`** | `18.69s` | `1/1/2` | Missed first 44% of pull |
| **F6** | Druid of the Claw | `71.42s` | `539.3` (`~38.5k`) | `59.38%` | `26` | **`16.50s`** | `39.64s` | `2/2/6` | `16.50s` late; cast 2x `Lesser Healing Wave` (`00:42–00:43`) |
| **F10** | Huntress | `3.21s` | `999.7` (`~3.2k`) | `41.82%` | `1` | `1.36s` | `0.00s` | `0/0/0` | 3.2s micro-pull |
| **F11** | Blackthorne Sentinel | `39.37s` | `403.4` (`~15.9k`) | `44.08%` | `12` | **`18.98s`** | `27.37s` | `0/2/2` | **`18.98s` late**; early `10.82s` Magma recast |
| **F12** | Druid of the Claw | `38.93s` | `817.8` (`~31.8k`) | `85.68%` | `17` | `2.10s` | `14.02s` | `2/1/5` | Good pace (`818 DPS`, `2.10s` arrival) |
| **F13** | Druid of the Claw | `56.79s` | `723.9` (`~41.1k`) | `72.06%` | `21` | **`11.42s`** | `32.68s` | `1/2/5` | `11.42s` late arrival; unspent MS proc at `00:52.60` (`4.2s` to end) |
| **F15** | Starsong/Sendariel trash | `11.65s` | **`0.0`** | `0%` | `0` | `11.65s` | `11.65s` | `0/0/0` | Zero participation on `11.65s` skirmish |
| **F16** | Starsong/Sendariel trash | `17.14s` | `435.6` (`~7.5k`) | `73.26%` | `8` | `3.54s` | `7.75s` | `0/1/1` | Decent short engagement |
| **F17** | Blackthorne Sentinel | `28.86s` | `846.4` (`~24.4k`) | `74.52%` | `14` | `4.41s` | `12.40s` | `0/1/3` | Good DPS + **2 `Renew` Purges** (`00:08`, `00:11`) |
| **F18** | Ancient Protector | `30.36s` | `196.0` (`~6.0k`) | `16.47%` | `6` | **`21.41s`** | `21.41s` | `1/1/1` | **`21.41s` late** (missed 71% of pull); 1 `Renew` Purge |
| **F19** | Elder Frostsaber | `83.84s` | `823.5` (`~69.0k`) | `67.97%` | `31` | **`8.88s`** | `49.28s` | `1/2/10` | Slow arrival (`8.88s`), strong 10-FN cleave once engaged |
| **F22** | Snow Giant | `159.36s` | `476.1` (`~75.9k`) | `61.44%` | `49` | `5.65s` | **`101.43s`** | `3/5/13` | **`32.42s` dead stall `01:53.48–02:25.90`**, let 5-stack `MS Ready!` expire unused! |
| **F23** | Stone Giant | `44.60s` | `915.8` (`~40.8k`) | `86.96%` | `20` | `5.62s` | `24.65s` | `1/1/6` | Best sustained trash pull (`916 DPS`) |
| **F25** | Blackthorne Ranger | `34.54s` | `825.5` (`~28.5k`) | `90.38%` | `17` | `3.12s` | `12.62s` | `0/1/4` | Sharp (`90.4%` active + 1 `Renew` Purge) |
| **F26** | Snow Giant | `16.66s` | `503.8` (`~8.4k`) | `42.04%` | `6` | `6.79s` | `9.30s` | `1/1/1` | Slow arrival (`6.79s`) on 16.7s pull |
| **F28** | Starsong/Sendariel trash | `111.89s` | `550.0` (`~61.5k`) | `77.88%` | `37` | `3.54s` | `76.76s` | `1/2/8` | `16.77s` gap (`00:46.96–01:03.72`) + `8.65s` + `8.08s` gaps |
| **F29** | Old Gloomlurker trash | `8.72s` | **`0.0`** | `0%` | `0` | `8.72s` | `8.72s` | `0/0/0` | Short 8.7s pull — 0 casts |
| **F33** | Underdusk Frenzy | `5.43s` | **`0.0`** | `0%` | `0` | `5.43s` | `5.43s` | `0/0/0` | Short 5.4s pull — 0 casts |
| **F35** | Underdusk Frenzy | `5.05s` | **`0.0`** | `0%` | `0` | `5.05s` | `5.05s` | `0/0/0` | Short 5.1s pull — 0 casts |
| **F37** | Ancient Protector | `95.65s` | `448.3` (`~42.9k`) | `50.28%` | `30` | **`20.96s`** | `63.22s` | `2/3/6` | **`20.96s` late**, `15.02s` & `11.45s` mid-gaps, **`1.00s` Magma double-cast (`01:05.58`)** |
| **F38** | Stone Giant | `26.19s` | `575.3` (`~15.1k`) | `77.16%` | `11` | `4.23s` | `13.35s` | `1/1/3` | Average short pack |
| **F39** | Druid of the Claw | `52.78s` | `782.2` (`~41.3k`) | `82.08%` | `21` | `6.00s` | `28.50s` | `1/2/6` | Solid cleave once engaged; `9.94s` gap at `00:20.81` |
| **F40** | Druid of the Claw | `33.93s` | `851.1` (`~28.9k`) | `71.47%` | `12` | `6.22s` | `24.32s` | `1/1/3` | Solid burst (`851 DPS`), late `6.22s` start |

**Trash Summary:** On just the **7 egregious late-arrival pulls (`F3, F5, F6, F11, F13, F18, F37`)**, Mass Totems surrendered **`141.65 seconds`** standing outside combat before pressing a single button. In a speedrun, your melee group ALSO loses `Windfury Totem` + `Strength of Earth` during every second you trail the tanks! Note also `0` `Totemic Recall` casts (and `Totemic Call [437009]` used `20` times across 25 pulls).

---

## Section 3: Spec-Specific Deep Forensic Audits & `#1` Forever Benchmark Diff

### 3.1 Talent Tree Comparison (`17/32/2`) vs `#1` Forever Enhancement Benchmarks

| Talent | Mass Totems (`17/32/2`) | #1 Bandalar `Maze Maze` (`18/31/2`) | #1 Council `Crosis Purger` (`17/34/0`) | #1 Wild King `Kübi Scott` (`17/31/3`) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Reverberation` | `3/5` (`5.4s` Shock) | `4/5` (`5.2s` Shock) | `3/5` | `3/5` | **Meta** (4/5 optional if shaving 1 pt from Imp SS) |
| `Ancestral Knowledge` | `3/5` | `5/5` | `3/5` | `3/5` | **Meta** (`5/5` helps mana pool + Mental Dexterity) |
| `Elemental Weapons` | `3/3` | `1/3` | `3/3` | `3/3` | **Correct** (stronger ST Windfury scaling) |
| `Improved Stormstrike` (`1223031`) | `2/2` | `1/2` | `2/2` | `1/2` | **Viable** (`2/2` aids mana sustain; `1/2` frees a point for `3/5 Tidal Focus` or `4/5 Reverb`) |
| `Tidal Focus` (`16179`) | `2/5` | `2/5` | `0/5` (`2/2 Imp GW`) | `3/5` | **Meta** (`3/5` cuts Shock/Totem mana cost on long fights like Council) |
| Core (`Concussion 5/5`, `Call of Flame 3/3`, `Elem Dev 3/3`, `Elem Focus 1/1`, `Trial by Fire 2/2`, `Mental Dex 3/3`, `Thundering 5/5`, `Shamanistic Focus 1/1`, `Flurry 5/5`, `Spirit Wpn 1/1`, `Mental Quick 2/2`, `SS 1/1`, `MW 5/5`, `Rage 1/1`) | All Maxed | All Maxed | All Maxed | All Maxed | **100% locked-in Forever Enh core** |

**Talent Verdict:** Your `17/32/2` tree is NOT holding you back — it matches the Zone 3002 `#1` skeleton point-for-point on every major multiplier. If you keep going OOM on 4-minute fights (`Council`), dropping `Improved Stormstrike` `2/2 -> 1/2` for `3/5 Tidal Focus` (like `#1` Wild King `Kübi Scott`) helps, though earlier Mana Pot/Rune timing solves 90% of that alone.

### 3.2 Gear, Enchants, Temp Oils, Set Bonuses & Exact-`sp=` Consumable Audit

1. **Weapon Enchant (`+65 Spell Power` vs `Crusader`) & Temp Oil (`Elemental Sharpening Stone +2% Crit` vs `Shadow Oil`) — BIGGEST GEAR LEAK:**
   - **F1–F30:** `Wyr'raendor, the Rotcleaver` (`ilvl 70`, `+30 AP vs Elementals`, triple proc vs Plants/Undead) enchanted with **`+65 Spell Power` + `Critical +2%` (Elemental Sharpening Stone)** -> produced your **two 99 parses (`F7`, `F30`)** and **`83.8%–88.8%` Flurry uptime**.
   - **F36–F46 Swap Disaster:** Starting on `F36 Gharalis` through `F46 Wild King`, you swapped off `Critical +2%` onto **`Shadow Oil` (`Shadow Bolt [350026]`)**. Because **Shadow Oil SP scaling was nerfed in Classic+ Forever**, it only hit for **`78.6` avg** across `48` total hits (`F36: 383 dmg / 4.3 DPS`, `F41: 428 dmg / 3.2 DPS`, `F43: 862 dmg / 3.4 DPS`, `F44: 687 dmg / 3.1 DPS`, `F46: 830 dmg / 3.8 DPS`). Meanwhile, sacrificing `+2% Melee Crit` dropped your `F46 Wild King` Flurry uptime to **`72.94%`** vs `Kübi Scott`'s **`85.05%`**! **Never put Shadow Oil on your weapon over Elemental Sharpening Stone.**
   - **`+65 Spell Power` vs `Crusader`:** Compare all three `#1` Enh Shamans: `Maze Maze` runs `+65 SP + Critical +2%` on pure AoE (`Bandalar`), while **both `Kübi Scott` (`#1 Wild King`, `Holy Strength [20007]` `50.98%` uptime) and `Crosis Purger` (`#1 Council`, `59.92%` uptime) run `Crusader`** (`+100 STR` = `+200 AP`!). On `F46 Wild King`, `Kübi Scott` out-damaged your physical kit **`641.0` vs `480.1 DPS` (`+160.9 DPS`)** AND still out-damaged your spell kit **`483.4` vs `432.6 DPS` (`+50.8 DPS`)** despite your `+65 SP` enchant! Keep `Crusader` on your primary ST weapon (e.g., `Abysswalker Greathammer` when you get it, or `Rotcleaver` for all-around ST) and save `+65 SP` strictly for an AoE-swap weapon if you carry two.
2. **Enchants & Unenchanted Slots (`F1 / F24 / F46`):**
   - **Unenchanted Slot:** `Shoulder` (`Shroud of the Nathrezim`, `id=18720`) has **NO enchant** (`Maze Maze` runs `+5 Nature Resistance [2486]`).
   - **Suboptimal Chest Enchant:** `Ogre Forged Hauberk` has **`Intellect +6 [857]`** instead of **`All Stats +4 [1891]`** (used by `Crosis` & `Kübi`; `+4 STR/+4 AGI/+4 INT/+4 STA` strictly beats `+6 INT` even with `Mental Dexterity`).
   - **Other slots cleanly enchanted:** Head/Legs `Attack Speed +1%`, Hands `Haste +1%`, Wrist `+16 SP` (`+9 STR` on Crusader builds), Feet `+7 AGI`, Back `+5 AGI`, Neck `+5 STR`.
3. **Set Bonus Gap — Missing 4-Piece `Five Thunders` (`The Furious Storm [27775]`):**
   - **ALL THREE `#1` Enh Shamans** wear **4-piece `The Five Thunders`** (`The Furious Storm [27775]` = `+65 Spell Power` for 10s on melee/spellcast, **`18.4%–26.2%` uptime**!) alongside **2P/4P `Spiritcaller` (T1)**. You have **2P `Spiritcaller`** (`T1 2P Haste [1300957]`, `100%` uptime — great!) but only **2P `Five Thunders`** (`Girdle` + `Fists`), wearing `Black Dragonscale Helm`, `Shroud of the Nathrezim`, and `Ogre Forged Hauberk` instead of completing 4P `Five Thunders` (or upgrading to 4P `Spiritcaller` for Bandalar/Elemental bosses).
4. **Trinket Swaps (`F1 -> F24 -> F46`) & `Blackhand's Breadth` Raid Overlap:**
   - **Misplaced `Wild God's Favor [278487]` (`+90 AP vs Beasts, +20 NR`):** You swapped out `Heart of Wyrmthalak` (`Flame Lash [27655]`, `13.2–17.3 DPS` on F1/F7/F9/F27/F30/F43/F44/F46) for `Wild God's Favor` on **`F14, F20, F24, F36, F41`** — equipping a **vs-Beasts trinket** on **`F20 Priestess of the Eclipse`** (Humanoid) and **`F41 Kathris the Haunted`** (Undead) for zero AP bonus! Meanwhile, `DMC: Maelstrom` is NOT worth chasing over `Blackhand's Breadth` + `Wyrmthalak` (on `#1` Council, `DMC: Maelstrom` only did `9.0 DPS` vs `Wyrmthalak`'s `13.2 DPS`).
   - **`Blackhand's Breadth [1318944]` (5m CD, 20s shared raid debuff) Blind Macro Grief:** You macroed `BB` at `0.00s` delta to `Rage of the Farseer` on every boss (`13/13`), overlapping other raidmates' pull BBs and burning huge raid-wide `+5% Crit` uptime:
     - `F7 Decay`: **4 raid casts = only `32.51s` uptime (`47.49s` overwritten!!)** — Mass `BB@6.63s`.
     - `F20 Priestess`: **2 casts = `25.36s` (`14.64s` overwritten)** — Mass `BB@5.67s`.
     - `F44 Nythus`: **4 casts = `65.08s` (`14.92s` overwritten)** — Mass `BB@5.83s`.
     - `F46 Wild King`: **3 casts = `50.82s` (`9.18s` overwritten)** — Mass `BB@6.61s`.
5. **Exact-`sp=` Consumables Audit:**
   - **Verified 100% uptime (11/13 alive bosses):** `Supreme Power [17628]`, `Elixir of Nature Power [1250972]`, `Fire Power [7844]`, `Greater Arcane Elixir [17539]`, `Elixir of the Mongoose [17538]`, `Winterfall Firewater [17038]`, `Greater Strength [11405]`, `Elixir of the Phalanx [1250920]`, `Well Fed [1249523]` + `Well Fed XP Boost [1243969]`.
   - **Gaps to close:** (a) Missing **`Dragonbreath Chili [15851]`** on **5/13 bosses (`F1, F7, F9, F24, F36`)** — stacks on top of `Well Fed` for free cleave DPS (`9.1 DPS` on Council, `3.5 DPS` on Wild King), (b) `Greater Strength [11405]` (`+25 STR`) vs **`Juju Power [16323]`** (`+30 STR`, used by `Maze` & `Kübi`), (c) **Zero `SAF-T Clever Dynamite [1269282]`** (`19.5 DPS` on `#1` Wild King), (d) **`Major Frenzy Potion [1251940]`** (`+80 AP`) used on `F1 Bandalar` instead of **`Major Spellblasting Potion [1251932]`** (`+47 SP`, used by `#1` Bandalar `Maze Maze` to amplify `Fire Nova` + `Magma` + `LB` + `Shocks`).

### 3.3 Side-by-Side `#1` Forever Benchmark Diffs (`F1 Bandalar`, `F43 Council`, `F46 Wild King`)

| Ability (`sp=`) | **F1 Bandalar**: Mass (`1,061.6`) vs `#1` Maze (`1,611.5`) | **F43 Council**: Mass (`968.6`) vs `#1` Crosis (`2,644.1`) | **F46 Wild King**: Mass (`946.4`) vs `#1` Kübi (`1,187.1`) |
| :--- | :---: | :---: | :---: |
| **Fire Nova** (`408428`) | `221.6` (`52h`) vs **`384.4`** (`83h`) | `252.9` (`148h`) vs **`993.1`** (`648h` stacked) | `78.1` (`33h`, `25c`) vs **`96.9`** (`33h`, `21c`) |
| **Magma Totem** (`10581`) | `129.1` (`130h`) vs **`259.4`** (`235h`) | `205.6` (`454h`) vs **`753.0`** (`2,035h` stacked) | `68.9` (`124h`) vs **`78.0`** (`106h`) |
| **Melee** (`1`) | `203.1` vs `206.2` | `121.5` (`408` avg) vs **`149.9`** (`502` avg) | `185.7` (`619` avg) vs **`240.3`** (`678` avg) |
| **Windfury Weapon** (`439440`) | `98.5` (`16h`) vs **`209.0`** (`26h`) | `71.7` (`36h`) vs **`123.9`** (`50h`) | `151.1` (`37h`) vs **`208.3`** (`34h`) |
| **Windfury Totem** (`10610`) | `49.3` (`9h`) vs **`96.1`** (`14h`) | `46.2` (`19h`) vs `54.1` (`21h`) | `72.3` (`20h`) vs **`103.6`** (`21h`) |
| **Lightning Bolt** (`15208`) | `92.1` (`6c`) vs **`138.6`** (`9c`) | `66.6` (`13c`) vs **`89.0`** (`15c`) | `117.4` (`13c`) vs `123.9` (`11c`) |
| **Earth Shock** (`10414`) | `121.2` (`15c`) vs `144.1` (`13c`) | `56.6` (`17c`) vs `58.6` (`16c`) | `105.6` (`24c`) vs **`121.0`** (`19c`) |
| **Stormstrike** (`17364`) | `56.7` (`10c`) vs **`70.2`** (`12c`) | `38.0` (`24c`) vs **`56.3`** (`31c`) | `71.0` (`24c`) vs **`88.8`** (`19c`) |
| **Flame Shock** (`10448`) | `48.4` (`66.9%`) vs **`74.8`** (`88.4%`) | `66.6` (`90.8%`) vs `68.0` (`89.6%`) | `62.6` (`78.6%`, 4 clips) vs `63.6` (`87.6%`) |
| **Procs / Bombs / Chili / Oil** | Rot `25.6`, Wyrm `13.2`, Chili `0` vs Wyrm `14.9` | Rot `15.9`, Wyrm `11.7`, Chili `9.1`, ShOil `3.4` vs Pre-nerf Chili `252.1`, ShOil `18.1`, Wyrm `13.2`, DMC `9.0` | Rot `10.7`, Wyrm `14.4`, ShOil `3.8`, Chili `3.5`, Dyn `0` vs **`SAF-T Dyn 19.5`**, `Light in Dark 18.5`, Wyrm `13.9`, Chili `4.6` |

### 3.4 Shaman Utility & Totem Forensics (Sole Raid Shaman)

- **`Earth Shock` Interrupts (`3` total vs `26` raid-wide):** Hit `F4` Trash `Wrath`, `F41` `Kathris` `Shriek [1269546]` (`00:08.35`), and `F43` `Mave` `Tranquility [1280634]` (`02:29.52`) — **only 1 of 11 Council `Tranquility` kicks** (and OOM during `03:13.02` and `03:34.87` Tranquilities!).
- **`Purge [8012]` (`6` dispels / `7` casts):** Good proactive trash work (`F17` x2 `Renew`, `F18` `Renew`, `F25` `Renew`) and `2` `Rejuvenation` Purges on `F43 Council` (`00:55.97`, `01:59.10`), but missed `F9` `Prismatic Aegis` and `F43` `Tiger's Fury` (`4` dispelled by others).
- **`Grounding Totem [8177]`:** **`0` casts all raid** (vs `#1` Wild King `Kübi Scott`'s `2` casts).
- **`Poison Cleansing Totem [8166]`:** **`0` casts all raid** despite **`23` `Mass Insect Swarm` poisons** on `F43 Council` (`#1` Council `Crosis Purger` cast `3`!) and `Slow Poison` on `F9`.
- **`Tremor Totem [8143]`:** Only **`1` cast all raid** (`F46 Wild King 02:18.51`). Skipping `Tremor Totem` on **`F36 Gharalis`** let `Kathris`'s `01:20.03 Piercing Wail [1287735]` fear you for `8.0s` (`01:18.75–01:29.45` `10.69s` dead gap!).
- **`Lightning Shield [10432]` Uptime:** Dropped to **`0.00%`** on `F20 Priestess`, **`32.51%`** on `F43 Council`, **`37.11%`** on `F9 Battalion`, **`62.66%`** on `F27`, and **`64.54%`** on `F30` — free `325–347` dmg procs whenever all rotational CDs are ticking.

### 3.5 Death Forensics (Both Deaths 100% Preventable)

1. **Death #1 — `F9 Time-Lost Battalion` (`01:42.03` | Killer: `Vaelorian` Melee `[1]`):**
   - `01:39.82`: Took `1,230` `Phasic Rend [1294938]` (`6,305 -> 5,075 HP`).
   - `01:40.79`: Cast `Fire Nova` -> **same millisecond (`01:40.79`)** `Vaelorian` swung Melee for **`2,824`** (`5,075 -> 2,251 HP`).
   - `01:40.90–01:41.26`: `Regrowth` (`342`) + `Vampiric Embrace` (`56`, `40`) lifted HP to `2,689`.
   - `01:42.03` (`+1.24s` later): `Vaelorian` swung Melee for **`2,689 (+279 overkill)` -> DEAD**.
   - **Post-Death Self-Sabotage (`01:45.41–02:29.28`):** Instant-Reincarnated at `01:45.41` (`+3.38s`), then spent **`32.2 seconds` (`01:49.70–02:21.92`) clicking 7 individual elixirs mid-combat** (`Greater Strength 01:49.70`, `Firewater 01:57.90`, `Phalanx 01:58.48`, `Fire Power 02:04.19`, `Nature Power 02:10.61`, `Mongoose 02:15.10`, `Greater Arcane 02:21.92`), generating `4.20s`, `4.18s`, `4.73s`, and `6.00s` dead gaps and **NEVER re-dropping `Magma Totem` or pressing `Fire Nova` for the final `48.5 seconds` of a multi-target boss!**
2. **Death #2 — `F44 Nythus the Dreambound` (`02:21.29` | Killer: `Crushing Brambles [1271000]` — ONLY `83` OVERKILL!):**
   - Rooted inside a `Crushing Bramble [id=139]` NPC at **`02:13.76`**, ticking **`1,203` every `1.50s`**:
     - `02:13.76` (`1,203` -> `4,913 HP`), `02:15.26` (`1,203` -> `3,648 HP`), `02:16.76` (`1,203` -> `2,352 HP`), `02:17.28` (`Orianna Heals` `Flash Heal` `1,304` -> `3,771 HP`), `02:18.26` (`1,203` -> `2,411 HP`), `02:19.77` (`1,203` -> `~1,208 HP`), **`02:21.27` (`1,120 + 83 overkill` -> DEAD)**.
   - **Smoking Gun in Cast Log:** While rooted and bleeding `800 DTPS` for `7.51s`, you cast `Fire Nova` (`02:15.48`), then kept tunneling **`Stormstrike -> Nythus` (`02:16.92`)** and **`Earth Shock -> Nythus` (`02:18.42`)** — **ZERO target swaps to your own `Crushing Bramble`** (only **1 cast** on any Bramble all fight vs `46` on Nythus!), **ZERO `Lesser Healing Wave`** (`1.45s` cast = `~985` heal, **11.8×** larger than the `83` overkill!), and **ZERO `Healthstone`** (`Restore Mana` had been popped early at `00:27.83`, locking out `Major Healing Potion` until `02:27.83`). Cost **`83.82s` dead floor time** and turned an ~85+ parse into a **29**.

---

## Section 4: Legitimate Data-Backed Strengths

1. **Legitimate Top-1% Single-Target Ceiling (`95–99` on 7 of 13 Bosses):** Posted back-to-back **99 parses** on `Old Gloomlurker` (`1,148.8 DPS`, `8.3%` raid share, `88.83%` Flurry, `74.9%` GCD eff) and `Ancient of Decay` (`1,008.7 DPS`, `9.0` FN CPM, `83.76%` Flurry), plus **98** `Gharalis`, **97** `Tracker` & `Kathris`, **96** `Sylvestris` & `Priestess`, and **95** `Wild King` (`98.88%` active).
2. **Full Raid-Ready Flask & Elixir Discipline:** Maintained **100.00% uptime** on `Supreme Power [17628]`, `Elixir of Nature Power [1250972]`, `Fire Power [7844]`, `Greater Arcane Elixir [17539]`, `Elixir of the Mongoose [17538]`, `Winterfall Firewater [17038]`, `Greater Strength [11405]`, `Elixir of the Phalanx [1250920]`, and stat `Well Fed [1249523]` across all 11 non-death bosses — zero raid-prep freeloading.
3. **100% Boss Maelstrom Conversion & Clean Instant Casting:** Converted **110 of 110** boss `Maelstrom Ready! [408501]` procs into `0.00–0.01s` instant `Lightning Bolt [15208]` casts (zero boss hardcast traps outside two cancelled LBs on `F9`), and **100% uptime** on `T1 2P Haste [1300957]`.
4. **Proactive Trash `Purge` & Key Boss Kicks:** Landed **6 valuable Purges** (`4` trash `Renew` buffs + `2` `Rejuvenation` buffs on `F43 Council`) and **3 clutch `Earth Shock` kicks** (`F4` `Wrath`, `F41` `Shriek` at `00:08.35`, `F43` `Tranquility` at `02:29.52`).

---

## Section 5: Brutally Honest Priority Action Plan (12 Ultra-Specific, Timestamp-Backed Fixes)

1. **Swap to Your Own `Crushing Bramble [id=139]` or Press `Lesser Healing Wave` on `F44 Nythus` (Survival / `+350–450 DPS` on F44):**
   - At `02:13.76`, you took **6 ticks (`7,218` dmg over `7.51s`)** and died by **83 overkill** at `02:21.29` while tunneling `Stormstrike` (`02:16.92`) and `Earth Shock` (`02:18.42`) into `Nythus`. Target-swap `Stormstrike + Earth Shock` onto your Bramble immediately (you only targeted Brambles `1` time all fight), and if you hit `<2,500 HP` without a heal landing, press `Lesser Healing Wave` (`1.45s`, `~985` heal) or a `Healthstone` to erase the `83.82s` floor time.
2. **Ditch `Shadow Oil` Immediately — Run `Elemental Sharpening Stone (+2% Crit)` 100% & Put `Crusader` on Your ST 2H (`+50–100+ DPS` on F36–F46):**
   - Post-nerf `Shadow Oil` (`Shadow Bolt [350026]`) delivered a pitiful **`3.1–4.3 DPS`** (`78.6` avg hit) across `F36–F46` while costing `+2% Melee Crit` and tanking `Flurry` from `88.8%` (`F30`) to `72.9%` (`F46`). Follow `#1` Wild King `Kübi Scott` (`Crusader` `51.0%` uptime + `Critical +2%`: **`+160.9` physical DPS** and **`+50.8` spell DPS** ahead of your `+65 SP + Shadow Oil` setup).
3. **Fix `F43 Council` Mana Pacing — Pop 1st `Restore Mana [17531]` + `Dark Rune [27869]` at `~00:50`, Not `01:44` (`+120–180 DPS` on Council):**
   - Waiting until `01:44.47` (`MP`) / `01:43.90` (`DR`) left you completely OOM from `03:01.27` to `03:44.60`, locking you out of **`Magma Totem` + `Fire Nova` for `49.62 seconds` (`02:56.76–03:46.38`)** and costing ~8 multi-target Fire Novas plus two `Tranquility` kicks. Popping both at `00:50` gives you a second full cycle at `02:50` right before the late burn.
4. **Fire Instant `Lightning Bolt [15208]` on the VERY NEXT GCD at 5-Stack `Maelstrom Ready! [408501]` (`+35–55 DPS` raid-wide):**
   - Cut your **`2.11s` boss average hold** (`3.68s` on `F1 Bandalar`, `3.23s` on `F7 Decay`; `48/110` procs delayed `>=1` GCD) down to `#1` `Kübi Scott`'s `<=1.5s`. Never cast 2–4 intervening GCDs like `F1 01:15.20` (`7.68s`, 4 GCDs), `F24 02:13.17` (`10.53s`), `F30 01:52.30` (`5.49s`), or `F44 01:43.51` (`5.26s`) — every wasted WF/SS swing while capped at 5 stacks deletes a future `~1.8k` Lightning Bolt.
5. **Pop `Rage of the Farseer [425336]` on Pull (3m CD) & Unmacro `Blackhand's Breadth [1318944]` (`+40–70 DPS` personal + `+5% Crit` raid uptime):**
   - Holding `Rage of the Farseer` until `02:26.92` on `F24 Ala'ro` (`3:44`) deleted an entire second 25s `+30%` Haste window; holding until `01:01.54` on `F43 Council` (`4:12`) wasted `14.6s` (`58%`) of cast #2; holding to `00:49–00:54` on `F9/F14/F36` lost opener sync. Separate `Blackhand's Breadth` from your `Rage` macro and assign a stagger slot (`+20s` / `+40s`) — your pull pops overlapped teammates for **`47.49s` wasted BB on F7 Decay**, `14.64s` on `F20`, `14.92s` on `F44`, and `9.18s` on `F46`.
6. **Eliminate `Stormstrike` (`8s` CD) & `Fire Nova` (`6s` CD) Drift (`+40–60 DPS`):**
   - Your median `Stormstrike` gap was **`9.47s`** (`+1.47s` drift every press; worst on `F1 Bandalar` `11.94s`/10 casts vs Maze's 12, `F14 Sylvestris` `13.11s`/11 casts, `F43 Council` `10.52s`/24 casts vs Crosis's 31). On `F1 Bandalar`, move your `Magma Totem` right onto stacked `Treants` (`52` FN / `130` Magma hits vs Maze's `83` / `235`) and stop refreshing `Magma` early (`F1 00:39.54` at `12.0s`) or double-tapping (`F27 01:41.67->01:42.89`, `F37 01:05.58->01:06.58`).
7. **Never Clip `Flame Shock [10448]` Before `21.0s` — Use `Earth Shock [10414]` Instead (`+15–25 DPS`):**
   - You clipped same-target `Flame Shock` **8 times** on bosses, including **4 times on `F46 Valdrus`** (`01:32.48`, `02:13.20`, `02:22.76`, and back-to-back **`02:28.75` at `5.99s`**), plus `F41 00:38.14` (`5.40s`) and `F44 00:09.35` (`6.77s`). Track the `21s` (7-tick) DoT and only recast at `<2s` remaining (while keeping uptime `>=85%`, fixing `F30 51.1%` and `F36 46.8%`).
8. **Fix `F9 Battalion` Aggro Discipline & Never Mid-Fight Re-Elixir After Reincarnation (`+100+ DPS` on F9):**
   - Watch threat on `Vaelorian` when pressing `Fire Nova` (`01:40.79` immediate `2,824` + `2,689` melee death). If you ever Reincarnate with `<45s` left (`01:45.41`), **do NOT spend 32 seconds clicking 7 elixirs (`01:49.70–02:21.92`)** — drop `Magma Totem` + `Windfury` immediately and spam `Fire Nova` (`0` casts in the last `48.5s`!).
9. **Arrive With Tanks on Trash & Stop `11–41s` Late Pulls (`+150–200 Trash DPS` + Raid Melee WF Uptime):**
   - Erase the **`141.65s` of late arrivals** across `F3` (`41.02s`), `F18` (`21.41s`), `F37` (`20.96s`), `F11` (`18.98s`), `F6` (`16.50s`), `F13` (`11.42s`), and `F5` (`11.36s`), plus the **`32.42s` dead stall** on `F22 Snow Giant` (`01:53.48–02:25.90`) where a 5-stack `Maelstrom Ready!` expired unused. Pre-position behind the tank, open with `Totemic Call -> Magma -> Fire Nova`, and pre-drop totems before every boss pull (fixing `F30`'s 4-GCD `00:07.57–00:10.57` manual drop and `F43`'s `00:08.24` delayed `Totemic Call`).
10. **Deploy Full Shaman Utility (`Poison Cleansing`, `Tremor`, `Grounding`, Kicks & `Lightning Shield`):**
    - Drop **`Poison Cleansing Totem [8166]`** on `F43 Council` (`23` `Mass Insect Swarm` dispelled; `0` casts vs `#1` Crosis's `3`).
    - Pre-drop **`Tremor Totem [8143]`** before `F36 Gharalis`'s `01:20.03 Piercing Wail` (saved `0` seconds -> ate `8s` fear / `10.69s` gap).
    - Weave **`Grounding Totem [8177]`** (`0` all raid vs `#1` Wild King's `2`) and refresh **`Lightning Shield [10432]`** during natural CD gaps (`0.0%` on `F20`, `32.5%` on `F43`, `62.7%` on `F27`).
    - Track `Freezing Trap [1294444]` positioning on `F27 Tracker` (ate `5` traps including `01:06.00`, causing a `7.58s` freeze).
11. **Fix Gear Enchants, Trinket Swaps & Chase 4-Piece `Five Thunders` (`+30–45 DPS`):**
    - Enchant **`Shoulder`** (`Shroud of the Nathrezim` currently empty -> `+5 Nature Resistance`).
    - Replace **`Chest` `Intellect +6`** with **`All Stats +4`**.
    - Stop equipping **`Wild God's Favor [278487]`** (`+90 AP vs Beasts`) on non-Beast bosses (`F20 Priestess`, `F41 Kathris`) — keep `Heart of Wyrmthalak` (`13–17 DPS`) equipped on all non-Beasts and only swap `Wild God's Favor` onto verified Beast encounters.
    - Complete **4-piece `The Five Thunders`** (`The Furious Storm [27775]`, `+65 SP` proc `18–26%` uptime — worn by all 3 `#1` benchmarks) alongside your `2P Spiritcaller` (`T1 2P Haste`).
12. **Close the Last Consumable/Engineering Micro-Edges (`+25–40 DPS`):**
    - Keep **`Dragonbreath Chili [15851]`** active on **all 13 bosses** (missed `F1, F7, F9, F24, F36` — stacks on top of `Well Fed`!).
    - Upgrade `Greater Strength [11405]` (`+25 STR`) to **`Juju Power [16323]`** (`+30 STR`).
    - Swap `Major Frenzy Potion [1251940]` to **`Major Spellblasting Potion [1251932]`** (`+47 SP`) on heavy AoE cleave (`F1 Bandalar`, `F43 Council` if mana permits), and carry **`SAF-T Clever Dynamite [1269282]`** (`19.5 DPS` on `#1` Wild King `Kübi Scott`).