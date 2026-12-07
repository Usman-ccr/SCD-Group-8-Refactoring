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
| _Member 1_ | _XX-XXXX_ | Repo setup, characterization tests |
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
