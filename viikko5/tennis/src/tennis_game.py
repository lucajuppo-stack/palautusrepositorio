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

        score = ""
        temp_score = 0

        if self.points1 >= 4 or self.points2 >= 4:
            return self._endgame_score()
        
        for i in range(1, 3):
            if i == 1:
                temp_score = self.points1
            else:
                score = score + "-"
                temp_score = self.points2

            if temp_score == 0:
                score = score + "Love"
            elif temp_score == 1:
                score = score + "Fifteen"
            elif temp_score == 2:
                score = score + "Thirty"
            elif temp_score == 3:
                score = score + "Forty"

        return score

    def _equal_score(self):
        if self.points1 == 0:
            return "Love-All"
        if self.points1 == 1:
            return "Fifteen-All"
        if self.points1 == 2:
            return "Thirty-All"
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
