# GitHub setup and release commands (Group 8)

The local repo already contains the full history (5 feature branches, `--no-ff` merges that mirror the PRs, tag `v1.0.0`).
To get **real PRs on GitHub**, push the branches *as they were before merging*, then merge on GitHub:

```bash
# 0. On GitHub: fork LuRsT/trivia_kata, rename the fork to SCD-Group-8-Refactoring (public)
#    (or create an empty public repo with that name)
git remote add origin https://github.com/<ORG-OR-USER>/SCD-Group-8-Refactoring.git

# 1. Initial state: main = README commit, develop = baseline docs/tests (before any refactoring merge)
git push -f origin 6503cf1:refs/heads/main      # (-f only needed if you forked; do this BEFORE protecting main)
git push -f origin fbe49c2:refs/heads/develop

# 2. Push the 5 feature branches
git push origin refactor/introduce-output-seam refactor/extract-question-deck \
               refactor/extract-player refactor/extract-board refactor/decompose-game-flow

# 3. Protect main: Settings > Branches > Add rule > main > "Require a pull request before merging"

# 4. Open one PR per branch (base: develop) with the text from docs/pull-requests.md.
#    Merge in order #1 -> #5 with "Create a merge commit".
#    (gh pr create --base develop --head refactor/extract-player --title "..." --body-file ...)

# 5. Final PR: develop -> main ("Release v1.0.0"), merge it.

# 6. Tag and release from the updated main
git fetch origin && git checkout main && git reset --hard origin/main
git tag -a v1.0.0 -m "Release v1.0.0" && git push origin v1.0.0
gh release create v1.0.0 --title "v1.0.0" --notes-file docs/release-notes-v1.0.0.md
```
After merging on GitHub, the *merge-commit* hashes and PR links change; the per-branch commit hashes stay the same.
Update the PR column of the table in `docs/group-report.md` with the real PR URLs, add screenshots and member names.
