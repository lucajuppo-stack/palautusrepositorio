# query-language – agentin ohjeet

Projekti: NHL-tilastojen kyselykieli. Tehtävä: merkkijonomuotoinen kysely
muunnetaan Matcher-olioksi (`parse("team = NYR and goals >= 10")`).

## Säännöt

1. **Älä toteuta matcher-logiikkaa uudelleen.** Kaikki ehdot ilmaistaan
   `src/matchers.py`:n luokilla ja kootaan `QueryBuilder`illa
   (`plays_in`, `has_at_least`, `has_fewer_than`, `one_of`, `build`).
2. Uusi koodi kirjoitetaan tiedostoon `src/query_parser.py`.
   Tiedostoja `player.py`, `player_reader.py`, `statistics.py` ja
   `matchers.py` ei muuteta.
3. Testit ovat hakemistossa `src/tests/` ja ne ajetaan komennolla
   `uv run pytest src/tests -v`.
4. Ei `eval()`:ia eikä `exec()`:ia – syöte jäsennetään itse.
5. Julkinen rajapinta: `parse(text) -> matcher` ja apufunktio
   `tokenize(text)`.
6. Virheellinen syöte nostaa `ValueError`in, jossa on selkeä viesti.
7. Työ tehdään pieninä askelina: ensin testi (punainen), sitten
   toteutus (vihreä), sitten commit. Yksi commit per askel.
