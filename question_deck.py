from collections import deque


class QuestionDeck:
    """Creates and deals the trivia questions, one queue per category."""

    QUESTIONS_PER_CATEGORY = 50
    CATEGORIES = ("Pop", "Science", "Sports", "Rock")

    def __init__(self, categories=CATEGORIES):
        self._questions = {
            category: deque(
                "%s Question %s" % (category, index)
                for index in range(self.QUESTIONS_PER_CATEGORY)
            )
            for category in categories
        }

    def next_question(self, category):
        return self._questions[category].popleft()
