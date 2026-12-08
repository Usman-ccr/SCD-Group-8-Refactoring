# Release v1.0.0 - Trivia Game refactoring (Group 8)

Behaviour-preserving refactoring of `LuRsT/trivia_kata`: a single 130-line `Game` class became four cohesive classes.

## Refactorings
- **Introduce output seam (injectable `output`, `_say`)** (Extract Method + Parameterize Constructor) - PR #1
- **Extract `QuestionDeck` class** (Extract Class; Replace Conditional with lookup) - PR #2
- **Replace parallel arrays with `Player` objects** (Replace Data Clump with Object (Extract Class)) - PR #3
- **Extract `Board`; remove magic numbers** (Extract Class; Replace Magic Number with Constant; Replace Conditional with lookup) - PR #4
- **Decompose `roll`/`was_correctly_answered`/`wrong_answer`** (Extract Method; Guard Clauses; Move Method; Rename) - PR #5

## Other
- 60-game golden-master characterization suite recorded from the legacy code, plus unit tests for every new class (17 tests).
- Fixed as side-effect: adding a 6th player no longer raises `IndexError`.
- Intentionally preserved: the `"Answer was corrent!!!!"` output typo (observable behaviour).
- Docs: `docs/baseline-analysis.md`, UML diagrams `docs/design-model*.png`.
