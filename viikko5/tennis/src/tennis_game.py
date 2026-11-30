POINT_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]
MIN_POINTS_FOR_ENDGAME = 4
DEUCE_POINTS = len(POINT_NAMES) - 1
WIN_BY = 2


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.points1 = 0
        self.points2 = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.points1 += 1
        elif player_name == self.player2_name:
            self.points2 += 1
        else:
            raise ValueError(f"Unknown player: {player_name}")

    def get_score(self):
        if self.points1 == self.points2:
            return self._equal_score()

        if self.points1 >= MIN_POINTS_FOR_ENDGAME or self.points2 >= MIN_POINTS_FOR_ENDGAME:
            return self._endgame_score()

        return f"{self._point_name(self.points1)}-{self._point_name(self.points2)}"

    def _equal_score(self):
        if self.points1 < DEUCE_POINTS:
            return f"{POINT_NAMES[self.points1]}-All"
        return "Deuce"

    def _endgame_score(self):
        leader = self.player1_name if self.points1 > self.points2 else self.player2_name
        point_difference = abs(self.points1 - self.points2)
        if point_difference >= WIN_BY:
            return f"Win for {leader}"
        return f"Advantage {leader}"

    def _point_name(self, points):
        """Palauttaa pistemäärää 0-3 vastaavan tenniksen pisteen nimen.

        Väli on taattu: get_score hoitaa tasatilanteen ja lopputilanteen
        ennen tätä kutsua, joten indeksi ei voi ylittää taulukkoa.
        """
        return POINT_NAMES[points]
