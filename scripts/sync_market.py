#!/usr/bin/env python3
"""Zero-dependency market price, crafting recipe, and Wowhead icon syncer for MuppetAnalysis.

Pulls:
  1. Live Classic+ Forever US PvP Alliance AH prices from TSM Public Data CSV (no API key).
  2. Classic+ Forever crafting recipes & reagent trees (Enchanting, LW, Engi, BS, Alchemy, Cooking)
     from MalteNilsson/WoWCraft.
  3. Item/spell/enchant icon mappings (wowsims/forever db.json + WoWCraft) and downloads all
     referenced WoW icons locally into assets/icons/*.jpg from wow.zamimg.com.

Run:
  python3 scripts/sync_market.py              # sync prices, recipes, and referenced icons
  python3 scripts/sync_market.py --prices     # refresh TSM AH prices only (fast ~1s)
  python3 scripts/sync_market.py --test       # verify cached data & icons integrity
"""
import concurrent.futures
import csv
import io
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "wiki" / "data"
ICONS_DIR = ROOT / "assets" / "icons"
WIKI_DIR = ROOT / "wiki"
RAIDS_DIR = ROOT / "raids"

TSM_URL = "https://public-data.tradeskillmaster.com/forever/us/realm/pvp-alliance/items.csv"
WOWCRAFT_RAW = "https://raw.githubusercontent.com/MalteNilsson/WoWCraft/main/src/data"
ZAM_ICON_URL = "https://wow.zamimg.com/images/wow/icons/small/{icon}.jpg"

WOWSIMS_DB_CANDIDATES = [
    *( [Path(os.environ["WOWSIMS_DB_PATH"])] if os.environ.get("WOWSIMS_DB_PATH") else [] ),
    ROOT / ".cache" / "wowsims_db.json",
]

# Classic+ Forever Head/Legs Libram/Arcanum turn-in recipes (BoP rewards -> AH-buyable mats + gold fee)
MANUAL_RECIPES = {
    "arcanum_focus": {
        "name": "Arcanum of Focus (+8 Spell Power)",
        "itemId": 18330,
        "spellId": 22843,
        "effectId": 2544,
        "icon": "inv_misc_gem_02",
        "slots": ["Head", "Legs"],
        "materials": {"18335": 1, "14344": 4, "12753": 2},
        "bop_note": "Requires Libram of Focus (Dire Maul) + 2x Skin of Shadow (Scholomance, BoP)",
    },
    "arcanum_rapidity": {
        "name": "Arcanum of Rapidity (+1% Haste)",
        "itemId": 18329,
        "spellId": 22841,
        "effectId": 2543,
        "icon": "inv_misc_gem_02",
        "slots": ["Head", "Legs"],
        "materials": {"18335": 1, "14344": 2},
        "bop_note": "Requires Libram of Rapidity (Dire Maul) + 2x Blood of Heroes (WPL/EPL, BoP)",
    },
    "arcanum_voracity_agi": {
        "name": "Lesser Arcanum of Voracity (+8 Agility)",
        "itemId": 11647,
        "spellId": 15401,
        "effectId": 1508,
        "icon": "inv_misc_gem_03",
        "slots": ["Head", "Legs"],
        "materials": {"11737": 1, "11754": 1},
        "vendor_copper": 300000,
        "bop_note": "30g quest fee + 4x Whipper Root Tuber (Felwood) + 4x Crystal Force (Un'Goro)",
    },
    "arcanum_voracity_str": {
        "name": "Lesser Arcanum of Voracity (+8 Strength)",
        "itemId": 11645,
        "spellId": 15396,
        "effectId": 1506,
        "icon": "inv_misc_gem_03",
        "slots": ["Head", "Legs"],
        "materials": {"11737": 1, "11754": 1},
        "vendor_copper": 300000,
        "bop_note": "30g quest fee + 4x Whipper Root Tuber (Felwood) + 4x Crystal Force (Un'Goro)",
    },
    "arcanum_voracity_spi": {
        "name": "Lesser Arcanum of Voracity (+8 Spirit)",
        "itemId": 11649,
        "spellId": 15405,
        "effectId": 1510,
        "icon": "inv_misc_gem_03",
        "slots": ["Head", "Legs"],
        "materials": {"11737": 1, "11754": 1},
        "vendor_copper": 300000,
        "bop_note": "30g quest fee + 4x Whipper Root Tuber (Felwood) + 4x Crystal Force (Un'Goro)",
    },
    "arcanum_constitution": {
        "name": "Lesser Arcanum of Constitution (+100 HP)",
        "itemId": 11642,
        "spellId": 15388,
        "effectId": 1503,
        "icon": "inv_misc_gem_03",
        "slots": ["Head", "Legs"],
        "materials": {"11733": 1, "11754": 1},
        "vendor_copper": 300000,
        "bop_note": "30g quest fee + 1x Lung Juice Cocktail + 4x Night Dragon's Breath",
    },
    "shoulder_ad_resist": {
        "name": "Chromatic / Nature / Fire Mantle of the Dawn (+5 Resist)",
        "itemId": 18182,
        "spellId": 18676,
        "effectId": 2488,
        "icon": "inv_misc_gem_variety_02",
        "slots": ["Shoulder"],
        "materials": {},
        "bop_note": "Argent Dawn Revered/Exalted vendor (Argent Dawn Valor Tokens)",
    },
}


