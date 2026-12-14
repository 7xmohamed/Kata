# Triage Mode

Activate when the user mentions issues, PRs, "review all", triage, or a batch.

## Flow

1. Pull pending items: `gh issue list -R <repo> --state open --limit 20` and `gh pr list -R <repo> --state open`.
2. For each item, check whether a fix already exists before analyzing:
   ```
   git tag --sort=-version:refname | head -1
   git log --oneline <tag>..HEAD | grep -i "<keyword>"
   ```
   Three outcomes: already shipped (close with a note), merged but unreleased (reply that it is fixed and will ship in the next release, then close), or no fix (analyze).
3. Classify each item: bug, regression, feature request, docs, or question. Note severity and whether the report is reproducible.
4. Draft every reply and show it to the user before calling `gh issue comment` or any GitHub write operation.
5. If no open items exist, shift to historical analysis: `gh issue list -R <repo> --state closed --limit 50`. Look for recurring themes, fixes closed without resolution, and deferred features with demand. Produce a short summary with **Fix candidates** and **Feature candidates**. Do not implement without approval.

## Sign-off line

Append to the standard sign-off:

```
triage:           N reviewed, N closed, N deferred
```
