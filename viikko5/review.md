# Katselmointiraportti: tennis_refactoring

**Työkalu:** OpenCode, Plan-agentti (paikallinen katselmointi)
**Katselmoitu diff:** `git diff main...tennis_refactoring` — 1 tiedosto, +35/−46 (`viikko5/tennis/src/tennis_game.py`)
**Pull request:** [#2](https://github.com/lucajuppo-stack/palautusrepositorio/pull/2), merge `da3099b`

## Mitä agentti huomasi

| # | Kohta | Huomio | Ratkaisu |
| --- | --- | --- | --- |
| 1 | `tennis_game.py:3` | `DEUCE_POINTS = 3` toistaa tiedon, joka on jo `POINT_NAMES`-taulukossa — taulukon muuttuessa vakio jäisi hiljaisesti vanhaksi | Korjattu: `DEUCE_POINTS = len(POINT_NAMES) - 1` |
| 2 | `tennis_game.py:37` | `leader` kovakoodasi `"player1"`/`"player2"`, vaikka luokka tallentaa pelaajien nimet ja `won_point` validoi niitä vasten. `TennisGame("Alice", "Bob")` olisi kirjannut pisteen Alicelle mutta tulostanut "Win for player1" | Korjattu: `leader` käyttää `self.player1_name` / `self.player2_name` |
| 3 | `tennis_game.py:44` | `_point_name` indeksoi `POINT_NAMES`-taulukkoa suoraan; turvallista vain siksi, että kutsujat takaavat välin 0–3 | Korjattu: invariantti kirjattu docstringiin |
| 4 | `tennis_game.py:26` | Väite, että `MIN_POINTS_FOR_ENDGAME` olisi harhaanjohtava nimi | Hylätty |
| 5 | `tennis_game.py:19` | Uudella `ValueError`illa ei ole testiä | Ei toimenpiteitä, testitiedostoon ei saa koskea |

Korjaukset committiin `8312954`, jonka jälkeen `uv run pytest src/tests -q` → `1 passed`.

Hylkäyksen perustelu: tasatilanteet (myös 4-4) käsitellään `_equal_score`issa ennen lopputilannehaaraa, joten luku 4 tarkoittaa haarassa aina "erisuuri ja vähintään 4" eli juuri lopputilannetta. Nimi on siis täsmällinen. Tämä on hyvä esimerkki siitä, että agentin ehdotus pitää tarkistaa koodin järjestyksestä eikä hyväksyä sellaisenaan.

## Agentin huomaamatonta

- Agentti ei kyseenalaistanut lainkaan `won_point`in `ValueError`-muutosta: se on ainoa kohta, jossa refaktorointi muuttaa toiminnallisuutta, ja sen hyväksyttävyys on ihmisen arvioitava (tehtävänannossa refaktoroinnin pitäisi säilyttää toiminta).
- Agentti ei ajanut `src/index.py`-demoa, joka on tehtävänannon esimerkki. Ajoin sen itse: tulostus on täsmälleen `Love-All` … `Win for player1`, eli rajapinta toimii muutoksen jälkeen.
- Agentti ei huomannut, että `_equal_score` ja `_point_name` lukevat samaa taulukkoa eri tavalla (toinen indeksoi suoraan, toinen metodin kautta) — yhtenäistäminen olisi voinut olla neljäs korjaus, mutta se olisi tuonut lisää välityskerroksia ilman hyötyä.

## Arviot

**Olivatko ehdotetut muutokset hyviä?** Kolme neljästä oli perusteltuja ja pieniä; yksi oli väärä ja hylättiin. Kaikki hyväksytyt korjaukset olivat sellaisia, ettei testitulos muuttunut.

**Kuinka hyödylliseksi koin katselmoinnin:** Jos työskelntelisi muiden kanssa itselle tuntemattomassa projektissa ja halauisi tietää mitä pr on saanut aikaan, niin hyvä työkalu. Lähinnä juuri koodin ymmärtämiseen. Tietty jos käyttäisi tekoälymallia mikä on koulutettu siten että seuraa yhteisiä aiemmin sovittuja sääntöjä.

**Huomasiko agentti jotain, minkä olisin itse jättänyt huomaamatta? Entä jäikö siltä jotain oleellista huomaamatta?** 
Huomasi jotain mitä en itse ollut huomannut. Ei jättänyt mitään oleellista.

**Miltä kommentit tuntuivat verrattuna tiimikaverin antamaan palautteeseen, ja mitä palautteen antamisessa kannattaa ottaa huomioon, kun katselmoijana on ihminen?** 
Palauta tekoälylätä on objektiivista ja täten sen kanssa on vaikea väitellä, tosin jos tekoäly tekee virheen se vastaanottaa palautteen paljon paremmin yleensä tosin ehkä sekin on kiinni siitä miten palautteen antaa. Pointti on että ei tarvitse pelätä sitä että satuttaako toisen tunteita.
