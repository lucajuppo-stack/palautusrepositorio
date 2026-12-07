# Vibe-raportti: Ohtuvaraston verkkokäyttöliittymä

**Työkalu:** OpenCode, Build-agentti (paikallinen agenttiajo, koska Copilotin AI credit -kiintiö oli käytetty)
**Issue (spesifikaatio):** [ohtuvarasto2026#1](https://github.com/lucajuppo-stack/ohtuvarasto2026/issues/1)
**Pull request:** [ohtuvarasto2026#2](https://github.com/lucajuppo-stack/ohtuvarasto2026/pull/2), merge `ae9452d`
**Haara:** `web-ui`

## Mitä tehtiin

Issue kirjoitettiin ensin: neljä käyttötapausta (varaston luonti, listaus, tavaran lisääminen, tavaran ottaminen) hyväksymiskriteereineen, rajaus (ei muokkausta, poistoa, käyttäjätunnuksia eikä tietokantaa) sekä vaatimus automaattisista testeistä, Flaskista ja vihreästä pylintistä. Agentti toteutti issuen sisällön haarassa `web-ui`:

- `src/varastot.py` — `Varastot`-luokka, varastot muistissa, `luo`/`kaikki`/`hae`
- `src/app.py` — `create_app()`, pienet reittien rekisteröintifunktiot, lomakevalidointi ja flash-viestit
- `src/templates/base.html`, `index.html` — luontilomake, varastotaulukko, lisäys- ja ottolomakkeet
- `src/tests/app_test.py` (19 testiä) ja `src/tests/varastot_test.py` (4 testiä)
- `README.md` — käynnistysohje, `pyproject.toml`/`uv.lock` — `flask`

## Miten varmistin, että ratkaisu toimii

1. `uv run pytest src/tests -q` → `36 passed`
2. `uv run coverage run --branch -m pytest` + `coverage report -m` → `app.py` 100 %, `varasto.py` 100 %, `varastot.py` 100 %, yhteensä 100 %
3. `uv run pylint src` → `10.00/10` (`.pylintrc`: max-line-length 80, max-statements 10)
4. Käynnistin sovelluksen itse (`cd src && uv run python app.py`) ja ajoin sen läpi curlilla: varaston luonti, 12.5 litran lisäys, negatiivisen määrän torjunta, ja nimen `Mehu kylmä` kanssa lisäys URL-enkoodattuna → saldo 7.0, tilaa 43.0
5. CI `main`-haarassa: `success` (GitHub Actions, `uv sync`, `coverage run --branch -m pytest`, codecov, `pylint src`)

## Tekikö agentti testit, ja olivatko ne hyviä

Teki. Testit ovat Flaskin test clientillä ajettavia ja kattavat jokaisen hyväksymiskriteerin: tyhjä lista, luonti (myös desimaalitilavuus), tyhjä nimi, ei-numeerinen ja negatiivinen tilavuus, samanniminen varasto, lisäys, ylivuoto, negatiivinen ja ei-numeerinen määrä, otto, saldon loppuun otto sekä tuntematon varasto molemmilla reiteillä. Lisäksi `Varastot`-luokalle on omat yksikkötestit.

Heikkoudet, jotka huomasin lukiessani:

- Väitteet kohdistuvat renderöityyn HTML:ään (`>6.0<`, `"Ei varastoja"`), joten ne ovat herkkiä pohjamuutoksille ja lukujen muotoilulle. Reittien validointifunktioille (`_luonnin_virhe`, `_maaran_virhe`) ei ole omia yksikkötestejä.
- Testit eivät tarkista, että flash-viesti katoaa seuraavalla latauksella, eivätkä testaa kahta samanaikaista lomakelähetystä.
- `nan`/`inf`-tapaus tuli esiin vasta katselmoinnissa, ei agentin omista testeistä.

## Oliko koodi selkeää

Kyllä. `Varasto` pysyi koskemattomana, reitit ovat lyhyitä ja validointi on erotettu nimetyiksi funktioiksi. Rakenteeseen joutui puuttumaan kahdesti: `create_app` oli ensin 17 lausetta (`pylint R0915`, yli rajan 10), ja reittien rekisteröinti jaettiin kolmeksi funktioksi, jotta CI:n pylint menee läpi. Katselmoinnissa korjattiin lisäksi kovakoodattu `secret_key` (nyt ympäristömuuttujasta), käsin kootut lomake-`action`-osoitteet (`url_for`) ja `float()`in hyväksymät `nan`/`inf`.

## Mitä uutta opin
Empä pahemmin oppinut uutta näiden kanssa työskennellyt aika paljon. 

## Arvio: päätyikö agentti toimivaan ja hyvään ratkaisuun

Toimivaan kyllä: kaikki issuen hyväksymiskriteerit täyttyvät, testit ja CI ovat vihreitä ja sovellus toimii oikeasti selaimessa. Hyvässä ratkaisussa on kaksi huomiota: koodi on melkoista säikeistystä `_rekisteroi_*`-funktioihin pylintin lauserajan takia, ja varastot ovat muistissa, joten ne katoavat uudelleenkäynnistyksellä — molemmat ovat issuen rajauksen mukaisia, eivät agentin valintoja.
