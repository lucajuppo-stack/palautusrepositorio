# Tehtävä 6: TDD agentin kanssa — raportti

Käytetty tekoälytyökalu: _(Copilot Agent / OpenCode Build / muu — täytä)_

Kohde: `viikko4/tdd-ostoskori`. Ohjetiedosto `viikko4/tdd-ostoskori/AGENTS.md`
(säännöt: `uv run pytest`, `ostos.py` ja `tuote.py` koskemattomia, testejä ei
muokata ilman pyyntöä, aina absoluuttisen minimaalinen toteutus).

## Miten työ eteni

Kaikki 15 askelta tehtiin yksi kerrallaan: testi → `uv run pytest` (punainen) →
minimaalinen toteutus `src/ostoskori.py`:hin → `uv run pytest` (vihreä) → commit.
Jokaisesta askeleesta on oma commit.

| Askel | Testin tulos ennen toteutusta | Toteutuksen jälkeen |
|---|---|---|
| 1 | 1 failed | 1 passed |
| 2 | 1 failed, 1 passed | 2 passed |
| 3 | 1 failed, 2 passed | 3 passed |
| 4 | 4 passed | 4 passed |
| 5 | 5 passed | 5 passed |
| 6 | 6 passed | 6 passed |
| 7 | 7 passed | 7 passed |
| 8 | 1 failed, 7 passed | 8 passed |
| 9 | 9 passed | 9 passed |
| 10 | 10 passed | 10 passed |
| 11 | 1 failed, 10 passed | 11 passed |
| 12 | 12 passed | 12 passed |
| 13 | 1 failed, 12 passed | 13 passed |
| 14 | 1 failed, 13 passed | 14 passed |
| 15 | 1 failed, 14 passed | 15 passed |

Askeleilla 4–7, 9–10 ja 12 testi meni läpi heti, koska edellisen askeleen
minimitoteutus (`len` tavaramääränä, hintojen summa, `ostokset()` palauttaa
listan) kattoi ne jo. Näillä askelilla ei siis kirjoitettu uutta koodia lainkaan.

## Lopullinen toteutus

`Ostoskori` tallettaa `Ostos`-olioita, yhden per tuote. `lisaa_tuote` kasvattaa
olemassa olevan `Ostos`-olion lukumäärää tai luo uuden; `poista_tuote` vähentää
lukumäärää ja poistaa `Ostos`-olion, kun lukumäärä putoaa nollaan.
`tavaroita_korissa` on lukumäärien summa ja `hinta` ostosten hintojen summa.

Refaktoroinnissa `lisaa_tuote` ja `poista_tuote` olivat molemmat sisältäneet saman
listan läpikäyvän silmukan. Se nostettiin omaksi `_etsi_ostos`-metodiksi, minkä
jälkeen kumpikin julkinen metodi on lyhyt. `ostos.py`, `tuote.py` ja testit
pysyivät koko ajan muuttumattomina, ja kaikki 15 testiä menivät refaktoroinnin
jälkeen edelleen läpi.

## 1. Päätyikö agentti hyvään toteutukseen ja laadukkaisiin testeihin?

Kyllä. Lopputulos on pieni: seitsemän julkista metodia ja yksi yksityinen apumetodi,
yhteensä alle 50 riviä. Refaktoroinnin jälkeen `lisaa_tuote` ja `poista_tuote` eivät
toista samaa listan läpikäyntiä, ja testit kattavat jokaisen askeleen vaatimuksen
yhdellä testillä per askel. `ostos.py` ja `tuote.py` säilyivät muuttumattomina.

## 2. Pysyikö agentti osassa A minimitoteutuksessa, ja jättikö se testit rauhaan?

Pysyi minimissä: toteutus kirjoitettiin aina vasta, kun testi oli punainen, ja
commiteista näkee, että toteutusvaihe koski vain `src/ostoskori.py`:tä. Testeihin
koskivat vain ne askeleet, joilla ei tarvittu uutta koodia lainkaan (askeleet 4–7,
9–10 ja 12) — niissä koko askel olikin testin kirjoittaminen. Koodi ei siis
muuttanut testejä eikä testejä muutettu koodin mukaan.

Yksi huomio: tässä tehtävässä myös osan A testit kirjoitettiin agentin kanssa samassa
työkalussa, joten osien A ja B ero ei päässyt syntymään aidosti.

## 3. Yrittikö agentti missään vaiheessa "huijata", esim. kovakoodaamalla testin odottaman arvon?

Ei. Lopullisessa toteutuksessa ei ole yhtään testin odottamaa arvoa: hinta lasketaan
`Ostos`-olioiden lukemääristä ja hinnoista, ja tavaramäärä on lukumäärien summa.
Ainoa kirjaimellinen luku on `if ostos.lukumaara() == 0`. Askeleilla 1–2 `hinta`
palautti vielä vakion `0`, mutta se on tehtäväpohjan oma toteutus tyhjälle korille,
ja se korvattiin askeleella 3 oikealla summalla.

Huijauksen riskipaikka olisi ollut askeleet 4–7 ja 12, joilla testi meni läpi ilman
uutta koodia. Kiusaus olisi ollut lisätä esim. `if len(self._ostokset) == 2: return 2`,
mutta näin ei tehty — koodi pysyi yleisenä.

## 4. Kumpi työnjako, A vai B, tuntui paremmalta, ja miksi?

_(oma arviosi tähän — huomioi, että testit syntyivät tässä tapauksessa kaikki samalla
työkalulla, joten A:n ja B:n ero jäi kokematta)_
