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

_(oma arviosi tähän)_

## 2. Pysyikö agentti osassa A minimitoteutuksessa, ja jättikö se testit rauhaan?

_(oma arviosi tähän)_

## 3. Yrittikö agentti missään vaiheessa "huijata", esim. kovakoodaamalla testin odottaman arvon?

_(oma arviosi tähän)_

## 4. Kumpi työnjako, A vai B, tuntui paremmalta, ja miksi?

_(oma arviosi tähän)_
