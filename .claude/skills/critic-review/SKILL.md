---
name: critic-review
description: Adversarial verification round for genealogical claims. Use after every research round, before reporting a link as proven, before exporting/sharing the tree, or when the owner asks "are we sure?". A separate reviewer tries to break every new [V] claim.
---

# Critic review

Research agents (and Claude itself) tend to confirm their own hypothesis. In the original project, critic rounds caught real
errors: a "the whole book was searched, she is not there" that had covered only part of the pages; a `[V]` that collapsed when
ages were recounted; two men merged because they shared a given name.

## How to run
1. List every claim that became `[V]` (or "not found") since the last review, with its card and source.
2. Give a **fresh** reviewer (a new agent, or Claude with explicit adversarial instructions) only the claims and the sources —
   not the reasoning that produced them. Instruction: "Try to prove each claim wrong."
3. For each claim the reviewer checks:
   - Was the **image** read, or only an index/OCR/summary?
   - Does the reference (fond/opis/delo/folio/record no. or URL) actually point to that record? Re-open it.
   - Is the person identified by more than surname + town (father's name, age, address, society, role)?
   - Arithmetic: ages, parents' ages at birth, sibling spacing, calendar conversion (O.S./N.S., Hebrew year).
   - "Not found" claims: which pages/years were *really* covered? Does that book even cover the event's year (inventory)?
   - Contradictions with other sources — explained or ignored?
4. Verdict per claim: **holds** / **downgrade to [C]** / **needs a specific check** (name it).
5. Write the round to `04_REPORTS/agents/critic_<date>.md`; apply downgrades to the cards; log in the journal.

## Rule
A claim survives only if the reviewer, trying, could not break it. Downgrading is a success of the method, not a failure.
