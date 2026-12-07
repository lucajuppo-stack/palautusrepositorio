# Raportti: suunnittele ensin, toteuta sitten (viikko 6, tehtävä 7)

Työkalu: Hermes Agentille annettiin ohjetiedosto
`query-language/AGENTS.md` ja tehtävänanto kolmella reunaehdolla:
hyödynnä olemassa olevaa `QueryBuilder`ia toteuttamatta matcher-logiikkaa
uudelleen, kirjoita yksikkötestit ja jaa työ pieniin erikseen
varmistettaviin askeliin.

## Miltä agentin ensimmäinen suunnitelma näytti, ja mitä siihen muutettiin?

Ensimmäinen suunnitelma (tallessa tiedostossa
`query-language/PLAN.md`) oli kahdeksanosainen: tokenizer, yksi
yhtäsuuruusehto, `>=`/`<`-ehdot, `and`-ketju, `or` sidontoineen,
virhetilanteet ja päästä-päähän-tarkistus. Kielioppi oli rekursiivisesti
laskeutuva:

```
query    := and_expr ( "or" and_expr )*
and_expr := ehto ( "and" ehto )*
ehto     := ATTR "=" ARVO | ATTR ">=" LUKU | ATTR "<" LUKU
```

Suunnitelman omaperäisin kohta oli `or`:n kokoaminen
`QueryBuilder().one_of(*haarat)`illa **tyhjältä** rakentajalta. Perustelu
oli, että `one_of` lisää `Or`-olion kutsujan ehtolistan jatkoksi, joten
ensimmäiseltä haaralta kutsuttuna haaran ehdot jäisivät `And`-tasolle
`Or`:in ulkopuolelle ja `a and b or c` tulkittaisiin väärin.

Suunnitelmaan pyydettiin muutos: kieleen lisätään `not`-operaatio.
Muutos ei ollut kosmeettinen, vaan se kaatoi `one_of`-ratkaisun:
`QueryBuilder`illa ei ole `not`-metodia, joten negaatio olisi pitänyt
saada rakentajan ketjuun joko muuttamalla `QueryBuilder`ia tai kiertämällä
sen rajapintaa. Suunnitelman versiossa 2 lausekkeiden kokoaminen siirrettiin
matcher-tasolle: `and` -> `And(*ehdot)`, `or` -> `Or(*haarat)`,
`not` -> `Not(termi)`. Yksittäiset ehdot kootaan edelleen
`QueryBuilder`illa (`plays_in`, `has_at_least`, `has_fewer_than`), joten
reunaehto "hyödynnä olemassa olevaa rakentajaa" täyttyy eikä mitään
matcher-logiikkaa toteutettu uudelleen. Kielioppi sai `termi`-säännön:

```
and_expr := termi ( "and" termi )*
termi    := "not" termi | ehto
```

## Noudattiko agentti suunnitelmaa toteutusvaiheessa?

Noudatti. Askeleet toteutettiin järjestyksessä ja jokaiselle ajettiin
testit sekä ennen toteutusta että sen jälkeen:

| Askel | Ennen toteutusta (punainen) | Toteutuksen jälkeen (vihreä) |
|---|---|---|
| 1. `tokenize` | `ModuleNotFoundError: No module named 'query_parser'` | 5 passed |
| 2–3. ehdot `=`, `>=`, `<` | `ImportError: cannot import name 'parse'` | 10 passed |
| 4–5. `and`, `or`, sidonta | 6 failed (`ValueError: Odottamaton token: 'and'`) | 16 passed |
| 6. `not` | 4 failed (`TestNot`) | 26 passed |
| 7. virhetilanteet | – (ks. huomio) | 26 passed |
| 8. päästä päähän | – | 5/5 tarkistusta |

Huomioitavaa: askeleen 7 virhetestit olivat jo vihreitä, kun ne
kirjoitettiin, koska jäsennin validoi syötettä jo aiempien askelten
yhteydessä (`_seuraava` nostaa `ValueError`in kesken loppuvasta
kyselystä, `_luku` ei-numeerisesta arvosta ja `jasenna` ylimääräisestä
tokenista). Askel ei siis tuottanut uutta tuotantokoodia, vain testit.

