---
name: person-dossier
description: Schema and template of a person card in 02_PEOPLE/. Use when adding a new person to the tree, writing a found fact into an existing card, reconciling contradictory data about a person, or checking a card for completeness.
---

# Person card

One person — one file in `02_PEOPLE/`, copied from `02_PEOPLE/_TEMPLATE.md`.
File name: `Surname_Given_Patronymic_YYYY-YYYY.md`; unknown → `NN`; approximate → `c1848`.
Women: maiden surname primary; married surname in "Name variants".

## Rules
- Every line in "Facts and events" has a status `[V]` / `[C]` / `[?]` and a source. No source → it goes to "Hypotheses" in the same file.
- Contradictions are never deleted: both versions stay, with sources and an analysis.
- Living person: birth year and relationship only. No addresses, document numbers, phones, exact birth dates.
- Every change → a line in "Card log" at the bottom.
- Give each person a stable ID (`P-0001`, …) and use the same ID in `03_DATA/people.csv`.

## Completeness
A card is closed when every field has either `[V]` with a reference, or an explicit `[?]` with an entry in
"Searched and not found". An empty cell without a mark is unfinished work, not absence of data.

After creating or updating cards → update `03_DATA/people.csv` and run skill `tree-build`.
