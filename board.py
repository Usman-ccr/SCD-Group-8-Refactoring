class Board:
    """The circular board: movement with wrap-around and square -> category mapping."""

    SIZE = 12
    CATEGORIES = ("Pop", "Science", "Sports", "Rock")

    def advance(self, place, steps):
        return (place + steps) % self.SIZE

    def category_at(self, place):
        return self.CATEGORIES[place % len(self.CATEGORIES)]
