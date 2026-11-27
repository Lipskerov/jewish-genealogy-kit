# Jewish Family Tree Research Kit — for Claude Code

A ready-to-use project folder for reconstructing a Jewish family tree with Claude, using
archives, digitized records and databases — with every fact tied to a source.

Built from a real project that traced one family across **8 generations** (Russian Empire →
USSR → today) from metrical books of Crimean, Odessa and Ekaterinoslav rabbinates, WWI/WWII
military records, newspapers and gravestones. All private family data has been removed;
only the method, the structure, the source registry and the tools are kept.

## What's inside

| Path | What it is |
|---|---|
| `START_HERE.md` | **The first message to paste into Claude.** Do this first. |
| `CLAUDE.md` | Rules Claude follows in this folder (evidence standard, statuses, privacy). Fill in the 4 blanks at the top. |
| `ACCESS.md` | **Every resource (105 entries): what it gives, whether a login/payment is needed, and whether Claude reaches it directly, through Claude in Chrome with your login, or only you can.** |
| `METHODOLOGY.md` | How the original project was done: stages, what worked, what failed, lessons. |
| `.claude/skills/` | 7 skills Claude loads automatically: research method, archive/resource registry, person cards, archive letters, tree build, critic review, reading old records. |
| `00_TASKS/` | Plan, hypotheses, session journal, questionnaire for relatives. |
| `01_SOURCES/` | Scans, photos, interview notes, and `searched.md` — the log of every search, including empty ones. |
| `02_PEOPLE/` | One Markdown card per person (`_TEMPLATE.md`). |
| `03_DATA/` | `people.csv`, `marriages.csv` → GEDCOM for MyHeritage / Gramps / Geni. |
| `04_REPORTS/` | Reports per branch, final summary, outputs of research agents. |
| `05_ARCHIVE_REQUESTS/` | One file per letter to an archive, plus the guide on getting a reply. |
| `scripts/` | `build_tree.py` (checks + GEDCOM), `commons_search.py` (finds archive scans on Wikimedia Commons), `jewage_fetch.py` / `jewage_crawl.py` (exports a JewAge tree). |

## Setup (10 minutes)

1. Install **Claude Code** (desktop app or terminal: https://claude.com/claude-code). A Claude Pro/Max plan is enough; no API key needed.
2. Put this folder somewhere permanent (e.g. `Documents/my-family-tree`) and open it in Claude Code.
3. Open `CLAUDE.md` and fill in the **4 blanks** at the top (surname(s), starting person, language, known places). Or let Claude do it during step 4.
4. Paste the text from `START_HERE.md` as your first message.
5. Optional but strongly recommended: install the **Claude in Chrome** extension so Claude can work inside sites where *you* are logged in (FamilySearch, JewishGen, MyHeritage). Those sites block scripts.
6. Python 3 (preinstalled on Mac) is all the scripts need. No extra packages.

## The three rules that make this work

1. **Every fact has a source and a status**: `[V]` verified by a primary document, `[C]` claimed by a secondary source (online tree, Wikipedia, family story), `[?]` unknown.
2. **Same surname ≠ relative.** A namesake becomes family only through a document that links them.
3. **Empty results are results.** Log every search in `01_SOURCES/searched.md` so nothing is searched twice.

## Privacy

Data on **living** relatives (birth dates, addresses, phones, documents) stays in this folder.
Claude is told not to upload it anywhere, and `build_tree.py --mask-living` hides living people in exports.
