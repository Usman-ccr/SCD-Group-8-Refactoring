# Group 8 Report - Trivia Game Refactoring (SCD)

**Repository:** https://github.com/<ORG-OR-USER>/SCD-Group-8-Refactoring  (replace with your link)
**Release:** https://github.com/<ORG-OR-USER>/SCD-Group-8-Refactoring/releases/tag/v1.0.0

## 1. Group contributions
| Member (Roll No.) | Contribution |
|---|---|
| Member 1 (XX-XXXX) | Repo setup, branch protection, characterization tests, baseline analysis |
| Member 2 (XX-XXXX) | PR #1 output seam, PR #2 `QuestionDeck` |
| Member 3 (XX-XXXX) | PR #3 `Player`, UML diagrams |
| Member 4 (XX-XXXX) | PR #4 `Board`, PR #5 game-flow decomposition, release v1.0.0 |

## 2. Smells -> techniques -> branches -> PRs -> commits
| Smell | Fowler technique | Branch | PR | Commit hashes |
|---|---|---|---|---|
| Hard-coded I/O, no seam (smell 1) | Extract Method + Parameterize Constructor | `refactor/introduce-output-seam` | PR #1 (merge `a780bab`) | 6cd9dd6, f0f8188, 0f1d7c6 |
| Large Class; switch/duplication (smells 2,3) | Extract Class; Replace Conditional with lookup | `refactor/extract-question-deck` | PR #2 (merge `2423150`) | 6e0200f, 75fe2d5, a5773e5 |
| Data Clumps; 6th-player IndexError (smells 4,10) | Replace Data Clump with Object (Extract Class) | `refactor/extract-player` | PR #3 (merge `dbb1c10`) | 4363a96, f59d231, e1f7f8d |
| Magic Numbers; 10-branch conditional (smells 5,6) | Extract Class; Replace Magic Number with Constant; Replace Conditional with lookup | `refactor/extract-board` | PR #4 (merge `461d964`) | 22a5567, 7a185f7, 691e164, 6318be3, 73be478 |
| Duplicated Code; Long Method; Feature Envy (smells 7,8,9) | Extract Method; Guard Clauses; Move Method; Rename | `refactor/decompose-game-flow` | PR #5 (merge `60bca29`) | c4b8557, 17b4797, 0e35913, c013d7f, c0d2a54, 4a53043 |

Additional smells (full list of 10 in `docs/baseline-analysis.md`): hard-coded I/O, large class, switch statements, data clumps, magic numbers, complex conditional, duplicated code, long method, feature envy, latent 6th-player defect.

## 3. Before / after UML class diagrams
**Before:** one God class `Game` (10 attributes, 10 methods) - `docs/design-model-before.png`

![before](design-model-before.png)

**After:** `Game` orchestrates `Player`, `Board`, `QuestionDeck`; output is injected - `docs/design-model.png`

![after](design-model.png)

## 4. Verification
60 seeded games (2-5 players) recorded from the legacy code are replayed after every commit; output is byte-identical. 17 tests in total. `Game` shrank from ~130 lines of nested code to ~80 lines with no method over 12 lines.

## 5. Screenshots
_Insert screenshots of PR #1-#5 (conversation + "All checks passed"), PR #6, and the v1.0.0 Release page here._

## 6. Reflection
Characterization tests were the enabling step: because the legacy code printed directly and held all state in parallel arrays, we first recorded its exact output for 60 seeded games, which let us refactor with confidence that behaviour never changed. Doing one refactoring per feature branch and PR kept each change small and reviewable, made the history read like the refactoring catalogue, and meant any single step could be reverted without touching the others. Introducing a seam (injectable output) before extracting classes made later steps testable, and extracting small classes (`QuestionDeck`, `Player`, `Board`) produced simple code where bugs such as the 6th-player crash disappeared on their own. Branch protection and PR templates forced us to state the smell, technique and test evidence every time, which turned version control into documentation as well as safety.
