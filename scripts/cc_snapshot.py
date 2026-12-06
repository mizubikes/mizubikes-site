"""Helpers for the Competitive Cyclist browser snapshot (see cc_browser_extract.js).

  python3 scripts/cc_snapshot.py brands '["Shimano", "SRAM", ...]'
      -> prints the brands the deals page covers (deal_finder's brand filter),
         as a JSON list to pass to ccKeep() in the browser.

  python3 scripts/cc_snapshot.py build CHUNK_FILE [CHUNK_FILE ...]
      -> rebuilds data/snapshots/competitive-cyclist.json from the saved page
         text of each ccShow(i) chunk, dated today. A chunk file may be the
         text itself or a JSON tool-result file holding it.
"""
import datetime as dt
import json
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))


def slug(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", s))


def site_brands(names: list[str]) -> list[str]:
    import yaml
    import deal_finder as d
    cfg = yaml.safe_load(open(ROOT / "data" / "deal_stores.yaml"))["settings"]
    b = d.SiteBrands(cfg)
    return [n for n in names if b.ok(n)]


def chunk_text(path: str) -> str:
    raw = open(path, encoding="utf-8").read()
    if "CCSNAP" not in raw:
        raise SystemExit(f"{path}: no CCSNAP marker")
    try:                      # a saved tool result: JSON list of {"type","text"}
        data = json.loads(raw)
        raw = "".join(x.get("text", "") for x in data if isinstance(x, dict))
    except (ValueError, AttributeError):
        pass
    if "CCEND" not in raw:
        raise SystemExit(f"{path}: chunk was cut off (no CCEND); make chunks smaller")
    return raw[raw.index("CCSNAP") + 6: raw.index("CCEND")]


def build(paths: list[str]) -> None:
    rows, seen, idx = [], set(), set()
    for p in paths:
        j = json.loads(chunk_text(p))
        idx.add(j["i"])
        brands = j["brands"]
        for rid, bi, name, u, sale, lo, hi, img, ty in j["rows"]:
            if rid in seen:
                continue
            brand = brands[bi]
            base = "/" + slug(f"{brand} {name}")
            url = base if u == "" else base + "-" + rid.lower() if u == "#" else u
            if img and not img.startswith("/"):
                img = f"/images/items/large/{rid[:3]}/{rid}/{img}.jpg"
            rows.append([rid, brand, name, url, sale, lo, lo if hi == "" else hi, img, "IN_STOCK",
                         {1: "Bikes", 2: "Shoes", 3: "Helmets"}.get(ty, "")])
            seen.add(rid)
    if idx != set(range(len(idx))):
        raise SystemExit(f"missing chunks: got {sorted(idx)}")
    out = ROOT / "data" / "snapshots" / "competitive-cyclist.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    snap = {"taken": dt.date.today().isoformat(),
            "source": "competitivecyclist.com /rc/*-on-sale pages, read in a browser",
            "rows": rows}
    out.write_text(json.dumps(snap, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {len(rows)} products from {len(idx)} chunks to {out.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "brands":
        arg = " ".join(sys.argv[2:])
        names = json.loads(arg) if arg.strip().startswith("[") else sys.argv[2:]
        print(json.dumps(site_brands(names)))
    elif len(sys.argv) >= 3 and sys.argv[1] == "build":
        build(sys.argv[2:])
    else:
        print(__doc__)
