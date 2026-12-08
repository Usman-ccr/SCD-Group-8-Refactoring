# Pull request descriptions (copy into GitHub)

## PR #1: Introduce output seam (injectable `output`, `_say`)

**Branch:** `refactor/introduce-output-seam` -> `develop`

**Smell addressed:** Hard-coded I/O, no seam (smell 1)

**Technique applied:** Extract Method + Parameterize Constructor

**Commits:**
- `6cd9dd6` refactor: add injectable output parameter and _say() seam to Game
- `f0f8188` refactor: route all console output through _say()
- `0f1d7c6` test: verify Game writes to injected output

**Tests:** `python3 -m unittest discover` -> all tests pass (60-game golden master unchanged + new unit tests). No behaviour change.

- [x] All tests pass
- [x] Golden-master output identical to legacy
- [x] No unrelated changes mixed in

---

## PR #2: Extract `QuestionDeck` class

**Branch:** `refactor/extract-question-deck` -> `develop`

**Smell addressed:** Large Class; switch/duplication (smells 2,3)

**Technique applied:** Extract Class; Replace Conditional with lookup

**Commits:**
- `6e0200f` refactor: add QuestionDeck class that deals questions per category
- `75fe2d5` test: add QuestionDeck unit tests
- `a5773e5` refactor: replace question lists and category if-chain in Game with QuestionDeck

**Tests:** `python3 -m unittest discover` -> all tests pass (60-game golden master unchanged + new unit tests). No behaviour change.

- [x] All tests pass
- [x] Golden-master output identical to legacy
- [x] No unrelated changes mixed in

---

## PR #3: Replace parallel arrays with `Player` objects

**Branch:** `refactor/extract-player` -> `develop`

**Smell addressed:** Data Clumps; 6th-player IndexError (smells 4,10)

**Technique applied:** Replace Data Clump with Object (Extract Class)

**Commits:**
- `4363a96` refactor: add Player class (name, place, purse, in_penalty_box)
- `f59d231` refactor: replace parallel arrays in Game with Player objects
- `e1f7f8d` test: add Player and sixth-player tests

**Tests:** `python3 -m unittest discover` -> all tests pass (60-game golden master unchanged + new unit tests). No behaviour change.

- [x] All tests pass
- [x] Golden-master output identical to legacy
- [x] No unrelated changes mixed in

---

## PR #4: Extract `Board`; remove magic numbers

**Branch:** `refactor/extract-board` -> `develop`

**Smell addressed:** Magic Numbers; 10-branch conditional (smells 5,6)

**Technique applied:** Extract Class; Replace Magic Number with Constant; Replace Conditional with lookup

**Commits:**
- `22a5567` refactor: add Board class (size, advance, category_at)
- `7a185f7` test: add Board unit tests
- `691e164` refactor: use Board for movement and category lookup in Game
- `6318be3` refactor: replace magic number 6 with Game.COINS_TO_WIN
- `73be478` refactor: QuestionDeck takes its categories from Board.CATEGORIES

**Tests:** `python3 -m unittest discover` -> all tests pass (60-game golden master unchanged + new unit tests). No behaviour change.

- [x] All tests pass
- [x] Golden-master output identical to legacy
- [x] No unrelated changes mixed in

---

## PR #5: Decompose `roll`/`was_correctly_answered`/`wrong_answer`

**Branch:** `refactor/decompose-game-flow` -> `develop`

**Smell addressed:** Duplicated Code; Long Method; Feature Envy (smells 7,8,9)

**Technique applied:** Extract Method; Guard Clauses; Move Method; Rename

**Commits:**
- `c4b8557` refactor: move purse and penalty rules into Player (add_coin, has_won, go_to_penalty_box)
- `17b4797` refactor: extract _move_and_ask_question() and use guard clause in roll()
- `0e35913` refactor: extract _end_turn() to remove duplicated turn-pointer code
- `c013d7f` refactor: extract _award_coin(); replace _did_player_win() with Player.has_won()
- `c0d2a54` refactor: pass category explicitly; remove _ask_question() and _current_category
- `4a53043` test: add game-flow unit tests (game over, penalty box)

**Tests:** `python3 -m unittest discover` -> all tests pass (60-game golden master unchanged + new unit tests). No behaviour change.

- [x] All tests pass
- [x] Golden-master output identical to legacy
- [x] No unrelated changes mixed in


---

## PR #6: Release v1.0.0 (`develop` -> `main`)

Merges the five refactorings (PR #1-#5). Behaviour unchanged (golden master green), 17 tests pass. See `docs/release-notes-v1.0.0.md`.
