#!/usr/bin/env python3
"""Zero-dependency static site generator + verifier for MuppetAnalysis.

Reads raids/*/raid.json + raids/*/reports/*.md + wiki/**/*.md and builds static GitHub Pages HTML into docs/.
Run:
  python3 scripts/build_site.py          # build docs/
  python3 scripts/build_site.py --test   # build + run integrity & forbidden-term self-checks
"""
import html
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAIDS_DIR = ROOT / "raids"
WIKI_DIR = ROOT / "wiki"
ASSETS_DIR = ROOT / "assets"
DOCS_DIR = ROOT / "docs"
SITE_BASE = os.environ.get("MUPPET_BASE_URL", "https://wowrevv.github.io/MuppetAnalysis").rstrip("/")
BUILD_NOW_UTC = datetime.now(timezone.utc)
BUILD_NOW_LOCAL = BUILD_NOW_UTC.astimezone()
BUILD_ISO = BUILD_NOW_UTC.strftime("%Y-%m-%dT%H:%M:%SZ")
BUILD_HUMAN = BUILD_NOW_LOCAL.strftime("%b %d, %Y · %H:%M %Z").replace(" 0", " ")
BUILD_UTC_STR = BUILD_NOW_UTC.strftime("%Y-%m-%d %H:%M UTC")

CLASS_COLORS = {
    "Warrior": "#C79C6E",
    "Paladin": "#F58CBA",
    "Hunter": "#ABD473",
    "Rogue": "#FFF569",
    "Priest": "#F8FAFC",
    "Shaman": "#3B82F6",
    "Mage": "#69CCF0",
    "Warlock": "#A78BFA",
    "Druid": "#FF7D0A",
    "Unknown": "#9AA6BE",
}

# Crisp 3–4 char non-truncating boss codes for parse heatmap strips
BOSS_CODES = {
    "Bandalar": "Band",
    "Decay": "Dec",
    "Battalion": "Batt",
    "Sylvestris": "Sylv",
    "Priestess": "Prie",
    "Ala'ro": "Ala",
    "Tracker": "Trk",
    "Gloom": "Glm",
    "Gharalis": "Ghar",
    "Kathris": "Kath",
    "Council": "Cnc",
    "Nythus": "Nyth",
    "WildKing": "WK",
    "Well": "Well",
    "Khalith": "Khal",
    "Amethrax": "Amet",
    "Tangleclaw": "Tang",
    "Chillhowl": "Chil",
    "Del'lynar": "Del",
    "Torment": "Torm",
    "Sonya": "Sony",
    "Umbrinoth": "Umb",
}

SPEC_BRAIN_SLUGS = {
    ("Druid", "Balance"): "druid-balance",
    ("Druid", "Feral"): "druid-feral",
    ("Druid", "Feral / Guardian"): "druid-feral",
    ("Druid", "Guardian"): "druid-guardian",
    ("Druid", "Restoration"): "druid-restoration",
    ("Hunter", "Beast Mastery"): "hunter-beast-mastery",
    ("Hunter", "Marksmanship"): "hunter-marksmanship",
    ("Hunter", "Survival"): "hunter-survival",
    ("Mage", "Arcane"): "mage-arcane",
    ("Mage", "Fire"): "mage-fire",
    ("Mage", "Frost"): "mage-frost",
    ("Paladin", "Holy"): "paladin-holy",
    ("Paladin", "Protection"): "paladin-protection",
    ("Paladin", "Retribution"): "paladin-retribution",
    ("Priest", "Discipline"): "priest-discipline",
    ("Priest", "Holy"): "priest-holy",
    ("Priest", "Shadow"): "priest-shadow",
    ("Priest", "Shadow → Holy"): "priest-holy",
    ("Rogue", "Assassination"): "rogue-assassination",
    ("Rogue", "Combat"): "rogue-combat",
    ("Rogue", "Subtlety"): "rogue-subtlety",
    ("Shaman", "Elemental"): "shaman-elemental",
    ("Shaman", "Enhancement"): "shaman-enhancement",
    ("Shaman", "Restoration"): "shaman-restoration",
    ("Warlock", "Affliction"): "warlock-affliction",
    ("Warlock", "Demonology"): "warlock-demonology",
    ("Warlock", "Destruction"): "warlock-destruction",
    ("Warrior", "Arms"): "warrior-arms",
    ("Warrior", "Fury"): "warrior-fury",
    ("Warrior", "Protection"): "warrior-protection",
}

ZONE_WIKI_SLUGS = {
    3002: ("hyjal-summit", "Hyjal Summit Meta"),
    3003: ("barrow-deeps", "Barrow Deeps Meta"),
}

# Custom inline SVG emblem: velvet theater arch + marquee gold star + Kermit-style pointed felt collar
MUPPET_EMBLEM_SVG = (
    '<svg class="brand-emblem" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
    '<rect x="1.5" y="1.5" width="33" height="33" rx="8" fill="#3b0718" stroke="#f59e0b" stroke-width="1.8"/>'
    '<path d="M6 27V14C6 8.5 11.4 5 18 5C24.6 5 30 8.5 30 14V27" stroke="#fbbf24" stroke-width="1.6" stroke-opacity="0.7"/>'
    '<path d="M18 9.2L19.9 13.1L24.2 13.7L21.1 16.7L21.8 21L18 18.9L14.2 21L14.9 16.7L11.8 13.7L16.1 13.1L18 9.2Z" fill="#fbbf24"/>'
    '<path d="M6.5 29.5L10.5 23.2L14.2 27.6L18 22.8L21.8 27.6L25.5 23.2L29.5 29.5Z" fill="#22c55e" stroke="#14532d" stroke-width="0.9" stroke-linejoin="round"/>'
    "</svg>"
)

FAVICON_DATA_URI = (
    "data:image/svg+xml,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 36 36'%3E"
    "%3Crect x='1.5' y='1.5' width='33' height='33' rx='8' fill='%233b0718' stroke='%23f59e0b' stroke-width='2'/%3E"
    "%3Cpath d='M18 8.5L20 12.8L24.6 13.4L21.2 16.6L22 21.1L18 18.9L14 21.1L14.8 16.6L11.4 13.4L16 12.8Z' fill='%23fbbf24'/%3E"
    "%3Cpath d='M6 30L10.5 23L14.2 27.6L18 22.6L21.8 27.6L25.5 23L30 30Z' fill='%2322c55e'/%3E"
    "%3C/svg%3E"
)

FORBIDDEN_RE = re.compile(r"\b(dbm_da|combat[-_ ]?timer|libcync|rotation\s+bot)\b", re.IGNORECASE)
KNOWN_ITEM_IDS = set()
KNOWN_SPELL_IDS = set()
KNOWN_ENCH_IDS = set()
MARKET_PRICES = {}
MARKET_META = {}
RECIPES_DATA = {}
ICONS_MAP = {"items": {}, "spells": {}, "enchants": {}}
SPEC_CONSUMABLES = {}
CACHED_ICON_FILES = set()
CURRENT_REL_ROOT = ""


def load_market_data():
    """Load cached TSM US PvP Alliance prices, crafting recipes, Wowhead icon map, and spec loadouts."""
    global MARKET_PRICES, MARKET_META, RECIPES_DATA, ICONS_MAP, SPEC_CONSUMABLES, CACHED_ICON_FILES
    data_dir = WIKI_DIR / "data"
    p_file = data_dir / "prices_us_pvp_alliance.json"
    if p_file.exists():
        raw = json.loads(p_file.read_text(encoding="utf-8"))
        MARKET_PRICES = raw.get("items", {})
        MARKET_META = {k: raw.get(k, "") for k in ("realm", "faction", "updatedAt", "count")}
    r_file = data_dir / "recipes_forever.json"
    if r_file.exists():
        RECIPES_DATA = json.loads(r_file.read_text(encoding="utf-8"))
    i_file = data_dir / "icons_map.json"
    if i_file.exists():
        ICONS_MAP = json.loads(i_file.read_text(encoding="utf-8"))
    s_file = data_dir / "spec_consumables.json"
    if s_file.exists():
        SPEC_CONSUMABLES = json.loads(s_file.read_text(encoding="utf-8"))
    icons_dir = ASSETS_DIR / "icons"
    CACHED_ICON_FILES = {p.stem for p in icons_dir.glob("*.jpg")} if icons_dir.exists() else set()


def item_price_copper(item_id):
    p = MARKET_PRICES.get(str(item_id))
    if p:
        val = int(p.get("min") or p.get("mkt") or 0)
        if val > 0:
            return val
    m = (RECIPES_DATA.get("materials") or {}).get(str(item_id))
    if m and m.get("vendor"):
        return int(m["vendor"])
    return 0


def item_name_resolved(item_id, fallback=""):
    p = MARKET_PRICES.get(str(item_id))
    if p and p.get("name"):
        return p["name"]
    m = (RECIPES_DATA.get("materials") or {}).get(str(item_id))
    if m and m.get("name"):
        return m["name"]
    return fallback or f"Item {item_id}"


def fmt_gold_html(copper):
    c = int(round(copper or 0))
    if c <= 0:
        return '<span class="gold-price" style="color:var(--text-dim);">—</span>'
    g, rem = divmod(c, 10000)
    s, cop = divmod(rem, 100)
    parts = []
    if g:
        parts.append(f'<span class="g">{g:,}g</span>')
    if s or g:
        parts.append(f'<span class="s">{s:02d}s</span>' if g else f'<span class="s">{s}s</span>')
    if not g and cop:
        parts.append(f'<span class="c">{cop:02d}c</span>' if s else f'<span class="c">{cop}c</span>')
    return f'<span class="gold-price">{" ".join(parts)}</span>'


def fmt_gold_plain(copper):
    c = int(round(copper or 0))
    if c <= 0:
        return "—"
    g, rem = divmod(c, 10000)
    s, cop = divmod(rem, 100)
    if g:
        return f"{g:,}g {s:02d}s"
    if s:
        return f"{s}s {cop:02d}c" if cop else f"{s}s"
    return f"{cop}c"


def icon_img_html(kind, eid, rel_root="", fallback_icon=""):
    """Return local 16x16 WoW icon <img> if cached in assets/icons/."""
    ic = ""
    if kind == "item":
        ic = ICONS_MAP.get("items", {}).get(str(eid), "")
    elif kind == "spell":
        ic = ICONS_MAP.get("spells", {}).get(str(eid), "")
    ic = (ic or fallback_icon or "").strip().lower()
    if ic and ic in CACHED_ICON_FILES:
        return f'<img class="wh-icon" src="{rel_root}assets/icons/{ic}.jpg" alt="" loading="lazy" width="16" height="16"/>'
    return ""


def wh_item_link_html(item_id, name, rel_root=""):
    lbl = html.escape(name)
    url = html.escape(wh_url("item", int(item_id), name), quote=True)
    ic = icon_img_html("item", item_id, rel_root)
    return f'<a class="wh-link" href="{url}" target="_blank" rel="noopener">{ic}{lbl}</a>'


def wh_spell_link_html(spell_id, name, rel_root="", fallback_icon="spell_holy_greaterheal"):
    lbl = html.escape(name)
    url = html.escape(wh_url("spell", int(spell_id), name), quote=True)
    ic = icon_img_html("spell", spell_id, rel_root, fallback_icon=fallback_icon)
    return f'<a class="wh-link" href="{url}" target="_blank" rel="noopener">{ic}{lbl}</a>'


def auctionator_shopping_list(list_name, items):
    """Exact MalteNilsson/WoWCraft Auctionator import format: ListName^\"Name\";;;;;;;;;;;;;qty^..."""
    clean_title = re.sub(r"[\r\n^]+", " ", list_name).strip()
    terms = []
    for it in items:
        nm = re.sub(r'["^]+', "", (it.get("name") or "")).strip()
        qty = max(1, int(it.get("qty") or 1))
        if nm:
            terms.append(f'"{nm}";;;;;;;;;;;;;{qty}')
    return "^".join([clean_title] + terms) if terms else ""


def tsm_shopping_string(items):
    terms = []
    for it in items:
        iid = int(it.get("itemId") or 0)
        qty = max(1, int(it.get("qty") or 1))
        if iid > 0:
            terms.append(f"i:{iid}/x{qty}")
    return ";".join(terms)


def option_unit_copper(opt):
    """Return live AH cost for one unit of an option (direct AH price or sum of AH turn-in mats)."""
    if opt.get("turn_in_mats"):
        return sum(item_price_copper(m["itemId"]) * int(m.get("qty") or 1) for m in opt["turn_in_mats"])
    if opt.get("bop"):
        return 0
    return item_price_copper(opt["itemId"])


def option_ah_items(opt, slot_qty):
    """Return list of AH-buyable {itemId, name, qty} entries needed for slot_qty uses of opt."""
    if opt.get("turn_in_mats"):
        return [
            {
                "itemId": int(m["itemId"]),
                "name": item_name_resolved(m["itemId"], m.get("name", "")),
                "qty": int(m.get("qty") or 1) * int(slot_qty),
            }
            for m in opt["turn_in_mats"]
        ]
    if opt.get("bop"):
        return []
    iid = int(opt["itemId"])
    return [{"itemId": iid, "name": item_name_resolved(iid, opt.get("name", "")), "qty": int(slot_qty)}]


def compute_spec_consumables(slug):
    """Resolve cheapest live US PvP Alliance option per slot + total 2h cost + shopping list (incl. AH turn-in mats)."""
    spec = SPEC_CONSUMABLES.get(slug)
    if not spec:
        return None
    resolved_rows = []
    pick_one_boxes = []
    core_agg = {}  # itemId -> {itemId, name, qty}
    full_agg = {}  # core + situational/Blasted Lands AH mats
    core_total = 0
    opt_total = 0

    def add_agg(agg, items):
        for it in items:
            iid = it["itemId"]
            if iid in agg:
                agg[iid]["qty"] += it["qty"]
            else:
                agg[iid] = dict(it)

    for sl in spec.get("slots", []):
        opts = sl.get("options", [])
        if not opts:
            continue
        priced_opts = [{**o, "copper": option_unit_copper(o)} for o in opts]
        ah_priced = [o for o in priced_opts if o["copper"] > 0]

        cheapest_saved = 0
        cheapest_vs = None
        if sl.get("pick_cheapest", True) and len(ah_priced) > 1:
            best = min(ah_priced, key=lambda o: o["copper"])
            alts = [o for o in priced_opts if o["itemId"] != best["itemId"]]
            pricier = [o for o in ah_priced if o["itemId"] != best["itemId"]]
            if pricier:
                ref = max(pricier, key=lambda o: o["copper"])
                cheapest_saved = ref["copper"] - best["copper"]
                cheapest_vs = ref
        else:
            best = priced_opts[0]
            alts = priced_opts[1:]

        qty = int(sl.get("qty") or 1)
        line_cost = best["copper"] * qty
        is_core = sl.get("tier", "core") == "core"
        ah_entries = option_ah_items(best, qty)
        if is_core:
            core_total += line_cost
            add_agg(core_agg, ah_entries)
            add_agg(full_agg, ah_entries)
        else:
            opt_total += line_cost
            add_agg(full_agg, ah_entries)

        row_obj = {
            "slot": sl["slot"],
            "qty": qty,
            "tier": sl.get("tier", "core"),
            "best": best,
            "alts": alts,
            "all_opts": sorted(priced_opts, key=lambda o: (o["copper"] <= 0, o["copper"])),
            "line_cost": line_cost,
            "saved": cheapest_saved,
            "saved_vs": cheapest_vs,
            "pick_cheapest": sl.get("pick_cheapest", True),
            "pick_one_box": bool(sl.get("pick_one_box")),
            "box_hint": sl.get("box_hint", ""),
            "ah_entries": ah_entries,
        }
        if row_obj["pick_one_box"]:
            pick_one_boxes.append(row_obj)
        else:
            resolved_rows.append(row_obj)

    shop_items = list(core_agg.values())
    full_items = list(full_agg.values())
    auct_str = auctionator_shopping_list(f"Muppets {spec['label']} Raid", shop_items)
    tsm_str = tsm_shopping_string(shop_items)
    full_auct_str = auctionator_shopping_list(f"Muppets {spec['label']} Full Parse", full_items)
    return {
        "spec": spec,
        "rows": resolved_rows,
        "pick_one_boxes": pick_one_boxes,
        "shop_items": shop_items,
        "full_items": full_items,
        "core_total": core_total,
        "opt_total": opt_total,
        "auct_str": auct_str,
        "full_auct_str": full_auct_str,
        "tsm_str": tsm_str,
    }


