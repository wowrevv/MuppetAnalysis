# Verified `forever.warcraftlogs.com` Endpoints & Classic+ Forever Logging Quirks

## 1. Internal In-Page `fetch()` Endpoints

Let `code` = 16-char report ID, `f` = fight ID, `s` = `start_time`, `e` = `end_time`, `id` = player `sourceId`, `b` = `boss` encounter ID (`0` for trash, `-2` for all bosses).

| Data View | Exact Relative Path |
| :--- | :--- |
| **Fights & Actors JSON** | `/reports/fights-and-participants/${code}/0?lang=en&` |
| **Player Summary (Gear, Enchants, Stats, Talents)** | `/reports/summary/${code}/${f}/${s}/${e}/${id}/0/Any/0/-1.0.-1.-1/0/0` |
| **Player Ability Table (`ty` = `damage-done`, `healing`, `damage-taken`, `casts`)** | `/reports/table/${ty}/${code}/${f}/${s}/${e}/ability/0/${id}/0/0/0/0/-1.0.-1.-1/0/Any/Any/0/${b}` |
| **Raid-Wide All Bosses (`-2`) / All Trash (`0`)** | `/reports/table/${ty}/${code}/-2/${s0}/${eN}/source/0/0/0/0/0/0/-1.0.-1.-1/0/Any/Any/0/-2` (use `0` instead of `-2` for All Trash) |
| **Player Buffs (`0`) / Player Debuffs Taken** | `/reports/auras/${code}/${f}/${s}/${e}/buffs/0/${id}/0/0/0/source/0/-1.0.-1.-1/0/Any/Any/0` (replace `buffs` with `debuffs` for debuffs taken) |
| **Enemy Buffs (`buffs/1`) / Enemy Debuffs (`debuffs/.../source/1`)** | `/reports/auras/${code}/${f}/${s}/${e}/buffs/1/0/0/0/0/source/0/-1.0.-1.-1/0/Any/Any/0` and `/reports/auras/${code}/${f}/${s}/${e}/debuffs/0/0/0/0/0/source/1/-1.0.-1.-1/0/Any/Any/0` |
| **Deaths Table** | `/reports/deaths/${code}/${f}/${s}/${e}/0/0/0/-1.0.-1.-1/0/Any/0/${s}` |
| **`0.01s` Cast Events (Player `id`)** | `/reports/casts-events/${code}/${f}/${s}/${e}/${id}/0/Any/0/0/Any/0/0/-1.0.-1.-1/0/0` |
| **`0.01s` Enemy Cast Events (`hostility=1`)** | `/reports/casts-events/${code}/${f}/${s}/${e}/0/0/Any/0/0/Any/0/1/-1.0.-1.-1/0/0` |
| **Interrupts & Dispels Events** | `/reports/interrupts-events/${code}/${f}/${s}/${e}/0/0/Any/0/0/Any/0/0/-1.0.-1.-1/0` and `/reports/dispels-events/${code}/${f}/${s}/${e}/0/0/Any/0/0/Any/0/0/-1.0.-1.-1/0` |
| **Zone Speed Rankings (`30001` = Complete Raids)** | `/zone/rankings/table/${zoneId}/speed/30001/3/${raidSize}/1/Any/Any/0/0/0/0/0/?search=&page=1&affixes=0&faction=0&dpstype=rdps&restricted=0` |
| **Zone Spec Rankings (`metric` = `dps` or `hps`)** | `/zone/rankings/table/${zoneId}/${metric}/${bossId}/3/${raidSize}/1/${Class}/${Spec}/0/0/0/0/0/?search=&page=1&affixes=0&faction=0&dpstype=rdps&restricted=0` |

Known Zone IDs:
- `3002`: Hyjal Summit / The Undergrove / The Rootspire (`raidSize = 20`)
- `3003`: The Barrow Deeps (`raidSize = 10`)

---

## 2. Ten Verified Classic+ Forever Combat-Log Quirks (Do Not Misdiagnose!)

1. **Flasks & Stat Food Spell IDs (Never Deduplicate `[BUFFS]` by Name Only!):**
   - `Flask of Supreme Power` logs as `Supreme Power [sp=17628]` and `Flask of Distilled Wisdom` logs as `Distilled Wisdom [sp=17627]` (neither contains `"Flask"` in the display string, unlike `Flask of the Titans [17626]`, `Flask of Natural Accuracy [1293740]`, and `Flask of Natural Aggression [1293741]`).
   - Every character carries `Well Fed XP Boost [sp=1243969]`. Real stat foods log as separate `Well Fed` rows (`sp=1248406, 1248420, 1248421, 1248422, 1249519, 1249520, 1249523, 1249926, 1249927`). Always key buff maps by `(name, spellId)`!
