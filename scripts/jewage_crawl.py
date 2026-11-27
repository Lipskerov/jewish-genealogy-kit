#!/usr/bin/env python3
"""Crawl a JewAge family tree and export people to JSON/CSV.

1) BFS over Special:GTreeViewer/<PID> pages — collects all person IDs of the connected tree.
2) For each ID fetches Profile:<PID> — name, years, places, parents, comment.

Usage: python3 scripts/jewage_crawl.py <PID, e.g. P1234567890> [--max 400] [--depth 2]
The PID is in the URL of any profile on jewage.org. Everything exported is status [C].
Output: 03_DATA/jewage_people.json, 03_DATA/jewage_people.csv
HTML cache: 01_SOURCES/jewage/cache/ (re-runs do not hit the site)
"""
import csv, html, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jewage_fetch import fetch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "01_SOURCES", "jewage", "cache")
OUT = os.path.join(ROOT, "03_DATA")
BASE = "https://www.jewage.org/wiki/ru/"


def get(path: str) -> str:
    """Fetch with on-disk cache."""
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, path.replace("/", "_").replace(":", "_") + ".html")
    if os.path.exists(fn):
        return open(fn, encoding="utf-8").read()
    h = fetch(BASE + path)
    open(fn, "w", encoding="utf-8").write(h)
    time.sleep(1.0)
    return h


def strip(t: str) -> str:
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def crawl_ids(seed: str, cap: int = 400, depth: int = 2):
    """BFS over tree pages with a depth limit.

    Depth matters: through marriages the JewAge graph runs into unrelated families;
    depth=2 keeps the crawl near the seed family.
    """
    seen, queue, ids = set(), [(seed, 0)], {seed}
    while queue and len(seen) < cap:
        pid, d = queue.pop(0)
        if d >= depth:
            continue
        if pid in seen:
            continue
        seen.add(pid)
        try:
            h = get(f"Special:GTreeViewer/{pid}")
        except Exception as e:                      # broken/deleted ID — skip
            print(f"  ! tree {pid}: {e}", flush=True)
            continue
        found = set(re.findall(r'id="(P\d+)"', h)) | set(re.findall(r"GTreeViewer/(P\d+)", h))
        for f in found - ids:
            ids.add(f); queue.append((f, d + 1))
        print(f"  tree {pid}: people {len(ids)}, queued {len(queue)}", flush=True)
    return sorted(ids)


DATE = r"(\d{3,4})"


def parse_profile(pid: str, h: str) -> dict:
    """Parse name, years, places, parents and note from a Profile page (Russian-language UI labels)."""
    name = strip(re.search(r"<title>(.*?)</title>", h, re.S).group(1)).replace(" — JewAge", "")
    p = {"jewage_id": pid, "name": name, "url": BASE + f"Profile:{pid}",
         "birth_year": "", "birth_place": "", "death_year": "", "death_place": "",
         "parents": [], "note": "", "sex": ""}
    blk = re.search(r"Род\.(.{0,600}?)(?:Ум\.|Возраст|Родители|Комментарии)", strip(h), re.S)
    if blk:
        m = re.search(DATE, blk.group(1))
        if m:
            p["birth_year"] = m.group(1)
        pl = re.search(r"Еврейский\s*([^0-9]{0,60}?)\s*(?:Ум\.|Возраст|Родители|$)", blk.group(1))
        if pl:
            p["birth_place"] = pl.group(1).strip(" ,")
    blk = re.search(r"Ум\.(.{0,600}?)(?:Возраст|Родители|Комментарии)", strip(h), re.S)
    if blk:
        m = re.search(DATE, blk.group(1))
        if m:
            p["death_year"] = m.group(1)
        pl = re.search(r"Еврейский\s*([^0-9]{0,60}?)\s*(?:Возраст|Родители|$)", blk.group(1))
        if pl:
            p["death_place"] = pl.group(1).strip(" ,")
    par = re.search(r"Родители(.*?)(?:Комментарии|Статьи|Семейное древо)", h, re.S)
    if par:
        p["parents"] = [(strip(n), i) for i, n in
                         re.findall(r"Profile:(P\d+)[^>]*>(.*?)</a>", par.group(1))]
    com = re.search(r"Комментарии(.*?)(?:Статьи|Семейное древо|Обсуждения)", h, re.S)
    if com:
        p["note"] = strip(com.group(1))[:1500]
    return p


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    seed = sys.argv[1]
    cap = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 400
    depth = int(sys.argv[sys.argv.index("--depth") + 1]) if "--depth" in sys.argv else 2
    print("Step 1 — crawling the tree")
    ids = crawl_ids(seed, cap, depth)
    print(f"Found {len(ids)} IDs. Step 2 — profiles")
    people = []
    for i, pid in enumerate(ids, 1):
        try:
            people.append(parse_profile(pid, get(f"Profile:{pid}")))
        except Exception as e:                     # page may be deleted/empty
            people.append({"jewage_id": pid, "name": "", "error": str(e)})
        if i % 10 == 0:
            print(f"  profiles {i}/{len(ids)}", flush=True)
    os.makedirs(OUT, exist_ok=True)
    json.dump(people, open(os.path.join(OUT, "jewage_people.json"), "w"),
              ensure_ascii=False, indent=1)
    cols = ["jewage_id", "name", "birth_year", "birth_place", "death_year", "death_place",
            "parents", "url", "note"]
    with open(os.path.join(OUT, "jewage_people.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(cols)
        for p in people:
            w.writerow([("; ".join(f"{n} [{i}]" for n, i in p.get(c, []))
                         if c == "parents" else p.get(c, "")) for c in cols])
    print(f"Done: {len(people)} people -> 03_DATA/jewage_people.{{json,csv}}")


if __name__ == "__main__":
    main()
