# Suunnitelma: merkkijonomuotoinen kyselykieli (viikko 6, tehtävä 7)

## Tavoite

`parse("team = NYR and goals >= 10 and goals < 20")` palauttaa Matcher-olion,
jota `Statistics.matches` voi käyttää. Tuloksen tulee olla sama kuin
tehtävän 5 kyselyrakentajalla muodostetun kyselyn.

## Reunaehdot (tehtävänanto)

- Toteutus hyödyntää olemassa olevaa `QueryBuilder`-luokkaa; matcher-luokkien
  logiikkaa ei toteuteta uudelleen.
- Toteutukselle tehdään yksikkötestit.
- Toteutus jaetaan pieniin askeliin, joiden toimivuus varmistetaan erikseen.

## Kielioppi

```
query    := and_expr ( "or" and_expr )*
and_expr := ehto ( "and" ehto )*
ehto     := ATTR "=" ARVO          -> PlaysIn(ARVO)
          | ATTR ">=" LUKU         -> HasAtLeast(LUKU, ATTR)
          | ATTR "<"  LUKU         -> HasFewerThan(LUKU, ATTR)
```

`and` sitoo vahvemmin kuin `or`, joten
`a and b or c and d` jäsennetään `(a and b) or (c and d)`.

## Tiedostot

- `src/query_parser.py` – `tokenize(text)`, `parse(text)` ja sisäinen
  `_Parser`-luokka.
- `src/tests/query_parser_test.py` – yksikkötestit (pytest).

## Askeleet

1. `tokenize`: pilkkoo syötteen tokeneiksi (sana, operaattori, luku,
   `and`, `or`). Testit: tavallinen kysely, ylimääräiset välilyönnit,
   tuntematon merkki.
2. Yksi yhtäsuuruusehto: `team = NYR` -> `QueryBuilder().plays_in("NYR")`.
   Testi vertaa käsin koottuun matcheriin.
3. `>=` ja `<` -ehdot: `goals >= 10` -> `has_at_least`,
   `goals < 20` -> `has_fewer_than`. Testit dummy-pelaajilla (ei verkkoa).
4. `and`-ketju: useampi ehto peräkkäin samaan `QueryBuilder`-ketjuun.
5. `or` ja presedenssi: haarat jäsennetään `and_expr`-funktiolla ja
   yhdistetään `QueryBuilder().one_of(*haarat)`illa. Testi: tehtävän 6
   merkkijono tuottaa saman pelaajajoukon kuin käsin koottu kysely.
6. Virhetilanteet: tyhjä syöte, puuttuva arvo, tuntematon operaattori ->
   `ValueError`. Testit jokaiselle.
7. Päästä päähän: tehtävän 5 ja 6 esimerkkikyselyt oikealla datalla
   (`players.txt`, 2024-25) ja tulostuksen vertailu odotettuihin pelaajiin.

## Ratkaisut ja perustelut

- **`or` kootaan tyhjällä rakentajalla.** `one_of` lisää `Or`-olion *oman*
  ehtolistansa jatkoksi. Jos sitä kutsuttaisiin ensimmäiseltä haaralta,
  haaran ehdot päätyisivät `And`-tasolle `Or`:in ulkopuolelle ja kysely
  olisi väärä. Siksi haarat kerätään listaan ja yhdistetään
  `QueryBuilder().one_of(*haarat)`illa, jolloin tuloksena on puhdas `Or`.
- **Ei uusia matcher-luokkia.** `=`, `>=` ja `<` vastaavat suoraan
  olemassa olevia `PlaysIn`, `HasAtLeast` ja `HasFewerThan`-luokkia, ja
  `and`/`or` hoituvat `QueryBuilder`illa.
- **Ei `eval()`:ia.** Syöte jäsennetään käsin (tokenizer + rekursiivinen
  laskeutuva jäsennin), koska syöte tulee käyttäjän syötteestä.
- **Testit ilman verkkoa.** Dummy-`Player`-oliot kattavat ehdot ja
  presedenssin; oikea data tarkistetaan vasta päästä-päähän-vaiheessa.

## Testaus

`uv run pytest src/tests -v`. Päästä-päähän: `uv run python src/index.py`
tulostaa tehtävän esimerkkien mukaiset pelaajat.