Suunnitelmasta poikettiin yhdessä yksityiskohdassa: suunnitelma lupasi
askeleelle 8 myös `src/index.py`:n tulostuksen vertailun. Lisäksi
`index.py` muutettiin näyttämään molemmat esimerkkikyselyt, jotta
`uv run python src/index.py` toimii tehtävänannon mukaisena demona.
Muuten toteutus seurasi suunnitelmaa.

## Oliko agentin tuottama koodi ymmärrettävää ja rakenteeltaan selkeää?

Pääosin kyllä. Jäsennin on 127 riviä ja jakautuu kolmeen selvään osaan:
`tokenize` (säännöllinen lauseke), `_Parser` (yksi metodi per kieliopin
sääntö: `_tai_lauseke`, `_ja_lauseke`, `_termi`, `_ehto`, `_luku`) ja
julkinen `parse`. Metodien nimet vastaavat kieliopin sääntöjä, joten
koodia lukiessa näkee suoraan, mitä sääntöä mikäkin metodi käsittelee.
Sidonta toteutuu pelkällä kutsuhierarkialla — `not` on syvin, `or`
ylin — eikä erillistä presedenssitaulukkoa tarvita.

Kolme asiaa, jotka olisin itse kirjoittanut toisin:

1. `_ehto` käsittelee `=`-operaattorin erikoistapauksena (arvo on
   joukkueen nimi, ei luku). Se on kieliopin mukaista mutta hieman
   epäsymmetristä: `>=` ja `<` lukevat luvun apumetodilla, `=` ei.
2. `parse("team = NYR and ")` tuottaa virheen "Kysely loppui kesken",
   mikä on ymmärrettävää mutta ei kerro, että vika on `and`-sanan
   jälkeisessä tyhjyydessä.
3. Testit käyttävät kiinteää kuuden pelaajan listaa, joten ne eivät
   tarkista, että ehdot toimivat oikeasti `Player`-luokan
   `points`-propertyn kanssa — tämän kattaa vain yksi testi
   (`points >= 100`).

Testikattavuus on kohtuullinen: 26 testiä kattavat tokenizerin,
yksittäiset ehdot, `and`/`or`/`not`-yhdistelmät, sidonnan (`not`
vahvempi kuin `and`, `and` vahvempi kuin `or`) ja kuusi virhetilannetta.
Agentti kirjoitti testit ensin ja korjasi kaksi omaa
odotusarvoaan matkan varrella (`points >= 100` palauttaa kaksi pelaajaa,
ei yhtä; eräs vertailu tehtiin lajittelemattomana). Kumpikaan ei johtunut
tuotantokoodin virheestä, mutta ne kertovat, että testien odotusarvot
kannattaa ajaa läpi eikä luottaa siihen, että ne ovat oikein.

Lopuksi varmistettiin oikealla datalla (2024-25, 899 pelaajaa), että
molemmat tehtävänannon esimerkit tuottavat täsmälleen oikeat pelaajat ja
että merkkijonomuotoinen kysely antaa saman tuloksen kuin tehtävän 6
`QueryBuilder`-kysely. Lisäksi `not`-toiminto tarkistettiin oikealla
datalla kahta eri kautta vasten koottua matcheria vasten.

## Mitä uutta opin

Nykytyökalut kehittyvät hurjaa vauhtia. On hyödyllistä olla hereillä ja jatkuvasti seurata uusimpien työkalujen kehitystä. Katsomalla omaa kehitys työn prosesseja niinkuin ne olisi ykdi suuri ohjelma. Täytyy myös löytää työkalut jotka toimivat sinulle ja sinun tehtäviin. Ei kannata yrittää ottaa kaikkia uusia työkaluja käyttöön vain, koska ne on siistejä. 
