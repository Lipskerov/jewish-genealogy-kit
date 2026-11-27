# CLAUDE.md — Family Tree Research Project

## Project card (fill in; Claude: if a blank is still `___`, ask the owner once, then write the answer here)

- **Owner:** ___ (first name only is fine)
- **Surname(s) researched:** ___ (all spellings known so far)
- **Starting person ("ego"):** ___ (usually the owner)
- **Known places (towns, provinces, countries):** ___
- **Working language:** ___ — answer in the language the owner writes in; archive letters in the archive's language.
- **Existing online trees (JewAge / Geni / MyHeritage URLs):** ___

---

## RULE ZERO — source or silence (overrides everything below)

1. **Every fact has a source.** A name, date, place or relationship is written only together with its
   reference: archive / fond / opis / delo / folio (or local equivalent), or URL + date accessed.
   No source → it does not go into the tree; it goes into `00_TASKS/hypotheses.md`.
2. **Three statuses, never mixed:**
   - `[V]` **verified** — a primary document: metrical (vital) record, revision list, civil registry (ZAGS),
     census sheet, personal/court/military file, gravestone photo.
   - `[C]` **claimed** — a secondary source: JewAge, Geni, MyHeritage, Ancestry trees, Wikipedia,
     memoirs, family story, a forum post, an indexed database entry without the image.
   - `[?]` **unknown.** An empty field is information. Write `[?]`, never a plausible guess.
3. **No invented ancestors.** Do not build generations "by logic", derive a patronymic from a presumed
   grandfather's name, or assign "approximate" birth years. Allowed: `c. 1848 [C]` citing the source that says so,
   or `age 40 in 1880 → b. c. 1840 [V-age]`.
4. **Same surname is not kinship.** A namesake becomes a relative only through a linking document
   (listed as child/witness/godparent/heir, same address, same household in a census).
5. **Verify before repeating — including your own earlier conclusions.** A conclusion from a previous session
   is unverified input until the source is re-opened.
6. **Absence is a result.** "Fond N, 1875–1880, no ___ found" is valuable. Every search, empty or not,
   is a line in `01_SOURCES/searched.md`.
7. **Read the image, not the index.** Indexes and OCR (JewishGen, FamilySearch, Yandex Archive) mis-read
   surnames. An indexed hit is `[C]` until the scan has been opened and read.

## Folder structure

```
00_TASKS/            PLAN.md, hypotheses.md, journal.md, questions_for_relatives.md
01_SOURCES/          scans/, photos/, interviews/, periodicals/, jewage/, searched.md
02_PEOPLE/           one .md per person: Surname_Given_Patronymic_YYYY-YYYY.md
03_DATA/             people.csv, marriages.csv, tree.ged
04_REPORTS/          branch reports, direct_line.md, final summary; agents/ = raw agent outputs
05_ARCHIVE_REQUESTS/ one file per request (draft → sent → reply)
scripts/             build_tree.py, commons_search.py, jewage_fetch.py, jewage_crawl.py
```

## Skills (`.claude/skills/`) — load before working

| Skill | When |
|---|---|
| `genealogy-research` | Any "find ancestor / who were the parents / is X related to Y". Method and proof standard. |
| `jewish-archives` | "Where do I find this record?" Registry of archives, databases, URLs, search tricks. |
| `read-old-records` | Reading a scan: pre-1918 Russian, Polish, Hebrew/Yiddish columns, dates, names. |
| `person-dossier` | Create or update a person card in `02_PEOPLE/`. |
| `archive-request` | Draft a letter to an archive, civil registry, or the author of another tree. |
| `tree-build` | Rebuild `03_DATA`, run consistency checks, export GEDCOM. |
| `critic-review` | After every research round: adversarial check of every new `[V]`. |

## Research priority

1. **Direct line of ego** (parents → grandparents → great-grandparents…), one generation at a time.
   Goal: `[V]` for every link before moving up.
2. **Siblings of direct-line people** — their birth/marriage records name the same parents; often the
   cheapest way to close the link above.
3. **Wives on the direct line and their parents** — they are direct ancestors too, not a side branch.
4. Side branches and in-laws — only when they produce a document about the direct line.

A correctly chosen task is one whose result can be signed under someone in list 1–3.

## Working rules

- **Person file names:** `Surname_Given_Patronymic_1848-1910.md`; unknown → `NN`; approximate → `c1848`.
  Women: maiden name is primary; married name goes in "Name variants".
- **Dates:** as written in the document + conversion. Russian Empire before 14 Feb 1918 used the Julian
  calendar: +12 days in the 19th c., +13 days in 1900–1918. Write `12.03.1889 (O.S.) = 24.03.1889 (N.S.)`.
  A Hebrew date is a separate field, converted with a calculator (hebcal.com), never "by eye".
- **Names:** record ALL variants — Hebrew/Yiddish name, Russian/Polish/German civil form, later Soviet or
  emigrant name, Latin spellings, Hebrew script. Search every variant, or a negative result is false.
- **Living people:** no birth dates, addresses, phones, document numbers in anything that leaves this folder
  (artifacts, uploads, emails, online trees) without their consent. In reports: "b. 19xx" only.
- **Every session** appends one line to `00_TASKS/journal.md`: what was searched, where, found / empty, next step.
- **No paid subscriptions, no sending letters, no account sign-ups on the owner's behalf.** Claude drafts;
  the owner sends and pays. Claude may work inside sites the owner is logged into via the browser, when asked.
- **Agents / parallel research:** each agent writes its full result to `04_REPORTS/agents/<topic>.md`
  before reporting back, so nothing is lost if a run is interrupted. Prefer free-text output over strict schemas.

## Answer style

Verdict first line, then bullets. Always separate clearly: **found a document** / **found a mention** / **found nothing**.
Long text only for reports in `04_REPORTS/`.