def render_spec_consumables_widget(slug, rel_root=""):
    data = compute_spec_consumables(slug)
    if not data:
        return ""
    spec = data["spec"]
    updated = (MARKET_META.get("updatedAt") or "")[:16].replace("T", " ") + " UTC"
    auct_js = html.escape(json.dumps(data["auct_str"]), quote=True)
    full_auct_js = html.escape(json.dumps(data["full_auct_str"]), quote=True)
    tsm_js = html.escape(json.dumps(data["tsm_str"]), quote=True)

    # Render dedicated "Pick JUST ONE" boxed cards (e.g. +2% ALL Crit Elixir options!)
    boxes_html = []
    for box in data["pick_one_boxes"]:
        best_id = box["best"]["itemId"]
        b_rows = []
        for o in box["all_opts"]:
            is_best = o["itemId"] == best_id
            o_link = wh_item_link_html(o["itemId"], o["name"], rel_root)
            badge = (
                f'<span class="cheapest-pill">Cheapest · In Shopping List</span>'
                if is_best
                else ""
            )
            tr_cls = ' class="pick-one-row-best"' if is_best else ""
            b_rows.append(
                f'<tr{tr_cls}>'
                f'<td class="col-sticky col-key" data-label="Elixir">{o_link}{badge}</td>'
                f'<td class="col-wide" data-label="Effect">{html.escape(o.get("note", ""))}</td>'
                f'<td class="col-num" data-label="2h Qty" style="text-align:center">{box["qty"]}×</td>'
                f'<td class="col-num" data-label="Unit AH" style="text-align:right">{fmt_gold_html(o["copper"])}</td>'
                f'<td class="col-num" data-label="2h Total" style="text-align:right">{fmt_gold_html(o["copper"] * box["qty"])}</td>'
                f'</tr>'
            )
        boxes_html.append(f"""
        <div class="pick-one-box">
          <div class="pick-one-head">
            <span class="pick-one-badge">★ Pick JUST ONE — {html.escape(box['slot'])}</span>
            <span style="font-size:0.76rem;color:var(--text-muted);font-weight:600;">Do not stack · Cheapest auto-added to Auctionator list</span>
          </div>
          <p class="pick-one-hint">{html.escape(box['box_hint'])}</p>
          <div class="table-shell mobile-cards" style="margin:0;">
            <div class="table-wrap">
              <table class="data-table">
                <thead>
                  <tr>
                    <th class="col-sticky" style="text-align:left">Elixir Option (Pick 1 Only)</th>
                    <th class="col-wide" style="text-align:left">Stats &amp; When to Choose</th>
                    <th class="col-num" style="text-align:center">2h Qty</th>
                    <th class="col-num" style="text-align:right">Unit AH</th>
                    <th class="col-num" style="text-align:right">2h Total</th>
                  </tr>
                </thead>
                <tbody>{"".join(b_rows)}</tbody>
              </table>
            </div>
          </div>
        </div>""")

    tr_rows = []
    for r in data["rows"]:
        best = r["best"]
        b_link = wh_item_link_html(best["itemId"], best["name"], rel_root)
        badge = ""
        if r["saved"] > 0 and r["saved_vs"]:
            badge = f'<span class="cheapest-pill" title="Auto-selected cheapest equivalent buff">Cheapest · saves {fmt_gold_plain(r["saved"])}</span>'
        elif best.get("turn_in_mats"):
            badge = '<span class="turnin-pill">AH Turn-In Mats</span>'
        elif best.get("bop"):
            badge = '<span class="bop-pill">BoP / Farm</span>'
        if r["tier"] != "core":
            badge += '<span class="bop-pill" style="background:rgba(245,158,11,0.12);color:#fbbf24;border-color:rgba(245,158,11,0.3);">Situational</span>'

        alt_parts = []
        if best.get("note"):
            alt_parts.append(html.escape(best["note"]))
        if best.get("turn_in_mats"):
            m_strs = [
                f'{int(m["qty"]) * r["qty"]}× {wh_item_link_html(m["itemId"], item_name_resolved(m["itemId"], m["name"]), rel_root)} ({fmt_gold_plain(item_price_copper(m["itemId"]))})'
                for m in best["turn_in_mats"]
            ]
            row_auct = auctionator_shopping_list(f"Muppets {best['name']} Mats", r["ah_entries"])
            copy_m_btn = (
                f' <button type="button" class="btn btn-xs" style="padding:0.12rem 0.4rem;font-size:0.68rem;" onclick=\'copyText({html.escape(json.dumps(row_auct), quote=True)}, "Copied AH turn-in mats for {html.escape(best["name"])}!")\'>Copy Mats</button>'
                if row_auct
                else ""
            )
            alt_parts.append(f'<strong>AH Turn-In ({r["qty"]}×):</strong> {" + ".join(m_strs)}{copy_m_btn}')
        for a in r["alts"]:
            a_price = "BoP" if (a.get("bop") and not a.get("turn_in_mats")) else fmt_gold_plain(a["copper"])
            a_tag = " via AH mats" if a.get("turn_in_mats") else ""
            alt_parts.append(f'Alt: {wh_item_link_html(a["itemId"], a["name"], rel_root)} ({html.escape(a_price)}{a_tag})')
        alt_html = f'<span class="alt-note">{" · ".join(alt_parts)}</span>' if alt_parts else ""

        unit_html = '<span class="bop-pill">BoP</span>' if (best.get("bop") and not best.get("turn_in_mats")) else fmt_gold_html(best["copper"])
        tot_html = "—" if (best.get("bop") and not best.get("turn_in_mats")) else fmt_gold_html(r["line_cost"])
        tr_rows.append(
            f'<tr>'
            f'<td class="col-sticky col-key" data-label="Slot"><strong>{html.escape(r["slot"])}</strong></td>'
            f'<td class="col-wide" data-label="Recommended (Cheapest Equiv)">{b_link}{badge}{alt_html}</td>'
            f'<td class="col-num" data-label="2h Qty" style="text-align:center">{r["qty"]:,}×</td>'
            f'<td class="col-num" data-label="Unit AH" style="text-align:right">{unit_html}</td>'
            f'<td class="col-num" data-label="2h Total" style="text-align:right">{tot_html}</td>'
            f'</tr>'
        )

    full_btn = (
        f'<button type="button" class="btn btn-sm" onclick=\'copyText({full_auct_js}, "Copied Full Parse + Blasted Lands Auctionator List for {html.escape(spec["label"])}!")\'>Copy Full Parse (+ Blasted Lands &amp; Situational, {len(data["full_items"])} items)</button>'
        if len(data["full_items"]) > len(data["shop_items"])
        else ""
    )

    return f"""
    <section id="raid-consumables-shopping-list" class="shop-card">
      <div class="shop-head">
        <div>
          <h2 class="shop-title" style="margin:0;border:none;padding:0;">Raid Consumables &amp; Live US PvP Alliance Shopping List</h2>
          <p class="shop-sub">Every top-tier consumable, AH turn-in mat &amp; Engineering item for <strong>{html.escape(spec['label'])}</strong> · Cheapest equivalent buffs auto-selected · TSM Forever PvP US Alliance ({html.escape(updated)})</p>
        </div>
        <div class="shop-total-box">
          <div class="shop-total-pill">2h Core Raid Cost: {fmt_gold_html(data['core_total'])}</div>
        </div>
      </div>
      <p style="margin:0 0 0.65rem;font-size:0.84rem;color:var(--text-body);">{html.escape(spec.get('notes', ''))}</p>
      <div class="shop-actions">
        <button type="button" class="btn btn-primary btn-sm" onclick='copyText({auct_js}, "Copied Auctionator Shopping List for {html.escape(spec["label"])}!")'>Copy Auctionator Shopping List ({len(data['shop_items'])} items)</button>
        {full_btn}
        <button type="button" class="btn btn-sm" onclick='copyText({tsm_js}, "Copied TSM Shopping Search!")'>Copy TSM Search</button>
        <a class="btn btn-sm btn-ghost" href="{rel_root}wiki/mechanics/consumables-and-enchants.html">All 28 Specs &amp; Enchant Costs →</a>
      </div>
      <details style="margin-bottom:0.75rem;">
        <summary style="cursor:pointer;font-size:0.78rem;color:var(--text-muted);font-weight:600;">Preview Auctionator Import String (Auctionator → Shopping → Import)</summary>
        <div class="shop-preview">{html.escape(data['auct_str'])}</div>
      </details>
      {"".join(boxes_html)}
      <div class="table-shell mobile-cards">
        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th class="col-sticky" style="text-align:left">Slot</th>
                <th class="col-wide" style="text-align:left">Recommended (Cheapest Equivalent Auto-Selected)</th>
                <th class="col-num" style="text-align:center">2h Qty</th>
                <th class="col-num" style="text-align:right">Unit AH</th>
                <th class="col-num" style="text-align:right">2h Total</th>
              </tr>
            </thead>
            <tbody>{"".join(tr_rows)}</tbody>
          </table>
        </div>
      </div>
    </section>"""


def resolve_enchant_cost(entry):
    """Resolve exact reagent breakdown, live US PvP Alliance crafting cost, and AH buy list for one missing enchant."""
    by_spell = RECIPES_DATA.get("by_spell") or {}
    by_item = RECIPES_DATA.get("by_item") or {}
    manual = RECIPES_DATA.get("manual") or {}

    mats = {}
    vendor_copper = 0
    bop_note = ""
    ah_buy_items = []
    rec_link_kind = "spell"
    rec_link_id = 0
    rec_icon = "spell_holy_greaterheal"

    if entry.get("buyItemId"):
        iid = int(entry["buyItemId"])
        rec_link_kind, rec_link_id = "item", iid
        rec_icon = ICONS_MAP.get("items", {}).get(str(iid), "inv_misc_armorkit_09")
        ah_unit = item_price_copper(iid)
        # Compare finished AH price vs crafting mats if recipe exists
        craft_rec = by_item.get(str(iid))
        craft_tot = 0
        craft_mats = {}
        if craft_rec and craft_rec.get("materials"):
            for mid, q in craft_rec["materials"].items():
                craft_mats[str(mid)] = int(q)
                craft_tot += item_price_copper(mid) * int(q)
        if craft_tot > 0 and (ah_unit == 0 or craft_tot < ah_unit):
            mats = craft_mats
            total_cost = craft_tot
            bop_note = f"Craft cheaper ({fmt_gold_plain(craft_tot)}) than AH buyout ({fmt_gold_plain(ah_unit)})" if ah_unit else "Craft from mats"
        else:
            total_cost = ah_unit
            ah_buy_items = [{"itemId": iid, "name": item_name_resolved(iid, entry["rec"]), "qty": 1, "copper": ah_unit}]
            if craft_tot > 0:
                bop_note = f"Direct AH buyout ({fmt_gold_plain(ah_unit)}) beats crafting mats ({fmt_gold_plain(craft_tot)})"
    elif entry.get("manualKey") and entry["manualKey"] in manual:
        m = manual[entry["manualKey"]]
        rec_link_kind = "item" if m.get("itemId") else "spell"
        rec_link_id = int(m.get("itemId") or m.get("spellId") or 0)
        rec_icon = m.get("icon", "inv_misc_gem_02")
        mats = {str(k): int(v) for k, v in (m.get("materials") or {}).items()}
        vendor_copper = int(m.get("vendor_copper") or 0)
        bop_note = m.get("bop_note", "")
        total_cost = vendor_copper + sum(item_price_copper(mid) * q for mid, q in mats.items())
    elif entry.get("recipeSpellId"):
        sid = str(entry["recipeSpellId"])
        rec_link_kind, rec_link_id = "spell", int(sid)
        r = by_spell.get(sid) or {}
        rec_icon = r.get("icon") or "spell_holy_greaterheal"
        mats = {str(k): int(v) for k, v in (r.get("materials") or {}).items()}
        total_cost = sum(item_price_copper(mid) * q for mid, q in mats.items())
    else:
        total_cost = 0

    mat_rows = []
    if ah_buy_items:
        mat_rows = ah_buy_items
    else:
        for mid, q in mats.items():
            u = item_price_copper(mid)
            nm = item_name_resolved(mid)
            mat_rows.append({"itemId": int(mid), "name": nm, "qty": q, "copper": u, "bop": u == 0})

    return {
        "total_cost": total_cost,
        "vendor_copper": vendor_copper,
        "bop_note": bop_note,
        "mat_rows": mat_rows,
        "link_kind": rec_link_kind,
        "link_id": rec_link_id,
        "icon": rec_icon,
    }


def render_missing_enchants_widget(att, rel_root=""):
    missing = att.get("missing_enchants") or []
    if not missing:
        return ""

    rows_html = []
    agg_ah = {}  # itemId -> {itemId, name, qty, copper}
    grand_total = 0
    total_vendor = 0

    for entry in missing:
        res = resolve_enchant_cost(entry)
        grand_total += res["total_cost"]
        total_vendor += res["vendor_copper"]

        eq_html = wh_item_link_html(entry["itemId"], entry["item"], rel_root) if entry.get("itemId") else html.escape(entry.get("item", "—"))
        if res["link_id"]:
            rec_html = (
                wh_item_link_html(res["link_id"], entry["rec"], rel_root)
                if res["link_kind"] == "item"
                else wh_spell_link_html(res["link_id"], entry["rec"], rel_root, fallback_icon=res["icon"])
            )
        else:
            rec_html = html.escape(entry["rec"])

        mat_parts = []
        for mr in res["mat_rows"]:
            iid, qty, nm, u = mr["itemId"], mr["qty"], mr["name"], mr["copper"]
            if not mr.get("bop") and u > 0:
                if iid in agg_ah:
                    agg_ah[iid]["qty"] += qty
                else:
                    agg_ah[iid] = {"itemId": iid, "name": nm, "qty": qty, "copper": u}
                mat_parts.append(f'{qty}× {wh_item_link_html(iid, nm, rel_root)} ({fmt_gold_plain(u)})')
            else:
                mat_parts.append(f'{qty}× {wh_item_link_html(iid, nm, rel_root)} <span class="bop-pill">BoP</span>')
        if res["vendor_copper"]:
            mat_parts.append(f'+ {fmt_gold_plain(res["vendor_copper"])} quest fee')
        if res["bop_note"]:
            mat_parts.append(f'<span class="alt-note">{html.escape(res["bop_note"])}</span>')

        mats_cell = ", ".join(p for p in mat_parts if not p.startswith("<span class=\"alt-note")) + "".join(p for p in mat_parts if p.startswith("<span class=\"alt-note"))
        rows_html.append(
            f'<tr>'
            f'<td class="col-sticky col-key" data-label="Slot"><strong>{html.escape(entry["slot"])}</strong></td>'
            f'<td data-label="Equipped">{eq_html}<span class="alt-note" style="color:#f87171;">{html.escape(entry.get("current", "Bare"))}</span></td>'
            f'<td class="col-wide" data-label="Recommended Enchant">{rec_html}</td>'
            f'<td class="col-wide" data-label="Crafting Mats / Source">{mats_cell or "—"}</td>'
            f'<td class="col-num" data-label="Est. Cost" style="text-align:right">{fmt_gold_html(res["total_cost"])}</td>'
            f'</tr>'
        )

    shop_items = sorted(agg_ah.values(), key=lambda x: -(x["copper"] * x["qty"]))
    auct_str = auctionator_shopping_list(f"Muppets {att['name']} Missing Enchants", shop_items)
    tsm_str = tsm_shopping_string(shop_items)
    updated = (MARKET_META.get("updatedAt") or "")[:16].replace("T", " ") + " UTC"

    chips_html = "".join(
        f'<span class="reagent-chip">{it["qty"]}× {wh_item_link_html(it["itemId"], it["name"], rel_root)} {fmt_gold_html(it["copper"] * it["qty"])}</span>'
        for it in shop_items
    )

    actions_html = ""
    preview_html = ""
    if auct_str:
        auct_js = html.escape(json.dumps(auct_str), quote=True)
        tsm_js = html.escape(json.dumps(tsm_str), quote=True)
        actions_html = f"""
        <div class="shop-actions">
          <button type="button" class="btn btn-primary btn-sm" onclick='copyText({auct_js}, "Copied Missing Enchants Auctionator List for {html.escape(att["name"])}!")'>Copy Missing Enchants Auctionator List ({len(shop_items)} mats)</button>
          <button type="button" class="btn btn-sm" onclick='copyText({tsm_js}, "Copied TSM Enchant Mats Search!")'>Copy TSM Search</button>
        </div>"""
        preview_html = f"""
        <details style="margin-top:0.55rem;">
          <summary style="cursor:pointer;font-size:0.78rem;color:var(--text-muted);font-weight:600;">Consolidated AH Reagent List &amp; Auctionator Import String</summary>
          <div class="reagent-chips">{chips_html}</div>
          <div class="shop-preview">{html.escape(auct_str)}</div>
        </details>"""

    return f"""
    <section id="missing-enchants-shopping-list" class="shop-card enchant-card">
      <div class="shop-head">
        <div>
          <h2 class="shop-title" style="margin:0;border:none;padding:0;">Missing &amp; Upgrade Enchants — Crafting Cost &amp; Auctionator List ({len(missing)} Slots)</h2>
          <p class="shop-sub">Exact crafting reagents &amp; live Forever PvP US Alliance AH costs ({html.escape(updated)}) for <strong>{html.escape(att['name'])}</strong></p>
        </div>
        <div class="shop-total-box">
          <div class="shop-total-pill" style="border-color:rgba(167,139,250,0.45);background:rgba(167,139,250,0.14);color:#ddd6fe;">Total Enchant Cost: {fmt_gold_html(grand_total)}</div>
        </div>
      </div>
      {actions_html}
      <div class="table-shell mobile-cards">
        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th class="col-sticky" style="text-align:left">Slot</th>
                <th style="text-align:left">Equipped / Current</th>
                <th class="col-wide" style="text-align:left">Recommended BiS Enchant</th>
                <th class="col-wide" style="text-align:left">Reagents &amp; Source</th>
                <th class="col-num" style="text-align:right">Est. Cost</th>
              </tr>
            </thead>
            <tbody>{"".join(rows_html)}</tbody>
          </table>
        </div>
      </div>
      {preview_html}
    </section>"""


