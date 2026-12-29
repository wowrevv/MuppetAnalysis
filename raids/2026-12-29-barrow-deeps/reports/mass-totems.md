# Mass Totems — Enhancement Shaman Deep-Dive Raid Review
**Report:** `GDajkbXBRAv4wfgd` — *The Barrow Deeps (Zone 3003, 10-Man)* | **Server:** Classic+ Forever (`forever.warcraftlogs.com`)
**Player:** **Mass Totems** (Source ID `12`, Pet ID `19` `Magma Totem IV`) | **Spec:** Enhancement (`17 / 32 / 2`) | **Item Level:** `63`–`64`
**Raid Clear:** `8/9` Bosses (`0` boss wipes; `Umbrinoth` not attempted) | `22:42` Boss Combat (`1,362.5s`) + `29:13` Trash Combat (`1,753.0s`, 34 pulls)

---

## 1. Executive Scorecard: All 8 Bosses, Trash & CPM vs. Zone 3003 Rank #1 Enhancement Shamans

### A. Per-Boss & Full-Raid Performance Scorecard

| Fight / Encounter | Kill Time | Parse % | Mass Totems DPS | Total Damage | Raid DPS Rank | Active % | Trinket #2 Equipped | Zone 3003 #1 Enh Shaman (Kill Time) | #1 Enh DPS | Gap vs. #1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| **F4 Well of Sorrow** | `2:07.7` | **99** | **1,285.4** | `164,200` | **#1 / 10** | `99%+` | `Blackhand's Breadth` | Kaname Chidorie (`1:49.3`) | `1,589.8` | `-19.1%` |
| **F10 Khalith the Dreadspinner** | `3:46.0` | **35** | **463.0** | `104,620` | `#5 / 10` | `76.64%` *(died 2:56.81)* | `Blackhand's Breadth` | Mr Cranka (`1:55.8`) | `1,234.0` | `-62.5%` |
| **F18 Amethrax** | `2:11.4` | **99** | **925.7** | `121,678` | **#1 / 10** | `99%+` | `Blackhand's Breadth` | Bricked Amex (`2:01.0`) | `1,071.4` | `-13.6%` |
| **F21 Elder Tangleclaw** | `2:28.2` | **94** | **872.5** | `129,293` | `#2 / 10` | `95%+` | `Blackhand's Breadth` | Kluri Fix (`1:28.4`) | `1,699.9` | `-48.7%` |
| **F26 Chillhowl** | `2:43.6` | **30** | **453.1** | `74,132` | `#5 / 10` | `92.77%` | `DMC: Maelstrom` | Baldbo Hairyhands (`1:12.6`) | `1,183.1` | `-61.7%` |
| **F34 Del'lynar Songwood** | `2:39.5` | **93** | **575.3** | `91,751` | `#4 / 10` | `97.93%` | `DMC: Maelstrom` | Kaname Chidorie (`1:47.9`) | `893.6` | `-35.6%` |
| **F37 Torment of the Sayaad** | `2:13.9` | **91** | **607.6** | `81,324` | `#5 / 10` | `95%+` *(2x MC)* | `Blackhand's Breadth` | 우직한 그대 (`1:28.6`) | `1,180.8` | `-48.5%` |
| **F41 Sonya Darkhallow** | `4:32.2` | **67** | **516.4** | `140,563` | `#5 / 10` | `88.44%` | `DMC: Maelstrom` | Saluri Sael (`4:42.1`) | `812.6` | `-36.5%` |
| **ALL BOSSES COMBINED** | `22:42.5` | **76** | **666.1** | `907,561` | **#3 / 10** (`15.00%`) | `91.11%` | Swapped 3x | *8-Boss #1 Composite (`16:25.7`)* | *`1,148.5` wtd* | `-42.0%` |
| **ALL TRASH COMBINED (34 pulls)** | `29:13.0` | — | **544.9** | `954,542` | **#4 / 10** (`13.60%`) | **`61.95%`** | `DMC: Maelstrom` | *Raid Leader: Syntak Arrow* | *`652.6` (`84.2%` act)* | `-16.5%` |
| **FULL RAID TOTAL (Boss + Trash)** | `51:55.5` | — | **597.6** | **`1,862,103`** | **#3 / 10** | `74.73%` | — | — | — | — |

---

### B. Rotational CPM & Cooldown Efficiency vs. Zone 3003 Rank #1 Enhancement Parses

*Cooldown baselines verified from `17/32/2` talents (`Reverberation 3/5` = **5.40s Shock CD** [max `11.11 CPM`]; `Trial by Fire 2/2` = **21.0s Flame Shock** [7 ticks × 3.0s]; `Improved Stormstrike 2/2` = **8.00s Stormstrike CD** [max `7.50 CPM`]; `Fire Nova [sp=408345]` = **6.00s CD** [max `10.00 CPM`]; `Magma Totem IV [sp=10587]` = **40.0s duration** [20 ticks × 2.0s]; `Rage of the Farseer [sp=425336]` = **25.0s buff / 180.0s CD**).*

