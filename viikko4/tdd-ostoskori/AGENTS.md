# tdd-ostoskori

Ohjelmistotuotanto, viikko 4, tehtävä 6. Verkkokaupan ostoskori toteutetaan
testivetoisesti (TDD) luokka kerrallaan.

## Rules

- Tests executed with `uv run pytest`
- Code of `ostos.py` and `tuote.py` should not be changed
- Tests should not be edited unless explicitly asked
- Always implement absolutely minimal code that makes the tests pass

## Context

- `src/tuote.py` and `src/ostos.py` are given and complete. `Ostos` holds a
  reference to one `Tuote` and the quantity (`_lukumaara`, starts at 1).
- Only `src/ostoskori.py` is to be implemented. Its methods have `pass` bodies
  and docstring comments describing the intended API.
- `src/tests/ostoskori_test.py` holds the unittest tests. Do not add tests here
  unless explicitly asked.
- An `Ostoskori` stores `Ostos` objects: exactly one `Ostos` per distinct
  `Tuote` in the basket, with the quantity kept in that `Ostos`.
