# Suunnitelma: merkkijonomuotoinen kyselykieli (viikko 6, tehtävä 7)

> Versio 2. Tähän versioon lisättiin pyynnöstä `not`-operaatio, ja samalla
> tarkennettiin miten lausekkeet kootaan (ks. *Ratkaisut ja perustelut*).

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
and_expr := termi ( "and" termi )*
termi    := "not" termi | ehto
ehto     := ATTR "=" ARVO          -> PlaysIn(ARVO)
          | ATTR ">=" LUKU         -> HasAtLeast(LUKU, ATTR)
          | ATTR "<"  LUKU         -> HasFewerThan(LUKU, ATTR)
```

Sidonta: `not` sitoo vahvimmin, sitten `and`, sitten `or`. Eli
`not team = NYR and goals >= 10 or team = EDM` on
`((not (team = NYR)) and (goals >= 10)) or (team = EDM)`.
`not not x` on sallittu ja tarkoittaa samaa kuin `x`.

## Tiedostot

- `src/query_parser.py` – `tokenize(text)`, `parse(text)` ja sisäinen
  `_Parser`-luokka.
- `src/tests/query_parser_test.py` – yksikkötestit (pytest).

## Askeleet

1. `tokenize`: pilkkoo syötteen tokeneiksi (nimi, operaattori, luku,
   `and`, `or`, `not`). Testit: tavallinen kysely, ylimääräiset välilyönnit,
   tuntematon merkki.
2. Yhtäsuuruusehto: `team = NYR` -> `QueryBuilder().plays_in("NYR").build()`.
3. `>=` ja `<` -ehdot: `goals >= 10` -> `has_at_least`,
   `goals < 20` -> `has_fewer_than`. Testit dummy-pelaajilla (ei verkkoa).
4. `and`-ketju: useampi termi yhdistetään `And`-matcheriksi; yhden termin
   tapauksessa palautetaan pelkkä ehto (ei turhaa `And`-käärettä).
5. `or` ja sidonta: haarat jäsennetään `and_expr`-funktiolla ja yhdistetään
   `Or`-matcheriksi. Testi: tehtävän 6 merkkijono tuottaa saman
   pelaajajoukon kuin käsin koottu kysely.
6. `not`: `_termi` käärii seuraavan termin `Not`-matcheriin; testit
   `not team = NYR`, `not not team = NYR` ja `team = NYR and not goals >= 2`.
7. Virhetilanteet: tyhjä syöte, puuttuva arvo, tuntematon operaattori,
   ylimääräinen token -> `ValueError`. Testit jokaiselle.
8. Päästä päähän: tehtävän 5 ja 6 esimerkkikyselyt oikealla datalla
   (`players.txt`, 2024-25) ja tulostuksen vertailu odotettuihin pelaajiin.

## Ratkaisut ja perustelut

- **Yksittäinen ehto kootaan `QueryBuilder`illa.** `team = X` menee
  `plays_in`-metodiin, `>=` `has_at_least`iin ja `<` `has_fewer_than`iin,
  joten attribuuttien käsittelyä (esim. `getattr`) ei toteuteta uudelleen.
- **Lausekkeet kootaan `And`/`Or`/`Not`-matchereilla.** Ensimmäinen
  suunnitelma kytki haarat `QueryBuilder().one_of(*haarat)`illa. Se toimii,
  mutta `not`-pyynnön jälkeen se osoittautui huonommaksi: rakentajalla ei
  ole `not`-metodia, joten negaatio olisi pitänyt saada rakentajan ketjuun
  joko muuttamalla `QueryBuilder`ia tai kiertämällä sen rajapintaa.
  Matcher-tasolla `And`/`Or`/`Not` ovat jo olemassa olevia luokkia, joten
  niiden käyttö ei toista mitään logiikkaa — ja `one_of`-kutsun ansa
  (Or lisätään kutsujan ehtolistan jatkoksi) jää kokonaan pois.
- **Ei `eval()`:ia.** Syöte jäsennetään käsin (tokenizer + rekursiivinen
  laskeutuva jäsennin).
- **Testit ilman verkkoa.** Dummy-`Player`-oliot kattavat ehdot,
  sidonnan ja negaation; oikea data tarkistetaan vasta vaiheessa 8.

## Testaus

`uv run pytest src/tests -v`. Päästä-päähän: `uv run python src/index.py`
tulostaa tehtävän esimerkkien mukaiset pelaajat.