| Ability / Metric | Well (F4) Mass / #1 | Khalith (F10) Mass / #1 | Amethrax (F18) Mass / #1 | Tangleclaw (F21) Mass / #1 | Chillhowl (F26) Mass / #1 | Del'lynar (F34) Mass / #1 | Torment (F37) Mass / #1 | Sonya (F41) Mass / #1 | **All Bosses Avg CPM (Mass vs. #1s)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Earth Shock CPM** *(casts)* | `8.0` *(17)* / `8.2` *(15)* | `2.1` *(8)* / `6.2` *(12)* | `6.4` *(14)* / `7.9` *(16)* | `5.7` *(14)* / `8.1` *(12)* | `5.1` *(14)* / `5.8` *(7)* | `3.4` *(9)* / `5.0` *(9)* | `5.4` *(12)* / `6.1` *(9)* | `4.0` *(18)* / `5.5` *(26)* | **`4.67` vs. `6.45` (`-27.6%`)** |
| **Flame Shock CPM** *(casts)* | `1.4` *(3)* / `1.6` *(3)* | `1.9` *(7)* / `3.6` *(7)* | `2.3` *(5)* / `2.5` *(5)* | `1.6` *(4)* / `0.7` *(1)* | `2.6` *(7)* / `2.5` *(3)* | `2.6` *(7)* / `2.2` *(4)* | `2.2` *(5)* / `2.0` *(3)* | `2.6` *(12)* / `2.8` *(13)* | **`2.20` vs. `2.37` (`-7.2%`)** |
| **Total Shock CPM** *(5.4s CD)* | **`9.4`** / `9.8` | `4.0` / `9.8` | `8.7` / **`10.4`** | `7.3` / `8.8` | `7.7` / `8.3` | `6.0` / `7.2` | `7.6` / `8.1` | `6.6` / `8.3` | **`6.87` vs. `8.82` (`-22.1%`)** |
| **Flame Shock Uptime %** | `48.8%` / `57.6%` | `51.6%` / `82.7%` | `79.0%` / `86.8%` | `55.7%` / `23.7%` | `70.0%` / `68.0%` | `83.5%` / `77.9%` | `71.1%` / `71.1%` | `71.7%` / `83.8%` | **`67.4%` vs. `73.4%`** |
| **Stormstrike CPM** *(8.0s CD)* | `6.1` *(13)* / `7.7` *(14)* | `2.9` *(11)* / `6.7` *(13)* | `5.5` *(12)* / `6.9` *(14)* | `5.3` *(13)* / `7.5` *(11)* | `4.0` *(11)* / `7.4` *(9)* | `4.9` *(13)* / `6.1` *(11)* | `5.4` *(12)* / `7.4` *(11)* | `4.6` *(21)* / `6.4` *(30)* | **`4.67` vs. `6.88` (`-32.1%`)** |
| **Fire Nova CPM** *(6.0s CD)* | **`9.4`** *(20)* / `8.8` *(16)* | `3.7` *(14)* / `8.8` *(17)* | `7.3` *(16)* / `7.9` *(16)* | `6.9` *(17)* / `8.1` *(12)* | `5.1` *(14)* / `6.6` *(8)* | `4.5` *(12)* / `4.4` *(8)* | `7.2` *(16)* / `8.1` *(12)* | `5.3` *(24)* / `6.0` *(28)* | **`5.86` vs. `7.12` (`-17.7%`)** |
| **Magma Totem Casts** *(hits/cast)* | `4` *(19.8)* / `3` *(19.7)* | `5` *(22.2)* / `4` *(23.0)* | `3` *(17.0)* / `2` *(25.5)* | `5` *(29.0)* / `5` *(48.0)* | `4` *(15.2)* / `2` *(15.5)* | `5` *(8.4)* / `3` *(8.0)* | `3` *(20.0)* / `2` *(41.0)* | `8` *(10.0)* / `1` *(+10 Sear)* | **`37` casts (`17.0` hits/cast)** |
| **Maelstrom Procs -> LB Casts** | `11->10` / `12->12` | `8->8` / `9->9` | `9->9` / `9->9` | `9->9` / `6->6` | `4->4` / `5->5` | `8->9*` / `5->5` | `6->5` / `7->7` | `11->11` / `17->17` | **`66->65` (`2.86` vs. `4.26` CPM)** |
| **Rage of the Farseer** *(used/avail)* | `1/1` / `1/1` | **`1/2`** / `1/1` | `1/1` / `1/1` | `1/1` / `1/1` | `1/1` / `1/1` | `1/1` / `1/1` | `1/1` / `1/1` | `2/2` / `2/2` | **`9 / 10` boss (`0` on trash)** |
| **Flurry Uptime %** | `72.7%` / `77.3%` | `36.6%` / `77.1%` | `88.9%` / `90.5%` | `68.8%` / `73.6%` | `60.7%` / `84.2%` | `52.5%` / `86.3%` | `58.3%` / `84.2%` | `50.4%` / `77.2%` | **`58.2%` vs. `80.5%`** |
| **Elem. Devastation Uptime %** | `36.8%` / `60.3%` | `10.8%` / `44.1%` | `27.0%` / `48.7%` | `20.3%` / `69.7%` | `31.4%` / `56.3%` | `6.3%` / `47.7%` | `35.6%` / `52.8%` | `14.7%` / `41.0%` | **`21.0%` vs. `49.9%`** |

*\*On F34 Del'lynar, Mass Totems spent all `8` `Maelstrom Ready!` procs on instant `Lightning Bolt`s plus hard-cast `1` ranged `Lightning Bolt` (`2:01.60 -> 2:04.03`) while returning from `Inexorable Advance`.*

---

## 2. What Mass Totems Does Brilliantly

