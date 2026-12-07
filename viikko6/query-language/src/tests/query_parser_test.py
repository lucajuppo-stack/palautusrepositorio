import pytest

from player import Player
from query_builder import QueryBuilder
from query_parser import parse, tokenize

PELAAJAT = [
    Player("Alexis Lafrenière", "NYR", 17, 28),
    Player("Adam Fox", "NYR", 10, 51),
    Player("Zac Jones", "NYR", 1, 10),
    Player("Connor McDavid", "EDM", 26, 74),
    Player("Leon Draisaitl", "EDM", 52, 54),
    Player("Nick Seeler", "PHI", 3, 17),
]


def tulokset(matcher):
    return [pelaaja.name for pelaaja in PELAAJAT if matcher.test(pelaaja)]


class TestTokenizer:
    def test_pilkkoo_yksinkertaisen_kyselyn(self):
        assert tokenize("team = NYR") == ["team", "=", "NYR"]

    def test_pilkkoo_ja_ja_tai_sanat(self):
        assert tokenize("goals >= 10 and assists < 5 or team = PHI") == [
            "goals", ">=", "10", "and", "assists", "<", "5", "or",
            "team", "=", "PHI",
        ]

    def test_sietaa_ylimaaraiset_valilyonnit(self):
        assert tokenize("  team   =    NYR  ") == ["team", "=", "NYR"]

    def test_pilkkoo_not_sanan(self):
        assert tokenize("not team = NYR") == ["not", "team", "=", "NYR"]

    def test_tuntematon_merkki_nostaa_virheen(self):
        with pytest.raises(ValueError):
            tokenize("team = NYR & goals >= 10")


class TestYksittainenEhto:
    def test_team_ehto(self):
        assert tulokset(parse("team = NYR")) == [
            "Alexis Lafrenière", "Adam Fox", "Zac Jones",
        ]

    def test_team_ehto_vastaa_kyselyrakentajaa(self):
        assert tulokset(parse("team = PHI")) == ["Nick Seeler"]

    def test_vahintaan_ehto(self):
        assert tulokset(parse("goals >= 20")) == ["Connor McDavid", "Leon Draisaitl"]

    def test_vahemman_kuin_ehto(self):
        assert tulokset(parse("goals < 5")) == ["Zac Jones", "Nick Seeler"]

    def test_attribuuttina_voi_kayttaa_pisteita(self):
        assert tulokset(parse("points >= 100")) == ["Connor McDavid", "Leon Draisaitl"]


class TestJaTai:
    def test_and_yhdistaa_kaksi_ehtoa(self):
        assert tulokset(parse("team = NYR and goals >= 15")) == ["Alexis Lafrenière"]

    def test_and_yhdistaa_kolme_ehtoa(self):
        assert tulokset(parse("team = EDM and goals >= 20 and assists >= 60")) == [
            "Connor McDavid"
        ]

    def test_and_vastaa_kyselyrakentajaa(self):
        kasin = QueryBuilder().plays_in("NYR").has_at_least(10, "goals").build()
        assert tulokset(parse("team = NYR and goals >= 10")) == tulokset(kasin)

    def test_or_yhdistaa_kaksi_ehtoa(self):
        assert tulokset(parse("team = PHI or team = EDM")) == [
            "Connor McDavid", "Leon Draisaitl", "Nick Seeler",
        ]

    def test_and_sitoo_vahvemmin_kuin_or(self):
        assert tulokset(parse("team = NYR and goals >= 15 or team = PHI")) == [
            "Alexis Lafrenière", "Nick Seeler",
        ]

    def test_or_ketju_toimii_usealla_haaralla(self):
        assert tulokset(
            parse("goals >= 50 or goals >= 25 or team = PHI")
        ) == ["Connor McDavid", "Leon Draisaitl", "Nick Seeler"]


class TestNot:
    def test_not_kaantaa_ehdon(self):
        assert tulokset(parse("not team = NYR")) == [
            "Connor McDavid", "Leon Draisaitl", "Nick Seeler",
        ]

    def test_not_not_on_sama_kuin_ehto(self):
        assert tulokset(parse("not not team = NYR")) == tulokset(parse("team = NYR"))

    def test_not_yhdessa_and_ehdon_kanssa(self):
        assert tulokset(parse("team = NYR and not goals >= 2")) == ["Zac Jones"]

    def test_not_sitoo_vahvemmin_kuin_and(self):
        assert tulokset(parse("not team = NYR and goals >= 50")) == ["Leon Draisaitl"]


class TestVirhetilanteet:
    def test_tyhja_syote(self):
        with pytest.raises(ValueError):
            parse("")

    def test_puuttuva_arvo(self):
        with pytest.raises(ValueError):
            parse("team =")

    def test_puuttuva_operaattori(self):
        with pytest.raises(ValueError):
            parse("team NYR")

    def test_luvun_paikalla_teksti(self):
        with pytest.raises(ValueError):
            parse("goals >= paljon")

    def test_ylimaarainen_token(self):
        with pytest.raises(ValueError):
            parse("team = NYR team = EDM")

    def test_virheellinen_syote_ei_kaada_ohjelmaa(self):
        with pytest.raises(ValueError) as virhe:
            parse("team = NYR and ")
        assert "loppui kesken" in str(virhe.value)
