import unittest

from player import Player
from trivia import Game


class PlayerTest(unittest.TestCase):
    def test_new_player_starts_on_square_zero_with_empty_purse(self):
        player = Player("Chat")
        self.assertEqual("Chat", player.name)
        self.assertEqual(0, player.place)
        self.assertEqual(0, player.purse)
        self.assertFalse(player.in_penalty_box)


class GamePlayersTest(unittest.TestCase):
    def test_game_stores_player_objects(self):
        game = Game(output=lambda message: None)
        game.add("Chat")
        self.assertIsInstance(game.players[0], Player)
        self.assertIs(game.players[0], game.current_player)

    def test_six_players_can_be_added(self):
        # The legacy code raised IndexError for the 6th player (fixed-size arrays).
        game = Game(output=lambda message: None)
        for name in ["A", "B", "C", "D", "E", "F"]:
            game.add(name)
        self.assertEqual(6, game.how_many_players)
        self.assertTrue(game.is_playable())


if __name__ == "__main__":
    unittest.main()