1. **Legitimate Rank-#1-Caliber Ceiling (Two 99 Parses, #1 Raid DPS Twice — Even While Stripped of Melee Party Buffs!):**
   - **F4 Well of Sorrow (`1,285.4 DPS`, 99th percentile, #1 in raid by +104.7 DPS):** Fired **20 `Fire Nova`s (`9.4 CPM` — higher than Rank #1 Kaname Chidorie's `8.8 CPM`!)** where 18 of 19 cooldown intervals were between `5.99s` and `6.42s`, alongside **20 Shocks (`9.4 CPM`: 17 Earth, 3 Flame)** and **37 `Windfury Weapon` + 20 `Windfury Totem` extra attacks (`441.1 DPS` from Windfury procs alone)**. He hit a 99 without `Trueshot Aura` (`0%`) or `Leader of the Pack` (`0%`).
   - **F18 Amethrax (`925.7 DPS`, 99th percentile, #1 in raid by +50.2 DPS):** Even more impressive — after the F10 Khalith mana crunch, Mass Totems was moved out of the melee party into the healer/caster group for `Mana Spring Totem`, giving him **`0% Battle Shout`, `0% Trueshot Aura`, `0% Retribution Aura`, and `0% Devotion Aura`** for the entire Amethrax kill! Despite missing ~300+ Attack Power worth of party auras, he maintained **88.93% `Flurry` uptime**, **95.82% `Improved Stormstrike` (`sp=1238931`) uptime**, **84.38% `Lightning Shield` uptime**, and `100%` `Maelstrom Ready!` conversion (`9/9`) to post a **99 parse** anyway.
   - Across the 5 cleanly executed fights (`Well 99`, `Amethrax 99`, `Tangleclaw 94`, `Del'lynar 93`, `Torment 91`), he averaged a **95.2 percentile** despite running in a 2-tank/6-DPS comp whose slower kill times naturally depress burst-window DPS vs. 1-tank/7-DPS speed clears.

2. **Clean Cooldown-Stacking Discipline & Smart Encounter Prep:**
   - Has `Blackhand's Breadth` (`sp=1318944`) macroed to `Rage of the Farseer` (`sp=425336`) (`1:33.12` on F4, `0:09.86` on F10, `0:42.00` on F18, `0:12.29` on F21, `0:39.53` on F37) and paired `Major Frenzy Potion` (`sp=1251940`) within `0.49s–1.16s` on F4, F10, and F21.
   - Pre-popped **`Potion of Demon Slaying` (`sp=11406`, 100% uptime)** specifically for **F37 Torment of the Sayaad** (just like Rank #1 `우직한 그대`) and maintained **100% uptime** on `Flask of Supreme Power`, `Greater Arcane Elixir`, `Elixir of Nature Power`, `Elixir of the Mongoose`, `Winterfall Firewater`, and `Greater Strength` across every alive second of all 8 bosses.
   - Zero spell downranking anywhere in the log — every rotational spell (`Lightning Bolt [15208]`, `Earth Shock [10414]`, `Flame Shock [10448]`, `Fire Nova [408345]`, `Magma Totem [10587]`) matches the exact max-rank spell IDs of the Zone 3003 #1 parses.

3. **Clutch Raid Utility (Khalith Poison Cleansing, Tangleclaw Totem Stomping, Trash Purges & AoE Dominance):**
   - **F10 Khalith Poison Cleansing:** Before being locked in `Coiled Gallows` at `2:30.78`, Mass Totems manually dropped **5 `Poison Cleansing Totem`s** within **`1.84s–3.59s`** of every single `Ruinous Blight` cast by Broodweaver Arrax (`0:20.28 -> 0:22.12`, `0:45.79 -> 0:48.38`, `1:11.36 -> 1:14.95`, `1:39.35 -> 1:41.52`, `2:04.91 -> 2:07.02`), plus 3 manual `Mana Spring Totem` recoveries `1.00s` later. **Zero raid deaths occurred while Mass Totems was free to drop `Poison Cleansing Totem`.**
   - **F21 Elder Tangleclaw Mechanics:** Immediately swapped `Lightning Bolt`, `Earth Shock`, and `Stormstrike` onto `Water Totem`, `Earth Totem`, `Wind Totem`, and `Fire Totem` (`31,945` add/totem single-target damage + `30,193` `Fire Nova`/`Magma` cleave onto `Raging Rumbler`s) while still parsing **94**.
   - **Trash AoE Fire Engine:** Across 34 trash pulls (`954,542` dmg), **`Fire Nova` (`165,739` dmg, `17.36%`, 334 hits) + `Magma Totem` (`122,451` dmg, `12.83%`, 1,043 hits)** generated **`288,190` damage (`30.19%` of his trash output)**, propelling him to **#1 raid DPS on 4 major trash pulls** (`F19 Blackmaw Warrior` `751.8 DPS`, `F27 Vor'danaar Huntress` `678.7 DPS`, `F28 Vor'danaar Jailer` `863.6 DPS`, `F35 Oghma` `764.9 DPS`), while going **7-for-8 on `Purge`** (`Bloodlust` on `Legashi Spiritcaller`, 6x `Renew` on `Vor'danaar Priestess`/`Jailer`) and landing **3 `Earth Shock` interrupts** (`Blackmaw Shaman` `Healing Wave`, `Deepscar Seer` `Regrowth`, `Hungering Felhound` `Plague Mind`).

---

## 3. Ten Ultra-Specific, Numbers-Backed Coaching Tips to Reach Rank #1

### Tip 1: The "Missing Shaman Totem Buffs" Mystery Solved — Forever Logging Truth vs. Four Real Boss Totem Gaps
Phase 1 flagged that **zero** Shaman totem buff auras (`Windfury`, `Strength of Earth`, `Grace of Air`, `Mana Spring`) appeared in `[BUFFS]` all raid. Here is the exact forensic truth from cast IDs, party proc events, and all 8 Rank #1 logs:
- **How Forever Logs Totems (You DID Drop Full Totem Sets):**
  1. Across **all 8 Rank #1 Enhancement Shaman logs in Zone 3003**, **`0 out of 8`** show `Strength of Earth`, `Grace of Air`, `Mana Spring`, or `Windfury` in WCL's `[BUFFS]` table — even `#1 Sonya Saluri Sael`, who explicitly cast `Grace of Air Totem [sp=10627]` individually. Forever's combat-log engine does not emit `SPELL_AURA_APPLIED` buff-table events for ground totem pulses.
  2. You deployed your 4-totem loadout using Forever's custom 1-GCD multi-totem spell **`Totemic Call [sp=437009]` `48 times`** (`16` on bosses, `32` on trash — distinct from `Totemic Recall [sp=36936]`, which you cast `3` times on trash to destroy totems for mana), then overrode the Fire slot `1.45s–2.0s` later with `Magma Totem [sp=10587]` (`74` casts: `37` boss, `37` trash), plus `13` individual `Windfury Totem [sp=10614]`, `13` `Strength of Earth [sp=10442]`, and `15` `Mana Spring [sp=10497]` casts.
  3. **Double-Windfury & Party Proof:** On Forever, personal `Windfury Weapon [sp=439440]` (`375` hits across the raid) and air-totem `Windfury Totem [sp=10610]` (`148` personal hits for `98,036` damage; `Min=547 Max=669` normal / `1,054–1,278` crit on F4 proving your own 2H `Rotcleaver` swings!) **stack on the Shaman himself** while also buffing party members (whose procs log under their own names — proven directly on **F37 Torment** during `Primal Attraction` Mind Control, where `Vro Vro` hit you twice with `Windfury Totem [sp=10610]` for `1,463` dmg and `Mega Pìnt` hit you once with `Windfury Totem [sp=10610]` for `265` dmg!).
- **HOWEVER — Fix These 4 Real Totem Placement & Party-Assignment Mistakes:**
  1. **Never Let Raid Lead Move You Out of the Melee Party (`F18 Amethrax` & `F21 Tangleclaw`):** Moving you out of the melee group on F18 & F21 (`0% Battle Shout`, `0% Trueshot`, `0% Ret Aura` on you) stripped `Vro Vro`, `Mega Pìnt`, `Claude Pal`, and `Dingyy Il` of `Windfury Totem` + `Strength of Earth Totem` while costing you ~300+ AP! Keep Mass Totems permanently locked in the melee 5-man (`Mass Totems` + `Vro Vro` + `Mega Pìnt` + `Claude Pal` + `Syntak Arrow` or `Dingyy Il`).
  2. **Late Opening `Totemic Call` on Sonya, Amethrax & Del'lynar:** You forgot to press `Totemic Call` on pull on **F41 Sonya** (first cast at **`1:07.81`** — all of Phase 1 fought without fresh totems!), **F18 Amethrax** (first cast at **`0:40.37`**), and **F34 Del'lynar** (first cast at **`0:40.85`**, and never re-dropped after Del'lynar moved twice during `Inexorable Advance`, yielding only `7` `Windfury Totem` hits all fight).
  3. **F10 Khalith Out-of-Range & Expired Air/Earth Totems (`Only 4 WF Totem Hits in 2:56!`):** You cast `Totemic Call` once at `0:03.96` on `Broodweaver Arrax`. All `4` of your `Windfury Totem` hits (`2,122` dmg) landed on `Arrax` — **`0` hits landed on `Khalith` or `Coiled Gallows`**, and your Air/Earth totems expired completely at `2:03.96` while you manually dropped `Poison Cleansing` + `Mana Spring`. Whenever you swap from `Arrax` to `Khalith` (or past `2:00`), press `Totemic Call` (1 GCD) instead of manual `Mana Spring` (1 GCD) so Air + Earth + Water all relocate together!
  4. **2-Minute Expiration Tail on `F21 Tangleclaw`:** Single `Totemic Call` at `0:03.70` expired at `2:03.70`, leaving the final `24.5s` burn uncovered.

---

### Tip 2: Mid-Raid Trinket Swap Verdict — Keep `Blackhand's Breadth` Over `Darkmoon Card: Maelstrom` (and Coordinate the 20s Raid Debuff!)
You actually swapped Trinket #2 **three times** across the raid (`Blackhand's Breadth` on `F4, F10, F18, F21` -> `Darkmoon Card: Maelstrom` on `F26, F34` -> back to `Blackhand's Breadth` on `F37` -> back to `Darkmoon Card: Maelstrom` on `F41`, plus `DMC: Maelstrom` on trash). The log math is decisive — **`Darkmoon Card: Maelstrom` was a massive DPS loss on the exact three bosses you wore it:**

| Metric | `Blackhand's Breadth` Bosses (`F4, F10, F18, F21, F37` — `718.0s` alive) | `DMC: Maelstrom` Bosses (`F26, F34, F41` — `595.3s` alive) | Delta (`DMC` vs. `BHB`) |
| :--- | :---: | :---: | :---: |
| **White Melee Crit %** | **`28.11%`** (`61 / 217`) | **`20.34%`** (`24 / 118`) | **`-7.77%` crit** |
| **All Physical Crit %** *(Melee + SS + WF)* | **`28.22%`** (`127 / 450`) | **`22.46%`** (`53 / 236`) | **`-5.76%` crit** |
| **Flurry Uptime %** *(while alive)* | **`65.79%`** (`472.4s / 718.0s`) | **`53.82%`** (`320.4s / 595.3s`) | **`-11.97%` uptime** |
| **Elemental Devastation Uptime %** *(alive)* | **`25.68%`** (`184.4s / 718.0s`) | **`17.03%`** (`101.4s / 595.3s`) | **`-8.65%` uptime** |
| **`Lightning Strike [sp=23687]` Output** | — *(20s on-use enemy debuff `sp=1318944`)* | **`2,969` total dmg** (`10` procs = **`4.99 DPS`**) | `+3.6 / +7.9 / +4.2 DPS` |

- **Why `DMC: Maelstrom` flopped (`4.99 DPS` on bosses, `3.6 DPS` across 29:13 of trash):** `DMC: Maelstrom` procced at only `4.24%` per physical hit (`10 / 236`) and `0%` crit on Chillhowl and Sonya. Because Chillhowl, Del'lynar, and Sonya have heavy movement/intermissions, your physical hit rate dropped by **37%** (`23.8` physical hits/min vs. `37.6` hits/min on BHB fights), starving `DMC: Maelstrom` to `2` procs on Chillhowl (`584` dmg), `4` on Del'lynar (`1,255` dmg), and `4` on Sonya (`1,130` dmg — `0.80%` of your damage).
- **Leaderboard Proof & Raid Debuff Coordination:** Out of 40 Top-5 Enhancement parses in Zone 3003, **`36/40` run `Heart of Wyrmthalak`** (`Flame Lash [sp=27655]` dealt `18.6–22.4 DPS` for you — **4x `DMC: Maelstrom`!**) and **`25/40` (including `6 of 8` Rank #1s and `#1 Sonya Saluri Sael`) run `Blackhand's Breadth`** vs. only `9/40` `DMC: Maelstrom`. Notice that Forever's on-use `Blackhand's Breadth [sp=1318944]` applies a **20.0s shared enemy debuff** that overwrites if multiple raiders press it together (`4` casts on F4 yielded `54.6s` instead of `80.0s`). On **F41 Sonya (`272.2s`)**, after both you and `Mega Pìnt` unequipped BHB, raid BHB debuff uptime collapsed to **`40.0s` (`14.70%`)**! Keep `Blackhand's Breadth` equipped permanently and assign a 20s stagger order (`Vro Vro` `0:05` -> `Syntak` `0:25` -> `Mass Totems` `0:45`, then repeat at `3:05+` on Sonya).

---

### Tip 3: Sonya Darkhallow (`516.4 DPS`, Parse 67) Forensics — Stop Hitting 99%-DR Sonya During `Avatar` (26-Dmg LB Crit!), Fix Phase-4 `Flame Shock` Spam, & Adopt `#1 Saluri Sael`'s `Searing Totem` Mana Tech
Your F41 Sonya log contains three hidden, surgical leaks that cost over **+140 DPS**:
1. **4.5-Second Delayed Target Swap & Mid-Phase Casts Into Sonya's ~99% DR Shield (`3:16.59 – 4:04.7`):**
   - At **`3:16.59`**, Sonya spawned `Avatar of Vengeance` and gained ~99% damage reduction. You stayed on `Sonya Darkhallow` for `4.5s`, firing **`3:18.96 Stormstrike->Sonya` (`5 damage`)** and **`3:20.46 Maelstrom Lightning Bolt->Sonya` (which CRIT for `26 damage` instead of `~2,400`!)**.
   - Worse, at **`3:42.25`** (mid-Avatar phase!) you swapped back to cast **`Flame Shock->Sonya Darkhallow` (`4` initial damage, `1–2` damage ticks)** while your `Magma Totem` also wasted ticks hitting Sonya for `1 damage` (`89.75%` of your Magma damage went into Sonya, only `935` dmg into Avatar!). Instant target-swapping at `3:16.6` and keeping Magma/shocks 100% on `Avatar of Vengeance` saves `~5,000+` wasted damage immediately.
2. **Phase-4 `Flame Shock` Over-Refreshing & Idle Shock CDs (`30` Shocks vs. `36` Available; `#1` Cast `39`):**
   - Subtracting Sonya's three `Deepening Shadows` intermissions (`0:39.54–1:05.91` [`26.37s`], `1:43.99–2:09.13` [`25.14s`], `2:49.23–3:15.90` [`26.67s`] = `78.18s`), you had **`194.0s` of active combat** (`35.9` Shock CDs at `5.4s`), yet cast only `30` Shocks (`18` ES + `12` FS) vs. `#1 Saluri Sael`'s **`39` Shocks (`26` ES + `13` FS)**.
   - Between **`3:15.90` and `4:07.41` (`51.5s`)**, you cast **5 `Flame Shock`s and only 1 `Earth Shock` (`3:33.25`)**, including refreshing `Flame Shock->Avatar of Vengeance` at `3:50.70` and **re-casting `Flame Shock->Avatar` just `7.85s` later at `3:58.55`** (clipping `13.15s` / 4+ ticks of a `21.0s` DoT!) while leaving `8.45s–9.68s` gaps between shocks. Every unnecessary `Flame Shock` + missed Shock CD costs an `Earth Shock` (`956` avg hit).
3. **`#1 Saluri Sael`'s `Searing Totem` Mana Tech (Eliminates Both `Restore Mana` Potions!) + Progress's `Grounding Totem` Tech:**
   - You cast **`Magma Totem` `8 times`** on single-target Sonya (`~6,400` mana!) and averaged only **`10.0` hits/cast** (50% wasted ticks from Sonya's `5` `Blink`s + intermissions), forcing you to burn **both potion cooldowns on `Restore Mana` (`1:11.45` and `4:12.68`)** alongside `2` `Dark Rune`s (`1:37.38`, `4:01.10`).
   - `#1 Saluri Sael` (`812.6 DPS` over `4:42`) cast **`Searing Totem [sp=10438]` `10 times`** (`4,410` dmg at **~1/4th the mana cost**, saving `~4,000+` mana!) and `Magma Totem` only once, because **`Fire Nova [sp=408345]` (`28` casts, `15,132` dmg) pulses off `Searing Totem` identically to `Magma Totem`** while `Searing Totem` keeps shooting from range when Sonya blinks!
   - *Bonus Raid-Saving Shaman Tech from `#1 Speed Guild Progress`:* Sonya casts `Forceful Kick` followed `1.2s` later by `Shadow Strike` (`54,914` tank damage in our raid!). Dropping **`Grounding Totem`** right on `Forceful Kick` absorbed **`50%` (`3/6`) of Sonya's `Shadow Strike`s** in Progress's log (`17,567` dmg)!

---

### Tip 4: Chillhowl Collapse (`453.1 DPS`, Parse 30) Solved — `Deepscar Seer` WCL Exclusion, `5.40s` `Flame Shock` Self-Clip & Four Dead Rotation Windows
Chillhowl was your lowest parse (`30`), and the 0.01s cast log reveals four compounding causes:
1. **The `Deepscar Seer` Pull Erased `~110–135 DPS` From Your WCL Score:** F25 (`Deepscar Seer`, `2.6s`) bled directly into F26 (`Chillhowl`) `0.25s` later. WCL excludes **100% of damage dealt to `Deepscar Seer` (`149,293` raid damage)** from Chillhowl boss parses. You spent the first **`40.67 seconds`** pumping **`3` of your `11` `Stormstrike`s (`0:12.88`, `0:21.22`, `0:40.67`), `2` of `7` `Flame Shock`s (`0:14.38`, `0:19.78`), `2` of `14` `Earth Shock`s (`0:25.75`, `0:38.57`), `1` of `4` `Maelstrom` `Lightning Bolt`s (`0:34.17`), and `9` of `41` melee swings** into `Deepscar Seer` — all scored as **`0` damage**! Kill `Deepscar Seer` cleanly *before* engaging Chillhowl (`Progress` had `0` add damage on F22).
2. **Back-to-Back `5.40s` `Flame Shock` Clip:** You cast `Flame Shock->Deepscar Seer` at `0:14.38` and cast `Flame Shock->Deepscar Seer` **again `5.40s` later at `0:19.78`**, overwriting `15.6s` (5 ticks) of your own `21.0s` DoT instead of pressing `Earth Shock`.
3. **Four Massive Cast-Free Gaps Tanked Stormstrike to `4.0 CPM` (vs. `#1`'s `7.4 CPM`):**
   - `0:00.00 -> 0:08.38` (**`8.38s`** on pull with zero casts; first Shock wasn't cast until `0:14.38`!).
   - `0:40.67 -> 0:54.59` (**`13.92s`** with zero casts after `Deepscar Seer` died / `Frigid Squall`).
   - `1:30.66 -> 1:39.80` (**`9.14s`** gap) and `2:21.65 -> 2:30.59` (**`8.94s`** gap), plus **zero `Fire Nova`s in the final `22.0s`** (`2:21.65 -> 2:43.60`).
   - You also held your first `Maelstrom Ready!` proc (`0:25.25`) for **`8.92 seconds`** before firing `Lightning Bolt` at `0:34.17`, capping Maelstrom stacks during melee uptime.
4. **Delayed, Un-Potioned `Rage of the Farseer` (`0:59.57`):** Holding `Rage of the Farseer` until `1:00` without `Major Frenzy Potion` (`Restore Mana` used at `1:13.17` when `Judgement of Wisdom` uptime dipped to `70.81%`) missed the pull buff alignment (`Battle Shout` fell off for `43.9%` of Chillhowl!).

---

### Tip 5: Weapon, Enchant & Oil Audit — Keep `Wyr'raendor, the Rotcleaver` (It's Rank-#1 BiS!), But Swap `Crusader + Sharpening Stone` to `+65 Spell Power + Shadow Oil` (`+45–65 DPS`)
- **Weapon Verdict (`Rotcleaver` > `Blackmaw Chopper` / `Seeping Willow`):** Across all 40 Top-5 Enhancement parses in Zone 3003, **`Wyr'raendor, the Rotcleaver` (`id=278217`) is worn by `10/40` top parses and `4 of the 8` Rank #1 parses in the world** (`#1 Well 1,589.8`, `#1 Khalith 1,234.0`, `#1 Amethrax 1,071.4`, `#1 Del'lynar 893.6`), outclassing `Blackmaw Chopper` (`1/40`, Hunter stat-stick) and `Seeping Willow` (`1/40`), and tying `The Unstoppable Force` (`16/40`) and `Abysswalker Greathammer` (`6/40`). Its `Rotcleaver [sp=1306622]` proc added `17.3–17.4 DPS` on single-target bosses and `24,034` damage on trash. **Do not replace your weapon.**
- **Change #1 — Enchant `+65 Spell Power` (`ench=7662`) Over `Crusader` (`ench=1900`):**
  - **All 4 Rank #1 `Rotcleaver` Shamans** (and `5/8` Rank #1s overall) enchant their 2H weapon with **`+65 Spell Power` (`ench=7662`)**, NOT `Crusader`!
  - Why? Over **52%–58%** of Forever Enhancement damage is Spell/Elemental, and on movement fights your `Crusader` (`Holy Strength`) uptime collapsed to **`11.02%` on Sonya (`2` procs in `4:32`!)**, **`28.91%` on Chillhowl**, and **`29.37%` on Torment**. `+65 Spell Power` has **100% uptime** even at range and pushes `Maelstrom` `Lightning Bolt` normal/avg hits from your **`1,478–1,633`** up to the #1 Shamans' **`2,000–2,110`** (`+400–500` damage per bolt, plus scaling `Earth Shock`, `Fire Nova`, `Magma Totem`, `Flame Shock`, `Shadow Oil`, and `Dragonbreath Chili`!).
- **Change #2 — Apply `Shadow Oil` (`temp=25`) Over `Elemental Sharpening Stone` (`Critical +2%`, `temp=2506`):**
  - On Forever, temporary oils stack alongside `Windfury Weapon [sp=439440]`. **`6 of 8` Rank #1 Enhancement parses** (`20/40` Top-5) run **`Shadow Oil` (`Shadow Bolt [sp=350026]`)**.
  - Because `Shadow Bolt [sp=350026]` scales with your massive Spell Power pool (`Flask of Supreme Power` + `Greater Arcane Elixir` + `Mental Dexterity` + `+65 SP` + `Curse of the Elements`), it hits for **`434–574` avg (`850–1,100` crit)** and adds **`22.6 to 34.9 free DPS`** (`3,817` dmg / `34.9 DPS` on `#1 Well`; `3,909` dmg / `32.3 DPS` on `#1 Amethrax`; `8,041` dmg / `28.5 DPS` on `#1 Sonya`). You had **`0` Shadow Oil damage**.

---

### Tip 6: Add the Missing Forever Rank-#1 Consumables & Explosives Stack (`+45 to +80 Free DPS` + Zero Boss OOMs)
Your baseline flask/elixir prep is already top-tier, which makes adding the exact Forever-stackable items from the 8 Rank #1 `[BUFFS]` tables pure free parse points:
1. **`Dragonbreath Chili` (`sp=15851` — `6/8` Rank #1s):** On Forever, `Dragonbreath Chili` **stacks with your `Well Fed` stat food** (`Well Fed [sp=1248421]`) and scales with Spell/Fire Power to hit for **`595–716` avg**, adding **`17.8 to 33.5 DPS`** (`5,731` dmg / `20.3 DPS` on `#1 Sonya`; `2,973` dmg / `33.5 DPS` on `#1 Torment`; `2,061` dmg / `17.8 DPS` on `#1 Khalith`). You had `0`.
2. **`Elixir of Fire Power` (`sp=7844` — `7/8` Rank #1s) + `Elixir of Shadow Power` (`sp=11474` — `3/8` Rank #1s):** Both stack simultaneously with `Flask of Supreme Power`, `Greater Arcane Elixir`, AND `Elixir of Nature Power`! Fire spells (`Fire Nova`, `Magma/Searing Totem`, `Flame Shock`, `Flame Lash`, `Dragonbreath Chili`) account for **`25%–39%`** of your total damage (`38.6%` on Tangleclaw, `36.4%` on Trash, `31.6%` on Chillhowl), and `Shadow Power` directly buffs `Shadow Oil`.
3. **`Greater Intellect` Elixir (`sp=11396`, `+25 Int` — `4/8` Rank #1s) + `Juju Power` (`sp=16323`, `+30 Str` vs. `+25 Str` `Greater Strength`) + `Rumsey Rum Black Label` (`sp=25804`):** Notice `#1 Khalith` (`370 Int`), `#1 Sonya` (`377 Int`), and `#1 Chillhowl` (`343 Int`) carry **`46–80` more Intellect** than your `297 Int` (`+690–1,200` max mana + spell crit + `Mental Dexterity` value), letting them pop **`Major Spellblasting Potion [sp=1251932]`** (`#1 Well`, `#1 Del'lynar`, `#1 Torment`) or **`Major Frenzy Potion [sp=1251940]`** inside `Rage of the Farseer` instead of burning 4 boss potion slots on `Restore Mana` (`F10`, `F21`, `F26`, `2x F41`). *(Also on F37 Torment, always sync `Major Frenzy`/`Spellblasting` with `Rage of the Farseer` at `0:39.53` rather than popping it un-synced `53s` later at `1:32.48`!)*
4. **Off-GCD Engineering Explosives (`Goblin Sapper Charge [sp=13241]` + `Dense Dynamite [sp=23063]` — `5/8` Rank #1s):** Added `2,429` dmg (`21.0 DPS`) on `#1 Khalith` and `2,102` dmg on `#1 Sonya` without costing a single GCD.

---

### Tip 7: Khalith Death Forensics (`2:56.81`, `Coiled Gallows`) & the Missed 2nd `Rage of the Farseer`
- **What Actually Killed You at `2:56.81` (It Was `Coiled Gallows`, Not Healing Throughput!):**
  - You received **`11,539` healing** in your final `25.7s` and survived `2:56.55 Ruinous Blight` (`1,537` dmg) at `299 / 5,560 HP (5.4%)` — then died `0.26s` later to `Environment -> Unknown Ability (sp=0)`.
  - Why did you cast **zero spells for `31.41 seconds` (`2:25.40` to `2:56.81`)** before dying? Look at the enemy cast timeline: after `Fungal Brute` + `Fungal Abomination` cast `Curative Spores` `29` times (dragging the fight past `2:20`, vs. `Progress`'s `1:53.1` kill with only `1` `Coiled Gallows`), Khalith chained `Fixate -> Coiled Gallows` onto **four melee back-to-back**:
    1. `2:24.69` `Coiled Gallows -> Vro Vro` *(executed `2:52.71`)*
    2. **`2:26.57` `Fixate -> Mass Totems` -> `2:30.78` `Coiled Gallows -> Mass Totems`** *(stun-locked `26.03s`, executed `2:56.81`)*
    3. `2:36.85` `Coiled Gallows -> Claude Pal` *(executed `2:56.87`)*
    4. `2:42.94` `Coiled Gallows -> Mega Pìnt` *(executed `2:53.97`)*
- **Actionable Fix on `Coiled Gallows` & Cooldown Math:**
  - Earlier at `1:04.38` (`Coiled Gallows -> Dingyy Il`), you swapped cleanly (`1:10.53 Stormstrike`, `1:12.03 Lightning Bolt`, `1:13.49 Earth Shock` = **`3,382` damage to `Coiled Gallows`, #4 in raid**, freeing `Dingyy Il`).
  - However, when `Vro Vro` was wrapped right next to you at **`2:24.69`**, you still had **`6.09 seconds` of freedom** before your own `Coiled Gallows` landed at `2:30.78` — and at `2:25.40` you cast `Flame Shock->Khalith` (and nothing from `2:25.40–2:30.78`) instead of unloading `Earth Shock` + `Stormstrike` into `Vro Vro`'s `Coiled Gallows`! Freeing the first melee prevents the 4-cocoon snowball (which also took offline your `Poison Cleansing Totem` for the `2:55.97 Ruinous Blight`) and keeps you alive for **`3:09.86`**, when your **2nd `Rage of the Farseer` + `Blackhand's Breadth` burst** was coming off its 3-minute cooldown (`13.05s` after your death!).

---

### Tip 8: `Maelstrom Ready!` Reaction Speed, `Lightning Shield` Uptime Leaks & Del'lynar Immunity Timing
1. **Eliminate >3s `Maelstrom Ready!` Holds & End-of-Fight Unspent Procs:**
   - On F37 (`1.43s` avg) and F41 (`1.45s` avg) your reaction to 5-stack `Maelstrom Ready! [sp=408501]` was elite — and just like **all 8 Rank #1 Enhancement logs**, spending **100% of procs on `Lightning Bolt [sp=15208]`** (`0` `Chain Lightning` casts) is optimal.
   - However, sitting on 5 stacks locks out `Maelstrom Weapon [sp=408505]` generation on subsequent melee/Windfury/Stormstrike hits: you held `Maelstrom Ready!` for **`12.26s` on F34 Del'lynar** (`0:46.41 -> 0:58.67`), **`8.92s` on F26 Chillhowl** (`0:25.25 -> 0:34.17`), and **`5.23s` & `5.75s` on F4 Well** (`1:19.43 -> 1:24.66`, `1:44.46 -> 1:50.21`), plus left **2 procs completely unspent at boss kill** (`F4 Well @ 2:04.54` [`3.2s` before kill = `-1,813` dmg, `-14.2 DPS`] and `F37 Torment @ 2:12.74` [`1.1s` before kill = `-1,777` dmg, `-13.3 DPS`]). Treat 5-stack `Maelstrom Ready!` as absolute #1 GCD priority (`1,600–2,100` damage in 1 GCD!).
2. **Pre-Cast `Lightning Shield [sp=10432]` Before Every Pull (`22%–42%` Uptime on 6 Bosses!):**
   - You only cast `Lightning Shield` **once across all 8 bosses** (`F18 Amethrax`, `84.4%` uptime, `995` dmg). On `Well` (`41.3%`, 1 orb), `Tangleclaw` (`23.3%`), `Chillhowl` (`31.9%`), `Del'lynar` (`29.9%`), `Torment` (`22.4%`, 1 orb), and `Sonya` (`42.3%`, 1 orb), you entered combat with a 1-orb leftover shield and never refreshed it pre-pull (compare `#1 Amethrax` `2,122` dmg / `93.5%` uptime — `+1,100–1,800` free pre-pull damage for 0 combat GCDs!).
3. **Del'lynar `Inexorable Advance` Immunity Window (`34` Immune Magma Ticks + `4` Immune Fire Novas):**
   - Del'lynar goes immune for ~10s during `Inexorable Advance` (`0:47.64–0:57.85` and `1:49.69–1:59.95`), causing **`44.74%` of your `Magma Totem` ticks (`34` immune) and `28.57%` of `Fire Nova` (`4` immune)** to deal `0` damage — and you clipped your `0:00.75` opening `Magma Totem` early at `0:14.14` (`13.39s` into its `40.0s` duration!). Hold `Fire Nova` at `1:50.58` until `2:00.0`, and never re-drop `Magma Totem` <10s before `0:47` or `1:49`.

---

### Tip 9: Immediate Enchant Fixes & Tier Set Breakpoints (`Spiritcaller` 2P Haste + `Five Thunders` `The Furious Storm`)
- **Three Immediate Enchant Upgrades on Current Gear:**
  1. **Neck (`Nacreous Shell Necklace`):** Currently **`UNENCHANTED`** -> apply **`+5 Strength` (`ench=856`)** or **`+6 Spell Power` (`ench=8218`)** (100% of Rank #1s enchant neck).
  2. **Feet (`Spiritcaller Treads`):** Swap `+7 Agility` (`ench=1887`) -> **`Speed Increase` (`ench=8737`)**, worn by **`7 of 8` Rank #1s (`31/40` Top-5)**. On Khalith, Chillhowl, Del'lynar, and Sonya, +8% run speed directly converts gap-closing time into white swings and `Maelstrom` stacks.
  3. **Chest (`Ogre Forged Hauberk`):** Swap `Intellect +6` (`ench=857`) -> **`All Stats +4` (`ench=1891`)** (`+4 Str / +4 Agi / +4 Stam / +4 Spi` for `-2 Int`).
- **Unlock Both Tier Set Procs (Currently Wearing `1P Spiritcaller` + `2P Five Thunders`):**
  - Equipping **just 1 more Tier 1 `Spiritcaller` piece** (e.g., `Crown` or `Spaulders` or `Armor`) activates **`Tier 1 Enhancement 2P Bonus - Haste` (`sp=1300957`, permanent 100% uptime)** (`#1 Khalith`, `#1 Chillhowl`, `#1 Del'lynar`).
  - Completing **`The Five Thunders`** (`Chain`, `Pauldrons/Spaulders`, `Bands`, `Face` alongside your `Girdle` + `Fists`) activates **`The Furious Storm` (`sp=27775`)**, proccing for **`18%–51%` combat uptime** on **`5 of 8` Rank #1 parses**, while **`Channeler's Ring` (`id=272406`, worn by `7/8` Rank #1s)** solves mana sustain alongside `Don Julio's Band`.

---

### Tip 10: Trash Active Time (`61.95%`), `8–10` Free `Rage of the Farseer` Uses on Trash, Purges & Interrupts
- **Raise Trash Active Time From `61.95%` -> `80%+` (`+200k–250k` Raid Damage & Faster Clear Speed):**
  - Whenever you fought trash from the start of the pull, you crushed the meter (**#1 in raid** on `F19` `751.8 DPS`, `F27` `678.7 DPS`, `F28` `863.6 DPS`, `F35` `764.9 DPS`). Yet across all 34 trash pulls, your **`61.95%` active time** was the lowest of any non-healer in the raid (`F3` `30.08%`, `F39` `53.03%`, `F31` `57.10%`, `F20` `60.41%`, `F32` `61.47%`), caused by sitting to drink while tanks chain-pulled. Using `Totemic Recall [sp=36936]` at `<10%` mob HP on *every* pull (you only used it `3` times across `34` pulls!) refunds totem mana on the move and gets you onto the pack `8–12s` sooner.
- **Pop `Rage of the Farseer` (`3:00` CD) on Long Trash Pulls (`0` Trash Casts All Raid!):**
  - Look at the wall-clock gaps between your boss `Rage of the Farseer` casts: **`13m30s`** (`F10->F18`), **`9m39s`** (`F18->F21`), **`14m23s`** (`F26->F34`), **`9m24s`** (`F34->F37`), and **`8m20s`** (`F37->F41`). You sat on an off-cooldown `Rage of the Farseer` for **8 to 10 full trash windows** (`F3 90.4s`, `F14 71.4s`, `F16 75.9s`, `F19 110.9s`, `F20 257.5s`, `F28 60.7s`, `F32 128.3s`, `F35 69.6s`, `F39 114.6s`) where popping it on pull would have recharged minutes before the next boss!
- **Targeted Trash `Purge` & `Earth Shock` Interrupts:**
  - Your `4/4` `Renew` purges on `F30 Vor'danaar Jailer` were textbook. Apply that same `Purge` aggression on **`F20 Blackmaw Ursa` (`4:17.5`)**, where enemy `Blackmaw Shaman`s/`Spiritcaller`s cast `Bloodlust` `13+` times and the Warlock's Felhunter (`Zhaadrom`) had to solo-strip `11` of them while you cast `Purge` only once (`1:46.36`). Likewise, on `Vor'danaar Priestess` packs (`F27, F30, F32, F40`), holding `Earth Shock` by `1–2s` when `Prayer of Healing` (`1334652`) is due guarantees zero full-pack enemy heals go off.
