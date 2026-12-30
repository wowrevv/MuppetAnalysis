#!/usr/bin/env python3
"""Sync all spec APLs (.apl.json, .apl.siml, defaults/builds .siml, and extracted .build.json rotations)
from https://github.com/wowsims/forever into wiki/apls/.

Run:
  python3 scripts/sync_apls.py --src /path/to/wowsims-forever
  python3 scripts/sync_apls.py --test
"""
import argparse
import datetime
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APLS_DIR = ROOT / "wiki" / "apls"
REPO_URL = "https://github.com/wowsims/forever.git"


def get_commit_info(src: Path):
    try:
        sha = subprocess.check_output(["git", "-C", str(src), "rev-parse", "--short", "HEAD"], text=True).strip()
        msg = subprocess.check_output(["git", "-C", str(src), "log", "-1", "--pretty=%s"], text=True).strip()
        dt = subprocess.check_output(["git", "-C", str(src), "log", "-1", "--pretty=%cs"], text=True).strip()
        return sha, dt, msg
    except Exception:
        return "unknown", datetime.date.today().isoformat(), ""


def sync_from(src: Path):
    specs_root = src / "ui" / "specs"
    assert specs_root.is_dir(), f"Missing ui/specs under {src}"
    sha, cdate, cmsg = get_commit_info(src)

    if APLS_DIR.exists():
        shutil.rmtree(APLS_DIR)
    APLS_DIR.mkdir(parents=True, exist_ok=True)

    rows = []

    def dest_for(rel: Path):
        # e.g. mage/dps/apls/arcane.apl.json -> wiki/apls/mage/dps/arcane.apl.json
        parts = rel.parts
        cls, spec = parts[0], parts[1]
        out_dir = APLS_DIR / cls / spec
        out_dir.mkdir(parents=True, exist_ok=True)
        return cls, spec, out_dir

    # 1. Direct .apl.json & .apl.siml files
    for pat in ("*.apl.json", "*.apl.siml"):
        for p in sorted(specs_root.rglob(pat)):
            rel = p.relative_to(specs_root)
            cls, spec, out_dir = dest_for(rel)
            dst = out_dir / p.name
            shutil.copy2(p, dst)
            kind = "APL JSON" if p.name.endswith(".apl.json") else "APL SIML"
            rows.append((cls, spec, dst.relative_to(APLS_DIR).as_posix(), kind, f"ui/specs/{rel.as_posix()}"))

    # 2. defaults.siml and builds/*.siml (full SIML specs with embedded rotation/talents/gear/consumes)
    for p in sorted(specs_root.rglob("*.siml")):
        if p.name.endswith(".apl.siml") or p.name.endswith(".gear.siml"):
            continue
        rel = p.relative_to(specs_root)
        cls, spec, out_dir = dest_for(rel)
        prefix = "build_" if "builds" in rel.parts else ""
        dst = out_dir / f"{prefix}{p.name}"
        shutil.copy2(p, dst)
        rows.append((cls, spec, dst.relative_to(APLS_DIR).as_posix(), "SIML Build/Rotation", f"ui/specs/{rel.as_posix()}"))

    # 3. Extract rotation APL from *.build.json
    for p in sorted(specs_root.rglob("*.build.json")):
        rel = p.relative_to(specs_root)
        cls, spec, out_dir = dest_for(rel)
        data = json.loads(p.read_text(encoding="utf-8"))
        player = data.get("player", {})
        rot = player.get("rotation")
        if rot:
            stem = p.name.replace(".build.json", "")
            dst = out_dir / f"{stem}.apl.json"
            payload = {
                "_source": f"wowsims/forever ui/specs/{rel.as_posix()}",
                "_talents": player.get("talentsString", ""),
                "_spec": f"{cls}/{spec}",
                **rot,
            }
            dst.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
            rows.append((cls, spec, dst.relative_to(APLS_DIR).as_posix(), "Extracted APL JSON", f"ui/specs/{rel.as_posix()}"))

    rows.sort()
    today = datetime.date.today().isoformat()
    lines = [
        "# Classic+ Forever Sim APL Repository (`wowsims/forever`)",
        "",
        f"- **Upstream Repo:** `https://github.com/wowsims/forever`",
        f"- **Synced Commit:** `{sha}` ({cdate}) — {cmsg}",
        f"- **Last Synced:** `{today}` via `scripts/sync_apls.py`",
        f"- **Total APL / Rotation Files:** `{len(rows)}` across all 9 classes",
        "",
        "Every file below is mirrored directly from the live Classic+ Forever simulator (`ui/specs/`). "
        "Consult both the raw APL here and the compiled spec page in [`../classes/`](../classes/) before auditing combat logs.",
        "",
        "| Class | Spec Folder | File | Format | Upstream Path |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for cls, spec, rpath, kind, up in rows:
        lines.append(f"| **{cls.title()}** | `{spec}` | [`{rpath}`](./{rpath}) | {kind} | `{up}` |")
    lines.append("")
    (APLS_DIR / "README.md").write_text("\n".join(lines), encoding="utf-8")
    return len(rows), sha


def verify():
    assert (APLS_DIR / "README.md").exists(), "Missing wiki/apls/README.md"
    files = [p for p in APLS_DIR.rglob("*") if p.is_file() and p.name != "README.md"]
    assert len(files) >= 40, f"Expected >=40 APL files, found {len(files)}"
    for p in files:
        txt = p.read_text(encoding="utf-8").strip()
        assert txt, f"Empty APL file: {p}"
        if p.suffix == ".json":
            json.loads(txt)
    print(f"APL VERIFY PASSED: {len(files)} valid APL/SIML files under {APLS_DIR}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=Path, help="Local path to wowsims/forever clone (if omitted, clones fresh shallow copy)")
    ap.add_argument("--test", action="store_true", help="Verify wiki/apls/ integrity")
    args = ap.parse_args()

    if args.src:
        n, sha = sync_from(args.src)
        print(f"Synced {n} APL/SIML files from {args.src} (commit {sha})")
    elif not args.test:
        with tempfile.TemporaryDirectory() as td:
            clone = Path(td) / "forever"
            subprocess.check_call(["git", "clone", "--depth", "1", REPO_URL, str(clone)])
            n, sha = sync_from(clone)
            print(f"Synced {n} APL/SIML files from {REPO_URL} (commit {sha})")
    if args.test or args.src:
        verify()


if __name__ == "__main__":
    main()
