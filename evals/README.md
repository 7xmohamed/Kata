# Evals

Behavior cases for Kata skills. Each case is a self-contained prompt plus an accept/reject rubric that a reviewer uses to score the run.

## Structure

```text
evals/
  <case-name>/
    prompt.md     -- the request, with enough context to run on its own
    expected.md   -- what an acceptable answer does and does not do
```

Case names are lowercase words joined by hyphens. `scripts/check-evals.py` validates the structure.

## Running a case

1. Start a fresh agent session with the Kata skills installed.
2. Paste `prompt.md` as the only user message. Do not add hints.
3. Compare the response with `expected.md`.
4. Record the result as pass, partial, or fail, with one line of evidence.

Evals are scored by a reader, not by a script. The rubric is the contract; exact wording does not matter.

## Adding a case

- One behavior per case. If the prompt tests two things, split it.
- The prompt must stand alone: no references to a previous conversation, a private repo, or a local path.
- Accept items describe behavior, not phrasing.
- Reject items are the failure modes you actually saw, not hypothetical ones.
