POINT_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]
MIN_POINTS_FOR_ENDGAME = 4
DEUCE_POINTS = 3
class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.points1 = 0
        self.points2 = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.points1 = self.points1 + 1
        else:
            self.points2 = self.points2 + 1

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
        point_difference = self.points1 - self.points2
        if point_difference == 1:
            return "Advantage player1"
        if point_difference == -1:
            return "Advantage player2"
        if point_difference >= 2:
            return "Win for player1"
        return "Win for player2"

    def _point_name(self, points):
        return POINT_NAMES[points]
