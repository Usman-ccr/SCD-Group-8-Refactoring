# SCD-Group-8-Refactoring

Refactoring of the **Trivia Game** legacy kata ([LuRsT/trivia_kata](https://github.com/LuRsT/trivia_kata), Python)
for the *Software Construction & Development* assignment (Group 8).
Focus: **Large Class, extract cohesive responsibilities, seams.**

## Project description
Trivia is a console board game: players move around a 12-square board, answer Pop / Science / Sports / Rock
questions, can be sent to a penalty box, and the first player to collect 6 gold coins wins.
The original `Game` class does everything (players, board, questions, scoring, turn order, printing).
We refactor it into small cohesive classes **without changing its observable behaviour** (verified by
golden-master characterization tests).

## Group members
| Name | Roll No. | Role |
|------|----------|------|
| _Member 1_ | SWEN241101092 | Repo setup, characterization tests |
| _Member 2_ | _XX-XXXX_ | Output seam + QuestionDeck |
| _Member 3_ | _XX-XXXX_ | Player extraction |
| _Member 4_ | _XX-XXXX_ | Board + decomposing game flow, release |

## Run instructions
Requires Python 3.8+ (no third-party dependencies).

```bash
python3 trivia.py                      # play one random game
python3 -m unittest discover -v        # run all tests (characterization + unit)
```

## Branching strategy
`main` (protected, PR only) <- `develop` <- `refactor/*` feature branches (one refactoring each).
See `docs/baseline-analysis.md` and `docs/design-model.png`.

## Project structure
| File | Responsibility |
|------|----------------|
| `trivia.py` | `Game` - orchestrates turns; console entry point |
| `player.py` | `Player` - name, place, purse, penalty box, coin/penalty rules |
| `board.py` | `Board` - size, movement wrap-around, square -> category |
| `question_deck.py` | `QuestionDeck` - creates and deals questions |
| `tests/` | golden-master characterization tests + unit tests |
| `docs/` | baseline analysis, UML diagrams, PR texts, release notes, report |

## Changelog
### v1.0.0
- refactor: introduce injectable output seam (`_say`) in `Game` (PR #1)
- refactor: extract `QuestionDeck` class, replace category if-chain with lookup (PR #2)
- refactor: replace parallel arrays with `Player` objects; 6th-player crash removed (PR #3)
- refactor: extract `Board`, replace magic numbers with constants (PR #4)
- refactor: decompose `roll`/`was_correctly_answered`/`wrong_answer` with Extract Method, guard clauses, Move Method (PR #5)
- test: 60-game golden-master characterization suite + unit tests for all new classes
- docs: baseline analysis, before/after UML class diagrams
