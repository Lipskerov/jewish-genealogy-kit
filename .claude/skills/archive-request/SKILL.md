---
name: archive-request
description: Draft requests to archives, civil registries (ZAGS/USC), museums, ViewMate, and authors of other online trees. Use when the owner needs a letter to an archive, a genealogical request, a repeat certificate from a civil registry, a ViewMate translation request, or a message to a JewAge/Geni/MyHeritage tree author.
---

# Requests to archives and registries

One request — one file in `05_ARCHIVE_REQUESTS/`: `YYYY-MM-DD_recipient_topic.md` containing the text, send date, channel, reply.
**The owner sends.** Claude drafts the text and the attachment list; never sends, never passes personal data outside without explicit permission.
Write the letter in the archive's language (Ukrainian, Russian, Polish, Lithuanian, German, Hebrew, English) — the owner can read the English version alongside.

## Rules that raise the chance of a reply
- **One request — one question.** "Send everything about the Goldbergs" gets refused.
- Maximum specifics: full name, years (±3), place, estate/society of registration, religion, presumed fond/opis/delo if known.
- State the purpose ("to reconstruct my family history") and the applicant's relationship.
- Say you are ready to pay and want the answer by e-mail.
- List what was already checked — shows the request is not lazy and saves the archivist's time.
- **Ask for copies of the document**, not a "certificate/summary" — a summary is the archivist's retelling.
- Keep the incoming number and date of the request.
See `05_ARCHIVE_REQUESTS/00_HOW_TO_GET_A_REPLY.md` for country specifics.

## Template — genealogical request to a state archive (adapt language)
```
To: [full name of the archive]
From: [name], [postal address], [e-mail]

                 Application (genealogical request)

I request a search for records of [full name], presumably born about [year] in [town, district, province],
of the Jewish faith, [registered in the meshchane/merchant society of ___, if known].

Purpose: reconstruction of my family history. I am the [great-grandchild / ...] of this person.

Known facts:
1. [fact] — source [reference]
2. ...

Please check:
— metrical books of the [town] rabbinate for [years] (births / marriages / deaths);
— revision lists / family lists of the Jewish society of [town] for [years];
— [other fonds].

Already checked without result: [list].

Please send the answer and copies of the documents found to [e-mail].
I will pay for the archive's services at the established rates.

Date, signature
```

## Template — civil registry (records <100 years)
Issued to direct descendants. Attach the **kinship chain**: birth/marriage certificates linking applicant to the person, no gaps.
```
I request a repeat certificate (or an archival extract / copy of the record) of the [birth/marriage/death] of [full name],
[date of event], [place of registration]. My relationship: [chain], proven by the attached documents: 1. … 2. … 3. …
```

## Template — ViewMate (JewishGen volunteer translation), English
- One image = one request; file ≤500 KB; crop to the column in question; optionally a second image with the Russian half for context.
- Title: `<Town> <year> <record type> #<no.> — Hebrew column — <what you need>`
- Body: archive + fond/opis/delo/folio; what the Russian half says (your transcription); **one precise question**
  (e.g. "is the father's name after בן one word or two? which letters can you make out?"); why it matters in one sentence.
- Category: Translation — Hebrew (or Yiddish / Russian / Polish).

## Message to the author of another tree (JewAge, Geni, MyHeritage)
Short: who you are, which link interests you, **which documents** support their version, what you can offer in return
(your scans, your branch). Their answer stays `[C]` until they send a scan.

## After sending
Add to the request file: date sent, channel, expected wait. The reply goes into the same file, the scan into
`01_SOURCES/scans/`, facts into the person card, a line into `searched.md`.
