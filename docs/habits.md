# The Habits

Kata packages eight engineering habits. They are not a pipeline, but together they cover the lifecycle of a change.

| Phase | Habit | Skill |
|---|---|---|
| Need | Challenge the problem before building | `/think` |
| Shape | Commit to an interface direction | `/design` |
| Build | Work from primary sources | `/read` |
| Verify | Review the diff with evidence | `/check` |
| Debug | Confirm the root cause before fixing | `/hunt` |
| Communicate | Write prose that sounds human | `/write` |
| Learn | Turn sources into a published draft | `/learn` |
| Maintain | Audit the agent setup | `/health` |

## How they chain

Transitions are manual. Each skill stops at its outcome and waits.

- **Plan a change:** `/think` -> approve -> implement -> `/check`
- **Ship a fix:** `/hunt` -> fix -> `/check`
- **Research and write:** `/read` -> `/learn` -> `/write`
- **Maintain the setup:** `/health` -> fix config -> `/health`

## What is not a skill

The statusline, the English coaching rule, and the anti-patterns rule support the habits but are not habits themselves. Deterministic checks live in `scripts/`.