def http_get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "MuppetAnalysis/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def sync_prices():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    raw = http_get(TSM_URL, timeout=25).decode("utf-8")
    items = {}
    updated_at = ""
    for row in csv.DictReader(io.StringIO(raw)):
        iid = row.get("itemId", "").strip()
        if not iid.isdigit():
            continue
        if not updated_at and row.get("updatedAt"):
            updated_at = row["updatedAt"].strip()
        items[iid] = {
            "name": row.get("name", "").strip(),
            "min": int(float(row.get("minBuyout") or 0)),
            "mkt": int(float(row.get("marketValue") or 0)),
            "recent": int(float(row.get("recent") or 0)),
        }
    out = {
        "realm": "Forever PvP US",
        "faction": "Alliance",
        "source": TSM_URL,
        "updatedAt": updated_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fetchedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "count": len(items),
        "items": items,
    }
    dest = DATA_DIR / "prices_us_pvp_alliance.json"
    dest.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"Synced {len(items):,} live Forever US PvP Alliance prices (updated {out['updatedAt']}) -> {dest.relative_to(ROOT)}")
    return out


def sync_recipes():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    profs = ["enchanting", "leatherworking", "engineering", "blacksmithing", "alchemy", "cooking"]
    materials = json.loads(http_get(f"{WOWCRAFT_RAW}/materials/forever/materials.json").decode("utf-8"))

    # Normalize material names/icons map
    mat_map = {}
    if isinstance(materials, dict):
        for k, v in materials.items():
            if isinstance(v, dict):
                mat_map[str(k)] = {"name": v.get("name", ""), "icon": v.get("icon", ""), "vendor": int(v.get("vendorPrice") or 0)}
    elif isinstance(materials, list):
        for v in materials:
            if isinstance(v, dict) and v.get("id"):
                mat_map[str(v["id"])] = {"name": v.get("name", ""), "icon": v.get("icon", ""), "vendor": int(v.get("vendorPrice") or 0)}

    by_spell = {}
    by_item = {}
    for prof in profs:
        recs = json.loads(http_get(f"{WOWCRAFT_RAW}/recipes/forever/{prof}.json").decode("utf-8"))
        for r in recs:
            sid = str(r.get("id") or "")
            mats = {str(k): int(v) for k, v in (r.get("materials") or {}).items() if int(v) > 0}
            prod = r.get("produces") or {}
            pid = str(prod.get("id") or "") if isinstance(prod, dict) else ""
            pqty = int(prod.get("quantity") or 1) if isinstance(prod, dict) else 1
            entry = {
                "spellId": int(sid) if sid.isdigit() else 0,
                "name": r.get("name", "").strip(),
                "prof": prof,
                "icon": r.get("icon", ""),
                "itemId": int(pid) if pid.isdigit() else 0,
                "yield": max(1, pqty),
                "materials": mats,
            }
            if sid:
                by_spell[sid] = entry
            if pid and pid != "0":
                # Keep first / primary recipe producing this item
                if pid not in by_item:
                    by_item[pid] = entry

    out = {
        "source": "MalteNilsson/WoWCraft (src/data/recipes/forever/)",
        "fetchedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "materials": mat_map,
        "by_spell": by_spell,
        "by_item": by_item,
        "manual": MANUAL_RECIPES,
    }
    dest = DATA_DIR / "recipes_forever.json"
    dest.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"Synced {len(by_spell):,} recipes ({len(by_item):,} crafted items, {len(mat_map):,} materials) -> {dest.relative_to(ROOT)}")
    return out


