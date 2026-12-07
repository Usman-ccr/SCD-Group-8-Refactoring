import unittest

from question_deck import QuestionDeck


class QuestionDeckTest(unittest.TestCase):
    def test_questions_are_dealt_in_order(self):
        deck = QuestionDeck()
        self.assertEqual("Pop Question 0", deck.next_question("Pop"))
        self.assertEqual("Pop Question 1", deck.next_question("Pop"))

    def test_categories_are_independent(self):
        deck = QuestionDeck()
        deck.next_question("Pop")
        self.assertEqual("Rock Question 0", deck.next_question("Rock"))
        self.assertEqual("Science Question 0", deck.next_question("Science"))
        self.assertEqual("Sports Question 0", deck.next_question("Sports"))

    def test_deck_runs_out_after_fifty_questions(self):
        deck = QuestionDeck()
        for _ in range(50):
            deck.next_question("Sports")
        with self.assertRaises(IndexError):
            deck.next_question("Sports")


if __name__ == "__main__":
    unittest.main()
