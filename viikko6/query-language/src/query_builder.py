from matchers import All, And, HasAtLeast, HasFewerThan, Or, PlaysIn


class QueryBuilder:
    """Kyselyrakentaja, joka kokoaa Matcher-olion ketjutetuista ehdoista.

    Jokainen ehtometodi palauttaa uuden rakentajan, joten erilliset
    ketjut eivät sotke toisiaan. Peräkkäiset ehdot yhdistetään And:lla,
    ja ilman ehtoja build() palauttaa All-olion.
    """

    def __init__(self, matchers=None):
        self._matchers = matchers if matchers is not None else []

    def plays_in(self, team):
        return self._lisaa(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._lisaa(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._lisaa(HasFewerThan(value, attr))

    def one_of(self, *rakentajat):
        """Yhdistää annetut kyselyt Or-ehdoksi."""
        return self._lisaa(Or(*[rakentaja.build() for rakentaja in rakentajat]))

    def _lisaa(self, matcher):
        return QueryBuilder([*self._matchers, matcher])

    def build(self):
        if not self._matchers:
            return All()

        if len(self._matchers) == 1:
            return self._matchers[0]

        return And(*self._matchers)
