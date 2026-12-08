import unittest

from board import Board


class BoardTest(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    def test_advance_within_board(self):
        self.assertEqual(7, self.board.advance(4, 3))

    def test_advance_wraps_around_after_square_eleven(self):
        self.assertEqual(0, self.board.advance(11, 1))
        self.assertEqual(3, self.board.advance(10, 5))

    def test_category_layout_matches_legacy_squares(self):
        expected = {
            "Pop": (0, 4, 8),
            "Science": (1, 5, 9),
            "Sports": (2, 6, 10),
            "Rock": (3, 7, 11),
        }
        for category, squares in expected.items():
            for square in squares:
                self.assertEqual(category, self.board.category_at(square))


if __name__ == "__main__":
    unittest.main()
