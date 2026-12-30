#!/usr/bin/env python3
"""Zero-dependency static site generator + verifier for MuppetAnalysis.

Reads raids/*/raid.json + raids/*/reports/*.md and builds static GitHub Pages HTML into docs/.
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
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAIDS_DIR = ROOT / "raids"
WIKI_DIR = ROOT / "wiki"
ASSETS_DIR = ROOT / "assets"
DOCS_DIR = ROOT / "docs"
SITE_BASE = os.environ.get("MUPPET_BASE_URL", "https://wowrevv.github.io/MuppetAnalysis").rstrip("/")

CLASS_COLORS = {
    "Warrior": "#C79C6E",
    "Paladin": "#F58CBA",
    "Hunter": "#ABD473",
    "Rogue": "#FFF569",
    "Priest": "#FFFFFF",
    "Shaman": "#3B82F6",
    "Mage": "#69CCF0",
    "Warlock": "#9482C9",
    "Druid": "#FF7D0A",
    "Unknown": "#9AA6BE",
}

FORBIDDEN_RE = re.compile(r"\b(dbm_da|combat[-_ ]?timer|libcync|rotation\s+bot)\b", re.IGNORECASE)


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


def slugify(text):
    s = re.sub(r"<[^>]+>", "", text)
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.lower()).strip("-")
    return s or "section"


def render_inline(text):
    """Render inline Markdown (`code`, **bold**, *italic*, [link](url)) safely."""
    codes = []

    def stash_code(m):
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash_code, text)
    text = html.escape(text, quote=False)

    # Links [label](href)
    def repl_link(m):
        lbl, href = m.group(1), html.unescape(m.group(2))
        ext = ' target="_blank" rel="noopener"' if href.startswith(("http://", "https://")) else ""
        return f'<a href="{html.escape(href, quote=True)}"{ext}>{lbl}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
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


def md_to_html(md_text):
    """Pure-stdlib Markdown renderer supporting headings+anchors, pipe tables, GFM alerts, lists, code & mermaid."""
    lines = md_text.replace("\r\n", "\n").split("\n")
    out = []
    toc = []
    seen_ids = {}
    i, n = 0, len(lines)
    has_mermaid = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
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
                out.append(f"<pre><code>{html.escape(body)}</code></pre>")
            continue

        # Horizontal rule
        if re.match(r"^-{3,}\s*$", stripped):
            out.append("<hr/>")
            i += 1
            continue

        # Heading
        m_h = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            raw_title = m_h.group(2).strip()
            rendered = render_inline(raw_title)
            base_id = slugify(re.sub(r"`|[*_]", "", raw_title))
            cnt = seen_ids.get(base_id, 0)
            seen_ids[base_id] = cnt + 1
            hid = base_id if cnt == 0 else f"{base_id}-{cnt}"
            if lvl in (2, 3):
                plain = html.unescape(re.sub(r"<[^>]+>", "", rendered))
                toc.append((lvl, hid, plain))
            anchor = f'<a class="anchor-link" href="#{hid}" title="Copy link to section">#</a>' if lvl >= 2 else ""
            out.append(f"<h{lvl} id=\"{hid}\">{rendered}{anchor}</h{lvl}>")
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
            th_html = "".join(
                f'<th style="text-align:{aligns[idx] if idx < len(aligns) else "left"}">{render_inline(h)}</th>'
                for idx, h in enumerate(headers)
            )
            tr_html = []
            for r in rows:
                tds = "".join(
                    f'<td style="text-align:{aligns[idx] if idx < len(aligns) else "left"}">{render_inline(c)}</td>'
                    for idx, c in enumerate(r)
                )
                tr_html.append(f"<tr>{tds}</tr>")
            out.append(f'<div class="table-wrap"><table><thead><tr>{th_html}</tr></thead><tbody>{"".join(tr_html)}</tbody></table></div>')
            continue

        # Blockquote / GitHub Alert
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            m_al = re.match(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", q_lines[0].strip(), re.IGNORECASE)
            if m_al:
                kind = m_al.group(1).lower()
                first_rest = m_al.group(2).strip()
                body_lines = ([first_rest] if first_rest else []) + q_lines[1:]
                inner, _, _ = md_to_html("\n".join(body_lines))
                out.append(f'<div class="alert alert-{kind}"><div class="alert-title">{kind.upper()}</div>{inner}</div>')
            else:
                inner, _, _ = md_to_html("\n".join(q_lines))
                out.append(f"<blockquote>{inner}</blockquote>")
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
                if m_it and len(m_it.group(1)) == base_indent:
                    items.append([m_it.group(3)])
                    i += 1
                elif items and (len(l_cur) - len(l_cur.lstrip()) > base_indent):
                    items[-1].append(l_cur[base_indent + 2 :] if len(l_cur) > base_indent + 2 else l_cur.lstrip())
                    i += 1
                else:
                    break
            li_out = []
            for it_lines in items:
                head = render_inline(it_lines[0])
                if len(it_lines) > 1:
                    sub_html, _, _ = md_to_html("\n".join(it_lines[1:]))
                    li_out.append(f"<li>{head}{sub_html}</li>")
                else:
                    li_out.append(f"<li>{head}</li>")
            out.append(f"<{tag}>{''.join(li_out)}</{tag}>")
            continue

        # Paragraph
        p_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith(("#", ">", "```", "---"))
                or re.match(r"^(\s*)([-*]|\d+\.)\s+", lines[i])
                or ("|" in nxt and i + 1 < n and re.match(r"^\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1].strip()))
            ):
                break
            p_lines.append(nxt)
            i += 1
        out.append(f"<p>{render_inline(' '.join(p_lines))}</p>")

    return "\n".join(out), toc, has_mermaid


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
  <meta property="og:site_name" content="MuppetAnalysis · Speedrun &amp; Forensic Raid Hub"/>
  <meta property="og:title" content="{html.escape(title, quote=True)}"/>
  <meta property="og:description" content="{html.escape(description, quote=True)}"/>
  <meta property="og:url" content="{html.escape(og_url, quote=True)}"/>
  <meta name="theme-color" content="{html.escape(theme_color, quote=True)}"/>
  <link rel="stylesheet" href="{rel_root}assets/style.css"/>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div style="display:flex;align-items:center;gap:1rem;flex-wrap:wrap;">
        <a class="brand" href="{rel_root}index.html">
          <span class="brand-badge">Top-10 Speed</span>
          <span>MuppetAnalysis</span>
        </a>
        <nav class="breadcrumbs">{breadcrumbs_html}</nav>
      </div>
      <div class="btn-row">
        <a class="btn btn-sm" href="{rel_root}wiki/index.html">Forever Wiki &amp; APLs</a>
        <button class="btn btn-sm" onclick="copyText(window.location.href, 'Page link copied!')">Copy Page Link</button>
      </div>
    </div>
  </header>
  <main class="container">
    {body_html}
  </main>
  <div id="toast" class="toast">Copied!</div>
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
        rows_html.append(f"""
        <div class="pace-row">
          <div class="pace-row-top">
            <strong>{html.escape(r['label'])} — <code>{html.escape(r['total'])}</code></strong>
            <span style="color:var(--text-muted);font-size:0.8rem;">{html.escape(r.get('note', ''))}</span>
          </div>
          <div class="pace-track">
            <div class="pace-seg boss" style="width:{wb:.2f}%" title="Boss Combat: {fmt_mmss(b)}">Boss {fmt_mmss(b)}</div>
            <div class="pace-seg trash" style="width:{wt:.2f}%" title="Trash Combat: {fmt_mmss(tr)}">Trash {fmt_mmss(tr)}</div>
            <div class="pace-seg idle" style="width:{wi:.2f}%" title="Out-of-Combat Idle: {fmt_mmss(idl)}">Idle {fmt_mmss(idl)}</div>
          </div>
        </div>""")
    return f"""
    <section class="pace-box" id="pace-vs-top10">
      <div style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.5rem;">
        <h2 style="margin:0;font-size:1.2rem;">Overall Raid Pace vs. Fastest Zone Clears</h2>
        <span style="font-size:0.84rem;color:#4ade80;font-weight:700;">Next-Week Target: {html.escape(sc.get('projected_next_week', ''))}</span>
      </div>
      <div class="pace-legend">
        <span><i class="legend-swatch" style="background:#dc2626"></i>Boss Combat</span>
        <span><i class="legend-swatch" style="background:#2563eb"></i>Trash Combat</span>
        <span><i class="legend-swatch" style="background:#d97706"></i>{html.escape(sc.get("idle_legend_note", "Out-of-Combat Idle / Staging"))}</span>
        <span>Top-10 Full-Clear Cutoff: <strong>{html.escape(sc.get('target_top10_cutoff', ''))}</strong></span>
      </div>
      {''.join(rows_html)}
    </section>"""


def build_raid_pages(raid):
    rid = raid["id"]
    out_dir = DOCS_DIR / "raids" / rid
    out_dir.mkdir(parents=True, exist_ok=True)
    rep_src_dir = RAIDS_DIR / rid / "reports"
    bosses = raid.get("bosses", [])
    attendees = raid.get("attendees", [])

    # Switcher pills shared across all subpages of this raid
    sw_items = [
        ("index.html", "Raid Hub & Roster", "#f59e0b"),
    ]
    lead_lbl = raid.get("raid_lead_label", "Raid Lead & Speedrun Plan")
    if raid.get("raid_lead_report"):
        sw_items.append((f"{raid['raid_lead_report']}.html", lead_lbl, "#f59e0b"))
    if raid.get("master_report"):
        sw_items.append((f"{raid['master_report']}.html", "All-in-One Master Sheet", "#60a5fa"))
    for att in attendees:
        if att.get("report"):
            sw_items.append((f"{att['report']}.html", att["name"], CLASS_COLORS.get(att["class"], "#9AA6BE")))

    def render_switcher(active_file):
        pills = []
        for href, lbl, col in sw_items:
            cls = "sw-pill active" if href == active_file else "sw-pill"
            pills.append(f'<a class="{cls}" style="--cls-color:{col}" href="./{href}">{html.escape(lbl)}</a>')
        return f'<div class="raider-switcher">{"".join(pills)}</div>'

    # Discord bulk link block for Raid Lead to paste in #raid-logs
    discord_index_lines = [
        f"**{raid['date']} · {raid['zone']} ({raid['progress']}, {raid['clear_time']}) — Forensic Reviews & Speed Audit**",
        f"- Raid Hub & Roster: {SITE_BASE}/raids/{rid}/",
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
                bp_title = f"{bp}% parse" if bp is not None else "off-role / no parse"
                cells.append(
                    f'<div class="hm-cell" title="{html.escape(b["name"])}: {bp_title}">'
                    f'<span class="b-short">{html.escape(b["short"])}</span>'
                    f'<span class="b-val {parse_tier(bp)}">{bp_lbl}</span></div>'
                )
            hm_html = f'<div class="heatmap-strip">{"".join(cells)}</div>'

        share_url = f"{SITE_BASE}/raids/{rid}/{att['report']}.html" if has_rep else ""
        dm_payload = ""
        if att.get("discord_dm") and has_rep:
            full_dm = f"{att['discord_dm']}\n\nFull 0.01s forensic tables & breakdown: {share_url}"
            dm_payload = html.escape(json.dumps(full_dm), quote=True)

        actions_html = ""
        if has_rep:
            dm_btn = (
                f'<button class="btn btn-sm" onclick=\'copyText({dm_payload}, "Copied Discord DM for {html.escape(att["name"])}!")\'>Copy Discord DM</button>'
                if dm_payload
                else ""
            )
            actions_html = f"""
            <div class="btn-row">
              <a class="btn btn-primary btn-sm" href="./{att['report']}.html">Open {att.get('tips_count', '')} Forensic Tips →</a>
              <button class="btn btn-sm" onclick="copyText('{share_url}', 'Copied link for {html.escape(att['name'])}!')">Copy Link</button>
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
            <div class="raider-stats" style="margin-top:0.65rem;">
              <div class="r-stat"><span class="k">Boss {html.escape(att.get('metric','DPS'))}</span><span class="v">{att.get('boss_val','—')}</span></div>
              <div class="r-stat"><span class="k">Best Parse</span><span class="v {parse_tier(best_p)}">{best_p if best_p is not None else '—'}%</span></div>
              <div class="r-stat"><span class="k">Trash / Utility</span><span class="v" style="font-size:0.8rem;">{html.escape(str(trash_str))}</span></div>
            </div>
          </div>
          {hm_html}
          {f'<p class="raider-headline">{html.escape(att["headline"])}</p>' if att.get("headline") else ""}
          {actions_html}
        </article>""")

    # Boss splits table
    boss_rows = []
    for b in bosses:
        dps_str = f"{b['raid_dps']:,.1f}" if b.get("raid_dps") else "—"
        boss_rows.append(
            f"<tr><td><code>F{b['fight']}</code></td><td><strong>{html.escape(b['name'])}</strong></td>"
            f"<td><code>{html.escape(b['our_time'])}</code></td><td><code>{html.escape(b['prog_time'])}</code></td>"
            f"<td>{dps_str}</td>"
            f"<td>{b.get('deaths', 0)}</td></tr>"
        )
    boss_table_html = (
        f'<section id="boss-splits"><h2 style="font-size:1.25rem;margin-top:2rem;">Boss Kill Splits vs. #1 Speed Benchmark</h2>'
        f'<div class="table-wrap"><table class="data-table"><thead><tr><th>Fight</th><th>Encounter</th><th>Our Time</th><th>#1 Speed Time</th><th>Our Raid DPS</th><th>Deaths</th></tr></thead>'
        f'<tbody>{"".join(boss_rows)}</tbody></table></div></section>'
        if boss_rows
        else ""
    )

    lead_btns = []
    if raid.get("raid_lead_report"):
        lead_btns.append(f'<a class="btn btn-primary" href="./{raid["raid_lead_report"]}.html">{html.escape(lead_lbl)} →</a>')
    if raid.get("master_report"):
        lead_btns.append(f'<a class="btn" href="./{raid["master_report"]}.html">All-in-One Master Copy-Paste Sheet</a>')
    lead_btns.append(f'<button class="btn" onclick=\'copyText({html.escape(bulk_discord_js, quote=True)}, "Copied all Discord links!")\'>Copy All Discord Share Links</button>')
    lead_btns.append(f'<a class="btn" href="{html.escape(raid["wcl_url"])}" target="_blank" rel="noopener">Original Warcraft Logs ↗</a>')

    hub_body = f"""
    {render_switcher("index.html")}
    <section class="hero" style="padding-top:0.8rem;">
      <div class="raid-date-row">
        <span class="date-chip">{html.escape(raid['date'])}</span>
        <span class="meta-chip">{html.escape(raid['size'])}</span>
        <span class="meta-chip">{html.escape(raid['progress'])} Bosses · {raid['wipes']} Wipes</span>
        <span class="meta-chip">Clear: {html.escape(raid['clear_time'])}</span>
        <span class="meta-chip coverage">{html.escape(raid['coverage_badge'])}</span>
      </div>
      <h1>{html.escape(raid['zone'])} — Raid Analysis &amp; Attendee Reports</h1>
      <p class="hero-sub">{html.escape(raid['summary'])}</p>
      <div class="btn-row" style="margin-top:1.1rem;">{''.join(lead_btns)}</div>
    </section>
    {build_pace_widget(raid.get("speed_comparison"))}
    <section id="attendees">
      <h2 style="font-size:1.3rem;margin:1.5rem 0 0.4rem;">Attendee Forensic Reports ({len(attendees)} Raiders)</h2>
      <p style="color:var(--text-muted);font-size:0.9rem;margin-top:0;">Click any raider for their full 0.01s timestamped breakdown, or click <strong>Copy Discord DM</strong> to grab their ready-to-send summary + direct link.</p>
      <div class="roster-grid">{''.join(roster_cards)}</div>
    </section>
    {boss_table_html}
    """

    hub_html = page_shell(
        title=f"{raid['date']} · {raid['zone']} ({raid['progress']}, {raid['clear_time']}) — MuppetAnalysis",
        description=raid["summary"],
        rel_root="../../",
        breadcrumbs_html=f'<a href="../../index.html">All Raids</a> <span>/</span> <strong>{html.escape(raid["date"])} · {html.escape(raid["zone"])}</strong>',
        body_html=hub_body,
        canonical_path=f"raids/{rid}/",
    )
    (out_dir / "index.html").write_text(hub_html, encoding="utf-8")

    # Build individual markdown report pages (each attendee report + raid-lead + master-summary)
    att_by_rep = {a["report"]: a for a in attendees if a.get("report")}
    for md_path in sorted(rep_src_dir.glob("*.md")):
        rep_slug = md_path.stem
        md_raw = md_path.read_text(encoding="utf-8")
        rendered_html, toc, has_mermaid = md_to_html(md_raw)
        att = att_by_rep.get(rep_slug)

        if att:
            col = CLASS_COLORS.get(att["class"], "#f59e0b")
            pg_title = f"{att['name']} ({att['spec']} {att['class']}) — {raid['zone']} ({raid['date']})"
            pg_desc = f"{att['boss_val']} Boss {att['metric']} (avg {att['avg_parse']}%, best {att.get('best_parse', att['avg_parse'])}%) · {att.get('headline', '')}"
            share_url = f"{SITE_BASE}/raids/{rid}/{rep_slug}.html"

            hm_cells = []
            if att.get("boss_parses") and bosses:
                for b, bp in zip(bosses, att["boss_parses"]):
                    bp_lbl = str(bp) if bp is not None else "—"
                    hm_cells.append(
                        f'<div class="hm-cell"><span class="b-short">{html.escape(b["short"])}</span>'
                        f'<span class="b-val {parse_tier(bp)}">{bp_lbl}</span></div>'
                    )
            hm_strip = f'<div class="heatmap-strip" style="margin-top:0.8rem;">{"".join(hm_cells)}</div>' if hm_cells else ""

            dm_card = ""
            if att.get("discord_dm"):
                full_dm = f"{att['discord_dm']}\n\nFull 0.01s forensic tables & breakdown: {share_url}"
                dm_js = html.escape(json.dumps(full_dm), quote=True)
                dm_card = f"""
                <details class="dm-box">
                  <summary class="dm-box-head" style="cursor:pointer;list-style:none;">
                    <div>
                      <strong style="color:#c7d2fe;">Discord Quick-Share Coaching Message ({att.get('tips_count', '9+')} Tips + Link)</strong>
                      <span style="display:block;font-size:0.79rem;color:var(--text-muted);">Click to preview or copy straight into a Discord DM — zero UI/tool spoilers.</span>
                    </div>
                    <div class="btn-row">
                      <button type="button" class="btn btn-primary btn-sm" onclick='event.preventDefault();copyText({dm_js}, "Copied Discord DM for {html.escape(att["name"])}!")'>Copy Discord DM</button>
                      <button type="button" class="btn btn-sm" onclick="event.preventDefault();copyText('{share_url}', 'Direct report link copied!')">Copy Direct Link</button>
                    </div>
                  </summary>
                  <div class="dm-preview">{html.escape(full_dm)}</div>
                </details>"""

            header_banner = f"""
            <div class="raider-card" style="--cls-color:{col};margin-bottom:1.1rem;">
              <div class="raider-top">
                <div>
                  <div class="raid-date-row">
                    <span class="date-chip">{html.escape(raid['date'])}</span>
                    <span class="meta-chip">{html.escape(raid['zone'])} ({html.escape(raid['progress'])})</span>
                    {f'<span class="meta-chip">Talents {html.escape(att["talents"])}</span>' if att.get("talents") else ""}
                    {f'<span class="meta-chip">ilvl {att["ilvl"]}</span>' if att.get("ilvl") else ""}
                  </div>
                  <h2 class="raider-name" style="font-size:1.5rem;margin-top:0.2rem;">{html.escape(att['name'])} — {html.escape(att['spec'])} {html.escape(att['class'])}</h2>
                </div>
                <span class="parse-badge {parse_tier(att.get('avg_parse'))}" style="font-size:1rem;padding:0.25rem 0.6rem;">Avg {att.get('avg_parse','—')}%</span>
              </div>
              <div class="raider-stats" style="grid-template-columns:repeat(auto-fit,minmax(130px,1fr));">
                <div class="r-stat"><span class="k">Boss {html.escape(att['metric'])}</span><span class="v">{att['boss_val']}</span></div>
                <div class="r-stat"><span class="k">Best Boss Parse</span><span class="v {parse_tier(att.get('best_parse'))}">{att.get('best_parse','—')}%</span></div>
                <div class="r-stat"><span class="k">Trash Output</span><span class="v">{att['trash_val'] if att.get('trash_val') else '—'} ({html.escape(str(att.get('trash_rank','—')))})</span></div>
                <div class="r-stat"><span class="k">Active (Boss / Trash)</span><span class="v">{html.escape(att.get('active_boss','—'))} / {html.escape(att.get('active_trash','—'))}</span></div>
                <div class="r-stat"><span class="k">Deaths</span><span class="v">{att.get('deaths', 0)}</span></div>
              </div>
              {hm_strip}
            </div>
            {dm_card}"""
        else:
            col = "#f59e0b"
            first_h1 = next((l.lstrip("# ").strip() for l in md_raw.splitlines() if l.startswith("# ")), rep_slug)
            pg_title = f"{first_h1} — {raid['date']} · MuppetAnalysis"
            pg_desc = raid["summary"]
            header_banner = ""

        toc_links = "".join(
            f'<a class="toc-h{lvl}" href="#{hid}">{html.escape(lbl)}</a>' for lvl, hid, lbl in toc
        )
        toc_html = f'<aside class="toc-rail"><div class="toc-title">On This Page</div>{toc_links}</aside>' if toc_links else ""

        rep_body = f"""
        {render_switcher(f"{rep_slug}.html")}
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
                f'<a href="../../index.html">All Raids</a> <span>/</span> '
                f'<a href="./index.html">{html.escape(raid["date"])} · {html.escape(raid["zone"])}</a> <span>/</span> '
                f'<strong>{html.escape(att["name"] if att else rep_slug.replace("-", " ").title())}</strong>'
            ),
            body_html=rep_body,
            theme_color=col,
            canonical_path=f"raids/{rid}/{rep_slug}.html",
            has_mermaid=has_mermaid,
        )
        (out_dir / f"{rep_slug}.html").write_text(rep_page, encoding="utf-8")


