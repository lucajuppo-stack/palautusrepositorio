"""Merkkijonomuotoisen kyselykielen jäsennin.

Kysely muunnetaan Matcher-olioksi, jonka voi antaa Statistics.matches-
metodille. Kielioppi:

    query    := and_expr ( "or" and_expr )*
    and_expr := termi ( "and" termi )*
    termi    := "not" termi | ehto
    ehto     := ATTR "=" ARVO | ATTR ">=" LUKU | ATTR "<" LUKU
"""

import re

from matchers import And, Not, Or
from query_builder import QueryBuilder

TOKENI = re.compile(r"\s*(>=|<|=|and\b|or\b|not\b|[A-Za-z_][A-Za-z0-9_]*|\d+)")


def tokenize(text):
    """Pilkkoo kyselyn tokeneiksi."""
    tokens = []
    kohta = 0

    while kohta < len(text):
        if not text[kohta:].strip():
            break

        osuma = TOKENI.match(text, kohta)
        if osuma is None:
            raise ValueError(f"Tuntematon merkki kohdassa {kohta}: {text[kohta]!r}")

        tokens.append(osuma.group(1))
        kohta = osuma.end()

    return tokens


class _Parser:
    """Rekursiivinen laskeutuva jäsennin tokeneille."""

    def __init__(self, tokens):
        self._tokens = tokens
        self._kohta = 0

    def _katso(self):
        if self._kohta >= len(self._tokens):
            return None

        return self._tokens[self._kohta]

    def _seuraava(self):
        token = self._katso()

        if token is None:
            raise ValueError("Kysely loppui kesken")

        self._kohta += 1
        return token

    def jasenna(self):
        matcher = self._tai_lauseke()
        jäljellä = self._katso()

        if jäljellä is not None:
            raise ValueError(f"Odottamaton token: {jäljellä!r}")

        return matcher

    def _tai_lauseke(self):
        haarat = [self._ja_lauseke()]

        while self._katso() == "or":
            self._seuraava()
            haarat.append(self._ja_lauseke())

        if len(haarat) == 1:
            return haarat[0]

        return Or(*haarat)

    def _ja_lauseke(self):
        ehdot = [self._termi()]

        while self._katso() == "and":
            self._seuraava()
            ehdot.append(self._termi())

        if len(ehdot) == 1:
            return ehdot[0]

        return And(*ehdot)

    def _termi(self):
        if self._katso() == "not":
            self._seuraava()
            return Not(self._termi())

        return self._ehto()

    def _ehto(self):
        attribuutti = self._seuraava()
        operaattori = self._seuraava()

        if operaattori == "=":
            return QueryBuilder().plays_in(self._seuraava()).build()

        if operaattori == ">=":
            return QueryBuilder().has_at_least(self._luku(), attribuutti).build()

        if operaattori == "<":
            return QueryBuilder().has_fewer_than(self._luku(), attribuutti).build()

        raise ValueError(f"Tuntematon operaattori: {operaattori!r}")

    def _luku(self):
        token = self._seuraava()

        try:
            return int(token)
        except ValueError as virhe:
            raise ValueError(f"Odottamassa lukua, saatiin {token!r}") from virhe


def parse(text):
    """Muuntaa merkkijonomuotoisen kyselyn Matcher-olioksi."""
    return _Parser(tokenize(text)).jasenna()
