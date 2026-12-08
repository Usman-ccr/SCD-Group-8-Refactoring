import unittest

from trivia import Game


class GameFlowTest(unittest.TestCase):
    def setUp(self):
        self.lines = []
        self.game = Game(output=self.lines.append)
        self.game.add("Chat")
        self.game.add("Pet")

    def test_game_ends_when_a_player_collects_six_coins(self):
        results = []
        for _ in range(11):  # players alternate; Chat answers 6 correctly on call 11
            self.game.roll(1)
            results.append(self.game.was_correctly_answered())
        self.assertEqual([True] * 10 + [False], results)
        self.assertIn("Chat now has 6 Gold Coins.", self.lines)

    def test_wrong_answer_sends_player_to_penalty_box_and_passes_turn(self):
        self.game.roll(1)
        self.assertTrue(self.game.wrong_answer())
        self.assertIn("Chat was sent to the penalty box", self.lines)
        self.assertEqual("Pet", self.game.current_player.name)

    def test_even_roll_keeps_player_in_penalty_box(self):
        self.game.roll(1)
        self.game.wrong_answer()
        self.game.roll(1)
        self.game.was_correctly_answered()
        self.game.roll(2)
        self.assertIn("Chat is not getting out of the penalty box", self.lines)
        self.assertTrue(self.game.was_correctly_answered())
        self.assertEqual(0, self.game.players[0].purse)


if __name__ == "__main__":
    unittest.main()
