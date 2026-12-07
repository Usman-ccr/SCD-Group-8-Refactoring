import contextlib
import io
import unittest

from trivia import Game


class OutputSeamTest(unittest.TestCase):
    def test_game_writes_to_injected_output(self):
        lines = []
        Game(output=lines.append).add("Chat")
        self.assertEqual(["Chat was added", "They are player number 1"], lines)

    def test_default_output_is_still_the_console(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            Game().add("Chat")
        self.assertEqual("Chat was added\nThey are player number 1\n", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
