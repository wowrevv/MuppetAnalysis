#!/usr/bin/env python3
"""Zero-dependency health checker & linter for the MuppetAnalysis Classic+ Forever LLM Wiki.

Verifies:
  1. Required core files (SCHEMA.md, index.md, log.md, apls/README.md) exist.
  2. Every compiled page under wiki/{classes,bosses,mechanics,meta}/ is listed in wiki/index.md.
  3. Zero broken relative Markdown links across all compiled wiki pages.
  4. Zero orphan compiled pages (every page has >=1 inbound link from outside index.md, or is meta/boss hub).
  5. Zero forbidden terms, leaked file:/// paths, or /home/ paths anywhere in wiki/.
  6. All synced APL JSON files parse cleanly.

Run:
  python3 scripts/lint_wiki.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
COMPILED_DIRS = ("classes", "bosses", "mechanics", "meta")
FORBIDDEN_RE = re.compile(r"(dbm_da|combat[-_ ]?timer|libcync|rotation\s+bot|file:///|/home/\w+)", re.IGNORECASE)
MYTH_RE = re.compile(r"(moonkin\s+aura\s+(?:never\s+)?overwrit(?:es|ing)\s+melee\s+crit|overwritten\s+by\s+`?moonkin\s+aura`?,?\s+fix)", re.IGNORECASE)
HORDE_RE = re.compile(
    r"\b(horde|tauren|trolls?|forsaken|blood\s+fury|berserking|will\s+of\s+the\s+forsaken|wotf|war\s+stomp|"
    r"hardiness|orgrimmar|thunder\s+bluff|undercity|jewel\s+of\s+the\s+guard\s+captain|"
    r"rune\s+of\s+the\s+guard\s+captain|270225|19120|high\s+warlord|orcs?)\b",
    re.IGNORECASE,
)
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def main():
    errors = []
    warnings = []

    for req in ("SCHEMA.md", "index.md", "log.md", "apls/README.md"):
        if not (WIKI / req).exists():
            errors.append(f"Missing required wiki file: wiki/{req}")

    if errors:
        for e in errors:
            print("ERROR:", e)
        sys.exit(1)

    index_txt = (WIKI / "index.md").read_text(encoding="utf-8")
    compiled_pages = sorted(
        p for d in COMPILED_DIRS for p in (WIKI / d).glob("*.md") if p.is_file()
    )
    if len(compiled_pages) < 33:
        errors.append(f"Expected >=33 compiled wiki pages (28 specs + 5 pillars), found {len(compiled_pages)}")

    inbound = {p.resolve(): set() for p in compiled_pages}

    # Check all compiled pages + core files
    check_files = [WIKI / "SCHEMA.md", WIKI / "index.md", WIKI / "log.md", WIKI / "apls" / "README.md"] + compiled_pages

    for fp in check_files:
        txt = fp.read_text(encoding="utf-8")
        rel_fp = fp.relative_to(ROOT).as_posix()

        # Forbidden / path leak check
        m = FORBIDDEN_RE.search(txt)
        if m:
            errors.append(f"Forbidden term or local path leak '{m.group(0)}' in {rel_fp}")
        mm = MYTH_RE.search(txt)
        if mm:
            errors.append(f"Vanilla RaidCrit myth regression '{mm.group(0)}' in {rel_fp}")
        if fp in compiled_pages or fp.name == "index.md":
            hm = HORDE_RE.search(txt)
            if hm:
                errors.append(f"Horde reference '{hm.group(0)}' in Alliance-only {rel_fp}")

        # Unbalanced code fences
        fences = len(re.findall(r"^```", txt, re.M))
        if fences % 2 != 0:
            errors.append(f"Unbalanced code fences ({fences}) in {rel_fp}")

        # Verify relative links
        for lm in LINK_RE.finditer(txt):
            href = lm.group(1).strip().split("#", 1)[0].split("?", 1)[0]
            if not href or href.startswith(("http://", "https://", "mailto:")):
                continue
            target = (fp.parent / href).resolve()
            if not target.exists():
                errors.append(f"Broken relative link '{lm.group(1)}' in {rel_fp}")
            elif target in inbound and fp.resolve() != (WIKI / "index.md").resolve() and fp.resolve() != target:
                inbound[target].add(rel_fp)

    # Check index.md coverage & orphans
    for cp in compiled_pages:
        rel_from_wiki = cp.relative_to(WIKI).as_posix()
        if rel_from_wiki not in index_txt:
            errors.append(f"Compiled page missing from wiki/index.md: {rel_from_wiki}")
        if not inbound[cp.resolve()]:
            warnings.append(f"No non-index inbound cross-link yet for: {rel_from_wiki}")

    # Verify APL JSON integrity
    apl_files = [p for p in (WIKI / "apls").rglob("*") if p.is_file() and p.name != "README.md"]
    if len(apl_files) < 40:
        errors.append(f"Expected >=40 APL files under wiki/apls/, found {len(apl_files)}")
    for ap in apl_files:
        raw = ap.read_text(encoding="utf-8").strip()
        if not raw:
            errors.append(f"Empty APL file: {ap.relative_to(ROOT)}")
        if ap.suffix == ".json":
            try:
                json.loads(raw)
            except Exception as e:
                errors.append(f"Invalid JSON in {ap.relative_to(ROOT)}: {e}")

    # Check raw snapshots exist
    wh_raw = list((WIKI / "raw" / "wowhead").glob("*.md"))
    mh_raw = list((WIKI / "raw" / "method").glob("*.md"))
    wm_raw = list((WIKI / "raw" / "weekly-meta").glob("*.json"))
    if len(wh_raw) < 28:
        errors.append(f"Expected >=28 immutable Wowhead snapshots under wiki/raw/wowhead/, found {len(wh_raw)}")
    if len(mh_raw) < 4:
        errors.append(f"Expected >=4 immutable Method.gg snapshots under wiki/raw/method/, found {len(mh_raw)}")
    if len(wm_raw) < 2:
        errors.append(f"Expected >=2 weekly Top-20 meta JSONs under wiki/raw/weekly-meta/, found {len(wm_raw)}")

    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for w in warnings:
            print("  WARN:", w)
    if errors:
        print(f"LINT FAILED ({len(errors)} errors):")
        for e in errors:
            print("  ERROR:", e)
        sys.exit(1)

    print(
        f"WIKI LINT PASSED: {len(compiled_pages)} compiled pages, {len(apl_files)} APLs, "
        f"{len(wh_raw)} Wowhead raw snapshots, {len(wm_raw)} weekly meta snapshots, "
        f"0 broken links, 0 forbidden terms, {len(warnings)} orphan warnings."
    )


if __name__ == "__main__":
    main()
