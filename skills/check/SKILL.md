---
name: check
description: "Reviews code diffs after implementation, auto-fixes safe issues, and runs specialist security and architecture reviewers on large diffs. Also triages issues and PRs when the user mentions them. Not for exploring ideas or debugging."
when_to_use: "review my code, check changes, before merge, code review, any issues, optimize this, review PR"
---

# Check: Review Before You Ship

Prefix your first line with ⚔️ inline, not as its own paragraph.

Read the diff, find the problems, fix what can be fixed safely, ask about the rest. Done means verification ran in this session and passed.

## Outcome Contract

- **Outcome:** the diff is reviewed, safe fixes are applied, risky findings are surfaced, and the result is verified.
- **Done when:** the verification command ran in this session and passed, or the gap is documented as a structural gap rather than a pass.
- **Evidence:** the full diff, the project's verification output, specialist findings, and the sign-off.
- **Output:** a sign-off with scope, depth, hard stops, specialists, tests, and verification.

## Modes

| Mode | Activate when | Load |
|---|---|---|
| Diff review | Code was delivered or is at PR stage | This file |
| Triage | The user mentions issues, PRs, a batch, or "review all" | `references/mode-triage.md` |
| Document review | PDF, release notes, white paper, or "check this document" | `references/mode-document-review.md` |

## Get the Diff

Get the full diff between the current branch and the base branch. If unclear, ask. If already on the base branch, ask which commits to review.

## Scope

Measure the diff and classify depth:

| Depth | Criteria | Reviewers |
|-------|----------|-----------|
| **Quick** | Under 100 lines, 1-5 files | Base review only |
| **Standard** | 100-500 lines, or 6-10 files | Base + conditional specialists |
| **Deep** | 500+ lines, 10+ files, or touches auth/payments/data mutation | Base + all specialists + adversarial pass |

State the depth before proceeding.

## Did We Build What Was Asked?

Before reading code, check scope drift: do the diff and the stated goal match? Label: **on target** / **drift** / **incomplete**.

Drift signals (examples, not exhaustive, any one is enough):
- A changed file has no connection to the stated goal
- The diff includes pure refactoring (renames, formatting, restructuring) when the goal was a bug fix or feature
- A new dependency appears that the goal did not mention
- Code unrelated to the goal was deleted or commented out
- A new abstraction or helper was introduced that the goal does not require

## Hard Stops (fix before merging)

Examples, not exhaustive. Flag any diff that could cause irreversible harm if merged unreviewed.

- **Destructive auto-execution**: any task marked "safe" or "auto-run" that modifies user-visible state (history files, config, preferences, installed software) must require explicit confirmation.
- **Release artifacts missing**: verify every artifact listed in the release template exists as a local file and has been uploaded before declaring done.
- **Unknown identifiers in diff**: any function, variable, or type introduced in the diff that does not exist in the codebase is a hard stop. Grep before writing or approving any reference: `grep -r "name" .` with no results outside the diff means it does not exist.
- **Injection and validation**: SQL, command, or path injection at system entry points. Credentials hardcoded or logged.
- **Dependency changes**: unexpected additions or version bumps in `package.json`, `Cargo.toml`, `go.mod`, or `requirements.txt`. Flag any new dependency not obviously required by the diff.

## Specialist Review (Standard and Deep only)

Read `references/persona-catalog.md` to decide which specialists activate. Launch all activated specialists in parallel through the environment's agent or sub-agent facility when available, passing the full diff. If no parallel reviewer facility exists, run the specialist passes sequentially in the same session.

Merge findings: when two specialists flag the same code location, keep the higher severity and note cross-reviewer agreement. Findings on different code locations are never duplicates even if they share a theme.

## Autofix Routing

| Class | Definition | Action |
|-------|------------|--------|
| `safe_auto` | Unambiguous, risk-free: typos, missing imports, style inconsistencies | Apply immediately |
| `gated_auto` | Likely correct but changes behavior: null checks, error handling additions | Batch into one user confirmation block |
| `manual` | Requires judgment: architecture, behavior changes, security tradeoffs | Present in sign-off |
| `advisory` | Informational only | Note in sign-off |

Apply all `safe_auto` fixes first. Batch all `gated_auto` into one confirmation block. Never ask separately about each one.

## Adversarial Pass (Deep only)

"If I were trying to break this system through this specific diff, what would I exploit?" Four angles (see `references/persona-catalog.md`): assumption violation, composition failures, cascade construction, abuse cases. Suppress findings below 0.60 confidence.

## GitHub Operations

Use the `gh` CLI for all GitHub interactions, not MCP or the raw API. Confirm CI passes before merging.

## Verification

Run the project's known verification command. If the project has none, run `scripts/run-tests.sh` from this skill's directory; it auto-detects Cargo, TypeScript, npm, Make, and pytest. Paste the full output.

If the command exits non-zero or prints `(no test command detected)`: halt. Do not claim done. Ask the user for the verification command. If the user also cannot provide one, document it in the sign-off as `verification: none -- no command available` and flag it as a structural gap, not a pass.

For bug fixes: a regression test that fails on the old code must exist before the fix is done.

If any of these phrases appear in your reasoning, stop and run verification first:
- "should work now" / "probably correct" / "seems to be working" / "trivial change"

## Gotchas

| What happened | Rule |
|---------------|------|
| Commented on #249 when discussing #255 | Run `gh issue view N` to confirm the title before acting |
| PR comment sounded like a report | 1-2 sentences, natural, like a colleague. Not structured, not AI-sounding. |
| PR comment used bullet points | Write as paragraphs; thank the contributor first |
| `article.en.md` inside `_posts_en/` doubled the suffix | Check the naming convention of existing files in the target directory first |
| Deployed without env vars set | Run `vercel env ls` before deploying; diff against local keys |
| Push failed from an auth mismatch | Run `git remote -v` before the first push in a new project |

## Sign-off

```
files changed:    N (+X -Y)
scope:            on target / drift: [what]
review depth:     quick / standard / deep
hard stops:       N found, N fixed, N deferred
specialists:      [security, architecture] or none
new tests:        N
verification:     [command] -> pass / fail
```
