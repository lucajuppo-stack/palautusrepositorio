# Tehtävä 4: testikoodin siistiminen agentin avulla

Käytetty työkalu: Hermes Agent

Tehtävän kohde: `viikko4/verkkokauppa/src/tests/kauppa_test.py` (tehtävän 3 testit).

Agentille annettu pyyntö lyhyesti: siirrä kaikille testeille yhteiset alustukset
`setUp`-metodiin poistamalla toisteisuus, testien toiminnallisuutta muuttamatta.

## Mitä agentti muutti

- `setUp` luo `pankki_mock`-, `viitegeneraattori_mock`- ja `varasto_mock`-mockit sekä
  `kauppa`-olion (`viitegeneraattori_mock.uusi.return_value = 42`).
- Jokaisessa testissä olleet `varasto_saldo`- ja `varasto_hae_tuote`-funktiot korvattiin
  `setUp`issa määritellyillä `self.tuotteet`- ja `self.saldot`-sanakirjoilla, joihin
  `side_effect`-toteutukset nojaavat.
- Testeihin jäi vain ostoskorin kasaaminen ja tarkistus. Loppuunmyytyä tuotetta
  testaava testi ilmaisee eronsa yhdellä rivillä: `self.saldot[2] = 0`.

## Mitatut luvut

| Mittari | Ennen | Jälkeen |
|---|---|---|
| Rivimäärä (`wc -l`) | 153 | 83 |
| Tarkistuksia (`assert_`) | 5 | 5 |
| Testejä | 5 | 5 |
| Testien tulos | 5 passed | 5 passed |

`assert_called_with` säilyi kaikissa neljässä argumentit tarkistavassa testissä samoilla
arvoilla (`"pekka", 42, "12345", "33333-44455", 5 / 9 / 10 / 5`). Ensimmäisen testin
`assert_called()` jätettiin ennalleen, koska se on tehtäväpohjassa tarkoituksella väljempi.

## 1. Poistiko agentti toisteisuuden järkevästi? Onko testikoodi nyt helpommin luettavaa?

Testikoodi on omasta mielestä helpommin luettavaa. Rivien määrä melkein puolittui. Nytten alussa käytännössä alustetaan testiympäristö ja sitten vain lisätään tuotteita ja testataan.

## 2. Muuttiko agentti testien toiminnallisuutta, esim. poistiko tai heikensikö se tarkistuksia?

Tarkistuksien sekä testien määrä pysyi samana. Ei poistanut tai heikentänyt tuloksia. Mainitsin aiemmin että alussa alustetaan testiympäristö ja tämä helpottaa luettavuutta, mutta tämä on mielipiteestä kiinni, monet voisivat argumentoida että per testi olisi hyvöolla näkyvillä luvut.

## 3. Jouduitko korjaamaan agentin tekemiä muutoksia itse tai pyytämään siltä muutoksia? Mitä ja miksi?

En joutunut pyytämään muutoksia tai korjaamaan niitä. 