def build_index(raids):
    # Aggregate unique attendees across all raids (prioritizing players with full reports)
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

    zone_pills = ['<button class="filter-pill active" data-zone="ALL" onclick="filterZone(\'ALL\', this)">All Zones</button>']
    for z in zones:
        zone_pills.append(
            f'<button class="filter-pill" data-zone="{html.escape(z)}" onclick="filterZone({html.escape(json.dumps(z))}, this)">{html.escape(z)}</button>'
        )

    player_pills = ['<button class="filter-pill active" data-player="ALL" onclick="filterPlayer(\'ALL\', this)">All Raiders</button>']
    for p in sorted_atts:
        col = CLASS_COLORS.get(p["class"], "#9AA6BE")
        badge = f" ({p['reports']})" if p["reports"] else ""
        player_pills.append(
            f'<button class="filter-pill" data-player="{html.escape(p["slug"])}" onclick="filterPlayer(\'{html.escape(p["slug"])}\', this)">'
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
            val_lbl = f"{a['boss_val']}" if a.get("boss_val") else ""
            inner = f"""
              <div>
                <span class="att-name">{html.escape(a['name'])}{' ↗' if has_rep else ''}</span>
                <span class="att-spec">{html.escape(a.get('spec',''))} {html.escape(a['class']) if a['class'] != 'Unknown' else ''}</span>
              </div>
              <div class="att-right">
                {f'<span class="att-val">{html.escape(val_lbl)}</span>' if val_lbl else ''}
                <span class="parse-badge {parse_tier(p_val)}">{p_val if p_val is not None else '—'}</span>
              </div>"""
            if has_rep:
                chips.append(
                    f'<a class="attendee-chip" data-att="{html.escape(a["slug"])}" style="--cls-color:{col}" '
                    f'href="./raids/{rid}/{a["report"]}.html" title="Open full forensic report for {html.escape(a["name"])}">{inner}</a>'
                )
            else:
                chips.append(
                    f'<div class="attendee-chip no-report" data-att="{html.escape(a["slug"])}" style="--cls-color:{col}" '
                    f'title="Logged attendee (no individual spotlight generated for this raid)">{inner}</div>'
                )

        lead_link = (
            f'<a class="btn" href="./raids/{rid}/{r["raid_lead_report"]}.html">Raid Lead &amp; Speed Plan</a>'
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
              <a class="btn btn-primary" href="./raids/{rid}/index.html">Open Raid Hub →</a>
              {lead_link}
              <a class="btn" href="{html.escape(r['wcl_url'])}" target="_blank" rel="noopener">WCL Log ↗</a>
            </div>
          </div>
          <p class="raid-summary">{html.escape(r['summary'])}</p>
          <div class="attendee-section-label">Attendees ({len(r.get('attendees', []))} Raiders — Click Any Glowing Raider for Direct Forensic Report)</div>
          <div class="attendee-chips">{''.join(chips)}</div>
        </section>""")

    latest = next((r for r in raids if r.get("speed_comparison") and r["speed_comparison"].get("runs")), None)
    if latest:
        l_sc = latest["speed_comparison"]
        l_ours = l_sc["runs"][0]
        l_top1 = l_sc["runs"][-1] if l_sc["runs"][-1]["label"].startswith("#1 ") else l_sc["runs"][1]
        banner_html = f"""
    <section class="speed-banner">
      <div class="speed-stat">
        <div class="label">Latest {html.escape(latest['zone'])} Pace ({html.escape(latest['date'])})</div>
        <div class="val" style="color:#fbbf24;">{html.escape(latest['clear_time'])} <span style="font-size:0.85rem;color:var(--text-muted);">({html.escape(latest['progress'])}, {latest['wipes']} Wipes)</span></div>
        <div class="sub">{fmt_mmss(l_ours['boss_sec'])} Boss · {fmt_mmss(l_ours['trash_sec'])} Trash · {fmt_mmss(l_ours['idle_sec'])} Idle</div>
      </div>
      <div class="speed-stat">
        <div class="label">Zone {latest['zone_id']} #1 Speed Benchmark</div>
        <div class="val" style="color:#f87171;">{html.escape(l_top1['total'])} <span style="font-size:0.85rem;color:var(--text-muted);">({html.escape(l_top1['label'])})</span></div>
        <div class="sub">{html.escape(l_top1.get('note', ''))}</div>
      </div>
      <div class="speed-stat">
        <div class="label">Zone {latest['zone_id']} Top-10 Speed Cutoff</div>
        <div class="val" style="color:#60a5fa;">{html.escape(l_sc.get('target_top10_cutoff', '').split(' ')[0])} <span style="font-size:0.85rem;color:var(--text-muted);">{html.escape(' '.join(l_sc.get('target_top10_cutoff', '').split(' ')[1:]))}</span></div>
        <div class="sub">Any clean {html.escape(latest['progress'])} under cutoff claims Top 10!</div>
      </div>
      <div class="speed-stat">
        <div class="label">Our Projected Next-Reset Target</div>
        <div class="val" style="color:#4ade80;font-size:1.15rem;">{html.escape(l_sc.get('projected_next_week', ''))}</div>
        <div class="sub">{html.escape(l_sc.get('idle_legend_note', ''))}</div>
      </div>
    </section>"""
    else:
        banner_html = ""

    body = f"""
    <section class="hero">
      <div class="raid-date-row">
        <span class="date-chip">Classic+ Forever</span>
        <span class="meta-chip">0.01s Combat-Log Forensics</span>
        <span class="meta-chip coverage">Goal: Top-10 Zone Speed Leaderboard</span>
      </div>
      <h1>MuppetAnalysis — Raid Archive &amp; Speedrun Intelligence</h1>
      <p class="hero-sub">Every raid indexed by date and attendees — backed by our 28-spec Classic+ Forever Wiki, 52 synced Wowsims APLs, and weekly Top-20 boss meta. Click your name on any raid card for your 0.01s forensic review and opener audit.</p>
      <div class="btn-row" style="margin-top:1rem;">
        <a class="btn btn-primary" href="./wiki/index.html">Classic+ Forever Wiki (28 Specs) →</a>
        <a class="btn" href="./wiki/apls/README.html">52 Wowsims APLs</a>
        <a class="btn" href="./wiki/bosses/hyjal-summit.html">Hyjal Top-20 Meta</a>
        <a class="btn" href="./wiki/bosses/barrow-deeps.html">Barrow Deeps Meta</a>
        <a class="btn" href="./wiki/meta/2026-12-30-weekly-meta.html">Weekly Top-20 Report</a>
      </div>
    </section>

    {banner_html}

    <section class="filter-bar">
      <div class="filter-row">
        <input id="raidSearch" class="search-input" type="search" placeholder="Filter by raid date, zone, boss, or raider name..." oninput="applyFilters()"/>
        <div class="pill-list" id="zonePills">{''.join(zone_pills)}</div>
      </div>
      <div class="pill-list" id="playerPills">{''.join(player_pills)}</div>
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
        description="Raid-by-raid 0.01s combat-log forensics, attendee coaching reports, trash skip routing, and Top-10 speedrun tracking.",
        rel_root="./",
        breadcrumbs_html="<strong>Raid Archive (By Date &amp; Attendees)</strong>",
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
            path = path[:-3] + ".html"
        elif re.match(r"^(?:\./|\.\./)*apls/[^/]+/?$", path):
            prefix = path.split("apls/")[0]
            path = f"{prefix}apls/README.html"
        return f"[{lbl}]({path}{frag})"
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, md_text)


def build_wiki_pages():
    if not WIKI_DIR.exists():
        return 0
    out_wiki = DOCS_DIR / "wiki"
    out_wiki.mkdir(parents=True, exist_ok=True)

    # Copy raw APLs & weekly meta JSONs so direct links work on GitHub Pages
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
        out_html = out_wiki / rel.with_suffix(".html")
        out_html.parent.mkdir(parents=True, exist_ok=True)
        depth = len(rel.parts)  # 1 for wiki/index.md -> rel_root="../", 2 for wiki/classes/x.md -> "../../"
        rel_root = "../" * depth
        rel_wiki = "./" if depth == 1 else "../" * (depth - 1)

        raw_md = rewrite_wiki_links(md_path.read_text(encoding="utf-8"))
        rendered, toc, has_mermaid = md_to_html(raw_md)
        first_h1 = next((l.lstrip("# ").strip() for l in raw_md.splitlines() if l.startswith("# ")), rel.stem)

        # Class color accent for spec brains
        cls_key = rel.stem.split("-", 1)[0].title() if rel.parts[0] == "classes" else ""
        col = CLASS_COLORS.get(cls_key, "#f59e0b")

        nav_pills = [
            (f"{rel_wiki}index.html", "Wiki Catalog", "#f59e0b"),
            (f"{rel_wiki}mechanics/forever-global-mechanics.html", "Global Mechanics", "#60a5fa"),
            (f"{rel_wiki}mechanics/consumables-and-enchants.html", "Consumables & Enchants", "#34d399"),
            (f"{rel_wiki}bosses/hyjal-summit.html", "Hyjal Top-20 Meta", "#f87171"),
            (f"{rel_wiki}bosses/barrow-deeps.html", "Barrow Deeps Meta", "#c084fc"),
            (f"{rel_wiki}{meta_rel}", "Weekly Meta Report", "#fbbf24"),
            (f"{rel_wiki}apls/README.html", "52 Sim APLs", "#38bdf8"),
        ]
        cur_rel = rel.with_suffix(".html").as_posix()
        pills_html = "".join(
            f'<a class="sw-pill{" active" if href.endswith(cur_rel) else ""}" style="--cls-color:{c}" href="{href}">{html.escape(lbl)}</a>'
            for href, lbl, c in nav_pills
        )
        toc_links = "".join(
            f'<a class="toc-h{lvl}" href="#{hid}">{html.escape(lbl)}</a>' for lvl, hid, lbl in toc
        )
        toc_html = f'<aside class="toc-rail"><div class="toc-title">On This Page</div>{toc_links}</aside>' if toc_links else ""

        crumbs = f'<a href="{rel_root}index.html">All Raids</a> <span>/</span> <a href="{rel_wiki}index.html">Forever Wiki</a>'
        if cur_rel != "index.html":
            crumbs += f' <span>/</span> <strong>{html.escape(rel.stem.replace("-", " ").title())}</strong>'

        body = f"""
        <div class="raider-switcher">{pills_html}</div>
        <div class="report-layout">
          <article class="prose">{rendered}</article>
          {toc_html}
        </div>
        """
        pg = page_shell(
            title=f"{first_h1} — MuppetAnalysis Forever Wiki",
            description=f"Classic+ Forever LLM Wiki reference: {first_h1}",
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
        m_forb = FORBIDDEN_RE.search(txt)
        assert not m_forb, f"Forbidden term '{m_forb.group(0)}' found in {hf}"
        assert 'property="og:title"' in txt, f"Missing OpenGraph meta in {hf}"
        # Verify every relative ./something.html or ../../something.html link resolves on disk
        for m in re.finditer(r'href="(\.[^"#?]+\.html)', txt):
            target = (hf.parent / m.group(1)).resolve()
            assert target.exists(), f"Broken relative link {m.group(1)} in {hf} -> {target}"

    print(f"SELF-CHECK PASSED: {len(html_files)} static HTML pages generated across {len(raids)} raids, 0 broken links, 0 forbidden terms.")


if __name__ == "__main__":
    built = build_all()
    if "--test" in sys.argv:
        run_self_checks(built)
    else:
        print(f"Built {len(list(DOCS_DIR.rglob('*.html')))} HTML pages into {DOCS_DIR}")
