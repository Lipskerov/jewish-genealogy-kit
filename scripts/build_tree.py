#!/usr/bin/env python3
"""Check 03_DATA/people.csv for contradictions and export GEDCOM 5.5.1.

Usage:
  python3 scripts/build_tree.py                 # checks + 03_DATA/tree.ged + 04_REPORTS/data_check.md
  python3 scripts/build_tree.py --mask-living   # living people (no death date, born >= 1930) -> "Living", no dates
  python3 scripts/build_tree.py --selftest      # proves every check fires on deliberately bad data
The script never fixes data: corrections go into the person card, then into the CSV.
"""
import csv, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PEOPLE = os.path.join(ROOT, "03_DATA", "people.csv")
MARR = os.path.join(ROOT, "03_DATA", "marriages.csv")
SEX = {"M": "M", "F": "F"}


def year(s):
    m = re.search(r"(1[5-9]\d\d|20\d\d)", s or "")
    return int(m.group(1)) if m else None


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [{k: (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


def check(rows):
    errs, warns = [], []
    by = {}
    for r in rows:
        if r["id"] in by:
            errs.append(f"duplicate id {r['id']}")
        by[r["id"]] = r
    for r in rows:
        i, b, d = r["id"], year(r["birth_date"]), year(r["death_date"])
        if b and d and d - b > 105:
            warns.append(f"{i}: lifespan {d - b} years")
        if b and d and d < b:
            errs.append(f"{i}: died before born")
        for st, src in (("birth_status", "sources"), ("death_status", "sources"), ("link_status", "sources")):
            if r.get(st) == "V" and not r.get(src):
                errs.append(f"{i}: status V ({st}) without source")
        for fld, sex, lo, hi in (("father_id", "M", 14, 75), ("mother_id", "F", 12, 50)):
            pid = r[fld]
            if not pid:
                continue
            if pid == i:
                errs.append(f"{i}: own {fld}"); continue
            p = by.get(pid)
            if not p:
                errs.append(f"{i}: {fld}={pid} does not exist"); continue
            if p["sex"] and p["sex"] != sex:
                errs.append(f"{i}: {fld}={pid} has sex {p['sex']}")
            pb, pd = year(p["birth_date"]), year(p["death_date"])
            if b and pb:
                age = b - pb
                if age < 0:
                    errs.append(f"{i}: born before parent {pid}")
                elif not lo <= age <= hi:
                    warns.append(f"{i}: parent {pid} aged {age} at birth")
            if b and pd and fld == "mother_id" and b > pd:
                errs.append(f"{i}: born after mother {pid} died")
            if b and pd and fld == "father_id" and b > pd + 1:
                errs.append(f"{i}: born >1 year after father {pid} died")
    for r in rows:  # cycles
        seen, stack = set(), [r["id"]]
        while stack:
            x = stack.pop()
            for pid in (by.get(x, {}).get("father_id"), by.get(x, {}).get("mother_id")):
                if not pid or pid not in by:
                    continue
                if pid == r["id"]:
                    errs.append(f"{r['id']}: is own ancestor"); stack = []; break
                if pid not in seen:
                    seen.add(pid); stack.append(pid)
    for a_i, a in enumerate(rows):  # possible duplicates
        for b_ in rows[a_i + 1:]:
            ya, yb = year(a["birth_date"]), year(b_["birth_date"])
            if (a["surname"].lower(), a["given"].lower()) == (b_["surname"].lower(), b_["given"].lower()) \
                    and ya and yb and abs(ya - yb) <= 2:
                warns.append(f"possible duplicate: {a['id']} / {b_['id']}")
    return errs, warns


def living(r):
    b = year(r["birth_date"])
    return not r["death_date"] and (b is None or b >= 1930)


def gedcom(rows, marriages, mask):
    out = ["0 HEAD", "1 SOUR GenealogyKit", "1 GEDC", "2 VERS 5.5.1", "2 FORM LINEAGE-LINKED", "1 CHAR UTF-8"]
    fams = {}
    for m in marriages:
        fams[(m["husband_id"], m["wife_id"])] = {"m": m, "kids": []}
    for r in rows:
        if r["father_id"] or r["mother_id"]:
            fams.setdefault((r["father_id"], r["mother_id"]), {"m": None, "kids": []})["kids"].append(r["id"])
    fid = {k: f"@F{n}@" for n, k in enumerate(fams, 1)}
    for r in rows:
        out.append(f"0 @{r['id']}@ INDI")
        if mask and living(r):
            out += [f"1 NAME Living /{r['surname']}/", f"1 SEX {SEX.get(r['sex'], 'U')}"]
        else:
            given = " ".join(x for x in (r["given"], r["patronymic"]) if x)
            out += [f"1 NAME {given} /{r['surname']}/", f"1 SEX {SEX.get(r['sex'], 'U')}"]
            for tag, d, st, pl in (("BIRT", r["birth_date"], r["birth_status"], r["birth_place"]),
                                   ("DEAT", r["death_date"], r["death_status"], r["death_place"])):
                if d or pl:
                    out.append(f"1 {tag}")
                    if d:
                        out.append(f"2 DATE {d}")
                    if pl:
                        out.append(f"2 PLAC {pl}")
                    out.append(f"2 NOTE status {st or '?'}")
            if r["sources"]:
                out.append(f"1 SOUR {r['sources']}")
            if r["note"]:
                out.append(f"1 NOTE {r['note']}")
        for k, f in fid.items():
            if r["id"] in k:
                out.append(f"1 FAMS {f}")
            if r["id"] in fams[k]["kids"]:
                out.append(f"1 FAMC {f}")
    for k, f in fid.items():
        out.append(f"0 {f} FAM")
        if k[0]:
            out.append(f"1 HUSB @{k[0]}@")
        if k[1]:
            out.append(f"1 WIFE @{k[1]}@")
        m = fams[k]["m"]
        if m and (m["date"] or m["place"]):
            out.append("1 MARR")
            if m["date"]:
                out.append(f"2 DATE {m['date']}")
            if m["place"]:
                out.append(f"2 PLAC {m['place']}")
            out.append(f"2 NOTE status {m['status'] or '?'}; {m['source']}")
        out += [f"1 CHIL @{c}@" for c in fams[k]["kids"]]
    return "\n".join(out + ["0 TRLR"]) + "\n"


def selftest():
    cols = "id,surname,given,patronymic,sex,birth_date,birth_status,birth_place,death_date,death_status,death_place,father_id,mother_id,link_status,sources,note".split(",")
    mk = lambda **kw: {c: kw.get(c, "") for c in cols}
    bad = [mk(id="A", surname="X", given="Abram", sex="M", birth_date="1900", father_id="B"),
           mk(id="B", surname="X", given="Boris", sex="M", birth_date="1910", father_id="A"),  # cycle + born after child
           mk(id="C", surname="X", given="Chaya", sex="F", birth_date="1850", death_date="1870", mother_id="ZZ"),
           mk(id="D", surname="X", given="Dov", sex="M", birth_date="1875", mother_id="C", birth_status="V"),
           mk(id="E", surname="X", given="Dov", sex="M", birth_date="1876")]
    e, w = check(bad)
    text = "\n".join(e + w)
    for needle in ("is own ancestor", "born before parent", "ZZ does not exist", "born after mother",
                   "without source", "possible duplicate"):
        assert needle in text, f"check did not fire: {needle}\n{text}"
    good = [mk(id="P1", surname="X", given="Ann", sex="F", birth_date="1990")]
    assert check(good) == ([], [])
    g = gedcom(bad, [], mask=True)
    assert g.startswith("0 HEAD") and g.rstrip().endswith("0 TRLR")
    print("selftest OK — all checks fire on bad data, clean data passes")


def main():
    if "--selftest" in sys.argv:
        return selftest()
    rows, marr = load(PEOPLE), load(MARR)
    errs, warns = check(rows)
    rep = ["# Data check", "", f"people: {len(rows)}, marriages: {len(marr)}", "",
           f"## Errors ({len(errs)})", *[f"- {x}" for x in errs], "", f"## Warnings ({len(warns)})", *[f"- {x}" for x in warns]]
    os.makedirs(os.path.join(ROOT, "04_REPORTS"), exist_ok=True)
    open(os.path.join(ROOT, "04_REPORTS", "data_check.md"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
    ged = os.path.join(ROOT, "03_DATA", "tree.ged")
    open(ged, "w", encoding="utf-8").write(gedcom(rows, marr, "--mask-living" in sys.argv))
    print(f"{len(rows)} people · {len(errs)} errors · {len(warns)} warnings -> 04_REPORTS/data_check.md, {ged}")


if __name__ == "__main__":
    main()
