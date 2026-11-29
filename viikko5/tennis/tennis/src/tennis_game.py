POINT_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]
DEUCE_POINTS = 3
ADVANTAGE_START_POINTS = 4


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_points += 1
        else:
            self.player2_points += 1

    def get_score(self):
        if self.player1_points == self.player2_points:
            return self._tied_score()
        if self._is_advantage_or_win_phase():
            return self._advantage_or_win_score()
        return self._regular_score()

    def _is_advantage_or_win_phase(self):
        return (
            self.player1_points >= ADVANTAGE_START_POINTS
            or self.player2_points >= ADVANTAGE_START_POINTS
        )

    def _advantage_or_win_score(self):
        point_difference = self.player1_points - self.player2_points

        if point_difference == 1:
            return "Advantage player1"
        if point_difference == -1:
            return "Advantage player2"
        if point_difference >= 2:
            return "Win for player1"
        return "Win for player2"

    def _tied_score(self):
        if self.player1_points >= DEUCE_POINTS:
            return "Deuce"
        return POINT_NAMES[self.player1_points] + "-All"

    def _regular_score(self):
        return POINT_NAMES[self.player1_points] + "-" + POINT_NAMES[self.player2_points]
#aaaaaaaa need to do this again