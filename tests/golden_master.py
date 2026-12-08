"""Shared helper: plays a full, seeded game and returns everything printed."""
import contextlib
import io
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from trivia import Game  # noqa: E402

GOLDEN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden")
NAMES = ["Chat", "Pet", "Sue", "Bob", "Ann", "Tim"]
SEEDS = range(60)


def play(seed):
    """Play one deterministic game. Player count cycles through 2..5 (legacy crashes with a 6th player)."""
    random.seed(seed)
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        game = Game()
        for name in NAMES[: 2 + seed % 4]:
            game.add(name)
        while True:
            game.roll(random.randrange(5) + 1)
            if random.randrange(9) == 7:
                game_continues = game.wrong_answer()
            else:
                game_continues = game.was_correctly_answered()
            if not game_continues:
                break
    return buffer.getvalue()