def build_icons_map(recipes_data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    db_path = next((p for p in WOWSIMS_DB_CANDIDATES if p.exists()), None)
    item_icons = {}
    spell_icons = {}
    enchant_meta = {}

    if db_path:
        db = json.loads(db_path.read_text(encoding="utf-8"))
        for it in db.get("items", []):
            if it.get("id") and it.get("icon"):
                item_icons[str(it["id"])] = it["icon"].strip().lower()
        for it in db.get("itemIcons", []):
            if it.get("id") and it.get("icon"):
                item_icons[str(it["id"])] = it["icon"].strip().lower()
        for sp in db.get("spellIcons", []):
            if sp.get("id") and sp.get("icon"):
                spell_icons[str(sp["id"])] = sp["icon"].strip().lower()
        for en in db.get("enchants", []):
            eff = str(en.get("effectId") or "")
            ic = (en.get("icon") or "").strip().lower()
            if en.get("itemId") and ic:
                item_icons.setdefault(str(en["itemId"]), ic)
            if en.get("spellId") and ic:
                spell_icons.setdefault(str(en["spellId"]), ic)
            if eff:
                enchant_meta[eff] = {
                    "name": en.get("name", ""),
                    "icon": ic,
                    "itemId": en.get("itemId"),
                    "spellId": en.get("spellId"),
                }

    # Supplement from WoWCraft materials & recipes!
    for mid, m in (recipes_data.get("materials") or {}).items():
        if m.get("icon"):
            item_icons.setdefault(str(mid), m["icon"].strip().lower())
    for sid, r in (recipes_data.get("by_spell") or {}).items():
        if r.get("icon"):
            spell_icons.setdefault(str(sid), r["icon"].strip().lower())
            if r.get("itemId"):
                item_icons.setdefault(str(r["itemId"]), r["icon"].strip().lower())

    out = {
        "items": item_icons,
        "spells": spell_icons,
        "enchants": enchant_meta,
    }
    dest = DATA_DIR / "icons_map.json"
    dest.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"Built icons map: {len(item_icons):,} items, {len(spell_icons):,} spells, {len(enchant_meta):,} enchants -> {dest.relative_to(ROOT)}")
    return out


