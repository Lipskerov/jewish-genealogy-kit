# First message to Claude

Copy everything inside the box into Claude Code, opened in this folder. Edit the bracketed parts first
(or leave them — Claude will ask).

```
Hi! This folder is a family-tree research kit. Please:

1. Read CLAUDE.md, METHODOLOGY.md, README.md and all skills in .claude/skills/.
2. Interview me to fill in the project card at the top of CLAUDE.md. Ask one block at a time.
   What I know right now:
   - Surname(s): [e.g. Goldberg / Гольдберг / גולדברג]
   - Me, my parents, grandparents: [names, years, cities as far as I know]
   - Places mentioned in the family: [towns, "somewhere near Vitebsk", etc.]
   - Documents at home: [birth certificates, photos with writing on the back, letters...]
   - Online trees I know of: [links, if any]
3. Create person cards in 02_PEOPLE/ for everyone I mention, all facts [C] "per <who>, <date>"
   unless I have the document — then [V] after I show you a photo of it.
4. Write 00_TASKS/PLAN.md for MY family: the direct line, the first 5 concrete actions, and
   which relatives to interview first (use 00_TASKS/questions_for_relatives.md).
5. Then start Stage 1: search the free online databases for every name variant and log every
   search (including empty ones) in 01_SOURCES/searched.md.

Rules: never invent a fact, never upload living people's details, never pay or send anything
for me — draft it and I will send it.
```

## Good follow-up prompts

- "Open the scan in `01_SOURCES/scans/<file>` and transcribe it word for word, then translate. Mark anything unreadable as [illegible]."
- "Who were the parents of <person>? Use the genealogy-research skill. Tell me what is [V], [C], [?]."
- "Find which archive holds the Jewish metrical books of <town> for 1860–1900, and whether they are digitized."
- "Run a critic-review round on everything we marked [V] this week."
- "Draft a request to <archive> for <record>. I will send it."
- "Rebuild the tree and export GEDCOM with living people masked."
- "Prepare a ViewMate request for the Hebrew column of this record."
- "Write the session line in the journal and update the plan."