def render_consumables_hub_widget(rel_root=""):
    """Injected at top of wiki/mechanics/consumables-and-enchants.html: Live All-28-Spec Directory + Enchant Costs."""
    if not SPEC_CONSUMABLES:
        return ""
    updated = (MARKET_META.get("updatedAt") or "")[:16].replace("T", " ") + " UTC"
    spec_rows = []
    for slug in sorted(SPEC_CONSUMABLES):
        d = compute_spec_consumables(slug)
        if not d:
            continue
        sp = d["spec"]
        col = CLASS_COLORS.get(sp["class"], "#f59e0b")
        auct_js = html.escape(json.dumps(d["auct_str"]), quote=True)
        flask_row = d["rows"][0] if d["rows"] else None
        flask_html = wh_item_link_html(flask_row["best"]["itemId"], flask_row["best"]["name"], rel_root) if flask_row else "—"
        oil_row = d["rows"][1] if len(d["rows"]) > 1 else None
        oil_html = wh_item_link_html(oil_row["best"]["itemId"], oil_row["best"]["name"], rel_root) if oil_row else "—"
        spec_rows.append(
            f'<tr>'
            f'<td class="col-sticky col-key" data-label="Spec"><a style="color:{col};font-weight:800;" href="../classes/{slug}.html#raid-consumables-shopping-list">{html.escape(sp["label"])}</a></td>'
            f'<td data-label="Flask">{flask_html}</td>'
            f'<td data-label="Oil / Stone">{oil_html}</td>'
            f'<td class="col-num" data-label="2h Cost" style="text-align:right">{fmt_gold_html(d["core_total"])}</td>'
            f'<td style="text-align:right" data-label="Shopping List"><button type="button" class="btn btn-xs btn-primary" onclick=\'copyText({auct_js}, "Copied {html.escape(sp["label"])} Auctionator List!")\'>Copy Auctionator</button></td>'
            f'</tr>'
        )

    # Top Endgame Enchants Live Crafting Cost Table
    KEY_ENCHANTS = [
        ("2H Weapon", "Enchant 2H Weapon - Spellblasting (+65 SP)", {"recipeSpellId": 1219580}),
        ("Weapon", "Enchant Weapon - Crusader", {"recipeSpellId": 20034}),
        ("Weapon", "Enchant Weapon - Insight (Healer)", {"recipeSpellId": 1248757}),
        ("Weapon", "Enchant Weapon - Revelation (Caster)", {"recipeSpellId": 1248805}),
        ("2H Weapon", "Enchant 2H Weapon - Superior Impact (+9 Dmg, Feral)", {"recipeSpellId": 20030}),
        ("2H Weapon", "Enchant 2H Weapon - Agility (+25 Agi)", {"recipeSpellId": 27837}),
        ("1H Weapon", "Enchant Weapon - Spell Power (+30 SP)", {"recipeSpellId": 22749}),
        ("Off-Hand", "Enchant Off-Hand - Wisdom (+6 Int, +5 Spi)", {"recipeSpellId": 1219579}),
        ("Head / Legs", "Arcanum of Focus (+8 SP)", {"manualKey": "arcanum_focus"}),
        ("Head / Legs", "Arcanum of Rapidity (+1% Haste)", {"manualKey": "arcanum_rapidity"}),
        ("Head / Legs", "Lesser Arcanum of Voracity (+8 Agi/Str/Spi)", {"manualKey": "arcanum_voracity_agi"}),
        ("Neck", "Enchant Necklace - Spell Power (+6 SP)", {"recipeSpellId": 1249057}),
        ("Neck", "Enchant Necklace - Agility (+5 Agi)", {"recipeSpellId": 1249059}),
        ("Neck", "Enchant Necklace - Strength (+5 Str)", {"recipeSpellId": 1249019}),
        ("Neck", "Enchant Necklace - Healing Power (+11 Heal)", {"recipeSpellId": 1249058}),
        ("Back", "Enchant Cloak - Agility (+5 Agi)", {"recipeSpellId": 1219587}),
        ("Back", "Enchant Cloak - Greater Resistance (+5 All)", {"recipeSpellId": 20014}),
        ("Chest / Armor", "Enchant Chest - Greater Stats (+4 All Stats)", {"recipeSpellId": 20025}),
        ("Chest / Armor", "Mystic Rugged Armor Kit (+6 SP, +40 Armor)", {"buyItemId": 252487}),
        ("Chest / Armor", "Forceful Rugged Armor Kit (+10 AP, +40 Armor)", {"buyItemId": 252488}),
        ("Chest / Armor", "Wild Leather Armor Kit (+4 Def, +10 Stam)", {"buyItemId": 279258}),
        ("Wrist", "Enchant Bracer - Greater Spellpower (+16 SP)", {"recipeSpellId": 1220624}),
        ("Wrist", "Enchant Bracer - Superior Agility (+9 Agi)", {"recipeSpellId": 1248599}),
        ("Wrist", "Enchant Bracer - Superior Strength (+9 Str)", {"recipeSpellId": 20010}),
        ("Wrist", "Enchant Bracer - Healing Power (+24 Heal)", {"recipeSpellId": 23802}),
        ("Hands", "Enchant Gloves - Greater Agility (+10 Agi)", {"recipeSpellId": 20012}),
        ("Hands", "Enchant Gloves - Greater Strength (+10 Str)", {"recipeSpellId": 20013}),
        ("Hands", "Enchant Gloves - Minor Haste (+1% Haste)", {"recipeSpellId": 13948}),
        ("Hands", "Enchant Gloves - Holy Power (+20 Holy SP)", {"recipeSpellId": 1213622}),
        ("Hands", "Enchant Gloves - Arcane Power (+20 Arcane SP)", {"recipeSpellId": 1213626}),
        ("Feet", "Enchant Boots - Speed (+8% Run Speed)", {"recipeSpellId": 1328948}),
        ("Feet", "Enchant Boots - Greater Agility (+7 Agi)", {"recipeSpellId": 20023}),
        ("Shield", "Thorium Shield Spike", {"buyItemId": 12645}),
        ("Ranged", "SAF-T Ultra Precision Scope (+2% Crit)", {"buyItemId": 279272}),
    ]
    ench_rows = []
    for slot, name, spec_e in KEY_ENCHANTS:
        entry = {"slot": slot, "rec": name, **spec_e}
        res = resolve_enchant_cost(entry)
        link = (
            wh_item_link_html(res["link_id"], name, rel_root)
            if res["link_kind"] == "item"
            else wh_spell_link_html(res["link_id"], name, rel_root, fallback_icon=res["icon"])
        )
        shop_items = [mr for mr in res["mat_rows"] if not mr.get("bop") and mr["copper"] > 0]
        auct_str = auctionator_shopping_list(f"Muppets {name[:32]}", shop_items)
        auct_btn = (
            f'<button type="button" class="btn btn-xs" onclick=\'copyText({html.escape(json.dumps(auct_str), quote=True)}, "Copied Auctionator mats for {html.escape(name)}!")\'>Copy Mats</button>'
            if auct_str
            else "—"
        )
        mats_lbl = ", ".join(f'{mr["qty"]}× {mr["name"]}' for mr in res["mat_rows"])
        if res["vendor_copper"]:
            mats_lbl += f' + {fmt_gold_plain(res["vendor_copper"])}'
        ench_rows.append(
            f'<tr>'
            f'<td class="col-sticky col-key" data-label="Slot">{html.escape(slot)}</td>'
            f'<td class="col-wide" data-label="Enchant">{link}</td>'
            f'<td class="col-wide" data-label="Materials" style="font-size:0.78rem;color:var(--text-muted);">{html.escape(mats_lbl)}</td>'
            f'<td class="col-num" data-label="Craft Cost" style="text-align:right">{fmt_gold_html(res["total_cost"])}</td>'
            f'<td style="text-align:right" data-label="Auctionator">{auct_btn}</td>'
            f'</tr>'
        )

    return f"""
    <section id="live-spec-shopping-hub" class="shop-card">
      <div class="shop-head">
        <div>
          <h2 class="shop-title" style="margin:0;border:none;padding:0;">Live Forever PvP US (Alliance) — Spec-by-Spec Auctionator Shopping Lists</h2>
          <p class="shop-sub">TSM Public Data snapshot ({html.escape(updated)} · {MARKET_META.get('count', 0):,} live AH items) · Includes Engineering items &amp; auto-selects cheapest equivalent buffs per slot</p>
        </div>
      </div>
      <div class="table-shell mobile-cards">
        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th class="col-sticky" style="text-align:left">Spec (Click for Full Breakdown)</th>
                <th style="text-align:left">Flask</th>
                <th style="text-align:left">Weapon Oil / Stone</th>
                <th class="col-num" style="text-align:right">2h Core Cost</th>
                <th style="text-align:right">1-Click Import</th>
              </tr>
            </thead>
            <tbody>{"".join(spec_rows)}</tbody>
          </table>
        </div>
      </div>
    </section>
    <section id="live-enchant-crafting-costs" class="shop-card enchant-card">
      <div class="shop-head">
        <div>
          <h2 class="shop-title" style="margin:0;border:none;padding:0;">Endgame Enchant Crafting Costs &amp; Auctionator Mats (Forever US PvP Alliance)</h2>
          <p class="shop-sub">Live reagent crafting cost vs. direct AH buyout (Armor Kits / Scopes / Spikes) — click <strong>Copy Mats</strong> to import reagents straight into Auctionator</p>
        </div>
      </div>
      <div class="table-shell mobile-cards">
        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th class="col-sticky" style="text-align:left">Slot</th>
                <th class="col-wide" style="text-align:left">Endgame Enchant</th>
                <th class="col-wide" style="text-align:left">Materials</th>
                <th class="col-num" style="text-align:right">Live Cost</th>
                <th style="text-align:right">Auctionator</th>
              </tr>
            </thead>
            <tbody>{"".join(ench_rows)}</tbody>
          </table>
        </div>
      </div>
    </section>"""


def collect_entity_ids():
    """Scan markdown sources once to classify bare [ID] references cleanly into Wowhead items vs spells."""
    KNOWN_ITEM_IDS.clear()
    KNOWN_SPELL_IDS.clear()
    KNOWN_ENCH_IDS.clear()
    for base in (WIKI_DIR, RAIDS_DIR):
        if not base.exists():
            continue
        for p in base.rglob("*.md"):
            if "raw" in p.parts:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.finditer(r"\bitem=(\d+)", txt):
                KNOWN_ITEM_IDS.add(int(m.group(1)))
            for m in re.finditer(r"\b(?:sp|spell)=(\d+)", txt):
                KNOWN_SPELL_IDS.add(int(m.group(1)))
            for m in re.finditer(r"\b(?:ench|enchId|eff|temp)=(\d+)", txt, re.IGNORECASE):
                KNOWN_ENCH_IDS.add(int(m.group(1)))


def wh_url(kind, eid, label=""):
    sl = slugify(label) if label else ""
    return f"https://www.wowhead.com/forever/{kind}={eid}/{sl}" if sl else f"https://www.wowhead.com/forever/{kind}={eid}"


# Bracket/paren payload containing only ID specs (e.g. "item=250955 / sp=1252559", "ench=2544 / sp=22843", "sp=1305105/1302989", "270276")
_ID_TOK = r"(?:(?:buff|proc|rank)\s+)?(?:(?:item|sp|spell|ench|enchId|eff|temp)=\d{1,7}|\d{4,7}(?:/\d{4,7})*)"
_ID_SPEC = rf"{_ID_TOK}(?:\s*[/,;+]\s*{_ID_TOK})*"
_PURE_ID_RE = re.compile(rf"^{_ID_SPEC}$", re.IGNORECASE)
_BRACKET_ID_RE = re.compile(rf"\[({_ID_SPEC})\]", re.IGNORECASE)
_DBC_ONLY_RE = re.compile(r"\b(?:ench|enchId|eff|temp)=\d+", re.IGNORECASE)


def _pick_entity_id(spec):
    """Resolve an ID spec string to one canonical (wowhead_kind, id), or None if DBC-only/synthetic."""
    m_item = re.search(r"\bitem=(\d{2,7})\b", spec, re.IGNORECASE)
    if m_item:
        return ("item", int(m_item.group(1)))
    m_sp = re.search(r"\b(?:sp|spell)=(\d{2,7})\b", spec, re.IGNORECASE)
    if m_sp:
        eid = int(m_sp.group(1))
        # Also check if a bare known item ID sits alongside sp= (e.g., "13444 / sp=17531")
        for mb in re.finditer(r"(?<![=\d])(\d{4,7})(?!\d)", spec):
            bid = int(mb.group(1))
            if bid in KNOWN_ITEM_IDS and bid not in KNOWN_SPELL_IDS:
                return ("item", bid)
        return ("spell", eid) if eid >= 10 else None
    # Strip pure ench=/eff=/temp= specs without any item=/sp=
    if _DBC_ONLY_RE.search(spec):
        return None
    m_bare = re.search(r"(?<![=\d])(\d{4,7})(?!\d)", spec)
    if m_bare:
        eid = int(m_bare.group(1))
        if eid in KNOWN_ENCH_IDS and eid not in KNOWN_ITEM_IDS and eid not in KNOWN_SPELL_IDS:
            return None
        wh_k = "item" if (eid in KNOWN_ITEM_IDS and eid not in KNOWN_SPELL_IDS) else "spell"
        return (wh_k, eid)
    return None


