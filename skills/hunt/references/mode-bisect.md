# Bisect Mode

Activate when the symptom is "used to work, now broken" or "broke after an update". Random-walking forward from the current state wastes context and produces random fixes.

## Flow

1. Find `last-known-good`: use the most recent tag where the behavior was correct (`git tag --sort=-version:refname | head -5`). Do not use a date or a raw SHA as the anchor.
2. Define a pass/fail test command before starting. It must run non-interactively and produce an unambiguous exit code. Write it down once; reuse it at every step.
3. Run `git bisect start`, `git bisect bad` (current), `git bisect good <tag>`. Let bisect drive; do not jump ahead.
4. Conserve context: do not re-read large files at each step. Read once, note the key function or line, and reference the note. Bisect output is the state; keep it in the terminal, not in context.
5. When bisect names the culprit commit, read only that commit's diff, not the surrounding history. Identify the specific line that introduced the regression.
