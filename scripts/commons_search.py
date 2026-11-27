#!/usr/bin/env python3
"""Search Wikimedia Commons for archive scans (metrical books etc.) by file name.

Usage:  python3 scripts/commons_search.py 'intitle:"ДАОО 39"' [--limit 200] [--csv out.csv]
Prints: title | URL. Ukrainian archives uploaded thousands of Jewish metrical-book scans;
file names carry fond-opis-delo and years. Try all prefix spellings (ДАДнО / ДАДО, Ukrainian and Russian words).
"""
import csv, json, sys, urllib.parse, urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = "genealogy-kit/1.0 (personal family research)"


def search(query, limit=200):
    out, cont = [], {}
    while len(out) < limit:
        params = {"action": "query", "list": "search", "srsearch": query, "srnamespace": 6,
                  "srlimit": min(50, limit - len(out)), "format": "json", **cont}
        req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
        d = json.load(urllib.request.urlopen(req, timeout=30))
        for h in d.get("query", {}).get("search", []):
            out.append((h["title"], "https://commons.wikimedia.org/wiki/" + h["title"].replace(" ", "_")))
        if "continue" not in d:
            break
        cont = {"sroffset": d["continue"]["sroffset"]}
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    a = sys.argv
    limit = int(a[a.index("--limit") + 1]) if "--limit" in a else 200
    rows = search(a[1], limit)
    for t, u in rows:
        print(f"{t} | {u}")
    print(f"-- {len(rows)} files for {a[1]!r}", file=sys.stderr)
    if "--csv" in a:
        with open(a[a.index("--csv") + 1], "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([("title", "url"), *rows])