def linkify_wowhead(text):
    """Turn [item=ID], [sp=ID], (`item=ID`), `sp=ID`, and Name [ID] into clean Wowhead Forever hyperlinks."""
    stashed = []

    def stash(val):
        stashed.append(val)
        return f"\x01WH{len(stashed) - 1}\x01"

    def mk_link(name, spec_or_kind, eid=None):
        if eid is None:
            picked = _pick_entity_id(spec_or_kind)
            if not picked:
                return name.strip()
            wh_k, eid = picked
        else:
            if eid < 10:
                return name.strip()
            k = (spec_or_kind or "").lower()
            wh_k = "item" if (k == "item" or (not k and eid in KNOWN_ITEM_IDS and eid not in KNOWN_SPELL_IDS)) else "spell"
        clean_name = name.strip()
        if not clean_name or re.match(r"^(?:sp|spell|item|id)=?$", clean_name, re.I):
            return stash(f"[Wowhead ↗]({wh_url(wh_k, eid)})")
        return stash(f"[{clean_name}]({wh_url(wh_k, eid, clean_name)})")

    # 0. Protect already-existing Markdown links `[label](url)` from being modified
    text = re.sub(r"\[[^\]]+\]\([^)]+\)", lambda m: stash(m.group(0)), text)

    # 1. Handle `` `Name` (`item|sp=ID`, ...) `` BEFORE backtick stashing
    def repl_bt_paren(m):
        name, kind, eid, rest = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        if _PURE_ID_RE.fullmatch(name.strip()):
            out = mk_link("", name)
        elif kind.lower() not in ("ench", "enchid", "eff", "temp"):
            out = mk_link(name, kind, eid)
        else:
            out = stash(f"`{name}`")
        rest_clean = re.sub(r"^\s*[,;/]\s*", "", rest).strip()
        return f"{out} ({rest_clean})" if rest_clean else out

    text = re.sub(
        r"`([^`\n\[\]]{2,56}?)`\s*\(\s*`?(item|sp|spell|ench|enchId|eff|temp)=(\d{1,7})`?([^)\n]*)\)",
        repl_bt_paren,
        text,
        flags=re.IGNORECASE,
    )

    # 2. Process EVERY backtick span once & stash so no regex ever injects Markdown links inside <code>!
    def process_backtick(m):
        inner = m.group(1)
        # Leave standalone bare ID tags like `item=2243` / `sp=11551` / `temp=2627` for outer name/paren rules
        if re.fullmatch(r"\s*(?:item|sp|spell|ench|enchId|eff|temp)=\d{1,7}\s*", inner, re.IGNORECASE):
            return m.group(0)
        # Pure named entity inside backticks: `Wizard Oil [item=20750 / sp=25121]` or `Arcanum [ench=2544 / sp=22843]`
        m_ent = re.fullmatch(rf"([^`\n\[\]]{{2,64}}?)\s+\[({_ID_SPEC})\]", inner.strip(), re.IGNORECASE)
        if m_ent:
            name, spec = m_ent.group(1).strip(), m_ent.group(2)
            picked = _pick_entity_id(spec)
            if picked:
                return mk_link(name, picked[0], picked[1])
            return stash(f"`{name}`")
        # Complex code/rotation span (e.g. `-2s Premed → 0.0s Garrote (Poised [sp=1328826])` or `+5 Agi ench=904`):
        # strip embedded raw ID brackets & DBC ench/eff/temp tokens cleanly without injecting markdown links into <code>
        cleaned = _BRACKET_ID_RE.sub("", inner)
        cleaned = re.sub(r"\s*\b(?:ench|enchId|eff|temp)=\d+\b", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*\b(?:sp|spell|item)=[0-9]{1,7}\b", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s{2,}", " ", cleaned).strip()
        cleaned = re.sub(r"\s+([),;])", r"\1", cleaned)
        return stash(f"`{cleaned}`") if cleaned else ""

    text = re.sub(r"`([^`\n]+)`", process_backtick, text)

    # 3. Strip DBC-only enchant/eff/temp/synthetic-0/1 parens & brackets outside code spans
    text = re.sub(r"\s*\(\s*(?:`?(?:ench|enchId|eff|temp)=\d+|sp=[01]`?[\s,/]*)+\)", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\(\s*`?(?:ench|enchId|eff|temp)=\d+`?\s*,\s*", "(", text, flags=re.IGNORECASE)
    text = re.sub(r",\s*`?(?:ench|enchId|eff|temp)=\d+`?", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*`?(?:ench|enchId|eff|temp)=\d+`?", "", text, flags=re.IGNORECASE)

    # Title-case proper noun phrase (1..6 words, allowing short connectors)
    PROPER = r"(?:[A-Z][A-Za-z0-9'\-:]*(?:\s+(?:of|the|in|to|and|for|on|with|by|from|vs\.?|[A-Z][A-Za-z0-9'\-:]*)){0,5})"

    def repl_wrapped_paren(m):
        pre, name, post, kind, eid, rest = m.group(1), m.group(2), m.group(3), m.group(4), int(m.group(5)), m.group(6)
        out = f"{pre}{mk_link(name, kind, eid)}{post}"
        rest_clean = re.sub(r"^\s*[,;/]\s*", "", rest).strip()
        return f"{out} ({rest_clean})" if rest_clean else out

    # 4. `**Name** (`item=ID`, ...)` and `Proper Name (`item=ID`, ...)`
    text = re.sub(
        r"(\*\*)([^*\n\[\]\x01]{2,56}?)(\*\*)\s*\(\s*`?(item|sp|spell)=(\d{1,7})`?([^)\n]*)\)",
        repl_wrapped_paren,
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        rf"()({PROPER})()\s*\(\s*`?(item|sp|spell)=(\d{{1,7}})`?([^)\n]*)\)",
        repl_wrapped_paren,
        text,
    )

    # 5. Inline space-separated backtick tag: `**Name** `item=2243`` or `Hand of Edward `item=2243``
    text = re.sub(
        r"(\*\*)([^*\n\[\]\x01]{2,56}?)(\*\*)\s+`(item|sp|spell)=(\d{1,7})`",
        lambda m: f"{m.group(1)}{mk_link(m.group(2), m.group(4), int(m.group(5)))}{m.group(3)}",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        rf"({PROPER})\s+`(item|sp|spell)=(\d{{1,7}})`",
        lambda m: mk_link(m.group(1), m.group(2), int(m.group(3))),
        text,
    )

    # 6. Bracketed ID specs after bold/proper name: `**Name** [ID_SPEC]` or `Name [ID_SPEC]`
    text = re.sub(
        rf"(\*\*)([^*\n\[\]\x01]{{2,56}}?)(\*\*)\s+\[({_ID_SPEC})\]",
        lambda m: f"{m.group(1)}{mk_link(m.group(2), m.group(4))}{m.group(3)}",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        rf"({PROPER})\s+\[({_ID_SPEC})\]",
        lambda m: mk_link(m.group(1), m.group(2)),
        text,
    )

    # 7. Remaining standalone `[ID_SPEC]`, `(`item|sp=ID`)`, or `` `item|sp=ID` ``
    text = re.sub(
        rf"\s*\(\s*`?({_ID_SPEC})`?\s*\)",
        lambda m: (f" ({mk_link('', m.group(1))})" if _pick_entity_id(m.group(1)) else ""),
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        rf"\s*\[({_ID_SPEC})\]",
        lambda m: (f" {mk_link('', m.group(1))}" if _pick_entity_id(m.group(1)) else ""),
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        r"(?<!\w)`?(item|sp|spell)=(\d{1,7})`?",
        lambda m: mk_link("", m.group(1), int(m.group(2))),
        text,
        flags=re.IGNORECASE,
    )

    # Unstash in reverse order (safe even if nested)
    for idx in range(len(stashed) - 1, -1, -1):
        text = text.replace(f"\x01WH{idx}\x01", stashed[idx])
    return text
ACTION_HEADING_RE = re.compile(r"(priority\s+(fixes|action\s+plan)|coaching\s+tips|top\s+\d*\s*fixes|action\s+plan)", re.IGNORECASE)
WIDE_HDR_RE = re.compile(r"(headline|verdict|forensic|leak|cause|note|summary|fix|driver|rule|recap|sequence|proof|detail|upgrade|finding|why|takeaway)", re.IGNORECASE)
CODE_HDR_RE = re.compile(r"^(fight|#|seg|rank|pull|id)$", re.IGNORECASE)
PARSE_HDR_RE = re.compile(r"parse", re.IGNORECASE)
GRADE_HDR_RE = re.compile(r"^grade$", re.IGNORECASE)


def parse_tier(p):
    if p is None:
        return "p-0"
    if p >= 100:
        return "p-100"
    if p >= 99:
        return "p-99"
    if p >= 95:
        return "p-95"
    if p >= 75:
        return "p-75"
    if p >= 50:
        return "p-50"
    if p >= 25:
        return "p-25"
    return "p-0"


def grade_class(g):
    ch = g.strip()[:1].upper()
    return f"g-{ch.lower()}" if ch in ("A", "B", "C", "D", "F") else ""


def slugify(text):
    s = re.sub(r"<[^>]+>", "", text)
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.lower()).strip("-")
    return s or "section"


def plain_md(text):
    s = linkify_wowhead(text)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", s).strip()


def render_inline(text):
    """Render inline Markdown (`code`, **bold**, *italic*, [link](url)) safely with Wowhead Forever auto-links."""
    text = linkify_wowhead(text)
    codes = []

    def stash_code(m):
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash_code, text)
    text = html.escape(text, quote=False)

    def repl_link(m):
        lbl, href = m.group(1), html.unescape(m.group(2))
        ext = ' target="_blank" rel="noopener"' if href.startswith(("http://", "https://")) else ""
        m_wh = re.match(r"^https://www\.wowhead\.com/forever/(item|spell)=(\d+)", href)
        if m_wh:
            ic = icon_img_html(m_wh.group(1), m_wh.group(2), CURRENT_REL_ROOT)
            if ic:
                return f'<a class="wh-link" href="{html.escape(href, quote=True)}"{ext}>{ic}{lbl}</a>'
        return f'<a href="{html.escape(href, quote=True)}"{ext}>{lbl}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)

    for idx, c in enumerate(codes):
        text = text.replace(f"\x00CODE{idx}\x00", c)
    return text


def split_table_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    # ponytail: split on unescaped pipes; sufficient for WCL pipe tables
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def format_semantic_cell(raw_cell, hdr_plain):
    """Render cell HTML with automatic WCL parse badges & opener grade pills."""
    txt = plain_md(raw_cell)
    if PARSE_HDR_RE.search(hdr_plain):
        m = re.match(r"^(\d+(?:\.\d+)?)(%?)(?:\s+avg)?$", txt, re.IGNORECASE)
        if m:
            val = float(m.group(1))
            if 0 <= val <= 100:
                return f'<span class="parse-badge {parse_tier(val)}">{html.escape(txt)}</span>'
    if GRADE_HDR_RE.match(hdr_plain):
        m = re.match(r"^([ABCDF][+-]?)$", txt)
        if m:
            gc = grade_class(m.group(1))
            return f'<span class="grade-pill {gc}">{html.escape(m.group(1))}</span>'
    return render_inline(raw_cell)


def render_table(headers, aligns, rows, table_cls=""):
    """Render an accessible, responsive desktop + mobile-card table with sticky key col & toolbar."""
    ncols = len(headers)
    nrows = len(rows)
    hdr_plains = [plain_md(h) for h in headers]

    # Analyze each column's width profile
    col_wide = [False] * ncols
    col_num = [False] * ncols
    for idx in range(ncols):
        vals = [plain_md(r[idx]) if idx < len(r) else "" for r in rows]
        max_len = max((len(v) for v in vals), default=0)
        if WIDE_HDR_RE.search(hdr_plains[idx]) or max_len > 52:
            col_wide[idx] = True
        elif max_len <= 18 and idx > 0:
            col_num[idx] = True

    # Mobile card header detection: merge short code col 0 (F1 / #1 / Seg) into col 1 title
    merge_code_into_title = (
        ncols >= 3
        and (CODE_HDR_RE.match(hdr_plains[0]) or max((len(plain_md(r[0])) for r in rows if r), default=99) <= 6)
        and not col_wide[1]
    )

    shell_classes = ["table-shell", "mobile-cards"]
    if ncols == 2:
        shell_classes.append("cols-2")
    if ncols >= 6:
        shell_classes.append("is-wide")
    if nrows >= 16 and ncols >= 8:
        shell_classes.append("is-tall")

    th_cells = []
    for idx, h in enumerate(headers):
        cls = []
        if idx == 0:
            cls.append("col-sticky")
        if col_wide[idx]:
            cls.append("col-wide")
        elif col_num[idx]:
            cls.append("col-num")
        al = aligns[idx] if idx < len(aligns) else "left"
        cls_attr = f' class="{" ".join(cls)}"' if cls else ""
        th_cells.append(f'<th{cls_attr} style="text-align:{al}">{render_inline(h)}</th>')

    tr_html = []
    for r in rows:
        # Pad row if truncated
        padded = list(r) + [""] * max(0, ncols - len(r))
        code_val = plain_md(padded[0]) if merge_code_into_title else ""
        tds = []
        for idx in range(ncols):
            c = padded[idx]
            al = aligns[idx] if idx < len(aligns) else "left"
            cls = []
            extra = f' data-label="{html.escape(hdr_plains[idx] or f"Col {idx+1}", quote=True)}"'
            if idx == 0:
                cls.extend(["col-sticky", "col-key"])
                if merge_code_into_title:
                    cls.append("m-hide-mobile")
                elif ncols >= 3:
                    cls.append("m-head")
            elif idx == 1 and merge_code_into_title:
                cls.extend(["col-key", "m-head"])
                if code_val:
                    extra += f' data-code="{html.escape(code_val, quote=True)}"'
            if col_wide[idx]:
                cls.append("col-wide")
            elif col_num[idx] and idx > (1 if merge_code_into_title else 0):
                cls.append("col-num")
            cls_attr = f' class="{" ".join(cls)}"' if cls else ""
            tds.append(f'<td{cls_attr}{extra} style="text-align:{al}">{format_semantic_cell(c, hdr_plains[idx])}</td>')
        tr_html.append(f"<tr>{''.join(tds)}</tr>")

    toolbar = ""
    if ncols >= 4:
        expand_btn = (
            '<button type="button" class="btn btn-xs btn-ghost tbl-expand-btn" onclick="toggleWideTable(this)">Expand Width</button>'
            if ncols >= 6
            else ""
        )
        hint = '<span class="tbl-scroll-hint">Scroll ↔</span>' if ncols >= 6 else ""
        toolbar = (
            f'<div class="table-toolbar">'
            f'<span>{nrows} rows · {ncols} columns</span>'
            f'<div class="table-toolbar-actions">'
            f'{hint}{expand_btn}'
            f'<button type="button" class="btn btn-xs btn-ghost tbl-view-btn" onclick="toggleCardTable(this)">Table View</button>'
            f'</div></div>'
        )

    tbl_cls_attr = f' class="{table_cls}"' if table_cls else ""
    return (
        f'<div class="{" ".join(shell_classes)}">{toolbar}'
        f'<div class="table-wrap"><table{tbl_cls_attr}>'
        f'<thead><tr>{"".join(th_cells)}</tr></thead>'
        f'<tbody>{"".join(tr_html)}</tbody></table></div></div>'
    )


def md_to_html(md_text, strip_leading_h1=False, strip_leading_wiki_quote=False):
    """Pure-stdlib Markdown renderer supporting headings, semantic tables, <details>, GFM alerts, lists & mermaid."""
    lines = md_text.replace("\r\n", "\n").split("\n")
    out = []
    toc = []
    seen_ids = {}
    i, n = 0, len(lines)
    has_mermaid = False
    has_details = False
    current_heading = ""
    seen_first_block = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Native <details> drawer block
        if stripped.lower().startswith("<details"):
            has_details = True
            open_attr = " open" if re.search(r"\bopen\b", stripped, re.IGNORECASE) else ""
            i += 1
            summary_txt = "Details"
            body_lines = []
            depth = 1
            while i < n and depth > 0:
                s_cur = lines[i].strip()
                if s_cur.lower().startswith("<details"):
                    depth += 1
                    body_lines.append(lines[i])
                elif s_cur.lower() == "</details>":
                    depth -= 1
                    if depth > 0:
                        body_lines.append(lines[i])
                elif depth == 1 and s_cur.lower().startswith("<summary>") and "</summary>" in s_cur.lower():
                    m_sum = re.match(r"^<summary>(.*?)</summary>$", s_cur, re.IGNORECASE)
                    if m_sum:
                        summary_txt = m_sum.group(1).strip()
                else:
                    body_lines.append(lines[i])
                i += 1
            inner_html, _, sub_m, _ = md_to_html("\n".join(body_lines))
            has_mermaid = has_mermaid or sub_m
            out.append(
                f'<details class="forensic-drawer"{open_attr}>'
                f'<summary>{render_inline(summary_txt)}</summary>'
                f'<div class="drawer-body">{inner_html}</div></details>'
            )
            seen_first_block = True
            continue

        # Fenced code block
        m_fence = re.match(r"^(`{3,})([\w-]*)\s*$", stripped)
        if m_fence:
            fence, lang = m_fence.group(1), m_fence.group(2).lower()
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith(fence):
                buf.append(lines[i])
                i += 1
            i += 1
            body = "\n".join(buf)
            if lang == "mermaid":
                has_mermaid = True
                out.append(f'<pre class="mermaid">{html.escape(body)}</pre>')
            else:
                clean_body = _BRACKET_ID_RE.sub("", body)
                out.append(f"<pre><code>{html.escape(clean_body)}</code></pre>")
            seen_first_block = True
            continue

        # Horizontal rule
        if re.match(r"^-{3,}\s*$", stripped):
            if seen_first_block:
                out.append("<hr/>")
            i += 1
            continue

        # Heading
        m_h = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            raw_title = m_h.group(2).strip()
            if lvl == 1 and strip_leading_h1 and not seen_first_block:
                i += 1
                continue
            rendered = render_inline(raw_title)
            plain = plain_md(raw_title)
            current_heading = plain
            base_id = slugify(plain)
            cnt = seen_ids.get(base_id, 0)
            seen_ids[base_id] = cnt + 1
            hid = base_id if cnt == 0 else f"{base_id}-{cnt}"
            if lvl in (2, 3):
                toc.append((lvl, hid, plain))
            anchor = f'<a class="anchor-link" href="#{hid}" title="Copy link to section">#</a>' if lvl >= 2 else ""
            out.append(f'<h{lvl} id="{hid}">{rendered}{anchor}</h{lvl}>')
            seen_first_block = True
            i += 1
            continue

        # Pipe table
        if "|" in stripped and i + 1 < n and re.match(r"^\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1].strip()):
            headers = split_table_row(lines[i])
            aligns_raw = split_table_row(lines[i + 1])
            aligns = []
            for a in aligns_raw:
                if a.startswith(":") and a.endswith(":"):
                    aligns.append("center")
                elif a.endswith(":"):
                    aligns.append("right")
                else:
                    aligns.append("left")
            i += 2
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(split_table_row(lines[i]))
                i += 1
            out.append(render_table(headers, aligns, rows))
            seen_first_block = True
            continue

        # Blockquote / GitHub Alert
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            joined_q = "\n".join(q_lines)
            if strip_leading_wiki_quote and not seen_first_block and "Wiki Calibration" in joined_q:
                continue
            m_al = re.match(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", q_lines[0].strip(), re.IGNORECASE)
            if m_al:
                kind = m_al.group(1).lower()
                first_rest = m_al.group(2).strip()
                body_lines = ([first_rest] if first_rest else []) + q_lines[1:]
                inner, _, _, _ = md_to_html("\n".join(body_lines))
                out.append(f'<div class="alert alert-{kind}"><div class="alert-title">{kind.upper()}</div>{inner}</div>')
            else:
                inner, _, _, _ = md_to_html(joined_q)
                out.append(f"<blockquote>{inner}</blockquote>")
            seen_first_block = True
            continue

        # Lists (unordered or ordered, supporting nested sub-items by indent)
        m_list = re.match(r"^(\s*)([-*]|\d+\.)\s+(.+)$", line)
        if m_list:
            base_indent = len(m_list.group(1))
            ordered = m_list.group(2).endswith(".")
            tag = "ol" if ordered else "ul"
            items = []
            while i < n:
                l_cur = lines[i]
                if not l_cur.strip():
                    if i + 1 < n and re.match(r"^(\s*)([-*]|\d+\.)\s+", lines[i + 1]):
                        i += 1
                        continue
                    break
                m_it = re.match(r"^(\s*)([-*]|\d+\.)\s+(.+)$", l_cur)
                if m_it and len(m_it.group(1)) == base_indent and m_it.group(2).endswith(".") == ordered:
                    items.append([m_it.group(3)])
                    i += 1
                elif items and (len(l_cur) - len(l_cur.lstrip()) > base_indent):
                    items[-1].append(l_cur[base_indent + 2 :] if len(l_cur) > base_indent + 2 else l_cur.lstrip())
                    i += 1
                else:
                    break
            is_action = ordered and base_indent == 0 and bool(ACTION_HEADING_RE.search(current_heading))
            li_out = []
            for it_lines in items:
                head = render_inline(it_lines[0])
                if is_action:
                    m_tip = re.match(r"^<strong>(.+?)</strong>:?\s+(.+)$", head)
                    if m_tip:
                        t_head = m_tip.group(1).rstrip(":")
                        t_body = m_tip.group(2)
                        t_body = re.sub(r"<strong>Proof:</strong>\s*", '<span class="tip-tag tag-proof">Proof</span>', t_body)
                        t_body = re.sub(r"<strong>Fix:</strong>\s*", '<br/><span class="tip-tag tag-fix">Fix</span>', t_body)
                        head = f'<div class="tip-head">{t_head}</div><div class="tip-body">{t_body}</div>'
                if len(it_lines) > 1:
                    sub_html, _, _, _ = md_to_html("\n".join(it_lines[1:]))
                    li_out.append(f"<li>{head}{sub_html}</li>")
                else:
                    li_out.append(f"<li>{head}</li>")
            ol_cls = ' class="action-list"' if is_action else ""
            out.append(f"<{tag}{ol_cls}>{''.join(li_out)}</{tag}>")
            seen_first_block = True
            continue

        # Paragraph (respect explicit trailing two-space breaks & separate **Label:** metadata lines)
        p_raw = [line]
        i += 1
        while i < n:
            nxt_raw = lines[i]
            nxt = nxt_raw.strip()
            if (
                not nxt
                or nxt.startswith(("#", ">", "```", "---", "<details", "</details"))
                or re.match(r"^(\s*)([-*]|\d+\.)\s+", nxt_raw)
                or ("|" in nxt and i + 1 < n and re.match(r"^\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1].strip()))
            ):
                break
            p_raw.append(nxt_raw)
            i += 1

        # Build paragraph honoring hard breaks (trailing 2 spaces) or consecutive **Key:** lines
        chunks = []
        buf_line = []
        for idx_l, raw_l in enumerate(p_raw):
            hard_br = raw_l.endswith("  ")
            s_l = raw_l.strip()
            is_meta_start = bool(re.match(r"^\*\*[^*]{2,35}:\*\*\s+", s_l))
            if idx_l > 0 and is_meta_start and buf_line:
                chunks.append(render_inline(" ".join(buf_line)))
                buf_line = [s_l]
            else:
                buf_line.append(s_l)
            if hard_br:
                chunks.append(render_inline(" ".join(buf_line)))
                buf_line = []
        if buf_line:
            chunks.append(render_inline(" ".join(buf_line)))
        joined_p = "<br/>".join(chunks)
        m_verdict = re.match(r"^<strong>Verdict:</strong>\s*(.+)$", joined_p, re.S)
        if m_verdict:
            out.append(
                f'<div class="balcony-verdict">'
                f'<span class="balcony-label">★ From the Balcony · Verdict</span>'
                f'<p>{m_verdict.group(1)}</p></div>'
            )
        else:
            out.append(f"<p>{joined_p}</p>")
        seen_first_block = True

    return "\n".join(out), toc, has_mermaid, has_details


def page_shell(title, description, rel_root, breadcrumbs_html, body_html, theme_color="#f59e0b", canonical_path="", has_mermaid=False):
    og_url = f"{SITE_BASE}/{canonical_path.lstrip('/')}" if canonical_path else f"{SITE_BASE}/"
    mermaid_js = (
        '<script type="module">'
        'import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";'
        'mermaid.initialize({ startOnLoad: true, theme: "dark" });'
        "</script>"
        if has_mermaid
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description, quote=True)}"/>
  <meta property="og:type" content="article"/>
  <meta property="og:site_name" content="MuppetAnalysis · Classic+ Forever Raid Hub"/>
  <meta property="og:title" content="{html.escape(title, quote=True)}"/>
  <meta property="og:description" content="{html.escape(description, quote=True)}"/>
  <meta property="og:url" content="{html.escape(og_url, quote=True)}"/>
  <meta name="theme-color" content="{html.escape(theme_color, quote=True)}"/>
  <link rel="icon" href="{FAVICON_DATA_URI}"/>
  <link rel="stylesheet" href="{rel_root}assets/style.css"/>
  <script>const whTooltips = {{colorLinks: false, iconizeLinks: false, renameLinks: false}};</script>
  <script src="https://wow.zamimg.com/js/tooltips.js" defer></script>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="topbar-left">
        <a class="brand" href="{rel_root}index.html">
          {MUPPET_EMBLEM_SVG}
          <span>MuppetAnalysis</span>
          <span class="brand-guild">&lt;Muppets&gt;</span>
        </a>
        <nav class="breadcrumbs" aria-label="Breadcrumb">{breadcrumbs_html}</nav>
      </div>
      <div class="topbar-actions">
        <a class="btn btn-sm btn-ghost" href="{rel_root}wiki/index.html">Wiki</a>
        <button type="button" class="btn btn-sm" onclick="copyText(window.location.href, 'Link copied!')">Copy Link</button>
      </div>
    </div>
  </header>
  <main class="container">
    <nav class="mobile-crumbs" aria-label="Breadcrumb">{breadcrumbs_html}</nav>
    {body_html}
  </main>
  <footer class="site-footer">
    <div><strong>&lt;Muppets&gt; Raid Theater</strong> · Last updated <time class="last-updated" datetime="{BUILD_ISO}" title="Built {BUILD_UTC_STR}">{html.escape(BUILD_HUMAN)}</time></div>
    <div><em>“That wasn’t half bad.” — “Nope, it was ALL bad! Now pop your flasks.”</em></div>
  </footer>
  <div id="toast" class="toast" role="status" aria-live="polite">Copied!</div>
  <script>
    function showToast(msg) {{
      const t = document.getElementById('toast');
      t.textContent = msg || 'Copied!';
      t.classList.add('show');
      clearTimeout(window.__toastTimer);
      window.__toastTimer = setTimeout(() => t.classList.remove('show'), 2200);
    }}
    function copyText(txt, msg) {{
      navigator.clipboard.writeText(txt).then(() => showToast(msg || 'Copied to clipboard!'));
    }}
    function toggleWideTable(btn) {{
      const shell = btn.closest('.table-shell');
      const layout = document.querySelector('.report-layout');
      const expanded = shell.classList.toggle('is-expanded');
      if (layout) layout.classList.toggle('wide-mode', !!document.querySelector('.table-shell.is-expanded'));
      btn.textContent = expanded ? 'Standard Width' : 'Expand Width';
    }}
    function toggleCardTable(btn) {{
      const shell = btn.closest('.table-shell');
      const cards = shell.classList.toggle('mobile-cards');
      btn.textContent = cards ? 'Table View' : 'Card View';
    }}
    function toggleAllDrawers(btn) {{
      const ds = document.querySelectorAll('.prose details.forensic-drawer');
      const anyClosed = Array.from(ds).some(d => !d.open);
      ds.forEach(d => {{ d.open = anyClosed; }});
      btn.textContent = anyClosed ? 'Collapse All Receipts' : 'Expand All Receipts';
    }}
    function openHashTarget() {{
      if (!location.hash) return;
      const el = document.getElementById(location.hash.slice(1));
      if (!el) return;
      let p = el.closest('details');
      while (p) {{ p.open = true; p = p.parentElement ? p.parentElement.closest('details') : null; }}
    }}
    function updateScrollHints() {{
      document.querySelectorAll('.table-shell').forEach(sh => {{
        const w = sh.querySelector('.table-wrap');
        if (w) sh.classList.toggle('can-scroll', w.scrollWidth > w.clientWidth + 3);
      }});
    }}
    window.addEventListener('resize', updateScrollHints);
    document.querySelectorAll('details').forEach(d => d.addEventListener('toggle', updateScrollHints));
    updateScrollHints();
    document.querySelectorAll('time.last-updated[datetime]').forEach(el => {{
      const d = new Date(el.getAttribute('datetime'));
      if (!isNaN(d)) el.textContent = d.toLocaleString(undefined, {{ month: 'short', day: 'numeric', year: 'numeric', hour: 'numeric', minute: '2-digit', timeZoneName: 'short' }});
    }});
    window.addEventListener('hashchange', openHashTarget);
    openHashTarget();
    document.querySelectorAll('.anchor-link').forEach(a => {{
      a.addEventListener('click', e => {{
        e.preventDefault();
        const url = window.location.origin + window.location.pathname + a.getAttribute('href');
        history.replaceState(null, '', a.getAttribute('href'));
        copyText(url, 'Section link copied!');
      }});
    }});
  </script>
  {mermaid_js}
</body>
</html>
"""


def fmt_mmss(sec):
    m, s = divmod(int(sec), 60)
    return f"{m}:{s:02d}"


def boss_code(short_name):
    return BOSS_CODES.get(short_name, short_name[:4])


def render_switcher_bar(sw_items, active_file):
    pills = []
    opts = []
    for href, lbl, col in sw_items:
        is_act = href == active_file
        cls = "sw-pill active" if is_act else "sw-pill"
        pills.append(f'<a class="{cls}" style="--cls-color:{col}" href="{href}">{html.escape(lbl)}</a>')
        sel = " selected" if is_act else ""
        opts.append(f'<option value="{href}"{sel}>{html.escape(lbl)}</option>')
    has_select = " has-select" if len(sw_items) > 4 else ""
    select_html = (
        f'<select class="mobile-jump" aria-label="Jump to report" onchange="if(this.value)location.href=this.value">{"".join(opts)}</select>'
        if len(sw_items) > 4
        else ""
    )
    return f'<div class="switcher-bar{has_select}"><div class="raider-switcher">{"".join(pills)}</div>{select_html}</div>'


def build_pace_widget(sc):
    if not sc or not sc.get("runs"):
        return ""
    max_tot = max(r["boss_sec"] + r["trash_sec"] + r["idle_sec"] for r in sc["runs"])
    rows_html = []
    for r in sc["runs"]:
        b, tr, idl = r["boss_sec"], r["trash_sec"], r["idle_sec"]
        wb = b / max_tot * 100
        wt = tr / max_tot * 100
        wi = idl / max_tot * 100
        lbl_b = f"<span>Boss {fmt_mmss(b)}</span>" if wb >= 14 else ""
        lbl_t = f"<span>Trash {fmt_mmss(tr)}</span>" if wt >= 13 else ""
        lbl_i = f"<span>Idle {fmt_mmss(idl)}</span>" if wi >= 13 else ""
        rows_html.append(f"""
        <div class="pace-row">
          <div class="pace-row-top">
            <div><strong>{html.escape(r['label'])}</strong> · <code>{html.escape(r['total'])}</code></div>
            <div class="pace-splits">
              <span class="s-b">Boss {fmt_mmss(b)}</span> ·
              <span class="s-t">Trash {fmt_mmss(tr)}</span> ·
              <span class="s-i">Idle {fmt_mmss(idl)}</span>
              {f" · {html.escape(r.get('note', ''))}" if r.get("note") else ""}
            </div>
          </div>
          <div class="pace-track">
            <div class="pace-seg boss" style="width:{wb:.2f}%" title="Boss Combat: {fmt_mmss(b)}">{lbl_b}</div>
            <div class="pace-seg trash" style="width:{wt:.2f}%" title="Trash Combat: {fmt_mmss(tr)}">{lbl_t}</div>
            <div class="pace-seg idle" style="width:{wi:.2f}%" title="Out-of-Combat Idle: {fmt_mmss(idl)}">{lbl_i}</div>
          </div>
        </div>""")
    return f"""
    <section class="pace-box" id="pace-vs-top10">
      <div class="pace-head">
        <h2>Raid Pace vs. Zone Speed Benchmarks</h2>
        <span class="pace-target">Target: {html.escape(sc.get('projected_next_week', ''))}</span>
      </div>
      <div class="pace-legend">
        <span><i class="legend-swatch" style="background:#dc2626"></i>Boss Combat</span>
        <span><i class="legend-swatch" style="background:#2563eb"></i>Trash Combat</span>
        <span><i class="legend-swatch" style="background:#d97706"></i>{html.escape(sc.get("idle_legend_note", "Out-of-Combat Idle"))}</span>
        <span>Top-10 Cutoff: <strong>{html.escape(sc.get('target_top10_cutoff', ''))}</strong></span>
      </div>
      {''.join(rows_html)}
    </section>"""


def build_raid_pages(raid):
    global CURRENT_REL_ROOT
    CURRENT_REL_ROOT = "../../"
    rid = raid["id"]
    out_dir = DOCS_DIR / "raids" / rid
    out_dir.mkdir(parents=True, exist_ok=True)
    rep_src_dir = RAIDS_DIR / rid / "reports"
    bosses = raid.get("bosses", [])
    attendees = raid.get("attendees", [])

    lead_lbl = raid.get("raid_lead_label", "Raid Lead & Speed Plan")
    sw_items = [("./index.html", "Raid Hub & Roster", "#f59e0b")]
    if raid.get("raid_lead_report"):
        sw_items.append((f"./{raid['raid_lead_report']}.html", lead_lbl, "#f59e0b"))
    if raid.get("master_report"):
        sw_items.append((f"./{raid['master_report']}.html", "Master Copy-Paste Sheet", "#60a5fa"))
    for att in attendees:
        if att.get("report"):
            sw_items.append((f"./{att['report']}.html", att["name"], CLASS_COLORS.get(att["class"], "#9AA6BE")))

    # Discord bulk link block for Raid Lead to paste in #raid-logs
    discord_index_lines = [
        f"**{raid['date']} · {raid['zone']} ({raid['progress']}, {raid['clear_time']}) — Raid Reviews**",
        f"- Raid Hub: {SITE_BASE}/raids/{rid}/",
    ]
    if raid.get("raid_lead_report"):
        discord_index_lines.append(f"- {lead_lbl}: {SITE_BASE}/raids/{rid}/{raid['raid_lead_report']}.html")
    for att in attendees:
        if att.get("report"):
            discord_index_lines.append(
                f"- **{att['name']}** ({att['spec']} {att['class']} · {att['boss_val']} {att['metric']}, best {att.get('best_parse', att.get('avg_parse', '—'))}%): "
                f"{SITE_BASE}/raids/{rid}/{att['report']}.html"
            )
    bulk_discord_js = json.dumps("\n".join(discord_index_lines))

    # Roster cards on Raid Hub
    roster_cards = []
    for att in attendees:
        col = CLASS_COLORS.get(att["class"], "#9AA6BE")
        avg_p = att.get("avg_parse")
        best_p = att.get("best_parse", avg_p)
        has_rep = bool(att.get("report"))

        hm_html = ""
        if att.get("boss_parses") and bosses:
            cells = []
            for b, bp in zip(bosses, att["boss_parses"]):
                bp_lbl = str(bp) if bp is not None else "—"
                bp_title = f"{b['name']}: {bp}% parse" if bp is not None else f"{b['name']}: no parse"
                cells.append(
                    f'<div class="hm-cell" title="{html.escape(bp_title, quote=True)}">'
                    f'<span class="b-short">{html.escape(boss_code(b["short"]))}</span>'
                    f'<span class="b-val {parse_tier(bp)}">{bp_lbl}</span></div>'
                )
            hm_html = f'<div class="heatmap-strip">{"".join(cells)}</div>'

        share_url = f"{SITE_BASE}/raids/{rid}/{att['report']}.html" if has_rep else ""
        dm_payload = ""
        if att.get("discord_dm") and has_rep:
            full_dm = f"{att['discord_dm']}\n\nFull breakdown: {share_url}"
            dm_payload = html.escape(json.dumps(full_dm), quote=True)

        actions_html = ""
        if has_rep:
            dm_btn = (
                f'<button type="button" class="btn btn-sm" onclick=\'copyText({dm_payload}, "Copied Discord DM for {html.escape(att["name"])}!")\'>Discord DM</button>'
                if dm_payload
                else ""
            )
            actions_html = f"""
            <div class="card-actions">
              <a class="btn btn-primary btn-sm" href="./{att['report']}.html">Open Report ({att.get('tips_count', '')} Fixes) →</a>
              <button type="button" class="btn btn-sm btn-ghost" onclick="copyText('{share_url}', 'Copied link for {html.escape(att['name'])}!')">Link</button>
              {dm_btn}
            </div>"""

        trash_str = f"{att['trash_val']} {att['metric']}" if att.get("trash_val") else (att.get("trash_rank") or "—")
        roster_cards.append(f"""
        <article class="raider-card" style="--cls-color:{col}">
          <div>
            <div class="raider-top">
              <div>
                <h3 class="raider-name">{f'<a style="color:{col}" href="./{att["report"]}.html">{html.escape(att["name"])}</a>' if has_rep else html.escape(att["name"])}</h3>
                <div class="raider-meta">{html.escape(att.get('spec',''))} {html.escape(att['class'])} · {html.escape(att.get('role',''))}{f" · {att['talents']} · ilvl {att['ilvl']}" if att.get('talents') else ""}</div>
              </div>
              <span class="parse-badge {parse_tier(avg_p)}" title="Average Boss Parse">{avg_p if avg_p is not None else '—'}</span>
            </div>
            <div class="raider-stats" style="margin-top:0.6rem;">
              <div class="r-stat"><span class="k">Boss {html.escape(att.get('metric','DPS'))}</span><span class="v">{att.get('boss_val','—')}</span></div>
              <div class="r-stat"><span class="k">Best Parse</span><span class="v {parse_tier(best_p)}">{best_p if best_p is not None else '—'}%</span></div>
              <div class="r-stat"><span class="k">Trash / Util</span><span class="v" style="font-size:0.8rem;">{html.escape(str(trash_str))}</span></div>
            </div>
          </div>
          {hm_html}
          {f'<p class="raider-headline">{render_inline(att["headline"])}</p>' if att.get("headline") else ""}
          {actions_html}
        </article>""")

    # Boss splits table using our unified responsive table renderer!
    boss_table_html = ""
    if bosses:
        b_headers = ["Fight", "Encounter", "Our Time", "#1 Speed", "Raid DPS", "Deaths"]
        b_aligns = ["left", "left", "center", "center", "right", "center"]
        b_rows = []
        for b in bosses:
            dps_str = f"{b['raid_dps']:,.1f}" if b.get("raid_dps") else "—"
            d_val = b.get("deaths", 0)
            d_str = f"**{d_val}**" if d_val else "0"
            b_rows.append([f"F{b['fight']}", b["name"], b["our_time"], b["prog_time"], dps_str, d_str])
        boss_table_html = (
            f'<section id="boss-splits"><h2 class="section-heading">Boss Kill Splits vs. #1 Speed Benchmark</h2>'
            f'{render_table(b_headers, b_aligns, b_rows, table_cls="data-table")}</section>'
        )

    lead_btns = []
    if raid.get("raid_lead_report"):
        lead_btns.append(f'<a class="btn btn-primary" href="./{raid["raid_lead_report"]}.html">{html.escape(lead_lbl)} →</a>')
    if raid.get("master_report"):
        lead_btns.append(f'<a class="btn" href="./{raid["master_report"]}.html">Master Sheet</a>')
    lead_btns.append(f'<button type="button" class="btn" onclick=\'copyText({html.escape(bulk_discord_js, quote=True)}, "Copied all Discord links!")\'>Copy All Links</button>')
    lead_btns.append(f'<a class="btn btn-ghost" href="{html.escape(raid["wcl_url"])}" target="_blank" rel="noopener">Warcraft Logs ↗</a>')

    hub_body = f"""
    {render_switcher_bar(sw_items, "./index.html")}
    <section class="hero" style="padding-top:0.4rem;">
      <div class="raid-date-row">
        <span class="date-chip">{html.escape(raid['date'])}</span>
        <span class="meta-chip">{html.escape(raid['size'])}</span>
        <span class="meta-chip">{html.escape(raid['progress'])} Bosses · {raid['wipes']} Wipes</span>
        <span class="meta-chip">Clear {html.escape(raid['clear_time'])}</span>
        <span class="meta-chip coverage">{html.escape(raid['coverage_badge'])}</span>
      </div>
      <h1>{html.escape(raid['zone'])}</h1>
      <p class="hero-sub">{html.escape(raid['summary'])}</p>
      <div class="btn-row" style="margin-top:0.9rem;">{''.join(lead_btns)}</div>
    </section>
    {build_pace_widget(raid.get("speed_comparison"))}
    <section id="attendees">
      <h2 class="section-heading">Tonight&apos;s Cast &amp; Crew ({len(attendees)} Raiders)</h2>
      <p class="section-sub">Open any Muppet for their prioritized action plan and timestamped tables, or click <strong>Discord DM</strong> for a ready-to-paste summary.</p>
      <div class="roster-grid">{''.join(roster_cards)}</div>
    </section>
    {boss_table_html}
    """

    hub_html = page_shell(
        title=f"{raid['date']} · {raid['zone']} ({raid['progress']}, {raid['clear_time']}) — MuppetAnalysis",
        description=raid["summary"],
        rel_root="../../",
        breadcrumbs_html=f'<a href="../../index.html">All Raids</a> <span class="sep">/</span> <strong>{html.escape(raid["date"])} · {html.escape(raid["zone"])}</strong>',
        body_html=hub_body,
        canonical_path=f"raids/{rid}/",
    )
    (out_dir / "index.html").write_text(hub_html, encoding="utf-8")

    # Individual markdown report pages
    att_by_rep = {a["report"]: a for a in attendees if a.get("report")}
    zone_wiki = ZONE_WIKI_SLUGS.get(raid.get("zone_id"))
    for md_path in sorted(rep_src_dir.glob("*.md")):
        rep_slug = md_path.stem
        md_raw = md_path.read_text(encoding="utf-8")
        att = att_by_rep.get(rep_slug)
        rendered_html, toc, has_mermaid, has_details = md_to_html(
            md_raw,
            strip_leading_h1=bool(att),
            strip_leading_wiki_quote=bool(att),
        )

        if att:
            col = CLASS_COLORS.get(att["class"], "#f59e0b")
            pg_title = f"{att['name']} ({att['spec']} {att['class']}) — {raid['zone']} ({raid['date']})"
            pg_desc = f"{att['boss_val']} Boss {att['metric']} (avg {att['avg_parse']}%, best {att.get('best_parse', att['avg_parse'])}%) · {plain_md(att.get('headline', ''))}"
            share_url = f"{SITE_BASE}/raids/{rid}/{rep_slug}.html"

            hm_cells = []
            if att.get("boss_parses") and bosses:
                for b, bp in zip(bosses, att["boss_parses"]):
                    bp_lbl = str(bp) if bp is not None else "—"
                    bp_title = f"{b['name']}: {bp}% parse" if bp is not None else f"{b['name']}: no parse"
                    hm_cells.append(
                        f'<div class="hm-cell" title="{html.escape(bp_title, quote=True)}">'
                        f'<span class="b-short">{html.escape(boss_code(b["short"]))}</span>'
                        f'<span class="b-val {parse_tier(bp)}">{bp_lbl}</span></div>'
                    )
            hm_strip = f'<div class="heatmap-strip">{"".join(hm_cells)}</div>' if hm_cells else ""

            spec_slug = SPEC_BRAIN_SLUGS.get((att["class"], att.get("spec", "")))
            wiki_links = []
            consumes_deep_href = "../../wiki/mechanics/consumables-and-enchants.html"
            if spec_slug:
                wiki_links.append(f'<a href="../../wiki/classes/{spec_slug}.html">{html.escape(att["spec"])} {html.escape(att["class"])} Wiki</a>')
                consumes_deep_href = f"../../wiki/classes/{spec_slug}.html#raid-consumables-shopping-list"
            wiki_links.append(f'<a href="{consumes_deep_href}"><strong>Consumables &amp; Auctionator List</strong></a>')
            wiki_links.append('<a href="../../wiki/apls/README.html">Sim APLs</a>')
            if zone_wiki:
                wiki_links.append(f'<a href="../../wiki/bosses/{zone_wiki[0]}.html">{html.escape(zone_wiki[1])}</a>')

            missing_ench_html = render_missing_enchants_widget(att, "../../")
            if missing_ench_html:
                toc.insert(0, (2, "missing-enchants-shopping-list", f"Missing Enchants ({len(att.get('missing_enchants', []))}) & Costs"))

            dm_card = ""
            if att.get("discord_dm"):
                full_dm = f"{att['discord_dm']}\n\nFull breakdown: {share_url}"
                dm_js = html.escape(json.dumps(full_dm), quote=True)
                dm_card = f"""
                <details class="dm-box">
                  <summary class="dm-box-head">
                    <div>
                      <strong style="color:#c7d2fe;font-size:0.86rem;">Discord DM Quick-Share</strong>
                      <span style="display:block;font-size:0.76rem;color:var(--text-muted);">Click to preview or copy a punchy summary straight into Discord.</span>
                    </div>
                    <div class="btn-row">
                      <button type="button" class="btn btn-primary btn-sm" onclick='event.preventDefault();copyText({dm_js}, "Copied Discord DM for {html.escape(att["name"])}!")'>Copy Discord DM</button>
                      <button type="button" class="btn btn-sm" onclick="event.preventDefault();copyText('{share_url}', 'Direct report link copied!')">Copy Link</button>
                    </div>
                  </summary>
                  <div class="dm-preview">{html.escape(full_dm)}</div>
                </details>"""

            ench_jump_btn = (
                f'<a class="btn btn-sm" href="#missing-enchants-shopping-list">Missing Enchants ({len(att.get("missing_enchants", []))}) ↓</a>'
                if missing_ench_html
                else ""
            )
            header_banner = f"""
            <section class="raider-card raider-hero" style="--cls-color:{col};margin-bottom:1rem;">
              <div class="raider-top">
                <div>
                  <div class="raid-date-row">
                    <span class="date-chip">{html.escape(raid['date'])}</span>
                    <span class="meta-chip">{html.escape(raid['zone'])} ({html.escape(raid['progress'])})</span>
                    {f'<span class="meta-chip">{html.escape(att["talents"])}</span>' if att.get("talents") else ""}
                    {f'<span class="meta-chip">ilvl {att["ilvl"]}</span>' if att.get("ilvl") else ""}
                  </div>
                  <h1 class="raider-name" style="font-size:clamp(1.3rem,2.4vw,1.65rem);margin-top:0.15rem;">{html.escape(att['name'])} — {html.escape(att['spec'])} {html.escape(att['class'])}</h1>
                </div>
                <span class="parse-badge {parse_tier(att.get('avg_parse'))}" style="font-size:0.95rem;padding:0.22rem 0.58rem;">Avg {att.get('avg_parse','—')}%</span>
              </div>
              <div class="raider-stats">
                <div class="r-stat"><span class="k">Boss {html.escape(att['metric'])}</span><span class="v">{att['boss_val']}</span></div>
                <div class="r-stat"><span class="k">Best Parse</span><span class="v {parse_tier(att.get('best_parse'))}">{att.get('best_parse','—')}%</span></div>
                <div class="r-stat"><span class="k">Trash / Util</span><span class="v">{att['trash_val'] if att.get('trash_val') else '—'} <span style="font-size:0.75rem;color:var(--text-muted);font-weight:600;">({html.escape(str(att.get('trash_rank','—')))})</span></span></div>
                <div class="r-stat"><span class="k">Active (Boss / Trash)</span><span class="v">{html.escape(att.get('active_boss','—'))} / {html.escape(att.get('active_trash','—'))}</span></div>
                <div class="r-stat"><span class="k">Deaths</span><span class="v">{att.get('deaths', 0)}</span></div>
              </div>
              {hm_strip}
              <div class="hero-footer-links hero-cta-row">
                <div class="wiki-mini-links"><span>References:</span> {' · '.join(wiki_links)}</div>
                <div class="btn-row">
                  <a class="btn btn-primary btn-sm" href="{consumes_deep_href}">Raid Consumables &amp; Auctionator List →</a>
                  {ench_jump_btn}
                </div>
              </div>
            </section>
            {dm_card}
            {missing_ench_html}"""
        else:
            col = "#f59e0b"
            first_h1 = next((l.lstrip("# ").strip() for l in md_raw.splitlines() if l.startswith("# ")), rep_slug)
            pg_title = f"{first_h1} — {raid['date']} · MuppetAnalysis"
            pg_desc = raid["summary"]
            header_banner = ""

        drawer_btn = (
            '<div style="margin-top:0.75rem;padding-top:0.65rem;border-top:1px solid var(--border);">'
            '<button type="button" class="btn btn-xs btn-ghost" style="width:100%;" onclick="toggleAllDrawers(this)">Expand All Receipts</button></div>'
            if has_details
            else ""
        )
        toc_links = "".join(
            f'<a class="toc-h{lvl}" href="#{hid}">{html.escape(lbl)}</a>' for lvl, hid, lbl in toc
        )
        toc_html = (
            f'<aside class="toc-rail"><div class="toc-title">On This Page</div>{toc_links}{drawer_btn}</aside>'
            if toc_links
            else ""
        )

        rep_body = f"""
        {render_switcher_bar(sw_items, f"./{rep_slug}.html")}
        {header_banner}
        <div class="report-layout">
          <article class="prose">{rendered_html}</article>
          {toc_html}
        </div>
        """

        rep_page = page_shell(
            title=pg_title,
            description=pg_desc,
            rel_root="../../",
            breadcrumbs_html=(
                f'<a href="../../index.html">All Raids</a> <span class="sep">/</span> '
                f'<a href="./index.html">{html.escape(raid["date"])} · {html.escape(raid["zone"])}</a> <span class="sep">/</span> '
                f'<strong>{html.escape(att["name"] if att else rep_slug.replace("-", " ").title())}</strong>'
            ),
            body_html=rep_body,
            theme_color=col,
            canonical_path=f"raids/{rid}/{rep_slug}.html",
            has_mermaid=has_mermaid,
        )
        (out_dir / f"{rep_slug}.html").write_text(rep_page, encoding="utf-8")


def build_index(raids):
    global CURRENT_REL_ROOT
    CURRENT_REL_ROOT = "./"
    att_counts = {}
    for r in raids:
        for a in r.get("attendees", []):
            key = a["slug"]
            entry = att_counts.setdefault(
                key,
                {"name": a["name"], "slug": key, "class": a["class"], "raids": 0, "reports": 0},
            )
            entry["raids"] += 1
            if a.get("report"):
                entry["reports"] += 1
            if entry["class"] == "Unknown" and a["class"] != "Unknown":
                entry["class"] = a["class"]

    sorted_atts = sorted(att_counts.values(), key=lambda x: (-x["reports"], -x["raids"], x["name"]))
    zones = sorted({r["zone"] for r in raids})

    zone_pills = ['<button type="button" class="filter-pill active" data-zone="ALL" onclick="filterZone(\'ALL\', this)">All Zones</button>']
    for z in zones:
        zone_pills.append(
            f'<button type="button" class="filter-pill" data-zone="{html.escape(z)}" onclick="filterZone({html.escape(json.dumps(z))}, this)">{html.escape(z)}</button>'
        )

    player_pills = ['<button type="button" class="filter-pill active" data-player="ALL" onclick="filterPlayer(\'ALL\', this)">All Raiders</button>']
    for p in sorted_atts:
        col = CLASS_COLORS.get(p["class"], "#9AA6BE")
        badge = f" ({p['reports']})" if p["reports"] else ""
        player_pills.append(
            f'<button type="button" class="filter-pill" data-player="{html.escape(p["slug"])}" onclick="filterPlayer(\'{html.escape(p["slug"])}\', this)">'
            f'<span class="class-dot" style="background:{col}"></span>{html.escape(p["name"])}{badge}</button>'
        )

    raid_cards_html = []
    for r in raids:
        rid = r["id"]
        att_slugs = " ".join(a["slug"] for a in r.get("attendees", []))
        chips = []
        for a in r.get("attendees", []):
            col = CLASS_COLORS.get(a["class"], "#9AA6BE")
            has_rep = bool(a.get("report"))
            p_val = a.get("avg_parse")
            metric = a.get("metric", "DPS")
            val_lbl = f"{a['boss_val']} {metric}" if a.get("boss_val") else ""
            inner = f"""
              <div>
                <span class="att-name">{html.escape(a['name'])}</span>
                <span class="att-spec">{html.escape(a.get('spec',''))} {html.escape(a['class']) if a['class'] != 'Unknown' else ''}</span>
              </div>
              <div class="att-right">
                {f'<span class="att-val">{html.escape(val_lbl)}</span>' if val_lbl else ''}
                <span class="parse-badge {parse_tier(p_val)}">{p_val if p_val is not None else '—'}</span>
              </div>"""
            if has_rep:
                chips.append(
                    f'<a class="attendee-chip" data-att="{html.escape(a["slug"])}" style="--cls-color:{col}" '
                    f'href="./raids/{rid}/{a["report"]}.html" title="Open report for {html.escape(a["name"])}">{inner}</a>'
                )
            else:
                chips.append(
                    f'<div class="attendee-chip no-report" data-att="{html.escape(a["slug"])}" style="--cls-color:{col}">{inner}</div>'
                )

        lead_link = (
            f'<a class="btn btn-sm" href="./raids/{rid}/{r["raid_lead_report"]}.html">Raid Lead Plan</a>'
            if r.get("raid_lead_report")
            else ""
        )
        raid_cards_html.append(f"""
        <section class="raid-card" data-zone="{html.escape(r['zone'])}" data-attendees="{html.escape(att_slugs)}">
          <div class="raid-card-header">
            <div>
              <div class="raid-date-row">
                <span class="date-chip">{html.escape(r['date'])}</span>
                <span class="meta-chip">{html.escape(r['size'])}</span>
                <span class="meta-chip">{html.escape(r['progress'])} · {html.escape(r['clear_time'])}</span>
                <span class="meta-chip coverage">{html.escape(r['coverage_badge'])}</span>
              </div>
              <h2 class="raid-title"><a href="./raids/{rid}/index.html">{html.escape(r['zone'])}</a></h2>
            </div>
            <div class="btn-row">
              <a class="btn btn-primary btn-sm" href="./raids/{rid}/index.html">Open Raid Hub →</a>
              {lead_link}
              <a class="btn btn-sm btn-ghost" href="{html.escape(r['wcl_url'])}" target="_blank" rel="noopener">WCL ↗</a>
            </div>
          </div>
          <p class="raid-summary">{html.escape(r['summary'])}</p>
          <div class="attendee-section-label">Cast &amp; Crew ({len(r.get('attendees', []))} Raiders — Click any Muppet for fixes &amp; logs)</div>
          <div class="attendee-chips">{''.join(chips)}</div>
        </section>""")

    latest = next((r for r in raids if r.get("speed_comparison") and r["speed_comparison"].get("runs")), None)
    hero_ctas = []
    banner_html = ""
    if latest:
        hero_ctas.append(f'<a class="btn btn-primary" href="./raids/{latest["id"]}/index.html">Latest: {html.escape(latest["zone"])} ({html.escape(latest["progress"])}) →</a>')
        if latest.get("raid_lead_report"):
            hero_ctas.append(f'<a class="btn" href="./raids/{latest["id"]}/{latest["raid_lead_report"]}.html">Raid Lead Plan</a>')
        hero_ctas.append('<a class="btn btn-ghost" href="./wiki/index.html">Forever Wiki (28 Specs)</a>')
        hero_ctas.append('<a class="btn btn-ghost" href="./wiki/meta/2026-12-30-weekly-meta.html">Weekly Top-20 Meta</a>')

        l_sc = latest["speed_comparison"]
        l_ours = l_sc["runs"][0]
        l_top1 = l_sc["runs"][-1] if l_sc["runs"][-1]["label"].startswith("#1 ") else l_sc["runs"][1]
        cutoff_parts = l_sc.get("target_top10_cutoff", "").split(" ", 1)
        cutoff_time = cutoff_parts[0]
        cutoff_sub = cutoff_parts[1].strip("()") if len(cutoff_parts) > 1 else ""
        target_main = l_sc.get("projected_next_week", "").split("|")[0].strip()
        target_sub = l_sc.get("projected_next_week", "").split("|")[1].strip() if "|" in l_sc.get("projected_next_week", "") else l_sc.get("idle_legend_note", "")

        banner_html = f"""
    <section class="speed-banner">
      <div class="marquee-bulbs">
        <span class="bulb-dots"><i></i><i></i><i></i><i></i></span>
        <span>★ Now Playing · &lt;Muppets&gt; Speedrun Showbill ★</span>
        <span class="bulb-dots"><i></i><i></i><i></i><i></i></span>
      </div>
      <div class="speed-stat">
        <span class="label">Latest {html.escape(latest['zone'])} ({html.escape(latest['date'])})</span>
        <span class="val" style="color:#fbbf24;">{html.escape(latest['clear_time'])}</span>
        <span class="sub">{html.escape(latest['progress'])}, {latest['wipes']} wipes · {fmt_mmss(l_ours['boss_sec'])} boss · {fmt_mmss(l_ours['idle_sec'])} idle</span>
      </div>
      <div class="speed-stat">
        <span class="label">Zone {latest['zone_id']} #1 Speed</span>
        <span class="val" style="color:#f87171;">{html.escape(l_top1['total'])}</span>
        <span class="sub">{html.escape(l_top1['label'])} · {html.escape(l_top1.get('note', ''))}</span>
      </div>
      <div class="speed-stat">
        <span class="label">Top-10 Cutoff</span>
        <span class="val" style="color:#60a5fa;">{html.escape(cutoff_time)}</span>
        <span class="sub">{html.escape(cutoff_sub)}</span>
      </div>
      <div class="speed-stat">
        <span class="label">Next-Reset Target</span>
        <span class="val" style="color:#4ade80;">{html.escape(target_main)}</span>
        <span class="sub">{html.escape(target_sub)}</span>
      </div>
    </section>"""
    else:
        hero_ctas.append('<a class="btn btn-primary" href="./wiki/index.html">Classic+ Forever Wiki →</a>')

    body = f"""
    <section class="hero">
      <div class="raid-date-row">
        <span class="date-chip">&lt;Muppets&gt; Guild</span>
        <span class="meta-chip">Classic+ Forever</span>
        <span class="meta-chip coverage">Top-10 Speedrun Theater</span>
        <span class="meta-chip">Updated <time class="last-updated" datetime="{BUILD_ISO}" title="Built {BUILD_UTC_STR}">{html.escape(BUILD_HUMAN)}</time></span>
      </div>
      <h1>MuppetAnalysis — Raid Theater &amp; Speedrun Hub</h1>
      <p class="guild-tagline">“It&apos;s time to play the music. It&apos;s time to pop the flasks.”</p>
      <p class="hero-sub">Timestamped 0.01s raid reviews, opener audits, and Top-10 pace tracking for <strong>&lt;Muppets&gt;</strong>—backed by our 28-spec Backstage Wiki and 52 Wowsims APLs. Pick your name below for your balcony verdict and top fixes.</p>
      <div class="btn-row" style="margin-top:0.95rem;">{''.join(hero_ctas)}</div>
    </section>

    {banner_html}

    <section class="filter-bar">
      <div class="filter-row">
        <input id="raidSearch" class="search-input" type="search" placeholder="Search raid, date, zone, or raider..." oninput="applyFilters()"/>
        <div class="pill-list" id="zonePills">{''.join(zone_pills)}</div>
      </div>
      <details class="filter-drawer">
        <summary>Filter by Raider ({len(sorted_atts)})</summary>
        <div class="pill-list" id="playerPills">{''.join(player_pills)}</div>
      </details>
    </section>

    <div id="raidList">
      {''.join(raid_cards_html)}
    </div>

    <script>
      let activeZone = 'ALL';
      let activePlayer = 'ALL';
      function filterZone(z, btn) {{
        activeZone = z;
        document.querySelectorAll('#zonePills .filter-pill').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        applyFilters();
      }}
      function filterPlayer(p, btn) {{
        activePlayer = p;
        document.querySelectorAll('#playerPills .filter-pill').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        applyFilters();
      }}
      function applyFilters() {{
        const q = document.getElementById('raidSearch').value.trim().toLowerCase();
        document.querySelectorAll('.raid-card').forEach(card => {{
          const zOk = activeZone === 'ALL' || card.dataset.zone === activeZone;
          const atts = (card.dataset.attendees || '').split(' ');
          const pOk = activePlayer === 'ALL' || atts.includes(activePlayer);
          const qOk = !q || card.textContent.toLowerCase().includes(q);
          card.style.display = (zOk && pOk && qOk) ? '' : 'none';
          card.querySelectorAll('[data-att]').forEach(ch => {{
            ch.style.outline = (activePlayer !== 'ALL' && ch.dataset.att === activePlayer) ? '2px solid #f59e0b' : '';
          }});
        }});
      }}
    </script>
    """

    idx_html = page_shell(
        title="MuppetAnalysis — Raid Archive & Top-10 Speedrun Hub",
        description="Raid-by-raid 0.01s combat-log reviews, attendee action plans, trash routing, and Top-10 speedrun tracking.",
        rel_root="./",
        breadcrumbs_html="<strong>Raid Archive</strong>",
        body_html=body,
        canonical_path="",
    )
    (DOCS_DIR / "index.html").write_text(idx_html, encoding="utf-8")


def rewrite_wiki_links(md_text):
    """Rewrite relative .md links and ./apls/<cls>/ dir links for static HTML output."""
    def repl(m):
        lbl, href = m.group(1), m.group(2)
        if href.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        parts = href.split("#", 1)
        path = parts[0]
        frag = f"#{parts[1]}" if len(parts) > 1 else ""
        if path.endswith(".md"):
            if "/raw/" in f"/{path}":
                return lbl
            path = path[:-3] + ".html"
        elif re.match(r"^(?:\./|\.\./)*apls/[^/]+/?$", path):
            prefix = path.split("apls/")[0]
            path = f"{prefix}apls/README.html"
        return f"[{lbl}]({path}{frag})"
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, md_text)


def build_wiki_index_html(out_wiki, meta_rel, nav_pills):
    """Build a crisp, searchable human-facing Wiki Hub from wiki/index.md."""
    raw = (WIKI_DIR / "index.md").read_text(encoding="utf-8")
    spec_cards = []
    classes_seen = []

    for line in raw.splitlines():
        m = re.match(
            r"^\|\s*\*\*(\w+)\*\*\s*\|\s*\[`?classes/([^`\]/]+)\.md`?\]\(\./classes/([^)]+)\.md\)\s*\|\s*\[.*?\]\(([^)]+)\)\s*\|\s*(.+?)\s*\|$",
            line.strip(),
        )
        if m:
            cls_name, slug_disp, slug_href, _apl_href, desc = m.groups()
            spec_title = slug_disp.split("-", 1)[1].replace("-", " ").title() if "-" in slug_disp else slug_disp.title()
            col = CLASS_COLORS.get(cls_name, "#f59e0b")
            if cls_name not in classes_seen:
                classes_seen.append(cls_name)
            spec_cards.append(
                f'<a class="wiki-card" data-class="{html.escape(cls_name)}" style="--cls-color:{col}" href="./classes/{slug_href}.html">'
                f'<span class="wiki-card-meta">{html.escape(cls_name)}</span>'
                f'<span class="wiki-card-title">{html.escape(spec_title)} {html.escape(cls_name)}</span>'
                f'<p class="wiki-card-desc">{html.escape(desc)}</p></a>'
            )

    pillars = [
        ("mechanics/forever-global-mechanics.html", "Server Engine", "Forever Global Mechanics", "Combat ratings, armor buckets, Spell Piercing, all 10 custom racials, raid buff/debuff matrix, and WCL quirks.", "#60a5fa"),
        ("mechanics/consumables-and-enchants.html", "Prep & BiS", "Consumables & Enchants", "Phase 1 flasks, elixirs, Well Fed foods, potions, explosives, dual-slot imbues, and verified custom enchants.", "#34d399"),
        ("bosses/hyjal-summit.html", "Zone 3002 · 20-Man", "Hyjal Summit Boss Meta", "All 13 bosses' Top-20 meta, creature-type trinket swaps, normal vs pre-clear speedrun routes, and death traps.", "#f87171"),
        ("bosses/barrow-deeps.html", "Zone 3003 · 10-Man", "The Barrow Deeps Meta", "All 9 bosses' mechanics, Top-10 speed skips, 28-spec rankings, and Umbrinoth progression guide.", "#c084fc"),
        (meta_rel, "Live WCL Snapshot", "Weekly Top-20 Meta Report", "12,257 parses across 28 specs × 22 bosses + 78 #1 deep-dives: spec tiers, trinkets, and roster strategy.", "#fbbf24"),
        ("apls/README.html", "Wowsims Forever", "52 Synced Sim APLs", "Direct mirror of live Classic+ Forever simulator rotations and builds across all 9 classes.", "#38bdf8"),
    ]
    pillar_cards = "".join(
        f'<a class="wiki-card" style="--cls-color:{col}" href="./{href}">'
        f'<span class="wiki-card-meta">{html.escape(tag)}</span>'
        f'<span class="wiki-card-title">{html.escape(title)}</span>'
        f'<p class="wiki-card-desc">{html.escape(desc)}</p></a>'
        for href, tag, title, desc, col in pillars
    )

    cls_pills = ['<button type="button" class="filter-pill active" onclick="filterWikiClass(\'ALL\', this)">All Classes (28)</button>']
    for c in sorted(classes_seen):
        col = CLASS_COLORS.get(c, "#9AA6BE")
        cls_pills.append(
            f'<button type="button" class="filter-pill" onclick="filterWikiClass({html.escape(json.dumps(c))}, this)">'
            f'<span class="class-dot" style="background:{col}"></span>{html.escape(c)}</button>'
        )

    body = f"""
    {render_switcher_bar(nav_pills, "./index.html")}
    <section class="hero" style="padding-top:0.4rem;">
      <div class="raid-date-row">
        <span class="date-chip">Patch 1.60.1</span>
        <span class="meta-chip">28 Spec Brains</span>
        <span class="meta-chip">52 Wowsims APLs</span>
        <span class="meta-chip coverage">12,257 Live Top-20 Parses</span>
      </div>
      <h1>&lt;Muppets&gt; Backstage Wiki — Classic+ Forever</h1>
      <p class="hero-sub">Compiled from Patch 1.60.1 Forever mechanics, synced <code>wowsims/forever</code> rotations, and weekly Top-20 Warcraft Logs snapshots across Hyjal Summit and The Barrow Deeps.</p>
    </section>

    <h2 class="section-heading">Core Guides &amp; Raid Meta</h2>
    <div class="wiki-pillar-grid">{pillar_cards}</div>

    <h2 class="section-heading">All 28 Spec Brains</h2>
    <section class="filter-bar">
      <div class="filter-row" style="margin-bottom:0.55rem;">
        <input id="wikiSearch" class="search-input" type="search" placeholder="Search class, spec, talent build, or mechanic..." oninput="filterWikiSpecs()"/>
      </div>
      <div class="pill-list" id="wikiClassPills">{''.join(cls_pills)}</div>
    </section>
    <div class="spec-grid" id="wikiSpecGrid">{''.join(spec_cards)}</div>

    <p style="font-size:0.8rem;color:var(--text-dim);margin-top:1.5rem;">
      Maintenance references: <a href="./SCHEMA.html">Wiki Schema</a> · <a href="./log.html">Update Log</a> · <a href="./apls/README.html">Raw APL Index</a>
    </p>

    <script>
      let wikiCls = 'ALL';
      function filterWikiClass(c, btn) {{
        wikiCls = c;
        document.querySelectorAll('#wikiClassPills .filter-pill').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        filterWikiSpecs();
      }}
      function filterWikiSpecs() {{
        const q = document.getElementById('wikiSearch').value.trim().toLowerCase();
        document.querySelectorAll('#wikiSpecGrid .wiki-card').forEach(card => {{
          const cOk = wikiCls === 'ALL' || card.dataset.class === wikiCls;
          const qOk = !q || card.textContent.toLowerCase().includes(q);
          card.style.display = (cOk && qOk) ? '' : 'none';
        }});
      }}
    </script>
    """
    pg = page_shell(
        title="Classic+ Forever Knowledge Base — MuppetAnalysis",
        description="28 Classic+ Forever spec brains, 52 synced Wowsims APLs, global mechanics, consumables, and Hyjal/Barrow Top-20 raid meta.",
        rel_root="../",
        breadcrumbs_html='<a href="../index.html">All Raids</a> <span class="sep">/</span> <strong>Forever Wiki</strong>',
        body_html=body,
        theme_color="#f59e0b",
        canonical_path="wiki/index.html",
    )
    (out_wiki / "index.html").write_text(pg, encoding="utf-8")


def build_wiki_pages():
    if not WIKI_DIR.exists():
        return 0
    out_wiki = DOCS_DIR / "wiki"
    out_wiki.mkdir(parents=True, exist_ok=True)

    if (WIKI_DIR / "apls").exists():
        for src in (WIKI_DIR / "apls").rglob("*"):
            if src.is_file() and src.name != "README.md":
                dst = out_wiki / src.relative_to(WIKI_DIR)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
    if (WIKI_DIR / "raw" / "weekly-meta").exists():
        for src in (WIKI_DIR / "raw" / "weekly-meta").glob("*.json"):
            dst = out_wiki / src.relative_to(WIKI_DIR)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

    md_files = [
        p for p in sorted(WIKI_DIR.rglob("*.md"))
        if "raw" not in p.relative_to(WIKI_DIR).parts
    ]
    latest_meta = sorted((WIKI_DIR / "meta").glob("*.md"), reverse=True)
    meta_rel = f"meta/{latest_meta[0].stem}.html" if latest_meta else "index.html"

    for md_path in md_files:
        rel = md_path.relative_to(WIKI_DIR)
        cur_rel = rel.with_suffix(".html").as_posix()
        depth = len(rel.parts)
        rel_root = "../" * depth
        rel_wiki = "./" if depth == 1 else "../" * (depth - 1)

        nav_pills = [
            (f"{rel_wiki}index.html", "Wiki Hub", "#f59e0b"),
            (f"{rel_wiki}mechanics/forever-global-mechanics.html", "Global Mechanics", "#60a5fa"),
            (f"{rel_wiki}mechanics/consumables-and-enchants.html", "Consumables & Enchants", "#34d399"),
            (f"{rel_wiki}bosses/hyjal-summit.html", "Hyjal Meta", "#f87171"),
            (f"{rel_wiki}bosses/barrow-deeps.html", "Barrow Deeps Meta", "#c084fc"),
            (f"{rel_wiki}bosses/onyxia.html", "Onyxia", "#fb923c"),
            (f"{rel_wiki}{meta_rel}", "Weekly Meta", "#fbbf24"),
            (f"{rel_wiki}apls/README.html", "52 Sim APLs", "#38bdf8"),
        ]

        if cur_rel == "index.html":
            build_wiki_index_html(out_wiki, meta_rel, nav_pills)
            continue

        out_html = out_wiki / rel.with_suffix(".html")
        out_html.parent.mkdir(parents=True, exist_ok=True)

        global CURRENT_REL_ROOT
        CURRENT_REL_ROOT = rel_root
        raw_md = rewrite_wiki_links(md_path.read_text(encoding="utf-8"))
        rendered, toc, has_mermaid, has_details = md_to_html(raw_md)
        first_h1 = next((l.lstrip("# ").strip() for l in raw_md.splitlines() if l.startswith("# ")), rel.stem)

        # Inject Spec-by-Spec Live Consumables & Auctionator Shopping List on every spec brain page!
        if rel.parts[0] == "classes" and rel.stem in SPEC_CONSUMABLES:
            shop_widget = render_spec_consumables_widget(rel.stem, rel_root)
            rendered = shop_widget + rendered
            toc.insert(0, (2, "raid-consumables-shopping-list", "Consumables & Auctionator List"))
        elif cur_rel == "mechanics/consumables-and-enchants.html":
            hub_widget = render_consumables_hub_widget(rel_root)
            rendered = hub_widget + rendered
            toc.insert(0, (2, "live-enchant-crafting-costs", "Live Enchant Crafting Costs"))
            toc.insert(0, (2, "live-spec-shopping-hub", "All 28 Specs Shopping Lists"))

        cls_key = rel.stem.split("-", 1)[0].title() if rel.parts[0] == "classes" else ""
        col = CLASS_COLORS.get(cls_key, "#f59e0b")

        active_nav = next((h for h, _, _ in nav_pills if h.endswith(cur_rel)), "")
        drawer_btn = (
            '<div style="margin-top:0.75rem;padding-top:0.65rem;border-top:1px solid var(--border);">'
            '<button type="button" class="btn btn-xs btn-ghost" style="width:100%;" onclick="toggleAllDrawers(this)">Expand All</button></div>'
            if has_details
            else ""
        )
        toc_links = "".join(
            f'<a class="toc-h{lvl}" href="#{hid}">{html.escape(lbl)}</a>' for lvl, hid, lbl in toc
        )
        toc_html = f'<aside class="toc-rail"><div class="toc-title">On This Page</div>{toc_links}{drawer_btn}</aside>' if toc_links else ""

        crumbs = (
            f'<a href="{rel_root}index.html">All Raids</a> <span class="sep">/</span> '
            f'<a href="{rel_wiki}index.html">Forever Wiki</a> <span class="sep">/</span> '
            f'<strong>{html.escape(rel.stem.replace("-", " ").title())}</strong>'
        )
        body = f"""
        {render_switcher_bar(nav_pills, active_nav)}
        <div class="report-layout">
          <article class="prose">{rendered}</article>
          {toc_html}
        </div>
        """
        pg = page_shell(
            title=f"{first_h1} — MuppetAnalysis Forever Wiki",
            description=f"Classic+ Forever reference: {first_h1}",
            rel_root=rel_root,
            breadcrumbs_html=crumbs,
            body_html=body,
            theme_color=col,
            canonical_path=f"wiki/{cur_rel}",
            has_mermaid=has_mermaid,
        )
        out_html.write_text(pg, encoding="utf-8")
    return len(md_files)


def build_all():
    collect_entity_ids()
    load_market_data()
    if DOCS_DIR.exists():
        shutil.rmtree(DOCS_DIR)
    DOCS_DIR.mkdir(parents=True)
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    shutil.copytree(ASSETS_DIR, DOCS_DIR / "assets")

    manifests = sorted(RAIDS_DIR.glob("*/raid.json"), reverse=True)
    raids = [json.loads(p.read_text(encoding="utf-8")) for p in manifests]
    for r in raids:
        build_raid_pages(r)
    build_wiki_pages()
    build_index(raids)
    return raids


def run_self_checks(raids):
    html_files = sorted(DOCS_DIR.rglob("*.html"))
    assert len(html_files) >= 16, f"Expected >=16 generated HTML pages, got {len(html_files)}"

    for hf in html_files:
        txt = hf.read_text(encoding="utf-8")
        assert "file:///" not in txt, f"Local file:// link leaked in {hf}"
        assert ">None</span>" not in txt, f"Literal None rendered in badge/span in {hf}"
        assert "&amp;amp;" not in txt and "&amp;#x27;" not in txt and "&amp;gt;" not in txt, f"Double-escaped HTML entity in {hf}"
        assert 'data-label=""' not in txt, f"Empty mobile data-label in {hf}"
        assert "UI/tool spoilers" not in txt, f"Internal phrasing leaked in {hf}"
        no_dm = re.sub(r'<(?:div|pre) class="dm-preview"[^>]*>.*?</(?:div|pre)>', "", txt, flags=re.S)
        assert "[Wowhead" not in no_dm, f"Broken nested Wowhead markdown in {hf}"
        assert "forever/[" not in no_dm, f"Broken nested Wowhead URL in {hf}"
        no_attrs = re.sub(r'(?:href|onclick)=(?:"[^"]*"|\'[^\']*\')', "", no_dm)
        m_raw = re.search(r"\b(?:item|sp|spell|ench|enchId|eff|temp)=\d+", no_attrs)
        assert not m_raw, f"Raw ID '{m_raw.group(0)}' leaked into visible HTML in {hf}"
        m_forb = FORBIDDEN_RE.search(txt)
        assert not m_forb, f"Forbidden term '{m_forb.group(0)}' found in {hf}"
        assert 'property="og:title"' in txt, f"Missing OpenGraph meta in {hf}"
        for m in re.finditer(r'href="(\.[^"#?]+\.html)', txt):
            target = (hf.parent / m.group(1)).resolve()
            assert target.exists(), f"Broken relative link {m.group(1)} in {hf} -> {target}"
        for m in re.finditer(r'src="([^"]+assets/icons/[^"]+\.jpg)"', txt):
            target = (hf.parent / m.group(1)).resolve()
            assert target.exists(), f"Broken local WoW icon {m.group(1)} in {hf} -> {target}"

    for slug in SPEC_CONSUMABLES:
        sp_html = (DOCS_DIR / "wiki" / "classes" / f"{slug}.html").read_text(encoding="utf-8")
        assert 'id="raid-consumables-shopping-list"' in sp_html, f"Missing consumables shopping list on {slug}"
        assert "Copy Auctionator Shopping List" in sp_html, f"Missing Auctionator copy button on {slug}"

    for r in raids:
        rid = r["id"]
        for att in r.get("attendees", []):
            if att.get("discord_dm") and att.get("report"):
                full_dm = f"{att['discord_dm']}\n\nFull breakdown: {SITE_BASE}/raids/{rid}/{att['report']}.html"
                assert len(full_dm) <= 2000, f"Discord DM exceeds 2000-char limit ({len(full_dm)}) for {rid}/{att['slug']}"

    print(f"SELF-CHECK PASSED: {len(html_files)} static HTML pages generated across {len(raids)} raids, 0 broken links, 0 forbidden terms.")


if __name__ == "__main__":
    built = build_all()
    if "--test" in sys.argv:
        run_self_checks(built)
    else:
        print(f"Built {len(list(DOCS_DIR.rglob('*.html')))} HTML pages into {DOCS_DIR}")