2. **`Dragonbreath Chili [sp=15851]` Stacks WITH `Well Fed` Stat Food:**
   - Scales with Spell/Fire Power on hybrids (`Enhancement`, `Retribution`, `Shock-Prot`), adding `18–35 DPS` on `#1` parses.
3. **Shaman Ground Totems Omit `[BUFFS]` Rows:**
   - Forever does not emit `SPELL_AURA_APPLIED` rows for `Strength of Earth`, `Grace of Air`, `Mana Spring`, or `Windfury Totem` in `[BUFFS]` (even on `#1` Shaman logs). Shamans deploy 4 totems in 1 GCD via **`Totemic Call [sp=437009]`** (`Totemic Recall [sp=36936]` destroys totems for mana). Verify Windfury coverage via `Windfury Totem [sp=10610]` extra-attack hits on party members, which **stack** with the Shaman's own 2H `Windfury Weapon [sp=439440]` AND temporary oils (`Shadow Oil [temp=25]`) / sharpening stones!
4. **Temporary Weapon Stones/Oils Stack With Poisons & Windfury:**
   - Warriors/Tanks stack `Crusader + Elemental Sharpening Stone (+2% Crit)` while receiving `Windfury Totem` procs; Rogues stack `Elemental Sharpening Stone / Weightstone + Instant Poison VI + Deadly Poison IV`; Shamans/Rets stack `+65 Spell Power [enchId=7662]` + `Shadow Oil [sp=350026]`.
5. **`Blackhand's Breadth [sp=1318944]` Is a Shared 20s Enemy Debuff:**
   - In addition to passive `+2% Crit`, activating `Blackhand's Breadth` applies a **shared `20.0s` debuff on the target**. Multiple raiders pressing it simultaneously overwrite each other—stagger activations every `20.0s`!
6. **Chained Trash Mobs Are Stripped From Boss Parse Damage:**
   - Pulling trash into a boss (e.g., `Deepscar Seer` into `Chillhowl`) keeps the extra fight time in the boss denominator while WCL strips `100%` of damage dealt to the trash mob (`0` parse credit). Always check `[DAMAGE_TAKEN_BY_EACH_ENEMY_TARGET]` when an entire raid mysteriously low-parses one boss!
7. **Mysterious `KB = -` / `Environment (sp=0)` Deaths:**
   - On Holy Priests, a death with `KB = -` `15.02–15.03s` after lethal damage is **`Spirit of Redemption` expiring** (if `Soulstone Resurrection` was active, WCL logs *two* deaths `15.02s` apart!).
   - On encounter cocoons (e.g., Khalith's `Coiled Gallows [sp=1308194]`, `~11.6k` HP), failing to kill the cocoon triggers an instant `Environment -> Unknown Ability (sp=0)` execution even at `90%` HP.
8. **Paladin Seals, Auras & Critting Warrior Bleeds:**
   - `Judgement [sp=20271]` does **not** consume active 30s Seals; Ret's `Unsealed Wrath` leaves `~4s` `Echo of Command [1311703]` / `Echo of Righteousness [1311704]` on seal overwrite. Paladin Auras and Hunter `Trueshot Aura [20906]` apply **10-man raid-wide within 30–45y**. Warrior `Rend [sp=11574]` ticks **can critically strike**!
9. **Resto Druid `Bloom`/`Swiftmend` & Holy Priest `Divine Grace`/`Inspiration`:**
   - Druid `Swiftmend [18562]` does **not** consume HoTs, and even downranked `Rejuvenation` (`R8 [9839]`, `R6 [8910]`, `R1 [774]`) triggers full-power `Bloom [1328622]` (`504`/`1,009`), whereas lower-rank `Regrowth [9856]` fails to apply its HoT onto a tank already carrying Rank 9 `Regrowth [9858]`.
   - Priest `Divine Grace [1277378]` strips `Weakened Soul [6788]`, and `Renew` crit ticks do **not** proc `Inspiration [14893]`.
10. **Hunter `Auto Shot` Non-Clipping While Stationary:**
    - Casting `Aimed Shot`, `Sniper Shot [1310786]`, or `Multi-Shot` while standing still causes **`0.00s` `Auto Shot` clipping** on Forever; Auto Shots clip only when moving during the `~0.435s` `Auto Shot` `begincast` wind-up!
