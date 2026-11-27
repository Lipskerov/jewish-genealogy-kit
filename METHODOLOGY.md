# Methodology — how the original tree was rebuilt

The source project started from one unverified online tree and, in about three months of
part-time work with Claude, produced a documented line of **8 generations**: the deepest ancestor
known only from his son's patronymic in a late-19th-century death record, down to the present day. Private details are removed here; the method is not.

## The core idea

Genealogy fails in two ways: **inventing links** (a namesake becomes "great-great-grandfather")
and **searching blindly** (the same archive searched three times). The whole kit is built against
both: every fact carries a status and a source, and every search — including empty ones — is logged.

| Status | Meaning | Examples |
|---|---|---|
| `[V]` verified | a primary document, read on the image | metrical book entry, revision list, ZAGS record, census sheet, military card, gravestone |
| `[C]` claimed | a secondary source | JewAge / Geni / MyHeritage trees, Wikipedia, memoirs, family story, an index without the image |
| `[?]` unknown | nothing yet | — |

A link (parent → child) is `[V]` only when **all five** hold:
1. a reasonably exhaustive search was done (not one source);
2. there is a primary document;
3. the exact reference is written (archive, fond, opis, delo, folio / URL + date);
4. contradictions with other sources are explained, not ignored;
5. the conclusion "why this person and not a namesake" is written down.

## Stages (what was actually done, in order)

### Stage 0 — Living sources and the home archive
- Interview the oldest relatives **first** — this source disappears fastest. Use `00_TASKS/questions_for_relatives.md`.
  Record the conversation (with permission); note who said it and when — that is the citation.
- Photograph every document at home: certificates, passports, work books, military IDs, letters,
  **both sides of every photo** (the back is often worth more than the front; the studio name dates and places it).
- Fix the "anchor": owner + parents + grandparents as `[V]` from their own documents.

### Stage 1 — Harvest and criticise existing online trees
- The starting point was a JewAge tree made by a stranger. It was exported completely
  (`scripts/jewage_crawl.py`) and every person entered as `[C]` with the profile URL.
- Then each claim was treated as a **lead to a document**, not a fact. Several claims turned out
  wrong (two different men merged into one; a famous namesake attached without evidence).

### Stage 2 — Wikipedia footnotes and printed sources (the first breakthrough)
- Wikipedia articles about family members (or namesakes) often cite **scans of metrical records** in their
  footnotes. Harvesting every footnote of 7 articles gave 76 references and the first 10 primary scans.
- Address books ("Vsya Moskva", city directories), newspapers (obituaries, court reports, announcements),
  encyclopedias: give occupation and address by decade — a map of where to look next.

### Stage 3 — Free online databases, every name variant
- WWII: pamyat-naroda.ru / obd-memorial.ru — award sheets, call-up lists, loss reports give birth year,
  birthplace, **next of kin and their address**. WWI: gwar.mil.ru — service records, award cards, POW cards.
- Repression: Open List, Memorial. Holocaust: Yad Vashem names database (pages of testimony name parents).
- JewishGen Unified Search (free login), FamilySearch (free login; blocks scripts → use the browser).
- Every hit → `03_DATA`/card as `[C]`; every miss → `01_SOURCES/searched.md`.

### Stage 4 — Archives: metrical books (the core)
- **Key question: where was the family registered** (the town of the *meshchane* society), not where it lived.
  A Jew living in Moscow could be registered in a shtetl 1,000 km away — the records are there.
- **The biggest discovery: Wikimedia Commons hosts thousands of free scans of Ukrainian state archives**
  (Crimea 358+ files, Odessa 561, Dnipro 208 in that project) — more than JewishGen's image viewer.
  Search them with `scripts/commons_search.py`. Try every prefix spelling (e.g. "ДАДнО" and "ДАДО").
- Read each book **page by page** in the relevant years (indexes and alphabets are incomplete).
  Siblings' birth records closed most links; a marriage record named both fathers.
- Hebrew/Yiddish column unreadable → **JewishGen ViewMate** (free volunteer translation; one image per request, ≤500 KB).

### Stage 5 — Letters to archives
- Only after the online search: one request = one question, with fond/opis/delo when known, the list of what
  was already checked, relation to the person, readiness to pay. See `05_ARCHIVE_REQUESTS/00_HOW_TO_GET_A_REPLY.md`.

### Stage 6 — Build and present
- `people.csv` → `scripts/build_tree.py` → consistency checks + GEDCOM (imports into MyHeritage, Geni, Gramps).
- A direct-line report, branch reports, a "what is NOT proven" list, and a family web page / PDF.

## How Claude was used

- **One agent per person or per question**, running in parallel, each writing its full answer to
  `04_REPORTS/agents/<topic>.md`. Outputs on disk survive interruptions.
- **Critic rounds** (skill `critic-review`): after each research round, a separate agent tried to *break*
  every new `[V]`. It caught real errors — e.g. a "searched the whole book, she is not there" claim that
  actually covered only part of the pages, and a `[V]` downgraded after recounting ages.
- **Browser for login sites:** FamilySearch, JewishGen databases and MyHeritage block automation.
  The owner logged in; Claude worked in his browser tab.
- **Claude drafts, the owner sends.** Archive letters, ViewMate requests, messages to tree authors.

## Lessons (expensive ones)

1. **Indexes lie about surnames.** A soundex "match" in Lithuania turned out to be an artefact; OCR found 0 hits
   where the image had the name. Open the image.
2. **Alphabet ≠ book.** A name absent from the yearly alphabet was later checked in the book itself.
3. **Check what survives before searching.** One city's books ended in 1884 — a death in 1896 could not be there.
   Knowing coverage saved weeks.
4. **Same given name ≠ same person.** Two men with the same name looked like one; their sons' ages made it impossible (52 years apart).
5. **Siblings are the shortcut.** Four siblings' records gave the father's name consistently; that closed a link no
   direct record existed for.
6. **Patronymics vary.** The same man appeared with two different patronymics (Hebrew double names such as Yaakov-Shlomo are common).
   Keep both and mark it as a hypothesis until a document resolves it.
7. **Archives in occupied / war zones** (e.g. Donetsk) are unreachable — look for duplicate copies (the provincial
   consistory or treasury chamber received copies of metrical books) and FamilySearch films.
8. **Ukrainian law 316-VIII (2015)** opens Soviet repressive-organ archives to *anyone*, free reading-room access,
   copies at cost, no proof of kinship. Requests framed as "public information" must be answered in 5 working days.
9. **Log empties.** The `searched.md` file prevented repeated searches more than any other tool.
