# Baseline Analysis - Trivia Game (Group 8)

Source: `LuRsT/trivia_kata` (Python). Single file `trivia.py`, one `Game` class (~130 lines) + a driver script.

## 1. Code smells and planned refactorings

| # | Code smell | Where in legacy code | Fowler refactoring | Branch |
|---|-----------|----------------------|--------------------|--------|
| 1 | **Hard-coded I/O, no seam** - 15 direct `print()` calls make the game impossible to test in isolation | `add`, `roll`, `was_correctly_answered`, `wrong_answer`, `_ask_question` | Extract Method (`_say`) + Parameterize Constructor (injectable `output`) = *introduce a seam* | `refactor/introduce-output-seam` |
| 2 | **Large Class / Divergent Change** - `Game` owns question storage, question creation and category-to-question dispatch | `__init__`, `create_rock_question`, `_ask_question` | Extract Class -> `QuestionDeck` | `refactor/extract-question-deck` |
| 3 | **Switch Statements / Duplicated Code** - four near-identical `if category == ...: print(x.pop(0))` blocks, each re-evaluating `_current_category` | `_ask_question` | Replace Conditional with lookup (dict of decks) | `refactor/extract-question-deck` |
| 4 | **Data Clumps / Parallel Arrays** - `players`, `places`, `purses`, `in_penalty_box` are index-aligned lists; `in_penalty_box` initialised with `0` but later `False`/`True` | `__init__`, `add`, everywhere | Replace Data Clump with Object -> Extract Class `Player` | `refactor/extract-player` |
| 5 | **Magic Numbers** - `12`, `11`, `6`, `50`, category squares `0,4,8 / 1,5,9 / 2,6,10` | `roll`, `_current_category`, `_did_player_win`, `__init__` | Replace Magic Number with Symbolic Constant; Extract Class -> `Board` | `refactor/extract-board` |
| 6 | **Complex Conditional** - `_current_category` is a chain of 10 `if`s | `_current_category` | Decompose Conditional / Replace with lookup (`CATEGORIES[place % 4]`) | `refactor/extract-board` |
| 7 | **Duplicated Code** - "move player + announce + ask question" block copied in `roll`; "advance turn pointer" copied 3x; "award coin + announce" copied 2x | `roll`, `was_correctly_answered`, `wrong_answer` | Extract Method (`_move_and_ask_question`, `_end_turn`, `_award_coin`), Consolidate Duplicate Conditional Fragments | `refactor/decompose-game-flow` |
| 8 | **Long Method / Nested Conditionals** - `roll` and `was_correctly_answered` have 3-level nesting | same | Decompose Conditional, Replace Nested Conditional with Guard Clauses | `refactor/decompose-game-flow` |
| 9 | **Poor naming / Feature Envy** - `_did_player_win` returns the *negation* of winning; `Game` manipulates a player's purse | `_did_player_win` | Rename Method, Move Method -> `Player.has_won()` | `refactor/decompose-game-flow` |
| 10 | **Latent defect** - adding a 6th player raises `IndexError` (fixed-size arrays of 6 indexed by `len(players)`) | `add` | Removed as a side-effect of smell 4 (no fixed-size arrays) | `refactor/extract-player` |

Note: the misspelling `"Answer was corrent!!!!"` is **observable output**, so it is intentionally **preserved** to keep
behaviour identical (documented with a comment in the final code).

## 2. Characterization tests

`tests/test_golden_master.py` replays **60 seeded games** (2-5 players) and compares the complete console output
with golden files in `tests/golden/`, recorded from the **untouched legacy code** (`python3 -m tests.record_golden`).

Coverage (verified against the recorded files): correct answers inside and outside the penalty box (42 games
leave the penalty box), failed exits (32 games), wrong answers (49 games), board wrap-around, turn-order
wrap-around, all four categories, and game-over detection.

Rule: **`python3 -m unittest discover` must pass before and after every refactoring commit.**

## 3. Target design

See `docs/design-model.png` (after) and `docs/design-model-before.png` (before).

* `Game` - orchestrates turns only.
* `Player` - name, place, purse, penalty-box state, coin/penalty behaviour.
* `Board` - board size, movement with wrap-around, square -> category mapping.
* `QuestionDeck` - creates and deals questions per category.
* Output is injected (`output` callable) -> testable seam.

## 4. Plan

| Order | Branch | Smells |
|------:|--------|--------|
| 1 | `refactor/introduce-output-seam` | 1 |
| 2 | `refactor/extract-question-deck` | 2, 3 |
| 3 | `refactor/extract-player` | 4, 10 |
| 4 | `refactor/extract-board` | 5, 6 |
| 5 | `refactor/decompose-game-flow` | 7, 8, 9 |
