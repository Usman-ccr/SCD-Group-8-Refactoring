class Player:
    """State and rules of one participant in the game."""

    COINS_TO_WIN = 6

    def __init__(self, name):
        self.name = name
        self.place = 0
        self.purse = 0
        self.in_penalty_box = False

    def add_coin(self):
        self.purse += 1

    def go_to_penalty_box(self):
        self.in_penalty_box = True

    def has_won(self):
        return self.purse == self.COINS_TO_WIN
