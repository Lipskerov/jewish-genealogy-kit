---
name: genealogy-research
description: Methodology for Jewish family-tree research. Use for ANY task like "find the ancestor", "who were the parents of X", "check whether X and Y are related", "what is known about <surname> N", "where does the surname come from", "dig into this branch". Sets the order of steps, the proof standard, fact statuses, and name-variant handling.
---

# Genealogy research: method

## Proof standard
A link is **verified `[V]`** only when all five hold:
1. A reasonably exhaustive search — all available sources for this episode, not one.
2. A primary document: metrical record, revision list, family list, civil-registry entry, census sheet,
   personal/court/military file, gravestone. Secondary (online trees, Wikipedia, family story, an index without image) → `[C]`.
3. Exact reference: `archive, fond, opis, delo, folio, record no.` or `URL + date accessed`.
4. Contradictions with other sources are resolved in writing, not ignored.
5. A written conclusion: why this person and not a namesake.
Any condition missing → `[C]` or `[?]`, and the claim goes to `00_TASKS/hypotheses.md`.

## Order of work (do not break)
1. **Known → unknown.** Open the next generation only after the current one is documented. No jumps to "a nice surname in the 18th century".
2. **Living sources first.** Interviews expire faster than archives.
3. **Cheap before expensive.** Home papers → online indexes → free scans → volunteer help → archive requests → paid research.
4. **Wide, then deep.** Collect all children, all siblings, witnesses, godparents (in Jewish records: *sandek*, *mohel*, witnesses), neighbours at the same address. Side branches most often hold the key to the next generation.
5. **Log empties** in `01_SOURCES/searched.md` with the exact pages/years covered.

## Is it the same person?
A namesake becomes a relative only through a **linking document**. Check before merging two records:
- same father's name and birth year (±2; ages in 19th-c. records were rounded and often understated for boys — conscription);
- same address, same society of registration, same town;
- overlapping roles: witness at a wedding, godparent, guarantor, heir;
- occupational continuity (father's trade, same guild).
Surname + town alone is **not enough**. When in doubt — two separate people and a hypothesis "possibly the same", listing what would confirm it.
Sanity arithmetic: parents 14–75 (father) / 12–50 (mother) at a child's birth; siblings rarely >25 years apart.

## Names — search every variant, or the negative result is false
- Surname: all civil spellings (Russian -ов/-ова, Polish -ow/-owa, German -off, English simplifications),
  pre-1918 orthography (ъ, ѣ, і), scribe errors (dropped/added letters), Hebrew script, Daitch–Mokotoff soundex.
  Women: feminine forms (-ова, -ская, -ówna, -anka).
- Given names: one person can have **three or four names** — Hebrew religious name (Moshe), Yiddish everyday (Moyshe),
  civil Russian/Polish (Movsha / Mojżesz), Soviet/emigrant (Mikhail / Morris).
  Common Hebrew–Yiddish pairs (*kinnui*): Tsvi–Hirsh, Dov–Ber, Arye–Leib, Zev–Wolf, Naftali–Hirsh, Yehuda–Leib,
  Efraim–Fishel, Shlomo–Zalman, Yaakov–Kopel/Yankel, Menachem–Mendel, Yisrael–Isser, Alexander–Sender/Ziskind.
  Women: Freyde–Frida, Rivka–Riva/Rebecca, Sheyna–Sonya, Golda–Olga, Khaya–Klara/Ida.
- Patronymics in records may be from the father's **Hebrew** name, not his civil one; double names (Yaakov-Shlomo) may appear as either half.
- Ashkenazi children were usually named after **deceased** relatives — a naming pattern is a hint for a hypothesis, never a proof.

## Dates
- Russian Empire until 1 Feb 1918 (O.S.) = 14 Feb 1918 (N.S.): Julian calendar. +12 days for 1800–1899, +13 days for 1900–1918. Write both.
- Hebrew date — separate field, convert with hebcal.com, check the year boundary (Rosh Hashanah in autumn).
- Age in a document is not a birth date: "40 in 1880" → `b. c. 1840 [V-age]`, not `1840 [V]`.

## Do not
- build generations by logic or derive a patronymic from a presumed grandfather;
- copy someone else's tree as fact — `[C]` with a link only;
- declare a famous namesake "our relative" without a linking document;
- publish data of living people;
- say "the record did not survive" without checking the archive's inventory.

## Output
Findings → `02_PEOPLE/` (skill `person-dossier`), source file → `01_SOURCES/`, a line in `00_TASKS/journal.md`.
Answer to the owner: verdict first line, then what is `[V]`, what is `[C]`, what was searched and not found.
After a research round with several new `[V]` → run `critic-review`.