def collect_referenced_icons(icons_map, recipes_data):
    """Find every unique icon name referenced anywhere in wiki/, raids/, spec_consumables, and recipes."""
    needed_items = set()
    needed_spells = set()

    # Scan all compiled markdown + raid reports + raid.json
    for base in (WIKI_DIR, RAIDS_DIR):
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if not p.is_file() or "raw" in p.parts:
                continue
            if p.parent.name == "data" and p.name != "spec_consumables.json":
                continue
            if p.suffix not in (".md", ".json"):
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.finditer(r"(?:item=|itemId\":\s*)(\d{2,7})", txt):
                needed_items.add(m.group(1))
            for m in re.finditer(r"(?:sp=|spell=|spellId\":\s*)(\d{2,7})", txt):
                needed_spells.add(m.group(1))
            for m in re.finditer(r"\[(\d{4,7})\]", txt):
                nid = m.group(1)
                if nid in icons_map["items"]:
                    needed_items.add(nid)
                if nid in icons_map["spells"]:
                    needed_spells.add(nid)

    # Also include all enchant reagents & manual recipe icons
    for mrec in (recipes_data.get("manual") or {}).values():
        if mrec.get("itemId"):
            needed_items.add(str(mrec["itemId"]))
        for mid in (mrec.get("materials") or {}):
            needed_items.add(str(mid))
    for r in (recipes_data.get("by_spell") or {}).values():
        if r.get("prof") == "enchanting":
            for mid in (r.get("materials") or {}):
                needed_items.add(str(mid))

    icons = set()
    for iid in needed_items:
        ic = icons_map["items"].get(iid)
        if ic:
            icons.add(ic)
    for sid in needed_spells:
        ic = icons_map["spells"].get(sid)
        if ic:
            icons.add(ic)
    # Standard fallback icons
    icons.update(["inv_misc_questionmark", "spell_holy_greaterheal", "inv_misc_armorkit_09", "inv_misc_gem_02", "inv_misc_gem_03"])
    return sorted(ic for ic in icons if re.fullmatch(r"[a-z0-9_\-]+", ic))


def download_icons(icon_names):
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    missing = [ic for ic in icon_names if not (ICONS_DIR / f"{ic}.jpg").exists()]
    if not missing:
        print(f"All {len(icon_names)} referenced Wowhead icons already cached in assets/icons/.")
        return 0, 0

    ok = 0
    fail = []

    def fetch_one(ic):
        url = ZAM_ICON_URL.format(icon=ic)
        try:
            data = http_get(url, timeout=12)
            if len(data) > 100:
                (ICONS_DIR / f"{ic}.jpg").write_bytes(data)
                return ic, True
        except Exception:
            pass
        return ic, False

    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        for ic, success in ex.map(fetch_one, missing):
            if success:
                ok += 1
            else:
                fail.append(ic)
    print(f"Downloaded {ok}/{len(missing)} new Wowhead icons into assets/icons/ ({len(icon_names)} total referenced; {len(fail)} unavailable).")
    if fail:
        print("  Unavailable icons (first 10):", fail[:10])
    return ok, len(fail)


def run_tests():
    p_file = DATA_DIR / "prices_us_pvp_alliance.json"
    r_file = DATA_DIR / "recipes_forever.json"
    i_file = DATA_DIR / "icons_map.json"
    for f in (p_file, r_file, i_file):
        assert f.exists(), f"Missing {f}"
    prices = json.loads(p_file.read_text())
    assert prices["count"] > 5000, f"Expected >5000 priced items, got {prices['count']}"
    assert "13512" in prices["items"] and "274274" in prices["items"], "Core flasks missing from TSM prices"
    recipes = json.loads(r_file.read_text())
    assert len(recipes["by_spell"]) > 500, "Too few crafting recipes loaded"
    icons_map = json.loads(i_file.read_text())
    assert len(icons_map["items"]) > 5000, "Too few item icons in icons_map"
    cached_jpgs = list(ICONS_DIR.glob("*.jpg"))
    assert len(cached_jpgs) >= 200, f"Expected >=200 downloaded icons, got {len(cached_jpgs)}"
    print(
        f"MARKET SYNC TEST PASSED: {prices['count']:,} live US PvP Alliance prices (updated {prices['updatedAt']}), "
        f"{len(recipes['by_spell']):,} recipes, {len(cached_jpgs):,} cached Wowhead icons."
    )


if __name__ == "__main__":
    if "--test" in sys.argv:
        run_tests()
        sys.exit(0)
    sync_prices()
    if "--prices" not in sys.argv:
        rec = sync_recipes()
        imap = build_icons_map(rec)
        refs = collect_referenced_icons(imap, rec)
        download_icons(refs)
    run_tests()
