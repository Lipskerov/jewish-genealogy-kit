---
name: tree-build
description: Build machine-readable tree data, run consistency checks and export GEDCOM. Use to rebuild 03_DATA from the person cards, export a GEDCOM for MyHeritage/Geni/Gramps/Family Tree Builder, draw a branch diagram, or check the data for contradictions.
---

# Tree build

## Data model
`03_DATA/people.csv` — one row per person:
`id, surname, given, patronymic, sex (M/F/U), birth_date, birth_status, birth_place, death_date, death_status, death_place, father_id, mother_id, link_status, sources, note`
`03_DATA/marriages.csv`: `id, husband_id, wife_id, date, place, status, source`
Statuses: `V` / `C` / `?`. `V` with empty `sources` is a build error.
Dates: any text; the first 4-digit year is used for checks.

## Run
```
python3 scripts/build_tree.py                # checks + 03_DATA/tree.ged + 04_REPORTS/data_check.md
python3 scripts/build_tree.py --mask-living  # for anything shared outside: living → "Living", no dates
python3 scripts/build_tree.py --selftest     # proves the checks fire on bad data
```

## Checks (every rebuild)
1. Unknown `father_id`/`mother_id`; self as parent; wrong sex of parent.
2. Child born before a parent, or after the mother's death.
3. Parent age at birth outside 14–75 (father) / 12–50 (mother).
4. Lifespan > 105 years.
5. Cycles (someone is their own ancestor).
6. Possible duplicates: same surname + given + birth year ±2.
7. Status `V` without a source.
Each finding goes to `04_REPORTS/data_check.md`. The script never "fixes" data — corrections go into the person card, then the CSV.

## Export / visualization
- GEDCOM 5.5.1, UTF-8; statuses and sources kept in `NOTE`/`SOUR`.
- Diagrams: Mermaid or Graphviz for branches up to ~40 people; never the whole tree at once.
- Living people: **always** `--mask-living` for anything uploaded or shared, unless the owner says otherwise for a specific person who consented.
